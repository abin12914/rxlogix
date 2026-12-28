/* Client-Side Search with Abbreviation Aliases & Spelling Correction (UTI-01, USA-08) */
(function () {
  "use strict";

  const form = document.getElementById("site-search-form");
  const input = document.getElementById("site-search-input");
  const resultsEl = document.getElementById("search-results");
  const metaEl = document.getElementById("search-meta");
  const suggestEl = document.getElementById("search-suggestion");
  if (!form || !input || !resultsEl) return;

  const isJa = document.documentElement.lang === "ja";
  const basePath = (document.documentElement.dataset.basePath || "").replace(/\/$/, "");
  const indexUrl = basePath + (isJa ? "/assets/search-index-ja.json" : "/assets/search-index.json");

  const SYNONYMS = {
    pvr: "pv reports",
    pvcm: "pv case management",
    pvs: "pv signal",
    pvt: "pv triage",
    pvg: "pv gateway",
    pvp: "pv portal",
    pvc: "pv central",
    pvq: "pv quality",
    pvpub: "pv publisher",
    pva: "pv analytics",
    pvrm: "pv risk manager",
    pvclin: "pv clinical",
    pvdh: "pv datahub",
    "aggregate reporting": "pv reports",
    "aggregate safety report": "pv reports",
    "periodic report": "pv reports",
    "signal detection": "pv signal",
    "case intake": "pv triage",
    "adverse event": "pv case management",
    "ai": "pvone.ai",
  };

  function levenshtein(a, b) {
    const dp = Array.from({ length: a.length + 1 }, (_, i) => [i]);
    for (let j = 1; j <= b.length; j++) dp[0][j] = j;
    for (let i = 1; i <= a.length; i++) {
      for (let j = 1; j <= b.length; j++) {
        dp[i][j] = a[i - 1] === b[j - 1]
          ? dp[i - 1][j - 1]
          : 1 + Math.min(dp[i - 1][j - 1], dp[i][j - 1], dp[i - 1][j]);
      }
    }
    return dp[a.length][b.length];
  }

  let indexData = [];

  function findCorrection(query, data) {
    const ql = query.toLowerCase().trim();
    if (ql.length < 4) return null;
    let best = null;
    let bestDist = 3;
    for (const item of data) {
      const title = item.title.toLowerCase();
      const d = levenshtein(ql, title);
      if (d > 0 && d <= 2 && d < bestDist) {
        bestDist = d;
        best = item.title;
      }
      // Also check substring token matches like "Reprots" -> "Reports"
      const qWords = ql.split(/\s+/);
      const tWords = title.split(/\s+/);
      if (qWords.length === tWords.length && qWords.length <= 3) {
        const sumD = qWords.reduce((acc, w, idx) => acc + levenshtein(w, tWords[idx]), 0);
        if (sumD > 0 && sumD <= 2 && sumD < bestDist) {
          bestDist = sumD;
          best = item.title;
        }
      }
    }
    return best;
  }

  function render(query) {
    const raw = query.trim();
    if (suggestEl) suggestEl.hidden = true;
    if (!raw) {
      metaEl.textContent = isJa ? "キーワードや略称（例：PVR、PVCM、シグナル検出）を入力してください。" : "Enter a topic, product, or abbreviation (e.g., PVR, PVCM, aggregate reporting).";
      resultsEl.innerHTML = "";
      return;
    }

    const ql = raw.toLowerCase();
    const expanded = SYNONYMS[ql] || ql;

    const scored = indexData
      .map((item) => {
        const title = item.title.toLowerCase();
        const kw = (item.keywords || "").toLowerCase();
        const desc = (item.summary || "").toLowerCase();
        let score = 0;
        if (title === expanded || title === ql) score += 100;
        if (title.includes(expanded)) score += 60;
        if (kw.includes(ql) || kw.includes(expanded)) score += 50;
        if (title.includes(ql)) score += 45;
        if (desc.includes(expanded) || desc.includes(ql)) score += 20;
        expanded.split(/\s+/).forEach((tok) => {
          if (tok.length >= 2) {
            if (title.includes(tok)) score += 12;
            if (kw.includes(tok)) score += 8;
            if (desc.includes(tok)) score += 4;
          }
        });
        return { item, score };
      })
      .filter((x) => x.score > 0)
      .sort((a, b) => b.score - a.score)
      .slice(0, 20);

    const correction = scored.length < 2 ? findCorrection(raw, indexData) : null;
    if (correction && suggestEl) {
      suggestEl.innerHTML = (isJa ? "もしかして：" : "Did you mean: ")
        + `<button type="button" class="btn btn--sm btn--outline" data-apply-suggest="${correction.replace(/"/g, "&quot;")}">${correction}</button>`;
      suggestEl.hidden = false;
      suggestEl.querySelector("[data-apply-suggest]").addEventListener("click", (ev) => {
        input.value = ev.currentTarget.getAttribute("data-apply-suggest");
        runSearch(input.value);
      });
    }

    if (!scored.length) {
      metaEl.textContent = isJa ? `「${raw}」に一致するページが見つかりませんでした。` : `No exact results found for “${raw}”.`;
      resultsEl.innerHTML = `<div class="card">
        <h3>${isJa ? "お探しの情報が見つかりませんか？" : "Explore main categories or contact our team"}</h3>
        <div class="flex-wrap mt-2">
          <a class="btn btn--outline btn--sm" href="${basePath}${isJa ? "/ja/platform/" : "/platform/"}">${isJa ? "14モジュール" : "Platform (14 Modules)"}</a>
          <a class="btn btn--outline btn--sm" href="${basePath}${isJa ? "/ja/solutions/" : "/solutions/"}">${isJa ? "8ドメイン" : "Solutions (8 Domains)"}</a>
          <a class="btn btn--outline btn--sm" href="${basePath}${isJa ? "/ja/interact/" : "/interact/"}">${isJa ? "インタラクト" : "Interact Hub"}</a>
          <a class="btn btn--primary btn--sm" href="${basePath}${isJa ? "/ja/contact/" : "/contact/"}">${isJa ? "お問い合わせ" : "Contact Us"}</a>
        </div>
      </div>`;
      return;
    }

    metaEl.textContent = isJa
      ? `「${raw}」の検索結果：${scored.length}件`
      : `${scored.length} ${scored.length === 1 ? "result" : "results"} for “${raw}”` + (expanded !== ql ? ` (matched “${expanded.toUpperCase()}”)` : "");

    resultsEl.innerHTML = scored
      .map(({ item }) => `<article class="card">
        <span class="badge badge--navy">${item.category}</span>
        <h3><a href="${item.url}">${item.title}</a></h3>
        <p>${item.summary}</p>
      </article>`)
      .join("");
  }

  function runSearch(q) {
    const params = new URLSearchParams(window.location.search);
    if (q.trim()) params.set("q", q.trim()); else params.delete("q");
    const qs = params.toString();
    window.history.replaceState(null, "", window.location.pathname + (qs ? "?" + qs : ""));
    render(q);
  }

  fetch(indexUrl)
    .then((r) => r.json())
    .then((data) => {
      indexData = data;
      const initial = new URLSearchParams(window.location.search).get("q") || "";
      if (initial) { input.value = initial; render(initial); }
      else render("");
    })
    .catch(() => {
      metaEl.textContent = "Search index unavailable. Please use the main navigation menus.";
    });

  form.addEventListener("submit", (e) => { e.preventDefault(); runSearch(input.value); });
})();
