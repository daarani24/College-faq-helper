# College FAQ Helper

A web app that answers student questions strictly from an approved college FAQ (`data/faq.md`).

Status: learning and building

## Docs
- [docs/intent.md](docs/intent.md) — project intent, scope, and guardrails
- [docs/requirements.md](docs/requirements.md) — requirements (`REQ-1`–`REQ-6`), user stories, and pass tests
- [docs/ai-use.md](docs/ai-use.md) — AI use log

## Run locally
1. Create and activate a virtual environment, then install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and add your `GEMINI_API_KEY` (or set `AI_PROVIDER=other` with `AI_API_URL`, `AI_API_KEY`, and `AI_MODEL`).
3. Start the web app:
   ```bash
   python app.py
   ```
4. Open `http://127.0.0.1:5000` in your browser.
