"""Vector store: index chunk embeddings and search by similarity.

This is the in-memory version. Production swaps this class for
Chroma, Pinecone or pgvector behind the same two methods:
add(documents) and search(question, top_k).
"""
from rag_app.embeddings import embed, tokenize, cosine_similarity

class InMemoryVectorStore:
    def __init__(self):
        self.documents = []
        self.vocabulary = []
        self.vectors = []

    def add(self, documents):
        self.documents.extend(documents)
        vocab = set(self.vocabulary)
        for doc in documents:
            vocab.update(tokenize(doc["text"]))
        self.vocabulary = sorted(vocab)
        self.vectors = [embed(d["text"], self.vocabulary) for d in self.documents]

    def search(self, question, top_k=3):
        q_vector = embed(question, self.vocabulary)
        scored = [{**doc, "score": round(cosine_similarity(q_vector, vector), 4)}
                  for doc, vector in zip(self.documents, self.vectors)]
        scored.sort(key=lambda d: d["score"], reverse=True)
        return scored[:top_k]

    def __len__(self):
        return len(self.documents)
