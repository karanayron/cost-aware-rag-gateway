from pipeline import run
from cache import cache, bump_version, get_version, BACKEND

print("backend:", BACKEND, "| version:", get_version("villa1"))
a = run("Is there wifi?", "villa1")
b = run("Is there wifi?", "villa1")
print("first call cached:", a["cached"], "| second call cached:", b["cached"], b["cache_type"])
print("bumped to version", bump_version("villa1"))
c = run("Is there wifi?", "villa1")
print("after bump cached:", c["cached"], c["cache_type"])
if BACKEND == "redis":
    for k in cache.r.scan_iter("*"):
        print(k, "ttl:", cache.r.ttl(k))