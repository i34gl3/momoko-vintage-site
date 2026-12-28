#!/usr/bin/env python3
"""Builds site/en/index.html, the English main page, from site/index.html, and lists the photos in site/sitemap.xml.

The two pages share everything (photos, hours, colours, code), so only site/index.html is edited by hand:
this script copies it and swaps the Hungarian head (title, description, addresses, labels) for English.
It runs on every publish (.github/workflows/pages.yml) and can be run by hand: python3 tools/build_en.py
It stops with an error if site/index.html changed so much that a swap no longer finds its text.

Each published page holds one language only, or Google takes / and /en/ for copies of each other and shows one of them.
site/index.html keeps both languages for editing: --publish (used by the workflow) takes the English out of it too.
"""
import re
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
SWAPS = [
    ('<html lang="hu">', '<html lang="en">'),
    ('<title>Vintage bolt Budapest – Momoko Vintage | designer second hand</title>',
     '<title>Vintage Shop Budapest – Momoko Vintage | Designer Second Hand</title>'),
    ('<meta name="description" content="Válogatott vintage és designer second hand a Palotanegyedben, Krúdy utca 9. Női és férfi ruhák, cipők, táskák. Minden hétfőn friss darabok, nyitva a hét minden napján.">',
     '<meta name="description" content="Curated vintage and designer second hand in Budapest\'s Palace Quarter, Krúdy utca 9. Women\'s and men\'s clothing, shoes and bags. New pieces every Monday, open daily.">'),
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


def only(html, lang):
    """The page without the elements marked with the other language."""
    other = "en" if lang == "hu" else "hu"
    start = re.compile(rf'[ \t]*<(\w+)(?=[^>]*\sdata-lang="{other}")[^>]*>')
    body = html.index("<body")
    head, html = html[:body], html[body:]
    while m := start.search(html):
        depth, end = 0, None
        for t in re.compile(rf"<(/?){m[1]}\b[^>]*>").finditer(html, m.start()):
            depth += -1 if t[1] else 1
            if depth == 0:
                end = t.end()
                break
        if end is None:
            raise SystemExit(f"build_en.py: no closing tag for {m[0].strip()}")
        html = html[:m.start()] + html[end:]
    return head + re.sub(r"\n[ \t]*(?=\n)", "", html)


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
    html = source = (SITE / "index.html").read_text(encoding="utf-8")
    for old, new in SWAPS:
        if html.count(old) != 1:
            raise SystemExit(f"build_en.py: expected this exactly once in site/index.html, found {html.count(old)}:\n{old}")
        html = html.replace(old, new)
    html = html.replace('alt="Momoko Vintage, válogatott vintage darab ', 'alt="Momoko Vintage, curated vintage piece ')
    html = html.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n<!-- made by tools/build_en.py from site/index.html: edit that file, not this one -->\n', 1)
    (SITE / "en").mkdir(exist_ok=True)
    (SITE / "en" / "index.html").write_text(only(html, "en"), encoding="utf-8")
    if "--publish" in sys.argv:
        (SITE / "index.html").write_text(only(source, "hu"), encoding="utf-8")
    sitemap(html)
    print("site/en/index.html and the photos in site/sitemap.xml built")


if __name__ == "__main__":
    main()
