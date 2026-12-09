import json, re, sys, time
from collections import Counter
import cascade
from pipeline import run
from cache import cache, BACKEND
if BACKEND == "redis":
    cache.r.flushdb()

mode = sys.argv[1] if len(sys.argv) > 1 else "cheap"
cascade.TIER2_DAILY_LIMIT = 0 if mode == "cheap" else 8

with open("eval_questions.json", encoding="utf-8") as f:
    qs = json.load(f)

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

rows = []
for q in qs:
    r = run(q["question"], q["listing_id"])
    ok = grade(q, r["answer"])
    rows.append({**q, "answer": r["answer"], "ok": ok, "tier": r["tier"], "cached": r["cached"],
                 "tokens_in": r.get("tokens_in", 0), "tokens_out": r.get("tokens_out", 0),
                 "seconds": r["total_seconds"], "cache_type": r["cache_type"]})
    print(ok, q["kind"], r["tier"], r["cache_type"], "|", q["question"], "->", r["answer"][:60])
    if not r["cached"] and r["tier"] != "skipped":
        time.sleep(8)

with open(f"eval_{mode}.json", "w", encoding="utf-8") as f:
    json.dump(rows, f, indent=2)

print("correct:", sum(x["ok"] for x in rows), "/", len(rows))
for kind in Counter(x["kind"] for x in rows):
    k = [x for x in rows if x["kind"] == kind]
    print(kind, sum(x["ok"] for x in k), "/", len(k))
print("cache hits:", sum(x["cached"] for x in rows))
print("tokens in/out:", sum(x["tokens_in"] for x in rows), sum(x["tokens_out"] for x in rows))
print("tiers:", Counter(str(x["tier"]) for x in rows))