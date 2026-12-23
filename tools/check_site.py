#!/usr/bin/env python3
"""
MATEOREKLAMA static starter: kontrola jakości przed publikacją.

Użycie:  python3 tools/check_site.py src
Kod wyjścia 1 = są błędy (deploy na produkcję ma się nie wykonać).

Sprawdza (bez internetu, tylko biblioteka standardowa):
- lang, title (30-65 zn.), meta description (70-160 zn.), canonical, viewport
- dokładnie jeden <h1>, brak przeskoków w hierarchii nagłówków
- alt przy każdym <img>, width/height przy <img> (CLS)
- etykiety pól formularza
- linki wewnętrzne i zasoby wskazują istniejące pliki
- brak zasobów z obcych domen (fonty, skrypty, style)
- identyczne menu i stopka na wszystkich podstronach
- hash skryptów inline zgodny z CSP w netlify.toml i .htaccess
- kontrast par kolorów z tokens (WCAG 2.2 AA)
- wagi plików (obrazki, CSS, JS)
"""
from __future__ import annotations

import base64
import hashlib
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ERRORS: list[str] = []
WARNINGS: list[str] = []


def err(msg: str) -> None:
    ERRORS.append(msg)


def warn(msg: str) -> None:
    WARNINGS.append(msg)


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self._in_title = False
        self.meta: dict[str, str] = {}
        self.links: list[tuple[str, str]] = []  # (tag, url)
        self.headings: list[int] = []
        self.imgs: list[dict] = []
        self.inputs: list[dict] = []
        self.label_for: set[str] = set()
        self.inline_scripts: list[str] = []
        self._script_buf: list[str] | None = None
        self.canonical = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.meta[key] = a.get("content", "")
        elif tag == "link":
            if a.get("rel") == "canonical":
                self.canonical = a.get("href")
            if a.get("href"):
                self.links.append(("link", a["href"]))
        elif tag in ("a",) and a.get("href"):
            self.links.append(("a", a["href"]))
        elif tag in ("img", "source"):
            if tag == "img":
                self.imgs.append(a)
            for k in ("src", "srcset"):
                if a.get(k):
                    self.links.append((tag, a[k].split()[0]))
        elif tag == "script":
            if a.get("src"):
                self.links.append(("script", a["src"]))
            elif a.get("type") not in ("application/ld+json",):
                self._script_buf = []
        elif re.fullmatch(r"h[1-6]", tag):
            self.headings.append(int(tag[1]))
        elif tag in ("input", "textarea", "select"):
            if a.get("type") not in ("hidden", "submit", "button") and "aria-hidden" not in a:
                self.inputs.append(a)
        elif tag == "label" and a.get("for"):
            self.label_for.add(a["for"])

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag == "script" and self._script_buf is not None:
            self.inline_scripts.append("".join(self._script_buf))
            self._script_buf = None

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._script_buf is not None:
            self._script_buf.append(data)


# ---------- kontrast ----------
def _lum(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a: str, b: str) -> float:
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# Pary (tekst, tło, minimum). Dopasuj, jeśli zmienisz układ kolorów.
CONTRAST_PAIRS = [
    ("--c-ink", "--c-bg", 4.5),
    ("--c-ink", "--c-surface", 4.5),
    ("--c-ink-soft", "--c-bg", 4.5),
    ("--c-ink-soft", "--c-surface", 4.5),
    ("--c-brand", "--c-bg", 4.5),
    ("--c-brand", "--c-surface", 4.5),
    ("--c-brand-ink", "--c-brand", 4.5),
    ("--c-dark-ink", "--c-dark", 4.5),
    ("--c-accent", "--c-dark", 3.0),   # duże cyfry / eyebrow na ciemnym
    ("--c-focus", "--c-bg", 3.0),      # obrys fokusu (element nietekstowy)
]


def check_contrast(css: str) -> None:
    tokens = dict(re.findall(r"(--c-[a-z-]+):\s*(#[0-9a-fA-F]{3,6})", css))
    for fg, bg, need in CONTRAST_PAIRS:
        if fg in tokens and bg in tokens:
            r = contrast(tokens[fg], tokens[bg])
            if r < need:
                err(f"Kontrast {fg} na {bg} = {r:.2f}:1 (wymagane {need}:1)")


def csp_hashes(text: str) -> set[str]:
    return set(re.findall(r"'?(sha256-[A-Za-z0-9+/=]+)'?", text))


def check_braces(root: Path) -> None:
    """Klamry w plikach CSS projektu (baza, kierunki, sekcje) muszą się bilansować."""
    proj = root.parent
    for f in list((proj / "baza").glob("*.css")) + list((proj / "kierunki").glob("*.css")) + list((proj / "sekcje").glob("*.css")):
        t = re.sub(r"/\*.*?\*/", "", f.read_text(encoding="utf-8"), flags=re.S)
        if t.count("{") != t.count("}"):
            err(f"{f.relative_to(proj)}: niezbilansowane klamry ({t.count('{')} otwarć, {t.count('}')} zamknięć)")


