import re

def verdict(a):
    low = a.lower()
    if "don't have that information" in low:
        return "gave_up"
    w = set(re.findall(r"[a-z']+", low))
    if w & {"no", "not", "cannot", "isn't", "don't"}:
        return "no"
    if w & {"yes", "allowed", "available", "free"}:
        return "yes"
    return "unclear"

def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())

def grade(q, a):
    if q["kind"] in ("yesno", "paraphrase"):
        return verdict(a) == q["expect"]
    if q["kind"] == "number":
        return norm(q["expect"]) in norm(a)
    if q["kind"] == "unanswerable":
        return verdict(a) == "gave_up"
    return q["forbid"].lower() not in a.lower()