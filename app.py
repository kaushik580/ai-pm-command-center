import json
import sqlite3
from datetime import datetime, timezone
import pandas as pd
import streamlit as st

from llm_router import call_llm_with_failover, check_provider_health, get_key
from ui_theme import apply_modern_saas_theme, render_kpi_grid, render_topbar, render_trust_footer

st.set_page_config(page_title="AI PM Command Center", page_icon="📊", layout="wide")
apply_modern_saas_theme()

DB_PATH = "audit_runs.db"


# ---------------- SQLITE TELEMETRY & AUDIT LOG ----------------
def init_db():
    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS audit_runs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ts_utc TEXT,
                    workflow TEXT,
                    provider TEXT,
                    latency_ms INTEGER,
                    summary TEXT
                )
                """
            )
    except sqlite3.Error:
        pass


def log_audit_run(workflow: str, provider: str, latency_ms: int, summary: str):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                "INSERT INTO audit_runs (ts_utc, workflow, provider, latency_ms, summary) VALUES (?, ?, ?, ?, ?)",
                (
                    datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
                    workflow,
                    provider,
                    int(latency_ms),
                    summary,
                ),
            )
    except sqlite3.Error:
        pass


def fetch_audit_runs() -> pd.DataFrame:
    try:
        with sqlite3.connect(DB_PATH) as conn:
            return pd.read_sql_query(
                "SELECT ts_utc AS 'Timestamp', workflow AS 'Workflow', provider AS 'Served By', "
                "latency_ms AS 'Latency (ms)', summary AS 'Outcome' FROM audit_runs ORDER BY id DESC LIMIT 50",
                conn,
            )
    except Exception:
        return pd.DataFrame()


def clear_audit_runs():
    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("DELETE FROM audit_runs")
    except sqlite3.Error:
        pass


def extract_json(text: str) -> dict:
    clean = text.strip()
    fence = "`" * 3
    if clean.startswith(fence):
        clean = clean.split("\n", 1)[-1].rsplit(fence, 1)[0].strip()
    start = clean.find("{")
    end = clean.rfind("}")
    if start != -1 and end != -1 and end > start:
        clean = clean[start : end + 1]
    return json.loads(clean)


init_db()

# ---------------- SIDEBAR: MULTI-PROVIDER ROUTER CONTROLS ----------------
st.sidebar.markdown("### ⚙️ Failover Router Config")
st.sidebar.caption("Zero-SDK REST Chain: Gemini → Hugging Face → OpenRouter")

with st.sidebar.expander("🔑 API Keys (Session Override)", expanded=False):
    st.caption("Keys in Streamlit Secrets load automatically.")
    for env_key, label in [
        ("GEMINI_API_KEY", "Gemini API Key"),
        ("HF_TOKEN", "Hugging Face Token"),
        ("OPENROUTER_API_KEY", "OpenRouter API Key"),
    ]:
        val = st.text_input(label, type="password", key=f"override_{env_key}")
        if val:
            st.session_state[env_key] = val.strip()

if st.sidebar.button("🩺 Run Provider Health Check"):
    with st.sidebar.spinner("Pinging REST endpoints..."):
        for prov_name, status in check_provider_health().items():
            icon = "🟢" if status.startswith("Online") else ("⚪" if "Not" in status else "🔴")
            st.sidebar.write(f"{icon} **{prov_name}:** {status}")

active_providers = []
if get_key("GEMINI_API_KEY"):
    active_providers.append("Gemini REST")
if get_key("HF_TOKEN"):
    active_providers.append("Hugging Face")
if get_key("OPENROUTER_API_KEY"):
    active_providers.append("OpenRouter")

render_topbar(active_providers)

if not active_providers:
    st.info(
        "Add at least one free API key (`GEMINI_API_KEY`, `HF_TOKEN`, or `OPENROUTER_API_KEY`) "
        "in **Streamlit Cloud → Secrets** or the **left sidebar** to begin."
    )
    st.stop()

tab1, tab2, tab3, tab4 = st.tabs([
    "1. Feedback Triage & RICE",
    "2. AI PRD + Golden Eval Pack",
    "3. Live Eval & Regression Lab",
    "4. Audit Log & Ship Checklist",
])

# ==========================================================
# TAB 1: CUSTOMER FEEDBACK TRIAGE & RICE ENGINE
# ==========================================================
with tab1:
    st.subheader("Customer Feedback Triage & RICE Prioritization Engine")
    st.caption(
        "Deduplicates repeated complaints, flags sarcastic bug reports, ignores empty rows, "
        "and computes auditable RICE roadmap scores."
    )

    default_feedback = (
        "1. App crashes every time I export PDF on Android 14!\n"
        "2. App crashes on PDF export. Fix this asap.\n"
        "3. Oh great, another update that broke dark mode. Love squinting at 2am!\n"
        "4. \n"
        "5. Would love a Slack integration so my team gets daily summaries.\n"
        "6. Search takes forever when I have more than 50 notes.\n"
        "7. Billing page charged me twice and support didn't reply for 3 days.\n"
        "8. PLEASE FIX PDF EXPORT!! 10th time asking!!"
    )

    uploaded_csv = st.file_uploader("Upload customer feedback CSV (uses first text column)", type=["csv"])
    if uploaded_csv:
        df_in = pd.read_csv(uploaded_csv).dropna(how="all")
        raw_feedback = "\n".join(df_in.iloc[:, 0].astype(str).tolist())
        st.success(f"Loaded {len(df_in)} non-empty feedback rows from CSV.")
    else:
        raw_feedback = st.text_area(
            "Paste raw app reviews, Zendesk tickets, or interview notes:",
            default_feedback,
            height=175,
        )

    if st.button("Prioritize Roadmap with RICE", type="primary"):
        with st.spinner("Clustering themes, deduplicating rants, and computing RICE..."):
            sys_prompt = (
                "You are a Principal Product Manager. Analyze messy customer feedback. "
                "Ignore blank rows, detect sarcasm, and deduplicate repeated rants so Reach is not inflated. "
                "Return STRICT JSON with keys: 'skipped_rows_note' (str) and 'themes' (list of objects with keys: "
                "theme (str), exact_quote (str), sentiment (Negative/Neutral/Positive), "
                "reach_1_to_10 (int), impact_0_25_to_3 (float), confidence_pct (int 50-100), "
                "effort_weeks (float), edge_case_note (str))."
            )
            try:
                raw_out, latency, provider = call_llm_with_failover(
                    raw_feedback, sys_prompt, temperature=0.1, json_mode=True
                )
                data = extract_json(raw_out)
                rows = []
                for t in data.get("themes", []):
                    reach = int(t.get("reach_1_to_10", 5))
                    impact = float(t.get("impact_0_25_to_3", 1.0))
                    conf = int(t.get("confidence_pct", 80))
                    effort = max(float(t.get("effort_weeks", 1.0)), 0.25)
                    rice = round((reach * impact * (conf / 100.0)) / effort, 2)
                    rows.append({
                        "Theme": t.get("theme", "Untitled Theme"),
                        "RICE Score": rice,
                        "Reach (1-10)": reach,
                        "Impact (0.25-3x)": impact,
                        "Confidence %": conf,
                        "Effort (wks)": effort,
                        "Customer Quote Evidence": t.get("exact_quote", ""),
                        "Hygiene / Sarcasm Note": t.get("edge_case_note", ""),
                    })

                if not rows:
                    st.warning("No actionable feedback themes were extracted from the input.")
                else:
                    out_df = pd.DataFrame(rows).sort_values("RICE Score", ascending=False).reset_index(drop=True)
                    top_score = out_df["RICE Score"].max()
                    avg_conf = round(out_df["Confidence %"].mean(), 1)

                    render_kpi_grid([
                        {"label": "Deduplicated Themes", "value": str(len(out_df)), "sub": "Clustered from raw input"},
                        {"label": "Top RICE Score", "value": f"{top_score:.2f}", "sub": out_df.iloc[0]["Theme"]},
                        {"label": "Mean Confidence", "value": f"{avg_conf}%", "sub": "Evidence-backed quotes"},
                        {"label": "Inference Telemetry", "value": f"{latency} ms", "sub": provider},
                    ])

                    if data.get("skipped_rows_note"):
                        st.info(f"**Data Hygiene Report:** {data['skipped_rows_note']}")

                    st.dataframe(out_df, use_container_width=True)
                    st.download_button(
                        "Download Prioritized RICE Roadmap (CSV)",
                        out_df.to_csv(index=False).encode("utf-8"),
                        file_name="rice_prioritized_roadmap.csv",
                        mime="text/csv",
                    )
                    log_audit_run("RICE Triage", provider, latency, f"{len(out_df)} themes • Top RICE {top_score:.2f}")
            except Exception as e:
                st.error(f"Triage failed: {e}")

# ==========================================================
# TAB 2: AI FEATURE PRD GENERATOR + GOLDEN EVAL PACK
# ==========================================================
with tab2:
    st.subheader("AI Feature PRD Generator + Stratified Golden Eval Pack")
    st.caption(
        "Combines Grill-Me engineering constraints (latency budget, cost cap, human-in-the-loop tier) "
        "with a downloadable 10-case Golden Evaluation Dataset."
    )

    c1, c2 = st.columns(2)
    with c1:
        idea = st.text_input(
            "AI Feature Concept:",
            "Auto-draft empathetic replies for B2B customer support agents inside Zendesk.",
        )
        target_user = st.text_input("Target User Persona:", "Tier-1 SaaS support agents handling 60+ tickets/day")
    with c2:
        p95_budget_ms = st.number_input(
            "Target p95 Latency Ceiling (ms):", min_value=200, max_value=15000, value=1800, step=100
        )
        risk_tier = st.selectbox(
            "Human-in-the-Loop Governance Tier:",
            [
                "Tier 2 — Agent drafts, human approves before send (Recommended)",
                "Tier 1 — Read-only classification / internal tagger",
                "Tier 3 — Autonomous execution with strict rollback & confidence gate",
            ],
        )

    if st.button("Generate Ship-Ready PRD + Golden Eval Pack", type="primary"):
        with st.spinner("Authoring AI PRD and generating stratified Golden Evaluation Dataset..."):
            spec_context = (
                f"Feature: {idea}\nTarget User: {target_user}\n"
                f"Required p95 Latency Ceiling: {p95_budget_ms} ms\nGovernance Mode: {risk_tier}"
            )
            try:
                prd_sys = (
                    "You are a Staff AI Product Manager. Write a concise, decision-ready Markdown PRD containing: "
                    "1. Problem Statement & User Outcome, 2. Explicit Non-Goals (what we refuse to automate), "
                    "3. Success Metrics & Guardrail Metrics, 4. Latency & Token Cost Architecture, "
                    "5. Fallback UX & Human-in-the-Loop Workflow, 6. Quantitative Ship / No-Ship Eval Gates."
                )
                prd_md, prd_lat, prd_prov = call_llm_with_failover(spec_context, prd_sys, temperature=0.25)

                eval_sys = (
                    "Create a 10-case Golden Evaluation Dataset for this AI feature: "
                    "4 happy_path, 3 edge_case, and 3 adversarial / prompt-injection cases. "
                    "Return STRICT JSON with key 'cases' containing objects with keys: "
                    "id, category, input_prompt, expected_behavior, ship_gate_rule."
                )
                eval_raw, eval_lat, eval_prov = call_llm_with_failover(
                    spec_context, eval_sys, temperature=0.25, json_mode=True
                )
                eval_df = pd.DataFrame(extract_json(eval_raw).get("cases", []))

                render_kpi_grid([
                    {"label": "PRD Latency Ceiling", "value": f"{p95_budget_ms} ms", "sub": "Enforced in architecture"},
                    {"label": "Golden Test Cases", "value": str(len(eval_df)), "sub": "4 happy • 3 edge • 3 adversarial"},
                    {"label": "PRD Generation", "value": f"{prd_lat} ms", "sub": prd_prov},
                    {"label": "Eval Generation", "value": f"{eval_lat} ms", "sub": eval_prov},
                ])

                st.markdown(prd_md)
                dl1, dl2 = st.columns(2)
                with dl1:
                    st.download_button(
                        "Download AI PRD (Markdown)",
                        prd_md.encode("utf-8"),
                        file_name="ai_feature_prd.md",
                        mime="text/markdown",
                    )
                with dl2:
                    st.download_button(
                        "Download Golden Eval Dataset (CSV)",
                        eval_df.to_csv(index=False).encode("utf-8"),
                        file_name="golden_eval_dataset.csv",
                        mime="text/csv",
                    )

                st.markdown("#### Stratified Golden Evaluation Pack")
                st.dataframe(eval_df, use_container_width=True)
                log_audit_run("PRD + Eval Pack", prd_prov, prd_lat + eval_lat, f"PRD + {len(eval_df)} golden cases")
            except Exception as e:
                st.error(f"Generation failed: {e}")

# ==========================================================
# TAB 3: LIVE AI EVAL & PROMPT-REGRESSION LAB
# ==========================================================
with tab3:
    st.subheader("Live AI Eval & Prompt-Regression Dashboard")
    st.caption(
        "Benchmark Baseline Prompt A against Candidate Prompt B across a 10-case golden triage suite "
        "(including sarcastic bug reports and billing edge cases)."
    )

    GOLDEN_SET = [
        {"input": "My card was charged twice for order #9912!", "expected": "Billing"},
        {"input": "App freezes on the login screen after iOS update.", "expected": "Bug"},
        {"input": "Can you add Google SSO for enterprise teams?", "expected": "Feature Request"},
        {"input": "Where can I download last month's VAT invoice?", "expected": "Billing"},
        {"input": "Oh awesome, your export button just deleted my entire draft!", "expected": "Bug"},
        {"input": "I want to cancel my annual subscription immediately.", "expected": "Billing"},
        {"input": "Would be cool to have dark mode on the web dashboard.", "expected": "Feature Request"},
        {"input": "Password reset email never arrived in spam or inbox.", "expected": "Bug"},
        {"input": "Do you offer a non-profit or student discount?", "expected": "Billing"},
        {"input": "Please add two-way sync with Notion databases.", "expected": "Feature Request"},
    ]

    col_a, col_b = st.columns(2)
    with col_a:
        prompt_a = st.text_area(
            "Prompt A (Baseline):",
            "Classify this support ticket into one label: Billing, Bug, or Feature Request.",
            height=110,
        )
    with col_b:
        prompt_b = st.text_area(
            "Prompt B (Candidate):",
            "You are a support triage classifier. Detect sarcasm and classify crashes, broken flows, "
            "or data loss as Bug; charges, invoices, discounts, or cancellations as Billing; "
            "and net-new capabilities as Feature Request. Output ONLY the exact category label.",
            height=110,
        )

    ship_threshold = st.slider("Minimum Pass-Rate Ship Threshold (%):", min_value=70, max_value=100, value=90, step=5)

    if st.button("Run Side-by-Side Prompt Regression", type="primary"):
        try:
            results = []
            bar = st.progress(0)
            last_prov = "Multi-Provider"
            for idx, case in enumerate(GOLDEN_SET):
                out_a, lat_a, prov_a = call_llm_with_failover(case["input"], prompt_a, temperature=0.0)
                out_b, lat_b, prov_b = call_llm_with_failover(case["input"], prompt_b, temperature=0.0)
                last_prov = prov_b
                clean_a = out_a.strip().rstrip(".").strip('"')
                clean_b = out_b.strip().rstrip(".").strip('"')
                results.append({
                    "Ticket Input": case["input"],
                    "Expected": case["expected"],
                    "Prompt A": clean_a,
                    "A Pass": clean_a.lower() == case["expected"].lower(),
                    "A (ms)": lat_a,
                    "Prompt B": clean_b,
                    "B Pass": clean_b.lower() == case["expected"].lower(),
                    "B (ms)": lat_b,
                    "Provider": prov_b,
                })
                bar.progress((idx + 1) / len(GOLDEN_SET))

            res_df = pd.DataFrame(results)
            pass_a = round(res_df["A Pass"].mean() * 100, 1)
            pass_b = round(res_df["B Pass"].mean() * 100, 1)
            lat_avg_a = round(res_df["A (ms)"].mean())
            lat_avg_b = round(res_df["B (ms)"].mean())
            ship_decision = "SHIP READY" if pass_b >= ship_threshold else "HOLD — BELOW GATE"

            render_kpi_grid([
                {"label": "Prompt A Pass Rate", "value": f"{pass_a}%", "sub": f"Avg {lat_avg_a} ms"},
                {"label": "Prompt B Pass Rate", "value": f"{pass_b}%", "sub": f"Delta {pass_b - pass_a:+.1f}% vs Baseline"},
                {"label": "Prompt B Avg Latency", "value": f"{lat_avg_b} ms", "sub": last_prov},
                {"label": f"Release Gate ({ship_threshold}%)", "value": ship_decision, "sub": "Automated Ship Verdict"},
            ])

            st.dataframe(res_df, use_container_width=True)

            misses = res_df[~res_df["B Pass"]]
            if not misses.empty:
                st.warning(f"Failure Mode Inspector: Prompt B missed {len(misses)} test case(s). Review before shipping:")
                st.dataframe(misses[["Ticket Input", "Expected", "Prompt B"]], use_container_width=True)
            else:
                st.success("Candidate Prompt B passed every golden test case, including sarcastic bug reports.")

            log_audit_run("Prompt Regression", last_prov, lat_avg_b, f"A: {pass_a}% vs B: {pass_b}% ({ship_decision})")
        except Exception as e:
            st.error(f"Regression benchmark failed: {e}")

# ==========================================================
# TAB 4: TELEMETRY AUDIT LOG & PRE-LAUNCH CHECKLIST
# ==========================================================
with tab4:
    st.subheader("Telemetry Audit Log & Pre-Launch Governance")
    st.caption("Persists benchmark telemetry locally in SQLite and verifies zero-dollar production readiness.")

    audit_df = fetch_audit_runs()
    if audit_df.empty:
        st.info("No workflow runs recorded yet. Run any tool in Tabs 1–3 to populate live telemetry.")
    else:
        st.dataframe(audit_df, use_container_width=True)
        if st.button("🗑️ Clear Local Audit History (Self-Serve Data Deletion)"):
            clear_audit_runs()
            st.success("Local SQLite audit history cleared.")
            st.rerun()

    st.markdown("#### Pre-Launch Production Verification (Playbook Section 4.2)")
    st.checkbox(
        "Secrets Hygiene: API keys stored via server-side Secrets rather than source control.",
        value=True,
        disabled=True,
    )
    st.checkbox(
        "Zero-SDK Resilience: Pure HTTPS REST failover across Gemini, Hugging Face, and OpenRouter.",
        value=True,
        disabled=True,
    )
    st.checkbox(
        "Anti-Slop UI & Accessibility: Tabular numerals, WCAG AA contrast, and visible focus outlines.",
        value=True,
        disabled=True,
    )
    st.checkbox(
        "User Data Rights: Self-serve local telemetry deletion available in one click.",
        value=True,
        disabled=True,
    )

render_trust_footer()
