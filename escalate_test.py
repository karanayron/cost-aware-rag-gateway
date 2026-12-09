from cascade import answer
from pipeline import build_prompt

prompt = build_prompt([(0.5, "Pets are not allowed.")], "Is there a swimming pool?")
r = answer(prompt)
print(r["tier"], r.get("tier2_failed", False), r.get("answer"), r["total_seconds"])