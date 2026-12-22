import json
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from rag_app.pipeline import RagPipeline

ROOT = os.path.join(os.path.dirname(__file__), "..")

@pytest.fixture(scope="session")
def documents():
    with open(os.path.join(ROOT, "data", "documents.json")) as f:
        return json.load(f)

@pytest.fixture(scope="session")
def golden_dataset():
    path = os.path.join(ROOT, "data", "golden_dataset", "golden.json")
    with open(path) as f:
        return json.load(f)

@pytest.fixture(scope="session")
def pipeline(documents):
    return RagPipeline(documents)
