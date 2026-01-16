"""Verificare răspuns cu Sentence Transformer și matching semantic pentru concepte."""

import numpy as np
from dataclasses import dataclass, field
from typing import Dict, List
from .normalizer import normalize
from .embeddings import get_embeddings

# Configurație
SEMANTIC_THRESHOLD = 0.6  # Prag pentru a considera un concept "găsit"
KEYWORD_BOOST = 0.15      # Bonus dacă conceptul e găsit ca keyword


@dataclass
class ConceptMatch:
    """Rezultatul match-ului pentru un concept individual."""
    concept: str
    similarity: float
    found_as_keyword: bool
    best_variant: str


@dataclass
class CheckResult:
    """Rezultatul complet al verificării."""
    score: float                          # 0.0 - 1.0 (scor final)
    is_correct: bool                      # score >= 0.7
    is_partial: bool                      # 0.4 <= score < 0.7
    matched: List[str]                    # concepte găsite (similarity >= threshold)
    missing: List[str]                    # concepte lipsă
    wrong: List[str]                      # indicatori greșiți găsiți
    feedback: str

    # Breakdown detaliat
    semantic_score: float = 0.0           # similaritate cu răspunsul corect
    concept_score: float = 0.0            # media similarităților conceptelor
    keyword_bonus: float = 0.0            # bonus pentru keywords găsite

    # Detalii per concept
    concept_details: Dict[str, float] = field(default_factory=dict)


