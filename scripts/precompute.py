"""
Ruleaza O SINGURA DATA dupa ce ai JSON-ul!
Usage: python scripts/precompute.py
"""

import json
import pickle
import sys
from pathlib import Path

# Adauga directorul parinte in path
sys.path.insert(0, str(Path(__file__).parent.parent))

from sentence_transformers import SentenceTransformer

JSON_PATH = Path(__file__).parent.parent / "data" / "course_questions.json"
OUTPUT_PATH = Path(__file__).parent.parent / "data" / "embeddings.pkl"
MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"


def normalize_text(text):
    """Normalizare simpla fara spaCy."""
    import re
    if not text:
        return ""
    text = text.lower()
    # Diacritice
    diacritics = str.maketrans("ăâîșțĂÂÎȘȚşţŞŢ", "aaistAAISTstST")
    text = text.translate(diacritics)
    # Punctuatie
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return " ".join(text.split())


def main():
    print("=" * 50)
    print("PRECOMPUTE EMBEDDINGS")
    print("=" * 50)

    # Incarca JSON
    print(f"\nIncarcare {JSON_PATH}...")
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Colecteaza toate variatiile
    all_texts = []
    all_ids = []

    for course in data.get("courses", []):
        for q in course.get("questions", []):
            qid = q["id"]

            # Adauga question_display normalizat
            all_texts.append(normalize_text(q["question_display"]))
            all_ids.append(qid)

            # Adauga toate variatiile
            for var in q.get("question_variations", []):
                norm_var = normalize_text(var)
                if norm_var and norm_var not in all_texts:
                    all_texts.append(norm_var)
                    all_ids.append(qid)

    print(f"   {len(all_texts)} variatii din {len(set(all_ids))} intrebari")

    # Incarca model
    print(f"\nIncarcare model {MODEL_NAME}...")
    model = SentenceTransformer(MODEL_NAME)

    # Encode
    print("\nCalculare embeddings...")
    embeddings = model.encode(
        all_texts,
        normalize_embeddings=True,
        batch_size=64,
        show_progress_bar=True
    )

    # Salveaza
    OUTPUT_PATH.parent.mkdir(exist_ok=True)

    with open(OUTPUT_PATH, "wb") as f:
        pickle.dump({
            "embeddings": embeddings,
            "ids": all_ids,
            "texts": all_texts
        }, f)

    size_mb = OUTPUT_PATH.stat().st_size / (1024 * 1024)
    print(f"\nSalvat: {OUTPUT_PATH} ({size_mb:.1f} MB)")
    print("\nGATA! Poti porni aplicatia.")


if __name__ == "__main__":
    main()
