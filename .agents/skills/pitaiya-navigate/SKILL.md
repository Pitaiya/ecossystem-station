---
name: pitaiya-navigate
description: Locate a Pitaiya repository, its technical metadata and handoff, and the relevant cross-repository context.
---

Start with the Station's AGENTS.md, workspace.yaml and context/index.md. Run `python scripts/context.py --general` for product-wide notes or pass `--repo <id>` for repository-specific notes. Use the JSON titles and paths to choose what to read. Read frontmatter directly if the command is unavailable. Follow relevant links in the note body. Resolve only the repository clones needed for the task using the Station's instructions. In each target repository, read its AGENTS.md, handoff, README and service.yaml.
