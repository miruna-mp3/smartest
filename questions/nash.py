
import random


def generate_random_game(min_strategies=2, max_strategies=3, payoff_min=-3, payoff_max=5):
    rows = random.randint(min_strategies, max_strategies)
    cols = random.randint(min_strategies, max_strategies)
    payoff1 = [[random.randint(payoff_min, payoff_max) for _ in range(cols)] for _ in range(rows)]
    payoff2 = [[random.randint(payoff_min, payoff_max) for _ in range(cols)] for _ in range(rows)]
    return rows, cols, payoff1, payoff2


def find_pure_nash(payoff1, payoff2):
    rows = len(payoff1)
    cols = len(payoff1[0])
    ne_positions = []
    for i in range(rows):
        for j in range(cols):
            col_vals = [payoff1[r][j] for r in range(rows)]
            max1 = max(col_vals)
            if payoff1[i][j] != max1:
                continue
            row_vals = payoff2[i]
            max2 = max(row_vals)
            if payoff2[i][j] != max2:
                continue
            ne_positions.append((i, j))
    return ne_positions


def build_bimatrix_html(payoff1, payoff2):
    rows = len(payoff1)
    cols = len(payoff1[0])
    html = '<table class="payoff" border="1" cellpadding="4" cellspacing="0">'
    html += "<tr><th></th>"
    for j in range(cols):
        html += f"<th>B{j + 1}</th>"
    html += "</tr>"
    for i in range(rows):
        html += f"<tr><th>A{i + 1}</th>"
        for j in range(cols):
            html += f"<td>({payoff1[i][j]}, {payoff2[i][j]})</td>"
        html += "</tr>"
    html += "</table>"
    return html


def build_nash_explanation(payoff1, payoff2, ne_positions):
    rows = len(payoff1)
    cols = len(payoff1[0])
    lines = []
    lines.append("Determinăm echilibrele Nash pur folosind răspunsuri optime (best responses).")
    lines.append(
        "Mai întâi, pentru fiecare strategie a jucătorului 2 (fiecare coloană B<sub>j</sub>) "
        "căutăm răspunsurile optime ale jucătorului 1."
    )
    for j in range(cols):
        col_vals = [payoff1[i][j] for i in range(rows)]
        max_val = max(col_vals)
        pair_desc = ", ".join([f"A{i + 1} → {col_vals[i]}" for i in range(rows)])
        best_rows = ", ".join([f"A{i + 1}" for i in range(rows) if col_vals[i] == max_val])
        lines.append(
            f"&bull; Pentru coloana B{j + 1}: {pair_desc}; valoarea maximă pentru J1 este {max_val}, "
            f"deci răspuns optim pentru J1: {best_rows}."
        )
    lines.append(
        "Apoi, pentru fiecare strategie a jucătorului 1 (fiecare linie A<sub>i</sub>) "
        "căutăm răspunsurile optime ale jucătorului 2."
    )
    for i in range(rows):
        row_vals = payoff2[i]
        max_val = max(row_vals)
        pair_desc = ", ".join([f"B{j + 1} → {row_vals[j]}" for j in range(cols)])
        best_cols = ", ".join([f"B{j + 1}" for j in range(cols) if row_vals[j] == max_val])
        lines.append(
            f"&bull; Pentru linia A{i + 1}: {pair_desc}; valoarea maximă pentru J2 este {max_val}, "
            f"deci răspuns optim pentru J2: {best_cols}."
        )
    lines.append("O celulă este echilibru Nash pur dacă este simultan răspuns optim pentru ambii jucători.")
    if ne_positions:
        eq_str = ", ".join([f"(A{i + 1}, B{j + 1})" for (i, j) in ne_positions])
        lines.append(f"Celulele {eq_str} sunt răspunsuri optime reciproce, deci reprezintă echilibre Nash pure.")
    else:
        lines.append(
            "Nu există nicio celulă care să fie simultan răspuns optim pentru ambii jucători, "
            "deci jocul nu are echilibru Nash pur."
        )
    return "<br>".join(lines)


def create_nash_question_data(difficulty="medium"):
    """
    Generează o întrebare Nash cu dificultate variabilă.

    Dificultate:
    - easy: matrice 2x2
    - medium: matrice 2x3 sau 3x2
    - hard: matrice 3x3 sau 3x4
    """
    if difficulty == "easy":
        rows, cols, p1, p2 = generate_random_game(min_strategies=2, max_strategies=2)
    elif difficulty == "hard":
        rows, cols, p1, p2 = generate_random_game(min_strategies=3, max_strategies=4)
    else:  # medium
        rows, cols, p1, p2 = generate_random_game(min_strategies=2, max_strategies=3)
    ne_positions = find_pure_nash(p1, p2)
    table_html = build_bimatrix_html(p1, p2)
    statement_html = (
        "<p>Considerăm următorul joc în formă normală cu doi jucători.</p>"
        f"{table_html}"
        "<p>Strategiile jucătorului 1 (pe rânduri) sunt A1, A2, ..., iar "
        "strategiile jucătorului 2 (pe coloane) sunt B1, B2, ...</p>"
        "<p><strong>Cerință:</strong> Pentru jocul dat în forma normală (în matricea atașată), "
        "există echilibru Nash pur? Dacă da, indicați un profil de strategii "
        "(A<sub>i</sub>, B<sub>j</sub>) care formează un echilibru.</p>"
    )
    if not ne_positions:
        solution_text = "Nu există niciun echilibru Nash pur în acest joc."
    elif len(ne_positions) == 1:
        i, j = ne_positions[0]
        solution_text = f"Există un singur echilibru Nash pur: (A{i + 1}, B{j + 1})."
    else:
        eq_str = ", ".join([f"(A{i + 1}, B{j + 1})" for (i, j) in ne_positions])
        solution_text = f"Există mai multe echilibre Nash pure: {eq_str}."
    explanation_html = build_nash_explanation(p1, p2, ne_positions)
    ne_serializable = [[i, j] for (i, j) in ne_positions]
    return {
        "type": "nash",
        "rows": rows,
        "cols": cols,
        "has_ne": bool(ne_positions),
        "ne_positions": ne_serializable,
        "statement_html": statement_html,
        "solution_text": solution_text,
        "solution_explanation": explanation_html,
    }
