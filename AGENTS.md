# AGENTS.md · HumanLup Design Lab

Read this before you change anything here. `CLAUDE.md` only points at this file.

## What this is

Small web pieces, one HTML file each, by Anthony Lupo (HumanLup). No build step, no framework, no package.json. Each piece is its own made-up brand with its own colors and type. The showcase flips through all of them. It deploys as a static site on Vercel.

## Where things are

- `NNN-name/index.html` one piece. Beside it: `preview.jpg` (1440 by 900), `card.jpg` (1080 by 1350), `POST.md` (the caption).
- `labs/NN-name/` the newer folder shape, first used by Lab 48 Halden. Same idea plus `SKILL.md` and `PROMPT.md`. They get a README row, a showcase row and share tags like every other piece.
- `recipes/name/` a technique with a bare demo. No number, no showcase row.
- `showcase/` the page that flips through everything. `index.html` is generated: edit `template.html` and the `PIECES` list in `build.py`, then run `python3 showcase/build.py` (needs Pillow).
- `_social/` cards and captions. `card.js` makes the cards with Playwright.
- `_video/` `clip.js` makes 1080 by 1920 clips with the HumanLup outro. `VIDEO-PROMPT.md` is the prompt that runs it.
- `_tools/meta.py` stamps author and share tags into every piece. `_tools/check.py` is the pre-push check.
- `_readme/` screenshots used by the README.
- `DESIGN.md` the visual direction and where the colors and type live.

## Run it

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000/showcase/. Any piece also opens straight from disk.

## Check before you push

```bash
python3 _tools/check.py
```

It reads only the files git tracks and fails on a missing `lang`, title, viewport tag or alt text, a local link to a file that is not there, a piece or lab with no README row or no showcase row, or a showcase row with no screenshot. It needs nothing installed.

Then open what you changed in a real browser at 390 and 1440 wide. Look for sideways scroll, console errors, text you cannot read on its background, and buttons smaller than 44 px.

## Rules

- One piece, one HTML file. Fonts from Google Fonts. Scripts from a CDN only if the piece needs them.
- Never commit what `.gitignore` keeps out: `001-wise-guys/` (real names), `022-halfway/`, `*.v1.html`, `SOURCE.md`, `STATUS.md`, `.env*`, `.vercel`. On the Mac these exist; they are private.
- Do not hand-edit `showcase/index.html`. Change `template.html` or `build.py` and rebuild.
- `build.py` stops if a piece's ink is under 7:1 on its ground or its title color is under 3:1. Keep it that way.
- Respect reduced motion. Every control at least 44 px. No sideways scroll at 360 px.
- Pushing to `main` deploys to the live site. Work on a branch and open a draft PR. Do not merge.
- Do not delete files. If something should go, say so in the PR.

## Writing

Commit messages, PR bodies and captions in plain English, short sentences. Say what changed and why. Never use: leverage, robust, seamless, elevate, delve.

## Add a lab

New work goes here. Do all of it in the lab's own pull request.

1. Make `labs/NN-name/` with `index.html`, `SKILL.md`, `PROMPT.md`, `preview.jpg` (1440 by 900) and `card.jpg` (1080 by 1350). Use the next free number.
2. Copy `preview.jpg` to `showcase/shots/NN-name.jpg`.
3. Add a row to the README table and a `"labs/NN-name"` row to `PIECES` in `showcase/build.py`.
4. Run `python3 showcase/build.py`, then `python3 _tools/meta.py https://humanlup-design-lab.vercel.app`.
5. Run `git add -A`, then `python3 _tools/check.py`. A lab that is missing from the README or the showcase fails.

If two labs are open at once, the second one to merge has to rebuild the showcase.

## Add a piece (the older root shape)

1. Make `NNN-name/index.html` and check it at 390 and 1440.
2. Save `preview.jpg` (1440 by 900) and a `card.jpg` with `_social/card.js`. Write `POST.md`.
3. Add a row to the README table and to `PIECES` in `showcase/build.py`, put the screenshot in `showcase/shots/`, run `python3 showcase/build.py`.
4. Run `python3 _tools/meta.py https://humanlup-design-lab.vercel.app` to stamp share tags.
5. Run `python3 _tools/check.py`.
