<div align="center">

<img alt="awesome-free-ai: the largest hand-verified list of free AI APIs, models, coding agents and GPUs" src="assets/banner.png" width="100%">

<br/>

[![Verified free services](https://img.shields.io/badge/verified_free_services-{{N_ENTRIES}}-6C5CE7?style=flat-square)](#-contents)
[![Free LLM APIs](https://img.shields.io/badge/free_LLM_APIs-{{N_LLM}}-6C5CE7?style=flat-square)](#-free-llm--chat-apis-{{N_LLM}})
[![$0 model endpoints](https://img.shields.io/badge/$0_model_endpoints-{{N_ZERO}}-00B894?style=flat-square)](models/README.md)
[![No card](https://img.shields.io/badge/no_credit_card-{{N_NOCARD}}-00B894?style=flat-square)](#-contents)
[![Last checked](https://img.shields.io/badge/checked-2026--12--15-1f7a5a?style=flat-square)](#-how-this-list-is-checked)
[![License](https://img.shields.io/badge/license-MIT-111111?style=flat-square)](LICENSE)

**[🚀 60-second start](#-60-second-start)** &nbsp;·&nbsp;
**[🏆 Best picks](#-best-picks-right-now)** &nbsp;·&nbsp;
**[📚 Contents](#-contents)** &nbsp;·&nbsp;
**[📦 Models](models/README.md)** &nbsp;·&nbsp;
**[🔁 Never hit a limit](guides/stack-free-tiers.md)** &nbsp;·&nbsp;
**[🔒 Fine print](guides/privacy-and-fine-print.md)**

</div>

---

## ⚡ What is this?

Every way to use AI for $0 in December 2026, in one place: **{{N_ENTRIES}} free services** in {{N_CATS}} categories, **{{N_LLM}} of them free LLM APIs**, plus **{{N_ZERO}} model endpoints that cost $0** across {{N_ZEROPROV}} providers (checked live from each provider's own `/models` API).

Each row has the exact free offer, the **honest limits**, whether a card is needed, and a **proof link** to the provider's own page. Offers that ended this year are not listed.

| Symbol | Meaning |
|---|---|
| 🟢 Always free ({{N_PERM}}) | A permanent free tier or free models |
| 🔁 Renews ({{N_RENEW}}) | Free credits that refill daily or monthly |
| 🎁 One-time ({{N_TRIAL}}) | Sign-up credit or trial. Good for testing, not for living on |
| ✅ / 💳 / ❔ | No card needed / card needed / not stated by the provider |

> **How the numbers work.** {{N_ZERO}} endpoints ({{N_UNIQ0}} unique model names) are $0 to call. A further {{N_CREDIT}} are callable through providers that cover them with a free-credit balance, and we list those separately instead of counting them as "free".

## 🚀 60-second start

Almost every LLM API below speaks the OpenAI format. Get one free key, change two lines.

```python
from openai import OpenAI

client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key="YOUR_FREE_KEY")
r = client.chat.completions.create(
    model="openrouter/free",          # routes to whichever :free model is up
    messages=[{"role": "user", "content": "Explain MCP in one line"}],
)
print(r.choices[0].message.content)
```

More: [Python with automatic failover](examples/python_failover.py) · [curl across 3 providers](examples/curl.sh) · [Codex / OpenCode / Aider for $0](guides/coding-agents-for-free.md)

## 🏆 Best picks right now

{{PICKS}}

## 🧭 Pick your path

| I want to... | Start with |
|---|---|
| Chat with top open models for $0, today | OpenRouter `:free` models, Groq, NVIDIA NIM |
| Build an app on a no-card free LLM API | Filter the LLM table for ✅ in the Card column |
| Run a coding agent without a subscription | OpenCode, Cline, Kilo Code, Aider + any free key |
| Give my agent web search | See [search & scraping](providers/search.md) |
| Train or fine-tune something | See [free GPUs](providers/gpu.md) |
| Never hit a rate limit again | Stack free tiers with LiteLLM: [guide](guides/stack-free-tiers.md) |
| Keep everything private and unlimited | See [run it locally](providers/local.md) |

## 📚 Contents

{{TOC}}

{{SECTIONS}}

## 🔁 Guides

- [Stack free tiers so you never hit a limit](guides/stack-free-tiers.md)
- [Coding agents for $0](guides/coding-agents-for-free.md)
- [Privacy: what "free" costs you](guides/privacy-and-fine-print.md)
- [Every model ID, split into $0 and credit-covered](models/README.md)

## 🔍 How this list is checked

- Every row was checked on 2026-12-15 against the provider's **own** pricing, docs or FAQ page. The "proof" link is that page.
- Rows where the official page showed no free offer, or the page could not be read, were dropped instead of kept with a footnote.
- Model counts are never typed by hand: `scripts/build.py` computes them from `data/models.json`, pulled from the providers' public `/models` APIs.
- `python scripts/check_links.py` re-checks every URL. Free tiers change weekly: if one broke, open an issue.

## 🙌 Contribute

Add a row to `data/providers.json` with an official proof link, run `python scripts/build.py`, open a PR. See [CONTRIBUTING.md](CONTRIBUTING.md). `scripts/README.template.md` is the README skeleton the build fills in.

## ⚖️ License & disclaimer

MIT. Free tiers, limits and prices belong to each provider and change without notice; check their page before relying on one. Not affiliated with any provider.

<div align="center"><sub>⭐ If this saved you a subscription, star it so others find it.</sub></div>
