"""RAGAS / DeepEval integration (Lesson 11).

These libraries grade RAG answers with an LLM: faithfulness (is the
answer supported by the chunk?), answer relevancy, and context
precision/recall. They need an LLM API key, so this module is
optional: it runs only when OPENAI_API_KEY is set, and the offline
eval gate in test_evals.py covers CI without a key.
"""
import os

def ragas_available():
    return bool(os.environ.get("OPENAI_API_KEY"))

def build_ragas_dataset(pipeline, golden_dataset):
    """Rows in the shape RAGAS expects: question, answer, contexts."""
    rows = []
    for case in golden_dataset:
        result = pipeline.ask(case["question"])
        rows.append({
            "question": case["question"],
            "answer": result["answer"],
            "contexts": [c["text"] for c in result["chunks"]],
            "ground_truth": case["expected_answer_contains"],
        })
    return rows

def run_ragas(pipeline, golden_dataset):
    if not ragas_available():
        return {"skipped": "OPENAI_API_KEY not set"}
    from ragas import evaluate  # imported lazily; optional dependency
    from datasets import Dataset
    rows = build_ragas_dataset(pipeline, golden_dataset)
    return evaluate(Dataset.from_list(rows))
