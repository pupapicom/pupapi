import os

from anthropic import Anthropic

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
