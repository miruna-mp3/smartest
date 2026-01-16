
import random


def build_tree2(left, right):
    left_nodes = [{"type": "leaf", "value": v, "children": []} for v in left]
    right_nodes = [{"type": "leaf", "value": v, "children": []} for v in right]
    left_min = {"type": "min", "children": left_nodes}
    right_min = {"type": "min", "children": right_nodes}
    root = {"type": "max", "children": [left_min, right_min]}
    return root


def build_tree3(left_pairs, right_pairs):
    def make_max(pair):
        return {
            "type": "max",
            "children": [
                {"type": "leaf", "value": pair[0], "children": []},
                {"type": "leaf", "value": pair[1], "children": []},
            ],
        }

    left_max1 = make_max(left_pairs[0])
    left_max2 = make_max(left_pairs[1])
    right_max1 = make_max(right_pairs[0])
    right_max2 = make_max(right_pairs[1])
    left_min = {"type": "min", "children": [left_max1, left_max2]}
    right_min = {"type": "min", "children": [right_max1, right_max2]}
    root = {"type": "max", "children": [left_min, right_min]}
    return root


def alpha_beta(node, alpha, beta, visited):
    t = node["type"]
    if t == "leaf":
        visited[0] += 1
        return node["value"]
    if t == "max":
        value = float("-inf")
        for child in node["children"]:
            v = alpha_beta(child, alpha, beta, visited)
            if v > value:
                value = v
            if value > alpha:
                alpha = value
            if alpha >= beta:
                break
        return value
    if t == "min":
        value = float("inf")
        for child in node["children"]:
            v = alpha_beta(child, alpha, beta, visited)
            if v < value:
                value = v
            if value < beta:
                beta = value
            if alpha >= beta:
                break
        return value
    raise ValueError("Unknown node type")


def generate_minimax_instance(difficulty="medium"):
    """
    Generează o instanță minimax cu dificultate variabilă.

    Dificultate:
    - easy: arbore cu adâncime 2 (4 frunze)
    - medium: arbore cu adâncime 2 sau 3 (4-8 frunze)
    - hard: arbore cu adâncime 3 (8 frunze)
    """
    if difficulty == "easy":
        depth = 2
    elif difficulty == "hard":
        depth = 3
    else:  # medium
        depth = random.choice([2, 3])
    if depth == 2:
        left = [random.randint(-9, 9) for _ in range(2)]
        right = [random.randint(-9, 9) for _ in range(2)]
        tree = build_tree2(left, right)
        visited = [0]
        root_val = alpha_beta(tree, float("-inf"), float("inf"), visited)
        return {
            "depth": 2,
            "left_leaves_2": left,
            "right_leaves_2": right,
            "root_value": root_val,
            "visited_leaves": visited[0],
        }
    left_pairs = [[random.randint(-9, 9), random.randint(-9, 9)] for _ in range(2)]
    right_pairs = [[random.randint(-9, 9), random.randint(-9, 9)] for _ in range(2)]
    tree = build_tree3(left_pairs, right_pairs)
    visited = [0]
    root_val = alpha_beta(tree, float("-inf"), float("inf"), visited)
    return {
        "depth": 3,
        "left_pairs_3": left_pairs,
        "right_pairs_3": right_pairs,
        "root_value": root_val,
        "visited_leaves": visited[0],
    }


