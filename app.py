import json
import sqlite3
from datetime import datetime, timezone
import pandas as pd
import streamlit as st

from llm_router import call_llm_with_failover, check_provider_health, get_key
from ui_theme import (
    apply_modern_saas_theme,
    render_empty_state,
    render_eval_case_card,
    render_kpi_grid,
    render_page_header,
    render_regression_row,
    render_rice_card,
)

st.set_page_config(page_title="AI PM Command Center", page_icon="📊", layout="wide")
apply_modern_saas_theme()

DB_PATH = "audit_runs.db"

FEEDBACK_PRESETS = {
    "B2B SaaS & Mobile App Reviews (Sarcasm + Duplicates)": (
        "1. App crashes every time I export PDF on Android 14!\n"
        "2. App crashes on PDF export. Fix this asap.\n"
        "3. Oh great, another update that broke dark mode. Love squinting at 2am!\n"
        "4. \n"
        "5. Would love a Slack integration so my team gets daily summaries.\n"
        "6. Search takes forever when I have more than 50 notes.\n"
        "7. Billing page charged me twice and support didn't reply for 3 days.\n"
        "8. PLEASE FIX PDF EXPORT!! 10th time asking!!"
    ),
    "Fintech Checkout & KYC Onboarding Funnel": (
        "1. Aadhaar/ID selfie upload spins for 40 seconds and fails on mobile data.\n"
        "2. UPI payment succeeded on my bank app but order screen still says Pending!\n"
        "3. UPI debited twice, status stuck on pending. Need instant refund.\n"
        "4. Please add downloadable monthly GST tax statements for business accounts.\n"
        "5. Yeah right, 'instant verification' - been waiting 48 hours for KYC approval.\n"
        "6. Biometric FaceID login would save so much time instead of SMS OTPs."
    ),
    "Enterprise AI Workspace & Search": (
        "1. SSO with Okta SAML is a blocker for our 200-seat security review.\n"
        "2. AI summary hallucinated action items that nobody agreed to on the call.\n"
        "3. Export to Notion / Confluence loses all markdown table formatting.\n"
        "4. Okta SAML SSO needed before procurement can sign annual contract.\n"
        "5. Permission bug: interns could see executive roadmap folders in search snippets!"
    ),
}

PRD_PRESETS = {
    "Zendesk Empathetic Reply Co-Pilot": (
        "Auto-draft empathetic, policy-grounded replies for B2B support agents inside Zendesk.",
        "Tier-1 SaaS support agents handling 60+ tickets/day",
    ),
    "Fintech Invoice Anomaly & Duplicate Charge Detector": (
        "Flag duplicate charges, tax mismatches, and suspicious payouts before wire approval.",
        "Finance controllers and AP operations managers at mid-market companies",
    ),
    "Natural-Language SQL & Chart Assistant": (
        "Let non-technical PMs ask plain-English funnel questions and get verified SQL + charts.",
        "Growth product managers without dedicated data analyst bandwidth",
    ),
}


def init_db():
    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS audit_runs ("
                "id INTEGER PRIMARY KEY AUTOINCREMENT, ts_utc TEXT, workflow TEXT, "
                "provider TEXT, latency_ms INTEGER, summary TEXT)"
            )
    except sqlite3.Error:
        pass


def log_audit_run(workflow: str, provider: str, latency_ms: int, summary: str):
    try:
        ts_now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                "INSERT INTO audit_runs (ts_utc, workflow, provider, latency_ms, summary) "
                "VALUES (?, ?, ?, ?, ?)",
                (ts_now, workflow, provider, int(latency_ms), summary),
            )
    except sqlite3.Error:
        pass


def fetch_audit_runs() -> pd.DataFrame:
    try:
        with sqlite3.connect(DB_PATH) as conn:
            query = (
                "SELECT ts_utc AS 'Timestamp', workflow AS 'Module', "
                "provider AS 'Provider', latency_ms AS 'Latency (ms)', "
                "summary AS 'Summary' FROM audit_runs ORDER BY id DESC LIMIT 50"
            )
            return pd.read_sql_query(query, conn)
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

