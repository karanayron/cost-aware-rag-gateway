import json, os, time
from dotenv import load_dotenv

load_dotenv()

class DictCache:
    def __init__(self):
        self.data = {}

    def get(self, key):
        item = self.data.get(key)
        if item is None:
            return None
        value, expires = item
        if expires is not None and time.time() > expires:
            del self.data[key]
            return None
        return value

    def set(self, key, value, ttl=3600):
        self.data[key] = (value, None if ttl is None else time.time() + ttl)

class RedisCache:
    def __init__(self, url):
        import redis
        self.r = redis.Redis.from_url(url, decode_responses=True, socket_connect_timeout=2)
        self.r.ping()

    def get(self, key):
        raw = self.r.get(key)
        return None if raw is None else json.loads(raw)

    def set(self, key, value, ttl=3600):
        self.r.set(key, json.dumps(value), ex=ttl)

def make_cache():
    url = os.environ.get("REDIS_URL", "redis://localhost:6379")
    try:
        return RedisCache(url), "redis"
    except Exception as e:
        print("Redis not available, using dict:", type(e).__name__)
        return DictCache(), "dict"

cache, BACKEND = make_cache()

def get_version(listing_id):
    return cache.get("ver|" + listing_id) or 1

def bump_version(listing_id):
    new = get_version(listing_id) + 1
    cache.set("ver|" + listing_id, new, ttl=None)
    return new

def make_key(listing_id, question):
    q = " ".join(question.lower().split()).rstrip("?!. ")
    return f"{listing_id}|v{get_version(listing_id)}|{q}"