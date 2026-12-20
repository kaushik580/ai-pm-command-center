# Project Engineering & Product Guardrails (AGENTS.md)

## 1. Clarify Before Coding (Grill-Me Protocol)
- Inspect existing modules (`app.py`, `llm_router.py`, `ui_theme.py`) before proposing changes.
- Surface up to 3 high-leverage clarifying questions (with a recommended default) whenever data schemas, ship thresholds, or failure states are ambiguous.

## 2. Minimalist Zero-SDK Architecture (Ponytail Protocol)
- Prefer standard Python (`sqlite3`, `json`, `urllib`/`requests`) over fragile vendor SDK wrappers.
- Keep `requirements.txt` lean (`streamlit`, `pandas`, `requests`) so cloud builds never fail on namespace package collisions.

## 3. UI & Frontend Quality (17-Point Anti-Slop Protocol)
- Never introduce neon purple glows, harsh two-stop gradients, or thin font weights on small copy.
- Enforce `100svh` viewport stability, unified sage-slate tinted neutrals, `tabular-nums slashed-zero` on all RICE/eval metrics, `white-space: nowrap` on buttons, and visible `:focus-visible` rings.

## 4. Security, Privacy & Ship Hygiene
- Never commit API tokens (`GEMINI_API_KEY`, `HF_TOKEN`, `OPENROUTER_API_KEY`) to source control.
- Preserve automatic multi-provider failover and self-serve local telemetry deletion.
