#!/usr/bin/env python3
"""Zdjęcia projektu -> WebP w kilku szerokościach, ze wspólną obróbką.

Użycie: python3 silnik/obrazy.py
Czyta projekt/zdjecia/*.jpg|png, zapisuje src/assets/img/<nazwa>-<szer>.webp
i projekt/obrazy.json ({nazwa: {w, h, ws}}). Pomija pliki, które już są aktualne
(zmiana obróbki w strona.json przelicza wszystko).
Szerokości: 480, 800, 1200, 1600 (i 2000 dla nazw zaczynających się od "hero").
Od 2026-12-21 tylko WebP (decyzja Mateo: AVIF to dwa razy więcej plików i dłuższa wysyłka FTPS).

Obróbka (żeby darmowe zdjęcia z różnych źródeł wyglądały jak jedna sesja), w projekt/strona.json:
  "obrobka": {
    "cieplo": 0.15,        // -1 chłodniej ... 1 cieplej (przesunięcie R/B)
    "kontrast": 1.06,      // 1 = bez zmian
    "nasycenie": 0.9,      // 1 = bez zmian
    "jasnosc": 1.0,
    "duotone": ["#1d2b2a", "#f1e6d4"],  // opcjonalnie: cienie -> światła w kolorach marki
    "duotone_sila": 0.35,  // 0..1, ile duotone domieszać do zdjęcia
    "pomin": ["logo"]      // nazwy zdjęć bez obróbki
  }
Ziarno robimy w CSS (klasa .e-ziarno w baza/efekty.css), nie w pliku.
"""
import hashlib
import json
import os
from pathlib import Path
from PIL import Image, ImageEnhance, ImageOps

ROOT = Path(__file__).resolve().parent.parent
PROJ = Path(os.environ["PROJEKT_DIR"]).resolve() if os.environ.get("PROJEKT_DIR") else ROOT / "projekt"
SRC = PROJ / "zdjecia"
OUT = PROJ / "img" if os.environ.get("PROJEKT_DIR") else ROOT / "src" / "assets" / "img"
OUT.mkdir(parents=True, exist_ok=True)
S = json.loads(Path(os.environ.get("STRONA_JSON") or ROOT / "projekt" / "strona.json").read_text(encoding="utf-8"))
OB = S.get("obrobka") or {}
TAG = hashlib.md5(json.dumps(OB, sort_keys=True).encode()).hexdigest()[:8]
STAMP = PROJ / ".obrobka"
force = not STAMP.exists() or STAMP.read_text() != TAG


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def obrob(im):
    c = float(OB.get("cieplo", 0))
    if c:
        r, g, b = im.split()
        k = 1 + 0.08 * c
        r = r.point(lambda v: min(255, round(v * k)))
        b = b.point(lambda v: min(255, round(v / k)))
        im = Image.merge("RGB", (r, g, b))
    for key, cls in (("jasnosc", ImageEnhance.Brightness), ("kontrast", ImageEnhance.Contrast), ("nasycenie", ImageEnhance.Color)):
        v = float(OB.get(key, 1))
        if v != 1:
            im = cls(im).enhance(v)
    if OB.get("duotone"):
        a, b2 = (hex_rgb(x) for x in OB["duotone"])
        duo = ImageOps.colorize(ImageOps.grayscale(im), a, b2)
        im = Image.blend(im, duo, float(OB.get("duotone_sila", 0.35)))
    return im


meta = {}
for f in sorted(list(SRC.glob("*.jpg")) + list(SRC.glob("*.png"))):
    name = f.stem
    im = Image.open(f).convert("RGB")
    w, h = im.size
    widths = [x for x in (480, 800, 1200, 1600, 2000 if name.startswith("hero") else 0) if x and x <= w] or [w]
    todo = [x for x in widths if force or not (OUT / f"{name}-{x}.webp").exists() or (OUT / f"{name}-{x}.webp").stat().st_mtime < f.stat().st_mtime]
    if todo:
        im2 = im if name in OB.get("pomin", []) or not OB else obrob(im)
        for x in todo:
            im2.resize((x, round(h * x / w)), Image.LANCZOS).save(OUT / f"{name}-{x}.webp", quality=80, method=6)
    for old in OUT.glob(f"{name}-*.avif"):
        old.unlink()
    meta[name] = {"w": w, "h": h, "ws": widths}
STAMP.write_text(TAG)
(PROJ / "obrazy.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
print(f"Zdjęcia: {len(meta)} ({', '.join(meta)}), obróbka: {'tak' if OB else 'brak'}")
