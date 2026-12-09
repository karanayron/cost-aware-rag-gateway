from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
v = model.encode("Does this place have wifi?", normalize_embeddings=True)

print(len(v))
print(v[:5])