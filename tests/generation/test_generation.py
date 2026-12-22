"""Generation tests (Lesson 10): is the answer grounded in the chunk?"""

def test_answer_contains_expected_fact(pipeline, golden_dataset):
    for case in golden_dataset:
        result = pipeline.ask(case["question"])
        assert case["expected_answer_contains"] in result["answer"], case["id"]

def test_unknown_question_is_refused(pipeline):
    result = pipeline.ask("What is the capital of France?")
    assert "I do not know" in result["answer"]

def test_answer_comes_from_retrieved_chunk(pipeline):
    result = pipeline.ask("How many days of paid leave do employees get?")
    assert result["answer"] == result["chunks"][0]["text"]