def build_minimax_svg(instance):
    if instance["depth"] == 2:
        left = instance["left_leaves_2"]
        right = instance["right_leaves_2"]
        w = 600
        h = 280
        svg = []
        svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">')
        svg.append('<style>text{font-family:Arial, sans-serif;font-size:14px;}</style>')
        root_x, root_y = 300, 40
        min_l_x, min_l_y = 150, 120
        min_r_x, min_r_y = 450, 120
        l1_x, l1_y = 100, 220
        l2_x, l2_y = 200, 220
        r1_x, r1_y = 400, 220
        r2_x, r2_y = 500, 220
        svg.append(f'<line x1="{root_x}" y1="{root_y}" x2="{min_l_x}" y2="{min_l_y}" stroke="black"/>')
        svg.append(f'<line x1="{root_x}" y1="{root_y}" x2="{min_r_x}" y2="{min_r_y}" stroke="black"/>')
        svg.append(f'<line x1="{min_l_x}" y1="{min_l_y}" x2="{l1_x}" y2="{l1_y}" stroke="black"/>')
        svg.append(f'<line x1="{min_l_x}" y1="{min_l_y}" x2="{l2_x}" y2="{l2_y}" stroke="black"/>')
        svg.append(f'<line x1="{min_r_x}" y1="{min_r_y}" x2="{r1_x}" y2="{r1_y}" stroke="black"/>')
        svg.append(f'<line x1="{min_r_x}" y1="{min_r_y}" x2="{r2_x}" y2="{r2_y}" stroke="black"/>')
        svg.append(f'<circle cx="{root_x}" cy="{root_y}" r="18" fill="#f0f0f0" stroke="black"/>')
        svg.append(f'<text x="{root_x}" y="{root_y+5}" text-anchor="middle">MAX</text>')
        svg.append(f'<circle cx="{min_l_x}" cy="{min_l_y}" r="16" fill="#f8f8f8" stroke="black"/>')
        svg.append(f'<text x="{min_l_x}" y="{min_l_y+5}" text-anchor="middle">MIN</text>')
        svg.append(f'<circle cx="{min_r_x}" cy="{min_r_y}" r="16" fill="#f8f8f8" stroke="black"/>')
        svg.append(f'<text x="{min_r_x}" y="{min_r_y+5}" text-anchor="middle">MIN</text>')
        for (x, y, val) in [
            (l1_x, l1_y, left[0]),
            (l2_x, l2_y, left[1]),
            (r1_x, r1_y, right[0]),
            (r2_x, r2_y, right[1]),
        ]:
            svg.append(f'<circle cx="{x}" cy="{y}" r="14" fill="white" stroke="black"/>')
            svg.append(f'<text x="{x}" y="{y+5}" text-anchor="middle">{val}</text>')
        svg.append("</svg>")
        return "".join(svg)

    left_pairs = instance["left_pairs_3"]
    right_pairs = instance["right_pairs_3"]
    w = 800
    h = 360
    svg = []
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">')
    svg.append('<style>text{font-family:Arial, sans-serif;font-size:14px;}</style>')
    root_x, root_y = 400, 40
    min_l_x, min_l_y = 200, 120
    min_r_x, min_r_y = 600, 120
    max_ll_x, max_ll_y = 100, 220
    max_lr_x, max_lr_y = 300, 220
    max_rl_x, max_rl_y = 500, 220
    max_rr_x, max_rr_y = 700, 220
    leaf_y = 320
    coords_max = [
        (max_ll_x, max_ll_y, left_pairs[0]),
        (max_lr_x, max_lr_y, left_pairs[1]),
        (max_rl_x, max_rl_y, right_pairs[0]),
        (max_rr_x, max_rr_y, right_pairs[1]),
    ]
    svg.append(f'<line x1="{root_x}" y1="{root_y}" x2="{min_l_x}" y2="{min_l_y}" stroke="black"/>')
    svg.append(f'<line x1="{root_x}" y1="{root_y}" x2="{min_r_x}" y2="{min_r_y}" stroke="black"/>')
    for (mx, my, _) in [
        (max_ll_x, max_ll_y, None),
        (max_lr_x, max_lr_y, None),
        (max_rl_x, max_rl_y, None),
        (max_rr_x, max_rr_y, None),
    ]:
        if mx < 400:
            parent_x, parent_y = min_l_x, min_l_y
        else:
            parent_x, parent_y = min_r_x, min_r_y
        svg.append(f'<line x1="{parent_x}" y1="{parent_y}" x2="{mx}" y2="{my}" stroke="black"/>')
    svg.append(f'<circle cx="{root_x}" cy="{root_y}" r="18" fill="#f0f0f0" stroke="black"/>')
    svg.append(f'<text x="{root_x}" y="{root_y+5}" text-anchor="middle">MAX</text>')
    svg.append(f'<circle cx="{min_l_x}" cy="{min_l_y}" r="16" fill="#f8f8f8" stroke="black"/>')
    svg.append(f'<text x="{min_l_x}" y="{min_l_y+5}" text-anchor="middle">MIN</text>')
    svg.append(f'<circle cx="{min_r_x}" cy="{min_r_y}" r="16" fill="#f8f8f8" stroke="black"/>')
    svg.append(f'<text x="{min_r_x}" y="{min_r_y+5}" text-anchor="middle">MIN</text>')
    for (mx, my, pair) in coords_max:
        svg.append(f'<circle cx="{mx}" cy="{my}" r="16" fill="#f0f0ff" stroke="black"/>')
        svg.append(f'<text x="{mx}" y="{my+5}" text-anchor="middle">MAX</text>')
        lx1 = mx - 30
        lx2 = mx + 30
        svg.append(f'<line x1="{mx}" y1="{my}" x2="{lx1}" y2="{leaf_y}" stroke="black"/>')
        svg.append(f'<line x1="{mx}" y1="{my}" x2="{lx2}" y2="{leaf_y}" stroke="black"/>')
        for (x, val) in [(lx1, pair[0]), (lx2, pair[1])]:
            svg.append(f'<circle cx="{x}" cy="{leaf_y}" r="14" fill="white" stroke="black"/>')
            svg.append(f'<text x="{x}" y="{leaf_y+5}" text-anchor="middle">{val}</text>')
    svg.append("</svg>")
    return "".join(svg)


