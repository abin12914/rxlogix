/* Platform Module Explorer, Architecture Diagram & PVOne.AI Agent Filter */
(function () {
  "use strict";

  /* ── /platform/ 14-Module Group Filter (PLA-01) ───────────────────────── */
  const filterBtns = Array.from(document.querySelectorAll("[data-module-filter]"));
  const moduleCards = Array.from(document.querySelectorAll("[data-module-card]"));
  const countEl = document.getElementById("module-filter-count");

  function applyModuleFilter(group) {
    let shown = 0;
    moduleCards.forEach((card) => {
      const match = group === "all" || card.getAttribute("data-group") === group;
      card.hidden = !match;
      if (match) shown++;
    });
    filterBtns.forEach((b) => b.setAttribute("aria-pressed", String(b.getAttribute("data-module-filter") === group)));
    if (countEl) countEl.textContent = shown + (shown === 1 ? " module shown" : " modules shown");
  }

  if (filterBtns.length) {
    filterBtns.forEach((btn) => {
      btn.addEventListener("click", () => applyModuleFilter(btn.getAttribute("data-module-filter")));
    });
    const hash = (window.location.hash || "").replace("#", "");
    if (hash && filterBtns.some((b) => b.getAttribute("data-module-filter") === hash)) {
      applyModuleFilter(hash);
    }
  }

  /* ── /platform/architecture/ Interactive Highlighting (PLA-02) ────────── */
  const archBtns = Array.from(document.querySelectorAll("[data-arch-focus]"));
  const archBoxes = Array.from(document.querySelectorAll("[data-arch-group]"));
  const archSummary = document.getElementById("arch-focus-summary");

  if (archBtns.length) {
    archBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const target = btn.getAttribute("data-arch-focus");
        archBtns.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
        archBoxes.forEach((box) => {
          const g = box.getAttribute("data-arch-group");
          box.classList.remove("is-highlighted", "is-dimmed");
          if (target === "all") return;
          if (g === target || g === "shared-data" || g === "ai") box.classList.add("is-highlighted");
          else box.classList.add("is-dimmed");
        });
        if (archSummary) archSummary.textContent = btn.getAttribute("data-arch-note") || "";
      });
    });
  }

  /* ── /solutions/ Domain Filter by Module (SOL-01) ─────────────────────── */
  const domainSelect = document.getElementById("domain-module-filter");
  const domainReset = document.getElementById("domain-filter-reset");
  const domainCards = Array.from(document.querySelectorAll("[data-domain-card]"));
  const domainCount = document.getElementById("domain-filter-count");

  function applyDomainFilter() {
    if (!domainSelect) return;
    const mod = domainSelect.value;
    let shown = 0;
    domainCards.forEach((c) => {
      const list = (c.getAttribute("data-modules") || "").split(",");
      const match = !mod || mod === "all" || list.includes(mod);
      c.hidden = !match;
      if (match) shown++;
    });
    if (domainCount) domainCount.textContent = shown + " of " + domainCards.length + " domains";
  }

  if (domainSelect) domainSelect.addEventListener("change", applyDomainFilter);
  if (domainReset) domainReset.addEventListener("click", () => { domainSelect.value = "all"; applyDomainFilter(); });

  /* ── /pvone-ai/agents/ Workflow Filter (PVO-02) ───────────────────────── */
  const agentBtns = Array.from(document.querySelectorAll("[data-agent-filter]"));
  const agentCards = Array.from(document.querySelectorAll("[data-agent-card]"));
  if (agentBtns.length) {
    agentBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const wf = btn.getAttribute("data-agent-filter");
        agentBtns.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
        agentCards.forEach((c) => {
          c.hidden = wf !== "all" && c.getAttribute("data-workflow") !== wf;
        });
      });
    });
  }

  /* ── /platform/pv-reports/ Aggregate vs Ad Hoc Switcher (MOD-05) ──────── */
  const repTabs = Array.from(document.querySelectorAll("[data-report-mode]"));
  repTabs.forEach((btn) => {
    btn.addEventListener("click", () => {
      const mode = btn.getAttribute("data-report-mode");
      repTabs.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      document.querySelectorAll("[data-report-panel]").forEach((p) => {
        p.hidden = p.getAttribute("data-report-panel") !== mode;
      });
    });
  });

  /* ── /innovation/ Release Module Filter (VAL-07) ──────────────────────── */
  const relSelect = document.getElementById("release-module-filter");
  if (relSelect) {
    relSelect.addEventListener("change", () => {
      const v = relSelect.value;
      document.querySelectorAll("[data-release-row]").forEach((row) => {
        row.hidden = v !== "all" && row.getAttribute("data-module") !== v;
      });
    });
  }

  /* ── /locations/ & /careers/ Regional/Team Filters (COM-03, COM-04) ───── */
  const offBtns = Array.from(document.querySelectorAll("[data-office-region]"));
  offBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const r = btn.getAttribute("data-office-region");
      offBtns.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      document.querySelectorAll("[data-office-card]").forEach((c) => {
        c.hidden = r !== "all" && c.getAttribute("data-region") !== r;
      });
    });
  });

  const jobLoc = document.getElementById("job-location-filter");
  const jobTeam = document.getElementById("job-team-filter");
  const jobReset = document.getElementById("job-filter-reset");
  const jobEmpty = document.getElementById("job-empty");
  function filterJobs() {
    if (!jobLoc || !jobTeam) return;
    const l = jobLoc.value;
    const t = jobTeam.value;
    let shown = 0;
    document.querySelectorAll("[data-job-row]").forEach((row) => {
      const ok = (l === "all" || row.getAttribute("data-location").includes(l)) && (t === "all" || row.getAttribute("data-team") === t);
      row.hidden = !ok;
      if (ok) shown++;
    });
    if (jobEmpty) jobEmpty.hidden = shown > 0;
  }
  if (jobLoc) jobLoc.addEventListener("change", filterJobs);
  if (jobTeam) jobTeam.addEventListener("change", filterJobs);
  if (jobReset) jobReset.addEventListener("click", () => { jobLoc.value = "all"; jobTeam.value = "all"; filterJobs(); });
})();
