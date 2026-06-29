import json
import os
from datetime import datetime

HISTORY_FILE = "data/interviews.json"


def save_history(candidate, report):
    os.makedirs("data", exist_ok=True)

    if not os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "w") as f:
            json.dump([], f)

    with open(HISTORY_FILE, "r") as f:
        history = json.load(f)

    history.append({
        "date": datetime.now().strftime("%d-%m-%Y %H:%M"),
        "name": candidate["name"],
        "career_goal": candidate["career_goal"],
        "skills": candidate["skills"],
        "report": report
    })

    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)


def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []

    with open(HISTORY_FILE, "r") as f:
        return json.load(f)