"""Try free providers in order; fall back on rate limits. pip install openai"""
import os
from openai import OpenAI, RateLimitError, APIStatusError

PROVIDERS = [
    ("https://openrouter.ai/api/v1", "OPENROUTER_API_KEY", "openrouter/free"),
    ("https://api.groq.com/openai/v1", "GROQ_API_KEY", "openai/gpt-oss-120b"),
    ("https://integrate.api.nvidia.com/v1", "NVIDIA_API_KEY", "qwen/qwen4-35b-a3b"),
    ("http://localhost:11434/v1", None, "gpt-oss:20b"),  # local Ollama, never rate-limits
]

def ask(prompt: str) -> str:
    for base, env, model in PROVIDERS:
        key = os.getenv(env) if env else "ollama"
        if not key:
            continue
        try:
            r = OpenAI(base_url=base, api_key=key).chat.completions.create(
                model=model, messages=[{"role": "user", "content": prompt}])
            return f"[{base}] " + r.choices[0].message.content
        except (RateLimitError, APIStatusError) as e:
            print(f"skip {base}: {e.__class__.__name__}")
    raise SystemExit("all providers failed")

if __name__ == "__main__":
    print(ask("Give me one startup idea that only works because AI is free now."))
