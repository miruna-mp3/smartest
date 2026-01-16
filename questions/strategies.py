"""
Modul pentru generarea întrebărilor despre strategii de rezolvare.
Probleme: N-Queens, Hanoi, Graph Coloring, Knight's Tour
"""

import random
from dataclasses import dataclass
from typing import Optional

# Import normalizer
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.normalizer import normalize


# ==================== STRATEGII ====================

STRATEGIES = {
    # Căutări neinformate
    "bfs": {
        "name": "BFS (Breadth-First Search)",
        "accepted": ["bfs", "breadth first search", "breadth-first search",
                     "cautare in latime", "bf", "parcurgere in latime",
                     "breadth first", "cautare latime"]
    },
    "dfs": {
        "name": "DFS (Depth-First Search)",
        "accepted": ["dfs", "depth first search", "depth-first search",
                     "cautare in adancime", "df", "parcurgere in adancime",
                     "depth first", "cautare adancime"]
    },
    "ids": {
        "name": "Iterative Deepening (IDS)",
        "accepted": ["ids", "iddfs", "iterative deepening", "adancire iterativa",
                     "iterative deepening dfs", "id", "iterative deepening search"]
    },
    "uniform_cost": {
        "name": "Uniform Cost Search",
        "accepted": ["uniform cost", "uniform cost search", "ucs",
                     "cautare cost uniform", "uniform"]
    },

    # Backtracking
    "backtracking": {
        "name": "Backtracking simplu",
        "accepted": ["backtracking", "backtracking simplu", "bt", "back tracking",
                     "backtrack", "cautare cu revenire", "back-tracking",
                     "backtracking basic", "bt simplu"]
    },
    "forward_checking": {
        "name": "Forward Checking",
        "accepted": ["forward checking", "fc", "forward-checking", "forwardchecking",
                     "forward check", "verificare inainte", "propagare constrangeri",
                     "backtracking fc", "bt fc", "backtracking forward checking"]
    },

    # Căutări informate
    "a_star": {
        "name": "A*",
        "accepted": ["a*", "a star", "a-star", "astar", "a stea", "algoritm a*",
                     "algoritmul a star", "a *"]
    },
    "ida_star": {
        "name": "IDA*",
        "accepted": ["ida*", "ida star", "ida-star", "idastar", "ida stea",
                     "iterative deepening a*", "ida *"]
    },
    "greedy": {
        "name": "Greedy Best-First",
        "accepted": ["greedy", "greedy best first", "best first", "greedy search",
                     "lacom", "cautare greedy", "best-first", "greedy best-first"]
    },

    # Căutări locale
    "hill_climbing": {
        "name": "Hill Climbing",
        "accepted": ["hill climbing", "hillclimbing", "hill-climbing", "hc",
                     "hill climb", "catarare", "urcarea dealului"]
    },
    "simulated_annealing": {
        "name": "Simulated Annealing",
        "accepted": ["simulated annealing", "sa", "annealing", "racire simulata",
                     "simulated anealing", "calire simulata", "simulare annealing"]
    },
    "min_conflicts": {
        "name": "Min-Conflicts",
        "accepted": ["min conflicts", "min-conflicts", "minconflicts",
                     "minimum conflicts", "conflicte minime", "min conflict",
                     "minimum conflict", "min-conflict"]
    },

    # Specifice
    "warnsdorff": {
        "name": "Euristica Warnsdorff",
        "accepted": ["warnsdorff", "warnsdorf", "euristica warnsdorff",
                     "regula warnsdorff", "warnsdorff heuristic", "warnsdorf heuristic",
                     "algoritmul warnsdorff", "metoda warnsdorff"]
    },
    "frame_stewart": {
        "name": "Algoritmul Frame-Stewart",
        "accepted": ["frame stewart", "frame-stewart", "framestewart",
                     "algoritm frame stewart", "frame-stewart algorithm",
                     "frame si stewart", "frame & stewart"]
    },
    "recursiv_hanoi": {
        "name": "Algoritmul recursiv clasic",
        "accepted": ["recursiv", "algoritm recursiv", "recursiv clasic",
                     "recursiv hanoi", "solutie recursiva", "recursive",
                     "metoda recursiva", "rezolvare recursiva", "recursie",
                     "algoritm recursiv clasic", "hanoi recursiv"]
    }
}


