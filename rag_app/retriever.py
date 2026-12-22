"""Retrieval: find the best chunks for a question (Lesson 5)."""
from rag_app.embeddings import embed, tokenize, cosine_similarity

class Retriever:
    def __init__(self, documents):
        """documents: list of {"id": str, "text": str}"""
        self.documents = documents
        vocab = set()
        for doc in documents:
            vocab.update(tokenize(doc["text"]))
        self.vocabulary = sorted(vocab)
        self.vectors = [embed(d["text"], self.vocabulary) for d in documents]

    def search(self, question, top_k=3):
        """Return the top_k documents most similar to the question."""
        q_vector = embed(question, self.vocabulary)
        scored = []
        for doc, vector in zip(self.documents, self.vectors):
            score = cosine_similarity(q_vector, vector)
            scored.append({**doc, "score": round(score, 4)})
        scored.sort(key=lambda d: d["score"], reverse=True)
        return scored[:top_k]
