"""Basic chat completion. Needs: pip install openai"""
import os

from openai import OpenAI

client = OpenAI(
    base_url="https://api.suncensored.com/v1",
    api_key=os.environ["SUNCENSORED_API_KEY"],
)

response = client.chat.completions.create(
    model="sc/qwen4-35b-abliterated",
    messages=[
        {"role": "system", "content": "You are a novelist. Write vivid, concise prose."},
        {"role": "user", "content": "Write the opening paragraph of a dark fantasy novel."},
    ],
    max_tokens=2000,
)

print(response.choices[0].message.content)
print("\nTokens:", response.usage.prompt_tokens, "in /", response.usage.completion_tokens, "out")
