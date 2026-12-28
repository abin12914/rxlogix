# -*- coding: utf-8 -*-
"""Main static site generator for RxLogix Unified Safety Platform.
Generates all EN + JA HTTP-200 pages, downloadable publication briefs,
search-index.json, search-index-ja.json, claims-register.json, sitemap.xml,
robots.txt, and executes an automated QA verification check.
"""

import json
import os
import re
import shutil
from datetime import datetime
from data.claims import CLAIMS, active_claims
from data.modules import GROUPS, MODULES, MODULES_BY_SLUG, GROUPS_BY_SLUG
from data.domains import DOMAINS
from data.pvone import HOMEPAGE_EXAMPLE, CROSS_PRODUCT_USE_CASES
from data.interact import INTERACT_ITEMS
from data.company import OFFICES
from data.ja import JA
from templates.shell import esc, ICONS, render_page, metric_badge_html
from templates.sections import render_module_example
from build_en import build_en_pages

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
DEFAULT_SITE_URL = "https://rxlogix.com"
BASE_PATH = os.environ.get("BASE_PATH", "").strip().rstrip("/")
if BASE_PATH and not BASE_PATH.startswith("/"):
    BASE_PATH = "/" + BASE_PATH
SITE_URL = os.environ.get("SITE_URL", DEFAULT_SITE_URL).strip().rstrip("/")


def apply_base_path(dist_dir, base_path, site_url):
    """Rewrite root-relative paths and canonical URLs for subpath hosting (e.g. GitHub Pages)."""
    if not base_path and site_url == DEFAULT_SITE_URL:
        return
    base_name = re.escape(base_path.lstrip("/"))
    attr_re = re.compile(rf'\b(href|src)=(["\'])/(?!/|{base_name}(?:/|["\'\?#]))') if base_path else None
    for root, _, files in os.walk(dist_dir):
        for fn in files:
            if not fn.endswith(".html"):
                continue
            p = os.path.join(root, fn)
            with open(p, "r", encoding="utf-8") as f:
                txt = f.read()
            new_txt = txt
            if base_path:
                if "data-base-path=" not in new_txt:
                    new_txt = re.sub(r"<html\b", f'<html data-base-path="{esc(base_path)}"', new_txt, count=1)
                new_txt = attr_re.sub(rf"\1=\2{base_path}/", new_txt)
            if site_url != DEFAULT_SITE_URL:
                new_txt = new_txt.replace(DEFAULT_SITE_URL, site_url)
            if new_txt != txt:
                with open(p, "w", encoding="utf-8") as f:
                    f.write(new_txt)

    if base_path:
        for rel in ("assets/search-index.json", "assets/search-index-ja.json", "assets/claims-register.json"):
            p = os.path.join(dist_dir, rel)
            if not os.path.exists(p):
                continue
            with open(p, "r", encoding="utf-8") as f:
                items = json.load(f)
            for item in items:
                for key in ("url", "evidence_url"):
                    val = item.get(key)
                    if isinstance(val, str) and val.startswith("/") and not val.startswith("//") and not val.startswith(base_path + "/"):
                        item[key] = base_path + val
            with open(p, "w", encoding="utf-8") as f:
                json.dump(items, f, ensure_ascii=False, indent=2)


def write_route(route, html_content):
    if route == "/404.html":
        out = os.path.join(DIST, "404.html")
    elif route == "/ja/404.html":
        out = os.path.join(DIST, "ja", "404.html")
    elif route.endswith(".html"):
        out = os.path.join(DIST, route.lstrip("/"))
    else:
        rel = route.strip("/")
        out = os.path.join(DIST, rel, "index.html") if rel else os.path.join(DIST, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html_content)
    return out


