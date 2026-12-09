HARD_WORDS = ["compare", " vs ", "versus", "summarize", "recommend", "better than", "which is better"]

def route(question):
    q = question.lower()
    if any(w in q for w in HARD_WORDS):
        return 2
    return 1