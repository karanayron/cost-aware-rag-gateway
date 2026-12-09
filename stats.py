import json, sys

mode = sys.argv[1] if len(sys.argv) > 1 else "cheap"
with open(f"eval_{mode}.json", encoding="utf-8") as f:
    rows = json.load(f)

def pct(values, p):
    values = sorted(values)
    return values[min(len(values) - 1, int(p / 100 * len(values)))]

calls = [r for r in rows if not r["cached"] and r["tier"] != "skipped"]
skipped = [r for r in rows if r["tier"] == "skipped"]
hits = [r for r in rows if r["cached"]]
tin = sum(r["tokens_in"] for r in rows)
tout = sum(r["tokens_out"] for r in rows)

print("questions:", len(rows))
print("answered by LLM:", len(calls), "| gate skipped:", len(skipped), "| cache hits:", len(hits))
print("LLM calls avoided:", len(skipped) + len(hits), "of", len(rows))
print("tokens in/out:", tin, tout, "(retries are not counted)")
if calls:
    lat = [r["seconds"] for r in calls]
    print("latency of LLM answers p50/p95:", pct(lat, 50), pct(lat, 95), "seconds")
print("accuracy:", sum(r["ok"] for r in rows), "/", len(rows))

if len(sys.argv) >= 4:
    pin, pout = float(sys.argv[2]), float(sys.argv[3])
    cost = (tin * pin + tout * pout) / 1_000_000
    print("cost for this run:", round(cost, 6), "-> per 1000 queries:", round(cost / len(rows) * 1000, 4))
else:
    print("cost: run  python stats.py cheap IN_PRICE OUT_PRICE  (prices per 1M tokens from Google's pricing page; I have not verified any price)")