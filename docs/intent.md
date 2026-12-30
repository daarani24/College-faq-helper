# Intent — College FAQ Helper

## Problem
Students repeatedly walk to the college office to ask the same routine questions about timings, fines, certificates, exams, transport, and hostel rules.

## Users
- **Primary:** Students of our college looking for quick, reliable answers.
- **Secondary:** College office staff, who spend less time answering repeated questions.

## What We Want
A simple web application where a student types a question and receives a short, clear answer **taken only from the approved college FAQ** (`data/faq.md`).

The finished version of this prototype will:
- Read FAQ sections from Markdown headings (`## `) using `faq_reader.py`.
- Answer questions strictly from those approved sections via a configured AI API (Gemini via `ask_gemini.py` or an optional OpenAI-compatible provider via `ask_other.py`).
- Clearly name the matching FAQ **source section** (supported by `.source` in `static/style.css`).
- Respond with an honest fallback message directing the student to the office when a question is not covered by the FAQ (`.reply.unknown`), rather than guessing.
- Handle missing API keys or API errors gracefully with a visible error state (`.reply.error`).

## FAQ Scope (Current Sample Data)
`data/faq.md` currently holds made-up sample data across 7 sections:
1. **Library timings**
2. **Library fines**
3. **Exam hall ticket**
4. **Attendance rule**
5. **Bus pass**
6. **Hostel rules**
7. **Bonafide certificate**

## Current Project State
- **Built in the working tree:**
  - Flask web app skeleton (`app.py`, `templates/index.html`, `static/style.css`) with a question form and styling for reply, source, note, unknown, and error states.
  - Markdown FAQ parser (`faq_reader.py`) that splits `data/faq.md` into `{"title", "text"}` sections.
  - Standalone API test scripts: `ask_gemini.py` (Gemini Interactions API with `"store": False`) and `ask_other.py` (OpenAI-compatible endpoint such as Groq, configured through `.env`).
  - Project documentation (`README.md`, `docs/intent.md`, `docs/requirements.md`, `docs/ai-use.md`, empty `docs/team.md`).
- **Pending/diverged between git `HEAD` (`79bb437`) and working tree:**
  - The current working tree has unstaged edits reverting `app.py`, `faq_reader.py`, `templates/index.html`, and `README.md` back to the echo-only prototype.
  - Commit `79bb437` already contains the wired-up version (`faq_reader.py` import guard, Gemini/other provider integration with `"store": False` and a 9s timeout, JSON source verification, unknown/error reply states, and `README.md` run instructions).
- **Not part of the web app:**
  - Root-level practice scripts (`hello.py`, `basic.py`, `rulesbot.py`, `agent_demo.py`, `ml_fruit.py`, `ml_groups.py`) are learning exercises kept alongside the project.

## Success Criteria
- A student gets an answer (or an explicit "not found in FAQ" fallback) in **under 10 seconds**.
- At least **8 of 10** test questions from classmates return the right FAQ section from `data/faq.md`.
- The app **never invents a college rule**; unanswered topics direct the student to the college office.
- Every FAQ-based answer identifies its **source section** heading.
- Misconfiguration or API failures show a clear, friendly message instead of crashing.

## Not in This Version
- User login or accounts
- Student records or personal lookups (e.g., individual attendance percentage)
- Fee payments
- Voice input or output
- Regional languages
- Conversation history or server-side query storage (consistent with `"store": False` in `ask_gemini.py`)
- Admin web UI for editing `data/faq.md`
- Integration with live college portals

## Limits & Guardrails
- **Free tools & minimal stack:** Free-tier services/APIs only, using lightweight Python dependencies (`flask`, `requests`, `python-dotenv` in `requirements.txt`).
- **Privacy & secrets:** Collect no personal data. Store API keys only in `.env` (git-ignored; templated in `.env.example`), never commit secrets, and keep provider storage disabled where supported (`"store": False`).
- **Approved content only:** Use made-up sample FAQ text while building, and officially approved college FAQ text for real use.
- **AI-use policy:** *AI proposes, people decide. We can explain every file we submit.* Log AI assistance in `docs/ai-use.md`.

## Open Items
- Decide whether to keep the unstaged working-tree edits or restore the wired-up code from commit `79bb437`.
- Fill in team members and roles in `docs/team.md`.
- Replace made-up content in `data/faq.md` with officially approved college FAQ text before real student use.
- Record AI prompts, checks, and changes in `docs/ai-use.md`.

---
Approved by: ____________   Date: ______
