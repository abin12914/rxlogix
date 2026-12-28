# -*- coding: utf-8 -*-
"""Shared HTML Shell, Official-Style Wordmark SVG, Icon Set, Navigation & Footer."""

import html
import json
from data.modules import GROUPS, MODULES
from data.domains import DOMAINS
from data.ja import JA


def esc(s):
    return html.escape(str(s or ""), quote=True)


def logo_svg(dark=False):
    rx_color = "#FFFFFF" if dark else "#172E48"
    return (
        '<svg viewBox="0 0 184 36" width="164" height="32" role="img" aria-label="RxLogix">'
        '<rect x="0" y="3" width="30" height="30" rx="8" fill="#F26522"/>'
        '<path d="M9 11h7.5a4.5 4.5 0 0 1 0 9H9v-9zm0 9h6l5.5 7M19 20l4 7" '
        'fill="none" stroke="#FFFFFF" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="24" cy="11.5" r="2.2" fill="#FFFFFF" opacity="0.9"/>'
        f'<text x="39" y="25" font-family="system-ui,-apple-system,Segoe UI,Arial,sans-serif" font-size="22" font-weight="800" letter-spacing="-0.6" fill="{rx_color}">'
        'Rx<tspan fill="#F26522">Logix</tspan></text>'
        '</svg>'
    )


ICONS = {
    "arrow-right": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 5l7 7-7 7"/></svg>',
    "chevron-down": '<svg class="chev" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>',
    "search": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/></svg>',
    "globe": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>',
    "menu": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "play": '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><polygon points="6,4 20,12 6,20"/></svg>',
    "shield": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/></svg>',
    "heart-pulse": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19.5 12.6L12 20l-7.5-7.4A5 5 0 0 1 12 6a5 5 0 0 1 7.5 6.6z"/><path d="M3 12h4l2-3 3 6 2-3h7"/></svg>',
    "paw": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="4" r="2"/><circle cx="18" cy="8" r="2"/><circle cx="20" cy="16" r="2"/><path d="M9 10a5 5 0 0 1 5 5v3.5a3.5 3.5 0 0 1-6.84 1.045Q6.52 17.48 4.46 16.84A3.5 3.5 0 0 1 5.5 10Z"/></svg>',
    "activity": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>',
    "sparkles": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l1.9 5.8a2 2 0 0 0 1.3 1.3L21 12l-5.8 1.9a2 2 0 0 0-1.3 1.3L12 21l-1.9-5.8a2 2 0 0 0-1.3-1.3L3 12l5.8-1.9a2 2 0 0 0 1.3-1.3L12 3z"/></svg>',
    "shield-alert": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>',
    "microscope": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18h8M3 22h18M14 22a7 7 0 1 0 0-14h-1M9 14h2M9 12a2 2 0 0 1-2-2V6h6v4a2 2 0 0 1-2 2z"/></svg>',
    "message-square": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
    "alert-triangle": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>',
}


