from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

q = model.encode("Can I bring my dog?", normalize_embeddings=True)
a = model.encode("Pets are not allowed.", normalize_embeddings=True)
b = model.encode("Free wifi is available.", normalize_embeddings=True)

print("dog vs pets:", float(q @ a))
print("dog vs wifi:", float(q @ b))