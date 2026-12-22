from tests.evals.ragas_eval import build_ragas_dataset, run_ragas

def test_ragas_dataset_shape(pipeline, golden_dataset):
    rows = build_ragas_dataset(pipeline, golden_dataset)
    assert len(rows) == len(golden_dataset)
    assert set(rows[0]) == {"question", "answer", "contexts", "ground_truth"}

def test_ragas_skips_without_api_key(pipeline, golden_dataset, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert run_ragas(pipeline, golden_dataset) == {"skipped": "OPENAI_API_KEY not set"}
