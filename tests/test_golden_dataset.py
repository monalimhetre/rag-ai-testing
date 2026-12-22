import json
from pathlib import Path

SAMPLE = Path(__file__).resolve().parents[1] / "data" / "golden_dataset" / "sample.json"


def test_golden_dataset_sample_is_valid():
    cases = json.loads(SAMPLE.read_text(encoding="utf-8"))
    assert cases, "golden dataset must not be empty"
    for case in cases:
        assert case["question"]
        assert case["expected_answer"]
        assert case["case_type"] in {"grounded", "no-answer"}
