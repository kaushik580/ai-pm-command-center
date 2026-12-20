import json
import pandas as pd
import streamlit as st
from llm_router import call_llm_with_failover, check_provider_health, get_key

st.set_page_config(page_title="AI PM Command Center", page_icon="📊", layout="wide")


def extract_json(text: str):
    clean = text.strip()
    if clean.startswith("```"):
        clean = clean.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    return json.loads(clean)


# ---------------- SIDEBAR: KEYS & HEALTH CHECK ----------------
st.sidebar.title("⚙️ AI PM Command Center")
st.sidebar.caption("Multi-Provider Failover: Gemini → Hugging Face → OpenRouter")

with st.sidebar.expander("🔑 API Keys (Optional Override)", expanded=False):
    st.caption("Keys stored in Streamlit Secrets load automatically.")
    for key_name, label in [
        ("GEMINI_API_KEY", "Gemini API Key"),
        ("HF_TOKEN", "Hugging Face Token"),
        ("OPENROUTER_API_KEY", "OpenRouter API Key"),
    ]:
        if not st.secrets.get(key_name, ""):
            val = st.text_input(label, type="password", key=f"input_{key_name}")
            if val:
                st.session_state[key_name] = val

if st.sidebar.button("🩺 Check Provider Health"):
    with st.sidebar.spinner("Pinging providers..."):
        health = check_provider_health()
        for name, status in health.items():
            st.sidebar.write(f"**{name}:** {status}")

if not any([get_key("GEMINI_API_KEY"), get_key("HF_TOKEN"), get_key("OPENROUTER_API_KEY")]):
    st.warning(
        "Add at least one API key (`GEMINI_API_KEY`, `HF_TOKEN`, or `OPENROUTER_API_KEY`) "
        "in Streamlit Secrets or the sidebar."
    )
    st.stop()

# ---------------- MAIN HEADER ----------------
st.title("📊 AI PM Command Center")
st.markdown(
    "A unified AI Product Management suite with **automatic multi-provider failover** across free LLM APIs: "
    "**Feedback Triage (RICE)**, **AI PRD + Eval Pack**, and **Live Prompt-Regression Testing**."
)

tab1, tab2, tab3 = st.tabs([
    "1️⃣ Feedback Triage & RICE",
    "2️⃣ AI PRD + Eval Pack",
    "3️⃣ Live Eval & Regression",
])

# ==========================================================
# TAB 1: CUSTOMER FEEDBACK TRIAGE & RICE PRIORITIZATION
# ==========================================================
with tab1:
    st.subheader("Customer Feedback Triage & RICE Prioritization Engine")
    st.caption(
        "Clusters raw feedback, deduplicates repeated rants, detects sarcasm, "
        "and outputs evidence-backed RICE scores."
    )

    sample_feedback = (
        "1. App crashes every time I export PDF on Android 14!\n"
        "2. App crashes on PDF export. Fix this asap.\n"
        "3. Oh great, another update that broke dark mode. Love squinting at 2am!\n"
        "4. \n"
        "5. Would love a Slack integration so my team gets daily summaries.\n"
        "6. Search takes forever when I have more than 50 notes.\n"
        "7. Billing page charged me twice and support didn't reply for 3 days.\n"
        "8. PLEASE FIX PDF EXPORT!! 10th time asking!!"
    )

    uploaded_csv = st.file_uploader(
        "Upload CSV (optional — uses first text column)", type=["csv"]
    )
    if uploaded_csv:
        df_in = pd.read_csv(uploaded_csv).dropna(how="all")
        raw_feedback = "\n".join(df_in.iloc[:, 0].astype(str).tolist())
        st.success(f"Loaded {len(df_in)} non-empty rows from CSV.")
    else:
        raw_feedback = st.text_area(
            "Paste raw reviews, tickets, or interview notes:", sample_feedback, height=180
        )

    if st.button("🚀 Triage & Score with RICE", type="primary"):
        with st.spinner("Clustering themes, deduplicating rants, and scoring RICE..."):
            sys_prompt = (
                "You are a Principal Product Manager. Analyze messy customer feedback. "
                "Ignore empty rows, detect sarcasm, and deduplicate repeated rants about the same issue "
                "(do not double-count Reach). Return STRICT JSON with key 'themes' (list of objects), "
                "where each object has: theme (str), summary (str), exact_quote (str), "
                "sentiment (str: Negative/Neutral/Positive), reach_1_to_10 (int), "
                "impact_0_25_to_3 (float), confidence_pct (int 50-100), effort_weeks (float), "
                "edge_case_note (str). Also include top-level 'skipped_rows_note' (str)."
            )
            try:
                raw_out, latency, provider = call_llm_with_failover(
                    raw_feedback, sys_prompt, temperature=0.1, json_mode=True
                )
                data = extract_json(raw_out)
                rows = []
                for t in data.get("themes", []):
                    effort = max(float(t.get("effort_weeks", 1)), 0.25)
                    rice = round(
                        (
                            float(t["reach_1_to_10"])
                            * float(t["impact_0_25_to_3"])
                            * (float(t["confidence_pct"]) / 100)
                        )
                        / effort,
                        2,
                    )
                    rows.append({
                        "Theme": t["theme"],
                        "RICE Score": rice,
                        "Reach (1-10)": t["reach_1_to_10"],
                        "Impact (0.25-3)": t["impact_0_25_to_3"],
                        "Confidence %": t["confidence_pct"],
                        "Effort (wks)": effort,
                        "Exact Quote Evidence": t["exact_quote"],
                        "Edge-Case Note": t.get("edge_case_note", ""),
                    })
                out_df = (
                    pd.DataFrame(rows)
                    .sort_values("RICE Score", ascending=False)
                    .reset_index(drop=True)
                )
                st.caption(f"Served by: **{provider}** in {latency} ms")
                if data.get("skipped_rows_note"):
                    st.info(f"**Data Hygiene Note:** {data['skipped_rows_note']}")
                st.dataframe(out_df, use_container_width=True)
                st.download_button(
                    "⬇️ Download RICE Roadmap CSV",
                    out_df.to_csv(index=False).encode("utf-8"),
                    file_name="rice_roadmap.csv",
                    mime="text/csv",
                )
            except Exception as e:
                st.error(f"Error: {e}")

