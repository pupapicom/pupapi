# PupAPI

One API key for 100+ AI models. OpenAI-compatible and Anthropic-compatible endpoints, with usage, logs, cost tracking and top-up in one console.

- Website: https://pupapi.com
- Models & pricing: https://pupapi.com/models
- Docs: https://pupapi.com/docs/
- LLM index: https://pupapi.com/llms.txt

## Quick start

1. Sign in at https://pupapi.com/platform/overview
2. Create an API key at https://pupapi.com/platform/pay-as-you-go
3. Top up, then call the API.

### OpenAI-compatible

Base URL: `https://pupapi.com/api/v1`

```python
from openai import OpenAI
import os

client = OpenAI(
    api_key=os.environ["PUPAPI_API_KEY"],
    base_url="https://pupapi.com/api/v1",
)

resp = client.chat.completions.create(
    model="openai/gpt-5.5",
    messages=[{"role": "user", "content": "Say hello in three words."}],
)
print(resp.choices[0].message.content)
```

### Anthropic-compatible

Base URL: `https://pupapi.com` (Messages API: `/v1/messages`)

```python
from anthropic import Anthropic
import os

client = Anthropic(
    api_key=os.environ["PUPAPI_API_KEY"],
    base_url="https://pupapi.com",
)

msg = client.messages.create(
    model="anthropic/claude-sonnet-5.5",
    max_tokens=32,
    messages=[{"role": "user", "content": "Say hello in three words."}],
)
print(msg.content[0].text)
```

### curl

```bash
curl https://pupapi.com/api/v1/chat/completions \
  -H "Authorization: Bearer $PUPAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"openai/gpt-5.5","messages":[{"role":"user","content":"hi"}]}'
```

## Notes

- Model names, availability and prices are listed at https://pupapi.com/models.
- Requests are rejected with HTTP 402 when the account balance is insufficient.
- Do not commit API keys. Use environment variables.

## License

Examples in this repository are provided for integration reference. No license is granted for the PupAPI brand, logo or website content.
