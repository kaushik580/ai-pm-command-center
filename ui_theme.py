import html
import streamlit as st


def apply_modern_saas_theme():
    """Applies Shadcn UI / Tremor / TailAdmin design tokens and BaseWeb contrast locks."""
    css = (
        "<style>"
        "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap');"
        ":root {"
        "  --bg-canvas: #F8FAFC;"
        "  --bg-card: #FFFFFF;"
        "  --bg-muted: #F1F5F9;"
        "  --border-subtle: #E2E8F0;"
        "  --border-strong: #CBD5E1;"
        "  --ink-primary: #0F172A;"
        "  --ink-secondary: #475569;"
        "  --ink-muted: #64748B;"
        "  --brand: #0F766E;"
        "  --brand-hover: #115E59;"
        "  --brand-soft: #F0FDFA;"
        "  --brand-border: #99F6E4;"
        "}"
        "html, body, .stApp, [data-testid='stAppViewContainer'] {"
        "  background-color: var(--bg-canvas) !important;"
        "  color: var(--ink-primary) !important;"
        "  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;"
        "}"
        "[data-testid='stHeader'] {"
        "  background: transparent !important;"
        "}"
        "[data-testid='stDecoration'], .stDeployButton {"
        "  display: none !important;"
        "}"
        ".block-container {"
        "  max-width: 1280px !important;"
        "  padding-top: 1.5rem !important;"
        "  padding-bottom: 3rem !important;"
        "}"
        /* Sidebar (TailAdmin / Shadcn Admin clean left rail) */
        "[data-testid='stSidebar'], [data-testid='stSidebar'] > div {"
        "  background-color: var(--bg-card) !important;"
        "  border-right: 1px solid var(--border-subtle) !important;"
        "}"
        /* Lock readable ink colors even if browser is in OS Dark Mode */
        "h1, h2, h3, h4, [data-testid='stWidgetLabel'] p, [data-testid='stMarkdownContainer'] p, [data-testid='stMarkdownContainer'] li {"
        "  color: var(--ink-primary) !important;"
        "}"
        "[data-testid='stCaptionContainer'] p {"
        "  color: var(--ink-secondary) !important;"
        "}"
        /* Shadcn-style Inputs, Textareas & Selectboxes */
        "[data-baseweb='input'] > div, [data-baseweb='base-input'], [data-baseweb='textarea'], [data-baseweb='select'] > div {"
        "  background-color: #FFFFFF !important;"
        "  border: 1px solid var(--border-strong) !important;"
        "  border-radius: 8px !important;"
        "  color: var(--ink-primary) !important;"
        "}"
        "input, textarea {"
        "  color: var(--ink-primary) !important;"
        "  -webkit-text-fill-color: var(--ink-primary) !important;"
        "  font-size: 0.92rem !important;"
        "}"
        "[data-baseweb='popover'], [data-baseweb='menu'], [role='listbox'], [role='option'] {"
        "  background-color: #FFFFFF !important;"
        "  color: var(--ink-primary) !important;"
        "}"
        /* Shadcn Bordered Cards via st.container(border=True) */
        "[data-testid='stVerticalBlockBorderWrapper'] {"
        "  background-color: var(--bg-card) !important;"
        "  border: 1px solid var(--border-subtle) !important;"
        "  border-radius: 12px !important;"
        "  padding: 1.15rem !important;"
        "  box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04), 0 1px 2px rgba(15, 23, 42, 0.02) !important;"
        "}"
        /* Sidebar Radio Pills */
        "[data-testid='stSidebar'] [role='radiogroup'] {"
        "  gap: 6px !important;"
        "}"
        "[data-testid='stSidebar'] [role='radiogroup'] label {"
        "  background: transparent !important;"
        "  border: 1px solid transparent !important;"
        "  border-radius: 8px !important;"
        "  padding: 8px 10px !important;"
        "  width: 100% !important;"
        "  transition: background-color 0.15s ease !important;"
        "}"
        "[data-testid='stSidebar'] [role='radiogroup'] label:hover {"
        "  background: var(--bg-muted) !important;"
        "}"
        "[data-testid='stSidebar'] [role='radiogroup'] label:has(input:checked) {"
        "  background: var(--brand-soft) !important;"
        "  border-color: var(--brand-border) !important;"
        "}"
        /* Buttons & Focus States */
        ".stButton > button, .stDownloadButton > button {"
        "  white-space: nowrap !important;"
        "  border-radius: 8px !important;"
        "  font-weight: 600 !important;"
        "  font-size: 0.9rem !important;"
        "  padding: 0.5rem 1rem !important;"
        "  border: 1px solid var(--border-strong) !important;"
        "  background-color: #FFFFFF !important;"
        "  color: var(--ink-primary) !important;"
        "}"
        ".stButton > button[kind='primary'], [data-testid='stBaseButton-primary'] {"
        "  background-color: var(--brand) !important;"
        "  border-color: var(--brand) !important;"
        "  color: #FFFFFF !important;"
        "}"
        ".stButton > button[kind='primary'] p, [data-testid='stBaseButton-primary'] p {"
        "  color: #FFFFFF !important;"
        "}"
        ".stButton > button[kind='primary']:hover, [data-testid='stBaseButton-primary']:hover {"
        "  background-color: var(--brand-hover) !important;"
        "  border-color: var(--brand-hover) !important;"
        "}"
        ".stButton > button:focus-visible, .stDownloadButton > button:focus-visible, input:focus-visible, textarea:focus-visible {"
        "  outline: 2px solid var(--brand) !important;"
        "  outline-offset: 2px !important;"
        "}"
        /* Tabular Slashed-Zero Numerals */
        ".num, table, td, th, code {"
        "  font-variant-numeric: tabular-nums slashed-zero !important;"
        "}"
        /* Custom SaaS Components */
        ".page-hdr {"
        "  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-start;"
        "  gap: 12px; padding-bottom: 16px; margin-bottom: 20px; border-bottom: 1px solid var(--border-subtle);"
        "}"
        ".breadcrumb {"
        "  font-family: 'JetBrains Mono', monospace; font-size: 0.74rem; font-weight: 600;"
        "  color: var(--brand); text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 4px;"
        "}"
        ".page-title {"
        "  font-size: 1.55rem; font-weight: 700; color: var(--ink-primary); letter-spacing: -0.02em; margin: 0;"
        "}"
        ".page-desc {"
        "  font-size: 0.92rem; color: var(--ink-secondary); margin-top: 4px;"
        "}"
        ".pill-online {"
        "  display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; border-radius: 999px;"
        "  background: #ECFDF5; border: 1px solid #A7F3D0; color: #065F46; font-size: 0.78rem; font-weight: 600;"
        "}"
        ".pill-warn {"
        "  display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; border-radius: 999px;"
        "  background: #FEF3C7; border: 1px solid #FDE68A; color: #92400E; font-size: 0.78rem; font-weight: 600;"
        "}"
        /* Tremor KPI Grid */
        ".kpi-row {"
        "  display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr)); gap: 12px; margin-bottom: 18px;"
        "}"
        ".kpi-box {"
        "  background: #FFFFFF; border: 1px solid var(--border-subtle); border-radius: 10px; padding: 14px 16px;"
        "  box-shadow: 0 1px 2px rgba(15,23,42,0.03);"
        "}"
        ".kpi-lbl {"
        "  font-size: 0.75rem; font-weight: 600; color: var(--ink-muted); text-transform: uppercase; letter-spacing: 0.04em;"
        "}"
        ".kpi-val {"
        "  font-size: 1.5rem; font-weight: 700; color: var(--ink-primary); margin-top: 4px;"
        "  font-variant-numeric: tabular-nums slashed-zero;"
        "}"
        ".kpi-meta {"
        "  font-size: 0.78rem; color: var(--brand); font-weight: 500; margin-top: 4px;"
        "  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;"
        "}"
        /* Empty State Canvas */
        ".empty-box {"
        "  background: #FFFFFF; border: 1px dashed var(--border-strong); border-radius: 12px;"
        "  padding: 44px 28px; text-align: center; color: var(--ink-secondary);"
        "}"
        ".empty-icon {"
        "  width: 44px; height: 44px; border-radius: 10px; background: var(--brand-soft); color: var(--brand);"
        "  display: inline-flex; align-items: center; justify-content: center; font-size: 1.25rem; font-weight: 700; margin-bottom: 12px;"
        "}"
        ".empty-title { font-size: 1.05rem; font-weight: 600; color: var(--ink-primary); margin-bottom: 6px; }"
        ".empty-sub { font-size: 0.88rem; color: var(--ink-muted); max-width: 440px; margin: 0 auto; line-height: 1.5; }"
        /* RICE Roadmap Cards */
        ".rice-card {"
        "  background: #FFFFFF; border: 1px solid var(--border-subtle); border-radius: 12px;"
        "  padding: 16px 18px; margin-bottom: 12px; box-shadow: 0 1px 2px rgba(15,23,42,0.03);"
        "}"
        ".rice-top {"
        "  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 10px;"
        "}"
        ".rice-title-grp { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }"
        ".rank-chip {"
        "  font-family: 'JetBrains Mono', monospace; font-size: 0.75rem; font-weight: 700;"
        "  background: var(--bg-muted); color: var(--ink-primary); padding: 3px 8px; border-radius: 6px;"
        "}"
        ".rice-name { font-size: 1rem; font-weight: 700; color: var(--ink-primary); }"
        ".badge { font-size: 0.72rem; font-weight: 600; padding: 3px 8px; border-radius: 999px; white-space: nowrap; }"
        ".b-p0 { background: #FFE4E6; color: #BE123C; border: 1px solid #FECDD3; }"
        ".b-p1 { background: #FEF3C7; color: #B45309; border: 1px solid #FDE68A; }"
        ".b-p2 { background: #F1F5F9; color: #334155; border: 1px solid #E2E8F0; }"
        ".b-pass { background: #DCFCE7; color: #15803D; border: 1px solid #BBF7D0; }"
        ".b-fail { background: #FFE4E6; color: #BE123C; border: 1px solid #FECDD3; }"
        ".b-edge { background: #FEF3C7; color: #B45309; border: 1px solid #FDE68A; }"
        ".score-pill {"
        "  font-family: 'JetBrains Mono', monospace; font-size: 0.88rem; font-weight: 700;"
        "  background: var(--brand-soft); color: var(--brand); border: 1px solid var(--brand-border);"
        "  padding: 4px 10px; border-radius: 8px;"
        "}"
        ".bar-track { width: 100%; height: 6px; background: var(--bg-muted); border-radius: 999px; overflow: hidden; margin: 8px 0 12px 0; }"
        ".bar-fill { height: 100%; background: var(--brand); border-radius: 999px; }"
        ".meta-grid {"
        "  display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; background: var(--bg-canvas);"
        "  border: 1px solid var(--border-subtle); border-radius: 8px; padding: 8px 10px; margin-bottom: 10px; font-size: 0.8rem;"
        "}"
        ".meta-item span { display: block; font-size: 0.7rem; color: var(--ink-muted); text-transform: uppercase; }"
        ".meta-item strong { color: var(--ink-primary); font-variant-numeric: tabular-nums slashed-zero; }"
        ".quote-box {"
        "  border-left: 3px solid var(--brand); background: #F8FAFC; padding: 8px 12px;"
        "  font-size: 0.86rem; color: var(--ink-secondary); border-radius: 0 6px 6px 0; margin-top: 6px;"
        "}"
        ".hygiene-tag { font-size: 0.76rem; color: var(--ink-muted); margin-top: 6px; }"
        "</style>"
    )
    st.markdown(css, unsafe_allow_html=True)


