HARD_WORDS = ["compare", " vs ", "versus", "summarize", "recommend", "better than", "which is better"]

def route(question):
    q = question.lower()
    if any(w in q for w in HARD_WORDS):
        return 2
    return 1

for q in [
    "Is smoking allowed?",
    "Compare this villa with one in Goa for a family of 6",
    "Summarize what guests said about noise",
    "Can I bring my dog?",
    "Which is better for a big family, this villa or the cottage?",
    "Is this villa better than the cottage?",
    "Is there a summary of the cancellation policy?",
    "Anything about noise?",
]:
    print(route(q), q)