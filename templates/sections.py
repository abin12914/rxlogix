# -*- coding: utf-8 -*-
"""Interactive module example renderers (MOD-01..MOD-14) & captioned players (PLA-04, HOM-02)."""

import json
from templates.shell import esc, ICONS


def render_module_example(mod):
    t = mod["example_type"]
    d = mod["example_data"]

    if t == "case_lifecycle":
        cards = "".join(
            f'<div class="workflow-step">'
            f'<span class="badge {"badge--warn" if "Action" in s["status"] else ("badge--ok" if s["status"]=="Locked" else "badge--navy")}">{esc(s["status"])}</span>'
            f'<div class="workflow-step__title mt-1">{esc(s["stage"])}</div>'
            f'<p class="text-sm mt-1">{esc(s["detail"])}</p></div>'
            for s in d["steps"]
        )
        return (
            f'<div class="card"><h3>{esc(mod["example_title"])}</h3>'
            f'<p class="text-sm"><strong>Case ID:</strong> {esc(d["case_id"])} · <strong>Product:</strong> {esc(d["product"])} · <strong>Event:</strong> {esc(d["event"])}</p>'
            f'<div class="workflow-row mt-1">{cards}</div></div>'
        )

    if t == "triage_compare":
        cols = "".join(
            f'<div class="card" style="border-top:4px solid {"#b91c1c" if r["priority_level"]=="urgent" else "#0f766e"}">'
            f'<span class="badge {"badge--danger" if r["priority_level"]=="urgent" else "badge--ok"}">{esc(r["priority"])}</span>'
            f'<h4>{esc(r["id"])} · {esc(r["source"])}</h4>'
            f'<p class="text-sm">{esc(r["summary"])}</p>'
            f'<div class="mono-box"><strong>Reason:</strong> {esc(r["reason"])}<br><strong>Next action:</strong> {esc(r["next_action"])}</div></div>'
            for r in d["reports"]
        )
        return f'<h3>{esc(mod["example_title"])}</h3><div class="grid-2 mt-2">{cols}</div>'

    if t == "gateway_exchange":
        return (
            f'<div class="card"><h3>{esc(mod["example_title"])}</h3>'
            f'<div class="workflow-row mt-1">'
            f'<div class="workflow-step"><div class="workflow-step__num">Sender</div><div class="workflow-step__title">{esc(d["sender"])}</div><p class="text-sm mt-1">{esc(d["sent_at"])}</p></div>'
            f'<div class="workflow-step"><div class="workflow-step__num">Encrypted Payload</div><div class="workflow-step__title">{esc(d["message_id"])}</div><p class="text-sm mt-1">{esc(d["payload"])}</p></div>'
            f'<div class="workflow-step"><div class="workflow-step__num">Recipient</div><div class="workflow-step__title">{esc(d["recipient"])}</div></div>'
            f'<div class="workflow-step"><span class="badge badge--ok">ACK Received</span><div class="workflow-step__title mt-1">{esc(d["ack_code"])}</div><p class="text-sm mt-1">{esc(d["ack_at"])}</p></div>'
            f'</div></div>'
        )

    if t == "portal_followup":
        return (
            f'<div class="card"><h3>{esc(mod["example_title"])}</h3>'
            f'<div class="grid-2 mt-1">'
            f'<div class="mono-box"><strong>Synthetic Follow-up Form ({esc(d["case_ref"])})</strong><br>Requested item: {esc(d["requested_item"])}</div>'
            f'<div class="mono-box"><strong>Reporter Response</strong><br>{esc(d["reporter_response"])}</div>'
            f'</div>'
            f'<div class="alert alert--ok mt-1"><strong>Return to Case Review:</strong> {esc(d["return_status"])}</div></div>'
        )

    if t == "reports_compare":
        agg = d["aggregate"]
        adh = d["adhoc"]
        rows = "".join(f'<tr><td>{esc(r[0])}</td><td><strong>{esc(r[1])}</strong></td><td>{esc(r[2])}</td></tr>' for r in agg["rows"])
        return (
            f'<div class="card"><h3>{esc(mod["example_title"])}</h3>'
            f'<div class="filter-bar mt-1" style="margin-bottom:12px">'
            f'<button type="button" class="chip" data-report-mode="aggregate" aria-pressed="true">Aggregate Periodic Report</button>'
            f'<button type="button" class="chip" data-report-mode="adhoc" aria-pressed="false">Ad Hoc One-Off Query</button>'
            f'</div>'
            f'<div data-report-panel="aggregate">'
            f'<p class="text-sm"><strong>{esc(agg["title"])}</strong> · {esc(agg["scope"])}</p>'
            f'<div class="table-wrap mt-1"><table class="data-table"><thead><tr><th>Event Category</th><th>Current Period</th><th>Prior Period</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="text-sm mt-1">{esc(agg["note"])}</p></div>'
            f'<div data-report-panel="adhoc" hidden>'
            f'<p class="text-sm"><strong>{esc(adh["title"])}</strong></p>'
            f'<div class="mono-box mt-1"><code>{esc(adh["query"])}</code></div>'
            f'<div class="alert alert--ok mt-2"><strong>Query Result:</strong> {esc(adh["result"])}<br>{esc(adh["action"])}</div></div></div>'
        )

    if t == "central_oversight":
        return (
            f'<div class="card"><h3>{esc(mod["example_title"])}</h3>'
            f'<div class="grid-3 mt-1">'
            f'<div class="mono-box"><span class="metric-unit">Pending Workload</span><br><strong style="font-size:1.25rem;color:var(--navy)">{esc(d["pending_total"])}</strong></div>'
            f'<div class="mono-box"><span class="metric-unit">SLA Status</span><br><strong style="font-size:1.25rem;color:var(--ok)">{esc(d["on_track"])}</strong></div>'
            f'<div class="mono-box"><span class="metric-unit">Assigned Owner</span><br><strong>{esc(d["owner"])}</strong></div>'
            f'</div>'
            f'<div class="alert alert--warn mt-1"><strong>{esc(d["attention_task"])}</strong><br>Root-cause note: {esc(d["rca"])}</div></div>'
        )

    if t == "quality_trace":
        return (
            f'<div class="card"><h3>{esc(mod["example_title"])}</h3>'
            f'<div class="workflow-row mt-1">'
            f'<div class="workflow-step"><div class="workflow-step__num">1. Initial Finding</div><div class="workflow-step__title">{esc(d["issue_id"])}</div><p class="text-sm mt-1">{esc(d["finding"])}</p></div>'
            f'<div class="workflow-step"><div class="workflow-step__num">2. Responsible Role</div><div class="workflow-step__title">{esc(d["role"])}</div></div>'
            f'<div class="workflow-step"><span class="badge badge--ok">{esc(d["status"])}</span><div class="workflow-step__title mt-1">3. Resolution</div><p class="text-sm mt-1">{esc(d["resolution"])}</p></div>'
            f'</div></div>'
        )

    if t == "publisher_lineage":
        return (
            f'<div class="card"><h3>{esc(mod["example_title"])}</h3>'
            f'<div class="workflow-row mt-1">'
            f'<div class="workflow-step"><div class="workflow-step__num">Input Table</div><div class="workflow-step__title">{esc(d["input_table"])}</div></div>'
            f'<div class="workflow-step"><div class="workflow-step__num">Bound Section</div><div class="workflow-step__title">{esc(d["report_section"])}</div></div>'
            f'<div class="workflow-step"><div class="workflow-step__num">Final Output</div><div class="workflow-step__title">{esc(d["final_output"])}</div></div>'
            f'</div></div>'
        )

    if t == "agreement_card":
        return (
            f'<div class="card"><h3>{esc(mod["example_title"])}</h3>'
            f'<div class="table-wrap mt-1"><table class="data-table"><thead><tr><th>Parties</th><th>Obligation</th><th>Due Date</th><th>Responsible Role</th><th>Status</th></tr></thead>'
            f'<tbody><tr><td>{esc(d["parties"])}</td><td>{esc(d["obligation"])}</td><td><strong>{esc(d["due_date"])}</strong></td><td>{esc(d["responsible_role"])}</td><td><span class="badge badge--navy">{esc(d["status"])}</span></td></tr></tbody></table></div></div>'
        )

    if t == "signal_alert":
        return (
            f'<div class="card"><h3>{esc(mod["example_title"])}</h3>'
            f'<div class="workflow-row mt-1">'
            f'<div class="workflow-step"><span class="badge badge--orange">{esc(d["alert_id"])}</span><div class="workflow-step__title mt-1">{esc(d["drug_event"])}</div><p class="text-sm mt-1">{esc(d["metrics"])}</p></div>'
            f'<div class="workflow-step"><div class="workflow-step__num">Assessment</div><p class="text-sm mt-1">{esc(d["assessment"])}</p></div>'
            f'<div class="workflow-step"><span class="badge badge--ok">Disposition Recorded</span><div class="workflow-step__title mt-1">{esc(d["disposition"])}</div><p class="text-sm mt-1">Reviewer: {esc(d["reviewer"])}</p></div>'
            f'</div></div>'
        )

    if t == "risk_mitigation":
        return (
            f'<div class="card"><h3>{esc(mod["example_title"])}</h3>'
            f'<div class="grid-3 mt-1">'
            f'<div class="mono-box"><strong>Identified Risk</strong><br>{esc(d["risk"])}</div>'
            f'<div class="mono-box"><strong>Mitigation Action</strong><br>{esc(d["mitigation"])}</div>'
            f'<div class="mono-box"><strong>Follow-up Measure</strong><br>{esc(d["measure"])}</div>'
            f'</div><p class="text-sm mt-1">Owner: {esc(d["owner"])}</p></div>'
        )

    if t == "analytics_chart":
        # Clean accessible SVG chart matching the exact text summary numbers (MOD-12)
        bars = d["bars"]
        svg_bars = []
        for i, b in enumerate(bars):
            x = 70 + i * 115
            ha = b["group_a"] * 5
            hb = b["group_b"] * 5
            svg_bars.append(
                f'<rect x="{x}" y="{145 - ha}" width="32" height="{ha}" rx="4" fill="#F26522"/>'
                f'<text x="{x+16}" y="{140 - ha}" text-anchor="middle" font-size="11" font-weight="700" fill="#172E48">{b["group_a"]}</text>'
                f'<rect x="{x+38}" y="{145 - hb}" width="32" height="{hb}" rx="4" fill="#172E48"/>'
                f'<text x="{x+54}" y="{140 - hb}" text-anchor="middle" font-size="11" font-weight="700" fill="#172E48">{b["group_b"]}</text>'
                f'<text x="{x+35}" y="168" text-anchor="middle" font-size="11" fill="#47586B">{esc(b["label"])}</text>'
            )
        svg = (
            '<svg viewBox="0 0 540 190" role="img" aria-label="Synthetic comparative chart: Cohort A dropped from 18 to 11 while Comparator B went from 22 to 19 across Q1 to Q4 2026" style="width:100%;max-width:640px">'
            '<line x1="50" y1="145" x2="520" y2="145" stroke="#c5d0dc" stroke-width="1.5"/>'
            + "".join(svg_bars) +
            '<rect x="70" y="10" width="12" height="12" rx="2" fill="#F26522"/><text x="88" y="20" font-size="11" fill="#172E48">Cohort A (rate / 1,000)</text>'
            '<rect x="240" y="10" width="12" height="12" rx="2" fill="#172E48"/><text x="258" y="20" font-size="11" fill="#172E48">Comparator B (rate / 1,000)</text>'
            '</svg>'
        )
        return (
            f'<div class="card"><h3>{esc(mod["example_title"])}</h3>'
            f'<p class="text-sm"><strong>Population:</strong> {esc(d["population"])} · <strong>Period:</strong> {esc(d["period"])}</p>'
            f'<div class="mt-2">{svg}</div>'
            f'<div class="alert mt-2"><strong>Matching Summary:</strong> {esc(d["summary"])}</div></div>'
        )

    if t == "clinical_review":
        return (
            f'<div class="card"><h3>{esc(mod["example_title"])}</h3>'
            f'<div class="grid-2 mt-1">'
            f'<div class="mono-box"><strong>Study:</strong> {esc(d["trial"])}<br><strong>Study Group:</strong> {esc(d["study_group"])}<br><strong>Event:</strong> {esc(d["event"])}</div>'
            f'<div class="mono-box"><strong>Review Question:</strong> {esc(d["review_question"])}<br><strong>Status:</strong> {esc(d["status"])}</div>'
            f'</div></div>'
        )

    if t == "datahub_diagram":
        return (
            f'<div class="arch-diagram"><h3>{esc(mod["example_title"])}</h3>'
            f'<p class="text-sm mt-1">PV DataHub serves as the single shared foundation feeding reporting and signal workflows identically.</p>'
            f'<div class="grid-3 mt-3" style="align-items:center">'
            f'<div class="arch-layer"><strong>Data Sources</strong><p class="text-sm mt-1">{esc(d["sources"][0])}</p><p class="text-sm mt-1">{esc(d["sources"][1])}</p></div>'
            f'<div class="arch-layer arch-layer--data"><span class="badge badge--navy">Shared Foundation</span><h4 class="mt-1">{esc(d["foundation"])}</h4><p class="text-sm mt-1">Harmonized model · Reproducible snapshots</p></div>'
            f'<div class="arch-layer"><strong>Downstream Targets</strong><p class="text-sm mt-1"><a href="/platform/pv-reports/"><strong>{esc(d["targets"][0])}</strong></a></p><p class="text-sm mt-1"><a href="/platform/pv-signal/"><strong>{esc(d["targets"][1])}</strong></a></p></div>'
            f'</div></div>'
        )

    return ""


