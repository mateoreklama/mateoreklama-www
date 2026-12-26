(() => {
  const f = document.querySelector("form.pf--brief"); if (!f) return;
  const k = [...f.querySelectorAll(".pf-krok")], post = f.querySelector(".pf-post"), nav = f.querySelector(".pf-nav"), sum = f.querySelector(".pf-sum");
  const wst = nav.querySelector(".pf-wst"), dal = nav.querySelector(".pf-dal");
  let i = 0;
  const lampy = document.querySelectorAll(".pg-lm li");
  const podsumuj = () => {
    const dane = new Map();
    for (const el of f.elements) {
      if (!el.name || ["form", "t", "website", "consent"].includes(el.name) || !el.value || ((el.type === "radio" || el.type === "checkbox") && !el.checked)) continue;
      const lab = el.closest("fieldset")?.querySelector("legend") || f.querySelector(`label[for="${el.id}"]`);
      const nazwa = lab.firstChild.textContent.trim();
      dane.set(nazwa, dane.has(nazwa) ? `${dane.get(nazwa)}, ${el.value}` : el.value);
    }
    sum.textContent = "";
    dane.forEach((v, n) => { const dt = document.createElement("dt"), dd = document.createElement("dd"); dt.textContent = n; dd.textContent = v; sum.append(dt, dd); });
    sum.hidden = !dane.size;
  };
  const pokaz = (n, focus) => {
    i = n;
    k.forEach((el, j) => { el.hidden = j !== i; });
    wst.hidden = i === 0; dal.hidden = i === k.length - 1;
    post.dataset.k = String(i + 1); post.querySelector("span").textContent = `Krok ${i + 1} z ${k.length}`;
    lampy.forEach((l, j) => { l.toggleAttribute("data-off", j > i); });
    if (i === k.length - 1) podsumuj();
    if (focus) { const h = k[i].querySelector("h3"); h.focus({ preventScroll: true }); post.scrollIntoView({ block: "start" }); }
  };
  const zle = (el) => [...el.querySelectorAll("input,textarea")].find((x) => !x.checkValidity());
  const dalej = () => { const b = zle(k[i]); if (b) b.reportValidity(); else if (i < k.length - 1) pokaz(i + 1, true); };
  f.noValidate = true;
  dal.addEventListener("click", dalej);
  wst.addEventListener("click", () => pokaz(i - 1, true));
  // przed obsługą wysyłki z main.js: Enter przechodzi dalej, braki cofają do właściwego kroku
  f.addEventListener("submit", (e) => {
    const n = k.findIndex((el) => zle(el));
    if (i === k.length - 1 && n === -1) return;
    e.preventDefault(); e.stopImmediatePropagation();
    if (i < k.length - 1) dalej(); else { pokaz(n, true); zle(k[n]).reportValidity(); }
  }, true);
  f.addEventListener("reset", () => { sum.textContent = ""; sum.hidden = true; });
  k.forEach((el) => el.addEventListener("change", () => { if (i === k.length - 1) podsumuj(); }));
  post.hidden = false; nav.hidden = false; pokaz(0, false);
})();