def build_minimax_explanation(instance):
    if instance["depth"] == 2:
        left = instance["left_leaves_2"]
        right = instance["right_leaves_2"]
        L1, L2 = left
        R1, R2 = right

        lines = []
        lines.append(
            "Aplicăm algoritmul MinMax cu tăiere Alpha-Beta pe arborele de adâncime 2 (MAX → MIN → frunze)."
        )
        lines.append("Ordinea de explorare este stânga → dreapta.<br>")

        lines.append("<strong>1. Evaluarea subarborelui stâng (nod MIN):</strong>")
        lines.append("• Inițial: α = −∞, β = +∞.")
        lines.append(f"• Prima frunză stângă: {L1} → MIN setează β = {L1}.")
        lines.append(f"• A doua frunză stângă: {L2} → valoarea MIN stânga devine min({L1}, {L2}) = {min(L1,L2)}.")

        Lmin = min(L1, L2)
        lines.append(f"• MIN stânga returnează valoarea {Lmin} către rădăcina MAX.")
        lines.append(f"• MAX actualizează α = max(−∞, {Lmin}) = {Lmin}.<br>")

        lines.append("<strong>2. Evaluarea subarborelui drept (nod MIN):</strong>")
        lines.append(f"• La intrarea în nodul MIN dreapta: α = {Lmin}, β = +∞.")
        lines.append(f"• Evaluăm prima frunză dreaptă: {R1} → MIN setează β = {R1}.")

        if Lmin >= R1:
            lines.append(
                f"• Condiția de tăiere este îndeplinită: α ≥ β ({Lmin} ≥ {R1}). "
                "Asta înseamnă că MAX nu are nevoie de un copil MIN mai mic decât ceea ce deja are. "
                "→ <strong>Tăiere Alpha-Beta</strong>: a doua frunză dreaptă NU mai este evaluată."
            )
            Rmin = R1
            pruned = True
        else:
            lines.append(
                f"• α < β ({Lmin} < {R1}), deci nu apare tăiere. Evaluăm și a doua frunză dreaptă: {R2}."
            )
            Rmin = min(R1, R2)
            pruned = False

        lines.append(f"• Valoarea nodului MIN dreapta este {Rmin}.<br>")

        root = instance["root_value"]
        visited = instance["visited_leaves"]

        lines.append("<strong>3. Rădăcina MAX:</strong>")
        lines.append(f"• MAX alege max({Lmin}, {Rmin}) = {root}.<br>")

        if pruned:
            lines.append(
                f"• Au fost evaluate doar {visited} frunze, "
                "deoarece una a fost eliminată prin tăiere Alpha-Beta."
            )
        else:
            lines.append(f"• Nu s-a produs tăiere → au fost evaluate toate cele {visited} frunze.")

        return "<br>".join(lines)

    left_pairs = instance["left_pairs_3"]
    right_pairs = instance["right_pairs_3"]
    visited = instance["visited_leaves"]
    root = instance["root_value"]

    lines = []
    lines.append(
        "Aplicăm algoritmul MinMax cu tăiere Alpha-Beta pe arborele de adâncime 3 (MAX → MIN → MAX → frunze)."
    )
    lines.append("Explorarea se face stânga → dreapta, iar fiecare nod MAX întoarce maximul frunzelor sale.<br>")

    lines.append("<strong>1. Evaluarea subarborelui stâng (nod MIN):</strong>")
    lines.append("• Inițial: α = −∞, β = +∞ în rădăcina MAX.")

    # Simulate alpha-beta exactly as the algorithm does
    # Root MAX starts with alpha=-inf, beta=+inf
    # Left MIN inherits these values
    alpha_at_root = float("-inf")
    beta_at_left_min = float("inf")
    Lvals = []
    leaves_evaluated = 0
    pruned_locations = []

    # Process left MIN's children (two MAX nodes)
    for i, (a, b) in enumerate(left_pairs, start=1):
        # This MAX node inherits alpha from root, beta from left MIN
        alpha_at_max = alpha_at_root
        beta_at_max = beta_at_left_min

        lines.append(f"• Nod MAX stânga #{i} (α={alpha_at_max if alpha_at_max != float('-inf') else '−∞'}, β={beta_at_max if beta_at_max != float('inf') else '+∞'}):")

        # Evaluate first leaf
        leaves_evaluated += 1
        value = a
        lines.append(f"  → Frunza {a}: valoare = {a}.")
        if value > alpha_at_max:
            alpha_at_max = value

        # Check pruning before second leaf
        if alpha_at_max >= beta_at_max:
            lines.append(
                f"  → Tăiere: α ({alpha_at_max}) ≥ β ({beta_at_max}), frunza {b} NU se evaluează."
            )
            pruned_locations.append(f"MAX stânga #{i}")
        else:
            # Evaluate second leaf
            leaves_evaluated += 1
            lines.append(f"  → Frunza {b}: valoare = max({a}, {b}) = {max(a, b)}.")
            value = max(a, b)

        Lvals.append(value)
        # Update beta for left MIN
        if value < beta_at_left_min:
            beta_at_left_min = value

    Lmin = min(Lvals)
    lines.append(f"• Nodul MIN stânga întoarce min({Lvals}) = {Lmin} către rădăcina MAX.")
    alpha_at_root = max(alpha_at_root, Lmin)
    lines.append(f"• Rădăcina MAX actualizează α = {Lmin}.<br>")

    lines.append("<strong>2. Evaluarea subarborelui drept (nod MIN):</strong>")
    lines.append(f"• La intrare în MIN dreapta: α = {alpha_at_root}, β = +∞.")

    Rvals = []
    beta_at_right_min = float("inf")
    right_min_pruned = False

    # Process right MIN's children (two MAX nodes)
    for i, (a, b) in enumerate(right_pairs, start=1):
        if right_min_pruned:
            lines.append(f"• Nod MAX dreapta #{i}: NU se evaluează (tăiere anterioară).")
            pruned_locations.append(f"MAX dreapta #{i} (întreg)")
            continue

        # This MAX node inherits alpha from root, beta from right MIN
        alpha_at_max = alpha_at_root
        beta_at_max = beta_at_right_min

        lines.append(f"• Nod MAX dreapta #{i} (α={alpha_at_max}, β={beta_at_max if beta_at_max != float('inf') else '+∞'}):")

        # Evaluate first leaf
        leaves_evaluated += 1
        value = a
        lines.append(f"  → Frunza {a}: valoare = {a}.")
        if value > alpha_at_max:
            alpha_at_max = value

        # Check pruning before second leaf
        if alpha_at_max >= beta_at_max:
            lines.append(
                f"  → Tăiere: α ({alpha_at_max}) ≥ β ({beta_at_max}), frunza {b} NU se evaluează."
            )
            pruned_locations.append(f"MAX dreapta #{i}")
        else:
            # Evaluate second leaf
            leaves_evaluated += 1
            lines.append(f"  → Frunza {b}: valoare = max({a}, {b}) = {max(a, b)}.")
            value = max(a, b)

        Rvals.append(value)
        # Update beta for right MIN
        if value < beta_at_right_min:
            beta_at_right_min = value

        # Check if MIN right should prune remaining children
        if alpha_at_root >= beta_at_right_min:
            lines.append(
                f"  → Tăiere la MIN dreapta: α ({alpha_at_root}) ≥ β ({beta_at_right_min}). "
                "Restul subarborelui drept NU se evaluează."
            )
            right_min_pruned = True

    Rmin = min(Rvals) if Rvals else float("inf")
    lines.append(f"• MIN dreapta trimite valoarea min({Rvals}) = {Rmin}.<br>")

    lines.append("<strong>3. Rădăcina MAX:</strong>")
    lines.append(f"• MAX alege max({Lmin}, {Rmin}) = {root}.<br>")

    if visited < 8:
        lines.append(
            f"• A avut loc tăiere Alpha-Beta → au fost evaluate doar {visited} din 8 frunze."
        )
        if pruned_locations:
            lines.append(f"  Locații tăiere: {', '.join(pruned_locations)}.")
    else:
        lines.append(f"• Nu s-a produs tăiere → toate cele 8 frunze au fost evaluate.")

    return "<br>".join(lines)


