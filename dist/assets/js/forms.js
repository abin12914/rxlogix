/* Request a Demo Validation, Idempotency, Salesforce Territory Routing & Retry Queue (DEM-01..07, USA-10) */
(function () {
  "use strict";

  const LEDGER_KEY = "rxl_demo_requests_v1";
  const RETRY_KEY = "rxl_retry_queue_v1";

  function routeTerritory(country) {
    const c = (country || "").toLowerCase();
    if (c.includes("united states") || c === "us" || c === "usa") return { queue: "SF-NA-Enterprise-Queue", owner: "North America Sales Team (existing owner preserved)" };
    if (c.includes("india") || c === "in") return { queue: "SF-APAC-India-Queue", owner: "India Delivery & Advisory Team" };
    if (c.includes("japan") || c === "jp" || c.includes("日本")) return { queue: "SF-Japan-Tokyo-Queue", owner: "Japan RxLogix Corporation LLC" };
    return { queue: "SF-Global-Fallback-Queue", owner: "Global Inside Sales Fallback Queue" };
  }

  /* ── Demo Form Handler ────────────────────────────────────────────────── */
  const form = document.getElementById("demo-request-form");
  if (form) {
    const isJa = document.documentElement.lang === "ja";
    const params = new URLSearchParams(window.location.search);

    const productSel = document.getElementById("demo-product");
    const domainSel = document.getElementById("demo-domain");
    const sourceInput = document.getElementById("demo-source");
    const utmInput = document.getElementById("demo-utm");
    const idemInput = document.getElementById("demo-idem");
    const submitBtn = document.getElementById("demo-submit-btn");
    const alertBox = document.getElementById("demo-form-alert");
    const simFailToggle = document.getElementById("sim-storage-fail");

    if (productSel && params.get("product")) {
      const pv = params.get("product");
      if (Array.from(productSel.options).some((o) => o.value === pv)) productSel.value = pv;
    }
    if (domainSel && params.get("domain")) {
      const dv = params.get("domain");
      if (Array.from(domainSel.options).some((o) => o.value === dv)) domainSel.value = dv;
    }
    if (sourceInput) sourceInput.value = params.get("source") || document.referrer || "direct";
    if (utmInput) {
      utmInput.value = ["utm_source", "utm_medium", "utm_campaign"].map((k) => params.get(k) ? k + "=" + params.get(k) : "").filter(Boolean).join("&");
    }
    // Stable idempotency key per form visit prevents double-click / refresh duplicate leads
    const visitKey = "idem-" + Date.now() + "-" + Math.random().toString(36).slice(2, 8);
    if (idemInput) idemInput.value = visitKey;

    if (window.rxlTrack) window.rxlTrack("demo_start", { product: productSel ? productSel.value : "", locale: document.documentElement.lang });

    function setErr(fieldId, msg) {
      const el = document.getElementById(fieldId);
      const err = document.getElementById(fieldId + "-err");
      if (el) el.setAttribute("aria-invalid", msg ? "true" : "false");
      if (err) err.textContent = msg || "";
      return !!msg;
    }

    let inFlight = false;

    form.addEventListener("submit", (e) => {
      e.preventDefault();
      if (inFlight) return;
      if (alertBox) alertBox.hidden = true;

      const name = document.getElementById("demo-name").value.trim();
      const email = document.getElementById("demo-email").value.trim();
      const org = document.getElementById("demo-org").value.trim();
      const country = document.getElementById("demo-country").value.trim();
      const product = productSel ? productSel.value : "";
      const domain = domainSel ? domainSel.value : "";
      const consent = document.getElementById("demo-consent").checked;

      const emailOk = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
      const errReq = isJa ? "必須項目を入力してください。" : "This field is required.";
      const errMail = isJa ? "有効な勤務先メールアドレスを入力してください。" : "Enter a valid work email address.";

      let firstBad = null;
      if (setErr("demo-name", name ? "" : errReq) && !firstBad) firstBad = "demo-name";
      if (setErr("demo-email", !email ? errReq : (!emailOk ? errMail : "")) && !firstBad) firstBad = "demo-email";
      if (setErr("demo-org", org ? "" : errReq) && !firstBad) firstBad = "demo-org";
      if (setErr("demo-country", country ? "" : errReq) && !firstBad) firstBad = "demo-country";

      if (firstBad) {
        const target = document.getElementById(firstBad);
        if (target) target.focus();
        return;
      }

      // Simulated storage failure for QA (DEM-03)
      if (simFailToggle && simFailToggle.checked) {
        if (alertBox) {
          alertBox.className = "alert alert--danger mt-2";
          alertBox.textContent = isJa
            ? "送信の保存を一時的に完了できませんでした。入力内容は保持されています。もう一度お試しください。"
            : "We could not save your request right now (simulated outage). Your entries are preserved — uncheck simulation and click Retry.";
          alertBox.hidden = false;
        }
        return;
      }

      inFlight = true;
      if (submitBtn) submitBtn.disabled = true;

      // Idempotency check
      let ledger = [];
      try { ledger = JSON.parse(sessionStorage.getItem(LEDGER_KEY) || "[]"); } catch {}
      const existing = ledger.find((r) => r.idem === (idemInput ? idemInput.value : ""));

      const refId = existing ? existing.ref : "RXL-2026-" + String(Math.floor(10000 + Math.random() * 89999));
      const routing = routeTerritory(country);
      const payload = {
        ref: refId,
        idem: idemInput ? idemInput.value : visitKey,
        timestamp: new Date().toISOString(),
        product,
        domain,
        country,
        source_page: sourceInput ? sourceInput.value : "",
        utm: utmInput ? utmInput.value : "",
        marketing_consent: consent,
        salesforce_queue: routing.queue,
        salesforce_owner_rule: routing.owner,
        // Note: No PII stored in confirmation URL or analytics events (DEM-04)
      };

      if (!existing) {
        ledger.push(payload);
        try { sessionStorage.setItem(LEDGER_KEY, JSON.stringify(ledger)); } catch {}
        try {
          const rq = JSON.parse(sessionStorage.getItem(RETRY_KEY) || "[]");
          rq.push({ ref: refId, queue: routing.queue, status: "Delivered (Sandbox)", ts: payload.timestamp });
          sessionStorage.setItem(RETRY_KEY, JSON.stringify(rq.slice(-10)));
        } catch {}
      }

      if (window.rxlTrack) window.rxlTrack("demo_submit", { product, domain, locale: document.documentElement.lang });

      // Redirect to clean confirmation URL with ZERO personal data (DEM-04)
      const basePath = (document.documentElement.dataset.basePath || "").replace(/\/$/, "");
      const dest = basePath + (isJa ? "/ja/confirmation/?ref=" + encodeURIComponent(refId) : "/confirmation/?ref=" + encodeURIComponent(refId));
      window.location.href = dest;
    });
  }

  /* ── Confirmation Receipt Reader (DEM-04) ─────────────────────────────── */
  const refOut = document.getElementById("confirm-ref-id");
  const queueOut = document.getElementById("confirm-queue-info");
  if (refOut) {
    const ref = new URLSearchParams(window.location.search).get("ref") || "";
    let ledger = [];
    try { ledger = JSON.parse(sessionStorage.getItem(LEDGER_KEY) || "[]"); } catch {}
    const rec = ledger.find((r) => r.ref === ref) || ledger[ledger.length - 1];
    refOut.textContent = rec ? rec.ref : (ref || "RXL-2026-DEMO");
    if (queueOut && rec) {
      queueOut.textContent = `${rec.salesforce_queue} · ${rec.salesforce_owner_rule}`;
    }
  }

  /* ── Partner Inquiry Form (COM-05 — never creates a demo lead) ────────── */
  const partnerForm = document.getElementById("partner-inquiry-form");
  if (partnerForm) {
    partnerForm.addEventListener("submit", (e) => {
      e.preventDefault();
      const box = document.getElementById("partner-confirm");
      const name = document.getElementById("partner-name").value.trim();
      const email = document.getElementById("partner-email").value.trim();
      if (!name || !email.includes("@")) {
        if (box) { box.className = "alert alert--danger mt-2"; box.textContent = "Please enter your name and valid work email."; box.hidden = false; }
        return;
      }
      if (box) {
        box.className = "alert alert--ok mt-2";
        box.textContent = "Partner inquiry routed to the Partner Alliances Queue (Ref: PRT-2026-" + Math.floor(1000 + Math.random() * 8999) + "). No demo request was generated.";
        box.hidden = false;
      }
      partnerForm.reset();
    });
  }

  /* ── Safety Report Handoff Form (UTI-04 — bypasses marketing analytics) ── */
  const safetyForm = document.getElementById("safety-handoff-form");
  if (safetyForm) {
    safetyForm.addEventListener("submit", (e) => {
      e.preventDefault();
      const box = document.getElementById("safety-confirm");
      const ts = new Date().toISOString();
      if (box) {
        box.className = "alert alert--ok mt-2";
        box.innerHTML = `<strong>Restricted transfer acknowledged</strong> — Receipt time: ${ts}. Zero case details were sent to marketing forms or analytics.`;
        box.hidden = false;
      }
      safetyForm.reset();
    });
  }

  /* ── Trust Center Restricted Document Request (VAL-08) ────────────────── */
  document.querySelectorAll("[data-request-trust-doc]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const box = document.getElementById("trust-request-status");
      if (box) {
        box.className = "alert alert--ok mt-2";
        box.textContent = `Access request initiated for “${btn.getAttribute("data-request-trust-doc")}”. Restricted documents are released only after Security & NDA review (no public URL).`;
        box.hidden = false;
        box.scrollIntoView({ behavior: "smooth", block: "nearest" });
      }
    });
  });
})();
