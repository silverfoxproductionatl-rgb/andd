# andD（株式会社and D）Website renewal proposal

A card based renewal sample of https://and-d.info/ by **Silver Fox Production ATL, Inc.**
This is a proposal site, not the official website. Every page carries `<meta name="robots" content="noindex,nofollow">`, so it stays out of search results.

Preview: https://silverfoxproductionatl-rgb.github.io/andd/

## Overview
- Client: 株式会社and D（andD）, 代表取締役 佐藤 龍 — LACOLLEZIONE（表参道）の会場運営, イベント制作, 波動スピーカー販売
- Pages: TOP (`/`), COMPANY (`/company/`), NEWS (`/news/`), CONTACT (`/contact/`), `404.html`
- Card UX shared on every page: tap a card and it floats up; swipe or drag left / right (or arrows, keyboard, trackpad) for the next card; swipe down, Esc, outside click or the close button (top right of the card photo) to close. The scroll position is kept.
- The header stays fixed at the top on every screen size; on phones and tablets it becomes a full-screen menu with call and contact buttons.

## Tech
- Static HTML / CSS / vanilla JS, no framework and no build dependencies beyond Python 3
- `src/build.py` holds all page content and writes the HTML; `src/style.css` and `src/main.js` are the sources copied to `assets/` with a content hash (`?v=...`) so browsers load the latest files after each deploy
- `assets/img/`: images, kept in this repository (no hot-linking). They were imported from the current and-d.info by `tools/fetch_images.py` (list in `tools/images.txt`), converted to WebP
- Fonts: Lato and Noto Sans JP from Google Fonts

## Updating
```
python3 src/build.py      # run from the repository root after editing src/
git add -A && git commit -m "Update content" && git push
```
To add a photo: put it in `assets/img/` (or add a line to `tools/images.txt`) and reference it in `src/build.py`.

## Publishing
GitHub Pages via GitHub Actions (`.github/workflows/pages.yml`). Every push to `main` deploys automatically.
The workflow also imports any image listed in `tools/images.txt` that is not yet in `assets/img/` and commits it.

## Before going live
- Connect the contact form to a form service (e.g. Formspree or Netlify Forms); it currently shows a notice instead of sending
- Confirm the company address (the current site shows 目黒区碑文谷5-2-5 A&Tビル5階 on the contact page and 目黒区鷹番 on the company page)
- Remove the proposal strip and the `noindex` meta in `src/build.py`, then rebuild
- Point the production domain at the hosting only with the client's approval
