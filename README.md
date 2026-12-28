# momokovintage.com

A Momoko Vintage weboldala. Ingyenesen a **GitHub Pages** szolgálja ki: ami a `site` mappába kerül a `main` ágon,
egy-két percen belül kint van a momokovintage.com-on.

## Oldalak
- `site/index.html` – a főoldal: teljes képernyős oldalak egy mozgó színmezőn (bolt, fotók, nyitvatartás,
  heti újratöltés, 10 év, kövess minket, jó tudni, kapcsolat). A fájlban mindkét nyelv benne van; közzétételkor a `/` csak magyar, az `/en/` csak angol lesz.
- `site/nyeremenyjatek/` – a 2026. decemberi nyereményjáték eredményhirdető videója (`img/nyertesek.mp4`). 2027. január 31-ig
  látszik; február 1-jétől a gomb és a menüpont magától eltűnik, az oldal a főoldalra visz. Utána nyugodtan törölhető.
- `site/en/` – a főoldal angolul, saját címen (Google-nek). A `tools/build_en.py` készíti a `site/index.html`-ből,
  minden közzétételkor magától; kézzel csak a `site/index.html`-t kell szerkeszteni.
- `site/giveaway/` – rövid cím: a momokovintage.com/giveaway a nyereményjáték oldalt nyitja meg (/giveaway#en angolul).

## Heti fotók
Kézzel, Claude-dal: az új fotók 1080×1350-es WebP képként a `site/img` mappába kerülnek, a `POOL` listába
a `site/index.html` végén, a `START` a mai nap. Az angol oldalhoz (`/en/`) nem kell nyúlni: közzétételkor magától átveszi a fotókat. A régi feltöltő robot (`incoming` mappa) megszűnt.

## Betű
Bricolage Grotesque, a saját oldalról töltődik (`site/fonts`, SIL Open Font License), a Google-től nem.

## Domain és beállítások
- **Domain:** momokovintage.com, a DNS a Squarespace-nél. A Google MX és TXT rekordokhoz ne nyúlj (e-mail).
- **GitHub:** Settings → Pages → Source: „GitHub Actions”, Custom domain: `momokovintage.com`, Enforce HTTPS: be.
- **A tároló nyilvános**, ezért ide soha ne kerüljön jelszó vagy más bizalmas adat.

## Visszaállítás
Az előző (Courier-es) oldal változatlanul megvan a `backup/live-2026-12-08` ágon.