def metric_badge_html(claim_id, value):
    """Render an approved metric value centered inside a crisp industry SVG shape."""
    shapes = {
        # Conical Erlenmeyer beaker (35M+ safety reports)
        "CLM-001": (
            "beaker",
            '<svg class="metric-shape__svg" viewBox="0 0 132 118" aria-hidden="true">'
            '<path class="ms-outline" d="M46,12 H86 V38 L120,100 Q124,110 112,110 H20 Q8,110 12,100 L46,38 Z"/>'
            '<path class="ms-fill" d="M27,76 Q66,68 105,76 L118,100 Q121,108 112,108 H20 Q11,108 14,100 Z"/>'
            '<rect class="ms-rim" x="41" y="7" width="50" height="7" rx="3.5"/>'
            '</svg>',
        ),
        # Regulatory safety shield (31 National Competent Authorities)
        "CLM-002": (
            "shield",
            '<svg class="metric-shape__svg" viewBox="0 0 132 118" aria-hidden="true">'
            '<path class="ms-outline" d="M66,8 L114,26 V58 C114,88 91,104 66,112 C41,104 18,88 18,58 V26 Z"/>'
            '<path class="ms-fill" d="M66,18 L104,32 V57 C104,81 85,95 66,102 C47,95 28,81 28,57 V32 Z"/>'
            '</svg>',
        ),
        # Round-bottom lab flask (~2M annual FDA cases)
        "CLM-003": (
            "flask",
            '<svg class="metric-shape__svg" viewBox="0 0 132 118" aria-hidden="true">'
            '<rect class="ms-rim" x="47" y="7" width="38" height="7" rx="3.5"/>'
            '<path class="ms-outline" d="M52,14 H80 V34 A42,42 0 1 1 52,34 Z"/>'
            '<path class="ms-fill" d="M26,78 Q66,70 106,78 A40,40 0 0 1 26,78 Z"/>'
            '</svg>',
        ),
        # Molecular hexagon (105+ global organizations)
        "CLM-004": (
            "hex",
            '<svg class="metric-shape__svg" viewBox="0 0 132 118" aria-hidden="true">'
            '<polygon class="ms-outline" points="38,14 94,14 122,59 94,104 38,104 10,59"/>'
            '<polygon class="ms-fill" points="43,22 89,22 112,59 89,96 43,96 20,59"/>'
            '<circle class="ms-node" cx="38" cy="14" r="4"/><circle class="ms-node" cx="94" cy="14" r="4"/>'
            '<circle class="ms-node" cx="122" cy="59" r="4"/><circle class="ms-node" cx="94" cy="104" r="4"/>'
            '<circle class="ms-node" cx="38" cy="104" r="4"/><circle class="ms-node" cx="10" cy="59" r="4"/>'
            '</svg>',
        ),
    }
    variant, svg = shapes.get(claim_id, ("hex", shapes["CLM-004"][1]))
    return f'<div class="metric-shape metric-shape--{variant}">{svg}<span class="metric-shape__val">{esc(value)}</span></div>'


