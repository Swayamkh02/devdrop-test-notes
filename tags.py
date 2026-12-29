def tag(note, *tags):
    note.setdefault("tags", [])
    note["tags"].extend(t for t in tags if t not in note["tags"])
    return note
