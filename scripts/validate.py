"""Validate the Station repository catalog and context notes."""

from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parent.parent
NOTE_FIELDS = {"id": str, "type": str, "tags": list}


def validate():
    catalog = yaml.safe_load((ROOT / "workspace.yaml").read_text(encoding="utf-8"))
    repos = catalog["repositories"]
    if not isinstance(repos, dict) or not repos:
        raise ValueError("workspace.yaml must have a nonempty repositories mapping.")

    errors = []
    for repo, url in repos.items():
        if not isinstance(repo, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", repo):
            errors.append(f"Invalid repository ID: {repo}")
        if url != f"https://github.com/Pitaiya/{repo}.git":
            errors.append(f"Unexpected clone URL for {repo}: {url}")

    ids = set()
    for path in sorted((ROOT / "context").rglob("*.md")):
        name = path.relative_to(ROOT)
        note = path.read_text(encoding="utf-8")
        parts = note.split("---", 2)
        if len(parts) != 3 or parts[0] or not note.startswith("---\n"):
            errors.append(f"{name}: missing YAML frontmatter")
            continue

        metadata = yaml.safe_load(parts[1])
        if not isinstance(metadata, dict) or any(
            not isinstance(metadata.get(key), kind) or not metadata[key]
            for key, kind in NOTE_FIELDS.items()
        ):
            errors.append(f"{name}: expected nonempty id, type and tags")
            continue

        note_id = metadata["id"]
        if note_id in ids:
            errors.append(f"{name}: duplicate note ID {note_id}")
        ids.add(note_id)
        if not all(isinstance(tag, str) and tag for tag in metadata["tags"]):
            errors.append(f"{name}: tags must be nonempty strings")

        note_repos = metadata.get("repos", [])
        if not isinstance(note_repos, list) or any(
            not isinstance(repo, str) or repo not in repos for repo in note_repos
        ):
            errors.append(f"{name}: repos must contain IDs from workspace.yaml")

        for link in re.findall(r"\]\(([^()\s]+)\)", parts[2]):
            target = link.split("#", 1)[0]
            if not target or re.match(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//)", target):
                continue
            destination = (path.parent / target).resolve()
            if not destination.is_relative_to(ROOT) or not destination.exists():
                errors.append(f"{name}: unresolved local link {link}")

    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated {len(repos)} repository entries and {len(ids)} context notes.")


if __name__ == "__main__":
    validate()
