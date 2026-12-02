# AGENTS.md

`CLAUDE.md` points to this file. Update these shared instructions here.

## Project

This repository distributes the `ui-comparison` skill and its local Pillow compositor. The skill lives in `skills/ui-comparison/`, the Claude Code manifests in `.claude-plugin/`, and the reproducible browser example in `examples/`.

## Changes

- Commit each logical change with a short imperative subject and push to `main`.
- Keep `README.md` and `README.ko.md` in sync. Use real, public-safe examples or clearly marked placeholders. Scan staged files for private details before publishing.
- Keep `SKILL.md` under 200 lines. Write original instructions and credit any upstream ideas in `ATTRIBUTIONS.md`. Only incorporate material with a compatible license.
- Validate distribution changes with `claude plugin validate .` and `python3 -m unittest discover -s tests`.
- Release changes that affect the installed skill, the manifests, or installation. Docs and image changes by themselves need a regular commit.
- For a release, update the versions in `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`, move the Unreleased notes in `CHANGELOG.md` to the new version, and push the release commit. Create and push an annotated `vX.Y.Z` tag, then publish GitHub release notes from the changelog.