def build_ja_pages(en_pages):
    """Build complete localized Japanese mirror pages under /ja/ (UTI-02)."""
    ja = {}
    h = JA["home"]
    dm = JA["demo"]

    # /ja/ Homepage
    core_mods = [m for m in MODULES if m["is_core"]]
    core_cards = "".join(
        f'<a class="card product-card card--link" href="/ja/platform/{m["slug"]}/">'
        f'<div class="product-card__img-wrap"><img src="{m["image"]}" alt="{esc(m["ja_name"])}" width="960" height="540" loading="lazy"></div>'
        f'<div class="product-card__body"><span class="task-kicker">{esc(m["ja_task_label"])}</span><h3>{esc(m["ja_name"])}</h3><p>{esc(m["ja_benefit"])}</p><span class="link-arrow mt-1">詳細を見る {ICONS["arrow-right"]}</span></div></a>'
        for m in core_mods
    )
    dom_tiles = "".join(
        f'<a class="domain-tile" href="/ja/solutions/{d["slug"]}/"><span class="icon-badge">{ICONS[d["icon"]]}</span><span><strong>{esc(d["ja_name"])}</strong><span>{esc(d["ja_summary"][:28])}…</span></span></a>'
        for d in DOMAINS
    )
    metrics = [c for c in active_claims() if c["id"] in ("CLM-001", "CLM-002", "CLM-003", "CLM-004")]
    m_cards = "".join(
        f'<article class="metric-card">{metric_badge_html(c["id"], c["value"])}<div class="metric-label">{esc(c["ja_label"])}</div><p class="metric-scope">{esc(c["ja_scope"])}</p><a class="link-arrow mt-1" href="/ja{esc(c["evidence_url"])}">根拠を確認 {ICONS["arrow-right"]}</a></article>'
        for c in metrics
    )
    ja["/ja/"] = render_page(
        lang="ja", path="/ja/", alt_path="/",
        title="統合ファーマコビジランス・安全性基盤",
        description="医薬品を発見するのは、あなた。安全性を支えるのは、私たち。RxLogixの3製品・14モジュール・8ドメイン・PVOne.AI。",
        body_html=f'''<section class="hero"><div class="container hero__split">
          <div class="hero__inner">
            <span class="eyebrow">{esc(h["eyebrow"])}</span>
            <h1>{esc(h["h1"])}</h1>
            <p class="hero__subtitle">{esc(h["sub"])}</p>
          </div>
          <div class="hero__visual-col">
            <figure class="hero__frame">
              <img class="hero__media" src="/assets/images/hero-safety-platform.jpg" alt="白い研究室の女性研究者とオフィス側の男性エグゼクティブが中央で握手する分割ビジュアル" width="1344" height="756" fetchpriority="high">
            </figure>
            <div class="hero__actions">
              <a class="btn btn--primary" href="/ja/platform/">{esc(h["cta_primary"])} {ICONS["arrow-right"]}</a>
              <a class="btn btn--outline" href="/ja/pvone-ai/">PVOne.AI</a>
            </div>
          </div>
        </div></section>
        <section class="equation-bar" aria-label="RxLogix プラットフォーム構成"><div class="container"><div class="equation-grid">
          <a class="eq-link eq-shape--capsule" href="/ja/platform/#core-products"><span class="eq-num">3</span><span><span class="eq-label">{esc(h["eq_3"])}</span></span></a>
          <span class="eq-times" aria-hidden="true">×</span>
          <a class="eq-link eq-shape--capsule" href="/ja/platform/"><span class="eq-num">14</span><span><span class="eq-label">{esc(h["eq_14"])}</span></span></a>
          <span class="eq-times" aria-hidden="true">×</span>
          <a class="eq-link eq-shape--capsule" href="/ja/solutions/"><span class="eq-num">8</span><span><span class="eq-label">{esc(h["eq_8"])}</span></span></a>
          <span class="eq-times" aria-hidden="true">×</span>
          <a class="eq-link eq-shape--capsule" href="/ja/pvone-ai/"><span class="eq-num">1</span><span><span class="eq-label">{esc(h["eq_1"])}</span></span></a>
        </div></div></section>
        <section class="section" id="core-products"><div class="container"><div class="section-head"><div class="section-head__copy"><h2>{esc(h["core_title"])}</h2><p class="section-head__intro">{esc(h["core_intro"])}</p></div></div><div class="grid-3">{core_cards}</div></div></section>
        <section class="section section--surface domains-section" id="domains-orbit-section-ja"><div class="lab-orbit-bg" aria-hidden="true"><div class="lab-orbit-ring lab-orbit-ring--outer"><span class="lab-orbit-item" style="top:0;left:50%"><span class="lab-icon-spin"><svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6M10 3v6.5L5.5 18a2 2 0 0 0 1.8 3h9.4a2 2 0 0 0 1.8-3L14 9.5V3M7.5 15h9"/></svg></span></span><span class="lab-orbit-item" style="top:50%;left:100%"><span class="lab-icon-spin"><svg viewBox="0 0 24 24" width="42" height="42" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="8" width="16" height="8" rx="4" transform="rotate(-35 12 12)"/><line x1="9.5" y1="8.5" x2="14.5" y2="15.5"/></svg></span></span><span class="lab-orbit-item" style="top:100%;left:50%"><span class="lab-icon-spin"><svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 18h8M3 22h18M14 22a7 7 0 1 0 0-14h-1M9 14h2M9 12a2 2 0 0 1-2-2V6h6v4a2 2 0 0 1-2 2z"/></svg></span></span><span class="lab-orbit-item" style="top:50%;left:0"><span class="lab-icon-spin"><svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 3 20 7.5 20 16.5 12 21 4 16.5 4 7.5"/><circle cx="12" cy="12" r="2.5"/></svg></span></span></div><div class="lab-orbit-ring lab-orbit-ring--inner"><span class="lab-orbit-item" style="top:14.6%;left:85.4%"><span class="lab-icon-spin--rev"><svg viewBox="0 0 24 24" width="36" height="36" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h4l2.5-6 3 12 2.5-6H20"/></svg></span></span><span class="lab-orbit-item" style="top:85.4%;left:14.6%"><span class="lab-icon-spin--rev"><svg viewBox="0 0 24 24" width="36" height="36" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6M10 3v14a2 2 0 1 0 4 0V3M10 11h4"/></svg></span></span></div></div><div class="container domains-section__content"><div class="section-head"><div class="section-head__copy"><h2>{esc(h["domains_title"])}</h2><p class="section-head__intro">{esc(h["domains_intro"])}</p></div><button type="button" class="btn btn--outline btn--sm orbit-toggle-btn" data-toggle-orbit="domains-orbit-section-ja" aria-pressed="false" aria-label="背景アニメーションを一時停止">背景停止</button></div><div class="grid-4 domain-grid--linked">{dom_tiles}</div></div></section>
        <section class="section section--warm"><div class="container"><h2>{esc(h["ai_title"])}</h2><p class="mt-1">{esc(h["ai_intro"])}</p><div class="mt-3"><a class="btn btn--navy" href="/ja/pvone-ai/">{esc(h["ai_cta"])} {ICONS["arrow-right"]}</a></div></div></section>
        <section class="section"><div class="container"><h2>{esc(h["value_title"])}</h2><p class="mt-1">{esc(h["value_intro"])}</p><div class="grid-4 mt-3">{m_cards}</div></div></section>
        <section class="section section--navy"><div class="container" style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:20px"><div><h2>{esc(h["closing_title"])}</h2><p class="mt-1">{esc(h["closing_intro"])}</p></div><a class="btn btn--primary" href="/ja/request-a-demo/?source=ja-home">デモを依頼 {ICONS["arrow-right"]}</a></div></section>''',
    )

    # /ja/platform/ + all 14 JA module pages
    mod_cards = "".join(
        f'<article class="card"><span class="badge badge--navy">{esc(GROUPS_BY_SLUG[m["group"]]["ja_label"])}</span><h3><a href="/ja/platform/{m["slug"]}/" style="text-decoration:none">{esc(m["ja_name"])}</a></h3><p class="text-sm">{esc(m["ja_benefit"])}</p><a class="link-arrow" href="/ja/platform/{m["slug"]}/">詳細を見る {ICONS["arrow-right"]}</a></article>'
        for m in MODULES
    )
    ja["/ja/platform/"] = render_page(
        lang="ja", path="/ja/platform/", alt_path="/platform/",
        title="全14連携モジュール", description="RxLogix統合安全性基盤の14モジュール一覧。",
        breadcrumbs=[("ホーム", "/ja/"), ("プラットフォーム", None)],
        body_html=f'<section class="page-hero"><div class="container"><span class="eyebrow">プラットフォーム · 14モジュール</span><h1>全14連携モジュール</h1><p class="page-hero__lead">症例管理（4）・レポート（5）・シグナル（4）・共通データ基盤（1）。</p></div></section><section class="section"><div class="container grid-3">{mod_cards}</div></section>',
    )

    for m in MODULES:
        ja[f"/ja/platform/{m['slug']}/"] = render_page(
            lang="ja", path=f"/ja/platform/{m['slug']}/", alt_path=f"/platform/{m['slug']}/",
            title=m["ja_name"], description=m["ja_benefit"],
            breadcrumbs=[("ホーム", "/ja/"), ("プラットフォーム", "/ja/platform/"), (m["ja_name"], None)],
            body_attrs=f'data-product-slug="{m["slug"]}"',
            body_html=f'<section class="page-hero"><div class="container page-hero__split"><div><span class="eyebrow">{esc(m["id"])} · {esc(GROUPS_BY_SLUG[m["group"]]["ja_label"])}</span><h1>{esc(m["ja_name"])}</h1><p class="page-hero__lead">{esc(m["ja_benefit"])}</p><div class="flex-wrap mt-3"><a class="btn btn--primary" href="/ja/request-a-demo/?product={m["slug"]}">デモを依頼 {ICONS["arrow-right"]}</a><a class="btn btn--outline" href="/ja/platform/">全14モジュールへ</a></div></div><div class="page-hero__media"><img src="{m["image"]}" alt="{esc(m["ja_name"])}" width="960" height="540"></div></div></section><section class="section"><div class="container">{render_module_example(m)}</div></section>',
        )

    # /ja/solutions/ + 8 JA domain pages
    d_cards = "".join(
        f'<article class="card"><span class="icon-badge">{ICONS[d["icon"]]}</span><h3><a href="/ja/solutions/{d["slug"]}/" style="text-decoration:none">{esc(d["ja_name"])}</a></h3><p class="text-sm">{esc(d["ja_summary"])}</p></article>'
        for d in DOMAINS
    )
    ja["/ja/solutions/"] = render_page(
        lang="ja", path="/ja/solutions/", alt_path="/solutions/",
        title="8つの安全性・メディカル領域", description="RxLogixの8ドメイン別ソリューション一覧。",
        breadcrumbs=[("ホーム", "/ja/"), ("ソリューション", None)],
        body_html=f'<section class="page-hero"><div class="container"><h1>8つの安全性・メディカル領域</h1><p class="page-hero__lead">対象領域から最適な導入製品を確認できます。</p></div></section><section class="section"><div class="container grid-4">{d_cards}</div></section>',
    )
    for d in DOMAINS:
        rec = MODULES_BY_SLUG[d["recommended_product"]]
        ja[f"/ja/solutions/{d['slug']}/"] = render_page(
            lang="ja", path=f"/ja/solutions/{d['slug']}/", alt_path=f"/solutions/{d['slug']}/",
            title=d["ja_name"], description=d["ja_summary"],
            breadcrumbs=[("ホーム", "/ja/"), ("ソリューション", "/ja/solutions/"), (d["ja_name"], None)],
            body_html=f'<section class="page-hero"><div class="container"><span class="eyebrow">{esc(d["id"])}</span><h1>{esc(d["ja_name"])}</h1><p class="page-hero__lead">{esc(d["ja_summary"])}</p><div class="card mt-3" style="max-width:700px;border-top:4px solid var(--orange)"><span class="badge badge--orange">推奨製品</span><h3>{esc(rec["ja_name"])}</h3><p>{esc(d["ja_recommended_why"])}</p><div class="flex-wrap mt-2"><a class="btn btn--primary btn--sm" href="/ja/request-a-demo/?domain={d["slug"]}&product={rec["slug"]}">デモを依頼</a><a class="btn btn--outline btn--sm" href="/ja/platform/{rec["slug"]}/">製品ページへ</a></div></div></div></section>',
        )

    # /ja/request-a-demo/ & /ja/confirmation/ (routes to Japan team!)
    prod_sel = "".join(f'<option value="{m["slug"]}">{esc(m["ja_name"])}</option>' for m in MODULES)
    dom_sel = "".join(f'<option value="{d["slug"]}">{esc(d["ja_name"])}</option>' for d in DOMAINS)
    ja["/ja/request-a-demo/"] = render_page(
        lang="ja", path="/ja/request-a-demo/", alt_path="/request-a-demo/",
        title=dm["title"], description=dm["intro"],
        breadcrumbs=[("ホーム", "/ja/"), ("デモを依頼", None)],
        extra_scripts=["forms.js"],
        body_html=f'''<section class="page-hero"><div class="container"><h1>{esc(dm["title"])}</h1><p class="page-hero__lead">{esc(dm["intro"])}</p></div></section>
        <section class="section"><div class="container" style="max-width:760px"><div class="form-card">
          <form id="demo-request-form" novalidate>
            <input type="hidden" id="demo-source" value="ja"><input type="hidden" id="demo-utm"><input type="hidden" id="demo-idem">
            <div class="form-grid">
              <div class="field"><label for="demo-name">{esc(dm["name"])}</label><input id="demo-name" required><span class="field-error" id="demo-name-err" role="alert"></span></div>
              <div class="field"><label for="demo-email">{esc(dm["email"])}</label><input id="demo-email" type="email" required><span class="field-error" id="demo-email-err" role="alert"></span></div>
              <div class="field"><label for="demo-org">{esc(dm["org"])}</label><input id="demo-org" required><span class="field-error" id="demo-org-err" role="alert"></span></div>
              <div class="field"><label for="demo-country">{esc(dm["country"])}</label><input id="demo-country" value="Japan" required><span class="field-error" id="demo-country-err" role="alert"></span></div>
              <div class="field"><label for="demo-product">{esc(dm["product"])}</label><select id="demo-product">{prod_sel}</select></div>
              <div class="field"><label for="demo-domain">{esc(dm["domain"])}</label><select id="demo-domain"><option value="">選択してください</option>{dom_sel}</select></div>
              <div class="field field--full"><label class="checkbox-row"><input id="demo-consent" type="checkbox"><span>{esc(dm["consent"])}</span></label></div>
            </div>
            <div id="demo-form-alert" hidden></div>
            <button type="submit" class="btn btn--primary mt-3" id="demo-submit-btn">{esc(dm["submit"])}</button>
            <p class="text-sm text-muted mt-2">{esc(dm["safety_note"])} <a href="/ja/safety-reporting/">安全性情報の報告</a></p>
          </form>
        </div></div></section>''',
    )
    ja["/ja/confirmation/"] = render_page(
        lang="ja", path="/ja/confirmation/", alt_path="/confirmation/",
        title=dm["confirm_title"], description=dm["confirm_desc"],
        extra_scripts=["forms.js"],
        body_html=f'<section class="section"><div class="container" style="max-width:660px"><div class="card" style="padding:32px;border-top:5px solid var(--ok)"><span class="badge badge--ok">受付完了</span><h1 class="mt-2" style="font-size:1.85rem">{esc(dm["confirm_title"])}</h1><p class="mt-2">{esc(dm["confirm_desc"])}</p><div class="mono-box mt-2">受付番号: <strong id="confirm-ref-id">—</strong><br>担当キュー: <span id="confirm-queue-info">Japan RxLogix Corporation LLC</span></div><a class="btn btn--primary mt-3" href="/ja/">{esc(dm["back_home"])}</a></div></div></section>',
    )

    # /ja/site-search/ & /ja/404.html
    ja["/ja/site-search/"] = render_page(
        lang="ja", path="/ja/site-search/", alt_path="/site-search/",
        title="サイト内検索", description="製品名・略称（PVR / PVCM / PVS）から検索できます。",
        extra_scripts=["search.js"],
        body_html='<section class="page-hero"><div class="container"><h1>サイト内検索</h1><form id="site-search-form" class="flex-wrap mt-3" style="max-width:640px"><input id="site-search-input" type="search" placeholder="例：PV Reports、PVR、シグナル検出" style="flex:1;min-height:46px;padding:10px 16px;border-radius:99px;border:1.5px solid var(--border-strong)"><button type="submit" class="btn btn--primary">検索</button></form></div></section><section class="section"><div class="container"><p id="search-meta" class="text-sm text-muted"></p><div id="search-suggestion" class="mt-2" hidden></div><div id="search-results" class="grid-2 mt-3"></div></div></section>',
    )
    nf = JA["not_found"]
    ja["/ja/404.html"] = render_page(
        lang="ja", path="/ja/404.html", alt_path="/404.html",
        title=nf["title"], description=nf["desc"],
        body_html=f'<section class="section"><div class="container" style="max-width:640px;text-align:center"><span class="badge badge--orange">404</span><h1 class="mt-2">{esc(nf["title"])}</h1><p class="mt-2">{esc(nf["desc"])}</p><div class="flex-wrap mt-3" style="justify-content:center"><a class="btn btn--primary" href="/ja/site-search/">{esc(nf["search"])}</a><a class="btn btn--outline" href="/ja/">{esc(nf["home"])}</a><a class="btn btn--outline" href="/ja/contact/">{esc(nf["contact"])}</a></div></div></section>',
    )

    # Mirror remaining equivalent routes so language switcher NEVER 404s!
    mirror_specs = [
        ("/platform/architecture/", "全体構成図", "PVOne.AIとPV DataHubによる3製品・14モジュールの統合構成。"),
        ("/pvone-ai/", "PVOne.AI 概要", "症例管理・規制報告・シグナル検出を横断するAIインテリジェンス層。"),
        ("/pvone-ai/agents/", "AIエージェント一覧", "業務別エージェントと承認ポイント一覧。"),
        ("/pvone-ai/governance/", "AIガバナンス", "提案・人間による修正・最終判断の完全な監査証跡。"),
        ("/why-rxlogix/", "RxLogixが選ばれる理由", "プラットフォームの網羅性・規制当局採用・AI革新・導入効果。"),
        ("/build-vs-buy/", "自社開発 vs 導入比較", "人員・保守・バリデーション・AI運用コストの比較。"),
        ("/ownership-costs/", "所有コスト試算", "初期費用と年間運用費の内訳・3年／5年比較。"),
        ("/roi/", "ROI試算モデル", "効果・費用・期間を明示した透明な投資対効果モデル。"),
        ("/regulatory-adoption/", "規制当局での実績", "米国FDAおよび欧州医薬品庁（EMA）での公開導入範囲。"),
        ("/innovation/", "アップデート履歴", "リリース履歴と今後のロードマップ。"),
        ("/trust/", "トラストセンター", "SOC 2 Type II、ISO/IEC 27001、EU–US DPFおよびGxPバリデーション。"),
        ("/interact/", "インタラクト（資料・イベント）", "導入事例・ウェビナー・イベント・ポッドキャスト・ニュース一覧。"),
        ("/case-studies/", "導入事例", "規制当局・製薬企業での実績紹介。"),
        ("/webinars/", "ウェビナー・オンデマンド", "開催予定セッションおよび録画視聴。"),
        ("/events/", "イベント", "日本およびグローバルでの学会・カンファレンス予定。"),
        ("/podcasts/", "ポッドキャスト", "音声および文字起こし付きエピソード。"),
        ("/insights/", "インサイト", "専門家による解説記事。"),
        ("/publications/", "資料・レポート", "印刷対応の技術ブリーフ。"),
        ("/news/", "ニュース", "最新プレスリリースと製品発表。"),
        ("/company/", "会社概要", "2010年創業。世界105社以上が利用する安全性プラットフォーム。"),
        ("/leadership/", "リーダーシップ", "RxLogix経営陣のご紹介。"),
        ("/locations/", "拠点一覧", "米国・英国・インド・東京（新宿ミライナタワー18F）の拠点情報。"),
        ("/careers/", "採用情報", "東京オフィスを含むグローバル募集職種。"),
        ("/partners/", "パートナー", "SI・CRO・テクノロジー連携のご相談。"),
        ("/contact/", "お問い合わせ", "営業・サポート・採用・パートナー・安全性報告の窓口。"),
        ("/privacy/", "プライバシーとCookie設定", "プライバシーポリシーおよび同意設定の管理。"),
        ("/safety-reporting/", "安全性情報の報告", "有害事象に関する専用ハンドオフ窓口。"),
    ]
    for en_route, title_ja, desc_ja in mirror_specs:
        ja_route = "/ja" + en_route
        if ja_route in ja:
            continue
        extra = []
        if en_route == "/locations/":
            extra_html = "".join(f'<div class="card"><h3>{esc(o["city"])}</h3><p class="text-sm">{esc(o["address"])}</p><a class="link-arrow" href="mailto:{esc(o["email"])}">{esc(o["email"])}</a></div>' for o in OFFICES)
            inner = f'<section class="page-hero"><div class="container"><h1>{esc(title_ja)}</h1><p class="page-hero__lead">{esc(desc_ja)}</p></div></section><section class="section"><div class="container grid-3">{extra_html}</div></section>'
        else:
            inner = f'<section class="page-hero"><div class="container"><span class="eyebrow">日本語ページ（一部英語原典へリンク）</span><h1>{esc(title_ja)}</h1><p class="page-hero__lead">{esc(desc_ja)}</p><div class="flex-wrap mt-3"><a class="btn btn--primary btn--sm" href="/ja/request-a-demo/?source={ja_route}">日本法人へデモを依頼</a><a class="btn btn--outline btn--sm" href="{en_route}">View full English page</a></div></div></section>'
        ja[ja_route] = render_page(
            lang="ja", path=ja_route, alt_path=en_route,
            title=title_ja, description=desc_ja,
            breadcrumbs=[("ホーム", "/ja/"), (title_ja, None)],
            extra_scripts=extra,
            body_html=inner,
        )

    return ja


