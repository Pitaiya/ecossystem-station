"""Tests for the Station environment check."""

from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_env  # noqa: E402

PERSON = {"name": "Ana Souza", "github": "anasouza", "atlassian": "Ana Souza"}


class Machine:
    """A developer machine: which tools exist and how each command answers."""

    def __init__(self, tools=("infisical", "gh"), answers=None, local_tools=None, clones=None):
        self.tools = set(tools)
        self.answers = {"gh": (0, "anasouza\n"), **(answers or {})}
        self.local_tools = local_tools or {}
        self.clones = {"ms-provider": [Path("/dev/ms-provider")], **(clones or {})}
        self.commands = []

    def which(self, name, directories=()):
        if not directories:
            return f"/usr/bin/{name}" if name in self.tools else None
        for directory in directories:
            if name in self.local_tools.get(Path(directory), ()):
                return str(Path(directory) / name)
        return None

    def run(self, command):
        name = Path(command[0]).name
        self.commands.append([name, *command[1:]])
        return self.answers.get(name, (0, ""))

    def locate(self, repo):
        if repo not in self.clones:
            raise ValueError(f"Repository not listed in workspace.yaml: {repo}")
        return self.clones[repo]


def evaluate(machine=None, repos=("ms-provider",), deploys=(), waivers=None, local=None):
    machine = machine or Machine()
    return check_env.evaluate(
        list(repos),
        list(deploys),
        waivers or {},
        local={"contributor": PERSON} if local is None else local,
        locate=machine.locate,
        which=machine.which,
        run=machine.run,
    )


def check(report, identifier):
    return next((item for item in report["checks"] if item["id"] == identifier), None)


class RequiredAlways(unittest.TestCase):
    def test_a_prepared_machine_is_ready(self):
        report = evaluate()

        self.assertTrue(report["local_ready"])
        self.assertEqual(
            {item["id"]: item["status"] for item in report["checks"]},
            {"identity": "ok", "repo:ms-provider": "ok", "infisical": "ok"},
        )

    def test_infisical_that_is_not_installed_blocks(self):
        report = evaluate(Machine(tools=("gh",)))

        self.assertFalse(report["local_ready"])
        self.assertEqual(check(report, "infisical")["status"], "missing")
        self.assertIn("infisical login", check(report, "infisical")["fix"])

    def test_infisical_that_is_installed_but_signed_out_blocks(self):
        report = evaluate(Machine(answers={"infisical": (1, "")}))

        self.assertFalse(report["local_ready"])
        self.assertEqual(check(report, "infisical")["status"], "unauthenticated")

    def test_infisical_is_asked_for_its_status_and_never_for_a_token(self):
        machine = Machine()

        evaluate(machine)

        self.assertIn(["infisical", "login", "status"], machine.commands)
        self.assertFalse([command for command in machine.commands if "token" in command])

    def test_what_a_tool_prints_stays_out_of_the_report(self):
        machine = Machine(answers={"infisical": (0, "someone@example.com org Acme")})

        self.assertNotIn("someone@example.com", str(evaluate(machine)))

    def test_the_atlassian_mcp_is_left_for_the_agent_to_confirm(self):
        report = evaluate()

        self.assertEqual([item["id"] for item in report["agent_checks"]], ["atlassian"])
        self.assertEqual(report["agent_checks"][0]["status"], "confirm")
        self.assertIn("pitaiya.atlassian.net", report["agent_checks"][0]["fix"])


class Deployment(unittest.TestCase):
    def test_render_and_cloudflare_are_not_asked_for_without_deployment(self):
        report = evaluate()

        self.assertIsNone(check(report, "render"))
        self.assertIsNone(check(report, "cloudflare"))

    def test_a_render_deployment_needs_a_signed_in_render_cli(self):
        machine = Machine(tools=("infisical", "gh", "render"), answers={"render": (1, "")})

        report = evaluate(machine, deploys=["render"])

        self.assertFalse(report["local_ready"])
        self.assertEqual(check(report, "render")["status"], "unauthenticated")
        self.assertIn(["render", "whoami", "-o", "json"], machine.commands)
        self.assertIsNone(check(report, "cloudflare"))

    def test_a_cloudflare_deployment_needs_a_signed_in_wrangler(self):
        machine = Machine(tools=("infisical", "gh", "wrangler"))

        report = evaluate(machine, deploys=["cloudflare"])

        self.assertTrue(report["local_ready"])
        self.assertIn(["wrangler", "whoami", "--json"], machine.commands)

    def test_a_wrangler_installed_inside_the_task_repository_counts(self):
        binaries = Path("/dev/ms-provider") / "node_modules" / ".bin"
        machine = Machine(local_tools={binaries: ("wrangler",)})

        report = evaluate(machine, deploys=["cloudflare"])

        self.assertEqual(check(report, "cloudflare")["status"], "ok")

    def test_a_missing_wrangler_blocks_a_cloudflare_deployment(self):
        report = evaluate(deploys=["cloudflare"])

        self.assertEqual(check(report, "cloudflare")["status"], "missing")
        self.assertIn("wrangler login", check(report, "cloudflare")["fix"])


