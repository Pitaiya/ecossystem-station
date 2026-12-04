"""Check that a person and their machine are ready to work on a Pitaiya task."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

try:
    import yaml
except ImportError:
    sys.exit("check_env.py requires PyYAML in the selected Python environment.")

from locate import STATION, load_mapping, locate as locate_repository

IDENTITY_FIELDS = ("name", "github", "atlassian")

# `status` is asked of each tool because it prints no secret. Never ask for a token here.
TOOLS = {
    "infisical": {
        "program": "infisical",
        "status": ["login", "status"],
        "fix": "Instale o Infisical CLI e rode `infisical login`.",
    },
    "render": {
        "program": "render",
        "status": ["whoami", "-o", "json"],
        "fix": "Instale o Render CLI e rode `render login`.",
    },
    "cloudflare": {
        "program": "wrangler",
        "status": ["whoami", "--json"],
        "fix": "Instale ou atualize o Wrangler e rode `wrangler login`.",
    },
}
PLATFORMS = ("render", "cloudflare")
WAIVABLE = (*TOOLS, "atlassian")


def which(name, directories=()):
    if not directories:
        return shutil.which(name)
    return shutil.which(name, path=os.pathsep.join(str(directory) for directory in directories))


def run_command(command, timeout=30):
    """Run a status command with no input to wait for. Its output is never shown."""
    environment = {**os.environ, "INFISICAL_DISABLE_UPDATE_CHECK": "true"}
    try:
        result = subprocess.run(
            command,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            env=environment,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return 124, ""
    except OSError:
        return 126, ""
    return result.returncode, result.stdout


def entry(identifier, status, detail, fix=""):
    return {"id": identifier, "status": status, "detail": detail, "fix": fix}


def check_identity(local, which, run):
    person = local.get("contributor") or {}
    if not isinstance(person, dict):
        raise ValueError("Expected a contributor mapping in workspace.local.yaml.")
    declared = {field: str(person.get(field) or "").strip() for field in IDENTITY_FIELDS}

    login = ""
    gh = which("gh")
    if gh:
        code, output = run([gh, "api", "user", "--jq", ".login"])
        login = output.strip() if code == 0 else ""

    missing = [field for field, value in declared.items() if not value]
    if missing:
        hint = f" O gh está autenticado como {login}." if login else ""
        return entry(
            "identity",
            "incomplete",
            f"Quem está trabalhando não está identificado; faltam: {', '.join(missing)}.{hint}",
            "Pergunte à pessoa, confira com a página Pessoas da equipe no Confluence e registre "
            "em `contributor` no workspace.local.yaml.",
        )
    if login and login.lower() != declared["github"].lower():
        return entry(
            "identity",
            "mismatch",
            f"O workspace.local.yaml diz {declared['github']}, mas o gh está autenticado como {login}.",
            "Pergunte à pessoa quem está trabalhando e corrija o registro ou o login do gh.",
        )
    confirmation = "confirmado pelo gh" if login else "sem conferência pelo gh"
    return entry("identity", "ok", f"{declared['name']} ({declared['github']}, {confirmation}).")


def check_clone(repo, locate):
    identifier = f"repo:{repo}"
    paths = locate(repo)
    if len(paths) == 1:
        return entry(identifier, "ok", str(paths[0]))
    if not paths:
        return entry(
            identifier,
            "missing",
            "Nenhum clone local encontrado.",
            f"Com autorização da pessoa e no destino que ela escolher: scripts/clone.sh {repo} <destino>.",
        )
    return entry(
        identifier,
        "ambiguous",
        "Vários clones válidos: " + ", ".join(str(path) for path in paths),
        "Peça à pessoa para escolher e registre em `paths` no workspace.local.yaml.",
    )


def check_tool(identifier, clones, which, run):
    tool = TOOLS[identifier]
    program = which(tool["program"]) or which(
        tool["program"], [path / "node_modules" / ".bin" for path in clones]
    )
    if not program:
        return entry(identifier, "missing", f"`{tool['program']}` não está instalado.", tool["fix"])
    code, _ = run([program, *tool["status"]])
    if code != 0:
        return entry(identifier, "unauthenticated", f"`{tool['program']}` sem sessão válida.", tool["fix"])
    return entry(identifier, "ok", "Instalado e autenticado.")


def validate_waivers(waivers):
    for identifier, reason in waivers.items():
        if identifier not in WAIVABLE:
            raise ValueError(f"{identifier} cannot be waived. Waivable: {', '.join(WAIVABLE)}.")
        if not reason.strip():
            raise ValueError(f"Waiving {identifier} needs the reason the person gave.")


def evaluate(repos, deploys, waivers, *, local, locate, which=which, run=run_command):
    """Report what blocks a task. Waivers hold the reason the person gave for each tool."""
    validate_waivers(waivers)

    def waived(identifier):
        return entry(identifier, "waived", f"Dispensado pela pessoa: {waivers[identifier].strip()}")

    checks = [check_identity(local, which, run)]
    clones = []
    for repo in repos:
        result = check_clone(repo, locate)
        checks.append(result)
        if result["status"] == "ok":
            clones.append(Path(result["detail"]))

    for identifier in ("infisical", *(name for name in PLATFORMS if name in deploys)):
        checks.append(
            waived(identifier) if identifier in waivers else check_tool(identifier, clones, which, run)
        )

    atlassian = (
        waived("atlassian")
        if "atlassian" in waivers
        else entry(
            "atlassian",
            "confirm",
            "O script não enxerga o MCP; o agente confirma.",
            "Confirme que o MCP do Atlassian responde, com a conta da própria pessoa e acesso a "
            "pitaiya.atlassian.net.",
        )
    )

    return {
        "local_ready": all(item["status"] in ("ok", "waived") for item in checks),
        "checks": checks,
        "agent_checks": [atlassian],
    }


def parse_waiver(value):
    identifier, _, reason = value.partition("=")
    return identifier.strip(), reason


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", action="append", default=[], help="Repository ID the task touches.")
    parser.add_argument(
        "--deploy",
        action="append",
        default=[],
        choices=PLATFORMS,
        help="Platform of a service the task changes and deploys.",
    )
    parser.add_argument(
        "--waive",
        action="append",
        default=[],
        metavar="TOOL=REASON",
        help=f"A tool the person said they will not connect or use ({', '.join(WAIVABLE)}).",
    )
    args = parser.parse_args()
    try:
        report = evaluate(
            args.repo,
            args.deploy,
            dict(parse_waiver(value) for value in args.waive),
            local=load_mapping(STATION / "workspace.local.yaml"),
            locate=locate_repository,
        )
    except (OSError, ValueError, yaml.YAMLError) as error:
        parser.exit(2, f"{error}\n")

    print(json.dumps(report, indent=2))
    return 0 if report["local_ready"] else 1


if __name__ == "__main__":
    sys.exit(main())
