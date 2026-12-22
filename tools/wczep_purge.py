#!/usr/bin/env python3
"""Usuwa z assets/style.css wzoru reguły, których klas nie ma w żadnym HTML ani JS katalogu. Użycie: python3 tools/wczep_purge.py <katalog>"""
import re, sys, gzip, hashlib
from pathlib import Path

d = Path(sys.argv[1])
css_p = d / "assets" / "style.css"
css = css_p.read_text(encoding="utf-8")
uzyte = set()
for f in d.glob("*.html"):
    for m in re.findall(r'class="([^"]*)"', f.read_text(encoding="utf-8")):
        uzyte.update(m.split())
for f in (d / "assets" / "js").glob("*.js"):
    for s in re.findall(r'["\'`]([^"\'`\n]{1,80})["\'`]', f.read_text(encoding="utf-8")):
        uzyte.update(re.findall(r"[a-zA-Z][\w-]*", s))

def bloki(s):
    i = 0
    while i < len(s):
        j = s.find("{", i)
        sem = s.find(";", i)
        if sem != -1 and (j == -1 or sem < j) and s[i:].lstrip().startswith("@"):
            yield s[i:sem + 1], None; i = sem + 1; continue
        if j == -1:
            if s[i:].strip(): yield s[i:], None
            return
        depth, k = 1, j + 1
        while depth:
            depth += {"{": 1, "}": -1}.get(s[k], 0); k += 1
        yield s[i:j], s[j + 1:k - 1]; i = k

def lista(sel):
    out, depth, cur = [], 0, ""
    for ch in sel:
        depth += {"(": 1, "[": 1, ")": -1, "]": -1}.get(ch, 0)
        if ch == "," and not depth: out.append(cur); cur = ""
        else: cur += ch
    return out + [cur]

def zyje(sel):
    s = re.sub(r":(not|is|where)\((?:[^()]|\([^()]*\))*\)", "", sel)
    s = re.sub(r"\[[^\]]*\]|\"[^\"]*\"", "", s)
    return all(c in uzyte for c in re.findall(r"\.([a-zA-Z_][\w-]*)", s))

def czysc(s):
    out = ""
    for sel, body in bloki(s):
        h = sel.strip()
        if body is None: out += h
        elif h.startswith(("@media", "@supports", "@layer", "@container", "@starting-style")):
            b = czysc(body)
            if b: out += f"{h}{{{b}}}"
        elif h.startswith("@"): out += f"{h}{{{body}}}"
        else:
            zostaje = [x for x in lista(h) if zyje(x)]
            if zostaje and body: out += f"{','.join(zostaje)}{{{body}}}"
    return out

nowy = czysc(css)
# keyframes bez odwołań
for name in re.findall(r"@keyframes ([\w-]+)", nowy):
    if not re.search(r"animation(?:-name)?:[^;}]*(?<![\w-])" + re.escape(name) + r"(?![\w-])", nowy):
        m = re.search(r"@keyframes " + re.escape(name) + r"\{(?:[^{}]*\{[^{}]*\})*\}", nowy)
        if m: nowy = nowy.replace(m.group(0), "")
css_p.write_text(nowy, encoding="utf-8")
v = hashlib.md5(nowy.encode()).hexdigest()[:8]
for f in d.glob("*.html"):
    h = f.read_text(encoding="utf-8")
    f.write_text(re.sub(r"(assets/style\.css\?v=)\w+", r"\g<1>" + v, h), encoding="utf-8")
for t, s in (("przed", css), ("po", nowy)):
    print(f"CSS {t}: {len(s.encode())/1000:.1f} KB, gzip {len(gzip.compress(s.encode(), 9))/1000:.1f} KB")
