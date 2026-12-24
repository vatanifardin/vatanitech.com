# Notes for Claude: vatanitech.com

This file lives in `.claude/` on purpose: GitHub Pages does not publish
folders whose names start with a dot, so it never appears on the website
(a `CLAUDE.md` at the top would be public at vatanitech.com/CLAUDE.md, as
`README.md` is). The site's own documentation is `README.md`.

The owner's to-do list for the site is `.claude/TODO.md`: read it at the start,
and tick or add items there when the owner decides something.

## Motion and interaction rules (owner, 30 November 2026)

Apply these when the owner asks for changes to the pages. Do not redesign
anything that was not asked for.

- Confirm success visibly: pause and show it, not just "Saved".
- Grow or expand the same element instead of swapping it, so the eye never
  loses it.
- Crossfade icons with a blur (a morph), never a hard swap.
- Rubber-band past scroll edges: resistance, not a hard stop.
- Reveal with masks or wipes for real entrances; plain fades only for minor
  things.
- Stage the focus: dim the rest. If everything is loud, nothing is.
- The more often something is used, the less it should animate.
- Fitts's law: big and close beats tiny and far.
- Hick's law: every extra choice slows people down. Cut menus.
- Doherty threshold: respond within 400 ms.
- Always respect `prefers-reduced-motion`: with it set, no movement (an
  instant change or a short fade at most).

## Backups of retired apps (24 December 2026)

- **Petro-Rulers' icon** (a pump jack whose beam is a ruler, yellow
  `#FFC400` on `#15171A`) is kept in `.claude/backups/petro-rulers-icon/`:
  the editable `icon.svg`, `icon_foreground.svg`, and `icon-1024.png` for a
  store. The app became part of PetroGram Pro. It is only a backup: do not
  show it on the site or link to it.
- **Geo-Rulers** became part of OreGram Pro. The job "Geo-Rulers monthly
  prices" (`.github/workflows/geo-rulers-prices.yml`) and `_tools/geo-rulers/`
  must stay: they write OreGram's prices.
