# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/): patch for text or source fixes,
minor for new items or checklists, major for changed item IDs or file formats.

## [1.0.0] - 2026-11-28

### Added

- 20 checklists in Brazilian Portuguese, 307 items, each with a stable ID,
  priority, a one-line reason and primary sources where documentation exists.
- One YAML source per checklist (`data/checklists/`) and a shared source list
  (`data/sources.yml`, 98 sources checked on 2026-11-28).
- Generated formats: Markdown with checkboxes, CSV, JSON, GitHub issue forms
  and an interactive, printable page in `docs/` for GitHub Pages.
- `scripts/build.py` and `scripts/validate.py`, and a GitHub Actions workflow
  that runs both on every push and pull request.
