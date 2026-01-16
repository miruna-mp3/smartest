"""Manager pentru intrebarile teoretice din JSON."""

import json
import random
from pathlib import Path
from typing import Optional

from utils.normalizer import normalize
from utils.embeddings import get_embeddings, THRESHOLD

JSON_PATH = Path(__file__).parent.parent / "data" / "course_questions.json"


class TheoryManager:
    """Singleton manager intrebari."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._loaded = False
        return cls._instance

    def _load(self):
        if self._loaded:
            return

        with open(JSON_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Flatten: toate intrebarile intr-un dict {id: question}
        self.questions = {}
        self.by_course = {}
        self.by_difficulty = {"usor": [], "mediu": [], "greu": []}
        self.course_names = {}

        for course in data.get("courses", []):
            course_id = course["course_id"]
            self.by_course[course_id] = []
            self.course_names[course_id] = course.get("course_name", course_id)

            for q in course.get("questions", []):
                q["course_id"] = course_id
                self.questions[q["id"]] = q
                self.by_course[course_id].append(q["id"])

                diff = q.get("difficulty", "mediu")
                if diff in self.by_difficulty:
                    self.by_difficulty[diff].append(q["id"])

        print(f"  {len(self.questions)} intrebari teoretice incarcate")
        self._loaded = True

    def ensure_loaded(self):
        """Asigura ca datele sunt incarcate."""
        if not self._loaded:
            self._load()

    def get_random(
        self,
        course: Optional[str] = None,
        difficulty: Optional[str] = None,
        exclude: Optional[list] = None
    ) -> dict:
        """Returneaza o intrebare random."""
        self.ensure_loaded()
        exclude = exclude or []

        # Filtrare
        if course and course in self.by_course:
            candidates = self.by_course[course]
        elif difficulty and difficulty in self.by_difficulty:
            candidates = self.by_difficulty[difficulty]
        else:
            candidates = list(self.questions.keys())

        # Exclude
        candidates = [c for c in candidates if c not in exclude]

        if not candidates:
            candidates = list(self.questions.keys())

        return self.questions[random.choice(candidates)]

    def get_by_id(self, qid: str) -> Optional[dict]:
        """Returneaza intrebarea dupa ID."""
        self.ensure_loaded()
        return self.questions.get(qid)

    def find_by_text(self, user_query: str) -> Optional[dict]:
        """
        Cauta intrebarea cea mai similara cu query-ul userului.
        Foloseste Sentence Transformer.
        """
        self.ensure_loaded()
        normalized = normalize(user_query)

        try:
            embeddings = get_embeddings()
            results = embeddings.find_similar(normalized, top_k=1)

            if results:
                qid, similarity = results[0]
                if similarity >= THRESHOLD:
                    return self.questions.get(qid)
        except Exception as e:
            print(f"Eroare find_by_text: {e}")

        return None

    def get_courses(self) -> list:
        """Lista de cursuri cu nume."""
        self.ensure_loaded()
        return [
            {"id": cid, "name": self.course_names.get(cid, cid)}
            for cid in self.by_course.keys()
        ]

    def get_stats(self) -> dict:
        """Statistici despre intrebari."""
        self.ensure_loaded()
        return {
            "total": len(self.questions),
            "by_course": {k: len(v) for k, v in self.by_course.items()},
            "by_difficulty": {k: len(v) for k, v in self.by_difficulty.items()}
        }


# Singleton
_manager = None


def get_theory() -> TheoryManager:
    global _manager
    if _manager is None:
        _manager = TheoryManager()
    return _manager
