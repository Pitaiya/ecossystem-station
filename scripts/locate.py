"""Locate a local checkout using the Station catalog and local configuration."""

import argparse
from pathlib import Path
import re
import subprocess
import sys

try:
    import yaml
except ImportError:
    sys.exit("locate.sh requires PyYAML in the selected Python environment.")

STATION = Path(__file__).resolve().parent.parent


def load_mapping(path):
    if not path.exists():
        return {}
    with path.open(encoding="utf-8-sig") as stream:
        data = yaml.safe_load(stream)
    if data is None:
        return {}
    if not isinstance(data, dict):
        raise ValueError(f"Expected a YAML mapping in {path}")
    return data


def git(path, *args):
    result = subprocess.run(
        ["git", "-C", str(path), *args], capture_output=True, text=True, check=False
    )
    return result.stdout.strip() if result.returncode == 0 else ""


def github_slug(url):
    match = re.fullmatch(
        r"(?:https://github\.com/|ssh://git@github\.com/|git@github\.com:)"
        r"([a-z0-9_.-]+/[a-z0-9_.-]+)/?",
        url.strip().lower(),
    )
    return match[1].removesuffix(".git") if match else None


def absolute_path(value):
    if not isinstance(value, str):
        raise ValueError("Configured paths must be strings.")
    path = Path(value).expanduser()
    if not path.is_absolute():
        raise ValueError(f"Use an absolute path: {value}")
    return path


def matches(path, expected):
    if not path.is_dir():
        return False
    top = git(path, "rev-parse", "--show-toplevel")
    if not top or not path.samefile(top):
        return False
    return github_slug(git(path, "remote", "get-url", "origin")) == expected


def locate(repo):
    catalog = load_mapping(STATION / "workspace.yaml").get("repositories", {})
    if not isinstance(catalog, dict):
        raise ValueError("Expected a repositories mapping in workspace.yaml.")
    url = catalog.get(repo, "")
    expected = github_slug(url) if isinstance(url, str) else None
    if expected is None:
        raise ValueError(f"Repository not listed in workspace.yaml: {repo}")

    local = load_mapping(STATION / "workspace.local.yaml")
    paths = local.get("paths", {})
    roots = local.get("search_roots", [])
    if not isinstance(paths, dict) or not isinstance(roots, list):
        raise ValueError("Expected a paths mapping and a search_roots list.")
    if repo in paths:
        mapped = absolute_path(paths[repo])
        if matches(mapped, expected):
            return [mapped.resolve()]
        print(f"Ignoring stale path for {repo}: {mapped}", file=sys.stderr)

    found = set()
    for value in roots:
        root = absolute_path(value)
        if not root.is_dir():
            print(f"Search root unavailable: {root}", file=sys.stderr)
            continue
        for candidate in [root, *root.iterdir()]:
            if matches(candidate, expected):
                found.add(candidate.resolve())
    return sorted(found)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo")
    args = parser.parse_args()
    try:
        paths = locate(args.repo)
    except (OSError, ValueError, yaml.YAMLError) as error:
        print(error, file=sys.stderr)
        return 2

    if len(paths) == 1:
        print(paths[0])
        return 0
    if not paths:
        print(
            f"No local clone found. Use scripts/clone.sh {args.repo} <destination>.",
            file=sys.stderr,
        )
        return 1

    print("Multiple matching clones. Choose one or map it in workspace.local.yaml:", file=sys.stderr)
    for path in paths:
        print(path, file=sys.stderr)
    return 3


if __name__ == "__main__":
    sys.exit(main())
