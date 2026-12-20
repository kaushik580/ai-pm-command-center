import html
import streamlit as st

SVGS = {
    "layers": (
        "<svg width='20' height='20' viewBox='0 0 24 24' fill='none' "
        "stroke='currentColor' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'>"
        "<polygon points='12 2 2 7 12 12 22 7 12 2'/>"
        "<polyline points='2 17 12 22 22 17'/>"
        "<polyline points='2 12 12 17 22 12'/></svg>"
    ),
    "file": (
        "<svg width='20' height='20' viewBox='0 0 24 24' fill='none' "
        "stroke='currentColor' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'>"
        "<path d='M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z'/>"
        "<polyline points='14 2 14 8 20 8'/>"
        "<line x1='16' y1='13' x2='8' y2='13'/>"
        "<line x1='16' y1='17' x2='8' y2='17'/></svg>"
    ),
    "sliders": (
        "<svg width='20' height='20' viewBox='0 0 24 24' fill='none' "
        "stroke='currentColor' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'>"
        "<line x1='4' y1='21' x2='4' y2='14'/><line x1='4' y1='10' x2='4' y2='3'/>"
        "<line x1='12' y1='21' x2='12' y2='12'/><line x1='12' y1='8' x2='12' y2='3'/>"
        "<line x1='20' y1='21' x2='20' y2='16'/><line x1='20' y1='12' x2='20' y2='3'/>"
        "<line x1='1' y1='14' x2='7' y2='14'/><line x1='9' y1='8' x2='15' y2='8'/>"
        "<line x1='17' y1='16' x2='23' y2='16'/></svg>"
    ),
    "quote": (
        "<svg width='15' height='15' viewBox='0 0 24 24' fill='none' "
        "stroke='currentColor' stroke-width='1.7' stroke-linecap='round' stroke-linejoin='round'>"
        "<path d='M3 21c3 0 7-1 7-8V5c0-1.25-.756-2.017-2-2H4c-1.25 0-2 .75-2 1.972V11c0 1.25.75 2 2 2 1 0 1 0 1 1v1c0 1-1 2-2 2s-1 .008-1 1.031V20c0 1 0 1 1 1z'/>"
        "<path d='M15 21c3 0 7-1 7-8V5c0-1.25-.757-2.017-2-2h-4c-1.25 0-2 .75-2 1.972V11c0 1.25.75 2 2 2h.75c0 2.25.25 4-2.75 4v3c0 1 0 1 1 1z'/></svg>"
    ),
    "check": (
        "<svg width='13' height='13' viewBox='0 0 24 24' fill='none' "
        "stroke='currentColor' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'>"
        "<polyline points='20 6 9 17 4 12'/></svg>"
    ),
}


