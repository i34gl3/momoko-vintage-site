#!/usr/bin/env python3
"""Builds site/en/index.html, the English main page, from site/index.html, and lists the photos in site/sitemap.xml.

The two pages share everything (photos, hours, colours, code), so only site/index.html is edited by hand:
this script copies it and swaps the Hungarian head (title, description, addresses, labels) for English.
It runs on every publish (.github/workflows/pages.yml) and can be run by hand: python3 tools/build_en.py
It stops with an error if site/index.html changed so much that a swap no longer finds its text.
"""
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
SWAPS = [
    ('<html lang="hu">', '<html lang="en">'),
    ('<title>Momoko Vintage – vintage és designer second hand bolt Budapesten</title>',
     '<title>Momoko Vintage – vintage and designer secondhand shop in Budapest</title>'),
    ('<meta name="description" content="Válogatott vintage és modern klasszikusok: ruhák, cipők, táskák és kiegészítők a Palotanegyedben. Budapest, Krúdy utca 9. Minden hétfőn heti újratöltés.">',
     '<meta name="description" content="Curated vintage and modern classics: clothing, footwear, bags and accessories in Budapest\'s Palace Quarter. Krúdy utca 9, Budapest. Fresh restock every Monday.">'),
    ('<link rel="canonical" href="https://momokovintage.com/">', '<link rel="canonical" href="https://momokovintage.com/en/">'),
    ('<meta property="og:url" content="https://momokovintage.com/">', '<meta property="og:url" content="https://momokovintage.com/en/">'),
    ('<meta property="og:locale" content="hu_HU">\n<meta property="og:locale:alternate" content="en_GB">',
     '<meta property="og:locale" content="en_GB">\n<meta property="og:locale:alternate" content="hu_HU">'),
    ('<meta property="og:title" content="Momoko Vintage – vintage és designer second hand bolt Budapesten">',
     '<meta property="og:title" content="Momoko Vintage – vintage and designer secondhand shop in Budapest">'),
    ('<meta property="og:description" content="Válogatott vintage és modern klasszikusok a Palotanegyedben. Budapest, Krúdy utca 9. Minden hétfőn heti újratöltés.">',
     '<meta property="og:description" content="Curated vintage and modern classics in Budapest\'s Palace Quarter. Krúdy utca 9, Budapest. Fresh restock every Monday.">'),
    ('<meta property="og:image:alt" content="Momoko Vintage logó és egy vintage cipő">',
     '<meta property="og:image:alt" content="Momoko Vintage logo and a vintage shoe">'),
    ('<nav aria-label="menü">', '<nav aria-label="menu">'),
    ('aria-label="Momoko Vintage fotók"', 'aria-label="Momoko Vintage photos"'),
    ('<button class="g-btn" type="button" id="gPrev" aria-label="Előző fotó">', '<button class="g-btn" type="button" id="gPrev" aria-label="Previous photo">'),
    ('<button class="g-btn" type="button" id="gNext" aria-label="Következő fotó">', '<button class="g-btn" type="button" id="gNext" aria-label="Next photo">'),
    ('alt="Momoko Vintage ajándékkártya"', 'alt="Momoko Vintage gift card"'),
    ('<span data-st>nyitvatartás</span>', '<span data-st>opening hours</span>'),
    ('<nav class="dots" id="dots" aria-label="oldalak">', '<nav class="dots" id="dots" aria-label="pages">'),
]


def sitemap(html):
    """The photos on the main page, for Google Images: written after the two main pages' lastmod lines."""
    path = SITE / "sitemap.xml"
    xml = re.sub(r"\n    <image:image>.*?</image:image>", "", path.read_text(encoding="utf-8"))
    photos = re.findall(r'<figure class="slide"[^>]*><img src="(/img/[^"]+)"', html)
    if not photos:
        raise SystemExit("build_en.py: no photos found in site/index.html")
    tags = "".join(f"\n    <image:image><image:loc>https://momokovintage.com{p}</image:loc></image:image>" for p in photos)
    for loc in ("/", "/en/"):
        xml, n = re.subn(rf"(<loc>https://momokovintage\.com{loc}</loc>\n    <lastmod>[^<]+</lastmod>)", lambda m: m.group(1) + tags, xml)
        if n != 1:
            raise SystemExit(f"build_en.py: {loc} not found once in site/sitemap.xml")
    path.write_text(xml, encoding="utf-8")


def main():
    html = (SITE / "index.html").read_text(encoding="utf-8")
    for old, new in SWAPS:
        if html.count(old) != 1:
            raise SystemExit(f"build_en.py: expected this exactly once in site/index.html, found {html.count(old)}:\n{old}")
        html = html.replace(old, new)
    html = html.replace('alt="Momoko Vintage, válogatott vintage darab ', 'alt="Momoko Vintage, curated vintage piece ')
    html = html.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n<!-- made by tools/build_en.py from site/index.html: edit that file, not this one -->\n', 1)
    (SITE / "en").mkdir(exist_ok=True)
    (SITE / "en" / "index.html").write_text(html, encoding="utf-8")
    sitemap(html)
    print("site/en/index.html and the photos in site/sitemap.xml built")


if __name__ == "__main__":
    main()
