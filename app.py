import os, secrets
from dotenv import load_dotenv
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field
from pipeline import run, index

load_dotenv()
SECRET = os.environ.get("GATEWAY_SECRET", "")

app = FastAPI()

class ChatIn(BaseModel):
    listing_id: str
    question: str = Field(min_length=1, max_length=300)

@app.post("/chat")
def chat(body: ChatIn, x_gateway_secret: str = Header(default="")):
    if not SECRET or not secrets.compare_digest(x_gateway_secret.encode(), SECRET.encode()):
        raise HTTPException(status_code=401, detail="unauthorized")
    if body.listing_id not in index:
        raise HTTPException(status_code=404, detail="unknown listing")
    r = run(body.question, body.listing_id)
    return {
        "answer": r["answer"],
        "tier": r["tier"],
        "tokens_in": r.get("tokens_in", 0),
        "tokens_out": r.get("tokens_out", 0),
        "cached": r["cached"],
    }