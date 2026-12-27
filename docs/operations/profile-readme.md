---
title: Profile README and its artwork
type: operation
created: 2026-12-27
updated: 2026-12-27
sources:
  - code: README.md
  - code: scripts/make_art.py
  - code: .github/workflows/snake.yml
  - code: profile_card_dark.svg
  - code: profile_card_light.svg
  - code: terminal.svg
verified_at: 60d4386
---

`README.md` is what GitHub shows on the profile page. It embeds three generated images
and one that is built in CI.

| Image | Made by |
|---|---|
| `profile_card_dark.svg`, `profile_card_light.svg`, `terminal.svg` | `python3 scripts/make_art.py`, run from the repository root |
| Contribution snake | `.github/workflows/snake.yml` (daily, on pushes to `main`, or by hand), published to the `output` branch |

> ⚠️ The three SVG files are generated. Edit the text in `scripts/make_art.py` and run it;
> an edit made only in an SVG is lost on the next run.

> ⚠️ Personal details are repeated: links, study years and project names appear in both
> `README.md` and `scripts/make_art.py` (and so in the SVGs). Change both together.

> ⚠️ The LinkedIn address is `/in/kanan-kotwani`, matching the résumé. The portfolio
> repository uses the same one.
