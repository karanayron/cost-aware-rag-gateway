from llm import ask

for i in range(3):
    r = ask("gemini-3.5-flash-lite", "Say hello in one word.", timeout=30)
    print(r.get("model"), r["seconds"], r.get("error", ""))