#!/usr/bin/env python3
"""
Adaugă key_concepts_display cu diacritice pentru afișare.
"""

import json
from pathlib import Path

# Dicționar complet de concepte cu diacritice
DISPLAY_NAMES = {
    # === Testul Turing & AI General ===
    "evaluator": "evaluator",
    "conversatie": "conversație",
    "masina": "mașină",
    "distinge": "distinge",
    "om": "om",
    "imitatie": "imitație",
    "imita": "imită",
    "comportament uman": "comportament uman",
    "comporta ca om": "comportă ca om",
    "intelegere": "înțelegere",
    "rationament": "raționament",
    "rational": "rațional",
    "trucuri": "trucuri",
    "comportament": "comportament",
    "llm": "LLM",
    "tip 1": "Tip 1",
    "tip 2": "Tip 2",
    "nu imita omul": "nu imită omul",

    # === Căutare ===
    "cautare locala": "căutare locală",
    "cautare neinformata": "căutare neinformată",
    "strategie cautare": "strategie căutare",
    "euristica admisibila": "euristică admisibilă",
    "euristica consistenta": "euristică consistentă",
    "backtrack": "backtrack",
    "adancime": "adâncime",
    "adancire iterativa": "adâncire iterativă",
    "memorie": "memorie",
    "memorie liniara": "memorie liniară",
    "memorie eficienta": "memorie eficientă",
    "memorare stari": "memorare stări",
    "optim": "optim",
    "optim local": "optim local",
    "complet": "complet",
    "completa": "completă",
    "completitudine": "completitudine",
    "solutie optima": "soluție optimă",
    "stiva": "stivă",
    "coada": "coadă",
    "fifo": "FIFO",
    "lifo": "LIFO",
    "dfs repetat": "DFS repetat",
    "evitare bucle": "evitare bucle",
    "nivel": "nivel",
    "ordine": "ordine",
    "ordine vecini": "ordine vecini",
    "rapid dar nu optim": "rapid dar nu optim",
    "vecin mai bun": "vecin mai bun",
    "vecini": "vecini",
    "stari adiacente": "stări adiacente",

    # === CSP ===
    "constrangeri": "constrângeri",
    "domenii": "domenii",
    "domenii neasignate": "domenii neasignate",
    "variabile": "variabile",
    "arc consistent": "arc consistent",
    "ac 3": "AC-3",
    "propagare": "propagare",
    "asignare completa": "asignare completă",
    "domeniu gol": "domeniu gol",
    "fail first": "fail first",
    "variabila constransa": "variabilă constrânsă",
    "variabila conflictuala": "variabilă conflictuală",
    "minimizeaza conflicte": "minimizează conflicte",
    "alegere valoare": "alegere valoare",
    "opusa mrv": "opusă MRV",
    "1000 regine": "1000 regine",
    "satisfacute": "satisfăcute",

    # === Jocuri ===
    "minimax": "minimax",
    "adversarial": "adversarial",
    "alpha beta": "alpha-beta",
    "alpha": "α (alpha)",
    "beta": "β (beta)",
    "taiere ramuri": "tăiere ramuri",
    "max": "MAX",
    "min": "MIN",
    "echilibru nash": "echilibru Nash",
    "suma zero": "sumă zero",
    "oponent optim": "oponent optim",
    "indiferent de oponent": "indiferent de oponent",
    "nash ≠ pareto": "Nash ≠ Pareto",
    "strict mai buna pentru toti": "strict mai bună pentru toți",
    "strategii mixte": "strategii mixte",
    "exista mereu": "există mereu",
    "strict vs slab": "strict vs slab",
    "cel mai bine posibil": "cel mai bine posibil",
    "α ≥ β": "α ≥ β",

    # === Reinforcement Learning ===
    "recompensa": "recompensă",
    "politica": "politică",
    "discount": "discount (γ)",
    "q s a": "Q(s,a)",
    "v s": "V(s)",
    "v vs q": "V vs Q",
    "max q": "max Q",
    "stari": "stări",
    "actiuni": "acțiuni",
    "tranzitii": "tranziții",
    "tranzitii inverse": "tranziții inverse",
    "model free": "model-free",
    "off policy": "off-policy",
    "convergenta": "convergență",
    "ecuatia bellman": "ecuația Bellman",
    "baza vi si pi": "baza VI și PI",
    "nu necesita model": "nu necesită model",
    "experienta": "experiență",
    "termen lung": "termen lung",
    "maximizare": "maximizare",
    "valori vs politica": "valori vs politică",
    "extrage politica la final": "extrage politică la final",
    "cost per iteratie": "cost per iterație",
    "numar iteratii": "număr iterații",
    "permite stari rele": "permite stări rele",
    "proprietatea markov": "proprietatea Markov",

    # === Rețele neuronale ===
    "gradient descent": "gradient descent",
    "backward pass": "backward pass",
    "forward pass": "forward pass",
    "functie activare": "funcție activare",
    "functie": "funcție",
    "relu": "ReLU",
    "sigmoid": "sigmoid",
    "softmax": "softmax",
    "tanh": "tanh",
    "bias": "bias",
    "vanishing gradient": "vanishing gradient",
    "eroare propagata": "eroare propagată",
    "actualizare ponderi": "actualizare ponderi",
    "suma ponderata": "sumă ponderată",
    "normalizare": "normalizare",
    "separabil liniar": "separabil liniar",
    "xor imposibil": "XOR imposibil",
    "clasificator": "clasificator",

    # === Rețele Bayesiene ===
    "probabilitate joint": "probabilitate joint",
    "probabilitati conditionate": "probabilități condiționate",
    "probabilitate scade": "probabilitate scade",
    "cpt": "CPT",
    "dag": "DAG",
    "graf aciclic": "graf aciclic",
    "d separare": "d-separare",
    "cauza comuna": "cauză comună",
    "efect comun": "efect comun",
    "inferenta": "inferență",
    "lant": "lanț",
    "dependente": "dependențe",
    "p x|y z = p x|z": "P(X|Y,Z) = P(X|Z)",
    "suma variabile ascunse": "sumă variabile ascunse",
    "blocare": "blocare",

    # === NLP ===
    "tokenizare": "tokenizare",
    "pos tagging": "POS tagging",
    "limbaj natural": "limbaj natural",
    "stilometrie": "stilometrie",

    # === Planificare ===
    "preconditii deschise": "precondiții deschise",
    "precond": "precondiții",
    "legaturi cauzale": "legături cauzale",
    "stare initiala": "stare inițială",
    "stare finala": "stare finală",
    "stare obiectiv": "stare obiectiv",
    "start": "START",
    "finish": "FINISH",
    "effect": "EFFECT",
    "obiectiv": "obiectiv",
    "obiective": "obiective",

    # === Reprezentare cunoștințe ===
    "reguli logice": "reguli logice",
    "reguli": "reguli",
    "predicate": "predicate",
    "declarative vs procedurale": "declarative vs procedurale",
    "procedurale": "procedurale",
    "tacite": "tacite",
    "incertitudine": "incertitudine",
    "contradictii": "contradicții",
    "obiecte concrete": "obiecte concrete",
    "expresiva": "expresivă",
    "compacta": "compactă",
    "flexibilitate": "flexibilitate",
    "fara ambiguitate": "fără ambiguitate",
    "reprezentare": "reprezentare",
    "reasoner": "reasoner",
    "suport": "suport",
    "consistenta": "consistență",
    "date reale": "date reale",

    # === A* și euristici ===
    "f = g + h": "f = g + h",
    "cost real": "cost real",
    "cost real + estimare": "cost real + estimare",
    "estimeaza distanta": "estimează distanța",
    "doar h s": "doar h(s)",
    "nu g s": "nu g(s)",
    "inegalitatea triunghiului": "inegalitatea triunghiului",
    "ambele ≤ cost_real": "ambele ≤ cost_real",

    # === Termeni tehnici ===
    "iterativ": "iterativ",
    "recursiv": "recursiv",
    "recursiva": "recursivă",
    "complexitate": "complexitate",
    "exponential": "exponențial",
    "convergere rapida": "convergere rapidă",
    "simultan": "simultan",
    "sistem liniar": "sistem liniar",
    "revenire": "revenire",
    "incercare": "încercare",
    "temperatura": "temperatură",

    # === Parametri RL ===
    "α": "α (alpha)",
    "γ": "γ (gamma)",
    "ε": "ε (epsilon)",
    "α rata invatare": "α (rata învățare)",
    "γ discount viitor": "γ (discount viitor)",
    "ε explorare vs exploatare": "ε (explorare vs exploatare)",

    # === Adăugări suplimentare ===
    "castig total": "câștig total",
    "apartin claselor": "aparțin claselor",
    "clasificare automata": "clasificare automată",
    "constrangeri ordine": "constrângeri ordine",
    "derivare cunostinte noi": "derivare cunoștințe noi",
    "detectare esec": "detectare eșec",
    "detecteaza esec devreme": "detectează eșec devreme",
    "elimina valori": "elimină valori",
    "elimina putine optiuni": "elimină puține opțiuni",
    "cele mai putine valori": "cele mai puține valori",
    "decizie interactiva": "decizie interactivă",
    "combina dp si mc": "combină DP și MC",
    "combinatie convexa": "combinație convexă",
    "a* optim": "A* optim",
    "euristica": "euristică",
    "solutie": "soluție",
    "definitie": "definiție",
    "actiune": "acțiune",
    "conditie": "condiție",
    "conditii": "condiții",
    "aplicatii": "aplicații",
    "modificari": "modificări",
    "continuare": "continuare",
    "cautare": "căutare",
    "invatare": "învățare",
    "invatare automata": "învățare automată",
    "retea": "rețea",
    "retele neuronale": "rețele neuronale",
    "retea bayesiana": "rețea bayesiană",
    "adevar": "adevăr",
    "fals": "fals",
    "probabilitati": "probabilități",
    "similaritate": "similaritate",
    "stare": "stare",
    "starile": "stările",
    "tranzitie": "tranziție",
    "estimare": "estimare",
    "actualizare": "actualizare",
    "valoare": "valoare",
    "valori": "valori",
    "optimalitate": "optimalitate",
    "algoritm": "algoritm",
    "arbore": "arbore",
    "ramificare": "ramificare",
    "reducere": "reducere",
    "explorare": "explorare",
    "exploatare": "exploatare",
}


def main():
    data_path = Path(__file__).parent.parent / "data" / "course_questions.json"

    print(f"Citire {data_path}...")
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    updated = 0
    for course in data["courses"]:
        for q in course["questions"]:
            if "key_concepts" in q:
                display = []
                for concept in q["key_concepts"]:
                    # Caută în dicționar sau păstrează originalul
                    display_name = DISPLAY_NAMES.get(concept.lower(), concept)
                    display.append(display_name)
                q["key_concepts_display"] = display
                updated += 1

    # Salvează
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Actualizat {updated} întrebări cu key_concepts_display")


if __name__ == "__main__":
    main()
