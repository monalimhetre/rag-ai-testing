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
