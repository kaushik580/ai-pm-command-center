import html
import streamlit as st


def apply_modern_saas_theme():
    """Applies Shadcn UI / Tremor / TailAdmin light design tokens."""
    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap');

    :root {
      --bg-canvas: #F8FAFC;
      --bg-card: #FFFFFF;
      --bg-muted: #F1F5F9;
      --border-subtle: #E2E8F0;
      --border-strong: #CBD5E1;
      --ink-primary: #0F172A;
      --ink-secondary: #475569;
      --ink-muted: #64748B;
      --brand: #0F766E;
      --brand-hover: #115E59;
      --brand-soft: #F0FDFA;
      --brand-border: #99F6E4;
    }

    html, body, .stApp, [data-testid='stAppViewContainer'] {
      background-color: var(--bg-canvas) !important;
      color: var(--ink-primary) !important;
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }

    [data-testid='stHeader'] {
      background: transparent !important;
    }

    [data-testid='stDecoration'], .stDeployButton {
      display: none !important;
    }

    .block-container {
      max-width: 1280px !important;
      padding-top: 1.5rem !important;
      padding-bottom: 3rem !important;
    }

    [data-testid='stSidebar'], [data-testid='stSidebar'] > div {
      background-color: var(--bg-card) !important;
      border-right: 1px solid var(--border-subtle) !important;
    }

    h1, h2, h3, h4,
    [data-testid='stWidgetLabel'] p,
    [data-testid='stMarkdownContainer'] p,
    [data-testid='stMarkdownContainer'] li {
      color: var(--ink-primary) !important;
    }

    [data-testid='stCaptionContainer'] p {
      color: var(--ink-secondary) !important;
    }

    [data-baseweb='input'] > div,
    [data-baseweb='base-input'],
    [data-baseweb='textarea'],
    [data-baseweb='select'] > div {
      background-color: #FFFFFF !important;
      border: 1px solid var(--border-strong) !important;
      border-radius: 8px !important;
      color: var(--ink-primary) !important;
    }

    input, textarea {
      color: var(--ink-primary) !important;
      -webkit-text-fill-color: var(--ink-primary) !important;
      font-size: 0.92rem !important;
    }

    [data-baseweb='popover'],
    [data-baseweb='menu'],
    [role='listbox'],
    [role='option'] {
      background-color: #FFFFFF !important;
      color: var(--ink-primary) !important;
    }

    [data-testid='stVerticalBlockBorderWrapper'] {
      background-color: var(--bg-card) !important;
      border: 1px solid var(--border-subtle) !important;
      border-radius: 12px !important;
      padding: 1.15rem !important;
      box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04) !important;
    }

    [data-testid='stSidebar'] [role='radiogroup'] {
      gap: 6px !important;
    }

    [data-testid='stSidebar'] [role='radiogroup'] label {
      background: transparent !important;
      border: 1px solid transparent !important;
      border-radius: 8px !important;
      padding: 8px 10px !important;
      width: 100% !important;
    }

    [data-testid='stSidebar'] [role='radiogroup'] label:hover {
      background: var(--bg-muted) !important;
    }

    [data-testid='stSidebar'] [role='radiogroup'] label:has(input:checked) {
      background: var(--brand-soft) !important;
      border-color: var(--brand-border) !important;
    }

    .stButton > button, .stDownloadButton > button {
      white-space: nowrap !important;
      border-radius: 8px !important;
      font-weight: 600 !important;
      font-size: 0.9rem !important;
      padding: 0.5rem 1rem !important;
      border: 1px solid var(--border-strong) !important;
      background-color: #FFFFFF !important;
      color: var(--ink-primary) !important;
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

    .num, table, td, th, code {
      font-variant-numeric: tabular-nums slashed-zero !important;
    }

    .page-hdr {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: flex-start;
      gap: 12px;
      padding-bottom: 16px;
      margin-bottom: 20px;
      border-bottom: 1px solid var(--border-subtle);
    }

    .breadcrumb {
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.74rem;
      font-weight: 600;
      color: var(--brand);
      text-transform: uppercase;
      letter-spacing: 0.06em;
      margin-bottom: 4px;
    }

    .page-title {
      font-size: 1.55rem;
      font-weight: 700;
      color: var(--ink-primary);
      letter-spacing: -0.02em;
      margin: 0;
    }

    .page-desc {
      font-size: 0.92rem;
      color: var(--ink-secondary);
      margin-top: 4px;
    }

    .pill-online {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 12px;
      border-radius: 999px;
      background: #ECFDF5;
      border: 1px solid #A7F3D0;
      color: #065F46;
      font-size: 0.78rem;
      font-weight: 600;
    }

    .pill-warn {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 12px;
      border-radius: 999px;
      background: #FEF3C7;
      border: 1px solid #FDE68A;
      color: #92400E;
      font-size: 0.78rem;
      font-weight: 600;
    }

    .kpi-row {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
      gap: 12px;
      margin-bottom: 18px;
    }

    .kpi-box {
      background: #FFFFFF;
      border: 1px solid var(--border-subtle);
      border-radius: 10px;
      padding: 14px 16px;
      box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
    }

    .kpi-lbl {
      font-size: 0.75rem;
      font-weight: 600;
      color: var(--ink-muted);
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }

    .kpi-val {
      font-size: 1.5rem;
      font-weight: 700;
      color: var(--ink-primary);
      margin-top: 4px;
      font-variant-numeric: tabular-nums slashed-zero;
    }

    .kpi-meta {
      font-size: 0.78rem;
      color: var(--brand);
      font-weight: 500;
      margin-top: 4px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .empty-box {
      background: #FFFFFF;
      border: 1px dashed var(--border-strong);
      border-radius: 12px;
      padding: 44px 28px;
      text-align: center;
      color: var(--ink-secondary);
    }

    .empty-icon {
      width: 44px;
      height: 44px;
      border-radius: 10px;
      background: var(--brand-soft);
      color: var(--brand);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      font-size: 1.25rem;
      font-weight: 700;
      margin-bottom: 12px;
    }

    .empty-title {
      font-size: 1.05rem;
      font-weight: 600;
      color: var(--ink-primary);
      margin-bottom: 6px;
    }

    .empty-sub {
      font-size: 0.88rem;
      color: var(--ink-muted);
      max-width: 440px;
      margin: 0 auto;
      line-height: 1.5;
    }

    .rice-card {
      background: #FFFFFF;
      border: 1px solid var(--border-subtle);
      border-radius: 12px;
      padding: 16px 18px;
      margin-bottom: 12px;
      box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
    }

    .rice-top {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      margin-bottom: 10px;
    }

    .rice-title-grp {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .rank-chip {
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.75rem;
      font-weight: 700;
      background: var(--bg-muted);
      color: var(--ink-primary);
      padding: 3px 8px;
      border-radius: 6px;
    }

    .rice-name {
      font-size: 1rem;
      font-weight: 700;
      color: var(--ink-primary);
    }

    .badge {
      font-size: 0.72rem;
      font-weight: 600;
      padding: 3px 8px;
      border-radius: 999px;
      white-space: nowrap;
    }

    .b-p0 { background: #FFE4E6; color: #BE123C; border: 1px solid #FECDD3; }
    .b-p1 { background: #FEF3C7; color: #B45309; border: 1px solid #FDE68A; }
    .b-p2 { background: #F1F5F9; color: #334155; border: 1px solid #E2E8F0; }
    .b-pass { background: #DCFCE7; color: #15803D; border: 1px solid #BBF7D0; }
    .b-fail { background: #FFE4E6; color: #BE123C; border: 1px solid #FECDD3; }
    .b-edge { background: #FEF3C7; color: #B45309; border: 1px solid #FDE68A; }

    .score-pill {
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.88rem;
      font-weight: 700;
      background: var(--brand-soft);
      color: var(--brand);
      border: 1px solid var(--brand-border);
      padding: 4px 10px;
      border-radius: 8px;
    }

    .bar-track {
      width: 100%;
      height: 6px;
      background: var(--bg-muted);
      border-radius: 999px;
      overflow: hidden;
      margin: 8px 0 12px 0;
    }

    .bar-fill {
      height: 100%;
      background: var(--brand);
      border-radius: 999px;
    }

    .meta-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 8px;
      background: var(--bg-canvas);
      border: 1px solid var(--border-subtle);
      border-radius: 8px;
      padding: 8px 10px;
      margin-bottom: 10px;
      font-size: 0.8rem;
    }

    .meta-item span {
      display: block;
      font-size: 0.7rem;
      color: var(--ink-muted);
      text-transform: uppercase;
    }

    .meta-item strong {
      color: var(--ink-primary);
      font-variant-numeric: tabular-nums slashed-zero;
    }

    .quote-box {
      border-left: 3px solid var(--brand);
      background: #F8FAFC;
      padding: 8px 12px;
      font-size: 0
