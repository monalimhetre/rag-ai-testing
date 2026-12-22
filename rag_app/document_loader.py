"""Document loading: read source files and chunk them for indexing.

Supports .txt, .md and .json today. A production system adds PDF and
web loaders here; the output shape never changes: a list of
{"id": ..., "text": ...} chunks ready for the retriever.
"""
import json
import os

from rag_app.chunking import chunk_text

def load_documents(path):
    """Load documents from a JSON file or a folder of text files."""
    if os.path.isdir(path):
        documents = []
        for name in sorted(os.listdir(path)):
            if name.endswith((".txt", ".md")):
                text = open(os.path.join(path, name)).read()
                documents.append({"id": name.rsplit(".", 1)[0], "text": text})
        return documents
    with open(path) as f:
        return json.load(f)

def chunk_documents(documents, chunk_size=200, overlap=40):
    """Split every document into chunks with stable chunk ids."""
    chunks = []
    for doc in documents:
        for index, piece in enumerate(chunk_text(doc["text"], chunk_size, overlap)):
            chunks.append({"id": f"{doc['id']}#chunk-{index}",
                           "source_id": doc["id"], "text": piece})
    return chunks
