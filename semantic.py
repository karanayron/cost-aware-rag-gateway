import re

NEG = {"no", "not", "never", "without", "cannot", "can't", "dont", "don't", "isn't", "none"}
FLIP = {"before", "after", "prohibited"}
STRUCTURED = {"check-in", "check-out", "checkin", "checkout", "guests", "guest", "price", "cost", "time", "pm", "am"}
THRESHOLD = 0.55

entries = []

def words(text):
    return set(re.findall(r"[a-z'-]+", text.lower()))

def signature(text):
    return sorted(re.findall(r"\d+", text)), sorted(words(text) & (NEG | FLIP))

def is_structured(text):
    return bool(re.search(r"\d", text)) or bool(words(text) & STRUCTURED)

def lookup(listing_id, version, vec, question):
    if is_structured(question):
        return None, None
    sig = signature(question)
    best, best_score = None, 0.0
    for lid, ver, v, s, ans in entries:
        if lid != listing_id or ver != version or s != sig:
            continue
        score = float(v @ vec)
        if score > best_score:
            best, best_score = ans, score
    if best_score >= THRESHOLD:
        return best, best_score
    return None, best_score

def store(listing_id, version, vec, question, answer):
    if not is_structured(question):
        entries.append((listing_id, version, vec, signature(question), answer))