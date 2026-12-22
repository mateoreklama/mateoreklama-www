#!/usr/bin/env python3
"""Test podobieństwa układu: czy nowa strona nie jest kopią startera lub poprzednich projektów.

Użycie: python3 tools/podobienstwo.py src/index.html [--prog 0.5]
Porównuje zestaw klas CSS użytych w <body> i kolejność sekcji z odciskami w biblioteka/odciski/*.html.
Wynik: procent wspólnych klas (Jaccard) i wspólny początek kolejności sekcji. Kod wyjścia 1, gdy
któryś odcisk przekracza próg (domyślnie 0,5) albo gdy użyto domyślnej pary fontów startera (Fraunces + Manrope).
"""
import re, sys, glob, os
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.in_body = False; self.classes = set(); self.sections = []; self.depth = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'body': self.in_body = True
        if not self.in_body: return
        cl = (a.get('class') or '').split()
        for c in cl:
            if not re.match(r'^(js|v-[a-z])$', c): self.classes.add(c)
        if tag == 'section' or (tag == 'footer'):
            self.sections.append(cl[0] if cl else tag)

def fingerprint(path):
    p = P(); html = open(path, encoding='utf-8').read(); p.feed(html)
    fonts = set(re.findall(r'font-family:\s*"?([A-Za-z ]+?)"?\s*[;,}]', html + ''))
    return p.classes, p.sections, html

def jaccard(a, b):
    return len(a & b) / len(a | b) if (a | b) else 0.0

def main():
    if len(sys.argv) < 2: print(__doc__); return 2
    target = sys.argv[1]
    prog = float(sys.argv[sys.argv.index('--prog') + 1]) if '--prog' in sys.argv else 0.5
    pomin = sys.argv[sys.argv.index('--pomin') + 1] if '--pomin' in sys.argv else None  # tylko w repo startera: własne demo
    cls, secs, html = fingerprint(target)
    here = os.path.dirname(os.path.abspath(__file__))
    bad = 0
    print(f'{target}: {len(cls)} klas, sekcje: {" > ".join(secs)}')
    for ref in sorted(glob.glob(os.path.join(here, '..', 'biblioteka', 'odciski', '*.html'))):
        if os.path.abspath(ref) == os.path.abspath(target): continue
        if pomin and os.path.basename(ref) == pomin: continue
        rc, rs, rh = fingerprint(ref)
        if rh == html: continue
        j = jaccard(cls, rc)
        common = sum(1 for x, y in zip(secs, rs) if x == y)
        flag = 'ZA PODOBNE' if j > prog else 'ok'
        if j > prog: bad = 1
        print(f'  vs {os.path.basename(ref)}: wspólne klasy {j:.0%}, te same sekcje na tych samych miejscach: {common}/{max(len(secs), len(rs))} -> {flag}')
    if re.search(r'Fraunces', html) and re.search(r'Manrope', html):
        print('  UWAGA: domyślna para fontów startera (Fraunces + Manrope). Wybierz parę z biblioteka/fonty i kierunku z biblioteka/kierunki.md.')
        bad = 1
    print('WYNIK:', 'zmień układ sekcji (sekcja 5a skilla)' if bad else 'układ wystarczająco własny')
    return bad

if __name__ == '__main__':
    sys.exit(main())
