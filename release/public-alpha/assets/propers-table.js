/* Progressive Lectionary cycle filter and collapsible empty-streak bands for
   the 1962 and postconciliar propers catalogue tables. Every celebration and
   link stays present in the static HTML when JavaScript is off or in print. */
(() => {
  "use strict";

  const MIN_GAP = 5;
  const VALID_CYCLES = new Map([
    ["all", "all"],
    ["a", "A"],
    ["b", "B"],
    ["c", "C"],
  ]);

  function fill(template, values) {
    return String(template || "").replace(/\{([a-z_]+)\}/g, (_, key) =>
      Object.prototype.hasOwnProperty.call(values, key) ? String(values[key]) : ""
    );
  }

  function rowTitle(row) {
    const strong = row.querySelector("td > strong");
    if (strong) return strong.textContent.trim();
    const cells = row.querySelectorAll("td");
    const target = cells.length > 4 ? cells[1] : cells[0];
    return target ? target.textContent.trim() : "";
  }

  function clearGapSummaries(tbody) {
    for (const summary of tbody.querySelectorAll("tr.catalogue-gap-summary")) {
      summary.remove();
    }
    for (const row of tbody.querySelectorAll("tr[data-gap-hidden]")) {
      row.hidden = false;
      row.removeAttribute("data-gap-hidden");
    }
  }

  function buildGapSummaries(table) {
    const tbody = table.tBodies[0];
    if (!tbody) return;
    clearGapSummaries(tbody);

    const gapLabelTpl = table.dataset.gapLabel || "{count} planned celebrations";
    const gapShowTpl = table.dataset.gapShow || "Show {count}";
    const gapHideText = table.dataset.gapHide || "Hide";
    const colspan = table.tHead?.rows[0]?.cells.length || 4;

    const allRows = Array.from(tbody.rows);
    const celebrationRows = allRows.filter(
      row => !row.classList.contains("catalogue-season") && !row.classList.contains("catalogue-gap-summary")
    );
    const seasonHeaders = new Map();
    for (const row of allRows) {
      if (row.classList.contains("catalogue-season") && row.dataset.season) {
        seasonHeaders.set(row.dataset.season, row);
      }
    }

    // Track whether every celebration in each season is currently absent.
    const seasonAllAbsent = new Map();
    for (const seasonKey of seasonHeaders.keys()) {
      const members = celebrationRows.filter(row => row.dataset.season === seasonKey);
      seasonAllAbsent.set(
        seasonKey,
        members.length > 0 && members.every(row => row.classList.contains("catalogue-row-absent"))
      );
    }

    const runs = [];
    let current = [];
    for (const row of celebrationRows) {
      if (row.classList.contains("catalogue-row-absent")) {
        if (current.length) {
          const prevSeason = current[current.length - 1].dataset.season || "";
          const curSeason = row.dataset.season || "";
          const canMerge =
            prevSeason === curSeason ||
            (Boolean(seasonAllAbsent.get(prevSeason)) && Boolean(seasonAllAbsent.get(curSeason)));
          if (!canMerge) {
            if (current.length >= MIN_GAP) runs.push(current);
            current = [];
          }
        }
        current.push(row);
      } else {
        if (current.length >= MIN_GAP) runs.push(current);
        current = [];
      }
    }
    if (current.length >= MIN_GAP) runs.push(current);

    for (const run of runs) {
      const runSet = new Set(run);
      const foldedSeasons = [];
      const foldedSeasonKeys = new Set();
      for (const [seasonKey, header] of seasonHeaders.entries()) {
        if (!seasonAllAbsent.get(seasonKey)) continue;
        const members = celebrationRows.filter(row => row.dataset.season === seasonKey);
        if (members.every(row => runSet.has(row))) {
          foldedSeasons.push(header);
          foldedSeasonKeys.add(seasonKey);
        }
      }

      // Build range text in exact document order so season names and individual
      // celebration ranges always follow the liturgical calendar.
      const rangeParts = [];
      const seenSeasons = new Set();
      let outsideChunk = [];
      const flushOutside = () => {
        if (!outsideChunk.length) return;
        const first = rowTitle(outsideChunk[0]);
        const last = rowTitle(outsideChunk[outsideChunk.length - 1]);
        rangeParts.push(first === last ? first : `${first} – ${last}`);
        outsideChunk = [];
      };
      for (const row of run) {
        const sKey = row.dataset.season || "";
        if (foldedSeasonKeys.has(sKey)) {
          flushOutside();
          if (!seenSeasons.has(sKey)) {
            seenSeasons.add(sKey);
            const name = seasonHeaders.get(sKey)?.querySelector(".catalogue-season-name")?.textContent.trim();
            if (name) rangeParts.push(name);
          }
        } else {
          outsideChunk.push(row);
        }
      }
      flushOutside();
      const rangeText = rangeParts.join(" · ");
      const count = run.length;

      const summary = document.createElement("tr");
      summary.className = "catalogue-gap-summary";
      summary.dataset.gapExpanded = "false";

      const td = document.createElement("td");
      td.colSpan = colspan;

      const inner = document.createElement("div");
      inner.className = "catalogue-gap-summary__inner";

      const rangeEl = document.createElement("span");
      rangeEl.className = "catalogue-gap-summary__range";
      rangeEl.textContent = rangeText;

      const countEl = document.createElement("span");
      countEl.className = "catalogue-gap-summary__count";
      countEl.textContent = fill(gapLabelTpl, { count });

      const button = document.createElement("button");
      button.type = "button";
      button.className = "catalogue-gap-toggle";
      button.setAttribute("aria-expanded", "false");
      button.textContent = fill(gapShowTpl, { count });

      inner.append(rangeEl, countEl, button);
      td.append(inner);
      summary.append(td);

      const foldedElements = [...foldedSeasons, ...run];
      const anchor = foldedSeasons.length && foldedSeasons[0].compareDocumentPosition(run[0]) & Node.DOCUMENT_POSITION_FOLLOWING
        ? foldedSeasons[0]
        : run[0];
      tbody.insertBefore(summary, anchor);

      for (const el of foldedElements) {
        el.hidden = true;
        el.dataset.gapHidden = "true";
      }

      button.addEventListener("click", () => {
        const expanded = summary.dataset.gapExpanded === "true";
        const next = !expanded;
        summary.dataset.gapExpanded = String(next);
        summary.classList.toggle("is-expanded", next);
        button.setAttribute("aria-expanded", String(next));
        button.textContent = next ? gapHideText : fill(gapShowTpl, { count });
        for (const el of foldedElements) {
          el.hidden = !next;
          if (next) el.removeAttribute("data-gap-hidden");
          else el.dataset.gapHidden = "true";
        }
      });
    }
  }

  function enhanceCycleFilter(table, bar) {
    const tbody = table.tBodies[0];
    if (!tbody) return;

    const buttons = Array.from(bar.querySelectorAll("[data-cycle-choice]"));
    const status = bar.querySelector("[data-propers-cycle-status]");
    const notice = bar.querySelector("[data-propers-cycle-notice]");
    const counterparts = Array.from(
      document.querySelectorAll(".language-switch a[hreflang]:not([aria-current])")
    );
    const celebrationRows = Array.from(tbody.rows).filter(
      row => !row.classList.contains("catalogue-season") && !row.classList.contains("catalogue-gap-summary")
    );
    const seasonHeaders = Array.from(tbody.querySelectorAll("tr.catalogue-season[data-season]"));
    const totalRows = celebrationRows.length;
    const cycleWord = bar.dataset.cycleLabel || "Year";
    const plannedWord = bar.dataset.planned || "Planned";
    const otherTpl = bar.dataset.otherAvailable || "Available in {cycles}";
    const seasonCountTpl = table.dataset.seasonCount || "{published} of {total} published";

    function syncCounterparts(choice) {
      for (const link of counterparts) {
        if (link.querySelector(".planned-tag")) continue;
        try {
          const url = new URL(link.getAttribute("href"), window.location.href);
          if (choice === "all") url.searchParams.delete("cycle");
          else url.searchParams.set("cycle", choice.toLowerCase());
          const rawHref = link.getAttribute("href") || "";
          const base = rawHref.split(/[?#]/, 1)[0];
          link.setAttribute("href", base + url.search + url.hash);
        } catch (_) {
          /* Leave non-standard hrefs intact. */
        }
      }
    }

    function apply(choice, { updateUrl = false, clearNotice = true } = {}) {
      const normalized = VALID_CYCLES.get(String(choice || "all").toLowerCase()) || "all";
      table.dataset.activeCycle = normalized;

      if (clearNotice && notice) {
        notice.hidden = true;
        notice.textContent = "";
      }

      for (const button of buttons) {
        const active = button.dataset.cycleChoice === normalized;
        button.setAttribute("aria-pressed", String(active));
        button.classList.toggle("is-active", active);
      }

      let publishedRows = 0;
      const seasonPublished = new Map();

      for (const row of celebrationRows) {
        const providerCells = Array.from(row.querySelectorAll("td[data-label]"));
        let rowVisible = false;

        for (const cell of providerCells) {
          const entries = Array.from(cell.querySelectorAll(".catalogue-cycle-entry[data-cycle]"));
          const existingFallback = cell.querySelector(".catalogue-cycle-fallback");
          if (!entries.length) {
            if (existingFallback) existingFallback.remove();
            if (!cell.classList.contains("catalogue-absent")) rowVisible = true;
            continue;
          }

          let cellVisible = false;
          const otherCycles = [];
          for (const entry of entries) {
            const c = entry.dataset.cycle;
            const match = normalized === "all" || c === normalized || c === "abc";
            entry.hidden = !match;
            if (match) {
              cellVisible = true;
            } else if (c && !otherCycles.includes(c)) {
              otherCycles.push(c);
            }
          }

          if (cellVisible) {
            rowVisible = true;
            cell.classList.remove("catalogue-absent-filtered");
            if (existingFallback) existingFallback.remove();
          } else {
            cell.classList.add("catalogue-absent-filtered");
            const fallback = existingFallback || document.createElement("span");
            fallback.className = "catalogue-cycle-fallback";
            fallback.textContent = "";

            const absentText = document.createElement("span");
            absentText.className = "catalogue-absent-text";
            absentText.textContent = plannedWord;
            fallback.append(absentText);

            if (otherCycles.length) {
              const sep = document.createElement("span");
              sep.className = "catalogue-sep";
              sep.textContent = " · ";
              fallback.append(sep);

              const formattedCycles = otherCycles.map(c => `${cycleWord} ${c}`);
              const cue = document.createElement("span");
              cue.className = "catalogue-cycle-other";
              cue.textContent = fill(otherTpl, { cycles: "" }).trimEnd() + " ";
              fallback.append(cue);

              otherCycles.forEach((c, idx) => {
                if (idx > 0) fallback.append(document.createTextNode(", "));
                const jump = document.createElement("button");
                jump.type = "button";
                jump.className = "catalogue-cycle-jump";
                jump.dataset.jumpCycle = c;
                jump.textContent = formattedCycles[idx];
                jump.addEventListener("click", () => apply(c, { updateUrl: true }));
                fallback.append(jump);
              });
            }
            if (!existingFallback) cell.append(fallback);
          }
        }

        const absent = normalized === "all"
          ? row.dataset.propersAbsent === "true"
          : !rowVisible;
        row.classList.toggle("catalogue-row-absent", absent);

        const rowBadge = row.querySelector(".catalogue-row-cycle");
        if (rowBadge) {
          rowBadge.hidden = normalized !== "all" && row.dataset.rowCycle !== "abc";
        }

        if (!absent) {
          publishedRows += 1;
          const sKey = row.dataset.season;
          if (sKey) seasonPublished.set(sKey, (seasonPublished.get(sKey) || 0) + 1);
        }
      }

      for (const header of seasonHeaders) {
        const sKey = header.dataset.season;
        const sTotal = Number(header.dataset.seasonTotal) || 0;
        const sPub = seasonPublished.get(sKey) || 0;
        const countNode = header.querySelector(".catalogue-season-count");
        if (countNode) {
          countNode.textContent = fill(seasonCountTpl, { published: sPub, total: sTotal });
        }
      }

      if (status) {
        status.textContent = normalized === "all"
          ? fill(bar.dataset.statusAll, { published: publishedRows, total: totalRows })
          : fill(bar.dataset.statusOne, { cycle: normalized, published: publishedRows, total: totalRows });
      }

      syncCounterparts(normalized);

      if (updateUrl && window.history && typeof window.history.replaceState === "function") {
        const url = new URL(window.location.href);
        if (normalized === "all") url.searchParams.delete("cycle");
        else url.searchParams.set("cycle", normalized.toLowerCase());
        const nextUrl = url.pathname + url.search + url.hash;
        if (nextUrl !== window.location.pathname + window.location.search + window.location.hash) {
          window.history.replaceState(window.history.state, "", nextUrl);
        }
      }

      buildGapSummaries(table);
    }

    for (const button of buttons) {
      button.addEventListener("click", () => {
        apply(button.dataset.cycleChoice, { updateUrl: true });
      });
    }

    const params = new URLSearchParams(window.location.search || "");
    const requested = params.get("cycle");
    let initial = "all";
    let invalidRequested = null;
    if (requested !== null && requested !== "") {
      const mapped = VALID_CYCLES.get(requested.toLowerCase());
      if (mapped) initial = mapped;
      else invalidRequested = requested;
    }

    bar.hidden = false;
    bar.dataset.enhanced = "true";
    apply(initial, { updateUrl: false, clearNotice: !invalidRequested });
    if (invalidRequested && notice) {
      notice.textContent = fill(bar.dataset.invalid, { value: invalidRequested });
      notice.hidden = false;
    }
  }

  function init() {
    for (const table of document.querySelectorAll("table[data-propers-table]")) {
      if (table.dataset.propersEnhanced) continue;
      table.dataset.propersEnhanced = "true";
      const prev = table.previousElementSibling;
      if (
        table.dataset.propersTable === "postconciliar" &&
        prev &&
        prev.matches("[data-propers-cycle-bar]")
      ) {
        enhanceCycleFilter(table, prev);
      } else {
        buildGapSummaries(table);
      }
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init, { once: true });
  } else {
    init();
  }
})();