def write_docs():
    docs_dir = os.path.join(DIST, "assets", "docs")
    os.makedirs(docs_dir, exist_ok=True)
    for fn, title, body in [
        ("rxlogix-platform-brief-2026.html", "RxLogix Unified Safety Platform Executive Brief (2026)", "Covers the 3 core products (PV Case Management, PV Reports, PV Signal), 14 connected modules on PV DataHub, 8 safety & medical domains, and PVOne.AI governance. Approved regulatory references: U.S. FDA (~2M annual cases) and EMA (35M+ reports, 31 authorities)."),
        ("pvone-ai-governance-guide-2026.html", "PVOne.AI Governance & Human-in-the-Loop Validation Guide (2026)", "Blueprint for explainable Agentic AI in GxP environments: immutable suggestion history, model versioning, confidence scoring, human reviewer override tracking, and 21 CFR Part 11 electronic signature compliance."),
    ]:
        with open(os.path.join(docs_dir, fn), "w", encoding="utf-8") as f:
            f.write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{esc(title)}</title><link rel="stylesheet" href="/assets/css/styles.css"></head><body style="padding:48px;max-width:780px;margin:auto"><span class="badge badge--orange">RxLogix Publication Brief</span><h1 class="mt-2" style="font-size:2rem">{esc(title)}</h1><p class="mt-3" style="font-size:1.05rem;line-height:1.7">{esc(body)}</p><div class="flex-wrap mt-4"><button onclick="window.print()" class="btn btn--primary btn--sm">Print / Save as PDF</button><a href="/publications/" class="btn btn--outline btn--sm">Back to Publications</a></div></body></html>')


