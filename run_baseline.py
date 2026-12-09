import json, sys, time
from llm import ask
from cascade import TIER2
from grading import grade
from pipeline import RULES, LISTINGS

by_id = {l["id"]: l for l in LISTINGS}
with open("eval_questions.json", encoding="utf-8") as f:
    qs = json.load(f)

groups = {}
for q in qs:
    groups.setdefault(q["kind"], []).append(q)
order = []
while any(groups.values()):
    for g in groups.values():
        if g:
            order.append(g.pop(0))

def full_prompt(q):
    l = by_id[q["listing_id"]]
    lines = l["facts"] + ["Guest review: " + r["text"] for r in l["reviews"]]
    facts = "\n".join(f"{n}. {t}" for n, t in enumerate(lines, 1))
    return f"{RULES}\n<facts>\n{facts}\n</facts>\nQuestion: {q['question']}"

limit = int(sys.argv[1]) if len(sys.argv) > 1 else 15
MODEL = sys.argv[2] if len(sys.argv) > 2 else TIER2
rows, bad_in_a_row = [], 0
for q in order[:limit]:
    r = ask(MODEL, full_prompt(q), timeout=45)
    failed = not (r["ok"] and r["answer"].strip())
    answer = "" if failed else r["answer"]
    rows.append({**q, "answer": answer, "ok": (not failed) and grade(q, answer), "failed": failed,
                 "error": r.get("error"), "model": r.get("model"), "tier": 2, "cached": False,
                 "tokens_in": r.get("tokens_in", 0), "tokens_out": r.get("tokens_out", 0),
                 "seconds": r["seconds"], "cache_type": None})
    print("FAILED " + str(r.get("error")) if failed else rows[-1]["ok"], q["kind"], r.get("model"), "|", q["question"], "->", answer[:50])
    with open("eval_baseline.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)
    if r.get("error") == "http 429":
        print("Hit the quota (429). Stopping.")
        break
    bad_in_a_row = bad_in_a_row + 1 if failed else 0
    if bad_in_a_row >= 3:
        print("3 failures in a row. Stopping.")
        break
    time.sleep(13)

done = [x for x in rows if not x["failed"]]
print("completed:", len(done), "of", len(rows), "attempted")
print("correct:", sum(x["ok"] for x in done), "/", len(done))
print("models returned:", sorted({str(x["model"]) for x in done}))
print("tokens in/out:", sum(x["tokens_in"] for x in done), sum(x["tokens_out"] for x in done))
