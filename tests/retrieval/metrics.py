"""Retrieval metrics (Lesson 9).

precision@k: of the k chunks fetched, how many were relevant?
recall@k: of all relevant chunks, how many did we fetch?
MRR: how high did the first relevant chunk rank?
"""

def precision_at_k(retrieved_ids, relevant_ids, k):
    top = retrieved_ids[:k]
    if not top:
        return 0.0
    hits = sum(1 for doc_id in top if doc_id in relevant_ids)
    return hits / len(top)

def recall_at_k(retrieved_ids, relevant_ids, k):
    if not relevant_ids:
        return 0.0
    top = set(retrieved_ids[:k])
    return len(top & set(relevant_ids)) / len(relevant_ids)

def mean_reciprocal_rank(rankings):
    """rankings: list of (retrieved_ids, relevant_ids) per question."""
    total = 0.0
    for retrieved_ids, relevant_ids in rankings:
        for rank, doc_id in enumerate(retrieved_ids, start=1):
            if doc_id in relevant_ids:
                total += 1 / rank
                break
    return total / len(rankings) if rankings else 0.0
