import os, requests
from dotenv import load_dotenv

load_dotenv()
URL = "http://127.0.0.1:8000/chat"
GOOD = {"x-gateway-secret": os.environ["GATEWAY_SECRET"]}
body = {"listing_id": "villa1", "question": "Is there wifi?"}

for label, headers in [("no secret", {}), ("wrong secret", {"x-gateway-secret": "nope"}), ("right secret", GOOD)]:
    r = requests.post(URL, json=body, headers=headers, timeout=30)
    print(label, r.status_code, r.text[:150])

r = requests.post(URL, json={"listing_id": "villa99", "question": "hi"}, headers=GOOD, timeout=30)
print("unknown listing", r.status_code, r.text[:100])