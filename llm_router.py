import os
import time
import requests
import streamlit as st


def get_key(name: str) -> str:
    """Safely reads an API key from session state, Streamlit Secrets, or env vars."""
    if st.session_state.get(name):
        return str(st.session_state[name]).strip()
    try:
        if name in st.secrets:
            return str(st.secrets[name]).strip()
    except Exception:
        pass
    return os.environ.get(name, "").strip()


def _call_gemini_rest(api_key: str, prompt: str, system: str, temperature: float, json_mode: bool):
    """Calls Gemini over pure HTTPS REST without the google-genai SDK."""
    models_to_try = ["gemini-3.5-flash-lite", "gemini-3.8-flash", "gemini-2.5-flash"]
    last_err = None

    for model_id in models_to_try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_id}:generateContent"
        gen_config = {"temperature": temperature}
        if json_mode:
            gen_config["responseMimeType"] = "application/json"

        payload = {
            "system_instruction": {"parts": [{"text": system}]},
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": gen_config,
        }
        start = time.perf_counter()
        r = requests.post(
            url,
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": api_key,
            },
            json=payload,
            timeout=35,
        )
        if r.status_code == 404:
            last_err = f"{model_id} returned 404"
            continue
        r.raise_for_status()
        data = r.json()
        candidates = data.get("candidates", [])
        if not candidates:
            raise ValueError(f"No candidates returned from {model_id}")
        parts = candidates[0].get("content", {}).get("parts", [])
        text = "".join(p.get("text", "") for p in parts).strip()
        latency = round((time.perf_counter() - start) * 1000)
        return text, latency, f"Gemini REST ({model_id})"

    raise RuntimeError(last_err or "No accessible Gemini model found for this key")


def call_llm_with_failover(
    prompt: str,
    system: str,
    temperature: float = 0.2,
    json_mode: bool = False,
):
    """
    Zero-SDK Multi-Provider Failover Router:
    1. Google Gemini REST API
    2. Hugging Face Inference Router
    3. OpenRouter Free Router

    Returns: (response_text, latency_ms, provider_used)
    """
    gemini_key = get_key("GEMINI_API_KEY")
    hf_token = get_key("HF_TOKEN")
    openrouter_key = get_key("OPENROUTER_API_KEY")

    if not any([gemini_key, hf_token, openrouter_key]):
        raise RuntimeError(
            "No API keys configured. Add GEMINI_API_KEY, HF_TOKEN, or OPENROUTER_API_KEY in Secrets or Sidebar."
        )

    effective_system = (
        f"{system}\nIMPORTANT: Return ONLY a valid raw JSON object with no markdown fences or extra prose."
        if json_mode
        else system
    )
    errors = []

    # 1. PRIMARY: Google Gemini REST
    if gemini_key:
        try:
            return _call_gemini_rest(gemini_key, prompt, effective_system, temperature, json_mode)
        except Exception as e:
            errors.append(f"Gemini: {e}")

    # 2. BACKUP 1: Hugging Face Inference Providers
    if hf_token:
        for hf_model in ["openai/gpt-oss-120b:cheapest", "Qwen/Qwen2.5-72B-Instruct"]:
            try:
                start = time.perf_counter()
                r = requests.post(
                    "https://router.huggingface.co/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {hf_token}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "model": hf_model,
                        "messages": [
                            {"role": "system", "content": effective_system},
                            {"role": "user", "content": prompt},
                        ],
                        "temperature": temperature,
                    },
                    timeout=35,
                )
                r.raise_for_status()
                text = r.json()["choices"][0]["message"]["content"]
                latency = round((time.perf_counter() - start) * 1000)
                short_name = hf_model.split("/")[1].split(":")[0]
                return text, latency, f"Hugging Face ({short_name})"
            except Exception as e:
                errors.append(f"HF ({hf_model}): {e}")

    # 3. BACKUP 2: OpenRouter Free Router
    if openrouter_key:
        try:
            start = time.perf_counter()
            r = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {openrouter_key}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "https://github.com/ai-pm-command-center",
                    "X-Title": "AI PM Command Center",
                },
                json={
                    "model": "openrouter/free",
                    "messages": [
                        {"role": "system", "content": effective_system},
                        {"role": "user", "content": prompt},
                    ],
                    "temperature": temperature,
                },
                timeout=35,
            )
            r.raise_for_status()
            text = r.json()["choices"][0]["message"]["content"]
            latency = round((time.perf_counter() - start) * 1000)
            return text, latency, "OpenRouter (Free Router)"
        except Exception as e:
            errors.append(f"OpenRouter: {e}")

    raise RuntimeError("All configured providers failed:\n" + "\n".join(errors))


def check_provider_health() -> dict:
    """Runs lightweight REST health checks across all configured providers."""
    statuses = {}
    gemini_key = get_key("GEMINI_API_KEY")
    hf_token = get_key("HF_TOKEN")
    openrouter_key = get_key("OPENROUTER_API_KEY")

    if gemini_key:
        try:
            _, lat, prov = _call_gemini_rest(gemini_key, "Reply OK", "Be concise.", 0.0, False)
            statuses["Gemini REST"] = f"Online ({lat} ms • {prov.split('(')[1].rstrip(')')})"
        except Exception:
            statuses["Gemini REST"] = "Error / Rate Limited"
    else:
        statuses["Gemini REST"] = "Not Configured"

    if hf_token:
        try:
            r = requests.post(
                "https://router.huggingface.co/v1/chat/completions",
                headers={"Authorization": f"Bearer {hf_token}", "Content-Type": "application/json"},
                json={
                    "model": "openai/gpt-oss-120b:cheapest",
                    "messages": [{"role": "user", "content": "Reply OK"}],
                    "max_tokens": 5,
                },
                timeout=15,
            )
            statuses["Hugging Face"] = "Online" if r.status_code == 200 else f"HTTP {r.status_code}"
        except Exception:
            statuses["Hugging Face"] = "Error"
    else:
        statuses["Hugging Face"] = "Not Configured"

    if openrouter_key:
        try:
            r = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={"Authorization": f"Bearer {openrouter_key}", "Content-Type": "application/json"},
                json={
                    "model": "openrouter/free",
                    "messages": [{"role": "user", "content": "Reply OK"}],
                    "max_tokens": 5,
                },
                timeout=15,
            )
            statuses["OpenRouter"] = "Online" if r.status_code == 200 else f"HTTP {r.status_code}"
        except Exception:
            statuses["OpenRouter"] = "Error"
    else:
        statuses["OpenRouter"] = "Not Configured"

    return statuses
