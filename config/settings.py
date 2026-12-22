"""Framework configuration in one place.

Every tunable value lives here, so tests and the app never hard-code
numbers. Values can be overridden with environment variables, which
is how CI runs the same code with different settings.
"""
import os
from dataclasses import dataclass

@dataclass
class Settings:
    chunk_size: int = 200
    chunk_overlap: int = 40
    top_k: int = 3
    min_score: float = 0.15
    accuracy_gate: float = 0.8
    data_dir: str = "data"

def load_settings():
    settings = Settings()
    if os.environ.get("RAG_TOP_K"):
        settings.top_k = int(os.environ["RAG_TOP_K"])
    if os.environ.get("RAG_MIN_SCORE"):
        settings.min_score = float(os.environ["RAG_MIN_SCORE"])
    return settings
