(() => {
  const s = document.querySelector(".wy"); if (!s) return;
  const q = s.querySelector(".wy-q"), k = [...s.querySelectorAll(".wy-k")], od = s.querySelector(".wy-od");
  let a = [];
  const krok = (focus) => {
    k.forEach((el, i) => { el.hidden = i !== a.length; });
    const done = a.length === k.length;
    // sklep rozstrzyga; inaczej większość, remis = WordPress z opieką
    const w = done && (a[2] === "W" || a.filter((x) => x === "W").length >= 2) ? "W" : "H";
    s.querySelectorAll(".wy-r").forEach((r) => { r.hidden = !done || r.dataset.r !== w; });
    od.hidden = !done;
    if (done) s.dataset.poz = w; else delete s.dataset.poz;
    if (focus) (done ? s.querySelector(`.wy-r[data-r="${w}"] h3`) : k[a.length].querySelector("h3")).focus({ preventScroll: true });
  };
  s.querySelector(".wy-por").hidden = true; q.hidden = false; krok(false);
  q.addEventListener("click", (e) => {
    const b = e.target.closest("button"); if (!b) return;
    if (b === od) a = []; else a.push(b.dataset.v);
    krok(true);
  });
})();
