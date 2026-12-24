"""List uncensored models with their current prices. No API key and no packages needed."""
import json
import urllib.request

request = urllib.request.Request(
    "https://api.suncensored.com/v1/models",
    headers={"User-Agent": "suncensored-examples"},
)
with urllib.request.urlopen(request) as response:
    models = json.load(response)["data"]

for model in models:
    if model.get("uncensored") and model["type"] == "chat":
        price = model["pricing"]
        print(
            f"{model['id']:<45} "
            f"${price['prompt_per_million_usd']:.2f} in / "
            f"${price['completion_per_million_usd']:.2f} out per 1M tokens"
        )
