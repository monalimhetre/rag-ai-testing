"""Eval report: run the golden dataset and write a Markdown report.

Usage: python reports/generate_report.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from rag_app.pipeline import RagPipeline
from tests.retrieval.metrics import precision_at_k, recall_at_k, mean_reciprocal_rank

ROOT = os.path.join(os.path.dirname(__file__), "..")

def main():
    documents = json.load(open(os.path.join(ROOT, "data", "documents.json")))
    golden = json.load(open(os.path.join(ROOT, "data", "golden_dataset", "golden.json")))
    pipeline = RagPipeline(documents)
    lines = ["# RAG eval report", "", "| Case | Retrieved | Expected | Answer ok |",
             "|---|---|---|---|"]
    rankings, passed = [], 0
    for case in golden:
        result = pipeline.ask(case["question"], top_k=3)
        ids = [c["id"] for c in result["chunks"]]
        ok = case["expected_answer_contains"] in result["answer"]
        passed += ok
        if case["expected_doc"]:
            rankings.append((ids, {case["expected_doc"]}))
        lines.append(f"| {case['id']} | {ids[0]} | {case['expected_doc']} | {ok} |")
    lines += ["", f"Accuracy: {passed}/{len(golden)}",
              f"MRR: {mean_reciprocal_rank(rankings):.2f}"]
    out = os.path.join(os.path.dirname(__file__), "eval-report.md")
    open(out, "w").write("\n".join(lines) + "\n")
    print(f"Wrote {out}: accuracy {passed}/{len(golden)}")

if __name__ == "__main__":
    main()
