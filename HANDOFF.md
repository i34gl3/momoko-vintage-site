# Momoko Vintage website: handoff notes

## Where things live
| What | Where |
|---|---|
| Live site | https://momokovintage.com |
| Hosting | GitHub Pages; `.github/workflows/pages.yml` publishes the `site` folder on every push to `main` that touches it |
| Domain | DNS at Squarespace: A `@` → 185.199.108–111.153, AAAA `@` → 2606:50c0:8000–8003::153, CNAME `www` → i34gl3.github.io; leave the Google MX and TXT records alone (email) |
| Previous site | branch `backup/live-2026-12-08` (the Courier one-page site with its photo robot and English build) |

## The site
- `site/index.html` – the main page: one normally scrolling page of full-screen sections (shop, photos, opening hours,
  weekly restock, 10 év, follow us, good to know, contact) on one WebGL colour field. Each section has its own colour sets that rotate
  every 3 s (`SETS`, `STEP`); the shader pours the next section's colours in along the line between two sections. The big
  logo shrinks into the header (`flyLogo`), the header and floating buttons take the text colour of the section under them,
  and `.veil` repeats the colour field over the content there so passing text dissolves. The photo row is swiped, or moved with the arrows and arrow keys; page scrolling passes it (`fitPhotos`, `countPhotos`).
  The file holds both languages; the published `/` holds only the Hungarian and `/en/` only the English, so Google does not
  take them for copies. Old `#en` and `#en-fotok` links move to `/en/`.
  The giveaway winners are one press away from every page until 31 Jan 2027 (floating button, header link; `[data-gw]`,
  removed by script from 1 Feb 2027).
- `site/nyeremenyjatek/index.html` – the giveaway winners: the announcement video (`img/nyertesek.mp4`, poster
  `img/nyertesek-poster.jpg`) on the gift card page's design. From 1 Feb 2027 it forwards to `/` (`/en/` with `#en`).
  The old countdown and rules page is in the git history (before 2026-12-18).
- `site/en/index.html` – the main page in English, **made by `tools/build_en.py`** from `site/index.html` (English head:
  title, description, addresses). The publish workflow rebuilds it on every push, so only `site/index.html` is edited.
  The workflow runs it with `--publish`, which also takes the English out of `/`; never commit that output of
  `site/index.html`. The hu/en buttons move between `/` and `/en/`.
- `site/giveaway/index.html` – short address: /giveaway opens /nyeremenyjatek/ (/giveaway#en in English).
- `site/fonts/` – Bricolage Grotesque, self-hosted (latin + latin-ext, SIL Open Font License); no Google requests.
- `site/img/` – `logo-paper.png` (logo mask), `logo.png` (favicon), `share.jpg` (link previews), the photos.
- Open/closed status and the Monday restock countdown use Budapest time (`HOURS` in both pages).
- Holidays: `SPECIAL` in `site/index.html`, `specialOpeningHoursSpecification` in the store data and the `#holiday`
  list, shown in place of the normal hours until `HOLIDAY_END`. Keep them the same as Google Maps.

## Weekly photos (by hand)
Save the new photos as 1080×1350 WebP in `site/img/` named `p-YYYYMMDDHHMM-NN.webp` and add their
`<figure class="slide" data-n>` lines in `site/index.html`, in the order they should show (numbered from 1); remove the
lines and files of photos that come down. (`/en/` and the photo list in `site/sitemap.xml` follow by themselves.)
The gift card comes first until `FEATURE.until`.

## Google
- Store data (JSON-LD in `site/index.html`): address, hours, phone, map coordinates, price range, the Google Maps
  listing (place ID ChIJaWbcOdbdQUcROMq1gJB8Id8). Keep the hours here, on the page and on Google Maps the same.
- The photos are plain `<img>` tags in the page and are listed in `site/sitemap.xml`, for Google Images.
- `/` and `/en/` point at each other with hreflang tags (head and `site/sitemap.xml`).

## Working on it
The owner approves every change: show a preview first, push to `main` only when he says "deploy".
Before shipping: html-validate, eslint, stylelint and axe clean; check phones at 360–430 px for overflow.
