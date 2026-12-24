# Product Requirements Document (PRD) — Uncensored AI API Examples

## 1. Overview
`Uncensored-API` is the official public code-examples repository for **[suncensored](https://suncensored.com)**, an OpenAI-compatible API serving uncensored and abliterated open-weight language models (Qwen, DeepSeek, GLM, Kimi, Mistral, and Muse).

The primary goal of this repository is **zero-friction onboarding**: developers who already use the OpenAI SDK or cURL should be able to switch to `https://api.suncensored.com/v1` in under two minutes.

## 2. Target Audience
- Application developers integrating OpenAI-compatible LLM endpoints in Python, Node.js, or shell scripts.
- Users of third-party frontends (SillyTavern, Open WebUI, LibreChat, Cline, n8n) looking for base URL, key format (`sunce-...`), and model IDs.

## 3. Core Scope & Features
| Capability | Python (`python/`) | Node.js (`node/`) | cURL (`curl/`) |
| :--- | :--- | :--- | :--- |
| Basic Chat Completion | `chat.py` | `chat.mjs` | `chat.sh` |
| Streaming Responses | `stream.py` | `stream.mjs` | `stream.sh` |
| List Models & Pricing | `models.py` | `models.mjs` | `models.sh` |

## 4. Technical Requirements
- **Base URL:** `https://api.suncensored.com/v1`
- **Authentication:** `SUNCENSORED_API_KEY` environment variable (`Bearer sunce-...`).
- **Node.js:** ESM (`.mjs`), `node >= 18`, minimal dependencies (`openai` SDK for chat/stream; native `fetch` for `models.mjs`).
- **Python:** `openai` SDK for chat/stream; standard library `urllib.request` for `models.py` (zero extra dependencies).
- **Shell:** Standard `bash` + `curl` with `SUNCENSORED_API_KEY`.
- **Thinking-Model Guidance:** Documentation must clearly note that thinking tokens count toward `max_tokens`, and examples should default to a safe token budget (e.g., `2000`).

## 5. Non-Goals & Policy
- This repository contains **client examples and documentation only**—no backend proxy, key-management server, or production SDK wrapper.
- Usage must comply with [suncensored Terms of Service](https://suncensored.com/en/terms) (18+ only; illegal content, CSAM, and non-consensual content about real people are strictly prohibited).

## 6. Maintainers & Contributors
- **Reza Alvaero** — Project Lead & API Architecture
- **Seeyna** — Documentation & Showcase Polish
- **Geeyna** — Node.js & Multi-language Examples
