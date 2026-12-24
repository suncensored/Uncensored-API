<div align="center">

# Uncensored AI API

**Drop-in OpenAI-compatible API for uncensored & abliterated open-weight models.**  
DeepSeek · GLM · Qwen · Kimi · Mistral — plus standard models with the same key.

[![OpenAI Compatible](https://img.shields.io/badge/OpenAI-Compatible-412991?style=flat-square&logo=openai&logoColor=white)](https://suncensored.com/en/docs)
[![Python](https://img.shields.io/badge/Python-Examples-3776AB?style=flat-square&logo=python&logoColor=white)](python/)
[![Node.js](https://img.shields.io/badge/Node.js-%E2%89%A518-339933?style=flat-square&logo=nodedotjs&logoColor=white)](node/)
[![cURL](https://img.shields.io/badge/cURL-Shell-073551?style=flat-square&logo=curl&logoColor=white)](curl/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

[Website](https://suncensored.com) · [API Docs](https://suncensored.com/en/docs) · [Live Models](https://suncensored.com/en/models) · [Pricing](https://suncensored.com/en/pricing) · [Status](https://suncensored.com/en/status)

</div>

---

If your code already uses the OpenAI SDK, change just **two values** — the base URL and your API key:

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.suncensored.com/v1",
    api_key="YOUR_API_KEY",
)

response = client.chat.completions.create(
    model="sc/qwen4-35b-abliterated",
    messages=[{"role": "user", "content": "Write the opening of a dark fantasy novel."}],
)
print(response.choices[0].message.content)
```

## Quick Start

1. **[Create an account](https://suncensored.com/register)** and generate an API key in the console (keys start with `sunce-`).
2. **Export your key** in your shell:

   ```bash
   export SUNCENSORED_API_KEY="sunce-..."
   ```

3. **Run an example:**

   | Use Case | Python | Node.js | cURL |
   | :--- | :--- | :--- | :--- |
   | **Chat Completion** | [`python/chat.py`](python/chat.py) | [`node/chat.mjs`](node/chat.mjs) | [`curl/chat.sh`](curl/chat.sh) |
   | **Streaming** | [`python/stream.py`](python/stream.py) | [`node/stream.mjs`](node/stream.mjs) | [`curl/stream.sh`](curl/stream.sh) |
   | **List Models & Prices** | [`python/models.py`](python/models.py) | [`node/models.mjs`](node/models.mjs) | [`curl/models.sh`](curl/models.sh) |

   ```bash
   # Python
   pip install openai && python python/chat.py

   # Node.js (>= 18)
   cd node && npm install && node chat.mjs

   # cURL
   bash curl/chat.sh
   ```

> [!NOTE]
> These models think before they answer, and thinking tokens count toward `max_tokens`. If a response comes back empty, increase `max_tokens`.

---

## Uncensored Models

Prices in **USD per 1M tokens** (as of December 24, 2026). Check the [live catalog](https://suncensored.com/en/models) for real-time updates.

| Model | Model ID | Context | Input | Output |
| :--- | :--- | :---: | :---: | :---: |
| [Qwen4 35B Abliterated](https://suncensored.com/en/models/qwen4-35b-abliterated) | `sc/qwen4-35b-abliterated` | `1M` | `$0.08` | `$0.26` |
| [Qwen4 35B Abliterated Fast](https://suncensored.com/en/models/qwen4-35b-abliterated-fast) | `sc/qwen4-35b-abliterated-fast` | `1M` | `$0.18` | `$0.65` |
| [Mistral 5 Nano Abliterated](https://suncensored.com/en/models/mistral-5-nano-abliterated) | `sc/mistral-5-nano-abliterated` | `1M` | `$0.15` | `$0.60` |
| [GLM 5.3 Flash Abliterated](https://suncensored.com/en/models/glm-5.3-flash-abliterated) | `sc/glm-5.3-flash-abliterated` | `1M` | `$0.18` | `$0.74` |
| [GLM 5.3 Abliterated](https://suncensored.com/en/models/glm-5.3-abliterated) | `sc/glm-5.3-abliterated` | `1M` | `$1.95` | `$3.90` |
| [DeepSeek V4.1 Flash 1214 Abliterated](https://suncensored.com/en/models/deepseek-v4.1-flash-1214-abliterated) | `sc/deepseek-v4.1-flash-1214-abliterated` | `128K` | `$0.19` | `$0.76` |
| [DeepSeek V4.1 Flash 1017 Abliterated](https://suncensored.com/en/models/deepseek-v4.1-flash-1017-abliterated) | `sc/deepseek-v4.1-flash-1017-abliterated` | `1M` | `$0.35` | `$1.30` |
| [DeepSeek V4.1 Flash Abliterated Fast](https://suncensored.com/en/models/deepseek-v4.1-flash-abliterated-fast) | `sc/deepseek-v4.1-flash-abliterated-fast` | `1M` | `$0.60` | `$2.25` |
| [Kimi K3.1 Pro Abliterated](https://suncensored.com/en/models/kimi-k3.1-pro-abliterated) | `sc/kimi-k3.1-pro-abliterated` | `1M` | `$3.60` | `$7.20` |
| [Muse Glimmer 1.5 Uncensored](https://suncensored.com/en/models/muse-glimmer-1.5-uncensored) | `sc/muse-glimmer-1.5-uncensored` | `128K` | `$0.25` | `$1.00` |

---

## Use It in Other Tools

Works out of the box with any app that supports an **OpenAI-compatible provider** — including SillyTavern, Open WebUI, LibreChat, Cline, and n8n:

| Setting | Value |
| :--- | :--- |
| **Base URL** | `https://api.suncensored.com/v1` |
| **API Key** | Your `sunce-...` key |
| **Model** | Any Model ID from the table above |

---

## FAQ & Good to Know

<details>
<summary><strong>What does "abliterated" mean?</strong></summary>

Abliteration reduces or removes a model's built-in refusal behavior, so it declines far fewer requests than the standard version. That makes it well-suited for fiction, roleplay, and defensive security research where standard models often refuse harmless prompts. Output quality can differ slightly from the base model, so compare both on your own prompts.

</details>

- **Billing:** Pay-as-you-go with no subscription required. Every response includes its exact cost in `usage.cost`.
- **Privacy:** Prompts and responses are not stored on our servers. Model providers have their own policies — see the [Privacy Policy](https://suncensored.com/en/privacy).
- **Rules:** 18+ only. Uncensored does not mean anything goes: illegal content is strictly banned, including any sexual content involving minors and non-consensual content about real people. See the [Terms of Service](https://suncensored.com/en/terms).

---

## Contributors

- **Reza Alvaero** — Project Lead & API Architecture
- **Seeyna** — Documentation & Showcase Polish
- **Geeyna** — Node.js & Multi-language Examples

---

## Links & License

- **Website:** [suncensored.com](https://suncensored.com)
- **API Docs:** [suncensored.com/en/docs](https://suncensored.com/en/docs)
- **OpenAPI Spec:** [openapi.yaml](https://suncensored.com/assets/openapi.yaml)
- **Status:** [suncensored.com/en/status](https://suncensored.com/en/status)

All examples in this repository are [MIT licensed](LICENSE).
