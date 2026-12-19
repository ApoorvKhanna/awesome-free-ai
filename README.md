<div align="center">

<img alt="awesome-free-ai: the largest hand-verified list of free AI APIs, models, coding agents and GPUs" src="assets/banner.png" width="100%">

<br/>

[![Verified free services](https://img.shields.io/badge/verified_free_services-143-6C5CE7?style=flat-square)](#-contents)
[![Free LLM APIs](https://img.shields.io/badge/free_LLM_APIs-95-6C5CE7?style=flat-square)](#-free-llm--chat-apis-95)
[![$0 model endpoints](https://img.shields.io/badge/$0_model_endpoints-110-00B894?style=flat-square)](models/README.md)
[![No card](https://img.shields.io/badge/no_credit_card-72-00B894?style=flat-square)](#-contents)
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

Every way to use AI for $0 in December 2026, in one place: **143 free services** in 7 categories, **95 of them free LLM APIs**, plus **110 model endpoints that cost $0** across 4 providers (checked live from each provider's own `/models` API).

Each row has the exact free offer, the **honest limits**, whether a card is needed, and a **proof link** to the provider's own page. Offers that ended this year are not listed.

| Symbol | Meaning |
|---|---|
| 🟢 Always free (64) | A permanent free tier or free models |
| 🔁 Renews (38) | Free credits that refill daily or monthly |
| 🎁 One-time (41) | Sign-up credit or trial. Good for testing, not for living on |
| ✅ / 💳 / ❔ | No card needed / card needed / not stated by the provider |

> **How the numbers work.** 110 endpoints (89 unique model names) are $0 to call. A further 542 are callable through providers that cover them with a free-credit balance, and we list those separately instead of counting them as "free".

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

| Provider | Free offer | Card |
|---|---|---|
| [OpenRouter](https://openrouter.ai) | Free plan: 25+ free models from 4 free providers, 50 requests/day, 20 requests/minute | ✅ |
| [Groq](https://console.groq.com) | Free plan with per-model limits, e.g. openai/gpt-oss-120b: 10 RPM, 100 RPD, 8K TPM, 200K TPD | ❔ |
| [NVIDIA NIM (build.nvidia.com)](https://build.nvidia.com) | Free access to NIM API endpoints for prototyping for NVIDIA Developer Program members | ❔ |
| [Google AI Studio (Gemini API)](https://aistudio.google.com) | Free tier: input and output free of charge on many models, e.g. Gemini 3.8 Flash, 3.5 Flash-Lite, Gemma 4 | ✅ |
| [Cloudflare Workers AI](https://dash.cloudflare.com/) | 10,000 Neurons per day at no charge on the Workers Free plan | ❔ |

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

| Section | Entries | Go |
|---|---|---|
| 🧠 Free LLM & chat APIs | **95** | [jump](#-free-llm--chat-apis-95) · [page](providers/llm.md) |
| 👨‍💻 Free coding agents & IDEs | **11** | [jump](#-free-coding-agents--ides-11) · [page](providers/coding.md) |
| 🎨 Image, video & voice APIs | **8** | [jump](#-image-video--voice-apis-8) · [page](providers/media.md) |
| 🧬 Embeddings & rerank | **3** | [jump](#-embeddings--rerank-3) · [page](providers/embed.md) |
| 🔎 Search & scraping for agents | **9** | [jump](#-search--scraping-for-agents-9) · [page](providers/search.md) |
| ⚡ Free GPUs & notebooks | **4** | [jump](#-free-gpus--notebooks-4) · [page](providers/gpu.md) |
| 💻 Run it locally (unlimited) | **13** | [jump](#-run-it-locally-unlimited-13) · [page](providers/local.md) |

## 🧠 Free LLM & chat APIs (95)

| Service | Type | What you get for $0 | OpenAI-compatible base URL | Limits (honest) | Card | Source |
|---|---|---|---|---|---|---|
| [**AI Horde**](https://aihorde.net) | 🟢 Always free | Free community-run image and text generation, usable anonymously with no account | `https://oai.aihorde.net/v1` | Queue-based; anonymous users get lower queue priority than registered free API keys; volunteer workers, no SLA | ✅ | [proof](https://github.com/Haidra-Org/AI-Horde) |
| [**BeatAPI**](https://beatapi.io) | 🟢 Always free | 3 models free for a limited time: DeepSeek V4.1 Flash, GLM 5.3 Flash, Hunyuan HY4 Flash | `https://api.beatapi.io/v1` | Limited time, may be withdrawn; 1 free request/min before first top-up; daily allowance can change | ❔ | [proof](https://beatapi.io/) |
| [**BlockRun**](https://blockrun.ai/free) | 🟢 Always free | 9 open-source models free, no key, no wallet, no signup | `https://blockrun.ai/api/v1` | 10 requests/minute and 100 requests/hour per IP; busy free models may be answered by another free model | ✅ | [proof](https://blockrun.ai/free) |
| [**Cohere**](https://cohere.com/) | 🟢 Always free | Trial API key, created automatically on sign-up; calls are free | — | 1,000 API calls/month, 20 requests/min; trial keys not permitted for production or commercial use | ❔ | [proof](https://docs.cohere.com/docs/rate-limits) |
| [**FreeInference**](https://freeinference.org) | 🟢 Always free | Free OpenAI- and Anthropic-compatible API with frontier open models, no credit card | `https://freeinference.org/v1` | Research/education focus; 18+ only; prompts and responses logged for research; quota not published | ✅ | [proof](https://freeinference.org) |
| [**Google AI Studio (Gemini API)**](https://aistudio.google.com) | 🟢 Always free | Free tier: input and output free of charge on many models, e.g. Gemini 3.8 Flash, 3.5 Flash-Lite, Gemma 4 | `https://generativelanguage.googleapis.com/v1beta/openai/` | Per-model RPM/TPM/RPD limits; free-tier content used to improve Google products; some models have no free tier | ✅ | [proof](https://ai.google.dev/gemini-api/docs/pricing) |
| [**Groq**](https://console.groq.com) | 🟢 Always free | Free plan with per-model limits, e.g. openai/gpt-oss-120b: 10 RPM, 100 RPD, 8K TPM, 200K TPD | `https://api.groq.com/openai/v1` | Free plan limits are lower than Developer plan; limits vary by model and are listed per model | ❔ | [proof](https://console.groq.com/docs/rate-limits) |
| [**iFlytek Spark Lite**](https://www.xfyun.cn/doc/spark/HTTP调用文档.html) | 🟢 Always free | Spark Lite model supports free use; free quota can be claimed on the product page | `https://spark-api-open.xf-yun.com/v1` | Quota amount not published | ❔ | [proof](https://www.xfyun.cn/doc/spark/HTTP%E8%B0%83%E7%94%A8%E6%96%87%E6%A1%A3.html) |
| [**Kado**](https://kado.so/) | 🟢 Always free | Permanent $0 ad-funded LLM API (Managed Free), no paid tier | `https://api.kado.so/v1` | No card; email verification needed; Sandbox tier allows 5 daily users, dev/testing only; ad-funded | ✅ | [proof](https://kado.so/docs/products/llm) |
| [**Kilo AI Gateway**](https://kilo.ai) | 🟢 Always free | Free models via Kilo Gateway, including Auto Free (kilo-auto/free) router | `https://ai-gateway.kilo.ai/api/v1` | Free models may be rate limited upstream; Auto Free may route to providers that log and train on prompts | ❔ | [proof](https://kilo.ai/docs/getting-started/using-kilo-for-free) |
| [**KRAFTON Raon**](https://raon.krafton.ai/en/) | 🟢 Always free | API access free for a limited time to celebrate the model release | `https://raon-api.krafton.ai/v1` | Sign-up required for API; per-user token and request limits may apply; future charges not announced | ❔ | [proof](https://raon.krafton.ai/en/) |
| [**LLM.kiwi**](https://llm.kiwi/pricing) | 🟢 Always free | Free plan at EUR 0.00 for the OpenAI-compatible API, no card | `https://api.llm.kiwi/v1` | Baseline rate limits, exact numbers not published on pricing page; Pro is EUR 29.99/month | ✅ | [proof](https://llm.kiwi/pricing) |
| [**Logfare**](https://logfare.ai) | 🟢 Always free | Free LLM inference with fair-use limits, no credit card | `https://logfare.ai/v1` | Logs every request (prompts, completions, metadata), may be used after PII scrubbing; 20/min, 2,500/day | ✅ | [proof](https://logfare.ai/) |
| [**Merkium**](https://www.merkium.nl/pricing) | 🟢 Always free | Current models available through the Merkium API at no charge | `https://chat.merkium.nl/api/v1` | Pricing may change; free tier 30 requests per minute per API key, one request every 2 seconds | ❔ | [proof](https://www.merkium.nl/pricing) |
| [**Mixlayer**](https://docs.mixlayer.com/credits-and-limits) | 🟢 Always free | Free model qwen/qwen3.5-4b-free at $0.00 per 1M input and output tokens | `https://mixlayer.ai/v1` | Free models do not require prepaid credit; free-model rate limits not published | ❔ | [proof](https://mixlayer.com/pricing) |
| [**ModelScope API-Inference**](https://modelscope.cn) | 🟢 Always free | Free API-Inference calls on open models for registered users; limits adjust dynamically | `https://api-inference.modelscope.cn/v1/` | Needs Alibaba Cloud account binding and real-name verification; non-commercial; single-concurrency target | ✅ | [proof](https://www.modelscope.cn/docs/model-service/API-Inference/limits) |
| [**NLP Cloud**](https://nlpcloud.com/) | 🟢 Always free | Free plan at $0 to test the models, no credit card | — | Throughput very limited; 2 parallel requests; free-plan request rate marked Variable | ✅ | [proof](https://nlpcloud.com/pricing.html) |
| [**Nous Portal**](https://portal.nousresearch.com) | 🟢 Always free | Free model in catalog: Upstage Solar Mini 4.5 (free), priced FREE | `https://inference-api.nousresearch.com/v1` | Free-model rate limits not published; other models are paid per token or discounted | ❔ | [proof](https://portal.nousresearch.com/models) |
| [**NVIDIA NIM (build.nvidia.com)**](https://build.nvidia.com) | 🟢 Always free | Free access to NIM API endpoints for prototyping for NVIDIA Developer Program members | `https://integrate.api.nvidia.com/v1` | For prototyping and development, not production; production needs NVIDIA AI Enterprise license | ❔ | [proof](https://docs.api.nvidia.com/nim/docs/product) |
| [**OpenRouter**](https://openrouter.ai) | 🟢 Always free | Free plan: 25+ free models from 4 free providers, 50 requests/day, 20 requests/minute | `https://openrouter.ai/api/v1` | Free models end in :free; daily cap rises to 1,000 requests after purchasing at least 10 credits all time | ✅ | [proof](https://openrouter.ai/pricing) |
| [**OpenTyphoon (Typhoon API)**](https://opentyphoon.ai) | 🟢 Always free | Typhoon API is free to use (research showcase); free API key from the playground | `https://api.opentyphoon.ai/v1` | Rate limited: 5 RPS / 200 RPM for chat models, 2 RPS / 20 RPM for OCR; usage data collected | ❔ | [proof](https://docs.opentyphoon.ai/en/faq/) |
| [**OVHcloud AI Endpoints**](https://endpoints.ai.cloud.ovh.net) | 🟢 Always free | Anonymous access without an API key works; 13 of 33 catalog models are priced at $0 (e.g. whisper-large-v3) | `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1` | Anonymous: 2 requests/min per IP and per model; most LLMs priced; anonymous billing of paid models not stated | ✅ | [proof](https://docs.ovhcloud.com/en/guides/public-cloud/ai-machine-learning/ai-endpoints-getting-started) |
| [**PLaMo API (Preferred Networks)**](https://docs.plamo.preferredai.jp/en/pricing) | 🟢 Always free | plamo-3.0-fin-beta has no token charge on any plan; plamo-3.0-translate-trial is 0 yen until January 31, 2027 | `https://api.platform.preferredai.jp/v1` | Free plan stores inputs and outputs and uses them for training; quotas not published on this page | ❔ | [proof](https://docs.plamo.preferredai.jp/en/pricing) |
| [**Plugsky**](https://plugsky.com/) | 🟢 Always free | Free plan at $0: 500 requests/day and 250K tokens/day (100 / 50K for new accounts) | `https://api.plugsky.com/v1` | No card; Micro and Lite models only; 32K input / 2K output; 2 concurrent (1 new), 30 RPM | ✅ | [proof](https://plugsky.com/pricing) |
| [**Requesty**](https://requesty.ai/) | 🟢 Always free | Free models with 200 requests per day | `https://router.requesty.ai/v1` | No credit card, no trial expiry; only free models on the free tier | ✅ | [proof](https://www.requesty.ai/free-models) |
| [**Routeway**](https://routeway.ai/) | 🟢 Always free | Free models (IDs ending in :free) cost $0.00 for all tokens | `https://api.routeway.ai/v1` | 200 requests/day, resets 00:00 UTC; RPM listed as 20 (FAQ) and 5 (rate limits page); dev/testing only, no SLA | ❔ | [proof](https://docs.routeway.ai/getting-started/models.md) |
| [**SEA-LION API**](https://docs.sea-lion.ai/guides/inferencing/api) | 🟢 Always free | Free SEA-LION API for proof-of-concept development (Trial API Key) | `https://api.sea-lion.ai/v1` | 10 requests per minute per user; no limit increases on free POC tier; not for production | ❔ | [proof](https://docs.sea-lion.ai/overview/readme/faq.md) |
| [**SenseNova (SenseTime)**](https://www.sensenova.cn/token-plan) | 🟢 Always free | Free public-beta plan at CNY 0/month with SenseNova 6.9 Flash and U1.6 Lite | — | Public beta, limited-time capacity release; paid tiers coming soon; usage limits not published | ❔ | [proof](https://www.sensenova.cn/token-plan) |
| [**SiliconFlow**](https://www.siliconflow.cn/pricing) | 🟢 Always free | Several models are free (e.g. GLM-Z1-9B, Hunyuan-MT-7B, bge-m3, Kolors, SenseVoiceSmall) | `https://api.siliconflow.cn/v1` | New users usually also get sign-up credit (amount not stated); free-model rate limits not published | ❔ | [proof](https://www.siliconflow.cn/pricing) |
| [**Tinker (Thinking Machines Lab)**](https://thinkingmachines.ai/tinker/pricing/) | 🟢 Always free | Free-tier model ID for Inkling 2 Mini priced at $0.00 for prefill, sample and train | `https://tinker.thinkingmachines.dev/services/tinker-prod/oai/api/v1` | 64K context limit on the free tier; subject to rate limits, exact limits not published | ❔ | [proof](https://thinkingmachines.ai/tinker/pricing/) |
| [**Together AI**](https://www.together.ai) | 🟢 Always free | One model priced Free on the price list: Ternary Bonsai 27B | `https://api.together.ai/v1` | Only this model is listed as Free; all other models are paid per token | ❔ | [proof](https://www.together.ai/pricing) |
| [**Vaaya**](https://vaaya.ai/free-llm-api?utm_source=github&utm_medium=list&utm_campaign=free-llm-api&utm_content=khairallah) | 🟢 Always free | GPT-OSS 120B, DeepSeek V4 Flash, Gemma 4 26B and GPT-OSS 20B: 200,000 tokens/day and 30 RPM per account, shared across models. Also 5,000 speech characters, 30 transcription minutes and 1,000,000 embedding tokens a day | `https://vaaya.ai/api/llm/v1` | One key per GitHub account at least 90 days old; resets at midnight IST; not available in mainland China | ✅ | [proof](https://vaaya.ai/free-llm-api) |
| [**Z.ai (Zhipu GLM) Flash models**](https://z.ai) | 🟢 Always free | Three models priced Free: GLM-4.7-Flash, GLM-4.5-Flash and GLM-4.6V-Flash | `https://api.z.ai/api/paas/v4/` | Only these Flash models are free; others are paid (Limited-time Free applies to cached input storage only) | ❔ | [proof](https://docs.z.ai/guides/overview/pricing) |
| [**Zhipu BigModel (China)**](https://docs.bigmodel.cn/cn/guide/start/model-overview) | 🟢 Always free | Free models incl. GLM-4.7-Flash, GLM-4.5-Flash, GLM-4-Flash-250414, GLM-4.6V-Flash, CogView-3-Flash | `https://open.bigmodel.cn/api/paas/v4` | Concurrency limits per model and account tier; exact free-model limits not published | ❔ | [proof](https://docs.bigmodel.cn/cn/guide/start/model-overview) |
| [**Aion Labs**](https://www.aionlabs.ai/pricing/) | 🔁 Renews | Free Tier ($0) with a daily credit allowance for agent jobs, the API and browser chat | `https://api.aionlabs.ai/v1` | Payment card is verified to activate the free tier (never charged); credit amount not published | 💳 | [proof](https://www.aionlabs.ai/pricing/) |
| [**AMD Radeon Cloud (Token Factory)**](https://developer.amd.com.cn/radeon/tokenfactory) | 🔁 Renews | Token Factory hosted models are free via an OpenAI-compatible API, no credits spent | `https://developer.amd.com.cn/radeon/api/v1` | RPM and concurrency limits; daily points cap resets 00:00 Beijing time; trial/dev use, not production | ❔ | [proof](https://amd-aim.github.io/radeon-cloud-docs/guides/token-factory/) |
| [**AnyAPI**](https://anyapi.ai/pricing) | 🔁 Renews | Free plan: 100K ANY Tokens per day with access to free models | `https://api.anyapi.ai/v1` | No credit card required; limited API calls; community support | ✅ | [proof](https://anyapi.ai/pricing) |
| [**AxForge**](https://axforge.ai/) | 🔁 Renews | 3M free serverless tokens every 30 days for every new account | `https://api.axforge.ai/v1` | Card check required (nothing charged); EU-hosted | 💳 | [proof](https://axforge.ai/) |
| [**BazaarLink**](https://bazaarlink.ai/free) | 🔁 Renews | 6 free models, no credit card required | `https://api.bazaarlink.ai/v1` | No credit: 10 RPM, 60 weighted units/day shared across free models; with credit 20 RPM/120; resets 00:00 UTC | ✅ | [proof](https://bazaarlink.ai/free) |
| [**Bytez**](https://docs.bytez.com/model-api/docs/billing) | 🔁 Renews | Free plan: $1 in free credits, refreshed every 4 weeks | `https://api.bytez.com/models/v2/openai/v1` | Open models up to 7B; 1 concurrent request (open models); credits expire 4 weeks after grant | ❔ | [proof](https://docs.bytez.com/model-api/docs/billing) |
| [**CheapLLM**](https://cheapllm.shop/) | 🔁 Renews | 25,000 input + 2,000 output tokens/hour on deepseek-v4.1-flash-1017; qwen4-35b-a3b free, no hourly limit | — | Free tier refills hourly; deepseek-v4.1-flash-1214 is paid only; no card; requests may queue when busy | ✅ | [proof](https://cheapllm.shop/) |
| [**Cloudflare Workers AI**](https://developers.cloudflare.com/workers-ai/) | 🔁 Renews | 10,000 Neurons per day at no charge on the Workers Free plan | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1` | Resets daily at 00:00 UTC; above 10,000 Neurons/day needs Workers Paid plan; some models require paid billing | ✅ | [proof](https://developers.cloudflare.com/workers-ai/platform/pricing/) |
| [**Cloudflare Workers AI**](https://dash.cloudflare.com/) | 🔁 Renews | 10,000 Neurons per day at no charge on the Workers Free plan | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1` | Resets daily at 00:00 UTC; above the free allocation you must upgrade to Workers Paid; standard limit 20 RPM | ❔ | [proof](https://developers.cloudflare.com/workers-ai/platform/pricing/) |
| [**Cohere**](https://dashboard.cohere.com) | 🔁 Renews | Free trial API key, limited to 1,000 API calls a month | `https://api.cohere.ai/compatibility/v1` | Trial keys are rate limited (e.g. 20 req/min on Chat) and not permitted for production or commercial purposes | ✅ | [proof](https://docs.cohere.com/docs/rate-limits) |
| [**Gonka Broker**](https://gonkabroker.com) | 🔁 Renews | At least 1M tokens per month on any model, renewed every calendar month | `https://proxy.gonkabroker.com/v1` | No credit card; sign-up mentions adding a card for paid use; free tokens spent first if you top up | ✅ | [proof](https://gonkabroker.com) |
| [**IBM watsonx.ai (Lite plan)**](https://www.ibm.com/products/watsonx-ai/pricing) | 🔁 Renews | Free plan: up to 300,000 foundation model tokens per month | — | Free plan also lists up to 20 CUH per month; card requirement not stated on pricing page | ❔ | [proof](https://www.ibm.com/products/watsonx-ai/pricing) |
| [**Inferbase**](https://inferbase.ai) | 🔁 Renews | 5,000 requests a month free | `https://api.inferbase.ai/v1` | No card; gateway that routes across models | ✅ | [proof](https://inferbase.ai) |
| [**Inpherio**](https://inpherio.co.uk/) | 🔁 Renews | Models badged Free* at no cost: per-model hourly limit (up to 20 calls/hour) and 25 free calls a day total | — | Verified email required, no card; free models can change; paid traffic gets priority | ✅ | [proof](https://inpherio.co.uk/) |
| [**Kiosapi.id**](https://kiosapi.id/pricing) | 🔁 Renews | 3 models marked Gratis (Gemma 4 26B, SEA-LION 27B, GLM-4.7 Flash) within a daily quota | `https://api.kiosapi.id/v1` | Daily quota size not published; prepaid Rupiah balance for paid models | ❔ | [proof](https://kiosapi.id/pricing) |
| [**LLMTR**](https://llmtr.com/en/terms) | 🔁 Renews | Several $0 models (Nemotron 3 Ultra, Qwen3.8 27B free, Nemotron 3.5 Super VL free) with daily quota | — | Daily quota size not published; some free models limited-time (Muse Ember free until 16 Dec 2026) | ❔ | [proof](https://llmtr.com/llms-full.txt) |
| [**MegaNova AI**](https://docs.meganova.ai/tiers) | 🔁 Renews | Tier 1 free registration: 50 free requests per day on selected models (Manta Mini, Manta Flash and others) | — | No credit card; free quota resets daily at 00:00 UTC; higher tiers need deposits or spend | ✅ | [proof](https://docs.meganova.ai/free-model-quota) |
| [**Moark (Gitee AI)**](https://moark.com/docs/FAQ) | 🔁 Renews | 100 free API calls per day with the free trial access token | `https://api.moark.com/v1` | Models marked free need purchase of any resource pack (FAQ Q1); trial token capped at 100 calls/day | ❔ | [proof](https://moark.com/docs/FAQ) |
| [**Munito AI**](https://docs.munito.ai/pricing) | 🔁 Renews | Free tier with daily token caps: 2,000,000 tokens/day for some models, 4,000,000 for others | `https://api.munito.ai/inference/v1` | Verified phone number required; spare capacity only, lower priority; resets 00:00 UTC; 256K context | ❔ | [proof](https://docs.munito.ai/pricing) |
| [**NovAI**](https://aiapi-pro.com/free) | 🔁 Renews | 5 free Chinese models, 10 free-model calls a day, 5 requests per minute | `https://aiapi-pro.com/v1` | No credit card, deposit or phone; resets 00:00 UTC+8; cogvideox-flash capped at 5 free videos/day | ✅ | [proof](https://aiapi-pro.com/free/index.html) |
| [**OpenAI API data-sharing program**](https://platform.openai.com) | 🔁 Renews | Daily complimentary tokens on API traffic shared with OpenAI (1M/day for Launch and Grow tiers) | `https://api.openai.com/v1` | Opt-in data sharing required; only eligible orgs; positive account balance needed; excludes tool use | ❔ | [proof](https://help.openai.com/en/articles/10306912-sharing-feedback-evaluation-and-fine-tuning-data-and-api-inputs-and-outputs-with-openai) |
| [**OrcaRouter**](https://www.orcarouter.ai/) | 🔁 Renews | Models with -free suffix at $0; accounts that never topped up get 10 requests/min and 50 requests/day | — | Prompt-size cap on lowest tier (not published); free lineup rotates; higher limits after $20 lifetime spend | ✅ | [proof](https://docs.orcarouter.ai/routing/free-models) |
| [**Sail Research**](https://docs.sailresearch.com/pricing) | 🔁 Renews | $5 per month in free credits on the Free plan | — | Payment method must be attached to get the credits | 💳 | [proof](https://docs.sailresearch.com/pricing) |
| [**Sakura AI Engine**](https://ai.sakura.ad.jp/sakura-ai/ai-engine/) | 🔁 Renews | Free foundation-model plan with a monthly free request allowance | `https://api.ai.sakura.ad.jp` | gpt-oss-120b: up to 3,000 requests per month on the free plan; free allowance resets the next month | ❔ | [proof](https://ai.sakura.ad.jp/sakura-ai/ai-engine/) |
| [**Synap**](https://synap402.com) | 🔁 Renews | qwen3-coder-30b free: 100,000 tokens and 50 requests/day on day one, then 30,000 tokens and 25 requests/day | `https://synap402.com/v1` | Google or email sign-in; 10/min per key; resets 00:00 UTC; other models need credits; no card to start | ✅ | [proof](https://synap402.com/docs) |
| [**Tencent EdgeOne Makers Models**](https://pages.edgeone.ai/document/limits-and-quotas) | 🔁 Renews | Free Edition includes a free quota for built-in models through the Models gateway | — | 500,000 tokens per month; 300 seconds max runtime per request | ❔ | [proof](https://pages.edgeone.ai/document/limits-and-quotas) |
| [**Token Harbor**](https://tokenharbor.ai) | 🔁 Renews | Free $0 plan: free allowance on a rolling 7-day period (DeepSeek V4.1 Flash, MiMo V2.6 Flash) | — | Allowance size not published; no card; free routes need opt-in; free-route prompts may be kept or trained on | ✅ | [proof](https://tokenharbor.ai/pricing) |
| [**Vercel AI Gateway**](https://vercel.com/ai-gateway) | 🔁 Renews | $5 of free AI Gateway credits per month on free tier eligible models | `https://ai-gateway.vercel.sh/v1` | Only a subset of models, with lower per-model rate limits; monthly free credit stops once you buy credits | ✅ | [proof](https://vercel.com/docs/ai-gateway/pricing) |
| [**VLM Run Gateway**](https://docs.vlm.run/gateway/rate-limits) | 🔁 Renews | Anonymous use without a key: 100 requests/day and $2.00 spend cap per client IP per day | `https://gateway.vlm.run/v1/openai` | 10/min and 30/hr anonymous limits; API key calls are billed to your organization | ✅ | [proof](https://docs.vlm.run/gateway/authentication) |
| [**Zro (MoonMath)**](https://zro.moonmath.ai) | 🔁 Renews | Free daily usage on DeepSeek V4.1 Flash, resets every day | `https://zro.moonmath.ai/v1` | Daily amount not published; free-allowance requests may have content and logs retained | ❔ | [proof](https://zro.moonmath.ai/pricing) |
| [**AI21 Studio**](https://studio.ai21.com) | 🎁 One-time | Free trial: $10 credits for 7 days, no credit card needed | — | Trial expires after 7 days; then pay as you go | ✅ | [proof](https://www.ai21.com/pricing/) |
| [**AIHubMix (free models)**](https://aihubmix.com) | 🎁 One-time | 84 free ($0) models; every new account gets 10 trial calls total, no card | `https://aihubmix.com/v1` | Daily quotas (100 requests, 1M tokens/day, 10/min) only after a one-time $1 top-up; trial calls never expire | ✅ | [proof](https://aihubmix.com/models/free) |
| [**Alibaba Cloud Model Studio (Qwen)**](https://www.alibabacloud.com/en/product/modelstudio) | 🎁 One-time | Free quota for new users, typically 1,000,000 tokens per model | `https://{WorkspaceId}.ap-southeast-1.maas.aliyuncs.com/compatible-mode/v1` | Valid 90 days from activation; Singapore region only; covers real-time inference only; then pay as you go | ❔ | [proof](https://www.alibabacloud.com/help/en/model-studio/new-free-quota) |
| [**AMD Token Lab**](https://developer.amd.com/member-perks/) | 🎁 One-time | 5 complimentary Token Lab points for AMD AI Developer Program members | — | Requires joining the free AMD AI Developer Program; points expire 30 days after activation | ❔ | [proof](https://developer.amd.com/cloud-credit/) |
| [**Baidu Qianfan**](https://cloud.baidu.com/product/qianfan.html) | 🎁 One-time | New users get 1 million free tokens each on 17 listed models (ERNIE, DeepSeek, Kimi-K2, Qwen3, bge) | `not published` | Valid 3 months; only offsets online inference of preset models, not batch inference | ❔ | [proof](https://cloud.baidu.com/doc/qianfan/s/Imi2rpirg) |
| [**Berget AI**](https://berget.ai/) | 🎁 One-time | Trial plan includes EUR 5 in free starting credits | `https://api.berget.ai` | After the starting credits, an active plan from EUR 25/month is needed; standard rate limits | ❔ | [proof](https://berget.ai/en/pricing) |
| [**BF16**](https://bf16.ai/) | 🎁 One-time | $0.20 free credit on sign-up | `https://api.bf16.ai/v1` | No card; free plan allows 3 concurrent requests and 180 requests/min | ✅ | [proof](https://bf16.ai/) |
| [**Cerebras**](https://cerebras.ai/inference) | 🎁 One-time | One-time $5 promotional credit | — | Valid payment method required; credit expires 30 days after activation | 💳 | [proof](https://www.cerebras.ai/pricing) |
| [**Cerebras Inference**](https://cloud.cerebras.ai) | 🎁 One-time | One-time $5 free trial credits usable across all shared inference models | `https://api.cerebras.ai/v1` | Payment method required; credits expire 30 days after grant; no permanently free or renewing tier | 💳 | [proof](https://inference-docs.cerebras.ai/support/rate-limits) |
| [**Claude for Open Source**](https://claude.com/contact-sales/claude-for-oss) | 🎁 One-time | 6 months of free Claude Ultra for qualifying open-source maintainers and library authors | — | Application-based; subscription ends after 6 months | ❔ | [proof](https://claude.com/contact-sales/claude-for-oss) |
| [**Dahl Inference**](https://inference.dahl.global/) | 🎁 One-time | First 100 million tokens free (sign-up grant) | `https://inference.dahl.global/v1` | Free tokens expire after 7 consecutive days without a request | ❔ | [proof](https://inference.dahl.global/) |
| [**Fireworks AI**](https://fireworks.ai/) | 🎁 One-time | $1 starter credit | — | Without a payment method the account is suspended once the $1 credit is used | ❔ | [proof](https://docs.fireworks.ai/faq-new/billing-pricing/what-happens-when-i-finish-my-1-dollar-credit) |
| [**Google Vertex AI express mode (Gemini Enterprise Agent Platform)**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview) | 🎁 One-time | Express mode free tier for new Google Cloud users, up to 90 days within free-tier quotas | — | Only for @gmail.com accounts new to Google Cloud; no billing info needed; removed after enabling billing | ✅ | [proof](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview) |
| [**HPC-AI Model APIs**](https://www.hpc-ai.com/model-apis) | 🎁 One-time | $2 in free credits for all new users; $4 with invite code HPCAI-MAPI | — | One-time credits; invite-code bonus is first come, first served; then pay per token | ❔ | [proof](https://www.hpc-ai.com/model-apis) |
| [**Inception Labs**](https://www.inceptionlabs.ai/) | 🎁 One-time | One-time credit of 100 million free tokens for every new account | `https://api.inceptionlabs.ai/v1` | Shared across all models; Mercury API winds down after December 28, 2026 | ❔ | [proof](https://docs.inceptionlabs.ai/resources/faq.md) |
| [**Infercom (SambaNova EU)**](https://cloud.infercom.ai/plans) | 🎁 One-time | EUR 5 in free API credits on signup, no credit card required | `https://api.infercom.ai/v1` | Initial credits expire in 90 days | ✅ | [proof](https://cloud.infercom.ai/plans) |
| [**Infomaniak AI Services**](https://www.infomaniak.com/en/hosting/ai-services) | 🎁 One-time | Get 1M free credits, then pay as you go | `not published` | not published | 💳 | [proof](https://www.infomaniak.com/en/hosting/ai-services/prices) |
| [**Liquid AI Console API**](https://www.liquid.ai/api) | 🎁 One-time | Every new Liquid Console organization gets $2 in credit | `https://api.liquid.ai/openai/v1` | not published | ❔ | [proof](https://www.liquid.ai/api) |
| [**Novita AI**](https://novita.ai) | 🎁 One-time | Eligible trial credits for new accounts; amount not published | `https://api.novita.ai/openai` | LLM API is usage-based; trial credits cover usage only if eligible, per offer terms | ❔ | [proof](https://novita.ai/pricing) |
| [**Nscale**](https://docs.nscale.com/changelog/changelog) | 🎁 One-time | Every new account gets $5 free credit to experiment | `https://inference.api.nscale.com/v1` | One-time starter credit | ❔ | [proof](https://docs.nscale.com/changelog/changelog) |
| [**Public AI Inference Utility**](https://publicai.co/) | 🎁 One-time | Every new user account receives $2 of free starter credit | `https://api.publicai.co/v1` | Rate limits depend on plan tier (Free, Plus, Pro, Enterprise); exact free limits not published on this page | ❔ | [proof](https://platform.publicai.co/docs) |
| [**Qwen (Alibaba)**](https://bailian.console.alibabacloud.com/) | 🎁 One-time | New user free quota per model, typically 1 million tokens, valid 90 days | `https://{WorkspaceId}.ap-southeast-1.maas.aliyuncs.com/compatible-mode/v1` | Singapore region only for international site; complete account info; not reissued; then pay-as-you-go | ❔ | [proof](https://www.alibabacloud.com/help/en/model-studio/new-free-quota) |
| [**Regolo.ai**](https://regolo.ai) | 🎁 One-time | 30-day free trial with up to 1M tokens per day on all Core models | `https://api.regolo.ai/v1` | No credit card required; lighter rate limits; then pay-as-you-go or subscription | ✅ | [proof](https://regolo.ai/pricing/) |
| [**Replicate**](https://replicate.com) | 🎁 One-time | Select models can be run for free, but after a bit you are asked to set up billing | — | Free allowance amount not published; most models are billed by hardware time or tokens | ❔ | [proof](https://replicate.com/docs/topics/billing) |
| [**Sarvam AI**](https://dashboard.sarvam.ai) | 🎁 One-time | Rs 100 of free credits for every verified user on signup; credits never expire | — | Signup verification required; pay as you go after credits run out | ❔ | [proof](https://docs.sarvam.ai/api/getting-started/pricing) |
| [**Sarvam AI**](https://www.sarvam.ai/api-pricing) | 🎁 One-time | Rs 100 worth of free credits on signup | — | One-time; credits do not expire; then buy credits | ❔ | [proof](https://www.sarvam.ai/api-pricing) |
| [**SiliconFlow**](https://siliconflow.com) | 🎁 One-time | $1 in free credits to start | `https://api.siliconflow.com/v1` | One-time credit; the international pricing page lists no free models (some models are free on siliconflow.cn) | ❔ | [proof](https://www.siliconflow.com/pricing) |
| [**Tencent Cloud TokenHub**](https://www.tencentcloud.com/act/pro/tokenhub) | 🎁 One-time | One-time free trial quota of 1 million tokens for all language models, valid 1 year | `https://tokenhub-intl.tencentcloudmaas.com/v1` | Campaign valid until December 31, 2026; claiming freezes USD 30 (Hunyuan) or USD 10 balance per model | ❔ | [proof](https://www.tencentcloud.com/document/product/1300/80423) |
| [**Volcengine Ark (ByteDance Doubao)**](https://www.volcengine.com/product/ark) | 🎁 One-time | Free inference trial quota for new users after registering a Volcengine account | — | Amount per model not published; online inference only; China platform, real-name rules may apply | ❔ | [proof](https://docs.volcengine.com/docs/ark/free-inference-quota) |
| [**Voyage AI (embeddings & rerankers)**](https://docs.voyageai.com/docs/pricing) | 🎁 One-time | First 200 million tokens free per account on current embedding and rerank models | — | One-time; 50M for voyage-finance-2 and voyage-law-2; older models get no free tokens; not for Batch API | ❔ | [proof](https://docs.voyageai.com/docs/pricing) |
| [**Wallaby**](https://wallabytoken.com/pricing) | 🎁 One-time | $0.50 free trial credit on every new account | — | No credit card required; one-time | ✅ | [proof](https://wallabytoken.com/pricing) |

## 👨‍💻 Free coding agents & IDEs (11)

| Service | Type | What you get for $0 | Limits (honest) | Card | Source |
|---|---|---|---|---|---|
| [**Aider**](https://aider.chat) | 🟢 Always free | Free, open-source (Apache-2.0) terminal pair programmer | Bring your own model key or local model; model usage billed by provider | ✅ | [proof](https://github.com/Aider-AI/aider) |
| [**Cline**](https://cline.bot) | 🟢 Always free | Free, open-source agent for individual developers | You pay for model inference unless you use your own free keys or local models | ✅ | [proof](https://cline.bot/pricing) |
| [**Continue**](https://continue.dev) | 🟢 Always free | Free, open-source (Apache-2.0) coding agent for VS Code and JetBrains | Acquired by Cursor; repo no longer actively maintained and read-only; bring your own model | ✅ | [proof](https://continue.dev) |
| [**Crush**](https://github.com/charmbracelet/crush) | 🟢 Always free | Free terminal coding agent, source-available under FSL-1.1-MIT | Bring your own API key or local model; FSL license restricts competing commercial use | ✅ | [proof](https://github.com/charmbracelet/crush) |
| [**GitHub Copilot Free**](https://github.com/features/copilot) | 🟢 Always free | $0 plan: 2,000 code completions per month plus a monthly AI credits allowance | Monthly caps; models via auto selection only; no credit card required | ✅ | [proof](https://github.com/features/copilot/plans) |
| [**goose**](https://block.github.io/goose/) | 🟢 Always free | Free, open-source (Apache-2.0) AI agent for desktop and terminal | Bring your own model key or run local models | ✅ | [proof](https://goose-docs.ai) |
| [**Kilo Code**](https://kilo.ai) | 🟢 Always free | Free and open-source extensions and CLI; free models via Kilo Gateway (Auto Free) | Free models may be rate limited; Auto Free may route to providers that log prompts and use them for training | ✅ | [proof](https://kilo.ai/docs/getting-started/using-kilo-for-free) |
| [**OpenAI Codex CLI**](https://github.com/openai/codex) | 🟢 Always free | Free, open-source (Apache-2.0) coding agent that runs locally | Sign in with ChatGPT plan or use an API key; model usage billed by plan or provider | ❔ | [proof](https://github.com/openai/codex) |
| [**OpenCode**](https://opencode.ai) | 🟢 Always free | Open-source coding agent; free models included, no account needed to start | Free models are offered for a limited time; some have daily request limits or regional limits | ✅ | [proof](https://opencode.ai) |
| [**OpenHands**](https://github.com/OpenHands/OpenHands) | 🟢 Always free | Free, open-source (MIT) self-hosted developer agent | Bring your own model; optional paid OpenHands Cloud | ✅ | [proof](https://github.com/OpenHands/OpenHands) |
| [**Qwen Code**](https://github.com/QwenLM/qwen-code) | 🟢 Always free | Free, open-source (Apache-2.0) terminal coding agent | Tool is free; Qwen OAuth now needs a Plus or Pro subscription, otherwise bring your own API key or local model | ✅ | [proof](https://github.com/QwenLM/qwen-code) |

## 🎨 Image, video & voice APIs (8)

| Service | Type | What you get for $0 | Limits (honest) | Card | Source |
|---|---|---|---|---|---|
| [**Cartesia**](https://cartesia.ai) | 🟢 Always free | Free plan at $0/month: 20K credits per month plus $1 prepaid agents per month | Commercial use needs a paid plan from $5/month | ✅ | [proof](https://www.cartesia.ai/pricing) |
| [**ElevenLabs**](https://elevenlabs.io) | 🟢 Always free | Free plan at $0/month with 10k credits per month | Commercial license starts on Starter plan; free plan has limited concurrent requests | ✅ | [proof](https://elevenlabs.io/pricing) |
| [**AssemblyAI**](https://www.assemblyai.com) | 🎁 One-time | Free tier: up to 185 hours of pre-recorded and up to 333 hours of streaming transcription | No credit card required; free accounts limited to 5 parallel jobs | ✅ | [proof](https://www.assemblyai.com/pricing) |
| [**Deepgram**](https://deepgram.com) | 🎁 One-time | $200 free credit, then pay as you go | One-time credit; no credit card required; credit does not expire | ✅ | [proof](https://deepgram.com/pricing) |
| [**Gladia**](https://www.gladia.io) | 🎁 One-time | Start with 50 euro in free credits | One-time credit; pay as you go afterwards | ❔ | [proof](https://www.gladia.io/pricing) |
| [**Runware**](https://runware.ai) | 🎁 One-time | $2 in free credits for new users who sign up with a business email | Business email required; one-time credit | ❔ | [proof](https://runware.ai/pricing) |
| [**Speechmatics**](https://www.speechmatics.com) | 🎁 One-time | $100 in free credits on sign-up | Sign-up bonus credits last 12 months | ❔ | [proof](https://www.speechmatics.com/pricing) |
| [**Stability AI Platform**](https://platform.stability.ai) | 🎁 One-time | 25 free credits to get started (1 credit = $0.01) | One-time starting credits | ❔ | [proof](https://docs.stability.ai/pricing) |

## 🧬 Embeddings & rerank (3)

| Service | Type | What you get for $0 | OpenAI-compatible base URL | Limits (honest) | Card | Source |
|---|---|---|---|---|---|---|
| [**Jina AI (Embeddings, Reader, Reranker)**](https://jina.ai) | 🎁 One-time | New API keys get free tokens usable across all Jina models (amount not published) | `https://api.jina.ai/v1` | One-time token grant; Reader API also works free without a key at 20 RPM | ✅ | [proof](https://jina.ai/embeddings/) |
| [**Mixedbread**](https://www.mixedbread.com) | 🎁 One-time | $5 in one-time credits on the free Starter plan | — | No card required; credits do not renew; 100 queries/min; upgrade needed once credits run out | ✅ | [proof](https://www.mixedbread.com/pricing) |
| [**Voyage AI**](https://www.voyageai.com) | 🎁 One-time | First 200M tokens free per account on voyage-4 models; 50M on voyage-finance-2 and voyage-law-2 | — | One-time allowance per model, not monthly; older models get no free tokens; free tokens exclude Batch API | ❔ | [proof](https://docs.voyageai.com/docs/pricing) |

## 🔎 Search & scraping for agents (9)

| Service | Type | What you get for $0 | Limits (honest) | Card | Source |
|---|---|---|---|---|---|
| [**Browserbase**](https://www.browserbase.com) | 🟢 Always free | Free plan at $0/mo: 1 browser hour, 3 concurrent browsers, 3 agent runs, 1,000 search and fetch calls | 15 minutes per session; $5 in model tokens included; card requirement not stated | ❔ | [proof](https://www.browserbase.com/pricing) |
| [**Jina Reader (r.jina.ai)**](https://jina.ai/reader/) | 🟢 Always free | Reader API free for basic usage without an API key; new API keys get 10M free tokens | Without a key: 20 RPM per IP; free API key raises Reader to 500 RPM; key tokens are a one-time grant | ✅ | [proof](https://jina.ai/reader/) |
| [**SearXNG (self-hosted)**](https://docs.searxng.org) | 🟢 Always free | Free, open-source metasearch engine (AGPL-3.0) that you self-host | Self-hosted; you run and maintain the instance | ✅ | [proof](https://docs.searxng.org/) |
| [**Brave Search API**](https://brave.com/search/api/) | 🔁 Renews | Up to $20 in free calls every month ($5 monthly free credits per plan) | Card is requested to prevent abuse; prepaid credits, no subscription | 💳 | [proof](https://brave.com/search/api/) |
| [**Crawl4AI**](https://github.com/unclecode/crawl4ai) | 🔁 Renews | Open-source Apache-2.0 crawler, plus hosted cloud key with 1,000 free credits a month | Cloud key: no credit card required; self-hosted crawler needs your own infrastructure | ✅ | [proof](https://github.com/unclecode/crawl4ai) |
| [**Exa**](https://exa.ai) | 🔁 Renews | $10 of free credits per month plus a $10 sign-up bonus on the free Starter plan | No payment method required; about 2,500 Lite searches per month; 10 search QPS | ✅ | [proof](https://exa.ai/pricing) |
| [**Firecrawl**](https://www.firecrawl.dev) | 🔁 Renews | Free plan: 1,000 credits per month | No card required; 2 concurrent requests; low rate limits; about 500 searches or 1,000 pages | ✅ | [proof](https://www.firecrawl.dev/pricing) |
| [**Tavily**](https://tavily.com) | 🔁 Renews | 1,000 free API credits per month | No credit card required; credits reset on the first day of each month | ✅ | [proof](https://tavily.com/pricing) |
| [**Serper**](https://serper.dev) | 🎁 One-time | 2,500 free queries on sign-up | No credit card required; page does not state that free queries renew | ✅ | [proof](https://serper.dev/) |

## ⚡ Free GPUs & notebooks (4)

| Service | Type | What you get for $0 | Limits (honest) | Card | Source |
|---|---|---|---|---|---|
| [**Google Colab**](https://colab.research.google.com) | 🟢 Always free | Free of charge hosted notebooks with access to GPUs and TPUs | Resources not guaranteed or unlimited; usage limits fluctuate; idle or disallowed use can be terminated | ❔ | [proof](https://research.google.com/colaboratory/faq.html) |
| [**Hugging Face Spaces (ZeroGPU)**](https://huggingface.co/spaces) | 🔁 Renews | Use ZeroGPU Spaces free: 5 minutes of daily GPU quota for free accounts (2 min unauthenticated) | Gradio/Docker Space creation needs a paid plan, except 2 ZeroGPU Spaces for accounts in good standing | ❔ | [proof](https://huggingface.co/docs/hub/spaces-zerogpu) |
| [**Kaggle Notebooks**](https://www.kaggle.com/code) | 🔁 Renews | Free NVIDIA P100 or T4 GPUs and TPU v3-8 in notebooks | Weekly GPU quota of 30 hours, sometimes higher; 12 hour sessions; phone verification not stated on docs | ❔ | [proof](https://www.kaggle.com/docs/efficient-gpu-usage.md) |
| [**Modal**](https://modal.com) | 🔁 Renews | $30 per month of free compute credits on the Starter plan | Credits do not cover Model APIs, billed from the first token; card requirement not stated | ❔ | [proof](https://modal.com/pricing) |

## 💻 Run it locally (unlimited) (13)

| Service | Type | What you get for $0 | OpenAI-compatible base URL | Limits (honest) | Card | Source |
|---|---|---|---|---|---|---|
| [**ComfyUI**](https://www.comfy.org) | 🟢 Always free | Free open-source local app (GPL-3.0) for image, video, 3D and audio generation | — | Runs on your own hardware; big models can run with as little as 4GB VRAM + 8GB RAM | ✅ | [proof](https://github.com/comfyanonymous/ComfyUI) |
| [**GPT4All**](https://www.nomic.ai/gpt4all) | 🟢 Always free | Free, MIT-licensed desktop app for local LLMs with optional local API server | `http://localhost:4891/v1` | Runs on your hardware; API server listens on localhost only | ✅ | [proof](https://docs.gpt4all.io/gpt4all_api_server/home.html) |
| [**Jan**](https://jan.ai) | 🟢 Always free | Free, open-source desktop app with built-in OpenAI-compatible local API server | `http://127.0.0.1:1337/v1` | Runs on your hardware; works offline with local models | ✅ | [proof](https://docs.jan.ai/desktop/api-server) |
| [**KoboldCpp**](https://github.com/LostRuins/koboldcpp) | 🟢 Always free | Free, open-source (AGPL-3.0) single-file GGUF runner with web UI and API | `http://localhost:5001/v1` | Runs on your hardware, CPU or GPU | ✅ | [proof](https://github.com/LostRuins/koboldcpp) |
| [**LiteLLM**](https://docs.litellm.ai) | 🟢 Always free | Free open-source, self-hosted AI gateway to route and fail over across 100+ LLM providers | `http://localhost:4000` | Self-hosted; you still need each provider's own API key; some features need an Enterprise license | ✅ | [proof](https://github.com/BerriAI/litellm) |
| [**llama.cpp**](https://github.com/ggml-org/llama.cpp) | 🟢 Always free | Free, MIT-licensed C/C++ inference with OpenAI-compatible llama-server | — | Runs on your hardware; default server port is now 9931, not 8080 | ✅ | [proof](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) |
| [**LM Studio**](https://lmstudio.ai) | 🟢 Always free | Free desktop app that serves local models through an OpenAI-compatible local server | `http://localhost:1234/v1` | Runs on your hardware; free download of the app | ✅ | [proof](https://lmstudio.ai/docs/developer/openai-compat) |
| [**LocalAI**](https://localai.io) | 🟢 Always free | Free, MIT-licensed local AI engine for text, image, speech and video | `http://localhost:8080/v1` | Runs on your hardware, CPU or GPU | ✅ | [proof](https://localai.io/) |
| [**MLX LM (Apple Silicon)**](https://github.com/ml-explore/mlx-lm) | 🟢 Always free | Free, MIT-licensed Python package to run and fine-tune LLMs on Apple silicon, with HTTP server | `http://localhost:8080/v1` | Apple silicon only; server not recommended for production | ✅ | [proof](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/SERVER.md) |
| [**Ollama**](https://ollama.com) | 🟢 Always free | Free, MIT-licensed local model runner with local API server | `http://localhost:11434/v1` | Runs on your hardware; local API key is ignored | ✅ | [proof](https://docs.ollama.com/api/openai-compatibility) |
| [**Open WebUI**](https://openwebui.com) | 🟢 Always free | Free, self-hosted ChatGPT-style interface for Ollama and OpenAI-compatible APIs | — | Self-hosted; custom license requires preserving Open WebUI branding | ✅ | [proof](https://github.com/open-webui/open-webui) |
| [**vLLM**](https://docs.vllm.ai) | 🟢 Always free | Free, Apache-2.0 LLM serving engine with an OpenAI-compatible API server | `http://localhost:8000/v1` | Mainly targets GPUs; self-hosted | ✅ | [proof](https://docs.vllm.ai/en/latest/serving/online_serving/openai_compatible_server/) |
| [**whisper.cpp**](https://github.com/ggml-org/whisper.cpp) | 🟢 Always free | Free open-source (MIT) local speech-to-text using OpenAI Whisper models | — | Your own hardware; supports CPU-only inference; model files must be downloaded | ✅ | [proof](https://github.com/ggml-org/whisper.cpp) |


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
