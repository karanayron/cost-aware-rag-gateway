from pipeline import run

tests = [
    ("villa1", "Is there wifi?"),
    ("villa1", "Can I bring my dog?"),
    ("villa2", "Can I bring my dog?"),
    ("villa3", "What do guests say about this place?"),
]
for lid, q in tests:
    r = run(q, lid)
    print(lid, r["cache_type"], r.get("top_score"), r["tier"], r["answer"], r["total_seconds"])