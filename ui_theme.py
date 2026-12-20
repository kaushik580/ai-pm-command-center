import streamlit as st


def apply_modern_saas_theme():
    """Injects MIT Shadcn/Flowbite-inspired design tokens & 17-Point Anti-Slop CSS."""
    css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Space+Grotesk:wght@600;700&display=swap');

:root {
  --bg-ground: #f6f8f7;
  --bg-surface: #ffffff;
  --bg-subtle: #edf1ef;
  --border-hairline: #d8e0dc;
  --text-primary: #111715;
  --text-muted: #4a5752;
  --accent-teal: #0f766e;
  --accent-terracotta: #c8521b;
  --shadow-tinted: 0 2px 10px -2px rgba(17, 23, 21, 0.06);
}

html, body, .stApp {
  background-color: var(--bg-ground) !important;
  color: var(--text-primary) !important;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
  min-height: 100svh;
  overflow-x: hidden;
}

.block-container {
  max-width: 1200px !important;
  padding-top: 2rem !important;
  padding-bottom: 3rem !important;
}

h1, h2, h3 {
  font-family: 'Space Grotesk', sans-serif !important;
  color: var(--text-primary) !important;
  letter-spacing: -0.02em;
}

/* Rule 9 & 10: Readable weights + slashed-zero tabular numbers on metrics & tables */
[data-testid="stMetricValue"], .tabular-num, table, td, th, code {
  font-variant-numeric: tabular-nums slashed-zero !important;
}

/* Rule 13 & 14: Non-wrapping buttons & accessible focus-visible rings */
.stButton > button, .stDownloadButton > button {
  white-space: nowrap !important;
  border-radius: 8px !important;
  font-weight: 600 !important;
  font-size: 0.92rem !important;
  transition: transform 0.14s ease, opacity 0.14s ease !important;
}

.stButton > button[kind="primary"] {
  background-color: var(--accent-teal) !important;
  border: 1px solid var(--accent-teal) !important;
  color: #ffffff !important;
}

.stButton > button:focus-visible, .stDownloadButton > button:focus-visible,
input:focus-visible, textarea:focus-visible {
  outline: 2px solid var(--accent-teal) !important;
  outline-offset: 2px !important;
}

/* Modern SaaS Top Shell (Eased Multi-Stop Dark Slate-Teal Surface) */
.saas-topbar {
  background: linear-gradient(135deg, #111715 0%, #16221e 55%, #1c2e28 100%);
  border: 1px solid #263832;
  border-radius: 14px;
  padding: 24px 28px;
  margin-bottom: 22px;
  color: #f6f8f7;
  box-shadow: var(--shadow-tinted);
}

.saas-eyebrow {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.76rem;
  font-weight: 600;
  color: #2dd4bf;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  margin-bottom: 6px;
}

.saas-title-row {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}

.saas-title {
  font-family: 'Space Grotesk', sans-serif;
  font-size: 1.75rem;
  font-weight: 700;
  color: #ffffff;
  margin: 0;
}

.saas-subtitle {
  color: #b6c4be;
  font-size: 0.95rem;
  margin-top: 6px;
}

.status-strip {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 14px;
}

.status-chip {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.76rem;
  font-weight: 500;
  padding: 5px 10px;
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.14);
  color: #e6ece9;
  white-space: nowrap;
}

/* 21st.dev / Shadcn Admin KPI Card Grid */
.kpi-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: 16px;
  margin: 16px 0 22px 0;
}

.kpi-card {
  background: var(--bg-surface);
  border: 1px solid var(--border-hairline);
  border-radius: 12px;
  padding: 18px 20px;
  box-shadow: var(--shadow-tinted);
}

.kpi-label {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--text-muted);
  margin-bottom: 6px;
}

.kpi-value {
  font-family: 'Space Grotesk', sans-serif;
  font-size: 1.7rem;
  font-weight: 700;
  color: var(--text-primary);
  font-variant-numeric: tabular-nums slashed-zero;
  line-height: 1.15;
}

.kpi-sub {
  font-size: 0.83rem;
  font-weight: 500;
  color: var(--accent-teal);
  margin-top: 6px;
}

/* Trust & Compliance Footer */
.trust-footer {
  margin-top: 36px;
  padding: 16px 20px;
  background: var(--bg-subtle);
  border: 1px solid var(--border-hairline);
  border-radius: 10px;
  font-size: 0.84rem;
  color: var(--text-muted);
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 12px;
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    transition: none !important;
    animation: none !important;
  }
}
</style>
"""
    st.markdown(css, unsafe_allow_html=True)


def render_topbar(configured_providers: list[str]):
    chips_html = "".join(
        f'<span class="status-chip">✓ {p} Ready</span>' for p in configured_providers
    ) or '<span class="status-chip">⚠ Configure 1+ Free API Key in Sidebar</span>'

    html = (
        '<div class="saas-topbar">'
        '<div class="saas-eyebrow">AI Product Management Suite • v2.0 Ponytail Zero-SDK</div>'
        '<div class="saas-title-row">'
        '<div class="saas-title">AI PM Command Center</div>'
        '<span class="status-chip">MIT Open-Source UI • $0/mo Stack</span>'
        '</div>'
        '<div class="saas-subtitle">'
        'Evidence-backed RICE prioritization, ship-ready AI PRDs with golden evals, and live prompt-regression benchmarking.'
        '</div>'
        f'<div class="status-strip">{chips_html}</div>'
        '</div>'
    )
    st.markdown(html, unsafe_allow_html=True)


def render_kpi_grid(cards: list[dict]):
    items = []
    for c in cards:
        items.append(
            '<div class="kpi-card">'
            f'<div class="kpi-label">{c["label"]}</div>'
            f'<div class="kpi-value">{c["value"]}</div>'
            f'<div class="kpi-sub">{c.get("sub", "")}</div>'
            '</div>'
        )
    st.markdown(f'<div class="kpi-grid">{"".join(items)}</div>', unsafe_allow_html=True)


def render_trust_footer():
    html = (
        '<div class="trust-footer">'
        '<div><strong>Data & Privacy Hygiene:</strong> API keys remain server-side in session/secrets. '
        'No customer PII is sold or shared. Use Tab 4 to clear local audit logs anytime.</div>'
        '<div><strong>UI Foundation:</strong> Shadcn/Flowbite-inspired MIT tokens • WCAG AA contrast</div>'
        '</div>'
    )
    st.markdown(html, unsafe_allow_html=True)