def build_header(lang, current_path, alt_path):
    is_ja = lang == "ja"
    pfx = "/ja" if is_ja else ""
    nav_labels = JA["nav"] if is_ja else {
        "platform": "Platform",
        "solutions": "Solutions",
        "pvone": "PVOne.AI",
        "interact": "Interact",
        "company": "Company",
        "demo": "Request a Demo",
        "search": "Search",
        "menu": "Menu",
    }

    # Build Platform 4-column mega dropdown exposing ALL 14 module links directly (NAV-02)
    platform_cols = []
    for g in GROUPS:
        mods = [m for m in MODULES if m["group"] == g["slug"]]
        title = g["ja_task"] + " · " + g["ja_label"] if is_ja else g["task"] + " · " + g["label"]
        links = "".join(
            f'<a class="mega-link" href="{pfx}/platform/{m["slug"]}/">'
            f'<strong>{esc(m["ja_name"] if is_ja else m["name"])}</strong>'
            f'<span>{esc(m["ja_task_label"] if is_ja else m["task_label"])}</span></a>'
            for m in mods
        )
        platform_cols.append(f'<div><div class="mega-col-title">{esc(title)} ({g["count"]})</div>{links}</div>')

    platform_panel = (
        f'<div class="nav-panel" id="menu-platform" hidden>'
        f'<div class="mega-grid-4">{"".join(platform_cols)}</div>'
        f'<div class="mega-footer">'
        f'<div class="flex-wrap">'
        f'<a class="btn btn--sm btn--navy" href="{pfx}/platform/">{"全14モジュールを見る" if is_ja else "Explore All 14 Modules"}</a>'
        f'<a class="btn btn--sm btn--outline" href="{pfx}/platform/architecture/">{"全体構成図" if is_ja else "Architecture"}</a>'
        f'<a class="link-arrow" href="{pfx}/why-rxlogix/">{"RxLogixが選ばれる理由" if is_ja else "Why RxLogix"} {ICONS["arrow-right"]}</a>'
        f'<a class="link-arrow" href="{pfx}/build-vs-buy/">{"開発 vs 導入比較" if is_ja else "Build vs. Buy"} {ICONS["arrow-right"]}</a>'
        f'<a class="link-arrow" href="{pfx}/roi/">{"ROI・投資対効果" if is_ja else "ROI"} {ICONS["arrow-right"]}</a>'
        f'<a class="link-arrow" href="{pfx}/trust/">{"トラストセンター" if is_ja else "Trust Center"} {ICONS["arrow-right"]}</a>'
        f'</div></div></div>'
    )

    # Solutions dropdown (8 domains)
    sol_links = "".join(
        f'<a class="mega-link" href="{pfx}/solutions/{d["slug"]}/">'
        f'<strong>{esc(d["ja_name"] if is_ja else d["name"])}</strong>'
        f'<span>{esc((d["ja_summary"] if is_ja else d["summary"])[:58])}</span></a>'
        for d in DOMAINS
    )
    solutions_panel = (
        f'<div class="nav-panel" id="menu-solutions" hidden style="max-width:760px">'
        f'<div class="mega-col-title">{"8つの安全性・メディカル領域" if is_ja else "8 Safety & Medical Domains — Find the right starting point"}</div>'
        f'<div class="mega-grid-2">{sol_links}</div>'
        f'<div class="mega-footer"><a class="btn btn--sm btn--outline" href="{pfx}/solutions/">{"全ドメイン一覧を見る" if is_ja else "View All 8 Domains"}</a></div>'
        f'</div>'
    )

    # PVOne.AI dropdown
    pvone_panel = (
        f'<div class="nav-panel nav-panel--narrow" id="menu-pvone" hidden>'
        f'<a class="mega-link" href="{pfx}/pvone-ai/"><strong>{"PVOne.AI 概要" if is_ja else "PVOne.AI Overview"}</strong><span>{"3製品を横断する単一AIレイヤー" if is_ja else "One intelligence layer across all 3 products"}</span></a>'
        f'<a class="mega-link" href="{pfx}/pvone-ai/agents/"><strong>{"AIエージェント一覧" if is_ja else "AI Agents Directory"}</strong><span>{"業務別エージェントと承認ポイント" if is_ja else "Workflow agents, outputs & review points"}</span></a>'
        f'<a class="mega-link" href="{pfx}/pvone-ai/governance/"><strong>{"AIガバナンスと監査証跡" if is_ja else "AI Governance & Audit"}</strong><span>{"提案・修正・最終判断の完全記録" if is_ja else "Traceable suggestions & human overrides"}</span></a>'
        f'</div>'
    )

    # Interact dropdown (USA-03, USA-07: Webinars, Case Studies, Events, Podcasts direct!)
    interact_panel = (
        f'<div class="nav-panel nav-panel--narrow" id="menu-interact" hidden style="width:420px">'
        f'<div class="mega-col-title">{"リソース・最新情報（インタラクト）" if is_ja else "Explore by content type"}</div>'
        f'<div class="mega-grid-2">'
        f'<a class="mega-link" href="{pfx}/webinars/"><strong>{"ウェビナー・録画" if is_ja else "Webinars"}</strong><span>{"開催予定・オンデマンド" if is_ja else "Register or watch replays"}</span></a>'
        f'<a class="mega-link" href="{pfx}/case-studies/"><strong>{"導入事例" if is_ja else "Case Studies"}</strong><span>{"FDA・EMA・製薬企業" if is_ja else "Verified customer results"}</span></a>'
        f'<a class="mega-link" href="{pfx}/events/"><strong>{"イベント" if is_ja else "Events"}</strong><span>{"学会・展示会予定" if is_ja else "Upcoming & past events"}</span></a>'
        f'<a class="mega-link" href="{pfx}/podcasts/"><strong>{"ポッドキャスト" if is_ja else "Podcasts"}</strong><span>{"音声と文字起こし" if is_ja else "Audio & transcripts"}</span></a>'
        f'<a class="mega-link" href="{pfx}/insights/"><strong>{"インサイト" if is_ja else "Insights"}</strong><span>{"解説記事・論考" if is_ja else "Expert articles"}</span></a>'
        f'<a class="mega-link" href="{pfx}/publications/"><strong>{"資料・レポート" if is_ja else "Publications"}</strong><span>{"概要資料ダウンロード" if is_ja else "Briefs & guides"}</span></a>'
        f'<a class="mega-link" href="{pfx}/news/"><strong>{"ニュース" if is_ja else "News"}</strong><span>{"プレスリリース" if is_ja else "Announcements"}</span></a>'
        f'<a class="mega-link" href="{pfx}/interact/"><strong>{"すべて検索" if is_ja else "All Resources"}</strong><span>{"複合条件で絞り込む" if is_ja else "Filter all formats"}</span></a>'
        f'</div></div>'
    )

    # Company dropdown
    company_panel = (
        f'<div class="nav-panel nav-panel--narrow" id="menu-company" hidden style="left:auto;right:0">'
        f'<a class="mega-link" href="{pfx}/company/"><strong>{"会社概要" if is_ja else "About RxLogix"}</strong><span>{"沿革・理念・グローバル拠点" if is_ja else "Purpose, milestones & reach"}</span></a>'
        f'<a class="mega-link" href="{pfx}/leadership/"><strong>{"リーダーシップ" if is_ja else "Leadership"}</strong><span>{"経営陣プロフィール" if is_ja else "Executive team biographies"}</span></a>'
        f'<a class="mega-link" href="{pfx}/locations/"><strong>{"拠点一覧" if is_ja else "Locations"}</strong><span>{"米国・英国・インド・日本" if is_ja else "US, UK, India & Japan offices"}</span></a>'
        f'<a class="mega-link" href="{pfx}/careers/"><strong>{"採用情報" if is_ja else "Careers"}</strong><span>{"募集職種を探す" if is_ja else "Open global roles"}</span></a>'
        f'<a class="mega-link" href="{pfx}/partners/"><strong>{"パートナー" if is_ja else "Partners"}</strong><span>{"協業・アライアンス窓口" if is_ja else "SI, CRO & tech alliances"}</span></a>'
        f'<a class="mega-link" href="{pfx}/contact/"><strong>{"お問い合わせ" if is_ja else "Contact"}</strong><span>{"部門別のお問い合わせ窓口" if is_ja else "Sales, support & safety routing"}</span></a>'
        f'</div>'
    )

    # Mobile drawer: ALL 14 module links immediately visible grouped by task (NAV-02, USA-04)!
    mob_mods = []
    for g in GROUPS:
        mods = [m for m in MODULES if m["group"] == g["slug"]]
        links = "".join(
            f'<a class="mobile-link" href="{pfx}/platform/{m["slug"]}/">{esc(m["ja_name"] if is_ja else m["name"])}</a>'
            for m in mods
        )
        mob_mods.append(f'<div class="mobile-subgroup">{esc(g["ja_task"] if is_ja else g["task"])} ({g["count"]})</div><div class="mobile-grid">{links}</div>')

    mobile_drawer = f'''
    <div class="mobile-drawer" id="mobile-drawer" hidden>
      <div class="mobile-group">
        <div class="mobile-group__title">{esc(nav_labels["platform"])} (14)</div>
        {"".join(mob_mods)}
        <div class="flex-wrap mt-2">
          <a class="btn btn--sm btn--outline" href="{pfx}/platform/">{"全一覧" if is_ja else "Platform Index"}</a>
          <a class="btn btn--sm btn--outline" href="{pfx}/platform/architecture/">{"構成図" if is_ja else "Architecture"}</a>
          <a class="btn btn--sm btn--outline" href="{pfx}/trust/">{"トラストセンター" if is_ja else "Trust Center"}</a>
        </div>
      </div>
      <div class="mobile-group">
        <div class="mobile-group__title">{esc(nav_labels["solutions"])} (8)</div>
        <div class="mobile-grid">
          {"".join(f'<a class="mobile-link" href="{pfx}/solutions/{d["slug"]}/">{esc(d["ja_name"] if is_ja else d["name"])}</a>' for d in DOMAINS)}
        </div>
      </div>
      <div class="mobile-group">
        <div class="mobile-group__title">{esc(nav_labels["pvone"])}</div>
        <div class="mobile-grid">
          <a class="mobile-link" href="{pfx}/pvone-ai/">{"概要" if is_ja else "Overview"}</a>
          <a class="mobile-link" href="{pfx}/pvone-ai/agents/">{"AIエージェント" if is_ja else "Agents"}</a>
          <a class="mobile-link" href="{pfx}/pvone-ai/governance/">{"ガバナンス" if is_ja else "Governance"}</a>
        </div>
      </div>
      <div class="mobile-group">
        <div class="mobile-group__title">{esc(nav_labels["interact"])}</div>
        <div class="mobile-grid">
          <a class="mobile-link" href="{pfx}/webinars/">{"ウェビナー" if is_ja else "Webinars"}</a>
          <a class="mobile-link" href="{pfx}/case-studies/">{"導入事例" if is_ja else "Case Studies"}</a>
          <a class="mobile-link" href="{pfx}/events/">{"イベント" if is_ja else "Events"}</a>
          <a class="mobile-link" href="{pfx}/podcasts/">{"ポッドキャスト" if is_ja else "Podcasts"}</a>
          <a class="mobile-link" href="{pfx}/insights/">{"インサイト" if is_ja else "Insights"}</a>
          <a class="mobile-link" href="{pfx}/news/">{"ニュース" if is_ja else "News"}</a>
        </div>
      </div>
      <div class="mobile-group">
        <div class="mobile-group__title">{esc(nav_labels["company"])}</div>
        <div class="mobile-grid">
          <a class="mobile-link" href="{pfx}/company/">{"会社概要" if is_ja else "About"}</a>
          <a class="mobile-link" href="{pfx}/leadership/">{"経営陣" if is_ja else "Leadership"}</a>
          <a class="mobile-link" href="{pfx}/locations/">{"拠点" if is_ja else "Locations"}</a>
          <a class="mobile-link" href="{pfx}/careers/">{"採用" if is_ja else "Careers"}</a>
          <a class="mobile-link" href="{pfx}/partners/">{"パートナー" if is_ja else "Partners"}</a>
          <a class="mobile-link" href="{pfx}/contact/">{"お問い合わせ" if is_ja else "Contact"}</a>
        </div>
      </div>
    </div>'''

    lang_text = "EN" if is_ja else "日本語"
    lang_aria = "Switch language to English" if is_ja else "日本語に切り替え"

    return f'''<header class="site-header">
  <div class="container header-inner">
    <a class="brand-logo" href="{pfx}/" aria-label="RxLogix Home">{logo_svg(False)}</a>
    <nav class="primary-nav" aria-label="Primary navigation">
      <div class="nav-item">
        <button type="button" class="nav-trigger" data-dropdown-trigger aria-expanded="false" aria-controls="menu-platform">{esc(nav_labels["platform"])} {ICONS["chevron-down"]}</button>
        {platform_panel}
      </div>
      <div class="nav-item">
        <button type="button" class="nav-trigger" data-dropdown-trigger aria-expanded="false" aria-controls="menu-solutions">{esc(nav_labels["solutions"])} {ICONS["chevron-down"]}</button>
        {solutions_panel}
      </div>
      <div class="nav-item">
        <button type="button" class="nav-trigger" data-dropdown-trigger aria-expanded="false" aria-controls="menu-pvone">{esc(nav_labels["pvone"])} {ICONS["chevron-down"]}</button>
        {pvone_panel}
      </div>
      <div class="nav-item">
        <button type="button" class="nav-trigger" data-dropdown-trigger aria-expanded="false" aria-controls="menu-interact">{esc(nav_labels["interact"])} {ICONS["chevron-down"]}</button>
        {interact_panel}
      </div>
      <div class="nav-item">
        <button type="button" class="nav-trigger" data-dropdown-trigger aria-expanded="false" aria-controls="menu-company">{esc(nav_labels["company"])} {ICONS["chevron-down"]}</button>
        {company_panel}
      </div>
    </nav>
    <div class="header-utils">
      <a class="icon-btn" href="{pfx}/site-search/" aria-label="{esc(nav_labels["search"])}">{ICONS["search"]}</a>
      <a class="icon-btn lang-switch" href="{alt_path}" hreflang="{"en" if is_ja else "ja"}" aria-label="{lang_aria}">{ICONS["globe"]}<span>{lang_text}</span></a>
      <a class="btn btn--primary header-demo" href="{pfx}/request-a-demo/?source={esc(current_path)}">{esc(nav_labels["demo"])}</a>
      <button type="button" class="icon-btn mobile-menu-btn" id="mobile-menu-btn" aria-label="{esc(nav_labels["menu"])}" aria-expanded="false" aria-controls="mobile-drawer">{ICONS["menu"]}</button>
    </div>
  </div>
</header>
{mobile_drawer}'''


