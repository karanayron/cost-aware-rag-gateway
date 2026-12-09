import os, time, requests
from dotenv import load_dotenv

load_dotenv()
KEY = os.environ["GEMINI_API_KEY"]

def ask(model, prompt, timeout=30):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    t = time.time()
    try:
        res = requests.post(
            url,
            headers={"x-goog-api-key": KEY},
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=timeout,
        )
    except requests.exceptions.Timeout:
        return {"ok": False, "error": "timeout", "seconds": round(time.time() - t, 2)}

    if not res.ok:
        return {"ok": False, "error": f"http {res.status_code}", "detail": res.text[:300], "seconds": round(time.time() - t, 2)}

    data = res.json()
    usage = data.get("usageMetadata", {})
    if "candidatesTokenCount" not in usage:
        print("DEBUG", str(data)[:600])
    parts = data.get("candidates", [{}])[0].get("content", {}).get("parts", [])
    return {
        "ok": True,
        "answer": parts[0].get("text", "") if parts else "",
        "tokens_in": usage.get("promptTokenCount", 0),
        "tokens_out": usage.get("candidatesTokenCount", 0),
        "model": data.get("modelVersion"),
        "seconds": round(time.time() - t, 2),
    }