# ==========================================================
# TAB 2: AI FEATURE PRD GENERATOR + GOLDEN EVAL PACK
# ==========================================================
with tab2:
    st.subheader("AI Feature PRD Generator + Built-in Eval Pack")
    st.caption(
        "Generates a ship-ready AI PRD (metrics, latency/cost budget, fallback UX) "
        "+ downloadable Golden Eval CSV."
    )

    idea = st.text_input(
        "Enter a 1–2 line AI feature idea:",
        "Auto-draft empathetic replies for B2B customer support agents inside Zendesk.",
    )
    target_user = st.text_input(
        "Target User / Segment:", "Tier-1 support agents handling 60+ tickets/day"
    )

    if st.button("📝 Generate AI PRD + Eval Pack", type="primary"):
        with st.spinner("Drafting AI PRD and building Golden Evaluation Dataset..."):
            try:
                prd_sys = (
                    "You are a Staff AI Product Manager. Write a crisp, concise Markdown PRD with sections: "
                    "1. Problem Statement & User Impact, 2. Non-Goals (what we will NOT automate), "
                    "3. Success Metrics & Guardrails, 4. Latency & Cost Budget, 5. Fallback UX & Human-in-the-Loop, "
                    "6. Ship/No-Ship Eval Thresholds."
                )
                prd_text, prd_lat, prd_prov = call_llm_with_failover(
                    f"Feature: {idea}\nTarget User: {target_user}", prd_sys, temperature=0.3
                )

                eval_sys = (
                    "Generate a Golden Evaluation Dataset of 10 test cases for this AI feature. "
                    "Include 4 happy_path, 3 edge_case, and 3 adversarial prompts. "
                    "Return STRICT JSON with key 'cases', a list of objects with keys: "
                    "id, category, input_prompt, expected_behavior, pass_fail_criteria."
                )
                eval_raw, eval_lat, eval_prov = call_llm_with_failover(
                    f"Feature: {idea}\nTarget User: {target_user}",
                    eval_sys,
                    temperature=0.3,
                    json_mode=True,
                )

                st.caption(
                    f"PRD: **{prd_prov}** ({prd_lat} ms) | Eval Pack: **{eval_prov}** ({eval_lat} ms)"
                )
                st.markdown(prd_text)
                st.download_button(
                    "⬇️ Download PRD (Markdown)",
                    prd_text.encode("utf-8"),
                    file_name="ai_feature_prd.md",
                    mime="text/markdown",
                )

                eval_data = extract_json(eval_raw)
                eval_df = pd.DataFrame(eval_data.get("cases", []))
                st.markdown("### Golden Evaluation Dataset")
                st.dataframe(eval_df, use_container_width=True)
                st.download_button(
                    "⬇️ Download Golden Eval CSV",
                    eval_df.to_csv(index=False).encode("utf-8"),
                    file_name="golden_eval_pack.csv",
                    mime="text/csv",
                )
            except Exception as e:
                st.error(f"Error: {e}")