def build_breadcrumbs(items):
    """items = [(label, url_or_None), ...]"""
    if not items:
        return ""
    lis = []
    for idx, (label, url) in enumerate(items):
        if idx == len(items) - 1 or not url:
            lis.append(f'<li aria-current="page">{esc(label)}</li>')
        else:
            lis.append(f'<li><a href="{esc(url)}">{esc(label)}</a></li>')
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb"><div class="container"><ol>{"".join(lis)}</ol></div></nav>'


def build_footer(lang):
    is_ja = lang == "ja"
    pfx = "/ja" if is_ja else ""
    f = JA["footer"] if is_ja else {
        "tagline": "Unified AI-powered pharmacovigilance & drug safety platform trusted globally.",
        "contact": "Contact",
        "careers": "Careers",
        "trust": "Trust Center",
        "privacy": "Privacy",
        "cookies": "Cookie Choices",
        "safety": "Safety Reporting",
        "rights": "© 2026 RxLogix Corporation. All rights reserved.",
    }
    ck = JA["cookie"] if is_ja else {
        "title": "Privacy & Cookie Preferences",
        "desc": "Essential storage keeps forms and navigation working. Optional analytics wait for your explicit approval.",
        "accept": "Accept optional",
        "reject": "Reject optional",
        "withdraw": "Withdraw consent",
    }

    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <a href="{pfx}/" aria-label="RxLogix Home">{logo_svg(True)}</a>
        <p class="mt-2" style="max-width:30ch;font-size:.9rem;color:#cbd9e8">{esc(f["tagline"])}</p>
        <p class="mt-2" style="font-size:.8rem;color:#9fb4ca">SOC 2 Type II · ISO/IEC 27001 · EU–US DPF</p>
      </div>
      <div>
        <h4>{"プラットフォーム" if is_ja else "Platform"}</h4>
        <ul>
          <li><a href="{pfx}/platform/">{"全14モジュール" if is_ja else "All 14 Modules"}</a></li>
          <li><a href="{pfx}/platform/pv-case-management/">PV Case Management</a></li>
          <li><a href="{pfx}/platform/pv-reports/">PV Reports</a></li>
          <li><a href="{pfx}/platform/pv-signal/">PV Signal</a></li>
          <li><a href="{pfx}/platform/pv-datahub/">PV DataHub</a></li>
          <li><a href="{pfx}/platform/architecture/">{"構成図" if is_ja else "Architecture"}</a></li>
        </ul>
      </div>
      <div>
        <h4>{"価値・信頼" if is_ja else "Value & AI"}</h4>
        <ul>
          <li><a href="{pfx}/pvone-ai/">PVOne.AI</a></li>
          <li><a href="{pfx}/why-rxlogix/">{"選ばれる理由" if is_ja else "Why RxLogix"}</a></li>
          <li><a href="{pfx}/build-vs-buy/">{"開発 vs 導入" if is_ja else "Build vs. Buy"}</a></li>
          <li><a href="{pfx}/ownership-costs/">{"所有コスト試算" if is_ja else "Ownership Costs"}</a></li>
          <li><a href="{pfx}/roi/">ROI</a></li>
          <li><a href="{pfx}/regulatory-adoption/">{"規制当局での実績" if is_ja else "Regulatory Adoption"}</a></li>
        </ul>
      </div>
      <div>
        <h4>{"インタラクト" if is_ja else "Interact"}</h4>
        <ul>
          <li><a href="{pfx}/interact/">{"リソース一覧" if is_ja else "All Resources"}</a></li>
          <li><a href="{pfx}/webinars/">{"ウェビナー" if is_ja else "Webinars"}</a></li>
          <li><a href="{pfx}/case-studies/">{"導入事例" if is_ja else "Case Studies"}</a></li>
          <li><a href="{pfx}/events/">{"イベント" if is_ja else "Events"}</a></li>
          <li><a href="{pfx}/podcasts/">{"ポッドキャスト" if is_ja else "Podcasts"}</a></li>
          <li><a href="{pfx}/news/">{"ニュース" if is_ja else "News"}</a></li>
        </ul>
      </div>
      <div>
        <h4>{"企業情報" if is_ja else "Company"}</h4>
        <ul>
          <li><a href="{pfx}/company/">{"会社概要" if is_ja else "About RxLogix"}</a></li>
          <li><a href="{pfx}/leadership/">{"リーダーシップ" if is_ja else "Leadership"}</a></li>
          <li><a href="{pfx}/locations/">{"拠点一覧" if is_ja else "Locations"}</a></li>
          <li><a href="{pfx}/careers/">{esc(f["careers"])}</a></li>
          <li><a href="{pfx}/partners/">{"パートナー" if is_ja else "Partners"}</a></li>
          <li><a href="{pfx}/contact/">{esc(f["contact"])}</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>{esc(f["rights"])}</span>
      <div class="footer-legal">
        <a href="{pfx}/trust/">{esc(f["trust"])}</a>
        <a href="{pfx}/privacy/">{esc(f["privacy"])}</a>
        <button type="button" class="footer-link-btn" data-open-cookie-prefs>{esc(f["cookies"])}</button>
        <a href="{pfx}/safety-reporting/">{esc(f["safety"])}</a>
        <a href="{pfx}/site-search/">{"サイト内検索" if is_ja else "Site Search"}</a>
      </div>
    </div>
  </div>
