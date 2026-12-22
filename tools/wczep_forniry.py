#!/usr/bin/env python3
"""Kafle forniru dla wzoru Calówka (bezszwowe przez odbicie lustrzane, lekkie rozmycie, bez skalowania w górę)."""
from pathlib import Path
from PIL import Image, ImageFilter, ImageOps

P = Path(__file__).resolve().parent.parent / "projekt" / "wczep"
OUT = P / "img"; OUT.mkdir(exist_ok=True)

def lustro(im, pion=True):
    w, h = im.size
    n = Image.new("RGB", (w * 2, h)); n.paste(im, (0, 0)); n.paste(ImageOps.mirror(im), (w, 0))
    if not pion:
        return n
    m = Image.new("RGB", (w * 2, h * 2)); m.paste(n, (0, 0)); m.paste(ImageOps.flip(n), (0, h))
    return m

def zapisz(im, nazwa, q):
    im.filter(ImageFilter.GaussianBlur(.6)).save(OUT / nazwa, quality=q, method=6)
    print(nazwa, im.size, (OUT / nazwa).stat().st_size // 1024, "KB")

def pionowo(n):
    return Image.open(P / "forniry" / f"fornir-{n}.jpg").convert("RGB").rotate(90, expand=True)
def kafel(im, w, h):  # kadr o proporcji w:h od góry, potem w dół do rozmiaru
    cw = min(im.width, round(im.height * w / h))
    return im.crop((0, 0, cw, round(cw * h / w))).resize((w, h), Image.LANCZOS)
dab = pionowo("dab")
zapisz(lustro(kafel(dab, 360, 1080), False), "drewno-pion-d.webp", 68)
zapisz(lustro(kafel(dab, 220, 660), False), "drewno-pion-m.webp", 62)
poz = Image.open(P / "forniry" / "fornir-dab.jpg").convert("RGB")
zapisz(lustro(poz.resize((600, round(600 * poz.height / poz.width)), Image.LANCZOS), False), "drewno-poziom.webp", 66)
zapisz(lustro(pionowo("orzech").resize((220, 660), Image.LANCZOS), False), "orzech-pion-m.webp", 62)
for n in ("dab", "brzoza"):
    im = Image.open(P / "forniry" / f"fornir-{n}.jpg").convert("RGB").rotate(90, expand=True)
    w, h = im.size
    zapisz(im.resize((300, round(300 * h / w)), Image.LANCZOS).crop((0, 0, 300, 450)), f"{n}-pion.webp", 66)
