# Architecture

```
documents -> document_loader -> chunking -> embeddings -> vector_store
                                                                |
question -------------------------------------------------> retriever
                                                                |
                                                          reranker
                                                                |
                                                          generator
                                                                |
                                                             answer
```

- `config/settings.py` — every tunable value, env-overridable
- `rag_app/` — loader, chunking, embeddings, vector store, retriever,
  reranker, generator, pipeline, optional FastAPI layer
- `data/` — sample documents and the golden dataset
- `tests/retrieval/` — precision@k, recall@k, MRR
- `tests/generation/` — groundedness, refusal, parametrized golden cases
- `tests/evals/` — accuracy gate, LLM-as-a-judge, RAGAS integration
- `tests/security/` — prompt injection and data leakage
- `promptfoo/` — YAML evals for CI
- `reports/` — eval report generator (accuracy + MRR)

Design rule: everything runs offline with no API key, so CI is
deterministic. Real embedding/LLM/RAGAS calls plug in behind the
same interfaces when a key is available.
