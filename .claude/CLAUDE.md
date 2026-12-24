# Notes for Claude: vatanitech.com

This file lives in `.claude/` on purpose: GitHub Pages does not publish
folders whose names start with a dot, so it never appears on the website
(a `CLAUDE.md` at the top would be public at vatanitech.com/CLAUDE.md, as
`README.md` is). The site's own documentation is `README.md`.

The owner's to-do list for the site is `.claude/TODO.md`: read it at the start,
and tick or add items there when the owner decides something.

## How the site is worked on

- `git pull` before any change: a price robot commits to `main`. A push to
  `main` publishes the site, so commit and push only when the owner says so.
- Never edit a built page by hand. The pages are written by
  `python -I _tools/build.py`; the site's texts are the rows of
  `_tools/site_texts.py` (English, Azerbaijani, Russian). `README.md` says
  what must never be moved or changed.
- After a change, before publishing:
  `python -I -B -m unittest discover -s _tools/test -p "test_*.py"` and
  `node --test _tools/test/certificate_page.test.mjs`, and look at the page
  in a browser (`python -m http.server 8765`), on a phone's width too.
- On the PC the files have Windows line ends and the build writes Unix ones:
  after a build many pages look changed and are not (`git diff --stat` tells).
  With `python -I`, a script that prints Azerbaijani or Russian needs
  `sys.stdout.reconfigure(encoding='utf-8')`.

## The apps' privacy policies (owner, 24 December 2026)

- They are written in one place, the private repository `privacy-policies`
  (on the PC: `~/Projects/privacy-policies`), one file for each app and
  language: `<app>/privacy.<language>.md`. This repository holds no sentence
  of a policy. The build reads the files (`policy_secs()` in
  `_tools/build.py`) and stops without that folder (`POLICIES_REPO` names
  another place).
- To change a policy: its file there (text and date, every language), build
  here, run the tests, then commit and push both repositories. A push there
  alone changes nothing online. Both READMEs say this at length.
- Before writing, changing or publishing a policy, read the app's own
  repository as it is that day (`git fetch` or GitHub, not an old checkout):
  on 24 December 2026 two apps had changed what they store a few hours after
  their policies were written. A policy says only what the app's code does.
- All ten apps have a policy and terms of use on the site. Terms of use, the pages for deleting an account and the
  website's own notice (`/privacy/`) are still written in this repository.
- OreGram's policy is its own text now: it no longer follows PetroGram's.
- OreGram's terms are the app's own, word for word, in the site's seven
  languages: `tm_...` in `lib/strings_services.dart` and
  `lib/zh/zh_services.dart` of the app (nine more languages in its other
  language folders), and `_tools/georulers_texts.py` here (`GEO_TM_5` is
  section 5, the purchases). Change both together, with the date, and push
  both. No test here compares them with the app: compare them by hand.
- What the apps sell must be the same in the policy, the terms and the page
  for deleting an account. OreGram: "Remove ads" and "Pro" (since
  24 December 2026; `lib/entitlement.dart`).
- No lawyer has read these texts. What is still to settle for each app is in
  the README of that repository and in `.claude/TODO.md`.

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
