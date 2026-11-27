"""List Station context notes as JSON for tools and coding agents."""

import argparse
import json
from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parent.parent
NOTE_FIELDS = {"id": str, "title": str, "type": str, "tags": list}
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---[ \t]*(?:\n|\Z)", re.DOTALL)


def load_repositories():
    catalog = yaml.safe_load((ROOT / "workspace.yaml").read_text(encoding="utf-8"))
    repos = catalog.get("repositories") if isinstance(catalog, dict) else None
    if not isinstance(repos, dict) or not repos:
        raise ValueError("workspace.yaml must have a nonempty repositories mapping.")
    return repos


def read_note(path, repositories):
    relative = path.relative_to(ROOT).as_posix()
    content = path.read_text(encoding="utf-8-sig")
    match = FRONTMATTER.match(content)
    if not match:
        raise ValueError(f"{relative}: missing YAML frontmatter.")
    try:
        metadata = yaml.safe_load(match[1])
    except yaml.YAMLError as error:
        raise ValueError(f"{relative}: invalid YAML frontmatter: {error}") from error

    if not isinstance(metadata, dict) or any(
        not isinstance(metadata.get(key), kind) or not metadata[key]
        for key, kind in NOTE_FIELDS.items()
    ):
        raise ValueError(f"{relative}: expected nonempty id, title, type and tags.")
    if not all(isinstance(tag, str) and tag for tag in metadata["tags"]):
        raise ValueError(f"{relative}: tags must be nonempty strings.")

    repos = metadata.get("repos", [])
    if not isinstance(repos, list) or any(
        not isinstance(repo, str) or repo not in repositories for repo in repos
    ):
        raise ValueError(f"{relative}: repos must contain IDs from workspace.yaml.")

    note = {key: metadata[key] for key in NOTE_FIELDS}
    note.update(path=relative, repos=repos)
    return note, content[match.end():]


def note_paths():
    return sorted((ROOT / "context").rglob("*.md"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    filters = parser.add_mutually_exclusive_group()
    filters.add_argument("--repo", action="append", default=[], help="Match any selected repository ID.")
    filters.add_argument("--general", action="store_true", help="List notes without repository IDs.")
    args = parser.parse_args()
    try:
        repositories = load_repositories()
        unknown = set(args.repo) - repositories.keys()
        if unknown:
            raise ValueError(f"Unknown repository IDs: {', '.join(sorted(unknown))}")
        notes = []
        for path in note_paths():
            note, _ = read_note(path, repositories)
            if args.general and note["repos"]:
                continue
            if args.repo and not set(args.repo).intersection(note["repos"]):
                continue
            notes.append(note)
    except (OSError, ValueError, yaml.YAMLError) as error:
        parser.exit(2, f"{error}\n")

    print(json.dumps({"notes": notes}, indent=2))


if __name__ == "__main__":
    main()