def render_storyboard_player(film_id, poster_src, poster_alt, duration_sec, cues, transcript, title):
    cues_json = esc(json.dumps(cues, ensure_ascii=False))
    return f'''<div data-storyboard-player data-film-id="{esc(film_id)}" data-duration="{duration_sec}" data-cues="{cues_json}">
  <div class="film-stage">
    <img src="{esc(poster_src)}" alt="{esc(poster_alt)}" width="960" height="540" loading="lazy">
    <div class="film-caption" data-player-caption>{esc(cues[0]["text"])}</div>
  </div>
  <div class="player-controls">
    <button type="button" class="btn btn--primary btn--sm" data-player-toggle data-play-label="Play" data-pause-label="Pause">Play</button>
    <input type="range" class="player-progress" min="0" max="100" value="0" aria-label="Playback progress for {esc(title)}" data-player-range>
    <span class="text-sm text-muted" data-player-time>0:00 / {duration_sec//60}:{str(duration_sec%60).zfill(2)}</span>
    <button type="button" class="btn btn--outline btn--sm" data-player-captions aria-pressed="true">Captions</button>
  </div>
  <details class="accordion mt-2">
    <summary>Read full transcript</summary>
    <div class="accordion__body"><p>{esc(transcript)}</p></div>
  </details>
</div>'''
