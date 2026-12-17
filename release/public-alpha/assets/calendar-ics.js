/* Progressive year selector for the liturgy and scripture .ics calendar pages.
   All yearly sections remain present in the static HTML when JavaScript is off. */
(() => {
  "use strict";

  function enhanceCalendarHub() {
    const toolbar = document.querySelector("[data-ics-toolbar]");
    const panels = Array.from(document.querySelectorAll(".ics-year-panel[data-ics-year]"));
    if (!toolbar || !panels.length || toolbar.dataset.enhanced) return;

    const select = toolbar.querySelector("[data-ics-select]");
    const prevBtn = toolbar.querySelector("[data-ics-prev]");
    const nextBtn = toolbar.querySelector("[data-ics-next]");
    const pills = Array.from(toolbar.querySelectorAll("[data-ics-pill]"));
    const status = toolbar.querySelector("[data-ics-status]");
    const spanish = document.documentElement?.lang === "es-US";
    const counterparts = document.querySelectorAll('.language-switch a[hreflang]:not([aria-current])');

    const years = panels.map(panel => panel.dataset.icsYear).filter(Boolean);
    if (!years.length) return;
    const yearSet = new Set(years);
    const firstYear = Number(years[0]);
    const lastYear = Number(years[years.length - 1]);

    function defaultYear() {
      const now = new Date().getFullYear();
      if (Number.isFinite(now)) {
        const clamped = String(Math.min(lastYear, Math.max(firstYear, now)));
        if (yearSet.has(clamped)) return clamped;
      }
      return years[0];
    }

    function readRequestedYear() {
      const hash = (window.location.hash || "").replace(/^#/, "");
      if (hash) {
        const hashParams = new URLSearchParams(hash);
        const hYear = hashParams.get("year");
        if (hYear === "all" || (hYear && yearSet.has(hYear))) return hYear;
        const m = /^year-(\d{4})$/.exec(hash);
        if (m && yearSet.has(m[1])) return m[1];
      }
      const searchParams = new URLSearchParams(window.location.search || "");
      const qYear = searchParams.get("year");
      if (qYear === "all" || (qYear && yearSet.has(qYear))) return qYear;
      return null;
    }

    let current = readRequestedYear() || defaultYear();

    function apply(choice, { updateHash = false } = {}) {
      const valid = choice === "all" || yearSet.has(choice) ? choice : defaultYear();
      current = valid;
      const showAll = valid === "all";
      for (const panel of panels) {
        panel.hidden = !showAll && panel.dataset.icsYear !== valid;
      }
      if (select && select.value !== valid) {
        select.value = valid;
      }
      for (const pill of pills) {
        const active = pill.dataset.icsPill === valid;
        pill.setAttribute("aria-pressed", String(active));
        pill.classList.toggle("is-active", active);
      }
      if (prevBtn) {
        prevBtn.disabled = showAll || years.indexOf(valid) <= 0;
      }
      if (nextBtn) {
        nextBtn.disabled = showAll || years.indexOf(valid) >= years.length - 1;
      }
      if (status) {
        if (spanish) {
          status.textContent = showAll
            ? `Se muestran todos los años (${firstYear}–${lastYear}).`
            : `Se muestran los calendarios de ${valid}.`;
        } else {
          status.textContent = showAll
            ? `Showing all years (${firstYear}–${lastYear}).`
            : `Showing ${valid} calendars.`;
        }
      }
      for (const link of counterparts) {
        if (!link.querySelector(".planned-tag")) link.hash = "year=" + valid;
      }
      if (updateHash && window.history && typeof window.history.replaceState === "function") {
        const nextHash = "#year=" + encodeURIComponent(valid);
        if (window.location.hash !== nextHash) {
          window.history.replaceState(null, "", window.location.pathname + window.location.search + nextHash);
        }
      }
    }

    if (select) {
      select.addEventListener("change", () => apply(select.value, { updateHash: true }));
    }
    if (prevBtn) {
      prevBtn.addEventListener("click", () => {
        const idx = years.indexOf(current);
        if (idx > 0) apply(years[idx - 1], { updateHash: true });
      });
    }
    if (nextBtn) {
      nextBtn.addEventListener("click", () => {
        const idx = years.indexOf(current);
        if (idx >= 0 && idx < years.length - 1) apply(years[idx + 1], { updateHash: true });
      });
    }
    for (const pill of pills) {
      pill.addEventListener("click", () => apply(pill.dataset.icsPill, { updateHash: true }));
    }
    window.addEventListener("hashchange", () => {
      const requested = readRequestedYear();
      if (requested && requested !== current) apply(requested, { updateHash: false });
    });

    toolbar.hidden = false;
    toolbar.dataset.enhanced = "true";
    apply(current, { updateHash: false });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", enhanceCalendarHub, { once: true });
  } else {
    enhanceCalendarHub();
  }
})();
