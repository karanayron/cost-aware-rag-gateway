from cascade import answer
from prompt_test import build, RULES_B

for i in range(3):
    r = answer(build(RULES_B))
    print(r["tier"], r.get("tier2_failed", False), r.get("answer", "NO ANSWER").strip(), r["seconds"])