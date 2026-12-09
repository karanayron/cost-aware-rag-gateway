import os, requests
from dotenv import load_dotenv

load_dotenv()
res = requests.post(
    "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent",
    headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]},
    json={"contents": [{"parts": [{"text": "Say hello in one word."}]}]},
    timeout=30,
)
print(res.status_code)
for line in res.text.splitlines():
    if any(w in line.lower() for w in ("quota", "perday", "perminute", "retry", "model")):
        print(line.strip())