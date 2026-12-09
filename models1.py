import os, requests
from dotenv import load_dotenv

load_dotenv()
res = requests.get(
    "https://generativelanguage.googleapis.com/v1beta/models",
    headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]},
    params={"pageSize": 100},
    timeout=30,
)
res.raise_for_status()
for m in res.json()["models"]:
    if "flash" in m["name"]:
        print(m["name"])

print("next page:", res.json().get("nextPageToken"))