def apply_modern_saas_theme():
    """Applies Impeccable Operate-mode tokens, IBM Plex typography, and browser surface rules."""
    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;600&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap');

    :root {
      --bg-canvas: #F6F8F8;
      --bg-canvas: oklch(98.2% 0.004 195);
      --bg-surface: #FFFFFF;
      --bg-subtle: #EDF2F2;
      --bg-subtle: oklch(95.8% 0.007 195);
      --border-subtle: #DCE4E4;
      --border-subtle: oklch(90.5% 0.009 195);
      --border-strong: #BCCACA;
      --border-strong: oklch(83% 0.014 195);
      --ink-primary: #101A1C;
      --ink-primary: oklch(20% 0.018 205);
      --ink-secondary: #3A4B4E;
      --ink-secondary: oklch(40% 0.02 205);
      --ink-muted: #536568;
      --ink-muted: oklch(49% 0.018 205);
      --brand: #0D6966;
      --brand: oklch(47% 0.085 190);
      --brand-hover: #09524F;
      --brand-hover: oklch(39% 0.075 190);
      --brand-soft: #E8F6F5;
      --brand-soft: oklch(95.5% 0.022 188);
      --brand-border: #A8DDD9;
      --brand-border: oklch(86% 0.048 188);
      --ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1);
    }

    ::selection {
      background-color: #C7ECE9;
      color: #083735;
    }

    ::-webkit-scrollbar {
      width: 8px;
      height: 8px;
    }

    ::-webkit-scrollbar-track {
      background: var(--bg-canvas);
    }

    ::-webkit-scrollbar-thumb {
      background: var(--border-strong);
      border-radius: 999px;
    }

    html, body, .stApp, [data-testid='stAppViewContainer'] {
      background-color: var(--bg-canvas) !important;
      color: var(--ink-primary) !important;
      font-family: 'IBM Plex Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
      scrollbar-color: var(--border-strong) var(--bg-canvas);
    }

    a {
      color: var(--brand) !important;
      text-underline-offset: 3px;
      text-decoration-thickness: 1px;
    }

    [data-testid='stHeader'] {
      background: transparent !important;
    }

    [data-testid='stDecoration'], .stDeployButton {
      display: none !important;
    }

    .block-container {
      max-width: 1240px !important;
      padding-top: 1.5rem !important;
      padding-bottom: 3rem !important;
    }

    [data-testid='stSidebar'], [data-testid='stSidebar'] > div {
      background-color: var(--bg-surface) !important;
      border-right: 1px solid var(--border-subtle) !important;
    }

    h1, h2, h3, h4 {
      color: var(--ink-primary) !important;
      letter-spacing: -0.025em !important;
      text-wrap: balance;
    }

    [data-testid='stMarkdownContainer'] h2,
    [data-testid='stMarkdownContainer'] h3 {
      margin-top: 1.5rem !important;
      margin-bottom: 0.5rem !important;
    }

    [data-testid='stWidgetLabel'] p,
    [data-testid='stMarkdownContainer'] p,
    [data-testid='stMarkdownContainer'] li {
      color: var(--ink-primary) !important;
    }

    [data-testid='stCaptionContainer'] p {
      color: var(--ink-secondary) !important;
    }

    .prd-prose p, .prd-prose li {
      max-width: 68ch;
      line-height: 1.65;
    }

    [data-baseweb='input'] > div,
    [data-baseweb='base-input'],
    [data-baseweb='textarea'],
    [data-baseweb='select'] > div {
      background-color: #FFFFFF !important;
      border: 1px solid var(--border-strong) !important;
      border-radius: 8px !important;
      color: var(--ink-primary) !important;
      box-shadow: none !important;
    }

    input, textarea {
      color: var(--ink-primary) !important;
      -webkit-text-fill-color: var(--ink-primary) !important;
      caret-color: var(--brand) !important;
      font-family: 'IBM Plex Sans', sans-serif !important;
      font-size: 0.92rem !important;
    }

    input::placeholder, textarea::placeholder {
      color: var(--ink-muted) !important;
      opacity: 1 !important;
    }

    [data-baseweb='popover'],
    [data-baseweb='menu'],
    [role='listbox'],
    [role='option'] {
      background-color: #FFFFFF !important;
      color: var(--ink-primary) !important;
    }

    /* Single elevation rule: 1px border, 14px radius, zero shadow */
    [data-testid='stVerticalBlockBorderWrapper'] {
      background-color: var(--bg-surface) !important;
      border: 1px solid var(--border-subtle) !important;
      border-radius: 14px !important;
      padding: 20px !important;
      box-shadow: none !important;
    }

    [data-testid='stSidebar'] [role='radiogroup'] {
      gap: 4px !important;
    }

    [data-testid='stSidebar'] [role='radiogroup'] label {
      background: transparent !important;
      border: 1px solid transparent !important;
      border-radius: 8px !important;
      padding: 8px 12px !important;
      width: 100% !important;
    }

    [data-testid='stSidebar'] [role='radiogroup'] label:hover {
      background: var(--bg-subtle) !important;
    }

    [data-testid='stSidebar'] [role='radiogroup'] label:has(input:checked) {
      background: var(--brand-soft) !important;
      border-color: var(--brand-border) !important;
    }

    .stButton > button, .stDownloadButton > button {
      white-space: nowrap !important;
      border-radius: 8px !important;
      font-weight: 600 !important;
      font-size: 0.88rem !important;
      padding: 0.5rem 1rem !important;
      border: 1px solid var(--border-strong) !important;
      background-color: #FFFFFF !important;
      color: var(--ink-primary) !important;
      box-shadow: none !important;
    }

    .stButton > button[kind='primary'],
    [data-testid='stBaseButton-primary'] {
      background-color: var(--brand) !important;
      border-color: var(--brand) !important;
      color: #FFFFFF !important;
    }

    .stButton > button[kind='primary'] p,
    [data-testid='stBaseButton-primary'] p {
      color: #FFFFFF !important;
    }

    .stButton > button[kind='primary']:hover,
    [data-testid='stBaseButton-primary']:hover {
      background-color: var(--brand-hover) !important;
      border-color: var(--brand-hover) !important;
    }

    .stButton > button:focus-visible,
    .stDownloadButton > button:focus-visible,
    input:focus-visible,
    textarea:focus-visible {
      outline: 2px solid var(--brand) !important;
      outline-offset: 2px !important;
    }

    .mono-num, table, td, th, code {
      font-family: 'IBM Plex Mono', monospace !important;
      font-variant-numeric: tabular-nums slashed-zero !important;
    }

    /* Header without banned eyebrow/kicker */
    .page-hdr {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: flex-start;
      gap: 16px;
      padding-bottom: 16px;
      margin-bottom: 24px;
      border-bottom: 1px solid var(--border-subtle);
    }

    .page-title {
      font-size: 1.5rem;
      font-weight: 700;
      color: var(--ink-primary);
      margin: 0;
      line-height: 1.2;
    }

    .page-desc {
      font-size: 0.92rem;
      color: var(--ink-secondary);
      margin-top: 6px;
      max-width: 66ch;
    }

    .status-pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 5px 12px;
      border-radius: 999px;
      font-size: 0.78rem;
      font-weight: 600;
      white-space: nowrap;
    }

    .pill-ready {
      background: #E3F6EC;
      border: 1px solid #B4E6CC;
      color: #115E38;
    }

    .pill-missing {
      background: #FEF1DC;
      border: 1px solid #F8D89C;
      color: #7C4308;
    }

    /* Unified Summary Ledger Strip (replaces 4 separate hero-metric cards) */
    .ledger-strip {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(155px, 1fr));
      background: var(--bg-surface);
      border: 1px solid var(--border-subtle);
      border-radius: 14px;
      margin-bottom: 20px;
      overflow: hidden;
      animation: panelReveal 0.26s var(--ease-out-expo) both;
    }

    .ledger-cell {
      padding: 14px 18px;
      border-right: 1px solid var(--border-subtle);
    }

    .ledger-cell:last-child {
      border-right: none;
    }

    .ledger-lbl {
      font-size: 0.76rem;
      font-weight: 600;
      color: var(--ink-muted);
      margin-bottom: 4px;
    }

    .ledger-val {
      font-family: 'IBM Plex Mono', monospace;
      font-size: 1.35rem;
      font-weight: 600;
      color: var(--ink-primary);
      font-variant-numeric: tabular-nums slashed-zero;
      line-height: 1.2;
    }

    .ledger-sub {
      font-size: 0.78rem;
      color: var(--ink-secondary);
      margin-top: 4px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    /* Single-elevation work panels (zero nested cards, zero one-sided border bars) */
    .work-panel {
      background: var(--bg-surface);
      border: 1px solid var(--border-subtle);
      border-radius: 14px;
      padding: 18px 20px;
      margin-bottom: 12px;
      animation: panelReveal 0.26s var(--ease-out-expo) both;
    }

    .panel-top {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      margin-bottom: 10px;
    }

    .panel-title-grp {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .rank-num {
      font-family: 'IBM Plex Mono', monospace;
      font-size: 0.8rem;
      font-weight: 600;
      color: var(--ink-muted);
      font-variant-numeric: tabular-nums slashed-zero;
    }

    .panel-title {
      font-size: 1rem;
      font-weight: 600;
      color: var(--ink-primary);
    }

    .pill {
      font-size: 0.73rem;
      font-weight: 600;
      padding: 2px 10px;
      border-radius: 999px;
      white-space: nowrap;
    }

    .pill-p0, .pill-fail {
      background: #FCE8EA;
      border: 1px solid #F5C2C7;
      color: #8C1D28;
    }

    .pill-p1, .pill-edge {
      background: #FEF1DC;
      border: 1px solid #F8D89C;
      color: #7C4308;
    }

    .pill-p2 {
      background: #EDF2F2;
      border: 1px solid #D3DCDD;
      color: #2C3B3E;
    }

    .pill-pass {
      background: #E3F6EC;
      border: 1px solid #B4E6CC;
      color: #115E38;
    }

    .score-readout {
      font-family: 'IBM Plex Mono', monospace;
      font-size: 0.86rem;
      font-weight: 600;
      color: var(--brand);
      font-variant-numeric: tabular-nums slashed-zero;
    }

    .meter-track {
      width: 100%;
      height: 4px;
      background: var(--bg-subtle);
      border-radius: 999px;
      overflow: hidden;
      margin: 8px 0 14px 0;
    }

    .meter-fill {
      height: 100%;
      background: var(--brand);
      border-radius: 999px;
    }

    .inline-metrics {
      display: flex;
      flex-wrap: wrap;
      gap: 24px;
      padding: 10px 0;
      border-top: 1px solid var(--bg-subtle);
      border-bottom: 1px solid var(--bg-subtle);
      margin-bottom: 12px;
    }

    .metric-pair {
      font-size: 0.8rem;
      color: var(--ink-secondary);
    }

    .metric-pair strong {
      font-family: 'IBM Plex Mono', monospace;
      color: var(--ink-primary);
      font-weight: 600;
      margin-left: 4px;
      font-variant-numeric: tabular-nums slashed-zero;
    }

    .quote-row {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      color: var(--ink-secondary);
      font-size: 0.88rem;
      line-height: 1.55;
      max-width: 72ch;
    }

    .quote-icon {
      color: var(--ink-muted);
      flex-shrink: 0;
      margin-top: 2px;
    }

    .note-row {
      font-size: 0.78rem;
      color: var(--ink-muted);
      margin-top: 8px;
    }

    .empty-state {
      background: var(--bg-surface);
      border: 1px solid var(--border-subtle);
      border-radius: 14px;
      padding: 48px 28px;
      text-align: center;
    }

    .empty-svg {
      width: 40px;
      height: 40px;
      border-radius: 10px;
      background: var(--brand-soft);
      border: 1px solid var(--brand-border);
      color: var(--brand);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      margin-bottom: 14px;
    }

    .empty-heading {
      font-size: 1.02rem;
      font-weight: 600;
      color: var(--ink-primary);
      margin-bottom: 6px;
    }

    .empty-copy {
      font-size: 0.88rem;
      color: var(--ink-secondary);
      max-width: 46ch;
      margin: 0 auto;
      line-height: 1.55;
    }

    @keyframes panelReveal {
      from { opacity: 0; transform: translateY(4px); }
      to { opacity: 1; transform: translateY(0); }
    }

    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after {
        animation: none !important;
        transition: none !important;
      }
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)


def render_page_header(*args):
    """Renders a clean Operate header with no banned eyebrow/kicker above h1."""
    if len(args) == 4:
        _, title, subtitle, active_providers = args
    else:
        title, subtitle, active_providers = args

    esc_title = html.escape(str(title))
    esc_sub = html.escape(str(subtitle))
    if active_providers:
        joined = html.escape(", ".join(active_providers))
        pill = (
            f"<div class='status-pill pill-ready'>"
            f"{SVGS['check']} <span>Failover active: {joined}</span></div>"
        )
    else:
        pill = "<div class='status-pill pill-missing'>API key required</div>"

    block = (
        f"<div class='page-hdr'>"
        f"<div><h1 class='page-title'>{esc_title}</h1>"
        f"<div class='page-desc'>{esc_sub}</div></div>"
        f"<div>{pill}</div>"
        f"</div>"
    )
    st.markdown(block, unsafe_allow_html=True)


def render_kpi_grid(cards: list):
    """Renders a single unified Summary Ledger Strip instead of 4 separate hero boxes."""
    cells = []
    for c in cards:
        lbl = html.escape(str(c.get("label", "")))
        val = html.escape(str(c.get("value", "")))
        sub = html.escape(str(c.get("sub", "")))
        cells.append(
            f"<div class='ledger-cell'>"
            f"<div class='ledger-lbl'>{lbl}</div>"
            f"<div class='ledger-val'>{val}</div>"
            f"<div class='ledger-sub'>{sub}</div>"
            f"</div>"
        )
    st.markdown(f"<div class='ledger-strip'>{''.join(cells)}</div>", unsafe_allow_html=True)


def render_empty_state(icon_key: str, title: str, subtitle: str):
    svg = SVGS.get(icon_key, SVGS["layers"])
    esc_t = html.escape(title)
    esc_s = html.escape(subtitle)
    block = (
        f"<div class='empty-state'>"
        f"<div class='empty-svg'>{svg}</div>"
        f"<div class='empty-heading'>{esc_t}</div>"
        f"<div class='empty-copy'>{esc_s}</div>"
        f"</div>"
    )
    st.markdown(block, unsafe_allow_html=True)


def render_rice_card(rank: int, row: dict, max_score: float):
    score = float(row.get("RICE Score", 0))
    pct = min(max(int((score / max(max_score, 0.1)) * 100), 6), 100)
    if rank == 1 or score >= 12:
        p_cls, p_txt = "pill-p0", "P0 · Immediate"
    elif rank <= 3 or score >= 5:
        p_cls, p_txt = "pill-p1", "P1 · Next Sprint"
    else:
        p_cls, p_txt = "pill-p2", "P2 · Backlog"

    theme = html.escape(str(row.get("Theme", "Untitled")))
    quote = html.escape(str(row.get("Customer Quote Evidence", "")))
    note = html.escape(str(row.get("Hygiene / Sarcasm Note", "")))
    reach = html.escape(str(row.get("Reach (1-10)", "-")))
    impact = html.escape(str(row.get("Impact (0.25-3x)", "-")))
    conf = html.escape(str(row.get("Confidence %", "-")))
    effort = html.escape(str(row.get("Effort (wks)", "-")))

    note_html = f"<div class='note-row'>Triage note: {note}</div>" if note else ""

    panel = (
        f"<div class='work-panel'>"
        f"<div class='panel-top'>"
        f"<div class='panel-title-grp'>"
        f"<span class='rank-num'>#{rank}</span>"
        f"<span class='panel-title'>{theme}</span>"
        f"<span class='pill {p_cls}'>{p_txt}</span>"
        f"</div>"
        f"<span class='score-readout'>RICE {score:.2f}</span>"
        f"</div>"
        f"<div class='meter-track'><div class='meter-fill' style='width:{pct}%;'></div></div>"
        f"<div class='inline-metrics'>"
        f"<span class='metric-pair'>Reach<strong>{reach}/10</strong></span>"
        f"<span class='metric-pair'>Impact<strong>{impact}x</strong></span>"
        f"<span class='metric-pair'>Confidence<strong>{conf}%</strong></span>"
        f"<span class='metric-pair'>Effort<strong>{effort}w</strong></span>"
        f"</div>"
        f"<div class='quote-row'>"
        f"<span class='quote-icon'>{SVGS['quote']}</span>"
        f"<span>{quote}</span>"
        f"</div>"
        f"{note_html}"
        f"</div>"
    )
    st.markdown(panel, unsafe_allow_html=True)


def render_eval_case_card(case: dict):
    cid = html.escape(str(case.get("id", "TC")))
    cat_raw = str(case.get("category", "happy_path")).lower()
    if "adversar" in cat_raw:
        b_cls, b_lbl = "pill-fail", "Adversarial"
    elif "edge" in cat_raw:
        b_cls, b_lbl = "pill-edge", "Edge Case"
    else:
        b_cls, b_lbl = "pill-pass", "Happy Path"

    inp = html.escape(str(case.get("input_prompt", "")))
    exp = html.escape(str(case.get("expected_behavior", "")))
    gate_raw = case.get("ship_gate_rule", case.get("pass_fail_criteria", ""))
    gate = html.escape(str(gate_raw))

    panel = (
        f"<div class='work-panel'>"
        f"<div class='panel-top'>"
        f"<div class='panel-title-grp'><span class='rank-num'>{cid}</span>"
        f"<span class='pill {b_cls}'>{b_lbl}</span></div>"
        f"</div>"
        f"<div style='font-size:0.9rem; margin-bottom:6px; max-width:72ch;'>"
        f"<strong>Input:</strong> {inp}</div>"
        f"<div style='font-size:0.86rem; color:#3A4B4E; margin-bottom:6px; max-width:72ch;'>"
        f"<strong>Expected:</strong> {exp}</div>"
        f"<div class='note-row'>Ship gate: {gate}</div>"
        f"</div>"
    )
    st.markdown(panel, unsafe_allow_html=True)


def render_regression_row(idx: int, row: dict):
    b_pass = bool(row.get("B Pass"))
    a_pass = bool(row.get("A Pass"))
    b_cls, b_txt = ("pill-pass", "Candidate: Pass") if b_pass else ("pill-fail", "Candidate: Fail")
    a_cls, a_txt = ("pill-pass", "Baseline: Pass") if a_pass else ("pill-fail", "Baseline: Fail")

    ticket = html.escape(str(row.get("Ticket Input", "")))
    expected = html.escape(str(row.get("Expected", "")))
    out_a = html.escape(str(row.get("Prompt A", "")))
    out_b = html.escape(str(row.get("Prompt B", "")))
    ms_b = html.escape(str(row.get("B (ms)", "")))

    panel = (
        f"<div class='work-panel' style='padding:14px 18px; margin-bottom:8px;'>"
        f"<div class='panel-top' style='margin-bottom:6px;'>"
        f"<div class='panel-title-grp'><span class='rank-num'>#{idx}</span>"
        f"<span class='panel-title' style='font-size:0.92rem;'>{ticket}</span></div>"
        f"<div class='panel-title-grp'>"
        f"<span class='pill {a_cls}'>{a_txt}</span>"
        f"<span class='pill {b_cls}'>{b_txt}</span>"
        f"</div></div>"
        f"<div class='inline-metrics' style='border-bottom:none; margin-bottom:0; padding-bottom:0;'>"
        f"<span class='metric-pair'>Expected<strong>{expected}</strong></span>"
        f"<span class='metric-pair'>Baseline A<strong>{out_a}</strong></span>"
        f"<span class='metric-pair'>Candidate B<strong>{out_b} ({ms_b} ms)</strong></span>"
        f"</div></div>"
    )
    st.markdown(panel, unsafe_allow_html=True)

# --- END OF FILE ---
