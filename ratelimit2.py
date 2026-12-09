import time
from llm import ask

time.sleep(65)
r = ask("gemini-3.5-flash", "Say hello in one word.", timeout=20)
print(r["ok"], r.get("error", ""), r["seconds"])
for line in r.get("detail", "").splitlines():
    if "quota" in line.lower() or "retry" in line.lower() or "limit" in line.lower():
        print(line.strip())