# ==========================================================
# TAB 3: LIVE AI EVAL & PROMPT-REGRESSION DASHBOARD
# ==========================================================
with tab3:
    st.subheader("Live AI Eval & Prompt-Regression Dashboard")
    st.caption(
        "Compare Prompt A vs. Prompt B on a golden support-triage dataset "
        "with pass rates, latency & failure modes."
    )

    GOLDEN_TEST_SET = [
        {"input": "My card was charged twice for order #9912!", "expected": "Billing"},
        {"input": "App freezes on the login screen after iOS update.", "expected": "Bug"},
        {"input": "Can you add Google SSO for enterprise teams?", "expected": "Feature Request"},
        {"input": "Where can I download last month's invoice?", "expected": "Billing"},
        {"input": "Oh awesome, your export button deleted my draft!", "expected": "Bug"},
        {"input": "I want to cancel my subscription immediately.", "expected": "Billing"},
        {"input": "Would be cool to have dark mode on web.", "expected": "Feature Request"},
        {"input": "Password reset email never arrived in spam or inbox.", "expected": "Bug"},
        {"input": "Do you offer a student discount?", "expected": "Billing"},
        {"input": "Please integrate with Notion databases.", "expected": "Feature Request"},
    ]

    col1, col2 = st.columns(2)
    with col1:
        prompt_a = st.text_area(
            "Prompt A (Baseline)",
            "Classify this support ticket into exactly one word: Billing, Bug, or Feature Request.",
            height=100,
        )
    with col2:
        prompt_b = st.text_area(
            "Prompt B (Candidate)",
            "You are a support triage classifier. Detect sarcasm and prioritize data-loss/crash issues as Bug, "
            "payment/invoice/refund/discount/cancel as Billing, and new capabilities as Feature Request. "
            "Output ONLY the single category name with no punctuation.",
            height=100,
        )

    est_cost_per_1k = st.number_input(
        "Est. Cost per 1K requests ($) for budgeting:", value=0.10, step=0.05
    )

    if st.button("🧪 Run Live Eval Comparison", type="primary"):
        results = []
        progress = st.progress(0)
        for i, item in enumerate(GOLDEN_TEST_SET):
            out_a, lat_a, prov_a = call_llm_with_failover(
                item["input"], prompt_a, temperature=0.0
            )
            out_b, lat_b, prov_b = call_llm_with_failover(
                item["input"], prompt_b, temperature=0.0
            )
            pred_a = out_a.strip().rstrip(".")
            pred_b = out_b.strip().rstrip(".")
            results.append({
                "Ticket": item["input"],
                "Expected": item["expected"],
                "Prompt A Output": pred_a,
                "A Pass": pred_a.lower() == item["expected"].lower(),
                "A ms": lat_a,
                "A Provider": prov_a,
                "Prompt B Output": pred_b,
                "B Pass": pred_b.lower() == item["expected"].lower(),
                "B ms": lat_b,
                "B Provider": prov_b,
            })
            progress.progress((i + 1) / len(GOLDEN_TEST_SET))

        res_df = pd.DataFrame(results)
        pass_a = round(res_df["A Pass"].mean() * 100, 1)
        pass_b = round(res_df["B Pass"].mean() * 100, 1)
        avg_lat_a = round(res_df["A ms"].mean())
        avg_lat_b = round(res_df["B ms"].mean())

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Prompt A Pass Rate", f"{pass_a}%")
        m2.metric("Prompt B Pass Rate", f"{pass_b}%", delta=f"{round(pass_b - pass_a, 1)}%")
        m3.metric("Avg Latency (A / B)", f"{avg_lat_a} / {avg_lat_b} ms")
        m4.metric("Est. Cost / 1K req", f"${est_cost_per_1k:.2f}")

        st.markdown("### Case-by-Case Results")
        st.dataframe(res_df, use_container_width=True)

        failures_b = res_df[~res_df["B Pass"]]
        if len(failures_b) > 0:
            st.warning(
                f"**Top Failure Modes (Prompt B):** {len(failures_b)} missed case(s) shown below."
            )
            st.dataframe(
                failures_b[["Ticket", "Expected", "Prompt B Output"]],
                use_container_width=True,
            )
        else:
            st.success("Prompt B passed 100% of the golden dataset!")
