from retrieve2 import model, vectors, chunks

questions = [
    ("Can dogs stay here?", "should answer"),
    ("Is there internet?", "should answer"),
    ("Where do I park my car?", "should answer"),
    ("Can I cancel my booking?", "should answer"),
    ("Is there a swimming pool?", "should NOT"),
    ("Do you have a gym?", "should NOT"),
    ("What is the capital of France?", "should NOT"),
    ("Is breakfast included?", "should NOT"),
]

for question, label in questions:
    q = model.encode(question, normalize_embeddings=True)
    best = float((vectors @ q).max())
    print(f"{best:.3f}  {label:14}  {question}")