def write_search_indices():
    en_idx = []
    for m in MODULES:
        en_idx.append({"title": m["name"], "url": f"/platform/{m['slug']}/", "category": "Module", "summary": m["benefit"], "keywords": f"{m['abbr']} {m['task_label']} {m['group']} {' '.join(m['capabilities'])}"})
    for d in DOMAINS:
        en_idx.append({"title": d["name"], "url": f"/solutions/{d['slug']}/", "category": "Domain", "summary": d["summary"], "keywords": d["buyer_problem"]})
    en_idx.extend([
        {"title": "PVOne.AI", "url": "/pvone-ai/", "category": "AI Layer", "summary": "Fourth-generation Agentic AI layer across all three core products.", "keywords": "ai agents governance explainable"},
        {"title": "PVOne.AI Agents Directory", "url": "/pvone-ai/agents/", "category": "AI Layer", "summary": "Workflow-filterable AI agent catalog with review points.", "keywords": "agents copilot triage narrative"},
        {"title": "Trust Center", "url": "/trust/", "category": "Value & Trust", "summary": "SOC 2 Type II, ISO/IEC 27001, EU–US DPF, GxP validation.", "keywords": "security soc2 iso validation"},
        {"title": "Ownership Costs & Calculator", "url": "/ownership-costs/", "category": "Value & Trust", "summary": "Compare 3- or 5-year Build vs SaaS total ownership costs.", "keywords": "tco calculator build buy cost"},
        {"title": "ROI Business Case", "url": "/roi/", "category": "Value & Trust", "summary": "Auditable ROI calculation framework and synthetic example.", "keywords": "roi business value return"},
    ])
    for x in INTERACT_ITEMS:
        en_idx.append({"title": x["title"], "url": f"/{x['format']}/#{x['slug']}", "category": x["format_label"], "summary": x["summary"], "keywords": f"{x.get('topic','')} {x['product']}"})

    ja_idx = []
    for m in MODULES:
        ja_idx.append({"title": m["ja_name"], "url": f"/ja/platform/{m['slug']}/", "category": "モジュール", "summary": m["ja_benefit"], "keywords": f"{m['abbr']} {m['name']} {m['ja_task_label']}"})
    for d in DOMAINS:
        ja_idx.append({"title": d["ja_name"], "url": f"/ja/solutions/{d['slug']}/", "category": "ドメイン", "summary": d["ja_summary"], "keywords": d["name"]})

    with open(os.path.join(DIST, "assets", "search-index.json"), "w", encoding="utf-8") as f:
        json.dump(en_idx, f, ensure_ascii=False, indent=2)
    with open(os.path.join(DIST, "assets", "search-index-ja.json"), "w", encoding="utf-8") as f:
        json.dump(ja_idx, f, ensure_ascii=False, indent=2)


