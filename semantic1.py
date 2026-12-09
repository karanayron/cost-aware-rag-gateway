import re
from pipeline import model

NEG = {"no", "not", "never", "without", "cannot", "can't", "dont", "don't", "isn't", "none"}
FLIP = {"check-in", "check-out", "checkin", "checkout", "before", "after"}

def signature(text):
    t = text.lower()
    words = set(re.findall(r"[a-z'-]+", t))
    return sorted(re.findall(r"\d+", t)), sorted(words & (NEG | FLIP))

def signature(text):
    t = text.lower()
    return sorted(re.findall(r"\d+", t)), sorted(set(re.findall(r"[a-z']+", t)) & NEG)

pairs = [
    ("Is wifi free?", "Do you have free internet?"),
    ("Can I bring my dog?", "Are pets allowed?"),
    ("Does it sleep 2 guests?", "Does it sleep 4 guests?"),
    ("Is there wifi?", "Is there no wifi?"),
    ("Is check-in at 2 PM?", "Is check-out at 2 PM?"),
]

for a, b in pairs:
    va = model.encode(a, normalize_embeddings=True)
    vb = model.encode(b, normalize_embeddings=True)
    score = float(va @ vb)
    same = signature(a) == signature(b)
    print(f"{score:.3f}  guard passes: {same}  | {a}  vs  {b}")