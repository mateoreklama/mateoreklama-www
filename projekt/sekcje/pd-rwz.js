(() => {
  const s = document.querySelector('.rw');
  if (!s || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const st = s.querySelector('.rw-s'), li = [...s.querySelectorAll('.rw-l li')], W = +s.dataset.w;
  const el = (t, c, r) => { const e = document.createElement(t); if (c) e.className = c; if (r) r.append(e); return e; };
  const D = li.map(e => ({ e, n: e.querySelector('.rw-p b').textContent, o: e.querySelector('.rw-p span').textContent, h: e.querySelector('a')?.href, k: e.dataset.kolor, sz: e.dataset.szer, pi: e.dataset.pion }));
  const gl = f => f * f * (3 - 2 * f), cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), pion = () => innerWidth < innerHeight;
  const lead = s.querySelector('.rw-t p').textContent;
  // wspólny silnik: p podąża za przewinięciem, rysuje tylko gdy coś się rusza
  const silnik = (N, vh, rys) => {
    s.style.height = `calc(100svh + ${N * vh}svh)`; let p = 0, raf = 0, t0 = 0;
    const cel = () => cl((scrollY - s.offsetTop) / (s.offsetHeight - st.offsetHeight)) * N;
    const kl = t => { const dt = Math.min(48, t - t0 || 16); t0 = t; const c = cel(); p += (c - p) * (1 - Math.exp(-dt / 90)); if (Math.abs(c - p) < .0006) p = c; rys(p); raf = p === c ? 0 : requestAnimationFrame(kl); };
    const go = () => { if (!raf) { t0 = 0; raf = requestAnimationFrame(kl); } };
    addEventListener('scroll', go, { passive: true }); p = cel(); rys(p);
    return { go, idz: i => scrollTo({ top: s.offsetTop + cl(i, 0, N) / N * (s.offsetHeight - st.offsetHeight), behavior: 'smooth' }), rys: () => rys(p) };
  };
  const podpis = (d, r) => { const c = el('div', 'rw-c', r), t = el('div', '', c); el('b', '', t).textContent = d ? d.n : ''; el('span', '', t).textContent = d ? d.o : ''; return c; };
  const cta = (d, r) => { const a = el('a', 'rw-cta', r); a.textContent = 'Zobacz projekt'; if (d?.h) a.href = d.h; else a.hidden = true; return a; };
  for (const a of s.querySelectorAll('.rw-l a')) if (W < 3) a.tabIndex = -1;

  if (W === 1) {
    const bb = el('div', 'bb', st), c = podpis(null, st), b = el('div', 'rw-b', c); bb.setAttribute('aria-hidden', 'true');
    const lampy = el('div', 'bb-lamp', bb); for (let i = 0; i < 4; i++) el('i', '', lampy);
    let list = [], akt = null, baza = null, S;
    const buduj = () => {
      const m = pion(), ww = innerWidth, wh = st.offsetHeight, w = m ? Math.min(ww * .9, (wh - 330) * .86) : Math.min(ww * .84, (wh - 325) * 1.62), h = m ? w / .86 : w / 1.62, n = m ? 9 : 18, sz = w / n, ap = sz / (2 * Math.sqrt(3));
      st.style.setProperty('--W', w + 'px'); st.style.setProperty('--H', h + 'px'); list.forEach(x => x.l.remove()); list = []; baza = null;
      for (let j = 0; j < n; j++) {
        const l = el('div', 'bb-l', bb); l.style.width = sz + 'px'; l.style.left = j * sz + 'px';
        const f = [0, 1, 2].map(k => { const q = el('div', 'bb-f', l), im = el('img', '', q), o = el('div', 'bb-o', q); im.alt = ''; el('b', '', o).textContent = 'Realizacje'; el('span', '', o).textContent = lead; q.style.transform = `rotateY(${k * 120}deg) translateZ(${ap}px)`; im.style.left = o.style.left = -j * sz + 'px'; return { q, im, o }; });
        list.push({ l, f, ap });
      }
    };
    const rys = p => {
      const N = D.length, B = Math.min(N - 1, Math.floor(p + .004)), fr = Math.max(0, p - B), n = list.length;
      if (B !== baza) { baza = B; for (const x of list) for (let i = B; i < B + 3; i++) { const f = x.f[i % 3], d = D[i - 1]; f.o.style.display = i ? 'none' : ''; f.im.style.display = i ? '' : 'none'; if (d) { const u = pion() ? d.pi : d.sz; if (f.im.getAttribute('src') !== u) f.im.src = u; f.im.style.objectPosition = u.includes('/r-') ? '50% 0' : '50% 40%'; } } }
      const f = cl((fr - .22) / .72);
      list.forEach((x, j) => { const q = gl(cl(f * 1.9 - .9 * j / n)), a = (B + q) * 120; x.l.style.transform = `translateZ(${-x.ap}px) rotateY(${-a}deg)`; x.f[B % 3].q.style.setProperty('--c', (q * .75).toFixed(3)); x.f[(B + 1) % 3].q.style.setProperty('--c', ((1 - q) * .75).toFixed(3)); });
      st.style.setProperty('--noc', gl(cl(p / N * 1.5 - .35)).toFixed(3));
      const i = Math.round(p - .08); if (i !== akt) { akt = i; const d = D[i - 1]; c.querySelector('b').textContent = d ? d.n : 'Szyldy, druk i strony'; c.querySelector('span').textContent = d ? d.o : 'Przewijaj, a reklama się zmieni'; S1.hidden = !d?.h; if (d?.h) S1.href = d.h; }
    };
    const l = el('button', '', b), r = el('button', '', b), S1 = cta(null, b); l.type = r.type = 'button'; l.textContent = '←'; r.textContent = '→'; l.ariaLabel = 'Poprzednia praca'; r.ariaLabel = 'Następna praca';
    l.onclick = () => S.idz(akt - 1); r.onclick = () => S.idz(akt + 1);
    buduj(); S = silnik(D.length, 60, rys); let ow = innerWidth; addEventListener('resize', () => { if (innerWidth !== ow || !pion()) { ow = innerWidth; buduj(); S.rys(); } });
  }

  if (W === 2) {
    const L = [null, ...D].map((d, i) => {
      const f = el('div', 'fx', st), p = el('div', 'fx-p', f), c = el('div', 'fx-c', f), t = el('div', 'fx-t', f); f.style.zIndex = 40 - i;
      if (d) { const im = el('img', '', p); im.alt = ''; const r = podpis(d, p); if (d.h) cta(d, r); return { f, p, c, t, im, d }; }
      p.classList.add('fx-0'); p.setAttribute('aria-hidden', 'true'); el('b', '', p).textContent = 'Realizacje'; el('span', '', p).textContent = lead; return { f, p, c, t };
    });
    const N = L.length - 1, rog = el('button', 'fx-r', st); rog.type = 'button'; rog.ariaLabel = 'Odklej i pokaż następną pracę';
    const tnij = (P, u, C, t, z) => { const o = [], g = q => ((q[0] - C[0]) * u[0] + (q[1] - C[1]) * u[1] - t) * z; P.forEach((a, i) => { const b = P[(i + 1) % P.length], x = g(a), y = g(b); if (x >= 0) o.push(a); if (x * y < 0) { const k = x / (x - y); o.push([a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k]); } }); return o; };
    const poly = P => P.length > 2 ? `polygon(${P.map(q => q[0].toFixed(1) + 'px ' + q[1].toFixed(1) + 'px').join(',')})` : 'polygon(0 0,0 0,0 0)';
    let akt = -1;
    const rys = p => {
      const w = st.offsetWidth, h = st.offsetHeight, A = Math.min(N, Math.floor(p + .004)), fr = Math.max(0, p - A), R = [[0, 0], [w, 0], [w, h], [0, h]], C = [w, h];
      L.forEach((x, i) => { const v = i === A || i === A + 1; x.f.classList.toggle('w', v); x.f.inert = i !== A; if (Math.abs(i - A) < 3 && x.im) { const u = pion() ? x.d.pi : x.d.sz; if (x.im.getAttribute('src') !== u) { x.im.src = u; x.im.style.objectPosition = u.includes('/r-') ? '50% 0' : '50% 45%'; } } if (i === A + 1) { x.p.style.clipPath = 'none'; x.c.style.background = x.t.style.background = 'none'; } });
      const x = L[A]; akt = A; rog.hidden = A === N; if (A === N) { x.p.style.clipPath = 'none'; x.c.style.background = x.t.style.background = 'none'; return; }
      const f = gl(cl((fr - .18) / .8)), al = (Math.atan2(h, w) * .75 + .22) * (1 - f * .35), u = [-Math.cos(al), -Math.sin(al)], mx = w * Math.cos(al) + h * Math.sin(al), hint = w < h ? w * .2 : h * .13, t = hint + (mx * 1.03 - hint) * f;
      const zost = tnij(R, u, C, t, 1), zdj = tnij(R, u, C, t, -1), odb = zdj.map(q => { const k = 2 * (t - ((q[0] - C[0]) * u[0] + (q[1] - C[1]) * u[1])); return [q[0] + k * u[0], q[1] + k * u[1]]; });
      x.p.style.clipPath = poly(zost); x.c.style.clipPath = poly(zdj); x.t.style.clipPath = poly(odb);
      const kat = Math.atan2(u[0], -u[1]) * 180 / Math.PI, len = Math.abs(w * u[0]) + Math.abs(h * u[1]), o = t + (C[0] - w / 2) * u[0] + (C[1] - h / 2) * u[1] + len / 2, r = Math.min(150, t * .55), px = k => (o + k * r).toFixed(1) + 'px';
      x.c.style.background = `linear-gradient(${kat}deg,transparent ${px(-1.5)},rgb(0 0 0/.5) ${px(0)})`;
      x.t.style.background = `linear-gradient(${kat}deg,#8d8a84 ${px(0)},#d9d6cf ${px(.16)},#fff ${px(.42)},#e4e1da ${px(.8)},#f4f2ed ${px(1.5)}),#f4f2ed`;
      x.t.style.backgroundBlendMode = 'normal'; x.f.style.filter = '';
    };
    const S = silnik(N, 85, rys); rog.onclick = () => S.idz(akt + 1); addEventListener('resize', S.rys);
  }

  if (W === 3) {
    const ul = s.querySelector('.rw-l'), t = s.querySelector('.rw-t'), KOL = 7, dlg = el('dialog', 'stp', st);
    let w, g, K, TW, x = 0, y = 0, vx = 0, vy = 0, dr = null, ile = 0, os = scrollY, wid = true, t0 = 0;
    const miary = () => { w = innerWidth < 800 ? innerWidth * .52 : Math.max(250, innerWidth * .2); g = w * .13; s.style.setProperty('--w', w + 'px'); TW = KOL * (w + g); K = Array.from({ length: KOL }, () => ({ h: 0, i: [] })); D.forEach((d, i) => { const k = K[(i * 3) % KOL], h = d.e.offsetHeight; k.i.push({ d, y: k.h, h }); k.h += h + g; }); };
    const mod = (a, m) => ((a % m) + m) % m;
    const kl = q => {
      const dt = Math.min(48, q - t0 || 16) / 16; t0 = q; if (!wid) return;
      const sy = scrollY; vy += (os - sy) * .16; vx += (os - sy) * .05; os = sy;
      if (!dr) { x += vx * dt; y += vy * dt; vx *= .93 ** dt; vy *= .93 ** dt; if (!dlg.open) { x -= .28 * dt; y -= .16 * dt; } }
      const cx = innerWidth / 2, cy = st.offsetHeight / 2;
      K.forEach((k, c) => { const X = mod(c * (w + g) + x + w, TW) - w * 1.1, v = 1 + ((c * 5) % 7 - 3) * .07; for (const it of k.i) { const Y = mod(it.y + y * v + it.h + c * 137, k.h) - it.h * 1.1, dx = (X + w / 2 - cx) / cx, dy = (Y + it.h / 2 - cy) / cy, r = Math.min(1.6, dx * dx + dy * dy), z = 1.08 - r * .13; it.d.e.style.transform = `translate(${X.toFixed(1)}px,${Y.toFixed(1)}px) rotate(${(vx * .12 + dx * dy * 2.5).toFixed(2)}deg) scale(${z.toFixed(3)})`; it.X = X; it.Y = Y; } });
      ul.classList.toggle('leci', Math.hypot(vx, vy) > 9 || (!!dr && ile > 12)); requestAnimationFrame(kl);
    };
    const znik = () => t.classList.add('nie');
    st.addEventListener('pointerdown', e => { if (dlg.open) return; dr = [e.clientX, e.clientY]; ile = 0; vx = vy = 0; });
    addEventListener('pointermove', e => { if (!dr) return; const a = e.clientX - dr[0], b = e.clientY - dr[1]; dr = [e.clientX, e.clientY]; ile += Math.abs(a) + Math.abs(b); if (ile > 6) { x += a; y += b; vx = a; vy = b; znik(); } });
    for (const z of ['pointerup', 'pointercancel']) addEventListener(z, () => { dr = null; });
    addEventListener('scroll', () => { if (scrollY > 40) znik(); }, { passive: true }); st.addEventListener('dragstart', e => e.preventDefault());
    const otw = d => {
      dlg.replaceChildren(); dlg.style.setProperty('--k', d.k); dlg.setAttribute('aria-label', d.n); const im = el('img', '', dlg), z = d.e.querySelector('img').getBoundingClientRect(); im.alt = d.e.querySelector('img').alt; im.src = d.pi; const c = podpis(d, dlg); if (d.h) cta(d, c); const b = el('button', 'stp-x', dlg); b.type = 'button'; b.textContent = '×'; b.ariaLabel = 'Zamknij'; b.onclick = () => dlg.close(); dlg.showModal();
      const r = im.getBoundingClientRect(), e = 'cubic-bezier(.2,.8,.2,1)', hh = Math.min(r.height, r.width * 1.25), k = z.height / hh; im.animate([{ transform: `translate(${z.x + z.width / 2 - r.x - r.width / 2 * k}px,${z.y - r.y}px) scale(${k})` }, { transform: 'none' }], { duration: 520, easing: e }); dlg.animate([{ backgroundColor: 'transparent' }, {}], { duration: 420 }); c.animate([{ transform: 'translateY(2rem)', opacity: 0 }, {}], { duration: 420, delay: 160, easing: e, fill: 'backwards' });
    };
    D.forEach(d => { const k = d.e.querySelector('.rw-k'); if (!d.h) { k.tabIndex = 0; k.setAttribute('role', 'button'); } k.addEventListener('click', e => { e.preventDefault(); if (ile <= 6) otw(d); }); k.addEventListener('keydown', e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); ile = 0; otw(d); } }); k.addEventListener('focus', () => { if (!k.matches(':focus-visible')) return; const it = K.flatMap(q => q.i).find(q => q.d === d); ul.scrollTop = st.scrollTop = 0; znik(); x += innerWidth / 2 - it.X - w / 2; y += st.offsetHeight / 2 - it.Y - it.h / 2; }); });
    miary(); addEventListener('resize', miary); new IntersectionObserver(e => { const v = e[0].isIntersecting; if (v && !wid) { wid = true; requestAnimationFrame(kl); } else wid = v; }).observe(st); requestAnimationFrame(kl);
  }
})();
