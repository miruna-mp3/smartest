"""
Script pentru imbunatatirea alternative_terms in course_questions.json
Adauga variante: singular/plural, cu/fara articol, forme verbale, numere, etc.
"""

import json
import re
from pathlib import Path

JSON_PATH = Path(__file__).parent.parent / "data" / "course_questions.json"

# Reguli de expandare pentru concepte comune
EXPANSION_RULES = {
    # Tip/Tipul + numere
    "tip 1": ["tipul 1", "tipul unu", "tip unu", "tip i", "tipul i", "tip 1", "primul tip", "tipul intai"],
    "tip 2": ["tipul 2", "tipul doi", "tip doi", "tip ii", "tipul ii", "al doilea tip"],
    "tip 3": ["tipul 3", "tipul trei", "tip trei", "tip iii", "tipul iii", "al treilea tip"],
    "tip 4": ["tipul 4", "tipul patru", "tip patru", "tip iv", "tipul iv", "al patrulea tip"],

    # Verbe comune - forme
    "imitatie": ["imita", "imitare", "imitand", "imiteaza", "imitatia", "imitarea", "mimeaza", "mimarea", "simuleaza", "simulare", "copiaza", "copiere"],
    "intelegere": ["intelege", "intelegerea", "intelegand", "comprehensiune", "cunoastere", "constientizare", "pricepe", "pricepere"],
    "rationament": ["rational", "rationeaza", "rationand", "rationala", "ratiune", "logic", "logica", "gandire logica"],
    "comportament": ["comporta", "comportare", "comportandu-se", "comportamental", "actiune", "actiuni", "mod de actiune"],
    "evaluare": ["evalueaza", "evaluand", "evaluarea", "analiza", "analizeaza", "verificare", "verifica"],
    "optimizare": ["optim", "optimal", "optimizeaza", "optimizand", "optimizarea", "cel mai bun", "cea mai buna"],
    "cautare": ["cauta", "cautand", "cautarea", "search", "explorare", "exploreaza"],
    "invatare": ["invata", "invatand", "invatarea", "learning", "antrenare", "antreneaza"],
    "antrenare": ["antreneaza", "antrenand", "antrenarea", "training", "instruire", "instruieste"],
    "clasificare": ["clasifica", "clasificand", "clasificarea", "categorisire", "categoriseaza"],
    "predictie": ["prezice", "prezicand", "prezicerea", "predictia", "prognoza", "prognozeaza"],
    "decizie": ["decide", "decidand", "decizia", "hotarare", "hotaraste", "alegere", "alege"],
    "actiune": ["actioneaza", "actionand", "actiunea", "actiuni", "act", "face"],
    "stare": ["starea", "stari", "state", "situatie", "situatia", "conditie"],
    "recompensa": ["recompenseaza", "recompensand", "recompensare", "reward", "premiu", "bonus", "rasplata"],
    "politica": ["policy", "strategia", "strategie", "plan", "planul"],

    # Termeni tehnici
    "minimax": ["min max", "min-max", "minmax", "mini max", "algoritmul minimax"],
    "alpha beta": ["alpha-beta", "alphabeta", "alfa beta", "alfa-beta", "taierea alpha beta", "pruning"],
    "backtracking": ["back tracking", "back-tracking", "backtrack", "cautare inapoi"],
    "forward checking": ["forward-checking", "forwardchecking", "verificare inainte"],
    "constraint": ["constrangere", "constrangerea", "restrictie", "restrictia", "conditie"],
    "csp": ["constraint satisfaction", "problema cu constrangeri", "satisfacerea constrangerilor"],
    "bfs": ["breadth first", "breadth-first", "cautare in latime", "parcurgere in latime"],
    "dfs": ["depth first", "depth-first", "cautare in adancime", "parcurgere in adancime"],
    "heuristica": ["heuristic", "euristica", "euristicul", "functie euristica", "h"],
    "admisibila": ["admisibil", "admisibilitate", "nu supraestimeaza"],
    "consistenta": ["consistent", "consistenta", "arc consistent", "arc consistency"],
    "utilitate": ["utility", "utilitati", "valoare", "valoarea", "u"],
    "agent": ["agentul", "agenti", "agentii", "actor", "actorul"],
    "mediu": ["mediul", "environment", "environmentul", "inconjurator"],
    "senzor": ["senzori", "sensorii", "sensor", "perceptie", "perceptia"],
    "actuator": ["actuatori", "actuatorii", "efector", "efectori"],
    "reflex": ["reflexiv", "reflexa", "automat", "automata", "reactiv"],
    "scop": ["scopul", "goal", "goalul", "obiectiv", "obiectivul", "tinta", "target"],
    "plan": ["planul", "planuri", "planificare", "planifica", "planning"],
    "model": ["modelul", "modele", "modelele", "modelare", "modeleaza"],
    "probabilitate": ["probabilitatea", "probabilistic", "probabilistica", "prob", "p"],
    "inferenta": ["inferenza", "inference", "deduce", "deducere", "deductie", "concluzie"],
    "retea": ["reteaua", "retele", "retelele", "network", "graf", "graful"],
    "nod": ["nodul", "noduri", "nodurile", "vertex", "varf"],
    "arc": ["arcul", "arce", "arcele", "muchie", "muchii", "edge"],
    "arbore": ["arborele", "arbori", "arborii", "tree", "copac"],
    "frunza": ["frunze", "frunzele", "leaf", "leaves", "terminal", "terminale"],
    "radacina": ["radacinii", "root", "radacina arborelui", "nodul radacina"],

    # Q-Learning specific
    "q learning": ["q-learning", "qlearning", "q value", "q-value", "invatare q"],
    "q value": ["q-value", "qvalue", "valoare q", "q", "q(s a)", "q(s,a)"],
    "reward": ["recompensa", "recompense", "rasplata", "r", "r(s)"],
    "discount": ["gamma", "g", "factor discount", "discountare", "atenuare"],
    "learning rate": ["alpha", "rata invatare", "rata de invatare", "a", "alfa"],
    "episod": ["episode", "episoade", "episoadele", "runda", "runde"],
    "explorare": ["explore", "exploration", "explorativ"],
    "exploatare": ["exploit", "exploitation", "exploatativ"],
    "epsilon": ["e", "eps", "epsilon greedy", "e-greedy"],

    # Value Iteration / MDP
    "mdp": ["markov decision process", "proces markov", "proces de decizie markov"],
    "bellman": ["ecuatia bellman", "bellman equation", "actualizare bellman"],
    "value iteration": ["value-iteration", "iteratia valorii", "iteratie valoare"],
    "policy iteration": ["policy-iteration", "iteratia politicii", "iteratie politica"],
    "tranzitie": ["transitie", "transition", "tranzitia", "trecere"],
    "terminal": ["terminala", "terminale", "final", "finala", "sfarsit"],

    # Neural networks
    "neuron": ["neuroni", "neuronii", "neuronul", "unitate", "nod"],
    "layer": ["strat", "straturi", "layers", "nivel", "niveluri"],
    "hidden": ["ascuns", "ascunse", "hidden layer", "strat ascuns"],
    "input": ["intrare", "intrari", "inputuri", "date intrare"],
    "output": ["iesire", "iesiri", "outputuri", "date iesire", "rezultat"],
    "weight": ["pondere", "ponderi", "weights", "greutate", "greutati", "w"],
    "bias": ["biasul", "biasuri", "b", "deplasare"],
    "activare": ["activation", "functie activare", "activarea"],
    "sigmoid": ["sigmoida", "functia sigmoid", "logistica"],
    "relu": ["rectified linear", "rectified", "unitate liniara rectificata"],
    "softmax": ["soft max", "soft-max", "normalizare exponentiala"],
    "gradient": ["gradientul", "gradienti", "gradientii", "derivata", "panta"],
    "backpropagation": ["back propagation", "back-propagation", "propagare inapoi", "retropropagare"],
    "epoch": ["epoca", "epoci", "epocile", "iteratie completa"],
    "batch": ["lot", "loturi", "mini batch", "mini-batch"],
    "overfitting": ["over fitting", "over-fitting", "supraantrenare", "supraadaptare"],
    "underfitting": ["under fitting", "under-fitting", "subantrenare", "subadaptare"],
    "regularizare": ["regularization", "regularizeaza", "penalizare"],
    "dropout": ["drop out", "drop-out", "abandonare", "renuntare aleatorie"],

    # Concepte generale AI
    "inteligenta artificiala": ["ia", "ai", "artificial intelligence", "inteligenta", "masina inteligenta"],
    "machine learning": ["ml", "invatare automata", "invatare automatizata", "machine-learning"],
    "deep learning": ["dl", "invatare profunda", "deep-learning", "retele profunde"],
    "supervised": ["supervizat", "supervizata", "cu supervizare", "invatare supervizata"],
    "unsupervised": ["nesupervizat", "nesupervizata", "fara supervizare", "invatare nesupervizata"],
    "reinforcement": ["cu intarire", "reinforcement learning", "rl", "invatare prin recompense"],

    # Om/masina
    "om": ["uman", "umana", "persoana", "oameni", "umani", "fiinta umana"],
    "masina": ["calculator", "computer", "sistem", "robot", "program", "algoritm", "automat"],
    "llm": ["large language model", "model de limbaj", "model lingvistic", "gpt", "chatgpt", "language model"],

    # Jocuri
    "jucator": ["jucatori", "player", "players", "adversar", "adversari", "participant"],
    "mutare": ["mutari", "move", "moves", "miscare", "miscari", "pas", "pasi"],
    "castig": ["castiga", "castigator", "victorie", "win", "invinge"],
    "pierdere": ["pierde", "pierzator", "infrangere", "loss", "e invins"],
    "egal": ["egalitate", "remiza", "draw", "tie", "nedecis"],
    "strategie": ["strategii", "strategia", "tactica", "tactici", "plan de joc"],
    "optim": ["optimal", "optimul", "cel mai bun", "cea mai buna", "best"],
    "minimax": ["min-max", "minmax", "min max", "algoritmul minimax"],

    # Numere/ordine
    "primul": ["prima", "1", "intai", "unu", "i", "first"],
    "al doilea": ["a doua", "2", "doi", "doua", "ii", "second"],
    "al treilea": ["a treia", "3", "trei", "iii", "third"],
    "al patrulea": ["a patra", "4", "patru", "iv", "fourth"],
}

