import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["PUPAPI_API_KEY"],
    base_url="https://pupapi.com/api/v1",
)

resp = client.chat.completions.create(
    model="openai/gpt-5.5",
    messages=[{"role": "user", "content": "Say hello in three words."}],
    max_tokens=32,
)

print(resp.choices[0].message.content)