# ==================== PROBLEME ====================

@dataclass
class StrategyQuestion:
    """O întrebare despre strategie."""
    problem_type: str           # n_queens, hanoi, graph_coloring, knights_tour
    problem_name: str           # Numele frumos
    description: str            # Descrierea instanței
    params: dict                # Parametrii (n, k, etc.)
    correct_strategy_id: str    # ID-ul strategiei corecte
    correct_strategy_name: str  # Numele strategiei
    explanation: str            # De ce e corectă


def generate_nqueens_question() -> StrategyQuestion:
    """Generează o întrebare N-Queens cu parametri random."""

    # Alege dimensiunea
    n = random.choice([4, 6, 8, 10, 12, 15, 20, 25, 30, 50, 100])

    # Determină strategia corectă (2 variante)
    if n <= 15:
        strategy_id = "forward_checking"
        explanation = f"Pentru N={n} (instanță mică/medie), Forward Checking este suficient. Elimină valorile inconsistente din domenii imediat ce se face o asignare, reducând spațiul de căutare."
    else:
        strategy_id = "min_conflicts"
        explanation = f"Pentru N={n} (instanță mare), căutarea locală cu Min-Conflicts este mult mai eficientă. Pornește de la o configurație completă și repară conflictele iterativ."

    descriptions = [
        f"Plasează {n} regine pe o tablă de șah {n}×{n} astfel încât nicio regină să nu atace alta.",
        f"Ai o tablă de {n}×{n}. Găsește o configurație validă pentru {n} regine.",
        f"Rezolvă problema celor {n} regine pe o tablă {n}×{n}."
    ]

    return StrategyQuestion(
        problem_type="n_queens",
        problem_name=f"N-Queens (N={n})",
        description=random.choice(descriptions),
        params={"n": n},
        correct_strategy_id=strategy_id,
        correct_strategy_name=STRATEGIES[strategy_id]["name"],
        explanation=explanation
    )


def generate_hanoi_question() -> StrategyQuestion:
    """Generează o întrebare Towers of Hanoi."""

    # Alege parametrii
    n = random.choice([3, 4, 5, 6, 7, 8, 10, 15, 20])
    k = random.choice([3, 4, 5])  # număr de tije

    # Determină strategia corectă
    if k == 3:
        strategy_id = "recursiv_hanoi"
        moves = 2**n - 1
        explanation = f"Cu 3 tije, algoritmul recursiv clasic este optim. Rezolvă în exact 2^{n}-1 = {moves} mutări. Nu există soluție mai bună."
    else:
        strategy_id = "frame_stewart"
        explanation = f"Cu {k} tije (mai mult de 3), algoritmul Frame-Stewart (1941) oferă o soluție mai eficientă decât recursivul clasic."

    descriptions = [
        f"Mută {n} discuri de pe tija A pe tija C folosind {k} tije în total.",
        f"Turnurile din Hanoi: {n} discuri, {k} tije. Găsește strategia optimă.",
        f"Ai {n} discuri și {k} tije. Mută toată stiva pe ultima tijă."
    ]

    return StrategyQuestion(
        problem_type="hanoi",
        problem_name=f"Towers of Hanoi ({n} discuri, {k} tije)",
        description=random.choice(descriptions),
        params={"n": n, "k": k},
        correct_strategy_id=strategy_id,
        correct_strategy_name=STRATEGIES[strategy_id]["name"],
        explanation=explanation
    )


