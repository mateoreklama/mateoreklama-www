/* MATEOREKLAMA static starter — main.js (bez bibliotek, ładowany z defer) */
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
    const pod = () => document.querySelectorAll("main, footer");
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

  // Delikatne pojawianie się sekcji
  const items = document.querySelectorAll("[data-reveal]");
  if (items.length && "IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) { entry.target.classList.add("is-visible"); io.unobserve(entry.target); }
      });
    }, { rootMargin: "0px 0px -10% 0px" });
    items.forEach((el) => io.observe(el));
  }

  // Rzut mieszkania: przyciski pomieszczeń przełączają panel z usługami (bez JS wszystkie panele są widoczne)
  document.querySelectorAll(".pm").forEach((sec) => {
    const rooms = sec.querySelectorAll(".pm__room");
    const infos = sec.querySelectorAll(".pm__info");
    rooms.forEach((btn) => btn.addEventListener("click", () => {
      rooms.forEach((b) => b.setAttribute("aria-pressed", b === btn ? "true" : "false"));
      infos.forEach((i) => { if (i.id === btn.getAttribute("aria-controls")) i.setAttribute("data-aktywny", ""); else i.removeAttribute("data-aktywny"); });
    }));
  });

  // Wzory: linki tel: i mailto: w demo mają href="#" data-demo, nie otwierają dialera ani poczty.
  document.addEventListener("click", (ev) => { const a = ev.target.closest && ev.target.closest("a[data-demo]"); if (a) ev.preventDefault(); });
  document.addEventListener("submit", (ev) => { const f = ev.target.closest && ev.target.closest("form[data-demo]"); if (!f) return; ev.preventDefault(); const st = f.querySelector(".kf__stat"); if (st) st.textContent = "To wzór strony: formularz nie wysyła danych."; });

  // Realizacje: filtr po usłudze (bez JS widać wszystkie kafle)
  document.querySelectorAll(".rm").forEach((sec) => {
    const btns = sec.querySelectorAll(".rm__f");
    const grid = sec.querySelector(".rm__grid");
    const tiles = sec.querySelectorAll(".rm__tile");
    btns.forEach((b) => b.addEventListener("click", () => {
      const f = b.dataset.f;
      btns.forEach((x) => x.setAttribute("aria-pressed", x === b ? "true" : "false"));
      tiles.forEach((t) => { t.hidden = f !== "all" && t.dataset.u !== f; });
      if (f === "all") grid.removeAttribute("data-filtered"); else grid.setAttribute("data-filtered", "");
    }));
  });

  // Przewijana lista (oferta): mysz przeciąga, strzałki przesuwają o kartę, palec i klawiatura działają natywnie (overflow + scroll-snap)
  document.querySelectorAll(".op__track").forEach((track) => {
    const cards = () => Array.from(track.children);
    const padLeft = () => parseFloat(getComputedStyle(track).scrollPaddingLeft) || 0;
    const smooth = matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";
    const snapLeft = (li) => li.getBoundingClientRect().left - track.getBoundingClientRect().left + track.scrollLeft - padLeft();
    const nearest = () => cards().reduce((a, li) => (Math.abs(snapLeft(li) - track.scrollLeft) < Math.abs(snapLeft(a) - track.scrollLeft) ? li : a));
    const btns = document.querySelectorAll('.op__btn[aria-controls="' + track.id + '"]');
    const sync = () => btns.forEach((b) => { b.disabled = Number(b.dataset.op) < 0 ? track.scrollLeft < 4 : track.scrollLeft > track.scrollWidth - track.clientWidth - 4; });
    btns.forEach((b) => b.addEventListener("click", () => {
      const list = cards(); const i = list.indexOf(nearest()) + Number(b.dataset.op);
      track.scrollTo({ left: snapLeft(list[Math.max(0, Math.min(list.length - 1, i))]), behavior: smooth });
    }));
    track.addEventListener("scroll", () => requestAnimationFrame(sync), { passive: true });
    addEventListener("resize", sync); sync();
    let down = false, moved = false, x0 = 0, left0 = 0, id = 0;
    track.addEventListener("pointerdown", (e) => {
      if (e.pointerType !== "mouse" || e.button !== 0) return;
      down = true; moved = false; x0 = e.clientX; left0 = track.scrollLeft; id = e.pointerId;
    });
    track.addEventListener("pointermove", (e) => {
      if (!down) return;
      const dx = e.clientX - x0;
      if (!moved && Math.abs(dx) > 5) { moved = true; track.setAttribute("data-drag", ""); track.setPointerCapture(id); }
      if (moved) track.scrollLeft = left0 - dx;
    });
    const end = () => {
      if (!down) return; down = false;
      if (!moved) return;
      track.scrollTo({ left: snapLeft(nearest()), behavior: smooth });
      setTimeout(() => track.removeAttribute("data-drag"), smooth === "auto" ? 0 : 450);
    };
    track.addEventListener("pointerup", end); track.addEventListener("pointercancel", end);
    track.addEventListener("click", (e) => { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
    track.addEventListener("dragstart", (e) => e.preventDefault());
  });

  // Karta zabiegów: najechanie, fokus lub przewinięcie do wiersza zmienia zdjęcie (bez JS widać pierwsze)
  document.querySelectorAll(".zab").forEach((sec) => {
    const rows = Array.from(sec.querySelectorAll(".zab__row"));
    const phs = Array.from(sec.querySelectorAll(".zab__ph"));
    const set = (i) => { rows.forEach((r, j) => r.toggleAttribute("data-aktywny", j === i)); phs.forEach((p, j) => p.toggleAttribute("data-aktywny", j === i)); };
    rows.forEach((r, i) => {
      r.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") set(i); });
      r.addEventListener("focusin", () => set(i));
    });
    if ("IntersectionObserver" in window) {
      const io = new IntersectionObserver((es) => es.forEach((en) => { if (en.isIntersecting) set(rows.indexOf(en.target)); }), { rootMargin: "-42% 0px -42% 0px" });
      rows.forEach((r) => io.observe(r));
    }
  });

  // Rok w stopce
  document.querySelectorAll("[data-year]").forEach((el) => { el.textContent = String(new Date().getFullYear()); });

  // Efekty z baza/efekty.css, tylko mysz i bez ograniczonego ruchu
  const fine = matchMedia("(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)").matches;
  if (fine) {
    // Przycisk przyciągany do kursora: .e-magnes
    document.querySelectorAll(".e-magnes").forEach((el) => {
      el.addEventListener("pointermove", (e) => {
        const r = el.getBoundingClientRect();
        el.style.translate = `${(e.clientX - r.left - r.width / 2) * 0.25}px ${(e.clientY - r.top - r.height / 2) * 0.35}px`;
      });
      el.addEventListener("pointerleave", () => { el.style.translate = ""; });
    });
    // Podgląd zdjęcia przy kursorze: lista .e-podglad z elementami [data-foto="/assets/img/x-480.webp"]
    document.querySelectorAll(".e-podglad").forEach((list) => {
      const box = document.createElement("div");
      box.className = "e-podglad-foto"; box.setAttribute("aria-hidden", "true");
      const img = new Image(); img.alt = ""; img.decoding = "async"; box.append(img); document.body.append(box);
      list.querySelectorAll("[data-foto]").forEach((it) => {
        it.addEventListener("pointerenter", () => { img.src = it.dataset.foto; box.classList.add("is-on"); });
        it.addEventListener("pointerleave", () => box.classList.remove("is-on"));
      });
      list.addEventListener("pointermove", (e) => { box.style.setProperty("--mx", e.clientX); box.style.setProperty("--my", e.clientY); });
    });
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

// Formularze: token antyspamowy z kontakt.php i wysyłka bez przeładowania.
(() => {
  const forms = document.querySelectorAll("form.pf");
  forms.forEach((f) => {
    const st = f.querySelector(".pf-st"), btn = f.querySelector("button[type=submit]");
    const blad = "Nie udało się wysłać formularza. Napisz na biuro@mateoreklama.pl albo zadzwoń: 507 513 486.";
    const token = () => fetch("/kontakt.php?token=1", { headers: { Accept: "application/json" } }).then((r) => r.json()).then((d) => { f.elements.t.value = d.t || ""; }).catch(() => {});
    token();
    f.addEventListener("submit", async (e) => {
      e.preventDefault();
      btn.disabled = true; st.textContent = "Wysyłam…";
      try {
        const r = await fetch(f.action, { method: "POST", body: new FormData(f), headers: { Accept: "application/json" } });
        const d = await r.json();
        if (d.ok) { f.reset(); st.textContent = "Dziękujemy, wiadomość wysłana. Odezwiemy się."; token(); }
        else st.textContent = d.message ? d.message + " biuro@mateoreklama.pl" : Object.values(d.errors || {}).join(" ") || blad;
      } catch { st.textContent = blad; }
      btn.disabled = false;
    });
  });
})();
