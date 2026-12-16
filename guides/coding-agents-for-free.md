# 👨‍💻 Coding agents for $0

You don't need a $200/month plan to use an agent in your terminal or editor. Pair an open-source agent with a free key.

| Agent | Install | Point it at a free model |
|---|---|---|
| OpenCode | `npm i -g opencode-ai` | `/connect`, then pick OpenRouter or a free Zen model |
| Codex CLI | `npm i -g @openai/codex` | add a custom provider in `~/.codex/config.toml` (below) |
| Aider | `pip install aider-install && aider-install` | `aider --model openrouter/<model>:free` |
| Cline / Roo Code / Kilo Code | VS Code marketplace | Settings → API provider → OpenRouter, Groq or OpenAI-compatible |
| goose | see its README | `goose configure` → choose a provider |
| Ollama (offline) | `ollama pull gpt-oss:20b` | base URL `http://localhost:11434/v1` |

## Codex CLI with OpenRouter free models

```toml
# ~/.codex/config.toml
model = "openrouter/free"
model_provider = "openrouter"

[model_providers.openrouter]
name = "OpenRouter"
base_url = "https://openrouter.ai/api/v1"
env_key = "OPENROUTER_API_KEY"
```

Tip: free models are slower and rate-limited. Use them for chores (tests, refactors, docs) and keep a local model for long agent runs.
