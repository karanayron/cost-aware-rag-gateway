import time
from llm import ask

TIER1 = "gemini-3.5-flash-lite"
TIER2 = "gemini-3.5-flash"
TIER2_TIMEOUT = 15
TIER2_DAILY_LIMIT = 15
GIVE_UP = "i don't have that information"
FRIENDLY = "Sorry, I'm having trouble right now. Please try again."

tier2_used = 0

def ask_tier2(prompt):
    global tier2_used
    if tier2_used >= TIER2_DAILY_LIMIT:
        return {"ok": False, "error": "budget", "seconds": 0}
    tier2_used += 1
    return ask(TIER2, prompt, timeout=TIER2_TIMEOUT)

def usable(r):
    return r["ok"] and r["answer"].strip() != ""

def finish(r, tier, t, tier2_error, used):
    return {**r, "tier": tier, "tier2_failed": tier2_error is not None,
            "tier2_error": tier2_error, "tokens_in": used["in"], "tokens_out": used["out"],
            "total_seconds": round(time.time() - t, 2)}

def answer(prompt, start=1):
    t = time.time()
    used = {"in": 0, "out": 0}

    def call(fn, *args):
        r = fn(*args)
        used["in"] += r.get("tokens_in", 0)
        used["out"] += r.get("tokens_out", 0)
        return r

    tier2_error = None
    if start == 2:
        r = call(ask_tier2, prompt)
        if usable(r):
            return finish(r, 2, t, None, used)
        tier2_error = r.get("error", "empty answer")
    r = call(ask, TIER1, prompt)
    if usable(r) and GIVE_UP in r["answer"].lower():
        r = call(ask, TIER1, prompt)
    if usable(r) and GIVE_UP not in r["answer"].lower():
        return finish(r, 1, t, tier2_error, used)
    if tier2_error is None:
        r2 = call(ask_tier2, prompt)
        if usable(r2):
            return finish(r2, 2, t, None, used)
        tier2_error = r2.get("error", "empty answer")
    if usable(r):
        return finish(r, 1, t, tier2_error, used)
    return finish({**r, "answer": FRIENDLY}, 1, t, tier2_error, used)