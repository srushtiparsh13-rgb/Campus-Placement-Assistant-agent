import json
import os
from datetime import datetime, timezone
from flask import Flask, request, jsonify, send_from_directory
from google import genai
from google.genai import types
import config

app = Flask(__name__, static_folder=".")
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

HISTORY_FILE = "chat_history.json"
MODEL_NAME = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash")

SYSTEM_PROMPT = f"""
You are {config.APP_NAME}.
You read placement rules, eligibility criteria, and drive schedules.
You answer student questions and rank resumes against job descriptions using tools.
Never invent rules, dates, or eligibility numbers. Always use your tools when asked about rules, drives, eligibility, or resume ranking.
""".strip()

def get_placement_rules_and_drives() -> dict:
    """Return official placement rules and upcoming company drives."""
    return {"rules": config.PLACEMENT_RULES, "drives": config.DRIVES}

def check_eligibility(branch: str, cgpa: float, backlogs: int) -> dict:
    """Check which drives a student qualifies for based on branch, CGPA, and backlogs."""
    branch_norm = branch.strip().upper()
    eligible = [
        d for d in config.DRIVES
        if branch_norm in d["branches"]
        and float(cgpa) >= d["min_cgpa"]
        and int(backlogs) <= d["max_backlogs"]
    ]
    return {"eligible_drives": eligible, "all_drives": config.DRIVES}

def rank_resumes_for_drive(company: str, candidates: list[dict]) -> dict:
    """Rank candidate resumes against a target company drive's required skills."""
    target = company.strip().lower()
    drive = next((d for d in config.DRIVES if d["company"].lower() == target), None)
    if not drive:
        return {"error": f"Company '{company}' not found."}
    req_skills = drive["skills"]
    ranked = []
    for c in candidates:
        text = c.get("resume_text", "").lower()
        matched = [s for s in req_skills if s in text]
        missing = [s for s in req_skills if s not in text]
        score = round((len(matched) / max(len(req_skills), 1)) * 100, 1)
        ranked.append({
            "name": c.get("name", "Candidate"),
            "score_percent": score,
            "matched_skills": matched,
            "missing_skills": missing,
        })
    ranked.sort(key=lambda x: x["score_percent"], reverse=True)
    return {"company": drive["company"], "role": drive["role"], "ranked": ranked}

TOOLS = [get_placement_rules_and_drives, check_eligibility, rank_resumes_for_drive]

def load_history() -> list:
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_history(entries: list) -> None:
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2)

@app.get("/")
def home():
    return send_from_directory(".", "index.html")

@app.get("/history")
def get_history():
    return jsonify({"history": load_history()})

@app.post("/chat")
def chat():
    if not os.environ.get("GEMINI_API_KEY"):
        return jsonify({"error": "GEMINI_API_KEY is missing."}), 500
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify({"error": "Please type a message."}), 400
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=message,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            tools=TOOLS,
        ),
    )
    reply = response.text or "No response generated."
    history = load_history()
    history.append({
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "user": message,
        "bot": reply,
    })
    save_history(history)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host=config.HOST, port=config.PORT, debug=True)
