/* MATEO Włącznik: menu, hero, realizacje (z statyczne/main.js; generuje elementor/buduj.py) */
(() => {
  "use strict";

  // Menu: na telefonie pełny ekran z blokadą strony pod spodem, na komputerze panel usług przy „Oferta”
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.getElementById("nav");
  const of = document.querySelector(".mn-of");
  const ddBtn = document.querySelector(".mn-dd");
  const desktop = matchMedia("(min-width: 56.3125rem)");
  const setDd = (open) => {
    if (!ddBtn) return;
    ddBtn.setAttribute("aria-expanded", String(open));
    ddBtn.setAttribute("aria-label", open ? "Ukryj listę usług" : "Pokaż listę usług");
    of.toggleAttribute("data-open", open);
    of.removeAttribute("data-closed");
  };
  if (toggle && nav) {
    const isOpen = () => toggle.getAttribute("aria-expanded") === "true";
    // WordPress: wszystko poza blokiem, w którym siedzi nagłówek
    const pod = () => Array.from(document.querySelectorAll("[data-elementor-type], main, footer")).filter((el) => !el.contains(nav));
    const setOpen = (open) => {
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Zamknij menu" : "Otwórz menu");
      nav.toggleAttribute("data-open", open);
      document.documentElement.classList.toggle("mn-open", open);
      pod().forEach((el) => { el.inert = open; });
      if (open) { nav.scrollTop = 0; setDd(true); } else setDd(false);
    };
    toggle.addEventListener("click", () => { const o = !isOpen(); setOpen(o); if (!o) toggle.focus(); });
    nav.addEventListener("click", (e) => { if (e.target.closest("a") && isOpen()) setOpen(false); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && isOpen()) { setOpen(false); toggle.focus(); } });
    desktop.addEventListener("change", () => setOpen(false));
    addEventListener("pageshow", (e) => { if (e.persisted) setOpen(false); });
  }
  if (ddBtn && of) {
    ddBtn.addEventListener("click", () => setDd(ddBtn.getAttribute("aria-expanded") !== "true"));
    document.addEventListener("pointerdown", (e) => { if (desktop.matches && !e.target.closest(".mn-of")) setDd(false); });
    of.addEventListener("focusout", (e) => { if (desktop.matches && e.relatedTarget && !of.contains(e.relatedTarget)) setDd(false); });
    of.addEventListener("pointerleave", () => of.removeAttribute("data-closed"));
    document.addEventListener("keydown", (e) => {
      if (e.key !== "Escape" || !desktop.matches) return;
      const byl = of.contains(document.activeElement);
      setDd(false); of.setAttribute("data-closed", "");
      if (byl) ddBtn.focus();
    });
  }

  // Obramowanie nagłówka po przewinięciu
  const header = document.querySelector(".site-header");
  if (header) {
    const sentinel = document.createElement("div");
    sentinel.setAttribute("aria-hidden", "true");
    sentinel.style.cssText = "position:absolute;top:0;height:1px;width:1px";
    document.body.prepend(sentinel);
    new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting) header.removeAttribute("data-scrolled");
      else header.setAttribute("data-scrolled", "");
    }).observe(sentinel);
  }
})();

// Hero: szyld na zmianę ze stronami klientów na laptopie i telefonie.
(() => {
  const h = document.getElementById("hero");
  if (h) {
    const sp = h.querySelector(".sp"), strony = Array.from(h.querySelectorAll(".sp-k"));
    const wybor = Array.from(h.querySelectorAll(".px-s button")), pz = h.querySelector(".px-z");
    const redukcja = matchMedia("(prefers-reduced-motion: reduce)").matches;
    const wczytaj = (el) => el.querySelectorAll("img[data-srcset], img[data-src]").forEach((i) => {
      if (i.dataset.srcset) { i.srcset = i.dataset.srcset; i.removeAttribute("data-srcset"); }
      else { i.src = i.dataset.src; i.removeAttribute("data-src"); }
    });
    let krok = 0, nr = -1, www = false, pauza = false, widac = true, fokus = false, gotowe = false, zegar = 0;
    const tlo = () => wczytaj(h.querySelector(".noc"));
    const pokaz = (strona) => {
      www = strona !== null;
      if (www) {
        nr = strona; tlo(); wczytaj(strony[nr]);
        strony.forEach((s, i) => { s.classList.toggle("on", i === nr); s.inert = i !== nr; });
      } else strony.forEach((s) => { s.inert = true; });
      h.dataset.s = www ? "www" : "szyld";
      wybor.forEach((b) => b.setAttribute("aria-pressed", String((b.dataset.p === "www") === www)));
    };
    const plan = () => {
      clearTimeout(zegar);
      if (redukcja || !gotowe || pauza || !widac || fokus || document.hidden) return;
      if (!www) wczytaj(strony[(nr + 1) % strony.length]);
      zegar = setTimeout(() => { h.classList.add("klik"); pokaz(www ? null : (nr + 1) % strony.length); plan(); }, www ? 5000 : 4000);
    };
    const ustawPauze = (p) => {
      pauza = p; pz.toggleAttribute("data-pauza", p);
      pz.setAttribute("aria-label", p ? "Wznów zmianę" : "Zatrzymaj zmianę");
      plan();
    };
    wybor.forEach((b) => b.addEventListener("click", () => {
      h.classList.add("klik");
      if ((b.dataset.p === "www") !== www) pokaz(www ? null : (nr + 1) % strony.length);
      ustawPauze(true);
    }));
    pz.addEventListener("click", () => ustawPauze(!pauza));
    h.addEventListener("focusin", (e) => { fokus = e.target.matches(":focus-visible"); plan(); });
    h.addEventListener("focusout", (e) => { if (!h.contains(e.relatedTarget)) { fokus = false; plan(); } });
    document.addEventListener("visibilitychange", plan);
    new IntersectionObserver(([en]) => { widac = en.isIntersecting; plan(); }, { threshold: 0.2 }).observe(h);
    const start = () => { gotowe = true; tlo(); wczytaj(strony[0]); plan(); };
    if (document.readyState === "complete") start(); else addEventListener("load", start, { once: true });
  }
  // Rząd realizacji przesuwa się przewijaniem: fokus z klawiatury przewija stronę do właściwego okna.
  const re = document.querySelector(".re"), rz = document.querySelector(".re-rzad");
  if (re && rz) rz.addEventListener("focusin", (e) => {
    if (!e.target.matches(":focus-visible")) return;
    const li = e.target.closest("li");
    // Telefon i brak przypięcia: zwykłe przewijanie rzędu w bok.
    if (getComputedStyle(rz).animationName === "none") { li.scrollIntoView({ block: "nearest", inline: "start" }); return; }
    const max = rz.scrollWidth - innerWidth;
    const p = Math.min(1, Math.max(0, (li.offsetLeft - innerWidth / 3) / max));
    const dl = re.offsetHeight - innerHeight;
    scrollTo({ top: re.getBoundingClientRect().top + scrollY + dl * (0.04 + 0.92 * p), behavior: "instant" });
  });
})();

