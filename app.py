import json
import os
import re
from pathlib import Path

import requests
from dotenv import load_dotenv
from flask import Flask, render_template, request

from faq_reader import read_faq

BASE_DIR = Path(__file__).resolve().parent
FAQ_PATH = BASE_DIR / "data" / "faq.md"
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
REQUEST_TIMEOUT_SECONDS = 9

UNKNOWN_MESSAGE = (
    "I do not know based on the approved college FAQ. "
    "Please contact the college office."
)
CONFIG_ERROR_MESSAGE = (
    "The FAQ helper is not configured right now. "
    "Please check the .env settings and try again."
)
SERVICE_ERROR_MESSAGE = (
    "Sorry, the AI service could not be reached right now. "
    "Please try again later or contact the college office."
)
FAQ_ERROR_MESSAGE = (
    "Sorry, the FAQ file could not be loaded right now. "
    "Please contact the college office."
)

load_dotenv(BASE_DIR / ".env")
app = Flask(__name__)


def build_prompt(question, sections):
    """Build a strict FAQ-only prompt instructing the model to return JSON."""
    faq_lines = []
    for section in sections:
        faq_lines.append(f"## {section['title']}\n{section['text']}")
    faq_text = "\n\n".join(faq_lines)

    return (
        "You are a college FAQ assistant. Answer the student's question using "
        "ONLY the approved FAQ sections below.\n"
        "Rules:\n"
        "1. Do NOT invent, guess, or add any college rule not written in the FAQ.\n"
        "2. Keep the answer short (1 to 2 sentences).\n"
        "3. Reply with ONLY valid JSON (no extra text, no markdown):\n"
        '   - If covered by the FAQ: {"found": true, "source": "<exact section title>", "answer": "<short answer>"}\n'
        '   - If NOT covered by the FAQ: {"found": false, "source": "", "answer": ""}\n\n'
        f"Approved FAQ:\n{faq_text}\n\n"
        f"Student question: {question}"
    )


def call_gemini(prompt):
    """Call Gemini Interactions API with server-side storage disabled."""
    key = os.getenv("GEMINI_API_KEY", "").strip()
    if not key or key == "gemini_api_key":
        return None, CONFIG_ERROR_MESSAGE

    model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()
    reply = requests.post(
        GEMINI_URL,
        headers={"x-goog-api-key": key},
        json={
            "model": model,
            "input": prompt,
            "store": False,
        },
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    if reply.status_code != 200:
        return None, SERVICE_ERROR_MESSAGE

    data = reply.json()
    text_parts = []
    for step in data.get("steps", []):
        if step.get("type") == "model_output":
            for item in step.get("content", []):
                if item.get("type") == "text":
                    text_parts.append(item.get("text", ""))
    text = "\n".join(text_parts).strip()
    if not text:
        return None, SERVICE_ERROR_MESSAGE
    return text, None


def call_other_provider(prompt):
    """Call an optional OpenAI-compatible chat completions endpoint."""
    url = os.getenv("AI_API_URL", "").strip()
    key = os.getenv("AI_API_KEY", "").strip()
    model = os.getenv("AI_MODEL", "").strip()
    if not (url and key and model):
        return None, CONFIG_ERROR_MESSAGE

    reply = requests.post(
        url,
        headers={"Authorization": f"Bearer {key}"},
        json={"model": model, "messages": [{"role": "user", "content": prompt}]},
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    if reply.status_code != 200:
        return None, SERVICE_ERROR_MESSAGE

    data = reply.json()
    choices = data.get("choices", [])
    if not choices:
        return None, SERVICE_ERROR_MESSAGE
    text = choices[0].get("message", {}).get("content", "").strip()
    if not text:
        return None, SERVICE_ERROR_MESSAGE
    return text, None


def parse_model_reply(raw_text, sections):
    """Validate model JSON and verify its source matches a real FAQ title."""
    cleaned = raw_text.strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", cleaned, flags=re.IGNORECASE).strip()

    try:
        payload = json.loads(cleaned)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", cleaned, flags=re.DOTALL)
        if not match:
            return {"status": "error", "answer": SERVICE_ERROR_MESSAGE, "source": ""}
        try:
            payload = json.loads(match.group(0))
        except json.JSONDecodeError:
            return {"status": "error", "answer": SERVICE_ERROR_MESSAGE, "source": ""}

    if not isinstance(payload, dict):
        return {"status": "error", "answer": SERVICE_ERROR_MESSAGE, "source": ""}

    found = bool(payload.get("found"))
    answer = str(payload.get("answer", "")).strip()
    source_raw = str(payload.get("source", "")).strip()

    if not found or not answer:
        return {"status": "unknown", "answer": UNKNOWN_MESSAGE, "source": ""}

    valid_titles = {section["title"].lower(): section["title"] for section in sections}
    canonical_source = valid_titles.get(source_raw.lower())
    if not canonical_source:
        return {"status": "unknown", "answer": UNKNOWN_MESSAGE, "source": ""}

    return {"status": "ok", "answer": answer, "source": canonical_source}


def answer_question(question):
    """Load FAQ sections, ask the configured provider, and verify the reply."""
    try:
        sections = read_faq(FAQ_PATH)
    except OSError:
        return {"status": "error", "answer": FAQ_ERROR_MESSAGE, "source": ""}

    if not sections:
        return {"status": "unknown", "answer": UNKNOWN_MESSAGE, "source": ""}

    prompt = build_prompt(question, sections)
    provider = os.getenv("AI_PROVIDER", "gemini").strip().lower()

    try:
        if provider == "other":
            raw_text, error = call_other_provider(prompt)
        else:
            raw_text, error = call_gemini(prompt)
    except (requests.RequestException, ValueError, KeyError, TypeError):
        return {"status": "error", "answer": SERVICE_ERROR_MESSAGE, "source": ""}

    if error:
        return {"status": "error", "answer": error, "source": ""}

    return parse_model_reply(raw_text, sections)


@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    result = None
    if request.method == "POST":
        question = request.form.get("question", "").strip()
        if question:
            result = answer_question(question)
    return render_template("index.html", question=question, result=result)


if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "0") == "1")
