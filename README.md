# AI PM Command Center (v2.0)

A zero-cost, production-minded **AI Product Management Suite** combining qualitative-to-quantitative prioritization, specification governance, and empirical prompt-regression testing—backed by a **Zero-SDK Multi-Provider Failover Router**.

## Why This Exists
Most AI portfolio apps are thin single-prompt wrappers that break on rate limits and lack measurable quality gates. **AI PM Command Center** demonstrates end-to-end AI PM execution:
1. **Customer Feedback Triage & RICE Engine:** Clusters messy reviews/CSV exports, detects sarcasm, deduplicates repeated rants so *Reach* isn't inflated, and outputs quote-backed RICE scores.
2. **AI Feature PRD + Stratified Golden Eval Pack:** Captures latency ceilings and human-in-the-loop governance tiers to generate a decision-ready PRD alongside a 10-case Golden Evaluation CSV (`happy_path`, `edge_case`, `adversarial`).
3. **Live AI Eval & Prompt-Regression Lab:** Benchmarks Baseline vs. Candidate prompts side-by-side with automated pass/fail release gates, latency tracking, and failure-mode inspection.
4. **Telemetry Audit Log & Ship Hygiene:** Logs inference latency and active failover providers to local SQLite with one-click self-serve data deletion.

## Architecture & Engineering Highlights
- **Ponytail Zero-SDK Failover (`llm_router.py`):** Calls Google Gemini (`v1beta` REST), Hugging Face Inference Router, and OpenRouter Free Router over pure HTTPS `requests`—eliminating SDK version conflicts and surviving `HTTP 429` free-tier rate limits seamlessly.
- **Open-Source SaaS UI + 17-Point Anti-Slop Audit (`ui_theme.py`):** Built with MIT Shadcn/Flowbite-inspired design tokens, `tabular-nums slashed-zero` alignment, WCAG AA contrast, and `prefers-reduced-motion` compliance.

## Quick Deploy (Streamlit Community Cloud)
1. Fork or push this repo to GitHub.
2. Connect the repo at `share.streamlit.io` with main file `app.py`.
3. In **Advanced settings → Secrets**, add one or more free API keys:
   
```toml
   GEMINI_API_KEY = "your_google_ai_studio_key"
   HF_TOKEN = "hf_your_huggingface_token"
   OPENROUTER_API_KEY = "sk-or-v1-your_openrouter_key"
