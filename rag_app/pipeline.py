"""End-to-end RAG pipeline: retrieve first, generate second."""
from rag_app.retriever import Retriever
from rag_app.generator import generate_answer

class RagPipeline:
    def __init__(self, documents):
        self.retriever = Retriever(documents)

    def ask(self, question, top_k=3):
        chunks = self.retriever.search(question, top_k=top_k)
        answer = generate_answer(question, chunks)
        return {"question": question, "chunks": chunks, "answer": answer}
