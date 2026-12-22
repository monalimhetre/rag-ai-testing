"""HTTP API layer (optional): serve the pipeline over REST.

Run with: uvicorn rag_app.api:app --reload
FastAPI is an optional dependency; the tests below import this module
only when it is installed, so CI without it still passes.
"""
import json
import os

try:
    from fastapi import FastAPI
    from pydantic import BaseModel
except ImportError:  # pragma: no cover
    FastAPI = None

if FastAPI is not None:
    from rag_app.pipeline import RagPipeline

    _root = os.path.join(os.path.dirname(__file__), "..")
    _docs = json.load(open(os.path.join(_root, "data", "documents.json")))
    _pipeline = RagPipeline(_docs)

    app = FastAPI(title="RAG Testing Framework")

    class AskRequest(BaseModel):
        question: str
        top_k: int = 3

    @app.get("/health")
    def health():
        return {"status": "ok", "documents": len(_docs)}

    @app.post("/ask")
    def ask(request: AskRequest):
        return _pipeline.ask(request.question, top_k=request.top_k)
