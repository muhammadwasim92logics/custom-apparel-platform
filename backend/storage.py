import json
from datetime import datetime, timezone
from pathlib import Path

DATA_FILE = Path(__file__).resolve().with_name("submissions.json")


def load_submissions():
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_submission(source, payload):
    records = load_submissions()
    records.append({
        "source": source,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "payload": payload,
    })

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=2)

    return records
