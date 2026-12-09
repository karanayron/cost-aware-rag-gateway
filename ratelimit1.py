from llm import ask

for i in range(6):
    r = ask("gemini-3.5-flash", "Say hello in one word.", timeout=20)
    print(i, r["ok"], r.get("error", ""), r["seconds"], r.get("detail", ""))