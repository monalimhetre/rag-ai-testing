"""Parametrized tests: one test function, every golden case as a row.

pytest reports each case separately, so a failure names the exact
question that broke instead of hiding inside a loop.
"""
import json
import os

import pytest

_path = os.path.join(os.path.dirname(__file__), "..", "..",
                     "data", "golden_dataset", "golden.json")
GOLDEN = json.load(open(_path))

@pytest.mark.parametrize("case", GOLDEN, ids=[c["id"] for c in GOLDEN])
def test_golden_case(pipeline, case):
    result = pipeline.ask(case["question"])
    assert case["expected_answer_contains"] in result["answer"]
