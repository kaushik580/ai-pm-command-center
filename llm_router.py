import time
import requests
import streamlit as st
from google import genai
from google.genai import types


def get_key(name: str) -> str:
    """Safely reads a key from Streamlit Secrets or session state."""
    return st.secrets.get(name, "") or st.session_state.get(name, "")


def call_llm_with_failover(
    prompt: str,
    system: str,
    temperature: float = 0.2,
    json_mode: bool = False,
):
    """
    Automatic multi-provider failover router:
    1. Google Gemini (gemini-3.5-flash-lite)
    2. Groq (openai/gpt-oss-120b)
    3. OpenRouter (openrouter/free)

    Returns: (response_text, latency_ms, provider_used)
    """
    gemini_key = get_key("GEMINI_API_KEY")
    groq_key = get_key("GROQ_API_KEY")
    openrouter_key = get_key("OPENROUTER_API_KEY")

    errors = []

    # 1. PRIMARY: Google Gemini (3.5 Flash-Lite)
    if gemini_key:
        try:
            client = genai.Client(api_key=gemini_key)
            config = types.GenerateContentConfig(
                system_instruction=system,
                temperature=temperature,
                response_mime_type="application/json" if json_mode else "text/plain",
            )
            start = time.perf_counter()
            resp = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config=config,
            )
            latency = round((time.perf_counter() - start) * 1000)
            return resp.text, latency, "Gemini (3.5 Flash-Lite)"
        except Exception as e:
            errors.append(f"Gemini: {e}")

    # 2. BACKUP 1: Groq
    if groq_key:
        try:
            start = time.perf_counter()
            payload = {
                "model": "openai/gpt-oss-120b",
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": prompt},
                ],
                "temperature": temperature,
            }
            if json_mode:
                payload["response_format"] = {"type": "json_object"}
            r = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {groq_key}",
                    "Content-Type": "application/json",
                },
                json=payload,
                timeout=30,
            )
            r.raise_for_status()
            text = r.json()["choices"][0]["message"]["content"]
            latency = round((time.perf_counter() - start) * 1000)
            return text, latency, "Groq (GPT-OSS-120B)"
        except Exception as e:
            errors.append(f"Groq: {e}")

    # 3. BACKUP 2: OpenRouter Free Router
    if openrouter_key:
        try:
            start = time.perf_counter()
            payload = {
                "model": "openrouter/free",
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": prompt},
                ],
                "temperature": temperature,
            }
            r = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {openrouter_key}",
                    "Content-Type": "application/json",
                },
                json=payload,
                timeout=30,
            )
            r.raise_for_status()
            text = r.json()["choices"][0]["message"]["content"]
            latency = round((time.perf_counter() - start) * 1000)
            return text, latency, "OpenRouter (Free Router)"
        except Exception as e:
            errors.append(f"OpenRouter: {e}")

    if not any([gemini_key, groq_key, openrouter_key]):
        raise RuntimeError("No API keys found. Add at least one key in Streamlit Secrets or the sidebar.")

    raise RuntimeError("All configured LLM providers failed:\n" + "\n".join(errors))


def check_provider_health():
    """Tests each configured key with a tiny ping and returns status dict."""
    statuses = {}
    gemini_key = get_key("GEMINI_API_KEY")
    groq_key = get_key("GROQ_API_KEY")
    openrouter_key = get_key("OPENROUTER_API_KEY")

    if gemini_key:
        try:
            client = genai.Client(api_key=gemini_key)
            client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents="Reply with OK",
            )
            statuses["Gemini"] = "🟢 Online"
        except Exception:
            statuses["Gemini"] = "🔴 Error / Rate Limited"
    else:
        statuses["Gemini"] = "⚪ Not Set"

    if groq_key:
        try:
            r = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {groq_key}", "Content-Type": "application/json"},
                json={
                    "model": "openai/gpt-oss-120b",
                    "messages": [{"role": "user", "content": "Reply with OK"}],
                    "max_tokens": 5,
                },
                timeout=15,
            )
            statuses["Groq"] = "🟢 Online" if r.status_code == 200 else f"🔴 HTTP {r.status_code}"
        except Exception:
            statuses["Groq"] = "🔴 Error"
    else:
        statuses["Groq"] = "⚪ Not Set"

    if openrouter_key:
        try:
            r = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={"Authorization": f"Bearer {openrouter_key}", "Content-Type": "application/json"},
                json={
                    "model": "openrouter/free",
                    "messages": [{"role": "user", "content": "Reply with OK"}],
                    "max_tokens": 5,
                },
                timeout=15,
            )
            statuses["OpenRouter"] = "🟢 Online" if r.status_code == 200 else f"🔴 HTTP {r.status_code}"
        except Exception:
            statuses["OpenRouter"] = "🔴 Error"
    else:
        statuses["OpenRouter"] = "⚪ Not Set"

    return statuses
