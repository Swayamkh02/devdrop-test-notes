def search(notes, query):
    q = query.lower()
    return [n for n in notes if q in n["text"].lower()]