def main(root: Path) -> int:
    check_braces(root)
    pages = sorted(root.rglob("*.html"))
    if not pages:
        err(f"Brak plików HTML w {root}")
    navs, footers = {}, {}
    csp_sources = {}
    for f in (root.parent / "netlify.toml", root / ".htaccess", root / "_headers"):
        if f.exists():
            csp_sources[f.name] = csp_hashes(f.read_text(encoding="utf-8"))

    idx = root / "index.html"
    m_host = re.search(r'rel="canonical" href="https://([^/"]+)', idx.read_text(encoding="utf-8")) if idx.exists() else None
    site_host = m_host.group(1) if m_host else "__BRAK__"

    for path in pages:
        raw = path.read_text(encoding="utf-8")
        p = Page()
        p.feed(raw)
        name = str(path.relative_to(root))
        is_util = name in ("404.html", "dziekujemy.html", "zaslepka.html")

        if p.lang != "pl":
            err(f"{name}: brak lang=\"pl\" w <html>")
        t = p.title.strip()
        if not t:
            err(f"{name}: brak <title>")
        elif not 30 <= len(t) <= 65 and not is_util:
            warn(f"{name}: title ma {len(t)} znaków (zalecane 30-65)")
        d = p.meta.get("description", "")
        if not d:
            err(f"{name}: brak meta description")
        elif not 70 <= len(d) <= 160 and not is_util:
            warn(f"{name}: meta description ma {len(d)} znaków (zalecane 70-160)")
        if "viewport" not in p.meta:
            err(f"{name}: brak meta viewport")
        if not p.canonical and not is_util:
            err(f"{name}: brak link rel=canonical")
        if p.headings.count(1) != 1:
            err(f"{name}: liczba <h1> = {p.headings.count(1)} (ma być 1)")
        for prev, cur in zip(p.headings, p.headings[1:]):
            if cur > prev + 1:
                err(f"{name}: przeskok nagłówków h{prev} -> h{cur}")
                break
        for img in p.imgs:
            if "alt" not in img:
                err(f"{name}: <img src={img.get('src')}> bez alt")
            if not ("width" in img and "height" in img):
                warn(f"{name}: <img src={img.get('src')}> bez width/height (ryzyko CLS)")
        for inp in p.inputs:
            if inp.get("id") not in p.label_for and "aria-label" not in inp:
                err(f"{name}: pole {inp.get('name')} bez etykiety <label for>")

        for tag, url in p.links:
            if url.startswith(("mailto:", "tel:", "#", "data:")):
                continue
            if re.match(r"https?://", url):
                if tag in ("script", "link", "img", "source") and site_host not in url:
                    err(f"{name}: zasób z zewnętrznej domeny: {url}")
                continue
            target = url.split("#")[0].split("?")[0]
            if not target or target == "/":
                continue
            fp = root / target.lstrip("/")
            if not (fp.exists() or fp.with_suffix(".html").exists() or (fp / "index.html").exists()):
                err(f"{name}: link do nieistniejącego pliku: {url}")

        for script in p.inline_scripts:
            h = "sha256-" + base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
            for src, hashes in csp_sources.items():
                if h not in hashes:
                    err(f"{name}: skrypt inline nie ma hasha w CSP ({src}): {h}")

        for st in re.findall(r"<style>(.*?)</style>", raw, re.S):
            hs = "sha256-" + base64.b64encode(hashlib.sha256(st.encode()).digest()).decode()
            for src, hashes in csp_sources.items():
                if hs not in hashes:
                    err(f"{name}: <style> nie ma hasha w CSP ({src}): {hs}")
        nav = re.search(r'<nav class="nav".*?</nav>', raw, re.S)
        foot = re.search(r"<footer.*?</footer>", raw, re.S)
        if name != "zaslepka.html":
            navs[name] = re.sub(r' aria-current="page"', '', nav.group(0)) if nav else ""
            footers[name] = foot.group(0) if foot else ""

    for label, group in (("Menu", navs), ("Stopka", footers)):
        variants = set(group.values())
        if len(variants) > 1:
            base = group.get("index.html")
            diff = [n for n, v in group.items() if v != base]
            err(f"{label} różni się od index.html w: {', '.join(diff)}")

    css_files = list((root / "assets/css").glob("*.css"))
    for css in css_files:
        check_contrast(css.read_text(encoding="utf-8"))
        if css.stat().st_size > 60_000:
            warn(f"{css.name}: {css.stat().st_size // 1024} KB (zalecane < 60 KB)")
    for js in (root / "assets/js").glob("*.js"):
        if js.stat().st_size > 30_000:
            warn(f"{js.name}: {js.stat().st_size // 1024} KB (zalecane < 30 KB)")
    for img in (root / "assets/img").rglob("*"):
        if img.is_file() and img.stat().st_size > 250_000:
            warn(f"{img.relative_to(root)}: {img.stat().st_size // 1024} KB (zalecane < 250 KB)")
        if img.suffix.lower() in (".jpg", ".jpeg") :
            if img.name != "og.jpg":
                warn(f"{img.relative_to(root)}: JPG. Użyj AVIF/WebP (tools/optimize_images.py)")

    for w in WARNINGS:
        print(f"  UWAGA  {w}")
    for e in ERRORS:
        print(f"  BŁĄD   {e}")
    print(f"\nStrony: {len(pages)} | błędy: {len(ERRORS)} | uwagi: {len(WARNINGS)}")
    return 1 if ERRORS else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else "src")))
