"""Print the answer token by token. Needs: pip install openai"""
import os

from openai import OpenAI

client = OpenAI(
    base_url="https://api.suncensored.com/v1",
    api_key=os.environ["SUNCENSORED_API_KEY"],
)

stream = client.chat.completions.create(
    model="sc/qwen4-35b-abliterated",
    messages=[{"role": "user", "content": "Tell a short ghost story set on a night train."}],
    max_tokens=2000,
    stream=True,
)

for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