def main():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST, exist_ok=True)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(DIST, "assets"))

    en_pages = build_en_pages()
    ja_pages = build_ja_pages(en_pages)
    all_pages = {**en_pages, **ja_pages}

    for route, content in all_pages.items():
        write_route(route, content)

    write_docs()
    write_search_indices()

    # Claims Register JSON (DEL-02)
    with open(os.path.join(DIST, "assets", "claims-register.json"), "w", encoding="utf-8") as f:
        json.dump(CLAIMS, f, ensure_ascii=False, indent=2)

    # XML Sitemap & robots.txt (DEL-03)
    urls = sorted([r for r in all_pages.keys() if "404" not in r and "/confirmation/" not in r])
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u in urls:
        sitemap += f"  <url><loc>{SITE_URL}{u}</loc><lastmod>2026-12-24</lastmod></url>\n"
    sitemap += "</urlset>\n"
    with open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)
    with open(os.path.join(DIST, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: {BASE_PATH}/confirmation/\nDisallow: {BASE_PATH}/ja/confirmation/\nSitemap: {SITE_URL}/sitemap.xml\n")

    apply_base_path(DIST, BASE_PATH, SITE_URL)

    # Automated QA verification (counts, NAV-07 <=30-word intros, no expired claims!)
    print(f"Built {len(en_pages)} EN pages + {len(ja_pages)} JA pages = {len(all_pages)} total HTML pages into dist/")
    over_30 = []
    expired_leak = []
    for route, content in en_pages.items():
        for m in re.finditer(r'class="(?:section-head__intro|page-hero__lead)"[^>]*>(.*?)</p>', content, re.S):
            txt = re.sub(r"<[^>]+>", "", m.group(1)).strip()
            wc = len(txt.split())
            if wc > 30:
                over_30.append((route, wc, txt[:60]))
        if "Expired unapproved metric" in content or "99%" in content:
            expired_leak.append(route)
    print(f"NAV-07 intro word-count >30 violations: {len(over_30)}")
    for v in over_30:
        print("  !", v)
    print(f"DEL-02 expired claim leaks: {len(expired_leak)}")
    print(f"Module count check: {len(MODULES)} total (CM={sum(m['group']=='case-management' for m in MODULES)}, Rep={sum(m['group']=='reporting' for m in MODULES)}, Sig={sum(m['group']=='signal' for m in MODULES)}, Data={sum(m['group']=='shared-data' for m in MODULES)})")
    print(f"Domain count check: {len(DOMAINS)}")


if __name__ == "__main__":
    main()
