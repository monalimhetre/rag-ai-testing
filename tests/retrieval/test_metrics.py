from tests.retrieval.metrics import precision_at_k, recall_at_k, mean_reciprocal_rank

def test_precision_at_k():
    assert precision_at_k(["a", "b", "c"], {"a", "c"}, 3) == 2 / 3

def test_recall_at_k():
    assert recall_at_k(["a", "b"], {"a", "c"}, 2) == 0.5

def test_mean_reciprocal_rank():
    rankings = [(["a", "b"], {"a"}), (["x", "y"], {"y"})]
    assert mean_reciprocal_rank(rankings) == 0.75