</footer>

<aside class="cookie-banner" id="cookie-banner" hidden aria-label="Cookie preferences">
  <div style="flex:1;min-width:220px">
    <strong class="text-navy">{esc(ck["title"])}</strong>
    <p class="text-sm">{esc(ck["desc"])}</p>
  </div>
  <div class="flex-wrap">
    <button type="button" class="btn btn--sm btn--outline" data-cookie-reject>{esc(ck["reject"])}</button>
    <button type="button" class="btn btn--sm btn--primary" data-cookie-accept>{esc(ck["accept"])}</button>
  </div>
</aside>

<dialog class="modal" id="cookie-modal" aria-labelledby="cookie-modal-title">
  <div class="modal__head">
    <h3 id="cookie-modal-title">{esc(ck["title"])}</h3>
    <button type="button" class="btn btn--sm btn--outline" data-close-dialog>{"閉じる" if is_ja else "Close"}</button>
  </div>
  <div class="modal__body">
    <p>{esc(ck["desc"])}</p>
    <div class="mono-box mt-2" data-consent-status>Optional analytics: Not yet chosen (essential only)</div>
    <div class="flex-wrap mt-3">
      <button type="button" class="btn btn--primary btn--sm" data-cookie-accept data-close-dialog>{esc(ck["accept"])}</button>
      <button type="button" class="btn btn--outline btn--sm" data-cookie-reject data-close-dialog>{esc(ck["reject"])}</button>
      <button type="button" class="btn btn--outline btn--sm" data-cookie-withdraw data-close-dialog>{esc(ck["withdraw"])}</button>
    </div>
    <p class="text-sm mt-3"><a href="{pfx}/privacy/">{"プライバシーポリシー全文" if is_ja else "Read full Privacy Notice & retention details"} →</a></p>
  </div>
