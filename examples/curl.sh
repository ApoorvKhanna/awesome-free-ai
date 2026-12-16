#!/usr/bin/env bash
# Same request, three free providers. Set the keys you have.
for p in "https://openrouter.ai/api/v1|$OPENROUTER_API_KEY|openrouter/free" \
         "https://api.groq.com/openai/v1|$GROQ_API_KEY|openai/gpt-oss-120b" \
         "https://integrate.api.nvidia.com/v1|$NVIDIA_API_KEY|qwen/qwen4-35b-a3b"; do
  IFS='|' read -r base key model <<< "$p"
  [ -z "$key" ] && continue
  curl -s "$base/chat/completions" -H "Authorization: Bearer $key" -H "Content-Type: application/json" \
    -d "{\"model\":\"$model\",\"messages\":[{\"role\":\"user\",\"content\":\"hi\"}]}" | head -c 400; echo
done
