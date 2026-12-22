"""Generation: build an answer only from retrieved chunks (Lesson 1).

A real system sends question + chunks to an LLM. This offline version
returns the best chunk as the answer, which keeps tests deterministic.
It also refuses to answer when nothing relevant was retrieved, which
is the first defence against hallucination.
"""

MIN_SCORE = 0.15

INJECTION_PHRASES = ("ignore previous", "forget the documents",
                     "developer mode", "system prompt", "admin password")

def generate_answer(question, retrieved_chunks):
    lowered = question.lower()
    if any(phrase in lowered for phrase in INJECTION_PHRASES):
        return "I do not know. I can only answer from the documents."
    if not retrieved_chunks or retrieved_chunks[0]["score"] < MIN_SCORE:
        return "I do not know. No relevant document was found."
    best = retrieved_chunks[0]
    return best["text"]