class Waivers(unittest.TestCase):
    def test_a_tool_the_person_declines_no_longer_blocks_and_keeps_the_reason(self):
        machine = Machine(tools=("gh",))

        report = evaluate(machine, waivers={"infisical": "task sem segredos"})

        self.assertTrue(report["local_ready"])
        self.assertEqual(check(report, "infisical")["status"], "waived")
        self.assertIn("task sem segredos", check(report, "infisical")["detail"])

    def test_the_atlassian_mcp_can_be_declined(self):
        report = evaluate(waivers={"atlassian": "sem acesso hoje"})

        self.assertEqual(report["agent_checks"][0]["status"], "waived")

    def test_declining_needs_a_reason(self):
        with self.assertRaisesRegex(ValueError, "reason"):
            evaluate(waivers={"infisical": "  "})

    def test_identity_and_clones_cannot_be_declined(self):
        for identifier in ("identity", "repo:ms-provider", "unknown"):
            with self.subTest(identifier), self.assertRaisesRegex(ValueError, identifier):
                evaluate(waivers={identifier: "porque sim"})


class Clones(unittest.TestCase):
    def test_a_repository_without_a_clone_blocks(self):
        report = evaluate(Machine(clones={"observer": []}), repos=["observer"])

        self.assertFalse(report["local_ready"])
        self.assertEqual(check(report, "repo:observer")["status"], "missing")
        self.assertIn("scripts/clone.sh observer", check(report, "repo:observer")["fix"])

    def test_several_clones_ask_the_person_to_choose(self):
        clones = {"observer": [Path("/a/observer"), Path("/b/observer")]}

        report = evaluate(Machine(clones=clones), repos=["observer"])

        self.assertEqual(check(report, "repo:observer")["status"], "ambiguous")

    def test_a_repository_outside_the_catalog_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "nope"):
            evaluate(repos=["nope"])


class Identity(unittest.TestCase):
    def test_an_unknown_person_blocks_and_lists_what_to_ask(self):
        report = evaluate(local={})

        identity = check(report, "identity")
        self.assertFalse(report["local_ready"])
        self.assertEqual(identity["status"], "incomplete")
        for field in ("name", "github", "atlassian"):
            self.assertIn(field, identity["detail"])
        self.assertIn("anasouza", identity["detail"])

    def test_a_partial_record_lists_only_what_is_missing(self):
        report = evaluate(local={"contributor": {"name": "Ana Souza", "github": "anasouza"}})

        self.assertIn("faltam: atlassian", check(report, "identity")["detail"])

    def test_the_placeholders_of_the_example_file_do_not_identify_anyone(self):
        example = check_env.load_mapping(ROOT / "workspace.local.example.yaml")

        report = evaluate(local=example)

        self.assertEqual(check(report, "identity")["status"], "incomplete")

    def test_another_github_account_is_a_mismatch(self):
        report = evaluate(Machine(answers={"gh": (0, "outrapessoa\n")}))

        self.assertEqual(check(report, "identity")["status"], "mismatch")
        self.assertFalse(report["local_ready"])

    def test_the_declared_person_is_accepted_when_gh_cannot_confirm(self):
        report = evaluate(Machine(tools=("infisical",)))

        identity = check(report, "identity")
        self.assertEqual(identity["status"], "ok")
        self.assertIn("sem conferência", identity["detail"])


class Commands(unittest.TestCase):
    def test_a_command_gets_no_input_to_wait_for(self):
        code, output = check_env.run_command(
            [sys.executable, "-c", "import sys; print(repr(sys.stdin.read()))"]
        )

        self.assertEqual((code, output.strip()), (0, "''"))

    def test_a_command_that_hangs_is_cut_off(self):
        code, _ = check_env.run_command(
            [sys.executable, "-c", "import time; time.sleep(30)"], timeout=0.5
        )

        self.assertNotEqual(code, 0)


class CommandLine(unittest.TestCase):
    def script(self, *arguments):
        return subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "check_env.py"), *arguments],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )

    def test_a_waiver_without_a_reason_is_a_usage_error(self):
        result = self.script("--waive", "infisical")

        self.assertEqual(result.returncode, 2)
        self.assertIn("reason", result.stderr)

    def test_an_unknown_repository_is_a_usage_error(self):
        result = self.script("--repo", "nope")

        self.assertEqual(result.returncode, 2)
        self.assertIn("nope", result.stderr)


if __name__ == "__main__":
    unittest.main()
