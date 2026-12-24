# AGENTS.md — Repository Engineering Guidelines

Read `PRD.md` before making structural or documentation changes to this repository.

## 1. Repository Conventions
- **Keep examples minimal and copy-paste ready:** Every script in `python/`, `node/`, and `curl/` should stay short, self-contained, and focused on a single use case.
- **No hardcoded secrets:** Always read credentials from `SUNCENSORED_API_KEY` (never commit real `sunce-...` keys).
- **Language parity:** When adding a new example use case (e.g., embeddings, tool calling, vision), provide matching examples across `python/`, `node/`, and `curl/`, and update the Quick Start table in `README.md`.
- **Runtime constraints:**
  - **Node.js (`node/`):** Use ESM (`.mjs`), target `node >= 18`, and avoid extra packages when native `fetch` suffices.
  - **Python (`python/`):** Use `openai` for chat/streaming and standard library (`urllib.request`, `json`) for unauthenticated endpoints like `/v1/models`.
  - **cURL (`curl/`):** Use `#!/usr/bin/env bash` and LF line endings (enforced by `.gitattributes`).

## 2. Verification Before Commit
Run syntax checks on all modified scripts before committing or pushing:
- **Node.js:** `node --check node/*.mjs`
- **Python:** `python -m py_compile python/*.py`

## 3. Git & Attribution Rules
- Keep commit messages clean, imperative, and descriptive.
- Do **not** include external AI assistant names or automated `Co-authored-by` trailers in commits, code comments, or documentation.
- Project attribution belongs to the repository maintainers (`Reza Alvaero`, `Seeyna`, `Geeyna`).
