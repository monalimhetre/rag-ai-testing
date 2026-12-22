"""Very small embedding: word-count vectors (Lesson 3: Embeddings).

Real systems use a neural embedding model. This simple version keeps
the framework runnable offline with no API key, so every test can
run in CI. The interface is the same: text in, vector of numbers out.
"""
import math
import re
from collections import Counter

STOPWORDS = {"the", "a", "an", "is", "are", "of", "to", "in", "on", "for",
             "what", "how", "many", "much", "do", "does", "i", "me", "my",
             "can", "must", "be", "per", "and", "or", "it", "this", "that"}

def tokenize(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [w for w in words if w not in STOPWORDS]

def embed(text, vocabulary):
    counts = Counter(tokenize(text))
    return [counts.get(word, 0) for word in vocabulary]

def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)
