from pipeline import model, vectors

questions = [
    "Is there a hot tub?",
    "Can I throw a party here?",
    "Is breakfast included?",
    "How far is the nearest hospital?",
    "Can I bring my dog?",
    "Is there internet?",
]

for question in questions:
    q = model.encode(question, normalize_embeddings=True)
    print(f"{float((vectors @ q).max()):.3f}  {question}")