// Spirala plakatów: pozycja p wynika wyłącznie z przewinięcia strony (żadnego przejmowania scrolla).
(() => {
  const s = document.querySelector('.slup');
  if (!s || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const st = s.querySelector('.slup-s'), sc = s.querySelector('.slup-3'), ul = sc.querySelector('ul'), li = [...ul.children], n = li.length;
  const tytul = s.querySelector('.slup-t'), op = s.querySelector('.slup-o'), gr = s.querySelector('.slup-g');
  const [nz, nd] = s.querySelector('.slup-n').children, cta = s.querySelector('.slup-b a'), KAT = 40;
  let H = 0, R = 0, per = 1, vh = 1, p = -1, v = 0, akt = null, raf = 0, ost = 0, wjazd = 0;
  op.hidden = gr.hidden = false;
  const miary = () => { H = li[0].offsetHeight; R = H * 1.13; vh = st.offsetHeight; per = (s.offsetHeight - vh) / n; };
  const cel = () => Math.min(n - 1, Math.max(-1, -1 + (scrollY - s.offsetTop) / per));
  // plakat chwilę stoi z przodu, potem słup płynnie przeskakuje do następnego
  const postoj = x => { const b = Math.floor(x), f = Math.min(1, Math.max(0, (x - b - .16) / .68)); return b + f * f * (3 - 2 * f); };
  const doPoz = (i, plynnie = true) => scrollTo({ top: s.offsetTop + (Math.max(0, Math.min(n - 1, i)) + 1) * per, behavior: plynnie ? 'smooth' : 'instant' });
  const ustaw = i => {
    if (i === akt) return; akt = i;
    op.classList.toggle('nie', i < 0); gr.classList.toggle('nie', i < 0); tytul.classList.toggle('nie', i >= 0);
    const e = li[i];
    st.style.backgroundColor = e ? e.dataset.kolor : ''; st.style.setProperty('--tlo', e ? e.dataset.kolor : 'var(--z)'); const j = !!e && e.dataset.tusz === 'j';
    st.classList.toggle('jt', j); st.style.color = j ? '#fff' : '';
    if (!e) return;
    nz.textContent = e.querySelector('.sl-p b').textContent; nd.textContent = e.querySelector('.sl-p span').textContent;
    const a = e.querySelector('a.sl-k'); cta.hidden = !a; if (a) { cta.href = a.href; cta.setAttribute('aria-label', 'Zobacz projekt: ' + nz.textContent); }
    gr.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.do === e.dataset.grupa));
    [nz, nd].forEach((x, k) => x.animate([{ transform: 'translateY(1.4rem)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 420, delay: k * 60, easing: 'cubic-bezier(.2,.7,.2,1)', fill: 'backwards' }));
  };
  const klatka = t => {
    const dt = Math.min(48, t - ost || 16); ost = t;
    const c = postoj(cel()), stare = p; p += (c - p) * (1 - Math.exp(-dt / 95));
    if (Math.abs(c - p) < .0008) p = c;
    v += ((p - stare) / dt * 16 - v) * .18; wjazd = Math.min(1, wjazd + dt / 1100);
    const w = 1 - (1 - wjazd) ** 3, wst = Math.max(0, Math.min(1, -p)), pr = Math.max(-1, Math.min(1, v * 4));
    ul.style.transform = `translateY(${wst * vh * .24}px) translateZ(${-R}px) rotateX(${-5 + pr * 7}deg) rotateZ(${-6 + pr * 3}deg)`;
    for (let i = 0; i < n; i++) {
      const u = i - p, a = u * KAT * (.35 + .65 * w) + pr * 5 - wst * 24, k = Math.cos(a * Math.PI / 180), z = Math.max(0, 1 - Math.abs(u)), q = z * z * (3 - 2 * z);
      const y = u * H * (.135 + Math.abs(pr) * .03) * w;
      li[i].style.transform = `translateY(${y.toFixed(1)}px) rotateY(${a.toFixed(2)}deg) translateZ(${(R + q * H * .16).toFixed(1)}px)`;
      li[i].classList.toggle('tyl', k < 0);
      li[i].style.setProperty('--cien', (k < 0 ? .1 + .25 * -k : (1 - k) * .42).toFixed(3));
    }
    ustaw(p < -.45 ? -1 : Math.max(0, Math.round(p)));
    raf = (p !== c || Math.abs(v) > .0005 || wjazd < 1) ? requestAnimationFrame(klatka) : 0;
  };
  const rusz = () => { if (!raf) { ost = 0; raf = requestAnimationFrame(klatka); } };
  addEventListener('scroll', rusz, { passive: true });
  addEventListener('resize', () => { miary(); rusz(); });
  // przeciąganie w bok kręci słupem
  let x0 = null, ile = 0;
  sc.addEventListener('pointerdown', e => { x0 = e.clientX; ile = 0; });
  addEventListener('pointermove', e => { if (x0 === null) return; const d = e.clientX - x0; x0 = e.clientX; ile += Math.abs(d); if (ile > 6) scrollBy({ top: -d * per / (H * .62), behavior: 'instant' }); });
  for (const z of ['pointerup', 'pointercancel']) addEventListener(z, () => { x0 = null; });
  sc.addEventListener('dragstart', e => e.preventDefault());
  li.forEach((e, i) => e.addEventListener('click', z => { if (ile > 6) z.preventDefault(); else if (i !== akt) { z.preventDefault(); doPoz(i); } }));
  ul.addEventListener('focusin', e => { const i = li.indexOf(e.target.closest('.sl')); if (i >= 0 && i !== akt && e.target.matches(':focus-visible')) doPoz(i, false); });
  gr.addEventListener('click', e => { const k = e.target.dataset.do; if (k) doPoz(li.findIndex(x => x.dataset.grupa === k)); });
  s.querySelector('.slup-b').addEventListener('click', e => { const b = e.target.closest('[data-krok]'); if (b) doPoz(akt + +b.dataset.krok); });
  miary(); p = cel(); st.classList.add('slup--on'); rusz();
})();
