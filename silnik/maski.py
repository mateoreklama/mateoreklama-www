#!/usr/bin/env python3
"""Maski do przebarwiania przedmiotu na zdjęciu (interakcja w hero lub sekcji; sekcję trzeba napisać w projekcie).
projekt/maski/<nazwa>.png (biały = obszar, czarny = reszta; np. z Adobe image_select_by_prompt)
+ projekt/zdjecia/<nazwa>.jpg  ->  src/assets/img/<nazwa>-maska.webp (alfa) i <nazwa>-faktura.webp
(szarości obszaru z alfą: cienie i połysk nakładane trybem soft-light na kolor)."""
from pathlib import Path
from PIL import Image, ImageOps, ImageFilter
R = Path(__file__).resolve().parent.parent
OUT = R / "src/assets/img"; OUT.mkdir(parents=True, exist_ok=True)
for m in sorted((R / "projekt/maski").glob("*.png")):
    n = m.stem
    src = Image.open(R / "projekt/zdjecia" / f"{n}.jpg").convert("RGB")
    a = Image.open(m).convert("L").filter(ImageFilter.GaussianBlur(1.2))
    W = 1600; H = round(src.height * W / src.width)
    a = a.resize((W, H), Image.LANCZOS).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1)); s = src.resize((W, H), Image.LANCZOS)
    white = Image.new("RGBA", (W, H), (255, 255, 255, 0)); white.putalpha(a)
    white.save(OUT / f"{n}-maska.webp", lossless=True, quality=100)
    # Cień (multiply): jasność obszaru znormalizowana tak, że typowy ton = biały, ciemniejsze miejsca przyciemniają kolor.
    # Połysk (screen): tylko najjaśniejsze refleksy. Oba z alfą maski.
    import statistics
    g = ImageOps.grayscale(s)
    px = [v for v, al in zip(g.get_flattened_data(), a.get_flattened_data()) if al > 200]
    hi = sorted(px)[int(len(px) * .6)] if px else 200
    cien = g.point(lambda v: max(0, min(255, round(255 * (v / hi) ** 1.3))))
    Image.merge("RGBA", (cien, cien, cien, a)).save(OUT / f"{n}-cien.webp", quality=82)
    p97 = sorted(px)[int(len(px) * .97)] if px else 240
    bl = g.point(lambda v: 0 if v < p97 - 25 else min(255, round((v - (p97 - 25)) * 255 / 40)))
    bl = bl.filter(ImageFilter.GaussianBlur(1.5))
    Image.merge("RGBA", (bl, bl, bl, a)).save(OUT / f"{n}-blask.webp", quality=82)
    print(f"Maska: {n} ({W}x{H})")
