#!/usr/bin/env python3
"""
Script pentru îmbunătățirea sinonimelor în course_questions.json.
Adaugă alternative pentru concepte cheie, forme verbale, sinonime românești.
"""

import json
from pathlib import Path

# Dicționar cuprinzător de sinonime pentru concepte AI
COMPREHENSIVE_SYNONYMS = {
    # === TESTUL TURING & COMPORTAMENT ===
    "imitatie": [
        "imitatia", "imitare", "simuleaza", "simulare", "copiaza", "imiteaza",
        "copiere", "imitand", "imitarea", "imita", "mimeaza", "mimarea",
        "reproduce", "reproducere", "replica", "replicare"
    ],
    "intelegere": [
        "pricepe", "intelege", "constientizare", "intelegerea", "pricepere",
        "intelegand", "comprehensiune", "cunoastere", "inteles", "intelegi",
        "comprehensie", "sesizare", "sesizeaza"
    ],
    "rationament": [
        "ratiune", "rationala", "gandire logica", "logica", "rationeaza",
        "rationand", "rational", "logic", "gandire", "rationamente",
        "rationamentul", "deductie", "deductiv", "inferenta"
    ],
    "comportament": [
        "comporta", "comportamental", "comportamentul", "actiune", "actiuni",
        "comportare", "purtare", "conduita", "reactie", "raspuns"
    ],
    "comportament uman": [
        "comportament umanul", "comportare umana", "actiune umana",
        "ca un om", "precum omul", "uman"
    ],
    "evaluator": [
        "judecator", "evaluatorul", "examinator", "persoana", "tester",
        "cel care evalueaza", "evaluatorii", "judecatorii"
    ],
    "conversatie": [
        "chat", "dialog", "conversatii", "interactiune", "comunicare",
        "discutie", "schimb de mesaje", "convorbire", "dialogul"
    ],
    "masina": [
        "automat", "calculator", "algoritm", "ai", "robot", "computer",
        "program", "sistem", "masini", "calculatoare", "sistemul"
    ],
    "distinge": [
        "deosebi", "distingi", "diferentia", "identifica", "deosebeste",
        "diferentiaza", "separa", "discrimina", "recunoaste"
    ],
    "om": [
        "umana", "uman", "fiinta umana", "oameni", "umani", "persoana",
        "fiinta", "om", "individ", "oamenii"
    ],
    "trucuri": [
        "trucuri", "sabloane", "pattern-uri", "scheme", "artificii",
        "stratageme", "tehnici superficiale"
    ],
    "llm": [
        "model de limbaj", "modele de limbaj", "gpt", "chatgpt", "transformer",
        "language model", "model lingvistic", "llm-uri"
    ],

    # === CAUTARE & ALGORITMI ===
    "cautare locala": [
        "local search", "cautare locala", "hill climbing", "cautari locale"
    ],
    "cautare neinformata": [
        "blind search", "cautare oarba", "fara euristica", "neinformata"
    ],
    "euristica admisibila": [
        "admisibila", "euristica", "h admisibil", "nu supraestimeaza",
        "euristica optimista", "heuristic admissible"
    ],
    "euristica consistenta": [
        "consistenta", "euristica monotona", "consistent heuristic"
    ],
    "backtrack": [
        "backtracking", "revenire", "intoarcere", "back-track", "bt"
    ],
    "adancime": [
        "depth", "nivel adancime", "adancimea", "profunzime", "nivel"
    ],
    "adancire iterativa": [
        "iterative deepening", "ids", "iddfs", "adancire progresiva"
    ],
    "dfs repetat": [
        "dfs", "depth first", "cautare in adancime", "depth-first"
    ],
    "fifo": [
        "coada", "queue", "primul intrat", "bfs", "breadth first"
    ],
    "lifo": [
        "stiva", "stack", "ultimul intrat", "dfs"
    ],
    "optim": [
        "optimal", "optima", "cel mai bun", "best", "optimul", "optimi"
    ],
    "complet": [
        "completitudine", "completa", "gaseste solutia", "complete"
    ],
    "memorie": [
        "spatiu", "ram", "memorie", "stocare", "memory"
    ],
    "memorie liniara": [
        "o(n)", "liniar", "memorie mica", "eficient memoria"
    ],

    # === CSP (Constraint Satisfaction) ===
    "constrangeri": [
        "restrictii", "constraints", "constrangere", "limitari", "conditii"
    ],
    "domenii": [
        "domain", "valori posibile", "domeniu", "multimea valorilor"
    ],
    "variabile": [
        "variables", "variabila", "necunoscute", "var"
    ],
    "arc consistent": [
        "arc consistency", "ac", "consistenta arc", "arc-consistent"
    ],
    "ac 3": [
        "ac-3", "ac3", "algoritm ac3", "arc consistency 3"
    ],
    "propagare": [
        "propagation", "propagarea", "raspandire", "transmitere"
    ],
    "forward checking": [
        "fc", "verificare inainte", "forward check", "propagare inainte"
    ],
    "asignare completa": [
        "complete assignment", "toate variabilele asignate", "solutie completa"
    ],
    "domeniu gol": [
        "empty domain", "fara valori", "domain wipeout", "dwo"
    ],
    "fail first": [
        "mrv", "minimum remaining values", "variabila cea mai constransa"
    ],
    "variabila constransa": [
        "most constrained", "mrv", "cea mai constransa variabila"
    ],
    "minimizeaza conflicte": [
        "min conflicts", "min-conflicts", "conflicte minime"
    ],

    # === JOCURI & MINIMAX ===
    "minimax": [
        "mini-max", "minmax", "algoritmul minimax", "joc adversarial"
    ],
    "adversarial": [
        "adversar", "competitiv", "joc cu doi jucatori", "oponent"
    ],
    "alpha beta": [
        "alpha-beta", "ab pruning", "taiere alpha beta", "αβ"
    ],
    "alpha": [
        "alfa", "α", "cea mai buna pentru max"
    ],
    "beta": [
        "β", "cea mai buna pentru min"
    ],
    "taiere ramuri": [
        "pruning", "eliminare ramuri", "taiere", "branch cutting"
    ],
    "max": [
        "maximizator", "jucatorul max", "maximizeaza"
    ],
    "min": [
        "minimizator", "jucatorul min", "minimizeaza"
    ],
    "echilibru nash": [
        "nash equilibrium", "nash", "echilibrul nash", "equilibru"
    ],
    "suma zero": [
        "zero sum", "suma nula", "ceea ce castiga unul pierde celalalt"
    ],

    # === REINFORCEMENT LEARNING ===
    "recompensa": [
        "reward", "rasplata", "premiu", "r", "recompense"
    ],
    "politica": [
        "policy", "strategie", "π", "pi", "plan actiuni"
    ],
    "discount": [
        "γ", "gamma", "factor discount", "reducere viitor"
    ],
    "q s a": [
        "q(s,a)", "q value", "valoare q", "action value", "q-value"
    ],
    "v s": [
        "v(s)", "v value", "valoare stare", "state value", "v-value"
    ],
    "stari": [
        "states", "stare", "situatii", "configuratii"
    ],
    "actiuni": [
        "actions", "actiune", "miscari", "decizii"
    ],
    "tranzitii": [
        "transitions", "tranzitie", "treceri", "schimbari stare"
    ],
    "model free": [
        "fara model", "model-free", "nu necesita model"
    ],
    "off policy": [
        "off-policy", "invatare off policy"
    ],
    "convergenta": [
        "converge", "convergere", "stabilizare", "ajunge la optim"
    ],
    "explorare": [
        "exploration", "explore", "cautare noua"
    ],
    "exploatare": [
        "exploitation", "exploit", "folosire cunostinte"
    ],
    "ecuatia bellman": [
        "bellman equation", "bellman", "ecuatie recurenta"
    ],

    # === RETELE NEURONALE ===
    "gradient descent": [
        "gradient", "coborare gradient", "gd", "sgd", "optimizare gradient"
    ],
    "backward pass": [
        "backpropagation", "backprop", "propagare inapoi", "backward"
    ],
    "forward pass": [
        "propagare inainte", "forward", "calcul inainte"
    ],
    "functie activare": [
        "activation function", "activare", "functie neliniara"
    ],
    "relu": [
        "rectified linear", "max(0,x)", "rectifier"
    ],
    "sigmoid": [
        "sigmoida", "functie sigmoid", "logistic"
    ],
    "softmax": [
        "soft max", "normalizare probabilitati"
    ],
    "tanh": [
        "tangenta hiperbolica", "hyperbolic tangent"
    ],
    "bias": [
        "prag", "offset", "b", "termen liber"
    ],
    "vanishing gradient": [
        "gradient care dispare", "disparitie gradient"
    ],
    "eroare propagata": [
        "error", "eroare", "loss", "pierdere"
    ],
    "actualizare ponderi": [
        "weight update", "ajustare ponderi", "modificare weights"
    ],

    # === RETELE BAYESIENE ===
    "probabilitate joint": [
        "joint probability", "probabilitate comuna", "p(x,y)"
    ],
    "probabilitati conditionate": [
        "conditional probability", "p(x|y)", "probabilitate conditionala"
    ],
    "cpt": [
        "conditional probability table", "tabel probabilitati conditionate"
    ],
    "dag": [
        "directed acyclic graph", "graf orientat aciclic", "graf fara cicluri"
    ],
    "d separare": [
        "d-separation", "d-sep", "separare directionala"
    ],
    "cauza comuna": [
        "common cause", "parinte comun", "cauza partajata"
    ],
    "efect comun": [
        "common effect", "v-structure", "collider"
    ],
    "inferenta": [
        "inference", "deductie", "calcul probabilitati"
    ],

    # === NLP ===
    "tokenizare": [
        "tokenization", "tokens", "impartire in tokeni", "tokenize"
    ],
    "pos tagging": [
        "part of speech", "etichetare", "tagging gramatical"
    ],
    "limbaj natural": [
        "natural language", "nlp", "procesare text", "text"
    ],
    "stilometrie": [
        "stylometry", "stil de scriere", "analiza stil"
    ],

    # === PLANIFICARE ===
    "preconditii deschise": [
        "open preconditions", "preconditii nesatisfacute"
    ],
    "legaturi cauzale": [
        "causal links", "legaturi cauza-efect"
    ],
    "stare initiala": [
        "initial state", "start", "stare de pornire"
    ],
    "stare finala": [
        "goal state", "stare obiectiv", "scop"
    ],

    # === REPREZENTARE CUNOSTINTE ===
    "reguli logice": [
        "logic rules", "reguli", "implicatii", "inference rules"
    ],
    "predicate": [
        "predicates", "proprietati", "relatii"
    ],
    "declarative vs procedurale": [
        "declarativ", "procedural", "ce vs cum"
    ],

    # === A* SI CAUTARE INFORMATA ===
    "f = g + h": [
        "f(n) = g(n) + h(n)", "cost total", "f equals g plus h"
    ],
    "cost real": [
        "g(n)", "g", "cost pana acum", "actual cost"
    ],
    "estimeaza distanta": [
        "h(n)", "h", "euristica", "heuristic"
    ],
    "solutie optima": [
        "optimal solution", "cea mai buna solutie", "best solution"
    ],

    # === TIPURI DE AI ===
    "tip 1": [
        "tip1", "tipul 1", "type 1", "tipul unu", "primul tip", "tip I"
    ],
    "tip 2": [
        "tip2", "tipul 2", "type 2", "tipul doi", "al doilea tip", "tip II"
    ],

    # === TERMENI TEHNICI COMUNI ===
    "iterativ": [
        "iteratie", "repetitiv", "pas cu pas", "iteratii"
    ],
    "recursiv": [
        "recursie", "recursive", "auto-apel", "recursiva"
    ],
    "complexitate": [
        "complexity", "cost computational", "eficienta"
    ],
    "exponential": [
        "exponentiala", "o(2^n)", "crestere rapida"
    ],
    "numar iteratii": [
        "iteratii", "numar de pasi", "rounds"
    ],
    "convergere rapida": [
        "fast convergence", "converge rapid"
    ],

    # === ALPHA SI GAMMA (RL) ===
    "α": [
        "alpha", "alfa", "rata invatare", "learning rate"
    ],
    "γ": [
        "gamma", "gama", "discount factor", "factor discount"
    ],
    "ε": [
        "epsilon", "eps", "rata explorare"
    ],
    "α rata invatare": [
        "learning rate", "rata de invatare", "alpha learning"
    ],
    "γ discount viitor": [
        "gamma discount", "discount factor", "reducere viitor"
    ],

    # === FRAZE COMUNE ===
    "nu supraestimeaza": [
        "never overestimates", "optimista", "admisibila"
    ],
    "oponent optim": [
        "optimal opponent", "adversar perfect", "jucator rational"
    ],
    "termen lung": [
        "long term", "pe termen lung", "viitor"
    ],
    "separabil liniar": [
        "linearly separable", "separare liniara"
    ],
    "xor imposibil": [
        "xor problem", "problema xor", "nu e separabil liniar"
    ],
}