def render_page_header(section: str, title: str, subtitle: str, active_providers: list[str]):
    esc_sec = html.escape(section)
    esc_title = html.escape(title)
    esc_sub = html.escape(subtitle)
    if active_providers:
        prov_label = f"● {len(active_providers)} Failover API(s) Ready: " + ", ".join(active_providers)
        pill = f"<div class='pill-online'>{html.escape(prov_label)}</div>"
    else:
        pill = "<div class='pill-warn'>⚠ No API Key Configured</div>"

    block = (
        f"<div class='page-hdr'>"
        f"<div><div class='breadcrumb'>{esc_sec}</div>"
        f"<h1 class='page-title'>{esc_title}</h1>"
        f"<div class='page-desc'>{esc_sub}</div></div>"
        f"<div>{pill}</div>"
        f"</div>"
    )
    st.markdown(block, unsafe_allow_html=True)


def render_kpi_grid(cards: list[dict]):
    boxes = []
    for c in cards:
        lbl = html.escape(str(c.get("label", "")))
        val = html.escape(str(c.get("value", "")))
        sub = html.escape(str(c.get("sub", "")))
        boxes.append(
            f"<div class='kpi-box'>"
            f"<div class='kpi-lbl'>{lbl}</div>"
            f"<div class='kpi-val'>{val}</div>"
            f"<div class='kpi-meta'>{sub}</div>"
            f"</div>"
        )
    st.markdown(f"<div class='kpi-row'>{''.join(boxes)}</div>", unsafe_allow_html=True)