def create_minimax_question_data(difficulty="medium"):
    instance = generate_minimax_instance(difficulty=difficulty)
    svg_html = build_minimax_svg(instance)
    if instance["depth"] == 2:
        desc = (
            "<p>Considerăm un arbore de joc cu doi jucători, MAX (în rădăcină) și MIN (nivelul următor), "
            "cu doi copii MIN și patru frunze (nivel terminal).</p>"
        )
    else:
        desc = (
            "<p>Considerăm un arbore de joc cu doi jucători, MAX (în rădăcină) și MIN (nivelul următor), "
            "cu structură pe trei nivele (MAX → MIN → MAX → frunze).</p>"
        )
    statement_html = (
        desc
        + "<p>Arborele de joc (valorile frunzelor) este:</p>"
        + svg_html
        + "<p><strong>Cerință:</strong> Aplicați algoritmul MinMax cu tăiere Alpha-Beta și indicați:</p>"
        "<ul>"
        "<li>valoarea din rădăcină (MAX);</li>"
        "<li>numărul de noduri frunză evaluate efectiv.</li>"
        "</ul>"
    )
    solution_text = (
        f"Valoarea rădăcinii = {instance['root_value']}, "
        f"frunze evaluate = {instance['visited_leaves']}."
    )
    explanation_html = build_minimax_explanation(instance)
    instance.update(
        {
            "type": "minimax",
            "statement_html": statement_html,
            "solution_text": solution_text,
            "solution_explanation": explanation_html,
        }
    )
    return instance
