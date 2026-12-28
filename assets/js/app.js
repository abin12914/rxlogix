/* RxLogix Global App Logic — Navigation, Modals, Film Player, Consent & Analytics */
(function () {
  "use strict";

  const CONSENT_KEY = "rxl_cookie_consent_v1";
  const EVENT_LOG_KEY = "rxl_analytics_events_v1";

  /* ── Consent-Gated Analytics (UTI-03, DEL-11) ─────────────────────────── */
  function getConsent() {
    try { return JSON.parse(localStorage.getItem(CONSENT_KEY) || "null"); } catch { return null; }
  }

  function setConsent(analyticsAllowed) {
    const record = { necessary: true, analytics: !!analyticsAllowed, updatedAt: new Date().toISOString() };
    try { localStorage.setItem(CONSENT_KEY, JSON.stringify(record)); } catch {}
    document.querySelectorAll("[data-consent-status]").forEach((el) => {
      el.textContent = analyticsAllowed ? "Optional analytics: Accepted" : "Optional analytics: Declined (essential only)";
    });
    const banner = document.getElementById("cookie-banner");
    if (banner) banner.hidden = true;
    return record;
  }

  function track(eventName, meta) {
    const c = getConsent();
    if (!c || !c.analytics) return false;
    // Strip any potential PII keys defensively
    const safeMeta = {};
    if (meta && typeof meta === "object") {
      ["product", "domain", "format", "page", "film_id", "locale"].forEach((k) => {
        if (meta[k]) safeMeta[k] = String(meta[k]).slice(0, 80);
      });
    }
    try {
      const log = JSON.parse(sessionStorage.getItem(EVENT_LOG_KEY) || "[]");
      log.push({ event: eventName, meta: safeMeta, ts: new Date().toISOString() });
      sessionStorage.setItem(EVENT_LOG_KEY, JSON.stringify(log.slice(-50)));
    } catch {}
    return true;
  }
  window.rxlTrack = track;
  window.rxlSetConsent = setConsent;
  window.rxlGetConsent = getConsent;

  /* ── Track product_view once per product page load ────────────────────── */
  const productMeta = document.body.getAttribute("data-product-slug");
  if (productMeta) track("product_view", { product: productMeta, locale: document.documentElement.lang });

  /* ── Single-Level Dropdown Menus (NAV-03, USA-03) ─────────────────────── */
  const triggers = Array.from(document.querySelectorAll("[data-dropdown-trigger]"));
  let activeTrigger = null;

  function closeAllMenus(restoreFocus) {
    triggers.forEach((btn) => {
      btn.setAttribute("aria-expanded", "false");
      const panel = document.getElementById(btn.getAttribute("aria-controls"));
      if (panel) panel.hidden = true;
    });
    if (restoreFocus && activeTrigger) activeTrigger.focus();
    activeTrigger = null;
  }

  triggers.forEach((btn) => {
    btn.addEventListener("click", (e) => {
      e.stopPropagation();
      const panel = document.getElementById(btn.getAttribute("aria-controls"));
      const willOpen = btn.getAttribute("aria-expanded") !== "true";
      closeAllMenus(false);
      if (willOpen && panel) {
        btn.setAttribute("aria-expanded", "true");
        panel.hidden = false;
        activeTrigger = btn;
      }
    });
  });

  document.addEventListener("click", (e) => {
    if (!e.target.closest(".nav-item")) closeAllMenus(false);
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      if (activeTrigger) closeAllMenus(true);
      const drawer = document.getElementById("mobile-drawer");
      const mBtn = document.getElementById("mobile-menu-btn");
      if (drawer && !drawer.hidden) {
        drawer.hidden = true;
        if (mBtn) { mBtn.setAttribute("aria-expanded", "false"); mBtn.focus(); }
      }
    }
  });

  /* ── Mobile Drawer (NAV-02, USA-04) ───────────────────────────────────── */
  const mobileBtn = document.getElementById("mobile-menu-btn");
  const mobileDrawer = document.getElementById("mobile-drawer");
  if (mobileBtn && mobileDrawer) {
    mobileBtn.addEventListener("click", () => {
      const opening = mobileDrawer.hidden;
      mobileDrawer.hidden = !opening;
      mobileBtn.setAttribute("aria-expanded", String(opening));
    });
  }

  /* ── Dialog Modal Helper with Focus Restore (HOM-02, COM-02) ──────────── */
  const openerMap = new WeakMap();

  document.addEventListener("click", (e) => {
    const opener = e.target.closest("[data-open-dialog]");
    if (opener) {
      const dlg = document.getElementById(opener.getAttribute("data-open-dialog"));
      if (dlg && typeof dlg.showModal === "function") {
        openerMap.set(dlg, opener);
        if (opener.hasAttribute("data-film-start")) {
          track("film_start", { film_id: opener.getAttribute("data-film-start") });
        }
        dlg.showModal();
      }
    }
    const closer = e.target.closest("[data-close-dialog]");
    if (closer) {
      const dlg = closer.closest("dialog");
      if (dlg) dlg.close();
    }
  });

  document.querySelectorAll("dialog.modal").forEach((dlg) => {
    dlg.addEventListener("click", (e) => {
      if (e.target === dlg) dlg.close();
    });
    dlg.addEventListener("close", () => {
      const prev = openerMap.get(dlg);
      if (prev) prev.focus();
      // Pause any active storyboard player
      dlg.querySelectorAll("[data-storyboard-player]").forEach((p) => {
        if (p._timer) { clearInterval(p._timer); p._timer = null; }
      });
    });
  });

  /* ── Interactive Captioned Film / Overview Storyboard Player ──────────── */
  document.querySelectorAll("[data-storyboard-player]").forEach((player) => {
    const captionEl = player.querySelector("[data-player-caption]");
    const rangeEl = player.querySelector("[data-player-range]");
    const timeEl = player.querySelector("[data-player-time]");
    const toggleBtn = player.querySelector("[data-player-toggle]");
    const capsBtn = player.querySelector("[data-player-captions]");
    let cues = [];
    try { cues = JSON.parse(player.getAttribute("data-cues") || "[]"); } catch {}
    if (!cues.length) cues = [{ t: 0, text: player.getAttribute("data-fallback-caption") || "Transcript available below." }];
    let duration = Number(player.getAttribute("data-duration") || 60);
    let current = 0;
    let captionsOn = true;
    let completed = false;

    function fmt(sec) {
      const m = Math.floor(sec / 60);
      const s = Math.floor(sec % 60);
      return m + ":" + String(s).padStart(2, "0");
    }

    function render() {
      if (rangeEl) rangeEl.value = String(Math.round((current / duration) * 100));
      if (timeEl) timeEl.textContent = fmt(current) + " / " + fmt(duration);
      let activeCue = cues[0];
      for (const c of cues) { if (current >= c.t) activeCue = c; }
      if (captionEl) {
        captionEl.hidden = !captionsOn;
        captionEl.textContent = activeCue ? activeCue.text : "";
      }
    }

    if (toggleBtn) {
      toggleBtn.addEventListener("click", () => {
        if (player._timer) {
          clearInterval(player._timer);
          player._timer = null;
          toggleBtn.textContent = toggleBtn.getAttribute("data-play-label") || "Play";
        } else {
          if (current >= duration) current = 0;
          toggleBtn.textContent = toggleBtn.getAttribute("data-pause-label") || "Pause";
          player._timer = setInterval(() => {
            current = Math.min(duration, current + 1);
            render();
            if (current >= duration) {
              clearInterval(player._timer);
              player._timer = null;
              toggleBtn.textContent = toggleBtn.getAttribute("data-play-label") || "Play";
              if (!completed) {
                completed = true;
                track("film_complete", { film_id: player.getAttribute("data-film-id") || "overview" });
              }
            }
          }, 1000);
        }
      });
    }

    if (rangeEl) {
      rangeEl.addEventListener("input", () => {
        current = Math.round((Number(rangeEl.value) / 100) * duration);
        render();
      });
    }

    if (capsBtn) {
      capsBtn.addEventListener("click", () => {
        captionsOn = !captionsOn;
        capsBtn.setAttribute("aria-pressed", String(captionsOn));
        render();
      });
    }

    render();
  });

  /* ── Cookie Preferences Wiring (UTI-03) ───────────────────────────────── */
  const banner = document.getElementById("cookie-banner");
  const existingConsent = getConsent();
  // Only show non-blocking subtle bar when consent not yet chosen
  if (banner && !existingConsent) banner.hidden = false;
  if (existingConsent) {
    document.querySelectorAll("[data-consent-status]").forEach((el) => {
      el.textContent = existingConsent.analytics ? "Optional analytics: Accepted" : "Optional analytics: Declined (essential only)";
    });
  }

  document.addEventListener("click", (e) => {
    const orbitBtn = e.target.closest("[data-toggle-orbit]");
    if (orbitBtn) {
      const target = document.getElementById(orbitBtn.getAttribute("data-toggle-orbit"));
      if (target) {
        const paused = target.classList.toggle("is-orbit-paused");
        orbitBtn.setAttribute("aria-pressed", String(paused));
        const isJa = document.documentElement.lang === "ja";
        orbitBtn.textContent = isJa ? (paused ? "背景再生" : "背景停止") : (paused ? "Play bg" : "Pause bg");
      }
      return;
    }
    if (e.target.closest("[data-cookie-accept]")) setConsent(true);
    if (e.target.closest("[data-cookie-reject]")) setConsent(false);
    if (e.target.closest("[data-cookie-withdraw]")) {
      setConsent(false);
      try { sessionStorage.removeItem(EVENT_LOG_KEY); } catch {}
    }
    if (e.target.closest("[data-open-cookie-prefs]")) {
      const dlg = document.getElementById("cookie-modal");
      if (dlg && typeof dlg.showModal === "function") dlg.showModal();
    }
  });
})();
