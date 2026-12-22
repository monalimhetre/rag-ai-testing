from config.settings import load_settings
from rag_app.document_loader import chunk_documents
from rag_app.vector_store import InMemoryVectorStore

def test_settings_defaults():
    settings = load_settings()
    assert settings.top_k == 3
    assert settings.accuracy_gate == 0.8

def test_chunk_documents_keeps_source(documents):
    chunks = chunk_documents(documents, chunk_size=80, overlap=10)
    assert all("source_id" in c for c in chunks)
    assert len(chunks) >= len(documents)

def test_vector_store_search(documents):
    store = InMemoryVectorStore()
    store.add(documents)
    assert len(store) == len(documents)
    results = store.search("paid leave days", top_k=1)
    assert results[0]["id"] == "hr-leave"