def generate_graph_coloring_question() -> StrategyQuestion:
    """Generează o întrebare Graph Coloring."""

    # Alege parametrii
    nodes = random.choice([5, 8, 10, 12, 15, 20, 25, 30, 40, 50])
    max_edges = nodes * (nodes - 1) // 2
    density = random.choice(["sparse", "medium", "dense"])

    if density == "sparse":
        edges = random.randint(nodes - 1, min(nodes * 2, max_edges))
    elif density == "medium":
        edges = random.randint(nodes * 2, max(nodes * 2 + 1, max_edges // 2))
    else:
        edges = random.randint(max(1, max_edges // 2), max_edges)

    k = random.choice([3, 4, 5, 6])  # culori

    density_ro = {"sparse": "rar", "medium": "mediu", "dense": "dens"}

    # Determină strategia corectă (2 variante)
    if nodes <= 20:
        strategy_id = "forward_checking"
        explanation = f"Pentru un graf mic/mediu ({nodes} noduri), Forward Checking este suficient. Elimină culorile inconsistente din domenii și garantează soluția dacă există."
    else:
        strategy_id = "min_conflicts"
        explanation = f"Pentru grafuri mari ({nodes} noduri), Min-Conflicts este mai practic: pornește cu o colorare oarecare și repară conflictele iterativ."

    descriptions = [
        f"Colorează un graf cu {nodes} noduri și {edges} muchii folosind maxim {k} culori.",
        f"Ai un graf {density_ro[density]} ({nodes} noduri, {edges} muchii). Găsește o {k}-colorare validă.",
        f"Graph Coloring: {nodes} noduri, {edges} muchii, {k} culori disponibile."
    ]

    return StrategyQuestion(
        problem_type="graph_coloring",
        problem_name=f"Graph Coloring ({nodes} noduri, {k} culori)",
        description=random.choice(descriptions),
        params={"nodes": nodes, "edges": edges, "k": k, "density": density},
        correct_strategy_id=strategy_id,
        correct_strategy_name=STRATEGIES[strategy_id]["name"],
        explanation=explanation
    )


def generate_knights_tour_question() -> StrategyQuestion:
    """Generează o întrebare Knight's Tour."""

    # Alege dimensiunea
    n = random.choice([5, 6, 7, 8, 10, 12, 15, 20])

    # Determină strategia corectă
    if n <= 5:
        strategy_id = "backtracking"
        explanation = f"Pentru o tablă {n}×{n} mică, backtracking simplu funcționează în timp rezonabil."
    else:
        strategy_id = "warnsdorff"
        explanation = f"Pentru {n}×{n}, euristica Warnsdorff este esențială: la fiecare pas, alege celula cu cele mai puține mutări viitoare disponibile. Aproape întotdeauna găsește soluția în O(n²)."

    total_cells = n * n
    descriptions = [
        f"Un cal trebuie să viziteze toate cele {total_cells} celule ale unei table {n}×{n} exact o dată.",
        f"Knight's Tour pe o tablă {n}×{n}. Găsește un traseu care acoperă toată tabla.",
        f"Problema calului: tablă {n}×{n}, vizitează fiecare celulă o singură dată."
    ]

    return StrategyQuestion(
        problem_type="knights_tour",
        problem_name=f"Knight's Tour ({n}×{n})",
        description=random.choice(descriptions),
        params={"n": n},
        correct_strategy_id=strategy_id,
        correct_strategy_name=STRATEGIES[strategy_id]["name"],
        explanation=explanation
    )


def generate_random_question() -> StrategyQuestion:
    """Generează o întrebare random din cele 4 probleme."""
    generators = [
        generate_nqueens_question,
        generate_hanoi_question,
        generate_graph_coloring_question,
        generate_knights_tour_question
    ]
    return random.choice(generators)()


def generate_specific_question(problem_type: str) -> StrategyQuestion:
    """Generează o întrebare pentru o problemă specifică."""
    generators = {
        "n_queens": generate_nqueens_question,
        "hanoi": generate_hanoi_question,
        "graph_coloring": generate_graph_coloring_question,
        "knights_tour": generate_knights_tour_question
    }
    if problem_type not in generators:
        raise ValueError(f"Problemă necunoscută: {problem_type}")
    return generators[problem_type]()


# ==================== GENERARE CU PARAMETRI CUSTOM ====================

def generate_custom_nqueens(n: int) -> StrategyQuestion:
    """Generează o întrebare N-Queens cu N specificat."""
    if n < 4:
        n = 4
    if n > 1000:
        n = 1000

    if n <= 15:
        strategy_id = "forward_checking"
        explanation = f"Pentru N={n} (instanță mică/medie), Forward Checking este suficient. Elimină valorile inconsistente din domenii imediat ce se face o asignare, reducând spațiul de căutare."
    else:
        strategy_id = "min_conflicts"
        explanation = f"Pentru N={n} (instanță mare), căutarea locală cu Min-Conflicts este mult mai eficientă. Pornește de la o configurație completă și repară conflictele iterativ."

    return StrategyQuestion(
        problem_type="n_queens",
        problem_name=f"N-Queens (N={n})",
        description=f"Plasează {n} regine pe o tablă de șah {n}×{n} astfel încât nicio regină să nu atace alta.",
        params={"n": n},
        correct_strategy_id=strategy_id,
        correct_strategy_name=STRATEGIES[strategy_id]["name"],
        explanation=explanation
    )


def generate_custom_hanoi(n: int, k: int) -> StrategyQuestion:
    """Generează o întrebare Hanoi cu n discuri și k tije."""
    if n < 1:
        n = 1
    if n > 50:
        n = 50
    if k < 3:
        k = 3
    if k > 10:
        k = 10

    if k == 3:
        strategy_id = "recursiv_hanoi"
        moves = 2**n - 1
        explanation = f"Cu 3 tije, algoritmul recursiv clasic este optim. Rezolvă în exact 2^{n}-1 = {moves} mutări. Nu există soluție mai bună."
    else:
        strategy_id = "frame_stewart"
        explanation = f"Cu {k} tije (mai mult de 3), algoritmul Frame-Stewart (1941) oferă o soluție mai eficientă decât recursivul clasic."

    return StrategyQuestion(
        problem_type="hanoi",
        problem_name=f"Towers of Hanoi ({n} discuri, {k} tije)",
        description=f"Mută {n} discuri de pe tija A pe tija C folosind {k} tije în total.",
        params={"n": n, "k": k},
        correct_strategy_id=strategy_id,
        correct_strategy_name=STRATEGIES[strategy_id]["name"],
        explanation=explanation
    )


def generate_custom_graph_coloring(nodes: int, edges: int, k: int) -> StrategyQuestion:
    """Generează o întrebare Graph Coloring cu parametri specificați."""
    if nodes < 3:
        nodes = 3
    if nodes > 100:
        nodes = 100

    max_edges = nodes * (nodes - 1) // 2
    if edges < nodes - 1:
        edges = nodes - 1
    if edges > max_edges:
        edges = max_edges

    if k < 2:
        k = 2
    if k > 10:
        k = 10

    if nodes <= 20:
        strategy_id = "forward_checking"
        explanation = f"Pentru un graf mic/mediu ({nodes} noduri), Forward Checking este suficient. Elimină culorile inconsistente din domenii și garantează soluția dacă există."
    else:
        strategy_id = "min_conflicts"
        explanation = f"Pentru grafuri mari ({nodes} noduri), Min-Conflicts este mai practic: pornește cu o colorare oarecare și repară conflictele iterativ."

    return StrategyQuestion(
        problem_type="graph_coloring",
        problem_name=f"Graph Coloring ({nodes} noduri, {k} culori)",
        description=f"Colorează un graf cu {nodes} noduri și {edges} muchii folosind maxim {k} culori.",
        params={"nodes": nodes, "edges": edges, "k": k},
        correct_strategy_id=strategy_id,
        correct_strategy_name=STRATEGIES[strategy_id]["name"],
        explanation=explanation
    )


def generate_custom_knights_tour(n: int) -> StrategyQuestion:
    """Generează o întrebare Knight's Tour cu n specificat."""
    if n < 5:
        n = 5
    if n > 50:
        n = 50

    if n <= 5:
        strategy_id = "backtracking"
        explanation = f"Pentru o tablă {n}×{n} mică, backtracking simplu funcționează în timp rezonabil."
    else:
        strategy_id = "warnsdorff"
        explanation = f"Pentru {n}×{n}, euristica Warnsdorff este esențială: la fiecare pas, alege celula cu cele mai puține mutări viitoare disponibile. Aproape întotdeauna găsește soluția în O(n²)."

    total_cells = n * n
    return StrategyQuestion(
        problem_type="knights_tour",
        problem_name=f"Knight's Tour ({n}×{n})",
        description=f"Un cal trebuie să viziteze toate cele {total_cells} celule ale unei table {n}×{n} exact o dată.",
        params={"n": n},
        correct_strategy_id=strategy_id,
        correct_strategy_name=STRATEGIES[strategy_id]["name"],
        explanation=explanation
    )


def generate_custom_question(problem_type: str, params: dict) -> StrategyQuestion:
    """Generează o întrebare cu parametri custom."""
    if problem_type == "n_queens":
        return generate_custom_nqueens(params.get("n", 8))
    elif problem_type == "hanoi":
        return generate_custom_hanoi(params.get("n", 5), params.get("k", 3))
    elif problem_type == "graph_coloring":
        return generate_custom_graph_coloring(
            params.get("nodes", 10),
            params.get("edges", 20),
            params.get("k", 3)
        )
    elif problem_type == "knights_tour":
        return generate_custom_knights_tour(params.get("n", 8))
    else:
        raise ValueError(f"Problemă necunoscută: {problem_type}")


# ==================== VERIFICARE RĂSPUNS ====================

def check_strategy_answer(user_answer: str, question: StrategyQuestion) -> dict:
    """
    Verifică dacă răspunsul userului e corect.

    Args:
        user_answer: Ce a scris userul
        question: Întrebarea generată

    Returns:
        dict cu is_correct, feedback, explanation
    """
    # Normalizează răspunsul
    normalized = normalize(user_answer)

    # Verifică dacă răspunsul match-uiește strategia corectă
    correct_strategy = STRATEGIES[question.correct_strategy_id]

    is_correct = False
    matched_strategy = None
    matched_strategy_id = None

    # Verifică mai întâi strategia corectă
    for accepted in correct_strategy["accepted"]:
        accepted_norm = normalize(accepted)
        if accepted_norm in normalized or normalized in accepted_norm or accepted_norm == normalized:
            is_correct = True
            matched_strategy = question.correct_strategy_name
            matched_strategy_id = question.correct_strategy_id
            break

    # Dacă nu e corect, verifică dacă a dat altă strategie validă (pentru feedback)
    if not is_correct:
        for strategy_id, strategy_data in STRATEGIES.items():
            for accepted in strategy_data["accepted"]:
                accepted_norm = normalize(accepted)
                if accepted_norm in normalized or normalized in accepted_norm or accepted_norm == normalized:
                    matched_strategy = strategy_data["name"]
                    matched_strategy_id = strategy_id
                    break
            if matched_strategy:
                break

    # Construiește răspunsul
    if is_correct:
        return {
            "is_correct": True,
            "user_strategy": matched_strategy,
            "correct_strategy": question.correct_strategy_name,
            "feedback": f"Corect! {question.correct_strategy_name} este alegerea optimă.",
            "explanation": question.explanation
        }
    elif matched_strategy:
        return {
            "is_correct": False,
            "user_strategy": matched_strategy,
            "correct_strategy": question.correct_strategy_name,
            "feedback": f"Ai ales {matched_strategy}, dar răspunsul corect este {question.correct_strategy_name}.",
            "explanation": question.explanation
        }
    else:
        return {
            "is_correct": False,
            "user_strategy": None,
            "correct_strategy": question.correct_strategy_name,
            "feedback": f"Nu am recunoscut strategia. Răspunsul corect este {question.correct_strategy_name}.",
            "explanation": question.explanation,
            "hint": "Strategii valide: " + ", ".join([s["name"] for s in list(STRATEGIES.values())[:8]]) + "..."
        }


def get_strategies_list() -> list:
    """Returnează lista de strategii pentru afișare."""
    return [{"id": k, "name": v["name"]} for k, v in STRATEGIES.items()]


def question_to_dict(q: StrategyQuestion) -> dict:
    """Convertește StrategyQuestion în dict pentru sesiune."""
    return {
        "problem_type": q.problem_type,
        "problem_name": q.problem_name,
        "description": q.description,
        "params": q.params,
        "correct_strategy_id": q.correct_strategy_id,
        "correct_strategy_name": q.correct_strategy_name,
        "explanation": q.explanation
    }


def dict_to_question(d: dict) -> StrategyQuestion:
    """Convertește dict în StrategyQuestion."""
    return StrategyQuestion(**d)
