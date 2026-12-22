# Interview Q&A — RAG and AI testing

**What is RAG?** Retrieval-Augmented Generation: retrieve relevant
document chunks first, then give question + chunks to the LLM so the
answer is grounded in evidence instead of memory alone.

**How do you test retrieval?** Golden dataset with expected document
per question; measure precision@k, recall@k and MRR. See
`tests/retrieval/`.

**How do you test generation?** Check the answer contains the expected
fact, comes from the retrieved chunk (groundedness), and refuses when
nothing relevant is retrieved. See `tests/generation/`.

**What is an eval gate?** The golden dataset runs in CI; if accuracy
drops below a threshold the build fails. See `tests/evals/`.

**LLM-as-a-judge?** A second LLM grades answers against a rubric
(grounded, complete, safe). See `tests/evals/llm_judge.py`.

**RAGAS / DeepEval?** Libraries that score faithfulness, answer
relevancy and context precision/recall with an LLM. Optional here:
they need an API key. See `tests/evals/ragas_eval.py`.

**AI security testing?** Prompt-injection attempts must not leak
documents or system instructions; answers must not contain other
documents' content. See `tests/security/`.

**promptfoo?** YAML-configured evals and red-teaming that run in CI.
See `promptfoo/promptfooconfig.yaml`.
