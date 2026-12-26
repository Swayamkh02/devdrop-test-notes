def search(notes, query):
    q = query.lower()
    return [n for n in notes if q in n["text"].lower()]


def by_tag(notes, tag):
    return [n for n in notes if tag in n.get("tags", [])]
