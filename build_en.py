# -*- coding: utf-8 -*-
"""English page builders for RxLogix Unified Safety Platform."""

import json
from data.claims import active_claims, CERTIFICATIONS
from data.modules import GROUPS, MODULES, MODULES_BY_SLUG, GROUPS_BY_SLUG
from data.domains import DOMAINS
from data.pvone import HOMEPAGE_EXAMPLE, CROSS_PRODUCT_USE_CASES, AGENTS, GOVERNANCE_TRACE
from data.interact import INTERACT_ITEMS, RELEASES
from data.company import MILESTONES, LEADERS, OFFICES, JOBS, PARTNER_TIERS
from templates.shell import esc, ICONS, render_page, metric_badge_html
from templates.sections import render_module_example, render_storyboard_player


def _brand_film_modal():
    cues = [
        {"t": 0, "text": "You discover life-changing medicines. RxLogix powers the drug safety behind them."},
        {"t": 12, "text": "3 core products and 14 connected modules share one harmonized PV DataHub foundation."},
        {"t": 26, "text": "PVOne.AI brings explainable automation across intake, reporting, and signal review."},
        {"t": 40, "text": "Human safety physicians always hold final review and regulatory sign-off authority."},
        {"t": 54, "text": "Trusted by 105+ global life sciences organizations, U.S. FDA, and EMA."},
    ]
    transcript = " ".join(c["text"] for c in cues)
    player = render_storyboard_player(
        "brand-film-2026",
        "/assets/images/brand-film-poster.jpg",
        "Diverse global pharmaceutical researchers collaborating inside a sunlit biotech campus.",
        65,
        cues,
        transcript,
        "RxLogix Brand Film",
    )
    return f'''<dialog class="modal" id="brand-film-modal" aria-labelledby="film-modal-title">
  <div class="modal__head">
    <h3 id="film-modal-title">You discover medicines. We power drug safety.</h3>
    <button type="button" class="btn btn--sm btn--outline" data-close-dialog>Close</button>
  </div>
  <div class="modal__body">
    {player}
  </div>
</dialog>'''


def _ai_split_block(show_detail_link=True):
    ex = HOMEPAGE_EXAMPLE
    sug = ex["ai_suggestion"]
    dec = ex["reviewer_decision"]
    link = f'<a class="btn btn--outline" href="/pvone-ai/#ai-example">Inspect full decision trace on PVOne.AI {ICONS["arrow-right"]}</a>' if show_detail_link else ""
    return f'''<div class="mono-box"><strong>Synthetic Input ({esc(ex["case_ref"])} · {esc(ex["module_name"])}):</strong> {esc(ex["input_text"])}</div>
<div class="ai-venn mt-3">
  <div class="ai-circle ai-circle--suggestion">
    <span class="badge badge--orange">AI Suggestion · Not Final</span>
    <h3>{esc(sug["field"])}</h3>
    <p style="color:var(--ink)"><strong>{esc(sug["value"])}</strong></p>
    <p class="text-sm"><strong>Confidence:</strong> {esc(sug["confidence"])}<br><strong>Model:</strong> {esc(sug["model_version"])}<br><strong>Rationale:</strong> {esc(sug["rationale"])}</p>
  </div>
  <div class="ai-venn__core" aria-label="Overlap: Verified and audited decision">
    <span class="ai-venn__icon">{ICONS["shield"]}</span>
    <strong>Verified &amp; Audited</strong>
    <span>21 CFR Part 11<br>Immutable trail</span>
  </div>
  <div class="ai-circle ai-circle--decision">
    <span class="badge badge--navy">Human Reviewer Decision · Final</span>
    <h3>{esc(dec["action"])} — {esc(dec["reviewer"])}</h3>
    <p style="color:var(--ink)"><strong>{esc(dec["correction"])}</strong></p>
    <p class="text-sm"><strong>Recorded Outcome:</strong> {esc(dec["final_outcome"])}<br><strong>Timestamp:</strong> {esc(dec["timestamp"])}</p>
  </div>
</div>
{f'<div class="mt-3" style="text-align:center">{link}</div>' if link else ''}'''


