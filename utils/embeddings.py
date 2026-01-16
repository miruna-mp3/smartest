"""Manager Sentence Transformer optimizat."""

import os
import numpy as np
import pickle
from pathlib import Path
from functools import lru_cache

# Setează cache HuggingFace pe D: (evită problema de spațiu pe C:)
os.environ.setdefault("HF_HOME", "D:\\hf_cache")
os.environ.setdefault("TRANSFORMERS_CACHE", "D:\\hf_cache")

MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"
EMBEDDINGS_PATH = Path(__file__).parent.parent / "data" / "embeddings.pkl"
THRESHOLD = 0.75


class EmbeddingsManager:
    """Singleton pentru Sentence Transformer."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def _init_model(self):
        if self._initialized:
            return

        # Verifică dacă modelul e deja în cache
        cache_dir = Path(os.environ.get("HF_HOME", "D:\\hf_cache"))
        model_cached = (cache_dir / "hub").exists()

        if model_cached:
            print("Incarcare Sentence Transformer din cache...")
        else:
            print("Descarcare Sentence Transformer (prima rulare, ~100MB)...")
            print(f"  Cache: {cache_dir}")

        from sentence_transformers import SentenceTransformer
        self.model = SentenceTransformer(MODEL_NAME)
        self.model.max_seq_length = 128
        print("  Model incarcat!")

        # Incarca embeddings pre-calculate
        self.question_embeddings = None
        self.question_ids = None
        self.question_texts = None

        if EMBEDDINGS_PATH.exists():
            with open(EMBEDDINGS_PATH, "rb") as f:
                data = pickle.load(f)
            self.question_embeddings = data["embeddings"]
            self.question_ids = data["ids"]
            self.question_texts = data.get("texts", [])
            print(f"  {len(self.question_ids)} embeddings incarcate")
        else:
            print("  ATENTIE: embeddings.pkl nu exista! Ruleaza scripts/precompute.py")

        self._initialized = True

    def ensure_initialized(self):
        """Asigura ca modelul este incarcat."""
        if not self._initialized:
            self._init_model()

    @lru_cache(maxsize=5000)
    def encode(self, text: str) -> np.ndarray:
        """Encode un text cu caching."""
        self.ensure_initialized()
        return self.model.encode(text, normalize_embeddings=True)

    def encode_batch(self, texts: list) -> np.ndarray:
        """Encode batch (pentru precompute)."""
        self.ensure_initialized()
        return self.model.encode(
            texts,
            normalize_embeddings=True,
            batch_size=64,
            show_progress_bar=True
        )

    def find_similar(self, query: str, top_k: int = 1) -> list:
        """
        Gaseste cele mai similare intrebari.

        Returns:
            Lista de (question_id, similarity)
        """
        self.ensure_initialized()

        if self.question_embeddings is None:
            raise RuntimeError("Ruleaza scripts/precompute.py intai!")

        query_emb = self.encode(query)

        # Dot product = cosine similarity (embeddings normalizate)
        similarities = np.dot(self.question_embeddings, query_emb)

        top_idx = np.argsort(similarities)[-top_k:][::-1]

        return [(self.question_ids[i], float(similarities[i])) for i in top_idx]


# Singleton global
_manager = None


def get_embeddings() -> EmbeddingsManager:
    global _manager
    if _manager is None:
        _manager = EmbeddingsManager()
    return _manager
