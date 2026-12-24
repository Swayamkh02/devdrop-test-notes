import json
from pathlib import Path

NOTES_FILE = Path.home() / ".notes.json"


def load(path=NOTES_FILE):
    return json.loads(Path(path).read_text())


def save(notes, path=NOTES_FILE):
    Path(path).write_text(json.dumps(notes, indent=2))


def add(notes, text):
    notes.append({"id": len(notes) + 1, "text": text})
    return notes