def render_empty_state(icon: str, title: str, subtitle: str):
    block = (
        f"<div class='empty-box'>"
        f"<div class='empty-icon'>{html.escape(icon)}</div>"
        f"<div class='empty-title'>{html.escape(title)}</div>"
        f"<div class='empty-sub'>{html.escape(subtitle)}</div>"
        f"</div>"
    )
    st.markdown(block, unsafe_allow_html=True)


def render_rice_card(rank: int, row: dict, max_score: float):
    score = float(row.get("RICE Score", 0))
    pct = min(max(int((score / max(max_score, 0.1)) * 100), 6), 100)
    if rank == 1 or score >= 12:
        p_cls, p_txt = "b-p0", "P0 • Immediate"
    elif rank <= 3 or score >= 5:
        p_cls, p_txt = "b-p1", "P1 • Next Sprint"
    else:
        p_cls, p_txt = "b-p2", "P2 • Backlog"

    theme = html.escape(str(row.get("Theme", "Untitled")))
    quote = html.escape(str(row.get("Customer Quote Evidence", "")))
    note = html.escape(str(row.get("Hygiene / Sarcasm Note", "")))
    reach = html.escape(str(row.get("Reach (1-10)", "-")))
    impact = html.escape(str(row.get("Impact (0.25-3x)", "-")))
    conf = html.escape(str(row.get("Confidence %", "-")))
    effort = html.escape(str(row.get("Effort (wks)", "-")))

    note_html = f"<div class='hygiene-tag'>🛡️ <strong>Triage Note:</strong> {note}</div>" if note else ""

    card = (
        f"<div class='rice-card'>"
        f"<div class='rice-top'>"
        f"<div class='rice-title-grp'>"
        f"<span class='rank-chip'>#{rank}</span>"
        f"<span class='rice-name'>{theme}</span>"
        f"<span class='badge {p_cls}'>{p_txt}</span>"
        f"</div>"
        f"<span class='score-pill'>RICE {score:.2f}</span>"
        f"</div>"
        f"<div class='bar-track'><div class='bar-fill' style='width:{pct}%;'></div></div>"
        f"<div class='meta-grid'>"
        f"<div class='meta-item'><span>Reach</span><strong>{reach} / 10</strong></div>"
        f"<div class='meta-item'><span>Impact</span><strong>{impact}x</strong></div>"
        f"<div class='meta-item'><span>Confidence</span><strong>{conf}%</strong></div>"
        f"<div class='meta-item'><span>Effort</span><strong>{effort} wks</strong></div>"
        f"</div>"
        f"<div class='quote-box'>“{quote}”</div>"
        f"{note_html}"
        f"</div>"
    )
    st.markdown(card, unsafe_allow_html=True)