def enhance_question(question: dict) -> dict:
    """Îmbunătățește o întrebare cu mai multe sinonime."""
    if "alternative_terms" not in question:
        question["alternative_terms"] = {}

    key_concepts = question.get("key_concepts", [])

    for concept in key_concepts:
        concept_lower = concept.lower().strip()

        # Verifică dacă avem sinonime pentru acest concept
        if concept_lower in COMPREHENSIVE_SYNONYMS:
            existing = set(question["alternative_terms"].get(concept, []))
            new_synonyms = set(COMPREHENSIVE_SYNONYMS[concept_lower])

            # Combină sinonimele existente cu cele noi
            combined = existing.union(new_synonyms)

            # Elimină conceptul în sine din sinonime
            combined.discard(concept_lower)
            combined.discard(concept)

            if combined:
                question["alternative_terms"][concept] = sorted(list(combined))

        # Adaugă forme verbale și variații comune
        if concept not in question["alternative_terms"]:
            question["alternative_terms"][concept] = []

        existing = set(question["alternative_terms"][concept])

        # Adaugă variații automate
        variations = generate_variations(concept)
        existing.update(variations)

        # Elimină conceptul în sine
        existing.discard(concept)
        existing.discard(concept.lower())

        if existing:
            question["alternative_terms"][concept] = sorted(list(existing))

    return question


