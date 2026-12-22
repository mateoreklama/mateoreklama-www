/* Pakiet premium (GSAP + ScrollTrigger + SplitText + Lenis, lokalnie z assets/js/vendor/).
   Loader: nic nie robi przy prefers-reduced-motion; biblioteki ładuje dopiero po zdarzeniu load (LCP i TBT bez zmian),
   a strona ma pełny statyczny pierwszy kadr i działa bez tego pliku. */
(() => {
  "use strict";
  // Krytyczny CSS wzorów: pełny arkusz włączamy po renderze (także przy reduced motion, więc przed wyjściem niżej)
  document.querySelectorAll("link[data-full-css]").forEach((l) => { l.media = "all"; });
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const cur = document.currentScript;
  if (!cur || !cur.src) return;
  const base = cur.src.replace(/premium\.js.*$/, "vendor/");
  const load = (f) => new Promise((ok, no) => { const s = document.createElement("script"); s.src = base + f; s.onload = ok; s.onerror = no; document.head.appendChild(s); });
  const idle = (fn) => ("requestIdleCallback" in window ? requestIdleCallback(fn, { timeout: 1800 }) : setTimeout(fn, 400));
  const start = async () => {
    try {
      await load("gsap.min.js");
      await load("ScrollTrigger.min.js");
      await load("SplitText.min.js");
      await load("lenis.min.js");
    } catch (e) { return; }
    idle(init);
  };
  const poLoad = () => { if (document.readyState === "complete") idle(start); else addEventListener("load", () => idle(start), { once: true }); };
  // Wzór stolarz: cały ruch GSAP zależy od przewijania, więc biblioteki wchodzą dopiero przy pierwszym ruchu odwiedzającego (mniej blokowania na starcie)
  if (document.querySelector(".wcz-hero, .wcz-glowa, .wcz-fh, .wcz-oh, .wcz-fg")) {
    const ev = ["scroll", "wheel", "pointermove", "pointerdown", "touchstart", "keydown"];
    const go = () => { ev.forEach((e) => removeEventListener(e, go)); poLoad(); };
    ev.forEach((e) => addEventListener(e, go, { passive: true }));
  } else poLoad();

  function init() {
    const gsap = window.gsap;
    gsap.registerPlugin(window.ScrollTrigger, window.SplitText);
    const ST = window.ScrollTrigger;
    const header = document.querySelector(".site-header");
    const headH = () => (header && header.offsetHeight < 200 ? header.offsetHeight : 0);
    document.documentElement.classList.add("p-on");

    // Płynne przewijanie (Lenis) tylko na urządzeniach z myszą; na dotyku zostaje natywne przewijanie (bez szarpania)
    const dotyk = window.matchMedia("(pointer: coarse)").matches;
    ST.config({ ignoreMobileResize: true });
    if (!dotyk) {
      const lenis = new window.Lenis({ lerp: 0.1, smoothWheel: true });
      lenis.on("scroll", ST.update);
      gsap.ticker.add((t) => lenis.raf(t * 1000));
      gsap.ticker.lagSmoothing(0);
      const nav = document.getElementById("nav");
      if (nav) nav.setAttribute("data-lenis-prevent", "");
      document.addEventListener("click", (e) => {
        const a = e.target.closest && e.target.closest('a[href*="#"]');
        if (!a || !a.hash || a.pathname !== location.pathname) return;
        const t = document.querySelector(a.hash);
        if (!t) return;
        e.preventDefault();
        lenis.scrollTo(t, { offset: -(headH() + 8), duration: 1.4 });
        history.pushState(null, "", a.hash);
      });
    }

    // Wzór stolarz: moment wejścia do szafy
    document.querySelectorAll(".wcz-we").forEach((sec) => {
      const q = (s) => sec.querySelector(s);
      const tl = gsap.timeline({ scrollTrigger: { trigger: sec, start: () => "top " + headH(), end: "bottom bottom", scrub: 0.4, invalidateOnRefresh: true } });
      tl.fromTo(q(".wcz-dr--l"), { rotateY: 0 }, { rotateY: -116, ease: "power1.inOut", duration: 0.59 }, 0)
        .fromTo(q(".wcz-dr--p"), { rotateY: 0 }, { rotateY: 116, ease: "power1.inOut", duration: 0.59 }, 0)
        .fromTo(q(".wcz-we__zoom"), { scale: 1 }, { scale: 1.95, ease: "power1.in", duration: 0.62 }, 0.38)
        .fromTo(q(".wcz-we__in img"), { scale: 1.2 }, { scale: 1, ease: "none", duration: 1 }, 0)
        .fromTo(q("h2"), { autoAlpha: 0, y: 30 }, { autoAlpha: 1, y: 0, ease: "none", duration: 0.21 }, 0.34);
    });
    // Wzór stolarz: proces, fronty otwierają się po kolei (szeroki ekran przypięty, telefon każda klapa osobno)
    gsap.matchMedia().add("(min-width: 56.3125rem)", () => {
      document.querySelectorAll(".wcz-pc").forEach((sec) => {
        gsap.fromTo(sec.querySelectorAll(".wcz-pc__front"), { rotateY: 0 }, { rotateY: -96, ease: "power1.inOut", stagger: 0.7,
          scrollTrigger: { trigger: sec, start: () => "top " + headH(), end: "bottom bottom", scrub: 0.4, invalidateOnRefresh: true } });
      });
    });
    gsap.matchMedia().add("(max-width: 56.25rem)", () => {
      document.querySelectorAll(".wcz-pc__front").forEach((el) => {
        gsap.fromTo(el, { rotateX: 0 }, { rotateX: 90, ease: "none", scrollTrigger: { trigger: el.parentElement, start: "top 75%", end: "top 40%", scrub: true } });
      });
    });
    // Wzór stolarz: przekrój szafki, warstwy rozsuwają się przy przewijaniu
    document.querySelectorAll(".wcz-pk").forEach((sec) => {
      const w = sec.querySelectorAll(".wcz-pk__w");
      gsap.from(w, { xPercent: (i) => Number(w[i].dataset.x || 0), yPercent: (i) => Number(w[i].dataset.y || 0), ease: "none",
        scrollTrigger: { trigger: sec.querySelector(".wcz-pk__rys"), start: "top 85%", end: "center 45%", scrub: 0.4 } });
    });
    // Firmowa: druga szafa składa się przy przewijaniu
    document.querySelectorAll(".wcz-zl").forEach((sec) => {
      gsap.fromTo(sec.querySelector(".wcz-sc"), { "--p": 0, "--dz": 0 }, { "--p": 1, "--dz": 58, ease: "none",
        scrollTrigger: { trigger: sec, start: () => "top " + headH(), end: "bottom bottom", scrub: 0.4, invalidateOnRefresh: true } });
    });
    // One page: wiór rozwija kroki
    document.querySelectorAll(".wcz-wr1__tor").forEach((tor) => {
      const os = window.matchMedia("(min-width: 56.3125rem)").matches;
      const st = { trigger: tor, start: "top 85%", end: os ? "top 30%" : "bottom 80%", scrub: 0.4, invalidateOnRefresh: true };
      const w = tor.querySelector(".wcz-wr1__wstega"), r = tor.querySelector(".wcz-wr1__rolka");
      gsap.fromTo(w, { clipPath: os ? "inset(-20px 100% -60px 0%)" : "inset(0% 0% 100% 0%)" }, { clipPath: os ? "inset(-20px 0% -60px 0%)" : "inset(0% 0% 0% 0%)", ease: "none", scrollTrigger: st });
      gsap.fromTo(r, os ? { x: () => -(tor.offsetWidth - r.offsetWidth) } : { y: () => -(tor.offsetHeight - r.offsetHeight) }, { x: 0, y: 0, ease: "none", scrollTrigger: { ...st } });
    });
    addEventListener("load", () => ST.refresh(), { once: true });

    // Hero: zdjęcie i znak firmy przesuwają się z różną prędkością
    const hero = document.querySelector(".hpl");
    if (hero) {
      gsap.timeline({ scrollTrigger: { trigger: hero, start: "top top", end: "bottom top", scrub: true } })
        .to(".hpl__img", { yPercent: 8, ease: "none" }, 0)
        .to(".hpl__znak", { yPercent: dotyk ? 0 : -18, ease: "none" }, 0)
        .to(".hpl__side", { yPercent: dotyk ? 0 : -30, ease: "none" }, 0);
    }

    // Zdanie otwierające: słowa zmieniają kolor od szarego do pełnego przy przewijaniu (tekst zawsze czytelny)
    document.fonts.ready.then(() => {
      document.querySelectorAll(".wst__h2").forEach((h) => {
        const cs = getComputedStyle(h);
        const from = cs.getPropertyValue("--tekst-2").trim() || "#44585a";
        const to = cs.color;
        const sp = window.SplitText.create(h, { type: "words" });
        gsap.fromTo(sp.words, { color: from }, { color: to, ease: "none", stagger: 0.12,
          scrollTrigger: { trigger: h, start: "top 82%", end: "bottom 50%", scrub: true } });
      });
      ST.refresh();
    });

    // Kadr pełny: ramka rośnie do całego ekranu (przypięcie, tylko szeroki ekran)
    gsap.matchMedia().add("(min-width: 56.3125rem)", () => {
      document.querySelectorAll(".kad").forEach((sec) => {
        const fr = sec.querySelector(".kad__ramka");
        const im = sec.querySelector(".kad__img img");
        if (!fr) return;
        sec.classList.add("is-pin");
        const tl = gsap.timeline({ scrollTrigger: { trigger: sec, start: () => "top " + headH(), end: "+=90%", pin: true, scrub: 0.5, anticipatePin: 1 } });
        tl.fromTo(fr, { clipPath: "inset(14% 26% 14% 26%)" }, { clipPath: "inset(0% 0% 0% 0%)", ease: "none" }, 0)
          .fromTo(im, { scale: 1.25 }, { scale: 1, ease: "none" }, 0)
          .fromTo(".kad__t", { yPercent: 40, autoAlpha: 0 }, { yPercent: 0, autoAlpha: 1, ease: "none", duration: 0.5 }, 0.5);
      });
      return () => document.querySelectorAll(".kad").forEach((s) => s.classList.remove("is-pin"));
    });

    // Wizyta: sekcja przypięta, kroki przesuwają się w poziomie (tylko szeroki ekran, na telefonie natywny przewijany pas)
    const mm = gsap.matchMedia();
    mm.add("(min-width: 56.3125rem)", () => {
      document.querySelectorAll(".wiz").forEach((sec) => {
        const track = sec.querySelector(".wiz__track");
        const bar = sec.querySelector(".wiz__bar i");
        if (!track) return;
        sec.classList.add("is-pin");
        const dist = () => Math.max(0, track.scrollWidth - sec.clientWidth);
        gsap.to(track, { x: () => -dist(), ease: "none",
          scrollTrigger: { trigger: sec, start: () => "top " + headH(), end: () => "+=" + dist(), pin: true, scrub: 0.6, invalidateOnRefresh: true, anticipatePin: 1,
            onUpdate: (self) => { if (bar) bar.style.transform = "scaleX(" + self.progress.toFixed(3) + ")"; } } });
      });
      return () => document.querySelectorAll(".wiz").forEach((s) => s.classList.remove("is-pin"));
    });
  }
})();