def render_eval_case_card(case: dict):
    cid = html.escape(str(case.get("id", "TC")))
    cat_raw = str(case.get("category", "happy_path")).lower()
    if "adversar" in cat_raw:
        b_cls, b_lbl = "b-fail", "ADVERSARIAL"
    elif "edge" in cat_raw:
        b_cls, b_lbl = "b-edge", "EDGE CASE"
    else:
        b_cls, b_lbl = "b-pass", "HAPPY PATH"

    inp = html.escape(str(case.get("input_prompt", "")))
    exp = html.escape(str(case.get("expected_behavior", "")))
    gate = html.escape(str(case.get("ship_gate_rule", case.get("pass_fail_criteria", ""))))

    card = (
        f"<div class='rice-card'>"
        f"<div class='rice-top'>"
        f"<div class='rice-title-grp'><span class='rank-chip'>{cid}</span>"
        f"<span class='badge {b_cls}'>{b_lbl}</span></div>"
        f"</div>"
        f"<div style='font-size:0.88rem; margin-bottom:6px;'><strong>Input Prompt:</strong> {inp}</div>"
        f"<div style='font-size:0.86rem; color:#475569; margin-bottom:6px;'><strong>Expected Behavior:</strong> {exp}</div>"
        f"<div class='hygiene-tag'>✅ <strong>Ship Gate:</strong> {gate}</div>"
        f"</div>"
    )
    st.markdown(card, unsafe_allow_html=True)


def render_regression_row(idx: int, row: dict):
    b_pass = bool(row.get("B Pass"))
    a_pass = bool(row.get("A Pass"))
    b_cls, b_txt = ("b-pass", "PASS") if b_pass else ("b-fail", "FAIL")
    a_cls, a_txt = ("b-pass", "A: PASS") if a_pass else ("b-fail", "A: FAIL")

    ticket = html.escape(str(row.get("Ticket Input", "")))
    expected = html.escape(str(row.get("Expected", "")))
    out_a = html.escape(str(row.get("Prompt A", "")))
    out_b = html.escape(str(row.get("Prompt B", "")))
    ms_b = html.escape(str(row.get("B (ms)", "")))

    card = (
        f"<div class='rice-card' style='padding:12px 16px; margin-bottom:8px;'>"
        f"<div class='rice-top' style='margin-bottom:6px;'>"
        f"<div class='rice-title-grp'><span class='rank-chip'>#{idx}</span>"
        f"<span style='font-size:0.9rem; font-weight:600; color:#0F172A;'>{ticket}</span></div>"
        f"<div class='rice-title-grp'>"
        f"<span class='badge {a_cls}'>{a_txt}</span>"
        f"<span class='badge {b_cls}'>Candidate B: {b_txt}</span>"
        f"</div></div>"
        f"<div style='font-size:0.82rem; color:#475569; display:flex; flex-wrap:wrap; gap:16px;'>"
        f"<span><strong>Expected:</strong> {expected}</span>"
        f"<span><strong>Baseline A:</strong> {out_a}</span>"
        f"<span><strong>Candidate B:</strong> {out_b} ({ms_b} ms)</span>"
        f"</div></div>"
    )
    st.markdown(card, unsafe_allow_html=True)