with st.sidebar:
    st.markdown("### 📊 AI PM Studio")
    st.caption("Zero-SDK Multi-Provider Suite")

    nav_page = st.radio(
        "Workspace Modules",
        [
            "1. RICE Feedback Triage",
            "2. AI PRD & Eval Studio",
            "3. Prompt Regression Lab",
            "4. Telemetry & Governance",
        ],
        label_visibility="collapsed",
    )

    st.divider()
    st.caption("FAILOVER ROUTER KEYS")
    with st.expander("🔑 Configure API Keys", expanded=False):
        st.caption("Secrets load automatically. Paste below to override for this session.")
        key_fields = [
            ("GEMINI_API_KEY", "Gemini API Key"),
            ("HF_TOKEN", "Hugging Face Token"),
            ("OPENROUTER_API_KEY", "OpenRouter API Key"),
        ]
        for env_key, label in key_fields:
            val = st.text_input(label, type="password", key=f"override_{env_key}")
            if val:
                st.session_state[env_key] = val.strip()

    if st.button("🩺 Test API Connections", use_container_width=True):
        with st.spinner("Checking endpoints..."):
            st.session_state["health_report"] = check_provider_health()

    if "health_report" in st.session_state:
        for p_name, p_stat in st.session_state["health_report"].items():
            if p_stat.startswith("Online"):
                dot = "🟢"
            elif "Not" in p_stat:
                dot = "⚪"
            else:
                dot = "🔴"
            st.caption(f"{dot} **{p_name}:** {p_stat}")

active_providers = []
if get_key("GEMINI_API_KEY"):
    active_providers.append("Gemini")
if get_key("HF_TOKEN"):
    active_providers.append("Hugging Face")
if get_key("OPENROUTER_API_KEY"):
    active_providers.append("OpenRouter")

if not active_providers:
    render_page_header(
        "Setup Required",
        "Connect a Free LLM Provider",
        "Add an API key in Streamlit Secrets or open 'Configure API Keys' in the left sidebar.",
        [],
    )
    st.stop()


