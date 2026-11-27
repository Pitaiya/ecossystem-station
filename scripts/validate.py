"""Validate the Station repository catalog and context notes."""

import re

from context import ROOT, load_repositories, note_paths, read_note


def validate():
    repos = load_repositories()
    errors = []
    for repo, url in repos.items():
        if not isinstance(repo, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", repo):
            errors.append(f"Invalid repository ID: {repo}")
        if url != f"https://github.com/Pitaiya/{repo}.git":
            errors.append(f"Unexpected clone URL for {repo}: {url}")

    ids = set()
    for path in note_paths():
        try:
            note, body = read_note(path, repos)
        except ValueError as error:
            errors.append(str(error))
            continue

        if note["id"] in ids:
            errors.append(f"{note['path']}: duplicate note ID {note['id']}")
        ids.add(note["id"])

        for link in re.findall(r"\]\(([^()\s]+)\)", body):
            target = link.split("#", 1)[0]
            if not target or re.match(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//)", target):
                continue
            destination = (path.parent / target).resolve()
            if not destination.is_relative_to(ROOT) or not destination.exists():
                errors.append(f"{note['path']}: unresolved local link {link}")

    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated {len(repos)} repository entries and {len(ids)} context notes.")


if __name__ == "__main__":
    validate()
