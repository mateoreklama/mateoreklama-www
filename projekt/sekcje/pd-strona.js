// Zrzuty w oknie i telefonach same powoli przesuwają się w dół, gdy są na ekranie.
(() => {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const duzy = matchMedia('(min-width: 50.01rem)');
  document.querySelectorAll('.ps-okno,.ps-tel').forEach(el => {
    const im = el.querySelector('img'), okno = el.classList.contains('ps-okno');
    let y = 0, kier = 1, czekaj = 0, t0 = 0, raf = 0, widac = false, stop = false;
    const reczne = () => okno && duzy.matches; // na komputerze okno przewija się scrollTop, więc można przejąć je ręką
    const krok = t => {
      raf = 0; if (!widac || (stop && reczne())) return;
      const dt = Math.min(50, t - t0 || 16); t0 = t;
      const max = im.offsetHeight - el.clientHeight;
      if (t >= czekaj && max > 4) {
        y += kier * dt * (kier > 0 ? .045 : .5);
        if (y >= max) { y = max; kier = -1; czekaj = t + 1500; } else if (y <= 0) { y = 0; kier = 1; czekaj = t + 1500; }
        if (reczne()) el.scrollTop = y; else im.style.transform = `translateY(${-y}px)`;
      }
      raf = requestAnimationFrame(krok);
    };
    const rusz = () => { if (!raf) { t0 = 0; raf = requestAnimationFrame(krok); } };
    if (okno) {
      for (const z of ['wheel', 'pointerdown', 'keydown']) el.addEventListener(z, () => { stop = true; }, { passive: true });
      duzy.addEventListener('change', () => { im.style.transform = ''; el.scrollTop = 0; y = 0; rusz(); });
    }
    setTimeout(() => new IntersectionObserver(w => { widac = w.at(-1).isIntersecting; if (widac) rusz(); }).observe(el), 1200);
  });
})();