# ---------------- MODULE 1: RICE FEEDBACK TRIAGE ----------------
if nav_page.startswith("1."):
    render_page_header(
        "Workspace / Prioritization",
        "Customer Feedback Triage & RICE Engine",
        "Turn raw reviews, tickets, or CSV exports into deduplicated, quote-backed roadmap cards.",
        active_providers,
    )

    col_in, col_out = st.columns([1, 1.45], gap="large")

    with col_in:
        with st.container(border=True):
            st.markdown("#### Input Feedback Source")
            options = list(FEEDBACK_PRESETS.keys()) + ["Upload Custom CSV"]
            preset_choice = st.selectbox("Load Sample Dataset or Upload CSV:", options)

            if preset_choice == "Upload Custom CSV":
                uploaded_csv = st.file_uploader("Select CSV (uses first column)", type=["csv"])
                if uploaded_csv:
                    df_in = pd.read_csv(uploaded_csv).dropna(how="all")
                    raw_feedback = "\n".join(df_in.iloc[:, 0].astype(str).tolist())
                    st.caption(f"Loaded {len(df_in)} non-empty rows from CSV.")
                else:
                    raw_feedback = ""
            else:
                raw_feedback = st.text_area(
                    "Raw Customer Inputs (editable):",
                    value=FEEDBACK_PRESETS[preset_choice],
                    height=240,
                )

            run_rice = st.button(
                "🚀 Generate RICE Roadmap",
                type="primary",
                use_container_width=True,
            )

    if run_rice:
        if not raw_feedback.strip():
            st.warning("Please paste feedback or upload a non-empty CSV first.")
        else:
            with st.spinner("Clustering themes, catching sarcasm/duplicates, and scoring RICE..."):
                sys_prompt = (
                    "You are a Principal Product Manager. Analyze messy customer feedback. "
                    "Ignore blank rows, detect sarcasm, and deduplicate repeated complaints "
                    "so Reach is not double-counted. Return STRICT JSON with keys: "
                    "'skipped_rows_note' (str) and 'themes' (list of objects with keys: "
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
                    out_df = (
                        pd.DataFrame(rows)
                        .sort_values("RICE Score", ascending=False)
                        .reset_index(drop=True)
                    )
                    st.session_state["rice_state"] = {
                        "df": out_df,
                        "note": data.get("skipped_rows_note", ""),
                        "latency": latency,
                        "provider": provider,
                    }
                    top_val = float(out_df["RICE Score"].max()) if not out_df.empty else 0.0
                    log_audit_run(
                        "RICE Triage",
                        provider,
                        latency,
                        f"{len(out_df)} themes • Top {top_val:.2f}",
                    )
                except Exception as e:
                    st.error(f"Could not complete triage: {e}")

    with col_out:
        if "rice_state" not in st.session_state or st.session_state["rice_state"]["df"].empty:
            render_empty_state(
                "📊",
                "Ready to Prioritize Customer Signal",
                "Choose a preset dataset on the left (or upload a CSV) and click "
                "'Generate RICE Roadmap' to see ranked priority cards and quote evidence.",
            )
        else:
            rs = st.session_state["rice_state"]
            df_out = rs["df"]
            max_rice = float(df_out["RICE Score"].max())
            avg_conf = round(float(df_out["Confidence %"].mean()), 1)
            top_theme = str(df_out.iloc[0]["Theme"])
            lat_txt = f"{rs['latency']} ms"

            render_kpi_grid([
                {"label": "Clustered Themes", "value": str(len(df_out)), "sub": "Deduplicated"},
                {"label": "Top RICE Score", "value": f"{max_rice:.2f}", "sub": top_theme},
                {"label": "Avg Confidence", "value": f"{avg_conf}%", "sub": "Quote-verified"},
                {"label": "Latency", "value": lat_txt, "sub": rs["provider"]},
            ])

            hdr_l, hdr_r = st.columns([1.6, 1])
            with hdr_l:
                if rs["note"]:
                    st.caption(f"🧹 **Hygiene Filter:** {rs['note']}")
            with hdr_r:
                st.download_button(
                    "⬇️ Export Roadmap CSV",
                    df_out.to_csv(index=False).encode("utf-8"),
                    file_name="rice_prioritized_roadmap.csv",
                    mime="text/csv",
                    use_container_width=True,
                )

            view_tab1, view_tab2 = st.tabs(["🗂️ Priority Roadmap Cards", "📋 Compact Table View"])
            with view_tab1:
                for i, row_data in df_out.iterrows():
                    render_rice_card(i + 1, row_data.to_dict(), max_rice)
            with view_tab2:
                st.dataframe(df_out, use_container_width=True, hide_index=True)


# ---------------- MODULE 2: AI PRD & EVAL STUDIO ----------------
elif nav_page.startswith("2."):
    render_page_header(
        "Workspace / Specification",
        "AI Feature PRD & Golden Eval Studio",
        "Author AI specs with latency budgets, fallback UX, and stratified evaluation suites.",
        active_providers,
    )

    col_in, col_out = st.columns([1, 1.45], gap="large")

    with col_in:
        with st.container(border=True):
            st.markdown("#### Feature Parameters")
            tpl_name = st.selectbox("Quick Concept Template:", list(PRD_PRESETS.keys()))
            default_idea, default_persona = PRD_PRESETS[tpl_name]

            idea = st.text_area("Feature Concept:", value=default_idea, height=95)
            target_user = st.text_input("Target User Persona:", value=default_persona)
            p95_budget_ms = st.number_input(
                "p95 Latency Budget (ms):",
                min_value=200,
                max_value=15000,
                value=1800,
                step=100,
            )
            risk_tier = st.selectbox(
                "Human-in-the-Loop Governance:",
                [
                    "Tier 2 - Agent drafts, human approves (Recommended)",
                    "Tier 1 - Read-only internal tagger / assistive",
                    "Tier 3 - Autonomous with confidence gate & rollback",
                ],
            )
            run_prd = st.button(
                "📝 Build AI PRD + 10-Case Eval Pack",
                type="primary",
                use_container_width=True,
            )

    if run_prd:
        with st.spinner("Drafting PRD and generating happy-path, edge & adversarial evals..."):
            spec_ctx = (
                f"Feature: {idea}\nTarget User: {target_user}\n"
                f"p95 Latency Ceiling: {p95_budget_ms} ms\nGovernance: {risk_tier}"
            )
            try:
                prd_sys = (
                    "You are a Staff AI Product Manager. Write a crisp Markdown PRD with sections: "
                    "1. Problem & User Outcome, 2. Explicit Non-Goals, "
                    "3. Success & Guardrail Metrics, 4. Latency & Token Cost Budget, "
                    "5. Fallback UX & Human-in-the-Loop, 6. Quantitative Ship Gates."
                )
                prd_md, prd_lat, prd_prov = call_llm_with_failover(
                    spec_ctx, prd_sys, temperature=0.25
                )

                eval_sys = (
                    "Generate a 10-case Golden Evaluation Dataset for this feature: "
                    "4 happy_path, 3 edge_case, and 3 adversarial prompt-injection cases. "
                    "Return STRICT JSON with key 'cases' containing objects with keys: "
                    "id, category, input_prompt, expected_behavior, ship_gate_rule."
                )
                eval_raw, eval_lat, _ = call_llm_with_failover(
                    spec_ctx, eval_sys, temperature=0.25, json_mode=True
                )
                cases_list = extract_json(eval_raw).get("cases", [])
                st.session_state["prd_state"] = {
                    "prd_md": prd_md,
                    "cases": cases_list,
                    "df": pd.DataFrame(cases_list),
                    "budget": p95_budget_ms,
                    "total_lat": prd_lat + eval_lat,
                    "prov": prd_prov,
                }
                log_audit_run(
                    "PRD + Eval Pack",
                    prd_prov,
                    prd_lat + eval_lat,
                    f"PRD + {len(cases_list)} eval cases",
                )
            except Exception as e:
                st.error(f"PRD generation failed: {e}")

    with col_out:
        if "prd_state" not in st.session_state:
            render_empty_state(
                "📝",
                "No Specification Generated Yet",
                "Pick a template on the left, set your p95 latency budget, and click "
                "'Build AI PRD + 10-Case Eval Pack'.",
            )
        else:
            ps = st.session_state["prd_state"]
            budget_txt = f"{ps['budget']} ms"
            gen_txt = f"{ps['total_lat']} ms"

            render_kpi_grid([
                {"label": "Target p95 Budget", "value": budget_txt, "sub": "Spec guardrail"},
                {"label": "Golden Eval Cases", "value": str(len(ps["cases"])), "sub": "Stratified"},
                {"label": "Total Gen Time", "value": gen_txt, "sub": ps["prov"]},
            ])

            dl_a, dl_b = st.columns(2)
            with dl_a:
                st.download_button(
                    "⬇️ Download PRD (.md)",
                    ps["prd_md"].encode("utf-8"),
                    file_name="ai_feature_prd.md",
                    mime="text/markdown",
                    use_container_width=True,
                )
            with dl_b:
                st.download_button(
                    "⬇️ Download Golden Evals (.csv)",
                    ps["df"].to_csv(index=False).encode("utf-8"),
                    file_name="golden_eval_dataset.csv",
                    mime="text/csv",
                    use_container_width=True,
                )

            doc_tab, eval_tab = st.tabs(["📄 Formatted AI PRD", "🛡️ Golden Eval Cards"])
            with doc_tab:
                with st.container(border=True):
                    st.markdown(ps["prd_md"])
            with eval_tab:
                for c_item in ps["cases"]:
                    render_eval_case_card(c_item)


# ---------------- MODULE 3: LIVE PROMPT-REGRESSION LAB ----------------
elif nav_page.startswith("3."):
    render_page_header(
        "Workspace / Quality Engineering",
        "Live AI Eval & Prompt-Regression Lab",
        "Benchmark Baseline A vs. Candidate B prompts against a 10-ticket golden dataset.",
        active_providers,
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

    with st.container(border=True):
        p_col1, p_col2 = st.columns(2, gap="medium")
        with p_col1:
            prompt_a = st.text_area(
                "Prompt A (Baseline):",
                "Classify this support ticket into one label: Billing, Bug, or Feature Request.",
                height=105,
            )
        with p_col2:
            prompt_b = st.text_area(
                "Prompt B (Candidate):",
                "You are a support triage classifier. Detect sarcasm and classify crashes, "
                "broken flows, or data loss as Bug; charges, invoices, discounts, or "
                "cancellations as Billing; and net-new capabilities as Feature Request. "
                "Output ONLY the exact category label.",
                height=105,
            )

        ctrl_l, ctrl_r = st.columns([2, 1], gap="medium")
        with ctrl_l:
            ship_threshold = st.slider(
                "Release Gate Threshold (Minimum Pass %):", 70, 100, 90, 5
            )
        with ctrl_r:
            st.write("")
            run_eval = st.button(
                "🧪 Run 10-Case A/B Benchmark",
                type="primary",
                use_container_width=True,
            )

    if run_eval:
        try:
            results = []
            prog = st.progress(0, text="Running golden dataset across Prompts A & B...")
            last_prov = "Router"
            total_cases = len(GOLDEN_SET)
            for idx, case in enumerate(GOLDEN_SET):
                out_a, lat_a, _ = call_llm_with_failover(case["input"], prompt_a, temperature=0.0)
                out_b, lat_b, prov_b = call_llm_with_failover(
                    case["input"], prompt_b, temperature=0.0
                )
                last_prov = prov_b
                clean_a = out_a.strip().rstrip(".").strip('"')
                clean_b = out_b.strip().rstrip(".").strip('"')
                exp_low = case["expected"].lower()
                results.append({
                    "Ticket Input": case["input"],
                    "Expected": case["expected"],
                    "Prompt A": clean_a,
                    "A Pass": clean_a.lower() == exp_low,
                    "A (ms)": lat_a,
                    "Prompt B": clean_b,
                    "B Pass": clean_b.lower() == exp_low,
                    "B (ms)": lat_b,
                    "Provider": prov_b,
                })
                prog.progress(
                    (idx + 1) / total_cases,
                    text=f"Evaluated case {idx + 1} of {total_cases}...",
                )
            prog.empty()

            res_df = pd.DataFrame(results)
            st.session_state["eval_state"] = {
                "df": res_df,
                "prov": last_prov,
            }
            pass_b = round(float(res_df["B Pass"].mean()) * 100, 1)
            pass_a = round(float(res_df["A Pass"].mean()) * 100, 1)
            avg_b = round(float(res_df["B (ms)"].mean()))
            verdict = "SHIP READY" if pass_b >= ship_threshold else "HOLD"
            log_audit_run(
                "Prompt Regression",
                last_prov,
                avg_b,
                f"A: {pass_a}% vs B: {pass_b}% ({verdict})",
            )
        except Exception as e:
            st.error(f"Benchmark run failed: {e}")

    if "eval_state" not in st.session_state:
        render_empty_state(
            "🧪",
            "Benchmark Ready to Execute",
            "Edit Baseline Prompt A or Candidate Prompt B above and click "
            "'Run 10-Case A/B Benchmark' to measure accuracy deltas and latency.",
        )
    else:
        es = st.session_state["eval_state"]
        res_df = es["df"]
        pass_a = round(float(res_df["A Pass"].mean()) * 100, 1)
        pass_b = round(float(res_df["B Pass"].mean()) * 100, 1)
        lat_a = round(float(res_df["A (ms)"].mean()))
        lat_b = round(float(res_df["B (ms)"].mean()))
        ready = pass_b >= ship_threshold
        verdict_txt = "SHIP READY" if ready else "HOLD RELEASE"
        gate_label = f"Gate ({ship_threshold}%)"
        delta_txt = f"{pass_b - pass_a:+.1f}% vs Baseline"

        kpi_cards = [
            {"label": "Baseline A Accuracy", "value": f"{pass_a}%", "sub": f"Avg {lat_a} ms"},
            {"label": "Candidate B Accuracy", "value": f"{pass_b}%", "sub": delta_txt},
            {"label": "Candidate Avg Latency", "value": f"{lat_b} ms", "sub": es["prov"]},
            {"label": gate_label, "value": verdict_txt, "sub": "Automated Release Check"},
        ]
        render_kpi_grid(kpi_cards)

        if ready:
            st.success(
                f"✅ Release Gate Passed: Candidate Prompt B scored {pass_b}% "
                f"(threshold: {ship_threshold}%)."
            )
        else:
            st.warning(
                f"⚠️ Hold Release: Candidate Prompt B scored {pass_b}%, "
                f"below the {ship_threshold}% ship threshold."
            )

        diff_tab, raw_tab = st.tabs(["🔍 Visual Pass/Fail Cards", "📋 Raw Table & Export"])
        with diff_tab:
            for idx, r_item in res_df.iterrows():
                render_regression_row(idx + 1, r_item.to_dict())
        with raw_tab:
            st.download_button(
                "⬇️ Export Regression Results (.csv)",
                res_df.to_csv(index=False).encode("utf-8"),
                file_name="prompt_regression_results.csv",
                mime="text/csv",
            )
            st.dataframe(res_df, use_container_width=True, hide_index=True)


# ---------------- MODULE 4: TELEMETRY & GOVERNANCE ----------------
else:
    render_page_header(
        "Workspace / Observability",
        "Telemetry Audit Log & Ship Governance",
        "Review SQLite run logs across failover providers and manage local session data.",
        active_providers,
    )

    col_log, col_gov = st.columns([1.45, 1], gap="large")

    with col_log:
        with st.container(border=True):
            st.markdown("#### Recent Inference Telemetry (SQLite)")
            audit_df = fetch_audit_runs()
            if audit_df.empty:
                st.caption("No runs recorded yet. Execute a tool in Modules 1-3 first.")
            else:
                st.dataframe(audit_df, use_container_width=True, hide_index=True)
                if st.button("🗑️ Clear Local Audit History"):
                    clear_audit_runs()
                    st.rerun()

    with col_gov:
        with st.container(border=True):
            st.markdown("#### Production Architecture Guardrails")
            st.markdown(
                "- **Zero-SDK Failover:** HTTPS REST routing across Gemini, Hugging Face, and OpenRouter.\n"
                "- **Secrets Isolation:** API keys stay server-side in Streamlit Secrets / session state.\n"
                "- **Theme Lock:** Light SaaS palette prevents OS dark-mode contrast clashes.\n"
                "- **Self-Serve Data Hygiene:** One-click SQLite audit history deletion."
            )

# --- END OF FILE ---
