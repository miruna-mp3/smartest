"""Normalizare text cu spaCy lemmatizare."""

import re
from functools import lru_cache

# Încearcă să încarce spaCy cu model românesc
_nlp = None
_spacy_available = False

def _init_spacy():
    """Inițializează spaCy lazy (la prima utilizare)."""
    global _nlp, _spacy_available

    if _nlp is not None or _spacy_available:
        return

    try:
        import spacy

        # Încearcă modelul românesc
        try:
            _nlp = spacy.load("ro_core_news_sm")
            print("spaCy: Model românesc (ro_core_news_sm) încărcat")
        except OSError:
            # Fallback pe model multilingv
            try:
                _nlp = spacy.load("xx_ent_wiki_sm")
                print("spaCy: Model multilingv (xx_ent_wiki_sm) încărcat")
            except OSError:
                print("spaCy: Niciun model disponibil. Rulează:")
                print("  python -m spacy download ro_core_news_sm")
                _nlp = None

        # Dezactivează componente inutile pentru lemmatizare (performanță)
        if _nlp:
            # Păstrează doar tokenizer și lemmatizer
            pipes_to_disable = [p for p in _nlp.pipe_names if p not in ['tok2vec', 'morphologizer', 'lemmatizer']]
            if pipes_to_disable:
                _nlp.disable_pipes(*pipes_to_disable)

        _spacy_available = True

    except ImportError:
        print("spaCy: Nu este instalat. Rulează: pip install spacy")
        _spacy_available = True  # Nu mai încerca


# Mapping diacritice românești
DIACRITICS = str.maketrans({
    'ă': 'a', 'â': 'a', 'î': 'i', 'ș': 's', 'ț': 't',
    'Ă': 'A', 'Â': 'A', 'Î': 'I', 'Ș': 'S', 'Ț': 'T',
    'ş': 's', 'ţ': 't', 'Ş': 'S', 'Ţ': 'T',  # Variante vechi
})


@lru_cache(maxsize=10000)
def normalize(text: str, lemmatize: bool = True) -> str:
    """
    Normalizează text pentru matching semantic.

    Args:
        text: Textul original
        lemmatize: Dacă să aplice lemmatizare cu spaCy (default: True)

    Returns:
        Text normalizat: lowercase, fără diacritice, fără punctuație, lemmatizat

    Exemple:
        normalize("Evaluatorul verifică mașina")
        # → "evaluator verifica masina" (cu lemmatizare)

        normalize("Ce este testul Turing?")
        # → "ce este testul turing" (fără lemmatizare dacă spaCy nu e disponibil)
    """
    if not text:
        return ""

    # 1. Lowercase
    text = text.lower()

    # 2. Elimină diacritice românești
    text = text.translate(DIACRITICS)

    # 3. Elimină punctuație, păstrează litere, cifre și spații
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    # 4. Normalizează spațiile multiple
    text = " ".join(text.split())

    # 5. Lemmatizare (dacă activată și spaCy disponibil)
    if lemmatize:
        _init_spacy()
        if _nlp:
            try:
                doc = _nlp(text)
                text = " ".join([token.lemma_ for token in doc if not token.is_space])
            except Exception as e:
                # Fallback: returnează textul fără lemmatizare
                pass

    return text


@lru_cache(maxsize=5000)
def normalize_simple(text: str) -> str:
    """
    Normalizare simplă fără lemmatizare (pentru cazuri unde viteza e critică).
    """
    return normalize(text, lemmatize=False)


def normalize_batch(texts: list, lemmatize: bool = True) -> list:
    """Normalizează o listă de texte."""
    return [normalize(t, lemmatize=lemmatize) for t in texts]


def get_lemmas(text: str) -> list:
    """
    Returnează lista de leme din text.

    Args:
        text: Textul de procesat

    Returns:
        Lista de leme (sau tokeni dacă spaCy nu e disponibil)
    """
    _init_spacy()

    text = text.lower().translate(DIACRITICS)
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    if _nlp:
        doc = _nlp(text)
        return [token.lemma_ for token in doc if not token.is_space and len(token.lemma_) > 1]
    else:
        return text.split()


def is_spacy_available() -> bool:
    """Verifică dacă spaCy e disponibil."""
    _init_spacy()
    return _nlp is not None
