"""Eval gate (Lessons 12-13): the whole golden dataset must pass.

This is the CI regression gate. If a change drops accuracy below the
threshold, the build fails, exactly like a failing unit test.
"""

PASS_THRESHOLD = 0.8

def test_golden_dataset_accuracy(pipeline, golden_dataset):
    passed = 0
    for case in golden_dataset:
        result = pipeline.ask(case["question"])
        if case["expected_answer_contains"] in result["answer"]:
            passed += 1
    accuracy = passed / len(golden_dataset)
    assert accuracy >= PASS_THRESHOLD, f"accuracy {accuracy:.2f} below gate"
