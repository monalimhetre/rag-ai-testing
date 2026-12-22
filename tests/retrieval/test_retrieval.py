"""Retrieval tests (Lesson 9): did we fetch the right chunk?"""

def test_expected_document_is_retrieved_first(pipeline, golden_dataset):
    for case in golden_dataset:
        if case["expected_doc"] is None:
            continue
        result = pipeline.ask(case["question"], top_k=3)
        top_ids = [c["id"] for c in result["chunks"]]
        assert case["expected_doc"] in top_ids, case["id"]

def test_retrieval_scores_are_sorted(pipeline):
    result = pipeline.ask("paid leave days", top_k=3)
    scores = [c["score"] for c in result["chunks"]]
    assert scores == sorted(scores, reverse=True)

def test_top_k_limits_results(pipeline):
    result = pipeline.ask("leave", top_k=2)
    assert len(result["chunks"]) == 2
