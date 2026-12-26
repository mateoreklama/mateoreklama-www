(() => {
  const t = document.querySelector(".wo-t"); if (!t) return;
  t.hidden = false;
  t.addEventListener("click", (e) => {
    const b = e.target.closest("button"); if (!b) return;
    t.querySelectorAll("button").forEach((x) => {
      x.setAttribute("aria-pressed", String(x === b));
      document.getElementById(x.getAttribute("aria-controls")).toggleAttribute("data-on", x === b);
    });
  });
})();
