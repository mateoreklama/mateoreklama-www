#!/usr/bin/env python3
"""Buduje wdrozenie/wl-paczka.zip (do Media) i wdrozenie/wpcode-instalator.txt (kod do WPCode, bez <?php). Najpierw uruchom buduj.py."""
import hashlib, json, re, sys, zipfile
from pathlib import Path
W = Path(__file__).resolve().parent; E = W.parent; sys.path.insert(0, str(E))
import kit

tresc = {k: json.loads((E / p).read_text())["content"] for k, p in (("header", "naglowek.json"), ("footer", "stopka.json"), ("strona", "strona-glowna.json"))}
alty, uzyte = {}, set()
def zbierz(x):
    if isinstance(x, dict):
        u = x.get("url")
        if isinstance(u, str) and "/uploads/wl/" in u:
            uzyte.add(u.split("/uploads/wl/")[1])
            if x.get("alt"): alty[u.split("/")[-1]] = x["alt"]
        for y in x.values(): zbierz(y)
    elif isinstance(x, list):
        for y in x: zbierz(y)
zbierz(tresc)
# adresy wpisane w HTML lub CSS nie przejdą podmiany na Bibliotekę mediów
luzem = set(re.findall(r"uploads/wl/[\w./-]+", json.dumps(tresc).replace("\\/", "/"))) - {"uploads/wl/" + u for u in uzyte}
if luzem: raise SystemExit("adresy zdjęć poza polami obrazków: %s" % luzem)
u = kit.ustawienia(False)
dane = {"zdjecia": {p: alty.get(p.split("/")[-1], "") for p in sorted(uzyte)},
        "fonty": {n: {str(w): p + ".woff2" for w, p in wagi.items()} for n, wagi in kit.FONTY.items()},
        "globalne": {k: u[k] for k in ("custom_colors", "custom_typography")}, **tresc}
wpisy = {"dane.json": json.dumps(dane, ensure_ascii=False).encode()}
wpisy.update({"zdjecia/" + p: (E / "zdjecia" / p).read_bytes() for p in sorted(uzyte)})
wpisy.update({"fonty/" + f.name: f.read_bytes() for f in sorted((E / "fonty").glob("*.woff2"))})
with zipfile.ZipFile(W / "wl-paczka.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for n, b in wpisy.items(): z.writestr(zipfile.ZipInfo(n, (2026, 12, 27, 12, 0, 0)), b, zipfile.ZIP_DEFLATED)
sha = hashlib.sha256((W / "wl-paczka.zip").read_bytes()).hexdigest()
kod = (W / "instalator.php").read_text().replace("__SHA__", sha)
(W / "wpcode-instalator.txt").write_text(kod.replace("<?php\n", "", 1).rstrip("\n"))
print("paczka", (W / "wl-paczka.zip").stat().st_size, "B, zdjęć", len(uzyte), sha)
print("wpcode-instalator.txt: MD5", hashlib.md5((W / "wpcode-instalator.txt").read_bytes()).hexdigest(), (W / "wpcode-instalator.txt").stat().st_size, "B")
