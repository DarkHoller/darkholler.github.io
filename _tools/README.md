# Page-building scripts

These scripts built the Dark Holler story pages in December 2026. They are kept here so the work can be picked up again.

- `mkstory2.py` defines `page(p)` and the helpers `P`, `BIG`, `QC`, `PH`, `J`. It reuses the `<head>` and styles of `layland.html`.
- `mkstory3.py` to `mkstory9.py` each build one or more pages by loading the top of `mkstory2.py` and passing a page description to `page()`.
- The scripts use paths from the session they were written in (`/home/claude/site`, `/home/claude/site_tools`). Change those to wherever the repository is cloned.
- **Do not re-run an old script over a page that exists.** Every page was hand-edited after it was generated, and re-running would wipe those edits. Use the scripts as a pattern for new pages only.
