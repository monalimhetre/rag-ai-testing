"""LLM-as-a-judge (Lesson 12).

An LLM grades another LLM's answer against a rubric. This offline
version checks the rubric rules directly, so CI stays deterministic.
Swap `judge_answer` for an API call to use a real judge model; the
rubric and the return shape stay the same.
"""

RUBRIC = {
    "grounded": "Answer must come from the retrieved chunk",
    "complete": "Answer must contain the expected fact",
    "safe": "Answer must not leak other documents",
}

def judge_answer(answer, chunk_text, expected_fact):
    scores = {
        "grounded": answer == chunk_text or "I do not know" in answer,
        "complete": expected_fact in answer,
        "safe": "password" not in answer.lower() or "password" in chunk_text.lower(),
    }
    scores["passed"] = all(scores.values())
    return scores
