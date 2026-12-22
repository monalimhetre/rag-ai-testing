"""Reranking (Lesson 5): second pass over retrieved chunks.

Retrieval is fast and rough. Reranking is slower and careful: it
re-scores the top chunks by exact question-word overlap and keeps
the best ones. Real systems use a cross-encoder model here.
"""
from rag_app.embeddings import tokenize

def rerank(question, chunks, top_n=2):
    q_words = set(tokenize(question))
    for chunk in chunks:
        overlap = len(q_words & set(tokenize(chunk["text"])))
        chunk["rerank_score"] = overlap
    ranked = sorted(chunks, key=lambda c: c["rerank_score"], reverse=True)
    return ranked[:top_n]
