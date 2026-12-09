from sentence_transformers import SentenceTransformer

MIN_SCORE = 0.3
model = SentenceTransformer("all-MiniLM-L6-v2")

with open("listing.txt", encoding="utf-8") as f:
    chunks = f.read().splitlines()
vectors = model.encode(chunks, normalize_embeddings=True)

def retrieve(question, k=3):
    q = model.encode(question, normalize_embeddings=True)
    scores = vectors @ q
    top = scores.argsort()[::-1][:k]
    return [(float(scores[i]), chunks[i]) for i in top if scores[i] >= MIN_SCORE]

for question in [
    "Can I bring my dog?",
    "Is there a swimming pool?",
    "Is wifi free?",
    "What time can I arrive?",
]:
    print(question, "->", retrieve(question))