def build_en_pages():
    pages = {}

    # ── 1. HOMEPAGE (HOM-01..11, USA-01..02) ─────────────────────────────────
    core_mods = [m for m in MODULES if m["is_core"]]
    core_cards = "".join(
        f'<a class="card product-card card--link" href="/platform/{m["slug"]}/">'
        f'<div class="product-card__img-wrap"><img src="{m["image"]}" alt="{esc(m["image_alt"])}" width="960" height="540" loading="lazy"></div>'
        f'<div class="product-card__body">'
        f'<span class="task-kicker">{esc(m["task_label"])}</span>'
        f'<h3>{esc(m["name"])}</h3>'
        f'<p>{esc(m["benefit"])}</p>'
        f'<span class="link-arrow mt-1">Open {esc(m["name"])} {ICONS["arrow-right"]}</span>'
        f'</div></a>'
        for m in core_mods
    )

    domain_tiles = "".join(
        f'<a class="domain-tile" href="/solutions/{d["slug"]}/">'
        f'<span class="icon-badge">{ICONS[d["icon"]]}</span>'
        f'<span><strong>{esc(d["name"])}</strong><span>{esc(d["summary"][:46])}…</span></span>'
        f'</a>'
        for d in DOMAINS
    )

    metrics = [c for c in active_claims() if c["id"] in ("CLM-001", "CLM-002", "CLM-003", "CLM-004")]
    metric_cards = "".join(
        f'<article class="metric-card">'
        f'{metric_badge_html(c["id"], c["value"])}'
        f'<div class="metric-unit">{esc(c["unit"])}</div>'
        f'<div class="metric-label">{esc(c["label"])}</div>'
        f'<p class="metric-scope">{esc(c["scope"])}</p>'
        f'<a class="link-arrow mt-1" href="{esc(c["evidence_url"])}">View evidence {ICONS["arrow-right"]}</a>'
        f'</article>'
        for c in metrics
    )

    featured_cs = INTERACT_ITEMS[0]  # FDA
    whats_new = [x for x in INTERACT_ITEMS if x["format"] in ("news", "events", "webinars") and x.get("status") != "past"][:3]
    whats_new_cards = "".join(
        f'<article class="card">'
        f'<span class="badge badge--navy">{esc(x["format_label"])}</span>'
        f'<h3><a href="/{x["format"]}/#{x["slug"]}" style="text-decoration:none">{esc(x["title"])}</a></h3>'
        f'<p class="text-sm">{esc(x["summary"])}</p>'
        f'<span class="text-sm text-muted">{esc(x["date"])}</span>'
        f'<a class="link-arrow" href="/{x["format"]}/#{x["slug"]}">{"Register" if x.get("status")=="upcoming" else ("Watch replay" if x.get("status")=="replay" else "Read more")} {ICONS["arrow-right"]}</a>'
        f'</article>'
        for x in whats_new
    )

    home_body = f'''<section class="hero">
  <div class="container hero__split">
    <div class="hero__inner">
      <span class="eyebrow">RxLogix Unified Safety Platform</span>
      <h1><span class="hero-line">You discover <span class="hero-accent">medicines.</span></span> <span class="hero-line">We power <span class="hero-accent">drug safety.</span></span></h1>
      <p class="hero__subtitle">One AI-powered pharmacovigilance platform unifying case management, regulatory reporting, and signal detection—built for speed and global inspection readiness.</p>
      <div class="hero__trust-strip">
        <span class="hero__trust-pill">{ICONS["shield"]} U.S. FDA &amp; EMA Deployed</span>
        <span class="hero__trust-pill">105+ Global Organizations</span>
        <span class="hero__trust-pill">SOC 2 Type II · ISO 27001</span>
      </div>
    </div>
    <div class="hero__visual-col">
      <figure class="hero__frame">
        <img class="hero__media" src="/assets/images/hero-safety-platform.jpg" alt="Split visual showing a female researcher in a white lab coat and glasses in a bright white laboratory shaking hands at the center with a male executive in a dark formal suit inside a minimal office" width="1344" height="756" fetchpriority="high">
      </figure>
      <div class="hero__actions">
        <a class="btn btn--primary" href="/platform/">Explore the Platform {ICONS["arrow-right"]}</a>
        <button type="button" class="btn btn--outline" data-open-dialog="brand-film-modal" data-film-start="brand-film-2026">{ICONS["play"]} Watch Film</button>
      </div>
    </div>
  </div>
</section>

<section class="equation-bar" aria-label="RxLogix platform structure">
  <div class="container">
    <div class="equation-grid">
      <a class="eq-link eq-shape--capsule" href="/platform/#core-products">
        <span class="eq-num">3</span>
        <span><span class="eq-label">Core Products</span><span class="eq-sub">Cases · Reports · Signal</span></span>
      </a>
      <span class="eq-times" aria-hidden="true">×</span>
      <a class="eq-link eq-shape--capsule" href="/platform/">
        <span class="eq-num">14</span>
        <span><span class="eq-label">Connected Modules</span><span class="eq-sub">Full unfiltered list</span></span>
      </a>
      <span class="eq-times" aria-hidden="true">×</span>
      <a class="eq-link eq-shape--capsule" href="/solutions/">
        <span class="eq-num">8</span>
        <span><span class="eq-label">Domains</span><span class="eq-sub">Safety &amp; medical areas</span></span>
      </a>
      <span class="eq-times" aria-hidden="true">×</span>
      <a class="eq-link eq-shape--capsule" href="/pvone-ai/">
        <span class="eq-num">1</span>
        <span><span class="eq-label">Intelligence Layer</span><span class="eq-sub">PVOne.AI across all 3</span></span>
      </a>
    </div>
  </div>
</section>

<section class="section" id="core-products">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <span class="eyebrow">Start with your task</span>
        <h2>Three core products. One unified platform.</h2>
        <p class="section-head__intro">Pick the task your team handles today to open the matching product directly.</p>
      </div>
      <a class="btn btn--outline" href="/platform/">Explore the Platform {ICONS["arrow-right"]}</a>
    </div>
    <div class="grid-3">{core_cards}</div>
  </div>
</section>

<section class="section section--surface domains-section" id="domains-orbit-section">
  <div class="lab-orbit-bg" aria-hidden="true">
    <div class="lab-orbit-ring lab-orbit-ring--outer">
      <span class="lab-orbit-item" style="top:0;left:50%"><span class="lab-icon-spin"><svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6M10 3v6.5L5.5 18a2 2 0 0 0 1.8 3h9.4a2 2 0 0 0 1.8-3L14 9.5V3M7.5 15h9"/></svg></span></span>
      <span class="lab-orbit-item" style="top:25%;left:93.3%"><span class="lab-icon-spin"><svg viewBox="0 0 24 24" width="42" height="42" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="8" width="16" height="8" rx="4" transform="rotate(-35 12 12)"/><line x1="9.5" y1="8.5" x2="14.5" y2="15.5"/></svg></span></span>
      <span class="lab-orbit-item" style="top:75%;left:93.3%"><span class="lab-icon-spin"><svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 18h8M3 22h18M14 22a7 7 0 1 0 0-14h-1M9 14h2M9 12a2 2 0 0 1-2-2V6h6v4a2 2 0 0 1-2 2z"/></svg></span></span>
      <span class="lab-orbit-item" style="top:100%;left:50%"><span class="lab-icon-spin"><svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 3 20 7.5 20 16.5 12 21 4 16.5 4 7.5"/><circle cx="12" cy="12" r="2.5"/><line x1="12" y1="3" x2="12" y2="9.5"/></svg></span></span>
      <span class="lab-orbit-item" style="top:75%;left:6.7%"><span class="lab-icon-spin"><svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6M10 3v14a2 2 0 1 0 4 0V3M10 11h4"/></svg></span></span>
      <span class="lab-orbit-item" style="top:25%;left:6.7%"><span class="lab-icon-spin"><svg viewBox="0 0 24 24" width="42" height="42" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><circle cx="5" cy="6" r="2"/><circle cx="19" cy="6" r="2"/><circle cx="19" cy="18" r="2"/><line x1="6.7" y1="7.2" x2="9.8" y2="10.2"/><line x1="17.3" y1="7.2" x2="14.2" y2="10.2"/><line x1="17.3" y1="16.8" x2="14.2" y2="13.8"/></svg></span></span>
    </div>
    <div class="lab-orbit-ring lab-orbit-ring--inner">
      <span class="lab-orbit-item" style="top:14.6%;left:85.4%"><span class="lab-icon-spin--rev"><svg viewBox="0 0 24 24" width="36" height="36" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h4l2.5-6 3 12 2.5-6H20"/></svg></span></span>
      <span class="lab-orbit-item" style="top:85.4%;left:14.6%"><span class="lab-icon-spin--rev"><svg viewBox="0 0 24 24" width="36" height="36" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v18M3 12h18"/><circle cx="12" cy="12" r="8"/></svg></span></span>
      <span class="lab-orbit-item" style="top:14.6%;left:14.6%"><span class="lab-icon-spin--rev"><svg viewBox="0 0 24 24" width="36" height="36" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="4" width="10" height="16" rx="2"/><line x1="7" y1="9" x2="17" y2="9"/><line x1="10" y1="14" x2="14" y2="14"/></svg></span></span>
    </div>
  </div>
  <div class="container domains-section__content">
    <div class="section-head">
      <div class="section-head__copy">
        <span class="eyebrow">Solutions by domain</span>
        <h2>Eight safety and medical domains</h2>
        <p class="section-head__intro">Every domain connects your real-world challenge straight to a recommended starting product.</p>
      </div>
      <div class="flex-wrap">
        <button type="button" class="btn btn--outline btn--sm orbit-toggle-btn" data-toggle-orbit="domains-orbit-section" aria-pressed="false" aria-label="Pause decorative background motion">Pause bg</button>
        <a class="link-arrow" href="/solutions/">View all 8 domains {ICONS["arrow-right"]}</a>
      </div>
    </div>
    <div class="grid-4 domain-grid--linked">{domain_tiles}</div>
  </div>
</section>

<section class="section section--warm">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <span class="eyebrow">PVOne.AI · Explainable by design</span>
        <h2>AI suggests. Your experts decide.</h2>
        <p class="section-head__intro">Every suggestion records confidence, source text, and human edits inside an inspection-ready audit trail.</p>
      </div>
      <a class="btn btn--navy" href="/pvone-ai/">Explore PVOne.AI {ICONS["arrow-right"]}</a>
    </div>
    {_ai_split_block(show_detail_link=True)}
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <span class="eyebrow">Proven business value</span>
        <h2>Verified scale across global drug safety</h2>
        <p class="section-head__intro">Every published number displays its unit, qualified scope, and direct link to supporting evidence.</p>
      </div>
      <a class="link-arrow" href="/why-rxlogix/">Why RxLogix {ICONS["arrow-right"]}</a>
    </div>
    <div class="grid-4">{metric_cards}</div>
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <span class="eyebrow">Global trust &amp; security</span>
        <h2>Built for regulatory scrutiny</h2>
        <p class="section-head__intro">Authorized regulatory references and independent security certifications verified inside our Trust Center.</p>
      </div>
      <a class="link-arrow" href="/trust/">Open Trust Center {ICONS["arrow-right"]}</a>
    </div>
    <div class="reg-highlight-grid">
      <a class="reg-card" href="/regulatory-adoption/#fda">
        <span class="reg-card__icon">{ICONS["shield"]}</span>
        <div class="reg-card__body">
          <div class="flex-wrap" style="justify-content:space-between;gap:8px">
            <span class="badge badge--orange">Authorized Reference · United States</span>
            <span class="text-sm text-muted">Dec 2025</span>
          </div>
          <h3>U.S. Food and Drug Administration (FDA)</h3>
          <p class="text-sm">PV Surveillance Suite (PV Signal, PV Reports, PV Analytics &amp; PV DataHub) — ~2M annual cases.</p>
          <span class="link-arrow">View FDA reference scope {ICONS["arrow-right"]}</span>
        </div>
      </a>
      <a class="reg-card" href="/regulatory-adoption/#ema">
        <span class="reg-card__icon">{ICONS["shield"]}</span>
        <div class="reg-card__body">
          <div class="flex-wrap" style="justify-content:space-between;gap:8px">
            <span class="badge badge--orange">Authorized Reference · Europe</span>
            <span class="text-sm text-muted">Dec 2025 · Jul 2026</span>
          </div>
          <h3>European Medicines Agency (EMA)</h3>
          <p class="text-sm">PV Signal &amp; PV Reports — 35M+ safety reports, expanded to 31 National Competent Authorities.</p>
          <span class="link-arrow">View EMA reference scope {ICONS["arrow-right"]}</span>
        </div>
      </a>
    </div>
    <div class="trust-subhead mt-4">
      <span class="trust-strip-label">Independent Certifications &amp; Compliance</span>
    </div>
    <div class="cert-highlight-grid mt-2">
      {"".join(
          f'<a class="cert-badge-card" href="/trust/">'
          f'<div class="flex-wrap" style="justify-content:space-between;gap:8px">'
          f'<span class="cert-badge-card__icon">{ICONS["shield"]}</span>'
          f'<span class="badge badge--ok">Current</span>'
          f'</div>'
          f'<h3>{esc(c["name"])}</h3>'
          f'<p class="text-sm">{esc(c["period"])}</p>'
          f'<span class="text-sm text-muted">{esc(c["authority"])}</span>'
          f'</a>'
          for c in CERTIFICATIONS if c["status"] == "approved"
      )}
    </div>
    <p class="text-sm text-muted mt-2">Regulatory references reflect authorized deployment scope only; no regulatory endorsement is implied.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="grid-2" style="align-items:center">
      <div class="card" style="padding:32px;border-left:5px solid var(--orange)">
        <span class="badge badge--orange">Featured Case Study</span>
        <h2>{esc(featured_cs["title"])}</h2>
        <p>{esc(featured_cs["summary"])}</p>
        <div class="mono-box mt-1"><strong>Measured outcome:</strong> {esc(featured_cs["outcome"])}<br><span class="text-sm text-muted">{esc(featured_cs["scope"])}</span></div>
        <div class="mt-2"><a class="btn btn--navy btn--sm" href="/case-studies/#{featured_cs["slug"]}">Read full case study {ICONS["arrow-right"]}</a></div>
      </div>
      <div>
        <img src="/assets/images/featured-case-results.jpg" alt="Minimalist 3D segmented pie chart with a highlighted orange segment beside a rising results bar panel, upward trend arrow, and verification checkmark shield on a white background" width="960" height="540" loading="lazy" style="border-radius:var(--radius-lg);border:1px solid var(--border);box-shadow:var(--shadow-md)">
      </div>
    </div>
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <span class="eyebrow">What’s new · Interact</span>
        <h2>Latest milestones, webinars &amp; events</h2>
        <p class="section-head__intro">Explore recent launches, upcoming conferences, and on-demand sessions from our global team.</p>
      </div>
      <a class="link-arrow" href="/interact/">Browse all Interact content {ICONS["arrow-right"]}</a>
    </div>
    <div class="grid-3">{whats_new_cards}</div>
  </div>
</section>

<section class="section section--navy">
  <div class="container" style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:24px">
    <div style="max-width:600px">
      <span class="eyebrow" style="color:#ffb085">Get started</span>
      <h2>See RxLogix configured for your safety team.</h2>
      <p class="mt-1">Choose your priority module and schedule a focused live walkthrough with our solution architects.</p>
    </div>
    <div class="flex-wrap">
      <a class="btn btn--primary" href="/request-a-demo/?source=homepage">Request a Demo {ICONS["arrow-right"]}</a>
      <a class="btn btn--ghost-light" href="/ownership-costs/">Compare Ownership Costs</a>
    </div>
  </div>
</section>
{_brand_film_modal()}'''

    pages["/"] = render_page(
        lang="en",
        path="/",
        alt_path="/ja/",
        title="Unified Drug Safety & Pharmacovigilance Platform",
        description="You discover medicines. We power drug safety. Unify PV Case Management, PV Reports, PV Signal, 14 connected modules, and PVOne.AI.",
        body_html=home_body,
    )

    # ── 2. PLATFORM INDEX (PLA-01: 4 / 5 / 4 / 1 = 14) ───────────────────────
    filter_buttons = '<button type="button" class="chip" data-module-filter="all" aria-pressed="true">All <span class="chip-count">14</span></button>'
    for g in GROUPS:
        filter_buttons += f'<button type="button" class="chip" data-module-filter="{g["slug"]}" aria-pressed="false">{esc(g["label"])} <span class="chip-count">{g["count"]}</span></button>'

    mod_cards = "".join(
        f'<article class="card" data-module-card data-group="{m["group"]}">'
        f'<div class="flex-wrap" style="justify-content:space-between">'
        f'<span class="badge {"badge--orange" if m["is_core"] else "badge--navy"}">{"Core Product" if m["is_core"] else esc(GROUPS_BY_SLUG[m["group"]]["label"])}</span>'
        f'<span class="text-sm text-muted">{esc(m["id"])}</span></div>'
        f'<h3><a href="/platform/{m["slug"]}/" style="text-decoration:none">{esc(m["name"])}</a></h3>'
        f'<p class="text-sm">{esc(m["benefit"])}</p>'
        f'<div class="flex-wrap mt-1">'
        f'<a class="link-arrow" href="/platform/{m["slug"]}/">Open module {ICONS["arrow-right"]}</a>'
        f'<a class="text-sm" href="/request-a-demo/?product={m["slug"]}">Request demo</a>'
        f'</div></article>'
        for m in MODULES
    )

    pages["/platform/"] = render_page(
        lang="en",
        path="/platform/",
        alt_path="/ja/platform/",
        title="Platform — All 14 Connected Modules",
        description="Explore RxLogix's 14 connected pharmacovigilance modules grouped across PV Case Management (4), PV Reports (5), PV Signal (4), and Shared Data (1).",
        breadcrumbs=[("Home", "/"), ("Platform", None)],
        extra_scripts=["platform.js"],
        body_html=f'''<section class="page-hero"><div class="container">
          <span class="eyebrow">Platform Explorer · 3 × 14 × 8 × 1</span>
          <h1>14 connected modules. One unified safety platform.</h1>
          <p class="page-hero__lead">Filter by product family to explore every module. PVOne.AI spans all three families and is not counted as a module.</p>
          <div class="flex-wrap mt-3" id="core-products">
            <a class="btn btn--primary btn--sm" href="/platform/pv-case-management/">Manage cases · PV Case Management</a>
            <a class="btn btn--primary btn--sm" href="/platform/pv-reports/">Prepare reports · PV Reports</a>
            <a class="btn btn--primary btn--sm" href="/platform/pv-signal/">Detect signals · PV Signal</a>
            <a class="btn btn--outline btn--sm" href="/platform/architecture/">Interactive Architecture Diagram</a>
          </div>
        </div></section>
        <section class="section"><div class="container">
          <div class="filter-bar" role="group" aria-label="Filter modules by product group">{filter_buttons}<span class="text-sm text-muted" id="module-filter-count" style="margin-left:auto">14 modules shown</span></div>
          <div class="grid-3">{mod_cards}</div>
        </div></section>''',
    )

    # ── 3. ARCHITECTURE (PLA-02) ─────────────────────────────────────────────
    arch_groups = []
    for g in [GROUPS_BY_SLUG["case-management"], GROUPS_BY_SLUG["reporting"], GROUPS_BY_SLUG["signal"]]:
        pills = "".join(
            f'<a class="arch-mod-pill {"is-core" if m["is_core"] else ""}" href="/platform/{m["slug"]}/">{esc(m["name"])}</a>'
            for m in MODULES if m["group"] == g["slug"]
        )
        arch_groups.append(
            f'<div class="arch-group-box" data-arch-group="{g["slug"]}">'
            f'<span class="task-kicker">{esc(g["task"])}</span>'
            f'<h3 class="mt-1">{esc(g["label"])} ({g["count"]})</h3>'
            f'<p class="text-sm mt-1">{esc(g["description"])}</p>'
            f'<div class="mt-2">{pills}</div></div>'
        )

    pages["/platform/architecture/"] = render_page(
        lang="en",
        path="/platform/architecture/",
        alt_path="/ja/platform/architecture/",
        title="Platform Architecture",
        description="Interactive architecture showing PVOne.AI across all 3 product groups and PV DataHub as the shared foundation.",
        breadcrumbs=[("Home", "/"), ("Platform", "/platform/"), ("Architecture", None)],
        extra_scripts=["platform.js"],
        body_html=f'''<section class="page-hero"><div class="container">
          <span class="eyebrow">Architecture Overview</span>
          <h1>One data foundation. One intelligence layer.</h1>
          <p class="page-hero__lead">Select any product family to highlight its connected modules. PVOne.AI spans every group and is never counted among the 14 modules.</p>
        </div></section>
        <section class="section"><div class="container">
          <div class="filter-bar">
            <button type="button" class="chip" data-arch-focus="all" aria-pressed="true" data-arch-note="Showing full architecture: 14 modules + PVOne.AI intelligence layer.">Show All</button>
            <button type="button" class="chip" data-arch-focus="case-management" aria-pressed="false" data-arch-note="PV Case Management (4 modules) runs on PV DataHub and PVOne.AI intake & review agents.">PV Case Management (4)</button>
            <button type="button" class="chip" data-arch-focus="reporting" aria-pressed="false" data-arch-note="PV Reports (5 modules) pulls locked snapshots from PV DataHub with PVOne.AI narrative support.">PV Reports (5)</button>
            <button type="button" class="chip" data-arch-focus="signal" aria-pressed="false" data-arch-note="PV Signal (4 modules) analyzes harmonized PV DataHub records with PVOne.AI synthesis.">PV Signal (4)</button>
          </div>
          <p class="text-sm text-muted" id="arch-focus-summary">Showing full architecture: 14 modules + PVOne.AI intelligence layer.</p>
          <div class="arch-diagram mt-2">
            <div class="arch-layer arch-layer--ai" data-arch-group="ai">
              <span class="badge badge--orange">Intelligence Layer (not counted as a module)</span>
              <h3 class="mt-1"><a href="/pvone-ai/">PVOne.AI — Agentic AI &amp; Human Governance Across All 3 Groups</a></h3>
              <p class="text-sm mt-1">Intake Structuring · Narrative Drafting · Query Copilot · Signal Evidence Synthesis · Immutable Audit Trails</p>
            </div>
            <div class="grid-3 mt-2">{"".join(arch_groups)}</div>
            <div class="arch-layer arch-layer--data mt-2" data-arch-group="shared-data">
              <span class="badge badge--navy">Shared Data Foundation (1 of 14 modules)</span>
              <h3 class="mt-1"><a href="/platform/pv-datahub/">PV DataHub — Common Safety Data Model &amp; Versioned Snapshots</a></h3>
              <p class="text-sm mt-1">Unifies Safety Case DBs, EDC Clinical Trials, FAERS, EVDAS, Literature &amp; Real-World Data</p>
            </div>
          </div>
          <details class="accordion mt-3">
            <summary>Accessible text alternative &amp; full module links</summary>
            <div class="accordion__body">
              <ul>
                {"".join(f'<li><a href="/platform/{m["slug"]}/"><strong>{esc(m["name"])}</strong></a> ({esc(GROUPS_BY_SLUG[m["group"]]["label"])}) — {esc(m["benefit"])}</li>' for m in MODULES)}
                <li><a href="/pvone-ai/"><strong>PVOne.AI</strong></a> (Intelligence layer spanning all three groups; excluded from the 14-module count)</li>
              </ul>
            </div>
          </details>
        </div></section>''',
    )

    # ── 4. ALL 14 INDIVIDUAL MODULE PAGES (PLA-03..05, MOD-01..14, USA-05) ───
    for m in MODULES:
        grp = GROUPS_BY_SLUG[m["group"]]
        wf_html = "".join(
            f'<div class="workflow-step"><div class="workflow-step__num">Step {i+1}</div><div class="workflow-step__title">{esc(step)}</div></div>'
            for i, step in enumerate(m["workflow"])
        )
        caps_html = "".join(f'<li>{esc(c)}</li>' for c in m["capabilities"])
        rel_html = "".join(
            f'<a class="arch-mod-pill" href="/platform/{rs}/">{esc(MODULES_BY_SLUG[rs]["name"])}</a>'
            for rs in m["related"] if rs in MODULES_BY_SLUG
        )
        dur_sec = int(m["video_duration"].replace("s", ""))
        cues = [
            {"t": 0, "text": m["transcript"].split(". ")[0] + "."},
            {"t": dur_sec // 3, "text": (m["transcript"].split(". ")[1] + ".") if len(m["transcript"].split(". ")) > 1 else m["benefit"]},
            {"t": (dur_sec * 2) // 3, "text": m["transcript"].split(". ")[-1]},
        ]
        player = render_storyboard_player(
            f"mod-{m['slug']}",
            m["image"],
            m["image_alt"],
            dur_sec,
            cues,
            m["transcript"],
            m["video_title"],
        )

        mod_body = f'''<section class="page-hero">
          <div class="container page-hero__split">
            <div>
              <span class="eyebrow">{esc(m["id"])} · {esc(grp["label"])} ({esc(m["abbr"])})</span>
              <h1>{esc(m["name"])}</h1>
              <p class="page-hero__lead">{esc(m["benefit"])}</p>
              <div class="flex-wrap mt-3">
                <a class="btn btn--primary" href="/request-a-demo/?product={m["slug"]}&source=module-{m["slug"]}">Request {esc(m["name"])} Demo {ICONS["arrow-right"]}</a>
                <a class="btn btn--outline" href="/platform/">All 14 Modules</a>
              </div>
            </div>
            <div class="page-hero__media">
              <img src="{m["image"]}" alt="{esc(m["image_alt"])}" width="960" height="540">
            </div>
          </div>
        </section>

        <section class="section">
          <div class="container">
            <div class="grid-2">
              <div class="card"><span class="badge badge--danger">Business Problem</span><h3>Why teams modernize</h3><p>{esc(m["problem"])}</p></div>
              <div class="card"><span class="badge badge--ok">Business Value</span><h3>Unified platform impact</h3><p>{esc(m["value_metric"])}</p></div>
            </div>
            <div class="mt-4">
              <h2>End-to-end workflow</h2>
              <div class="workflow-row mt-2">{wf_html}</div>
            </div>
            <div class="mt-4">
              {render_module_example(m)}
            </div>
          </div>
        </section>

        <section class="section section--surface">
          <div class="container">
            <div class="grid-2" style="align-items:start">
              <div>
                <span class="eyebrow">Product overview · {esc(m["video_duration"])}</span>
                <h2>See {esc(m["name"])} in action</h2>
                <p class="mt-1">All visuals use synthetic demonstration data—zero patient or customer identifiers.</p>
                <div class="mt-2">{player}</div>
              </div>
              <div>
                <details class="accordion" open>
                  <summary>Core capabilities</summary>
                  <div class="accordion__body"><ul>{caps_html}</ul></div>
                </details>
                <details class="accordion" open>
                  <summary>How PVOne.AI supports {esc(m["name"])}</summary>
                  <div class="accordion__body">
                    <p>{esc(m["ai_use"])}</p>
                    <a class="link-arrow mt-2" href="/pvone-ai/">Explore PVOne.AI governance {ICONS["arrow-right"]}</a>
                  </div>
                </details>
                <details class="accordion">
                  <summary>Positioning &amp; related modules</summary>
                  <div class="accordion__body">
                    <p>{esc(m["positioning"])}</p>
                    <div class="mt-2">{rel_html}</div>
                  </div>
                </details>
              </div>
            </div>
          </div>
        </section>'''

        pages[f"/platform/{m['slug']}/"] = render_page(
            lang="en",
            path=f"/platform/{m['slug']}/",
            alt_path=f"/ja/platform/{m['slug']}/",
            title=m["name"],
            description=m["benefit"],
            breadcrumbs=[("Home", "/"), ("Platform", "/platform/"), (m["name"], None)],
            extra_scripts=["platform.js"],
            body_attrs=f'data-product-slug="{m["slug"]}"',
            body_html=mod_body,
        )

    # ── 5. SOLUTIONS INDEX (SOL-01) & 8 DOMAIN PAGES (SOL-02, DOM-01..08) ────
    mod_opts = "".join(f'<option value="{m["slug"]}">{esc(m["name"])}</option>' for m in MODULES)
    dom_cards = "".join(
        f'<article class="card" data-domain-card data-modules="{",".join(d["related_modules"])}">'
        f'<span class="icon-badge">{ICONS[d["icon"]]}</span>'
        f'<h3><a href="/solutions/{d["slug"]}/" style="text-decoration:none">{esc(d["name"])}</a></h3>'
        f'<p class="text-sm">{esc(d["summary"])}</p>'
        f'<p class="text-sm text-muted"><strong>Recommended start:</strong> {esc(MODULES_BY_SLUG[d["recommended_product"]]["name"])}</p>'
        f'<a class="link-arrow" href="/solutions/{d["slug"]}/">View domain use case {ICONS["arrow-right"]}</a>'
        f'</article>'
        for d in DOMAINS
    )

    pages["/solutions/"] = render_page(
        lang="en",
        path="/solutions/",
        alt_path="/ja/solutions/",
        title="Solutions — 8 Safety & Medical Domains",
        description="Explore all 8 safety and medical domains mapped directly to RxLogix modules and real-world workflows.",
        breadcrumbs=[("Home", "/"), ("Solutions", None)],
        extra_scripts=["platform.js"],
        body_html=f'''<section class="page-hero"><div class="container">
          <span class="eyebrow">Solutions Directory · 8 Domains</span>
          <h1>Built for every safety and medical domain.</h1>
          <p class="page-hero__lead">Filter by module or select a domain below to see a reviewed example and recommended starting product.</p>
        </div></section>
        <section class="section"><div class="container">
          <div class="filter-bar">
            <label for="domain-module-filter" class="text-sm" style="font-weight:700;color:var(--navy)">Filter by module:</label>
            <select id="domain-module-filter" style="min-height:42px;padding:8px 12px;border-radius:8px;border:1.5px solid var(--border-strong)">
              <option value="all">All modules (8 domains)</option>{mod_opts}
            </select>
            <button type="button" class="btn btn--outline btn--sm" id="domain-filter-reset">Reset</button>
            <span class="text-sm text-muted" id="domain-filter-count" style="margin-left:auto">8 of 8 domains</span>
          </div>
          <div class="grid-4">{dom_cards}</div>
        </div></section>''',
    )

    for d in DOMAINS:
        rec = MODULES_BY_SLUG[d["recommended_product"]]
        ex_rows = "".join(f'<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>' for k, v in d["example_fields"])
        rel_pills = "".join(f'<a class="arch-mod-pill" href="/platform/{ms}/">{esc(MODULES_BY_SLUG[ms]["name"])}</a>' for ms in d["related_modules"])
        pages[f"/solutions/{d['slug']}/"] = render_page(
            lang="en",
            path=f"/solutions/{d['slug']}/",
            alt_path=f"/ja/solutions/{d['slug']}/",
            title=f"{d['name']} Solutions",
            description=d["summary"],
            breadcrumbs=[("Home", "/"), ("Solutions", "/solutions/"), (d["name"], None)],
            body_html=f'''<section class="page-hero"><div class="container">
              <span class="eyebrow">{esc(d["id"])} · Domain Solution</span>
              <h1>{esc(d["name"])}</h1>
              <p class="page-hero__lead">{esc(d["summary"])}</p>
              <div class="flex-wrap mt-3">
                <a class="btn btn--primary" href="/request-a-demo/?domain={d["slug"]}&product={rec["slug"]}">Request {esc(d["name"])} Demo {ICONS["arrow-right"]}</a>
                <a class="btn btn--outline" href="/solutions/">All 8 Domains</a>
              </div>
            </div></section>
            <section class="section"><div class="container">
              <div class="grid-2">
                <div class="card"><span class="badge badge--danger">Buyer Problem</span><h3>The challenge</h3><p>{esc(d["buyer_problem"])}</p></div>
                <div class="card" style="border-top:4px solid var(--orange)">
                  <span class="badge badge--orange">Recommended Starting Point</span>
                  <h3><a href="/platform/{rec["slug"]}/" style="text-decoration:none">{esc(rec["name"])}</a></h3>
                  <p>{esc(d["recommended_why"])}</p>
                  <a class="link-arrow" href="/platform/{rec["slug"]}/">Open {esc(rec["name"])} {ICONS["arrow-right"]}</a>
                </div>
              </div>
              <div class="card mt-3">
                <h3>{esc(d["example_title"])}</h3>
                <div class="table-wrap mt-1"><table class="data-table"><tbody>{ex_rows}</tbody></table></div>
              </div>
              <div class="grid-2 mt-3">
                <div class="card"><h4>Related modules</h4><div class="mt-1">{rel_pills}</div></div>
                <div class="card"><h4>Availability &amp; Roadmap</h4>
                  <p class="text-sm"><span class="badge badge--ok">Current</span> {esc(d["availability"])}</p>
                  <p class="text-sm mt-1"><span class="badge badge--warn">Future Roadmap</span> {esc(d["future_features"])}</p>
                </div>
              </div>
            </div></section>''',
        )

    # ── 6. PVOne.AI HUB (PVO-01..03) ─────────────────────────────────────────
    uc_cards = "".join(
        f'<article class="card">'
        f'<span class="badge badge--orange">{esc(u["product"])}</span>'
        f'<h3>{esc(u["title"])}</h3>'
        f'<div class="mono-box"><strong>Input:</strong> {esc(u["input"])}</div>'
        f'<div class="mono-box"><strong>AI Output:</strong> {esc(u["output"])}</div>'
        f'<p class="text-sm"><strong>Responsible Reviewer:</strong> {esc(u["reviewer"])}</p>'
        f'<a class="link-arrow" href="{u["product_url"]}">Open {esc(u["product"])} {ICONS["arrow-right"]}</a>'
        f'</article>'
        for u in CROSS_PRODUCT_USE_CASES
    )
    pages["/pvone-ai/"] = render_page(
        lang="en",
        path="/pvone-ai/",
        alt_path="/ja/pvone-ai/",
        title="PVOne.AI — Intelligence Layer",
        description="Fourth-generation Agentic AI layer supporting PV Case Management, PV Reports, and PV Signal with full human governance.",
        breadcrumbs=[("Home", "/"), ("PVOne.AI", None)],
        body_html=f'''<section class="page-hero"><div class="container page-hero__split">
          <div>
            <span class="eyebrow">1 Intelligence Layer · Launched April 2026</span>
            <h1>PVOne.AI powers all three products.</h1>
            <p class="page-hero__lead">Domain-trained, explainable Agentic AI accelerating intake, reporting, and signal review—while humans always hold final authority.</p>
            <div class="flex-wrap mt-3">
              <a class="btn btn--primary" href="/pvone-ai/agents/">AI Agents Directory</a>
              <a class="btn btn--outline" href="/pvone-ai/governance/">AI Governance &amp; Audit</a>
            </div>
          </div>
          <div class="page-hero__media"><img src="/assets/images/ai-governance.jpg" alt="Medical reviewer confirming AI-suggested safety coding" width="960" height="540"></div>
        </div></section>
        <section class="section" id="ai-example"><div class="container">
          <h2>Featured AI suggestion vs. human decision</h2>
          <p class="mt-1">The exact same reviewed example featured on our homepage.</p>
          <div class="mt-2">{_ai_split_block(show_detail_link=False)}</div>
        </div></section>
        <section class="section section--surface"><div class="container">
          <h2>One AI layer across all three core products</h2>
          <div class="grid-3 mt-3">{uc_cards}</div>
        </div></section>''',
    )

    wf_list = sorted(set(a["workflow"] for a in AGENTS))
    ag_btns = '<button type="button" class="chip" data-agent-filter="all" aria-pressed="true">All Workflows</button>' + "".join(
        f'<button type="button" class="chip" data-agent-filter="{esc(w)}" aria-pressed="false">{esc(w)}</button>' for w in wf_list
    )
    ag_cards = "".join(
        f'<article class="card" data-agent-card data-workflow="{esc(a["workflow"])}">'
        f'<div class="flex-wrap" style="justify-content:space-between"><span class="badge {"badge--ok" if a["status"]=="Released" else "badge--warn"}">{esc(a["status"])}</span><span class="text-sm text-muted">{esc(a["id"])}</span></div>'
        f'<h3>{esc(a["name"])}</h3>'
        f'<p class="text-sm">{esc(a["purpose"])}</p>'
        f'<div class="mono-box"><strong>Trigger:</strong> {esc(a["trigger"])}<br><strong>Output:</strong> {esc(a["output"])}<br><strong>Human Review:</strong> {esc(a["review_point"])}<br><strong>Sample Task:</strong> {esc(a["sample_task"])}</div>'
        f'<a class="link-arrow" href="/platform/{a["related_module"]}/">Related: {esc(MODULES_BY_SLUG[a["related_module"]]["name"])} {ICONS["arrow-right"]}</a>'
        f'</article>'
        for a in AGENTS
    )
    pages["/pvone-ai/agents/"] = render_page(
        lang="en",
        path="/pvone-ai/agents/",
        alt_path="/ja/pvone-ai/agents/",
        title="PVOne.AI Agents Directory",
        description="Filter approved and roadmap PVOne.AI agents by pharmacovigilance workflow.",
        breadcrumbs=[("Home", "/"), ("PVOne.AI", "/pvone-ai/"), ("Agents", None)],
        extra_scripts=["platform.js"],
        body_html=f'''<section class="page-hero"><div class="container">
          <span class="eyebrow">PVOne.AI · Agent Directory</span>
          <h1>Approved agents with built-in review points.</h1>
          <p class="page-hero__lead">Filter by workflow to inspect triggers, outputs, and mandatory human sign-off. Unreleased agents are labeled separately.</p>
        </div></section>
        <section class="section"><div class="container">
          <div class="filter-bar">{ag_btns}</div>
          <div class="grid-2">{ag_cards}</div>
        </div></section>''',
    )

    trace_html = "".join(
        f'<div class="workflow-step"><div class="workflow-step__num">{esc(t["actor"])}</div><div class="workflow-step__title mt-1">{esc(t["step"])}</div><p class="text-sm mt-1">{esc(t["detail"])}</p><p class="text-sm text-muted mt-1">{esc(t["meta"])}</p></div>'
        for t in GOVERNANCE_TRACE
    )
    pages["/pvone-ai/governance/"] = render_page(
        lang="en",
        path="/pvone-ai/governance/",
        alt_path="/ja/pvone-ai/governance/",
        title="PVOne.AI Governance & Decision History",
        description="Inspectable AI governance tracing synthetic input, suggested field, confidence, model version, and physician override.",
        breadcrumbs=[("Home", "/"), ("PVOne.AI", "/pvone-ai/"), ("Governance", None)],
        body_html=f'''<section class="page-hero"><div class="container">
          <span class="eyebrow">PVOne.AI · Inspection-Ready Governance</span>
          <h1>Every AI suggestion leaves a complete audit trace.</h1>
          <p class="page-hero__lead">Reviewers can inspect original input, confidence score, model version, human correction, and immutable electronic signature.</p>
        </div></section>
        <section class="section"><div class="container">
          <div class="workflow-row">{trace_html}</div>
          <div class="card mt-4" style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:16px">
            <div><h3>Want to inspect governance controls live?</h3><p class="text-sm">Request a technical walkthrough with our AI &amp; GxP validation architects.</p></div>
            <a class="btn btn--primary" href="/request-a-demo/?product=pv-case-management&source=ai-governance">Request Governance Demo {ICONS["arrow-right"]}</a>
          </div>
        </div></section>''',
    )

    # ── 7. VALUE PAGES (VAL-01..08) ──────────────────────────────────────────
    pages["/why-rxlogix/"] = render_page(
        lang="en",
        path="/why-rxlogix/",
        alt_path="/ja/why-rxlogix/",
        title="Why RxLogix",
        description="Platform breadth, regulatory adoption, Agentic AI innovation, and verifiable business outcomes.",
        breadcrumbs=[("Home", "/"), ("Why RxLogix", None)],
        body_html=f'''<section class="page-hero"><div class="container">
          <span class="eyebrow">Why RxLogix</span>
          <h1>One platform trusted where drug safety cannot fail.</h1>
          <p class="page-hero__lead">Four reasons leading pharmaceutical companies and global regulators consolidate onto RxLogix.</p>
        </div></section>
        <section class="section"><div class="container">
          <div class="grid-2">
            <div class="card"><h3>1. Platform breadth</h3><p>3 core products and 14 connected modules unified on PV DataHub with zero duplicate ETL.</p><a class="link-arrow" href="/platform/">Explore all 14 modules {ICONS["arrow-right"]}</a></div>
            <div class="card"><h3>2. Regulatory adoption</h3><p>Deployed by U.S. FDA (~2M annual cases) and EMA (35M+ reports, 31 authorities).</p><a class="link-arrow" href="/regulatory-adoption/">View authorized references {ICONS["arrow-right"]}</a></div>
            <div class="card"><h3>3. Governed AI innovation</h3><p>PVOne.AI launched April 2026 embeds explainable Agentic AI across every core workflow.</p><a class="link-arrow" href="/innovation/">See release history {ICONS["arrow-right"]}</a></div>
            <div class="card"><h3>4. Measurable business results</h3><p>Replace fragmented legacy stacks and cut ongoing validation and maintenance overhead.</p><a class="link-arrow" href="/case-studies/">Read case studies {ICONS["arrow-right"]}</a></div>
          </div>
          <div class="flex-wrap mt-4">
            <a class="btn btn--outline" href="/build-vs-buy/">Build vs. Buy Comparison</a>
            <a class="btn btn--outline" href="/ownership-costs/">Ownership Costs &amp; Calculator</a>
            <a class="btn btn--outline" href="/roi/">ROI Business Case</a>
            <a class="btn btn--navy" href="/trust/">Trust Center</a>
          </div>
        </div></section>''',
    )

    pages["/build-vs-buy/"] = render_page(
        lang="en",
        path="/build-vs-buy/",
        alt_path="/ja/build-vs-buy/",
        title="Build vs. Buy Comparison",
        description="Compare staffing, maintenance, validation, duplicate work, and AI operating costs side by side.",
        breadcrumbs=[("Home", "/"), ("Why RxLogix", "/why-rxlogix/"), ("Build vs. Buy", None)],
        body_html='''<section class="page-hero"><div class="container">
          <span class="eyebrow">Build vs. Buy</span>
          <h1>Compare total operating burden honestly.</h1>
          <p class="page-hero__lead">Custom in-house software looks cheap on day one—until regulatory upgrades, validation, and AI governance compound.</p>
        </div></section>
        <section class="section"><div class="container">
          <div class="table-wrap"><table class="data-table">
            <thead><tr><th>Category</th><th>Custom In-House Build</th><th>RxLogix SaaS Subscription</th></tr></thead>
            <tbody>
              <tr><td><strong>Staffing</strong></td><td>Dedicated engineers, QA validators, cloud SREs &amp; PV SMEs year-round.</td><td>Lean safety ops team backed by RxLogix product engineering &amp; support.</td></tr>
              <tr><td><strong>Maintenance &amp; Upgrades</strong></td><td>Manual regulatory dictionary, E2B(R3), and security patching cycles.</td><td>Continuous cloud upgrades aligned to FDA, EMA, and PMDA changes.</td></tr>
              <tr><td><strong>GxP Validation</strong></td><td>Re-execute full IQ/OQ/PQ from scratch on every internal release.</td><td>Pre-validated release packs reduce recurring customer validation effort.</td></tr>
              <tr><td><strong>Duplicate Work</strong></td><td>Separate ETL scripts between case DB, reporting, and signal silos.</td><td>Single PV DataHub eliminates duplicate pipelines and count drift.</td></tr>
              <tr><td><strong>AI Operating Costs</strong></td><td>Self-fund model evaluation, governance logs, security &amp; prompt ops.</td><td>PVOne.AI built in with versioned audit trails and human review controls.</td></tr>
            </tbody>
          </table></div>
          <div class="mt-3">
            <details class="accordion"><summary>Cost &amp; budget questions</summary><div class="accordion__body"><p>Hidden internal salaries and delayed regulatory readiness frequently exceed upfront license fees within 24 months. Review our <a href="/ownership-costs/">Ownership Costs breakdown</a>.</p></div></details>
            <details class="accordion"><summary>Ongoing operational work</summary><div class="accordion__body"><p>Every global regulatory mandate triggers schema updates, re-validation, and regression testing. SaaS shifts core platform maintenance to a specialist vendor.</p></div></details>
            <details class="accordion"><summary>AI governance &amp; safety questions</summary><div class="accordion__body"><p>Inspection-ready AI requires immutable suggestions, model version tracking, and human-in-the-loop sign-off—included inside <a href="/pvone-ai/governance/">PVOne.AI</a>.</p></div></details>
          </div>
          <div class="flex-wrap mt-3">
            <a class="btn btn--primary" href="/ownership-costs/">Open Ownership Costs &amp; Calculator</a>
            <a class="btn btn--outline" href="/webinars/#aggregate-reporting-automation-webinar">Register for Build vs. Buy Webinar</a>
          </div>
        </div></section>''',
    )

    pages["/ownership-costs/"] = render_page(
        lang="en",
        path="/ownership-costs/",
        alt_path="/ja/ownership-costs/",
        title="Ownership Costs & TCO Calculator",
        description="One-time vs recurring cost breakdown and interactive 3- or 5-year Build vs SaaS calculator.",
        breadcrumbs=[("Home", "/"), ("Why RxLogix", "/why-rxlogix/"), ("Ownership Costs", None)],
        extra_scripts=["calculators.js"],
        body_html='''<section class="page-hero"><div class="container">
          <span class="eyebrow">Ownership Costs · USD · 3–5 Year Model</span>
          <h1>See one-time and recurring costs side by side.</h1>
          <p class="page-hero__lead">Separate initial implementation from multi-year operating expenses using transparent assumptions.</p>
        </div></section>
        <section class="section"><div class="container">
          <div class="table-wrap"><table class="data-table">
            <thead><tr><th>Cost Type</th><th>Cost Driver</th><th>In-House Build (Illustrative)</th><th>RxLogix SaaS (Illustrative)</th></tr></thead>
            <tbody>
              <tr><td>One-Time</td><td>Staffing, design &amp; data migration</td><td>$900,000</td><td>$280,000</td></tr>
              <tr><td>One-Time</td><td>Initial validation &amp; integrations</td><td>$350,000</td><td>$120,000</td></tr>
              <tr><td>Recurring / yr</td><td>Infrastructure, upgrades &amp; security</td><td>$420,000 / yr</td><td>Included in subscription</td></tr>
              <tr><td>Recurring / yr</td><td>Validation &amp; subscription fees</td><td>$260,000 / yr</td><td>$380,000 / yr</td></tr>
            </tbody>
          </table></div>
          <p class="text-sm text-muted mt-1">Assumptions: Illustrative enterprise mid-size portfolio in USD. Actual pricing depends on modules, user counts, and migration scope.</p>

          <div class="card mt-4" id="tco-calculator">
            <div class="flex-wrap" style="justify-content:space-between">
              <h2>Interactive TCO Calculator</h2>
              <span class="badge badge--warn">Preview · Later Priority</span>
            </div>
            <p class="text-sm">Compare equal or custom scenarios across 3 or 5 years. Equal inputs produce $0 difference.</p>
            <div class="form-grid mt-2">
              <div class="field"><label for="tco-years">Comparison period</label><select id="tco-years"><option value="3">3 Years</option><option value="5" selected>5 Years</option></select></div>
              <div class="field"><label for="tco-build-init">Build — One-time setup (USD)</label><input id="tco-build-init" type="number" min="0" value="1250000"></div>
              <div class="field"><label for="tco-build-annual">Build — Annual recurring (USD)</label><input id="tco-build-annual" type="number" min="0" value="680000"></div>
              <div class="field"><label for="tco-sub-init">SaaS — One-time onboarding (USD)</label><input id="tco-sub-init" type="number" min="0" value="400000"></div>
              <div class="field"><label for="tco-sub-annual">SaaS — Annual subscription (USD)</label><input id="tco-sub-annual" type="number" min="0" value="380000"></div>
            </div>
            <div class="alert alert--danger mt-2" id="tco-error" hidden></div>
            <div class="grid-3 mt-3">
              <div class="mono-box"><strong>Build Total</strong><div id="tco-out-build" style="font-size:1.2rem;font-weight:800;color:var(--navy)">—</div><div style="height:10px;background:var(--border);border-radius:99px;margin-top:8px"><div id="tco-bar-build" style="height:100%;background:var(--navy);border-radius:99px;width:50%"></div></div></div>
              <div class="mono-box"><strong>RxLogix SaaS Total</strong><div id="tco-out-sub" style="font-size:1.2rem;font-weight:800;color:var(--orange-ink)">—</div><div style="height:10px;background:var(--border);border-radius:99px;margin-top:8px"><div id="tco-bar-sub" style="height:100%;background:var(--orange);border-radius:99px;width:50%"></div></div></div>
              <div class="mono-box"><strong>Net Difference</strong><div id="tco-out-diff" style="font-size:1.2rem;font-weight:800;color:var(--ok)">—</div></div>
            </div>
          </div>
        </div></section>''',
    )

    pages["/roi/"] = render_page(
        lang="en",
        path="/roi/",
        alt_path="/ja/roi/",
        title="ROI Business Case",
        description="Transparent ROI calculation using baseline, benefit, cost, and time period.",
        breadcrumbs=[("Home", "/"), ("Why RxLogix", "/why-rxlogix/"), ("ROI", None)],
        extra_scripts=["calculators.js"],
        body_html='''<section class="page-hero"><div class="container">
          <span class="eyebrow">Business Case &amp; ROI</span>
          <h1>Transparent, auditable ROI methodology.</h1>
          <p class="page-hero__lead">Every published ROI example states its baseline, quantified benefit, total cost, and evaluation period.</p>
        </div></section>
        <section class="section"><div class="container">
          <div class="card" id="roi-calculator">
            <h2>Synthetic ROI Example &amp; Formula</h2>
            <p class="text-sm">Formula: <code>ROI = ((Benefit − Cost) / Cost) × 100</code>. Setting Cost to 0 safely displays <strong>Unavailable</strong>.</p>
            <div class="form-grid mt-2">
              <div class="field"><label for="roi-benefit">Total Benefit (synthetic units)</label><input id="roi-benefit" type="number" value="150"></div>
              <div class="field"><label for="roi-cost">Total Cost (synthetic units)</label><input id="roi-cost" type="number" value="100"></div>
            </div>
            <div class="mono-box mt-3"><strong>Calculated ROI:</strong> <span id="roi-result" style="font-size:1.6rem;font-weight:800;color:var(--orange-ink);margin-left:8px">50%</span></div>
          </div>
          <div class="flex-wrap mt-3">
            <a class="btn btn--outline" href="/case-studies/">View Approved Customer Evidence</a>
            <a class="btn btn--primary" href="/request-a-demo/?source=roi">Request Custom Value Assessment</a>
          </div>
        </div></section>''',
    )

    pages["/regulatory-adoption/"] = render_page(
        lang="en",
        path="/regulatory-adoption/",
        alt_path="/ja/regulatory-adoption/",
        title="Regulatory Adoption",
        description="Authorized public regulator references for U.S. FDA and European Medicines Agency deployments.",
        breadcrumbs=[("Home", "/"), ("Why RxLogix", "/why-rxlogix/"), ("Regulatory Adoption", None)],
        body_html='''<section class="page-hero"><div class="container">
          <span class="eyebrow">Regulatory Adoption</span>
          <h1>Scale proven with major health authorities.</h1>
          <p class="page-hero__lead">Authorized public deployment references. Listing a deployment scope never implies agency endorsement.</p>
        </div></section>
        <section class="section"><div class="container">
          <div class="grid-2">
            <article class="card" id="fda">
              <span class="badge badge--navy">United States · Dec 2025 Milestone</span>
              <h2>U.S. Food and Drug Administration (FDA)</h2>
              <p><strong>Scope:</strong> PV Surveillance Suite (PV Signal, PV Reports, PV Analytics, and PV DataHub) supporting ~2M annual cases and automated weekly safety surveillance.</p>
              <a class="link-arrow" href="/case-studies/#fda-surveillance">Read public FDA case study →</a>
            </article>
            <article class="card" id="ema">
              <span class="badge badge--navy">Europe · Dec 2025 / Jul 2026</span>
              <h2>European Medicines Agency (EMA)</h2>
              <p><strong>Scope:</strong> PV Signal and PV Reports platform managing 35M+ safety reports, expanded in July 2026 to onboard 31 National Competent Authorities.</p>
              <a class="link-arrow" href="/case-studies/#ema-nca-expansion">Read public EMA case study →</a>
            </article>
          </div>
          <div class="alert mt-3"><strong>Non-endorsement notice:</strong> References reflect publicly announced technology deployment scopes and dates only. No endorsement by any regulatory authority is stated or implied.</div>
        </div></section>''',
    )

    rel_mod_opts = "".join(f'<option value="{m["slug"]}">{esc(m["name"])}</option>' for m in MODULES)
    rel_rows = "".join(
        f'<tr data-release-row data-module="{r["module"]}">'
        f'<td>{esc(r["date"])}</td><td><strong>{esc(r["version"])}</strong></td>'
        f'<td><a href="/platform/{r["module"]}/">{esc(MODULES_BY_SLUG[r["module"]]["name"])}</a></td>'
        f'<td><strong>{esc(r["title"])}</strong><br><span class="text-sm text-muted">{esc(r["notes"])}</span></td>'
        f'<td><span class="badge {"badge--ok" if r["status"]=="Released" else "badge--warn"}">{esc(r["status"])}</span></td></tr>'
        for r in sorted(RELEASES, key=lambda x: x["date"], reverse=True)
    )
    pages["/innovation/"] = render_page(
        lang="en",
        path="/innovation/",
        alt_path="/ja/innovation/",
        title="Innovation & Release History",
        description="Chronological product release notes and separately labeled planned capabilities.",
        breadcrumbs=[("Home", "/"), ("Why RxLogix", "/why-rxlogix/"), ("Innovation", None)],
        extra_scripts=["platform.js"],
        body_html=f'''<section class="page-hero"><div class="container">
          <span class="eyebrow">Innovation &amp; Release History</span>
          <h1>Continuous, validated cloud innovation.</h1>
          <p class="page-hero__lead">Newest releases appear first. Planned roadmap items are clearly labeled separately from shipped features.</p>
        </div></section>
        <section class="section"><div class="container">
          <div class="filter-bar">
            <label for="release-module-filter" class="text-sm" style="font-weight:700">Filter by module:</label>
            <select id="release-module-filter" style="min-height:42px;padding:8px 12px;border-radius:8px;border:1.5px solid var(--border-strong)"><option value="all">All modules</option>{rel_mod_opts}</select>
          </div>
          <div class="table-wrap"><table class="data-table">
            <thead><tr><th>Date</th><th>Release</th><th>Module</th><th>Highlights</th><th>Status</th></tr></thead>
            <tbody>{rel_rows}</tbody>
          </table></div>
        </div></section>''',
    )

    cert_cards = "".join(
        f'<div class="card"><span class="badge badge--ok">Current</span><h3>{esc(c["name"])}</h3><p class="text-sm">{esc(c["scope"])}</p><p class="text-sm text-muted">{esc(c["period"])} · {esc(c["authority"])}</p></div>'
        for c in CERTIFICATIONS if c["status"] == "approved"
    )
    pages["/trust/"] = render_page(
        lang="en",
        path="/trust/",
        alt_path="/ja/trust/",
        title="Trust Center — Security & Validation",
        description="SOC 2 Type II, ISO/IEC 27001, EU–US DPF, hosting security, GxP validation, and restricted document access.",
        breadcrumbs=[("Home", "/"), ("Trust Center", None)],
        extra_scripts=["forms.js"],
        body_html=f'''<section class="page-hero"><div class="container">
          <span class="eyebrow">Trust Center</span>
          <h1>Security, privacy, and GxP validation built in.</h1>
          <p class="page-hero__lead">Current independent certifications, cloud architecture safeguards, and controlled access to restricted audit reports.</p>
        </div></section>
        <section class="section"><div class="container">
          <div class="grid-4">{cert_cards}</div>
          <div class="grid-2 mt-4">
            <div class="card"><h3>Hosting, migration &amp; validation</h3><p>Encrypted single- or multi-tenant cloud regions, structured legacy migration validation, automated backups, MFA-protected administration, and continuous IQ/OQ/PQ packs.</p></div>
            <div class="card"><h3>Restricted assurance documents</h3><p class="text-sm">No restricted audit reports are exposed via public URLs. Request reviewed access below:</p>
              <div class="flex-wrap mt-2">
                <button type="button" class="btn btn--outline btn--sm" data-request-trust-doc="SOC 2 Type II Bridge Report">Request SOC 2 Report</button>
                <button type="button" class="btn btn--outline btn--sm" data-request-trust-doc="ISO 27001 Certificate & SoA">Request ISO Package</button>
                <button type="button" class="btn btn--outline btn--sm" data-request-trust-doc="GxP Validation Summary">Request Validation Pack</button>
              </div>
              <div id="trust-request-status" hidden></div>
            </div>
          </div>
        </div></section>''',
    )

    # ── 8. INTERACT HUB (RES-01..08, USA-07, USA-09, USA-14) ─────────────────
    int_prod_opts = "".join(f'<option value="{m["slug"]}">{esc(m["name"])}</option>' for m in MODULES)
    int_dom_opts = "".join(f'<option value="{d["slug"]}">{esc(d["name"])}</option>' for d in DOMAINS)
    int_cards = "".join(
        f'<article class="card" data-interact-card data-format="{x["format"]}" data-products="{",".join(x["products"])}" data-domain="{x["domain"]}">'
        f'<div class="flex-wrap" style="justify-content:space-between"><span class="badge badge--navy">{esc(x["format_label"])}</span><span class="text-sm text-muted">{esc(x["date"])}</span></div>'
        f'<h3><a href="/{x["format"]}/#{x["slug"]}" style="text-decoration:none">{esc(x["title"])}</a></h3>'
        f'<p class="text-sm">{esc(x["summary"])}</p>'
        f'<a class="link-arrow" href="/{x["format"]}/#{x["slug"]}">{"Watch recording" if x.get("status")=="replay" else ("Register" if x.get("status")=="upcoming" else "Open item")} {ICONS["arrow-right"]}</a>'
        f'</article>'
        for x in INTERACT_ITEMS
    )
    pages["/interact/"] = render_page(
        lang="en",
        path="/interact/",
        alt_path="/ja/interact/",
        title="Interact — Webinars, Case Studies, Events & News",
        description="Filter case studies, webinars, podcasts, events, publications, insights, and news by format, product, and domain.",
        breadcrumbs=[("Home", "/"), ("Interact", None)],
        extra_scripts=["interact.js"],
        body_html=f'''<section class="page-hero"><div class="container">
          <span class="eyebrow">Interact Hub</span>
          <h1>Find recordings, evidence, and events fast.</h1>
          <p class="page-hero__lead">Browse by content type without needing a product name. Active filters stay saved in the URL across reloads and Back navigation.</p>
          <div class="flex-wrap mt-2">
            <a class="btn btn--primary btn--sm" href="/webinars/">Webinars &amp; Replays</a>
            <a class="btn btn--outline btn--sm" href="/case-studies/">Case Studies</a>
            <a class="btn btn--outline btn--sm" href="/events/">Events</a>
            <a class="btn btn--outline btn--sm" href="/podcasts/">Podcasts</a>
            <a class="btn btn--outline btn--sm" href="/publications/">Publications</a>
            <a class="btn btn--outline btn--sm" href="/news/">News</a>
          </div>
        </div></section>
        <section class="section"><div class="container">
          <div class="card" style="padding:18px;margin-bottom:24px">
            <div class="form-grid" style="grid-template-columns:repeat(auto-fit,minmax(180px,1fr))">
              <div class="field"><label for="interact-format">Format</label><select id="interact-format"><option value="all">All formats</option><option value="case-studies">Case Studies</option><option value="webinars">Webinars</option><option value="events">Events</option><option value="podcasts">Podcasts</option><option value="insights">Insights</option><option value="publications">Publications</option><option value="news">News</option></select></div>
              <div class="field"><label for="interact-product">Product</label><select id="interact-product"><option value="all">All products</option>{int_prod_opts}</select></div>
              <div class="field"><label for="interact-domain">Domain</label><select id="interact-domain"><option value="all">All domains</option>{int_dom_opts}</select></div>
              <div class="field"><label for="interact-q">Keyword</label><input id="interact-q" type="search" placeholder="e.g. signal detection"></div>
            </div>
            <div class="flex-wrap mt-2" style="justify-content:space-between">
              <span class="text-sm text-muted" id="interact-count">{len(INTERACT_ITEMS)} resources</span>
              <button type="button" class="btn btn--outline btn--sm" id="interact-reset">Clear all filters</button>
            </div>
          </div>
          <div class="grid-3">{int_cards}</div>
          <div class="card mt-3" id="interact-empty" hidden><h3>No matching items</h3><p>Try resetting filters to browse all published content.</p></div>
        </div></section>''',
    )

    # Case Studies
    cs_html = "".join(
        f'<article class="card" id="{x["slug"]}">'
        f'<div class="flex-wrap"><span class="badge badge--orange">{"Anonymized Study" if x["anonymous"] else "Public Reference"}</span><span class="text-sm text-muted">{esc(x["date"])}</span></div>'
        f'<h2>{esc(x["title"])}</h2>'
        f'<div class="grid-2 mt-1"><div class="mono-box"><strong>Challenge</strong><br>{esc(x["challenge"])}</div><div class="mono-box"><strong>Solution</strong><br>{esc(x["solution"])}</div></div>'
        f'<div class="alert alert--ok mt-1"><strong>Measured Outcome:</strong> {esc(x["outcome"])} · {esc(x["scope"])}</div>'
        f'<p class="text-sm text-muted">{esc(x["source_note"])}</p>'
        f'<div class="flex-wrap"><a class="btn btn--outline btn--sm" href="/platform/{x["product"]}/">Explore {esc(MODULES_BY_SLUG[x["product"]]["name"])}</a><a class="btn btn--primary btn--sm" href="/request-a-demo/?product={x["product"]}&source=case-{x["slug"]}">Request Demo</a></div>'
        f'</article>'
        for x in INTERACT_ITEMS if x["format"] == "case-studies"
    )
    pages["/case-studies/"] = render_page(
        lang="en", path="/case-studies/", alt_path="/ja/case-studies/",
        title="Case Studies", description="Measured customer outcomes across global regulators and life sciences organizations.",
        breadcrumbs=[("Home", "/"), ("Interact", "/interact/"), ("Case Studies", None)],
        body_html=f'<section class="page-hero"><div class="container"><span class="eyebrow">Interact · Customer Evidence</span><h1>Case Studies</h1><p class="page-hero__lead">Verified challenge, solution, module scope, and measured outcomes.</p></div></section><section class="section"><div class="container" style="display:flex;flex-direction:column;gap:24px">{cs_html}</div></section>',
    )

    # Webinars (RES-03 + USA-14 Signal Detection Recording!)
    wb_html = []
    for x in INTERACT_ITEMS:
        if x["format"] != "webinars":
            continue
        if x["status"] == "replay":
            cues = [
                {"t": 0, "text": "Welcome to Modern Signal Detection with Explainable AI."},
                {"t": 15, "text": "Every alert links directly to source cases and automated duplicate checks."},
                {"t": 35, "text": "PVOne.AI summarizes onset timing while physicians hold final disposition authority."},
                {"t": 55, "text": "Live Q&A covers GxP validation and 21 CFR Part 11 audit trails."},
            ]
            media = render_storyboard_player(x["slug"], x["poster"], x["title"], 75, cues, x["transcript"], x["title"])
            badge = '<span class="badge badge--ok">Watch Replay · Captions Included</span>'
        else:
            media = (
                f'<div class="mono-box"><strong>Live registration open</strong> — {esc(x["date"])} · {esc(x["timezone"])}</div>'
                f'<form data-webinar-reg-form class="flex-wrap mt-2"><label class="sr-only" for="reg-{x["slug"]}">Work email</label>'
                f'<input id="reg-{x["slug"]}" type="email" required placeholder="Work email to register" style="flex:1;min-width:220px;min-height:44px;padding:8px 12px;border-radius:8px;border:1.5px solid var(--border-strong)">'
                f'<button type="submit" class="btn btn--primary btn--sm">Register</button><div data-reg-status hidden style="width:100%"></div></form>'
            )
            badge = '<span class="badge badge--orange">Upcoming Session</span>'
        wb_html.append(f'<article class="card" id="{x["slug"]}">{badge}<h2>{esc(x["title"])}</h2><p>{esc(x["summary"])}</p><p class="text-sm text-muted"><strong>Speaker:</strong> {esc(x["speaker"])} · <strong>Duration:</strong> {esc(x["duration"])}</p><div class="mt-2">{media}</div></article>')

    pages["/webinars/"] = render_page(
        lang="en", path="/webinars/", alt_path="/ja/webinars/",
        title="Webinars & Recordings", description="Register for upcoming pharmacovigilance sessions or watch captioned on-demand recordings.",
        breadcrumbs=[("Home", "/"), ("Interact", "/interact/"), ("Webinars", None)],
        extra_scripts=["interact.js"],
        body_html=f'<section class="page-hero"><div class="container"><span class="eyebrow">Interact · Webinars &amp; Replays</span><h1>Webinars &amp; On-Demand Recordings</h1><p class="page-hero__lead">Watch past signal detection sessions instantly with captions and transcripts, or register for upcoming live discussions.</p></div></section><section class="section"><div class="container" style="display:flex;flex-direction:column;gap:24px">{"".join(wb_html)}</div></section>',
    )

    # Events (RES-04)
    up_ev = sorted([x for x in INTERACT_ITEMS if x["format"] == "events" and x["status"] == "upcoming"], key=lambda z: z["date"])
    past_ev = [x for x in INTERACT_ITEMS if x["format"] == "events" and x["status"] == "past"]
    ev_up_html = "".join(f'<article class="card" id="{x["slug"]}"><span class="badge badge--orange">Upcoming · {esc(x["date"])}</span><h3>{esc(x["title"])}</h3><p>{esc(x["summary"])}</p><p class="text-sm text-muted">{esc(x["venue"])} · {esc(x["timezone"])}</p><a class="btn btn--primary btn--sm" href="{x["meeting_url"]}">Book a Meeting</a></article>' for x in up_ev)
    ev_past_html = "".join(f'<article class="card" id="{x["slug"]}"><span class="badge badge--navy">Past Event · {esc(x["date"])}</span><h3>{esc(x["title"])}</h3><p>{esc(x["summary"])}</p><p class="text-sm text-muted">{esc(x["venue"])} (Booking closed)</p></article>' for x in past_ev)
    pages["/events/"] = render_page(
        lang="en", path="/events/", alt_path="/ja/events/",
        title="Events Calendar", description="Upcoming and archived pharmacovigilance conferences and executive forums.",
        breadcrumbs=[("Home", "/"), ("Interact", "/interact/"), ("Events", None)],
        body_html=f'<section class="page-hero"><div class="container"><span class="eyebrow">Interact · Events</span><h1>Global Events &amp; Conferences</h1><p class="page-hero__lead">Upcoming events sorted earliest first; concluded events move automatically to the archive.</p></div></section><section class="section"><div class="container"><h2>Upcoming Events</h2><div class="grid-2 mt-2">{ev_up_html}</div><h2 class="mt-4">Past Events Archive</h2><div class="grid-2 mt-2">{ev_past_html}</div></div></section>',
    )

    # Podcasts (RES-05)
    pod_html = "".join(
        f'<article class="card" id="{x["slug"]}" data-podcast-player data-seconds="90">'
        f'<span class="badge badge--navy">Podcast · {esc(x["duration"])}</span>'
        f'<h2>{esc(x["title"])}</h2><p>{esc(x["summary"])}</p>'
        f'<p class="text-sm text-muted"><strong>Guest:</strong> {esc(x["guest"])} · {esc(x["date"])}</p>'
        f'<div class="player-controls">'
        f'<button type="button" class="btn btn--primary btn--sm" data-pod-play aria-pressed="false">Play episode preview</button>'
        f'<input type="range" class="player-progress" min="0" max="100" value="0" aria-label="Seek {esc(x["title"])}" data-pod-seek>'
        f'<span class="text-sm text-muted" data-pod-time>0:00 / 1:30</span></div>'
        f'<details class="accordion mt-2" open><summary>Read full transcript (always accessible)</summary><div class="accordion__body"><p>{esc(x["transcript"])}</p></div></details>'
        f'</article>'
        for x in INTERACT_ITEMS if x["format"] == "podcasts"
    )
    pages["/podcasts/"] = render_page(
        lang="en", path="/podcasts/", alt_path="/ja/podcasts/",
        title="Podcasts", description="Listen to drug safety leadership episodes with keyboard controls and full transcripts.",
        breadcrumbs=[("Home", "/"), ("Interact", "/interact/"), ("Podcasts", None)],
        extra_scripts=["interact.js"],
        body_html=f'<section class="page-hero"><div class="container"><span class="eyebrow">Interact · Audio &amp; Transcripts</span><h1>Signal &amp; Safety Podcast</h1><p class="page-hero__lead">Keyboard-accessible playback with full transcripts readable even offline.</p></div></section><section class="section"><div class="container" style="display:flex;flex-direction:column;gap:24px">{pod_html}</div></section>',
    )

    # Insights (RES-06)
    ins_html = "".join(
        f'<article class="card" id="{x["slug"]}"><span class="badge badge--navy">{esc(x["topic"])}</span><h2>{esc(x["title"])}</h2><p class="text-sm text-muted">{esc(x["author"])} · {esc(x["date"])}</p><p>{esc(x["body"])}</p><a class="link-arrow" href="/platform/{x["product"]}/">Related: {esc(MODULES_BY_SLUG[x["product"]]["name"])} {ICONS["arrow-right"]}</a></article>'
        for x in INTERACT_ITEMS if x["format"] == "insights"
    )
    pages["/insights/"] = render_page(
        lang="en", path="/insights/", alt_path="/ja/insights/",
        title="Insights", description="Perspectives on unified pharmacovigilance architecture, AI governance, and safety trends.",
        breadcrumbs=[("Home", "/"), ("Interact", "/interact/"), ("Insights", None)],
        body_html=f'<section class="page-hero"><div class="container"><span class="eyebrow">Interact · Articles</span><h1>Insights</h1><p class="page-hero__lead">Executive perspectives from our architects, physicians, and compliance leaders.</p></div></section><section class="section"><div class="container grid-2">{ins_html}</div></section>',
    )

    # Publications (RES-07)
    pub_html = "".join(
        f'<article class="card" id="{x["slug"]}"><span class="badge badge--orange">{esc(x["file_type"])} · {esc(x["file_size"])}</span><h3>{esc(x["title"])}</h3><p>{esc(x["summary"])}</p><p class="text-sm text-muted">Published {esc(x["date"])}</p><a class="btn btn--navy btn--sm" href="{x["file_url"]}">Open Publication Brief {ICONS["arrow-right"]}</a></article>'
        for x in INTERACT_ITEMS if x["format"] == "publications"
    )
    pages["/publications/"] = render_page(
        lang="en", path="/publications/", alt_path="/ja/publications/",
        title="Publications", description="Accessible technical briefs and AI governance guides.",
        breadcrumbs=[("Home", "/"), ("Interact", "/interact/"), ("Publications", None)],
        body_html=f'<section class="page-hero"><div class="container"><span class="eyebrow">Interact · Documents</span><h1>Publications</h1><p class="page-hero__lead">Print-ready technical briefs and governance blueprints with file type and size listed.</p></div></section><section class="section"><div class="container grid-2">{pub_html}</div></section>',
    )

    # News (RES-08)
    news_items = sorted([x for x in INTERACT_ITEMS if x["format"] == "news"], key=lambda z: z["date"], reverse=True)
    news_html = "".join(
        f'<article class="card" id="{x["slug"]}"><span class="badge badge--navy">{esc(x["topic"])} · {esc(x["date"])}</span><h2>{esc(x["title"])}</h2><p>{esc(x["summary"])}</p><p class="text-sm text-muted">{esc(x["author"])}</p></article>'
        for x in news_items
    )
    pages["/news/"] = render_page(
        lang="en", path="/news/", alt_path="/ja/news/",
        title="News & Announcements", description="Latest RxLogix product launches and regulatory milestones.",
        breadcrumbs=[("Home", "/"), ("Interact", "/interact/"), ("News", None)],
        body_html=f'<section class="page-hero"><div class="container"><span class="eyebrow">Interact · Newsroom</span><h1>News &amp; Announcements</h1><p class="page-hero__lead">Dated milestones and product updates sorted newest first.</p></div></section><section class="section"><div class="container" style="display:flex;flex-direction:column;gap:20px">{news_html}</div></section>',
    )

    # ── 9. COMPANY PAGES (COM-01..06) ────────────────────────────────────────
    ms_html = "".join(f'<div class="workflow-step"><div class="workflow-step__num">{esc(ms["year"])}</div><div class="workflow-step__title">{esc(ms["title"])}</div><p class="text-sm mt-1">{esc(ms["desc"])}</p></div>' for ms in MILESTONES)
    pages["/company/"] = render_page(
        lang="en", path="/company/", alt_path="/ja/company/",
        title="About RxLogix", description="Founded in 2010, RxLogix powers modern pharmacovigilance across 105+ global life sciences organizations.",
        breadcrumbs=[("Home", "/"), ("Company", None)],
        body_html=f'''<section class="page-hero"><div class="container">
          <span class="eyebrow">Company · Founded 2010</span>
          <h1>Purpose-built for safer medicines worldwide.</h1>
          <p class="page-hero__lead">Pharmacovigilance specialists and cloud engineers unifying safety operations across North America, EMEA, India, and Japan.</p>
          <div class="flex-wrap mt-3">
            <a class="btn btn--outline btn--sm" href="/leadership/">Leadership</a>
            <a class="btn btn--outline btn--sm" href="/locations/">Global Locations</a>
            <a class="btn btn--outline btn--sm" href="/careers/">Careers</a>
            <a class="btn btn--outline btn--sm" href="/partners/">Partners</a>
            <a class="btn btn--primary btn--sm" href="/contact/">Contact Us</a>
          </div>
        </div></section>
        <section class="section"><div class="container"><h2>Our milestones</h2><div class="workflow-row mt-2">{ms_html}</div></div></section>''',
    )

    lead_cards = "".join(
        f'<article class="card"><div class="icon-badge icon-badge--navy" style="width:54px;height:54px;border-radius:99px;font-weight:800;font-size:1.1rem">{esc(l["initials"])}</div>'
        f'<h3>{esc(l["name"])}</h3><p class="text-sm" style="color:var(--orange-ink);font-weight:700">{esc(l["role"])}</p>'
        f'<p class="text-sm text-muted">{esc(l["region"])}</p>'
        f'<button type="button" class="btn btn--outline btn--sm mt-1" data-open-dialog="bio-{l["slug"]}">Read biography</button></article>'
        f'<dialog class="modal" id="bio-{l["slug"]}" aria-labelledby="bio-title-{l["slug"]}"><div class="modal__head"><h3 id="bio-title-{l["slug"]}">{esc(l["name"])}</h3><button type="button" class="btn btn--sm btn--outline" data-close-dialog>Close</button></div><div class="modal__body"><p style="color:var(--orange-ink);font-weight:700">{esc(l["role"])}</p><p class="mt-2">{esc(l["bio"])}</p></div></dialog>'
        for l in LEADERS
    )
    pages["/leadership/"] = render_page(
        lang="en", path="/leadership/", alt_path="/ja/leadership/",
        title="Leadership", description="Executive team leading RxLogix product innovation, security, compliance, and global accounts.",
        breadcrumbs=[("Home", "/"), ("Company", "/company/"), ("Leadership", None)],
        body_html=f'<section class="page-hero"><div class="container"><span class="eyebrow">Company · Executive Team</span><h1>Leadership</h1><p class="page-hero__lead">Select any leader to open their biography; closing restores keyboard focus.</p></div></section><section class="section"><div class="container grid-4">{lead_cards}</div></section>',
    )

    regions = ["North America", "EMEA", "APAC", "Japan"]
    reg_btns = '<button type="button" class="chip" data-office-region="all" aria-pressed="true">All Regions (6)</button>' + "".join(
        f'<button type="button" class="chip" data-office-region="{r}" aria-pressed="false">{r}</button>' for r in regions
    )
    off_cards = "".join(
        f'<article class="card" data-office-card data-region="{esc(o["region"])}"><span class="badge badge--navy">{esc(o["region"])}</span><h3>{esc(o["city"])}</h3><p class="text-sm"><strong>{esc(o["country"])}</strong><br>{esc(o["address"])}</p><p class="text-sm text-muted">{esc(o["role"])}</p><a class="link-arrow" href="mailto:{esc(o["email"])}">{esc(o["email"])}</a></article>'
        for o in OFFICES
    )
    pages["/locations/"] = render_page(
        lang="en", path="/locations/", alt_path="/ja/locations/",
        title="Global Locations", description="RxLogix offices in Florida, New Jersey, California, London, Noida, and Tokyo.",
        breadcrumbs=[("Home", "/"), ("Company", "/company/"), ("Locations", None)],
        extra_scripts=["platform.js"],
        body_html=f'<section class="page-hero"><div class="container"><span class="eyebrow">Company · Global Footprint</span><h1>Locations</h1><p class="page-hero__lead">Six global hubs delivering 24/7 engineering, regulatory advisory, and localized Japanese support.</p></div></section><section class="section"><div class="container"><div class="filter-bar">{reg_btns}</div><div class="grid-3">{off_cards}</div></div></section>',
    )

    teams = sorted(set(j["team"] for j in JOBS))
    job_rows = "".join(
        f'<tr data-job-row data-location="{esc(j["location"])}" data-team="{esc(j["team"])}"><td><strong>{esc(j["title"])}</strong></td><td>{esc(j["team"])}</td><td>{esc(j["location"])}</td><td>{esc(j["type"])}</td><td><a class="btn btn--outline btn--sm" href="{j["url"]}">Apply</a></td></tr>'
        for j in JOBS
    )
    pages["/careers/"] = render_page(
        lang="en", path="/careers/", alt_path="/ja/careers/",
        title="Careers", description="Open pharmacovigilance, AI engineering, security, and commercial roles worldwide.",
        breadcrumbs=[("Home", "/"), ("Company", "/company/"), ("Careers", None)],
        extra_scripts=["platform.js"],
        body_html=f'''<section class="page-hero"><div class="container"><span class="eyebrow">Company · Join Our Team</span><h1>Careers at RxLogix</h1><p class="page-hero__lead">Filter open positions by location and team across our global hubs.</p></div></section>
        <section class="section"><div class="container">
          <div class="filter-bar">
            <select id="job-location-filter" aria-label="Filter by location" style="min-height:42px;padding:8px 12px;border-radius:8px;border:1.5px solid var(--border-strong)"><option value="all">All locations</option><option value="US">United States</option><option value="Japan">Tokyo, Japan</option><option value="India">Noida, India</option><option value="London">London, UK</option></select>
            <select id="job-team-filter" aria-label="Filter by team" style="min-height:42px;padding:8px 12px;border-radius:8px;border:1.5px solid var(--border-strong)"><option value="all">All teams</option>{"".join(f'<option value="{t}">{t}</option>' for t in teams)}</select>
            <button type="button" class="btn btn--outline btn--sm" id="job-filter-reset">Reset</button>
          </div>
          <div class="table-wrap"><table class="data-table"><thead><tr><th>Role</th><th>Team</th><th>Location</th><th>Type</th><th>Action</th></tr></thead><tbody>{job_rows}</tbody></table></div>
          <div class="alert mt-2" id="job-empty" hidden>No matching roles found. Reset filters to view all open positions.</div>
        </div></section>''',
    )

    tier_cards = "".join(f'<div class="card"><h3>{esc(p["name"])}</h3><p class="text-sm">{esc(p["desc"])}</p></div>' for p in PARTNER_TIERS)
    pages["/partners/"] = render_page(
        lang="en", path="/partners/", alt_path="/ja/partners/",
        title="Partners", description="System integrator, CRO, and technology partnerships routed directly to Partner Alliances.",
        breadcrumbs=[("Home", "/"), ("Company", "/company/"), ("Partners", None)],
        extra_scripts=["forms.js"],
        body_html=f'''<section class="page-hero"><div class="container"><span class="eyebrow">Company · Ecosystem</span><h1>Partners</h1><p class="page-hero__lead">Partner inquiries route directly to the Alliance queue without generating a sales demo request.</p></div></section>
        <section class="section"><div class="container"><div class="grid-3">{tier_cards}</div>
          <div class="form-card mt-4" style="max-width:680px"><h3>Submit a partner inquiry</h3>
            <form id="partner-inquiry-form" novalidate class="mt-2"><div class="form-grid">
              <div class="field"><label for="partner-name">Full name</label><input id="partner-name" required></div>
              <div class="field"><label for="partner-email">Work email</label><input id="partner-email" type="email" required></div>
              <div class="field field--full"><label for="partner-type">Partnership focus</label><select id="partner-type"><option>System Integrator / Consultancy</option><option>CRO Partner</option><option>Technology / Data Integration</option></select></div>
            </div><button type="submit" class="btn btn--primary mt-3">Send Partner Inquiry</button><div id="partner-confirm" hidden></div></form>
          </div>
        </div></section>''',
    )

    pages["/contact/"] = render_page(
        lang="en", path="/contact/", alt_path="/ja/contact/",
        title="Contact", description="Separate routed destinations for sales, support, careers, partners, and safety reporting.",
        breadcrumbs=[("Home", "/"), ("Company", "/company/"), ("Contact", None)],
        body_html='''<section class="page-hero"><div class="container"><span class="eyebrow">Company · Routing Hub</span><h1>Contact RxLogix</h1><p class="page-hero__lead">Choose the right destination below. Safety inquiries bypass marketing forms entirely.</p></div></section>
        <section class="section"><div class="container"><div class="grid-3">
          <div class="card"><h3>Sales &amp; Product Demos</h3><p class="text-sm">Explore pricing, modules, or request a tailored demonstration.</p><a class="btn btn--primary btn--sm" href="/request-a-demo/?source=contact">Request a Demo</a></div>
          <div class="card"><h3>Customer Support</h3><p class="text-sm">Existing enterprise customers needing SLA or ticket assistance.</p><a class="btn btn--outline btn--sm" href="mailto:support@rxlogix.com">support@rxlogix.com</a></div>
          <div class="card"><h3>Careers &amp; Recruiting</h3><p class="text-sm">Questions about open positions across global offices.</p><a class="btn btn--outline btn--sm" href="/careers/">View Open Roles</a></div>
          <div class="card"><h3>Partner Alliances</h3><p class="text-sm">System integrators, CROs, and technology ecosystem partners.</p><a class="btn btn--outline btn--sm" href="/partners/">Partner Inquiry Form</a></div>
          <div class="card" style="border-top:4px solid var(--danger)"><span class="badge badge--danger">Bypasses Marketing</span><h3>Adverse Event / Safety Reporting</h3><p class="text-sm">Report a patient safety issue through our restricted safety procedure.</p><a class="btn btn--navy btn--sm" href="/safety-reporting/">Safety Reporting Handoff</a></div>
          <div class="card"><h3>Global Offices</h3><p class="text-sm">Addresses and contacts for US, UK, India, and Japan.</p><a class="btn btn--outline btn--sm" href="/locations/">View Locations</a></div>
        </div></div></section>''',
    )

    # ── 10. DEMO & CONFIRMATION (DEM-01..07, USA-10) ─────────────────────────
    prod_sel = "".join(f'<option value="{m["slug"]}">{esc(m["name"])}</option>' for m in MODULES)
    dom_sel = "".join(f'<option value="{d["slug"]}">{esc(d["name"])}</option>' for d in DOMAINS)
    pages["/request-a-demo/"] = render_page(
        lang="en", path="/request-a-demo/", alt_path="/ja/request-a-demo/",
        title="Request a Demo", description="Schedule a tailored RxLogix demonstration with preselected product context.",
        breadcrumbs=[("Home", "/"), ("Request a Demo", None)],
        extra_scripts=["forms.js"],
        body_html=f'''<section class="page-hero"><div class="container">
          <span class="eyebrow">Tailored Live Demonstration</span>
          <h1>Request a Demo</h1>
          <p class="page-hero__lead">Minimal fields, optional marketing consent, and direct routing to your regional safety specialist.</p>
        </div></section>
        <section class="section"><div class="container"><div class="grid-2" style="grid-template-columns:1.35fr 0.65fr;align-items:start">
          <div class="form-card">
            <form id="demo-request-form" novalidate>
              <input type="hidden" id="demo-source" name="source">
              <input type="hidden" id="demo-utm" name="utm">
              <input type="hidden" id="demo-idem" name="idem">
              <div class="form-grid">
                <div class="field"><label for="demo-name">Full name *</label><input id="demo-name" name="name" autocomplete="name" required aria-describedby="demo-name-err"><span class="field-error" id="demo-name-err" role="alert"></span></div>
                <div class="field"><label for="demo-email">Work email *</label><input id="demo-email" name="email" type="email" autocomplete="email" required aria-describedby="demo-email-err"><span class="field-error" id="demo-email-err" role="alert"></span></div>
                <div class="field"><label for="demo-org">Organization *</label><input id="demo-org" name="org" autocomplete="organization" required aria-describedby="demo-org-err"><span class="field-error" id="demo-org-err" role="alert"></span></div>
                <div class="field"><label for="demo-country">Country / Territory *</label><input id="demo-country" name="country" autocomplete="country-name" list="country-list" required aria-describedby="demo-country-err"><datalist id="country-list"><option value="United States"><option value="India"><option value="Japan"><option value="United Kingdom"><option value="Germany"><option value="Other"></datalist><span class="field-error" id="demo-country-err" role="alert"></span></div>
                <div class="field"><label for="demo-product">Product interest</label><select id="demo-product" name="product"><option value="platform-overview">Full Platform Overview</option>{prod_sel}</select></div>
                <div class="field"><label for="demo-domain">Domain interest (optional)</label><select id="demo-domain" name="domain"><option value="">Select domain…</option>{dom_sel}</select></div>
                <div class="field field--full">
                  <label class="checkbox-row"><input id="demo-consent" type="checkbox"> <span>I would like to receive optional RxLogix product updates and webinar invitations. (Not required to request a demo.)</span></label>
                </div>
              </div>
              <div id="demo-form-alert" hidden></div>
              <div class="flex-wrap mt-3">
                <button type="submit" class="btn btn--primary" id="demo-submit-btn">Submit Demo Request {ICONS["arrow-right"]}</button>
                <span class="text-sm text-muted">No uploads or clinical free text collected.</span>
              </div>
              <p class="text-sm text-muted mt-3">By submitting, your request is governed by our <a href="/privacy/">Privacy Notice</a>. To report an adverse event, use <a href="/safety-reporting/">Safety Reporting</a> instead.</p>
            </form>
          </div>
          <div style="display:flex;flex-direction:column;gap:16px">
            <div class="card"><h3>What happens next?</h3><p class="text-sm">Your request receives an immediate reference ID and routes by territory (US, India, Japan, or global fallback queue) while preserving existing account owners.</p></div>
            <details class="accordion"><summary>QA &amp; Salesforce routing preview</summary><div class="accordion__body">
              <label class="checkbox-row"><input type="checkbox" id="sim-storage-fail"><span>Simulate storage outage (tests Retry without false success, DEM-03)</span></label>
              <p class="text-sm mt-2">Mapped fields: name, email, account, country, product, domain, source page, campaign, UTM values &amp; consent timestamp. Zero PII is passed in the confirmation URL.</p>
            </div></details>
          </div>
        </div></div></section>''',
    )

    pages["/confirmation/"] = render_page(
        lang="en", path="/confirmation/", alt_path="/ja/confirmation/",
        title="Demo Request Confirmed", description="Confirmation receipt for your RxLogix demo request.",
        breadcrumbs=[("Home", "/"), ("Confirmation", None)],
        extra_scripts=["forms.js"],
        body_html='''<section class="section"><div class="container" style="max-width:680px">
          <div class="card" style="padding:36px;border-top:5px solid var(--ok)">
            <span class="badge badge--ok">Request Recorded</span>
            <h1 class="mt-2" style="font-size:2rem">Thank you — your demo request is saved.</h1>
            <p class="mt-2">Reloading this page will not create a duplicate lead. No personal data is stored in this URL or tracking events.</p>
            <div class="mono-box mt-3"><strong>Reference ID:</strong> <span id="confirm-ref-id" style="font-size:1.15rem;font-weight:800;color:var(--navy)">—</span><br><strong>Territory routing:</strong> <span id="confirm-queue-info">Regional Sales Queue (existing owner preserved)</span></div>
            <div class="flex-wrap mt-3">
              <a class="btn btn--primary" href="/">Return Home</a>
              <a class="btn btn--outline" href="/platform/">Explore All 14 Modules</a>
            </div>
          </div>
        </div></section>''',
    )

    # ── 11. UTILITIES (UTI-01, UTI-03, UTI-04, UTI-05, USA-08) ───────────────
    pages["/site-search/"] = render_page(
        lang="en", path="/site-search/", alt_path="/ja/site-search/",
        title="Site Search", description="Search RxLogix products, abbreviations, domains, and approved resources.",
        breadcrumbs=[("Home", "/"), ("Site Search", None)],
        extra_scripts=["search.js"],
        body_html='''<section class="page-hero"><div class="container">
          <span class="eyebrow">Site Search</span>
          <h1>Search products, domains, and resources</h1>
          <p class="page-hero__lead">Try plain language or abbreviations like <strong>PVR</strong>, <strong>PVCM</strong>, <strong>aggregate reporting</strong>, or a near miss like <strong>PV Reprots</strong>.</p>
          <form id="site-search-form" class="flex-wrap mt-3" style="max-width:680px">
            <label for="site-search-input" class="sr-only">Search RxLogix</label>
            <input id="site-search-input" type="search" placeholder="Search e.g. aggregate reporting, PVR, signal detection…" style="flex:1;min-width:220px;min-height:48px;padding:10px 16px;border-radius:99px;border:1.5px solid var(--border-strong);font-size:1rem">
            <button type="submit" class="btn btn--primary">Search</button>
          </form>
        </div></section>
        <section class="section"><div class="container">
          <p id="search-meta" class="text-sm text-muted"></p>
          <div id="search-suggestion" class="flex-wrap mt-2" hidden></div>
          <div id="search-results" class="grid-2 mt-3"></div>
        </div></section>''',
    )

    pages["/privacy/"] = render_page(
        lang="en", path="/privacy/", alt_path="/ja/privacy/",
        title="Privacy & Cookie Preferences", description="Regional privacy notices, retention summary, and cookie consent controls.",
        breadcrumbs=[("Home", "/"), ("Privacy", None)],
        body_html='''<section class="page-hero"><div class="container"><span class="eyebrow">Privacy &amp; Preferences</span><h1>Privacy Notice &amp; Cookie Choices</h1><p class="page-hero__lead">Optional analytics stay disabled until you approve them—and stop immediately if you withdraw consent.</p></div></section>
        <section class="section"><div class="container" style="max-width:780px">
          <div class="card"><h3>Manage your choice</h3><div class="mono-box mt-1" data-consent-status>Optional analytics: Not yet chosen (essential only)</div>
            <div class="flex-wrap mt-2">
              <button type="button" class="btn btn--primary btn--sm" data-cookie-accept>Accept optional analytics</button>
              <button type="button" class="btn btn--outline btn--sm" data-cookie-reject>Reject optional</button>
              <button type="button" class="btn btn--outline btn--sm" data-cookie-withdraw>Withdraw consent</button>
            </div>
          </div>
          <div class="card mt-3"><h3>Regional compliance &amp; retention</h3><p class="text-sm">Aligned with GDPR, CCPA, Japan APPI, and the EU–US Data Privacy Framework. Essential form/session storage persists only for active workflows; marketing consent timestamps are audited strictly when opted in.</p></div>
        </div></section>''',
    )

    pages["/safety-reporting/"] = render_page(
        lang="en", path="/safety-reporting/", alt_path="/ja/safety-reporting/",
        title="Safety Reporting Handoff", description="Approved adverse event reporting guidance separated from marketing analytics.",
        breadcrumbs=[("Home", "/"), ("Safety Reporting", None)],
        extra_scripts=["forms.js"],
        body_html='''<section class="page-hero"><div class="container"><span class="eyebrow">Restricted Handoff · Non-Marketing</span><h1>Safety &amp; Adverse Event Reporting</h1><p class="page-hero__lead">If you are experiencing a medical emergency, contact local emergency services or your prescribing physician immediately.</p></div></section>
        <section class="section"><div class="container" style="max-width:760px">
          <div class="alert alert--warn"><strong>Important:</strong> RxLogix provides pharmacovigilance software—we do not manufacture medicines. Misdirected patient safety reports submitted here bypass marketing forms and analytics and route solely to trained safety staff.</div>
          <div class="form-card mt-3"><h3>Misdirected Safety Report Transfer (Synthetic Demo)</h3>
            <form id="safety-handoff-form" class="mt-2"><div class="form-grid">
              <div class="field field--full"><label for="saf-note">Brief description (synthetic test only — do not enter real patient PII)</label><textarea id="saf-note" rows="3" required placeholder="e.g., Fictional test handoff verifying restricted queue acknowledgement"></textarea></div>
              <div class="field field--full"><label for="saf-contact">Callback email (optional)</label><input id="saf-contact" type="email"></div>
            </div><button type="submit" class="btn btn--navy mt-3">Submit Restricted Safety Transfer</button><div id="safety-confirm" hidden></div></form>
          </div>
        </div></section>''',
    )

    pages["/404.html"] = render_page(
        lang="en", path="/404.html", alt_path="/ja/404.html",
        title="Page Not Found (404)", description="The requested URL could not be found. Use search, home, or contact recovery options.",
        body_html='''<section class="section"><div class="container" style="max-width:680px;text-align:center">
          <span class="badge badge--orange">HTTP 404</span>
          <h1 class="mt-2">We couldn’t find that page.</h1>
          <p class="mt-2">The link may have moved or been mistyped. Choose one of the options below to continue.</p>
          <div class="flex-wrap mt-3" style="justify-content:center">
            <a class="btn btn--primary" href="/site-search/">Search the Site</a>
            <a class="btn btn--outline" href="/">Return Home</a>
            <a class="btn btn--outline" href="/contact/">Contact Us</a>
          </div>
        </div></section>''',
    )

    return pages
