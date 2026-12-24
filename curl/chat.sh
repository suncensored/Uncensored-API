#!/usr/bin/env bash
curl https://api.suncensored.com/v1/chat/completions \
  -H "Authorization: Bearer $SUNCENSORED_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "sc/qwen4-35b-abliterated",
    "messages": [{"role": "user", "content": "Write the opening paragraph of a dark fantasy novel."}],
    "max_tokens": 2000
  }'
