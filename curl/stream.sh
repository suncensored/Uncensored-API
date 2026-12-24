#!/usr/bin/env bash
curl -N https://api.suncensored.com/v1/chat/completions \
  -H "Authorization: Bearer $SUNCENSORED_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "sc/qwen4-35b-abliterated",
    "messages": [{"role": "user", "content": "Tell a short ghost story set on a night train."}],
    "max_tokens": 2000,
    "stream": true
  }'