def generate_variations(term: str) -> set:
    """Generează variații automate pentru un termen."""
    variations = set()
    term_lower = term.lower().strip()

    # Forme cu/fără articol
    if term_lower.endswith("ul"):
        variations.add(term_lower[:-2])
    elif term_lower.endswith("a"):
        variations.add(term_lower + "a")
    elif not term_lower.endswith("ul"):
        variations.add(term_lower + "ul")

    # Forme verbale comune
    verb_endings = {
        "are": ["at", "eaza", "and", "a"],
        "ere": ["ut", "e", "and"],
        "ire": ["it", "este", "ind"],
    }

    for ending, replacements in verb_endings.items():
        if term_lower.endswith(ending):
            base = term_lower[:-len(ending)]
            for repl in replacements:
                variations.add(base + repl)

    # Singular/plural
    if term_lower.endswith("i"):
        variations.add(term_lower[:-1])  # stari -> stare
    elif term_lower.endswith("e"):
        variations.add(term_lower[:-1] + "i")  # stare -> stari
    elif term_lower.endswith("ii"):
        variations.add(term_lower[:-2] + "ie")  # actiuni -> actiune

    # Cu/fără spații pentru termeni compuși
    if " " in term_lower:
        variations.add(term_lower.replace(" ", "-"))
        variations.add(term_lower.replace(" ", "_"))
        variations.add(term_lower.replace(" ", ""))

    return variations


def main():
    data_path = Path(__file__).parent.parent / "data" / "course_questions.json"

    print(f"Citire {data_path}...")
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    total_enhanced = 0
    total_synonyms_added = 0

    for course in data["courses"]:
        for question in course["questions"]:
            old_count = sum(len(v) for v in question.get("alternative_terms", {}).values())
            question = enhance_question(question)
            new_count = sum(len(v) for v in question.get("alternative_terms", {}).values())

            if new_count > old_count:
                total_enhanced += 1
                total_synonyms_added += (new_count - old_count)

    # Backup original
    backup_path = data_path.with_suffix(".json.backup")
    import shutil
    shutil.copy(data_path, backup_path)
    print(f"Backup salvat: {backup_path}")

    # Salvează versiunea îmbunătățită
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"\nRezultat:")
    print(f"  - Întrebări îmbunătățite: {total_enhanced}")
    print(f"  - Sinonime adăugate: {total_synonyms_added}")
    print(f"  - Fișier salvat: {data_path}")


if __name__ == "__main__":
    main()
