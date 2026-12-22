# RAG AI Testing Framework

A learning-in-progress framework for testing Retrieval-Augmented Generation (RAG)
and LLM features, built lesson by lesson.

## What this project will test

- **Retrieval** — did the system find the right source chunks?
- **Generation** — is the answer faithful to the retrieved context?
- **Evals** — quality scores with RAGAS, DeepEval, and LLM-as-a-judge
- **AI security** — prompt injection, jailbreak, and data-leakage checks with promptfoo

## Project structure

```text
rag_app/              Mini RAG application under test (Lesson 7)
data/golden_dataset/  Questions, expected answers, expected sources (Lesson 8)
tests/retrieval/      Context precision / recall tests (Lesson 9)
tests/generation/     Faithfulness / answer relevancy tests (Lesson 10)
tests/evals/          RAGAS and DeepEval suites (Lessons 11-12)
tests/security/       Prompt injection and leakage tests (Lessons 14-15)
promptfoo/            promptfoo configs and red-team scans (Lessons 13-15)
docs/                 Course map and learning notes
```

## Status

Skeleton created at the start of the course. Each folder fills in as its
lesson is completed, so the commit history shows the learning progress.

## Tech stack

Python, pytest, RAGAS, DeepEval, promptfoo (YAML configs).

## What is implemented

- `rag_app/` — mini RAG pipeline: chunking, embeddings, retriever, generator
- `data/documents.json` — sample HR/IT/travel documents
- `data/golden_dataset/golden.json` — golden questions with expected answers
- `tests/retrieval/` — retrieval tests + precision@k, recall@k, MRR metrics
- `tests/generation/` — grounded-answer and refusal tests
- `tests/evals/` — golden-dataset accuracy gate for CI
- `tests/security/` — prompt-injection and data-leakage tests
- `promptfoo/` — promptfoo eval config
- `.github/workflows/tests.yml` — CI runs pytest on every push

## Run the tests

```bash
pip install -r requirements.txt
python -m pytest -v
```

No API key is needed: the mini RAG app runs fully offline so every test
is deterministic in CI. RAGAS / DeepEval (Lesson 11) plug in on top of
the same golden dataset when an LLM key is available.
- `rag_app/reranker.py` — reranking second pass over retrieved chunks
- `tests/evals/llm_judge.py` — LLM-as-a-judge rubric (grounded/complete/safe)
- `tests/evals/ragas_eval.py` — RAGAS/DeepEval integration, runs when an API key is set
- `reports/generate_report.py` — writes `reports/eval-report.md` (accuracy + MRR)
- `docs/interview-qa.md` — interview questions and answers for this framework
