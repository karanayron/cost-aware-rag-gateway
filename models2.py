from llm import ask

for m in ["gemini-3.6-flash", "gemini-3.8-flash"]:
    for i in range(2):
        r = ask(m, "Say hello in one word.", timeout=30)
        print(m, r.get("model"), r["seconds"], r.get("error", ""))