</dialog>'''


def render_page(
    *,
    lang,
    path,
    alt_path,
    title,
    description,
    body_html,
    breadcrumbs=None,
    extra_scripts=None,
    body_attrs="",
    json_ld=None,
):
    en_path = path[3:] if path.startswith("/ja") else path
    if not en_path.startswith("/"):
        en_path = "/" + en_path
    ja_path = "/ja" + (en_path if en_path != "/" else "/")
    canonical = f"https://rxlogix.com{path}"
    ld_obj = json_ld or {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": title,
        "description": description,
        "url": canonical,
        "inLanguage": lang,
        "publisher": {"@type": "Organization", "name": "RxLogix", "url": "https://rxlogix.com/"},
    }
    scripts = ['<script src="/assets/js/app.js" defer></script>']
    for s in (extra_scripts or []):
        scripts.append(f'<script src="/assets/js/{s}" defer></script>')

    skip_label = "本文へスキップ" if lang == "ja" else "Skip to main content"
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)} | RxLogix</title>
  <meta name="description" content="{esc(description)}">
  <link rel="canonical" href="{esc(canonical)}">
  <link rel="alternate" hreflang="en" href="https://rxlogix.com{esc(en_path)}">
  <link rel="alternate" hreflang="ja" href="https://rxlogix.com{esc(ja_path)}">
  <link rel="alternate" hreflang="x-default" href="https://rxlogix.com{esc(en_path)}">
  <meta property="og:title" content="{esc(title)} | RxLogix">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="website">
  <meta name="theme-color" content="#172E48">
  <link rel="stylesheet" href="/assets/css/styles.css">
  <script type="application/ld+json">{json.dumps(ld_obj, ensure_ascii=False)}</script>
</head>
<body {body_attrs}>
  <a class="skip-link" href="#main">{skip_label}</a>
  {build_header(lang, path, alt_path)}
  {build_breadcrumbs(breadcrumbs) if breadcrumbs else ""}
  <main id="main">
    {body_html}
  </main>
  {build_footer(lang)}
  {"".join(scripts)}
</body>
</html>'''
