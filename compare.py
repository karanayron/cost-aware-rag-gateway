import json, sys

pin = float(sys.argv[1]) if len(sys.argv) > 1 else None
pout = float(sys.argv[2]) if len(sys.argv) > 2 else None

def load(name):
    with open(name, encoding="utf-8") as f:
        return json.load(f)

def pct(values, p):
    values = sorted(values)
    return values[min(len(values) - 1, int(p / 100 * len(values)))] if values else 0

def summary(rows):
    calls = [r for r in rows if not r["cached"] and r["tier"] != "skipped"]
    lat = [r["seconds"] for r in calls]
    tin = sum(r["tokens_in"] for r in rows)
    tout = sum(r["tokens_out"] for r in rows)
    out = {"correct": sum(r["ok"] for r in rows), "total": len(rows), "llm_calls": len(calls),
           "cache_hits": sum(r["cached"] for r in rows),
           "tokens_in": tin, "tokens_out": tout, "p50_sec": pct(lat, 50), "p95_sec": pct(lat, 95)}
    if pin is not None:
        out["cost_per_1000"] = round((tin * pin + tout * pout) / 1_000_000 / len(rows) * 1000, 4)
    return out

base, gate = load("eval_baseline.json"), load("eval_cheap.json")
a, b = summary(base), summary(gate)
print("metric".ljust(16), "baseline".ljust(12), "gateway")
for k in a:
    print(k.ljust(16), str(a[k]).ljust(12), b[k])
for kind in sorted({r["kind"] for r in gate}):
    x = [r for r in base if r["kind"] == kind]
    y = [r for r in gate if r["kind"] == kind]
    print(kind.ljust(16), f"{sum(r['ok'] for r in x)}/{len(x)}".ljust(12), f"{sum(r['ok'] for r in y)}/{len(y)}")