def check_answer(user_answer: str, question: dict) -> CheckResult:
    """
    Verifică răspunsul utilizatorului folosind matching semantic.

    Scoring nou:
        - 50% similaritate semantică globală (answer vs correct_answer)
        - 35% media similarităților conceptelor (cosine per concept)
        - 15% bonus pentru keywords găsite exact

    Args:
        user_answer: Răspunsul scris de utilizator
        question: Dict-ul întrebării din JSON

    Returns:
        CheckResult cu scor și feedback detaliat
    """
    # Normalizare cu lemmatizare
    normalized = normalize(user_answer, lemmatize=True)

    if not normalized.strip():
        return CheckResult(
            score=0.0,
            is_correct=False,
            is_partial=False,
            matched=[],
            missing=question.get("key_concepts", []),
            wrong=[],
            feedback="Răspunsul este gol."
        )

    wrong = []
    matched = []
    missing = []
    concept_details = {}

    # ===== PASUL 1: Verifică wrong_indicators =====
    for indicator in question.get("wrong_indicators", []):
        indicator_norm = normalize(indicator, lemmatize=False)
        if indicator_norm in normalized:
            wrong.append(indicator)

    # Penalizare pentru indicatori greșiți
    wrong_penalty = min(len(wrong) * 0.25, 0.5)

    # ===== PASUL 2: Calcul SEMANTIC SCORE global =====
    semantic_score = 0.0
    try:
        embeddings = get_embeddings()
        embeddings.ensure_initialized()

        # Embedding pentru răspunsul utilizatorului
        user_emb = embeddings.encode(normalized)

        # Embedding pentru răspunsul corect
        correct_answer = question.get("answer_normalized", "")
        if correct_answer:
            correct_emb = embeddings.encode(correct_answer)
            semantic_score = float(np.dot(user_emb, correct_emb))
            semantic_score = max(0.0, min(1.0, semantic_score))

    except Exception as e:
        print(f"Warning: Semantic scoring failed: {e}")
        semantic_score = 0.0

    # ===== PASUL 3: Matching semantic pentru CONCEPTE =====
    key_concepts = question.get("key_concepts", [])
    alternatives = question.get("alternative_terms", {})

    concept_similarities = []
    keyword_matches = 0

    for concept in key_concepts:
        # Toate variantele pentru acest concept
        variants = [concept]
        alt_terms = alternatives.get(concept, [])
        if isinstance(alt_terms, list):
            variants.extend(alt_terms)
        elif isinstance(alt_terms, dict):
            # Suport pentru format nou cu exact/semantic/lemmas
            variants.extend(alt_terms.get("exact", []))
            variants.extend(alt_terms.get("semantic", []))
            variants.extend(alt_terms.get("lemmas", []))

        # Calculează similaritatea semantică maximă
        max_similarity = 0.0
        best_variant = concept
        found_keyword = False

        try:
            embeddings = get_embeddings()

            for variant in variants:
                # Verifică keyword match
                variant_norm = normalize(variant, lemmatize=False)
                if variant_norm in normalized:
                    found_keyword = True

                # Calculează similaritate semantică
                try:
                    variant_emb = embeddings.encode(variant_norm)
                    sim = float(np.dot(user_emb, variant_emb))
                    if sim > max_similarity:
                        max_similarity = sim
                        best_variant = variant
                except:
                    pass

        except:
            # Fallback: doar keyword match
            for variant in variants:
                variant_norm = normalize(variant, lemmatize=False)
                if variant_norm in normalized:
                    found_keyword = True
                    max_similarity = 1.0
                    best_variant = variant
                    break

        # Aplică boost pentru keyword match
        if found_keyword:
            keyword_matches += 1
            max_similarity = min(1.0, max_similarity + KEYWORD_BOOST)

        # Salvează detaliile
        concept_details[concept] = round(max_similarity, 2)
        concept_similarities.append(max_similarity)

        # Determină dacă conceptul e "găsit"
        if max_similarity >= SEMANTIC_THRESHOLD:
            matched.append(concept)
        else:
            missing.append(concept)

    # ===== PASUL 4: Calcul SCOR FINAL =====

    # Media similarităților conceptelor
    if concept_similarities:
        concept_score = sum(concept_similarities) / len(concept_similarities)
    else:
        concept_score = 1.0 if not key_concepts else 0.0

    # Bonus pentru keywords (proporțional cu câte au fost găsite)
    keyword_bonus = 0.0
    if key_concepts:
        keyword_bonus = (keyword_matches / len(key_concepts)) * 0.15

    # Formula finală: 50% semantic + 35% concepte + 15% keywords
    if semantic_score > 0:
        final_score = (
            0.50 * semantic_score +
            0.35 * concept_score +
            keyword_bonus
        )
    else:
        # Fallback dacă semantic nu e disponibil
        final_score = concept_score

    # Aplică penalizare pentru wrong indicators
    final_score = max(0.0, final_score - wrong_penalty)

    # Bonusuri de siguranță
    if semantic_score >= 0.85 and not wrong:
        final_score = max(final_score, 0.75)

    if len(matched) == len(key_concepts) and key_concepts and not wrong:
        final_score = max(final_score, 0.65)

    # Determină status
    is_correct = final_score >= 0.7
    is_partial = 0.4 <= final_score < 0.7

    # ===== PASUL 5: Generare FEEDBACK =====
    if wrong:
        feedback = f"Atenție! Termeni greșiți menționați: {', '.join(wrong)}"
    elif is_correct:
        if semantic_score >= 0.9:
            feedback = "Excelent! Răspuns foarte bun!"
        elif semantic_score >= 0.8:
            feedback = "Corect! Răspuns bun!"
        else:
            feedback = "Corect!"
    elif is_partial:
        weak_concepts = [c for c, s in concept_details.items() if s < SEMANTIC_THRESHOLD][:3]
        if weak_concepts:
            feedback = f"Parțial corect ({int(final_score*100)}%). Dezvoltă mai mult: {', '.join(weak_concepts)}"
        else:
            feedback = f"Parțial corect ({int(final_score*100)}%). Încearcă să elaborezi."
    else:
        if missing:
            feedback = f"Incomplet ({int(final_score*100)}%). Lipsesc: {', '.join(missing[:3])}"
        else:
            feedback = f"Răspunsul nu e suficient de relevant ({int(final_score*100)}%)."

    return CheckResult(
        score=round(final_score, 2),
        is_correct=is_correct,
        is_partial=is_partial,
        matched=matched,
        missing=missing,
        wrong=wrong,
        feedback=feedback,
        semantic_score=round(semantic_score, 2),
        concept_score=round(concept_score, 2),
        keyword_bonus=round(keyword_bonus, 2),
        concept_details=concept_details
    )


def check_answer_simple(user_answer: str, correct_answer: str) -> float:
    """
    Verificare simplă bazată doar pe cosine similarity.

    Args:
        user_answer: Răspunsul utilizatorului
        correct_answer: Răspunsul corect

    Returns:
        Scor 0.0 - 1.0
    """
    try:
        embeddings = get_embeddings()
        embeddings.ensure_initialized()

        user_norm = normalize(user_answer, lemmatize=True)
        correct_norm = normalize(correct_answer, lemmatize=True)

        user_emb = embeddings.encode(user_norm)
        correct_emb = embeddings.encode(correct_norm)

        similarity = float(np.dot(user_emb, correct_emb))
        return max(0.0, min(1.0, similarity))
    except:
        return 0.0
