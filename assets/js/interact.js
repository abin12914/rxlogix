/* Interact Hub URL-persisted filters, Webinars & Accessible Audio Player (RES-01..05, USA-09) */
(function () {
  "use strict";

  /* ── /interact/ Combined Filters Persisted in URL Params ──────────────── */
  const formatSel = document.getElementById("interact-format");
  const productSel = document.getElementById("interact-product");
  const domainSel = document.getElementById("interact-domain");
  const queryInput = document.getElementById("interact-q");
  const resetBtn = document.getElementById("interact-reset");
  const countEl = document.getElementById("interact-count");
  const emptyEl = document.getElementById("interact-empty");
  const cards = Array.from(document.querySelectorAll("[data-interact-card]"));

  function applyInteract(pushUrl) {
    if (!cards.length) return;
    const f = formatSel ? formatSel.value : "all";
    const p = productSel ? productSel.value : "all";
    const d = domainSel ? domainSel.value : "all";
    const q = queryInput ? queryInput.value.trim().toLowerCase() : "";

    let shown = 0;
    cards.forEach((c) => {
      const okF = f === "all" || c.getAttribute("data-format") === f;
      const prods = (c.getAttribute("data-products") || "").split(",");
      const okP = p === "all" || prods.includes(p);
      const okD = d === "all" || c.getAttribute("data-domain") === d;
      const okQ = !q || (c.textContent || "").toLowerCase().includes(q);
      const vis = okF && okP && okD && okQ;
      c.hidden = !vis;
      if (vis) shown++;
    });

    if (countEl) countEl.textContent = shown + (shown === 1 ? " resource" : " resources");
    if (emptyEl) emptyEl.hidden = shown > 0;

    if (pushUrl) {
      const params = new URLSearchParams();
      if (f !== "all") params.set("format", f);
      if (p !== "all") params.set("product", p);
      if (d !== "all") params.set("domain", d);
      if (q) params.set("q", q);
      const qs = params.toString();
      window.history.replaceState(null, "", window.location.pathname + (qs ? "?" + qs : ""));
    }
  }

  if (cards.length) {
    const params = new URLSearchParams(window.location.search);
    if (formatSel && params.get("format")) formatSel.value = params.get("format");
    if (productSel && params.get("product")) productSel.value = params.get("product");
    if (domainSel && params.get("domain")) domainSel.value = params.get("domain");
    if (queryInput && params.get("q")) queryInput.value = params.get("q");
    applyInteract(false);

    [formatSel, productSel, domainSel].forEach((el) => el && el.addEventListener("change", () => applyInteract(true)));
    if (queryInput) queryInput.addEventListener("input", () => applyInteract(true));
    if (resetBtn) resetBtn.addEventListener("click", () => {
      if (formatSel) formatSel.value = "all";
      if (productSel) productSel.value = "all";
      if (domainSel) domainSel.value = "all";
      if (queryInput) queryInput.value = "";
      applyInteract(true);
    });
  }

  /* ── Webinar Registration Form Confirmation (RES-03) ──────────────────── */
  document.querySelectorAll("[data-webinar-reg-form]").forEach((form) => {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const email = form.querySelector("input[type='email']");
      const status = form.querySelector("[data-reg-status]");
      if (!email || !email.value.includes("@")) {
        if (status) { status.className = "alert alert--danger mt-2"; status.textContent = "Please enter a valid work email address."; status.hidden = false; }
        email && email.focus();
        return;
      }
      if (status) {
        status.className = "alert alert--ok mt-2";
        status.textContent = "Registration recorded (demo preview). Confirmation & calendar link would be dispatched without leaving this page.";
        status.hidden = false;
      }
      form.reset();
    });
  });

  /* ── Accessible Podcast Player with Transcript Fallback (RES-05) ──────── */
  document.querySelectorAll("[data-podcast-player]").forEach((wrap) => {
    const playBtn = wrap.querySelector("[data-pod-play]");
    const seek = wrap.querySelector("[data-pod-seek]");
    const label = wrap.querySelector("[data-pod-time]");
    const total = Number(wrap.getAttribute("data-seconds") || 120);
    let elapsed = 0;
    let timer = null;

    function fmt(s) {
      return Math.floor(s / 60) + ":" + String(Math.floor(s % 60)).padStart(2, "0");
    }

    function update() {
      if (seek) seek.value = String(Math.round((elapsed / total) * 100));
      if (label) label.textContent = fmt(elapsed) + " / " + fmt(total);
    }

    if (playBtn) {
      playBtn.addEventListener("click", () => {
        if (timer) {
          clearInterval(timer); timer = null;
          playBtn.textContent = "Play episode preview";
          playBtn.setAttribute("aria-pressed", "false");
        } else {
          if (elapsed >= total) elapsed = 0;
          playBtn.textContent = "Pause";
          playBtn.setAttribute("aria-pressed", "true");
          timer = setInterval(() => {
            elapsed = Math.min(total, elapsed + 1);
            update();
            if (elapsed >= total) { clearInterval(timer); timer = null; playBtn.textContent = "Play episode preview"; playBtn.setAttribute("aria-pressed", "false"); }
          }, 1000);
        }
      });
    }
    if (seek) {
      seek.addEventListener("input", () => { elapsed = Math.round((Number(seek.value) / 100) * total); update(); });
    }
    update();
  });
})();