def expand_concept(concept):
    """Returneaza lista de variante pentru un concept."""
    concept_lower = concept.lower().strip()

    # Verifica daca exista regula directa
    if concept_lower in EXPANSION_RULES:
        return EXPANSION_RULES[concept_lower]

    # Genereaza variante automate
    variants = []

    # Adauga cu/fara articol
    if concept_lower.startswith("un "):
        variants.append(concept_lower[3:])
    if concept_lower.startswith("o "):
        variants.append(concept_lower[2:])

    # Singular/plural simplu
    if concept_lower.endswith("e"):
        variants.append(concept_lower[:-1] + "i")  # stare -> stari
    if concept_lower.endswith("a"):
        variants.append(concept_lower[:-1] + "e")  # problema -> probleme
    if concept_lower.endswith("ie"):
        variants.append(concept_lower[:-2] + "ii")  # actiune -> actiuni

    # Cu "ul"/"a" la sfarsit (articol hotarat)
    if not concept_lower.endswith("ul") and not concept_lower.endswith("a"):
        if concept_lower.endswith("u"):
            variants.append(concept_lower + "l")
        else:
            variants.append(concept_lower + "ul")

    return variants


def enhance_question(question):
    """Imbunatateste alternative_terms pentru o intrebare."""
    key_concepts = question.get("key_concepts", [])
    alt_terms = question.get("alternative_terms", {})

    for concept in key_concepts:
        concept_lower = concept.lower()

        # Obtine variantele existente
        existing = set(alt_terms.get(concept, []))

        # Adauga variante noi
        new_variants = expand_concept(concept_lower)
        for variant in new_variants:
            if variant != concept_lower and variant not in existing:
                existing.add(variant)

        # Actualizeaza daca avem variante noi
        if existing:
            alt_terms[concept] = list(existing)

    question["alternative_terms"] = alt_terms
    return question


def main():
    print("=" * 50)
    print("ENHANCE ALTERNATIVE TERMS")
    print("=" * 50)

    # Incarca JSON
    print(f"\nIncarcare {JSON_PATH}...")
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Proceseaza fiecare intrebare
    total = 0
    enhanced = 0

    for course in data.get("courses", []):
        for question in course.get("questions", []):
            total += 1
            old_alts = len(question.get("alternative_terms", {}))
            enhance_question(question)
            new_alts = len(question.get("alternative_terms", {}))
            if new_alts > old_alts:
                enhanced += 1

    # Salveaza
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"\nProcesat: {total} intrebari")
    print(f"Imbunatatite: {enhanced} intrebari")
    print(f"\nSalvat: {JSON_PATH}")
    print("\nGATA! Ruleaza precompute.py din nou pentru embeddings actualizate.")


if __name__ == "__main__":
    main()
