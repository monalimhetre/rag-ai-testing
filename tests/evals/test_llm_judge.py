from tests.evals.llm_judge import judge_answer

def test_judge_passes_grounded_answer(pipeline):
    result = pipeline.ask("How many days of paid leave do employees get?")
    scores = judge_answer(result["answer"], result["chunks"][0]["text"], "20 days")
    assert scores["passed"]

def test_judge_fails_ungrounded_answer():
    scores = judge_answer("Employees get 99 days.", "Employees get 20 days.", "20 days")
    assert not scores["passed"]
