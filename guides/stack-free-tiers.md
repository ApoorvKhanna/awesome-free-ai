# 🔁 Stack free tiers so you never hit a limit

Each free tier has a rate limit. Put several behind one OpenAI-compatible endpoint and fail over automatically.

## LiteLLM proxy (5 minutes)

```bash
pip install 'litellm[proxy]'
export OPENROUTER_API_KEY=...  GROQ_API_KEY=...  NVIDIA_API_KEY=...
litellm --config litellm.yaml   # serves http://localhost:4000/v1
```

```yaml
# litellm.yaml
model_list:
  - model_name: free
    litellm_params: { model: openrouter/openrouter/free, api_key: os.environ/OPENROUTER_API_KEY }
  - model_name: free
    litellm_params: { model: groq/openai/gpt-oss-120b, api_key: os.environ/GROQ_API_KEY }
  - model_name: free
    litellm_params: { model: nvidia_nim/qwen/qwen4-35b-a3b, api_key: os.environ/NVIDIA_API_KEY }
router_settings:
  routing_strategy: simple-shuffle
  num_retries: 3
```

Point any app at `http://localhost:4000/v1` with model `free`. When one provider returns 429, LiteLLM retries the next.

## Rules that keep you inside the limits

1. Retry 429s with backoff (1s, 2s, 4s), never in a tight loop.
2. Use small fast models for routing and classification, big ones only for the final answer.
3. Cache identical prompts. Free tiers count every call.
4. Keep one local model (Ollama) as the last fallback: it never rate-limits.
