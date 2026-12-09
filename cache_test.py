import time
from cache import cache, make_key

k1 = make_key("villa1", "Is wifi free?")
k2 = make_key("villa1", "  is WIFI   free ")
k3 = make_key("villa2", "Is wifi free?")
print(k1 == k2, k1 == k3)

cache.set(k1, "Yes", ttl=2)
print(cache.get(k1))
time.sleep(3)
print(cache.get(k1))