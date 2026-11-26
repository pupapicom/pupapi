#!/usr/bin/env sh
set -eu

: "${PUPAPI_API_KEY:?set PUPAPI_API_KEY first}"

curl -sS https://pupapi.com/api/v1/chat/completions \
  -H "Authorization: Bearer $PUPAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"openai/gpt-5.5","messages":[{"role":"user","content":"Say hello in three words."}],"max_tokens":32}'
