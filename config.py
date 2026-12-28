import os

APP_NAME = "Campus placement Assistant agent"
MODEL_NAME = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", "5000"))

PLACEMENT_RULES = [
    "Students must have zero active backlogs unless a company explicitly allows 1 backlog.",
    "Students must attend the pre-placement talk before sitting for the online test.",
    "Once an offer is accepted, students cannot apply to lower-tier drives.",
]

DRIVES = [
    {
        "company": "Acme Cloud",
        "role": "Software Engineer Intern",
        "min_cgpa": 7.5,
        "max_backlogs": 0,
        "branches": ["CSE", "IT", "ECE"],
        "date": "2027-01-15",
        "skills": ["python", "sql", "git", "data structures"],
    },
    {
        "company": "FinPulse",
        "role": "Data Analyst",
        "min_cgpa": 7.0,
        "max_backlogs": 1,
        "branches": ["CSE", "IT", "ECE", "EEE", "MECH"],
        "date": "2027-01-22",
        "skills": ["sql", "excel", "python", "statistics"],
    },
]
