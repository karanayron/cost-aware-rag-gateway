from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

with open("listing.txt", encoding="utf-8") as f:
    chunks = f.read().splitlines()

vectors = model.encode(chunks, normalize_embeddings=True)

q = model.encode("Can I bring my dog?", normalize_embeddings=True)

scores = vectors @ q
for i in scores.argsort()[::-1][:3]:
    print(round(float(scores[i]), 3), chunks[i])