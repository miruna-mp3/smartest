
import random


def generate_csp_instance(difficulty="medium"):
    """
    Generează o instanță CSP cu dificultate variabilă.

    Dificultate:
    - easy: domenii mici (3 valori), 2 constrângeri simple
    - medium: domenii medii (3-4 valori), 2-4 constrângeri
    - hard: domenii mari (4-5 valori), 3-5 constrângeri complexe
    """
    vars_list = ["X", "Y", "Z"]
    domains = {}

    if difficulty == "easy":
        domain_size = 3
        num_constraints = 2
    elif difficulty == "hard":
        domain_size = random.choice([4, 5])
        num_constraints = random.randint(3, 5)
    else:  # medium
        domain_size = random.choice([3, 4])
        num_constraints = random.randint(2, 4)

    for v in vars_list:
        start = random.randint(1, 3)
        domains[v] = list(range(start, start + domain_size))

    possible = [
        ("X < Y", lambda a: a.get("X") is None or a.get("Y") is None or a["X"] < a["Y"]),
        ("Y < Z", lambda a: a.get("Y") is None or a.get("Z") is None or a["Y"] < a["Z"]),
        ("X != Y", lambda a: a.get("X") is None or a.get("Y") is None or a["X"] != a["Y"]),
        ("Z != X", lambda a: a.get("Z") is None or a.get("X") is None or a["Z"] != a["X"]),
        (
            "AllDiff(X,Y,Z)",
            lambda a: (
                len({v for v in [a.get("X"), a.get("Y"), a.get("Z")] if v is not None})
                == len([v for v in [a.get("X"), a.get("Y"), a.get("Z")] if v is not None])
            ),
        ),
        ("X + Y < Z + 2", lambda a: None in [a.get("X"), a.get("Y"), a.get("Z")] or a["X"] + a["Y"] < a["Z"] + 2),
        ("Y + Z != X + 1", lambda a: None in [a.get("X"), a.get("Y"), a.get("Z")] or a["Y"] + a["Z"] != a["X"] + 1),
        ("X != 2", lambda a: a.get("X") is None or a["X"] != 2),
        ("Z != 3", lambda a: a.get("Z") is None or a["Z"] != 3),
    ]

    # Pentru easy, preferă constrângeri simple
    if difficulty == "easy":
        simple_constraints = [c for c in possible if "!=" in c[0] or ("<" in c[0] and "+" not in c[0])]
        constraints = random.sample(simple_constraints[:4], k=min(num_constraints, len(simple_constraints[:4])))
    else:
        constraints = random.sample(possible, k=min(num_constraints, len(possible)))

    partial = {}
    # Pentru easy, oferă mai multe indicii (asignări parțiale)
    if difficulty == "easy":
        if random.random() < 0.8:
            v = random.choice(vars_list)
            partial[v] = random.choice(domains[v])
    elif difficulty == "medium":
        if random.random() < 0.6:
            v = random.choice(vars_list)
            partial[v] = random.choice(domains[v])
    # Pentru hard, fără asignări parțiale

    return {"vars": vars_list, "domains": domains, "constraints": constraints, "partial": partial}


def check_constraints(assign, constraints):
    for name, func in constraints:
        if not func(assign):
            return False
    return True


def select_mrv_variable(assign, domains):
    unassigned = [v for v in domains if v not in assign]
    return min(unassigned, key=lambda v: (len(domains[v]), v))


def forward_check(var, value, domains, constraints, assign):
    new_domains = {v: list(domains[v]) for v in domains}
    assign_tmp = assign.copy()
    assign_tmp[var] = value

    for other in domains:
        if other in assign_tmp:
            continue
        to_remove = []
        for val in new_domains[other]:
            assign_tmp2 = assign_tmp.copy()
            assign_tmp2[other] = val
            if not check_constraints(assign_tmp2, constraints):
                to_remove.append(val)
        for val in to_remove:
            new_domains[other].remove(val)
        if len(new_domains[other]) == 0:
            return None
    return new_domains


def record_step(tree, var, value, status, assign_snapshot):
    tree.append({"var": var, "value": value, "status": status, "assign": dict(assign_snapshot)})


def csp_backtrack(assign, domains, constraints, tree):
    if len(assign) == len(domains):
        record_step(tree, None, None, "solution", assign)
        return assign

    var = select_mrv_variable(assign, domains)

    for val in domains[var]:
        record_step(tree, var, val, "try", assign)
        test_assign = dict(assign)
        test_assign[var] = val

        if not check_constraints(test_assign, constraints):
            record_step(tree, var, val, "fc_fail", test_assign)
            continue

        new_domains = forward_check(var, val, domains, constraints, assign)
        if new_domains is None:
            record_step(tree, var, val, "fc_fail", test_assign)
            continue

        result = csp_backtrack(test_assign, new_domains, constraints, tree)
        if result is not None:
            record_step(tree, var, val, "ok", result)
            return result

    return None


def solve_csp_instance(difficulty="medium"):
    while True:
        inst = generate_csp_instance(difficulty=difficulty)
        vars_list = inst["vars"]
        domains = inst["domains"]
        constraints = inst["constraints"]
        partial = inst["partial"]

        tree = []
        initial_domains = {v: list(domains[v]) for v in domains}
        assign0 = dict(partial)
        record_step(tree, None, None, "start", assign0)

        sol = csp_backtrack(assign0, initial_domains, constraints, tree)
        if sol is not None:
            return inst, sol, tree


def svg_csp_tree(tree):
    nodes = []
    def build(node_idx, x, y, level, positions):
        node = tree[node_idx]
        positions[node_idx] = (x, y, node)
        children = [i for i in range(node_idx + 1, len(tree)) if tree[i]["assign"].items() > node["assign"].items()]
        max_width = 0
        if not children:
            return 1
        spacing_x = 140
        spacing_y = 80
        count = 0
        for i, child_idx in enumerate(children):
            child_x = x + (i - (len(children) - 1) / 2) * spacing_x
            child_y = y + spacing_y
            sub = build(child_idx, child_x, child_y, level + 1, positions)
            count += sub
            max_width = max(max_width, sub)
        return max(count, 1)

    positions = {}
    build(0, 400, 40, 0, positions)

    svg = []
    svg.append('<svg xmlns="http://www.w3.org/2000/svg" width="800" height="500">')
    svg.append('<style>text{font-family:Arial, sans-serif;font-size:12px;}</style>')

    for idx, (x, y, node) in positions.items():
        if idx == 0:
            continue
        parent_assign = node["assign"].copy()
        parent_assign.pop(node["var"], None)
        parent_idx = None
        for j in range(idx - 1, -1, -1):
            if tree[j]["assign"] == parent_assign:
                parent_idx = j
                break
        if parent_idx is None or parent_idx not in positions:
            continue
        px, py, _ = positions[parent_idx]
        svg.append(f'<line x1="{px}" y1="{py+18}" x2="{x}" y2="{y-18}" stroke="gray"/>')

    for idx, (x, y, node) in positions.items():
        status = node["status"]
        color = {
            "start": "black",
            "try": "black",
            "ok": "green",
            "fc_fail": "red",
            "solution": "blue",
        }.get(status, "black")

        if status == "solution":
            label = "SOLUȚIE"
        elif node["var"] is None:
            label = "Start"
        else:
            label = f"{node['var']} = {node['value']}"

        svg.append(f'<circle cx="{x}" cy="{y}" r="18" stroke="{color}" fill="white"/>')
        svg.append(f'<text x="{x}" y="{y+4}" text-anchor="middle" fill="{color}">{label}</text>')

    svg.append("</svg>")
    return "".join(svg)


def create_csp_question_data(difficulty="medium"):
    inst, solution, tree = solve_csp_instance(difficulty=difficulty)
    vars_list = inst["vars"]
    domains = inst["domains"]
    constraints = inst["constraints"]
    partial = inst["partial"]

    svg = svg_csp_tree(tree)

    constr_txt = "<ul>"
    for name, _ in constraints:
        constr_txt += f"<li>{name}</li>"
    constr_txt += "</ul>"

    domain_txt = "<ul>"
    for v in vars_list:
        dom_vals = ", ".join(str(x) for x in sorted(domains[v]))
        domain_txt += f"<li>D({v}) = {{{dom_vals}}}</li>"
    domain_txt += "</ul>"

    if partial:
        partial_str = ", ".join(f"{k}={v}" for k, v in partial.items())
    else:
        partial_str = "Nicio asignare (toate variabilele neasignate)"

    statement_html = (
        "<p>Considerăm un CSP cu trei variabile X, Y, Z.</p>"
        "<p>Domeniile variabilelor sunt:</p>"
        + domain_txt +
        "<p>Constrângerile sunt:</p>"
        + constr_txt +
        f"<p>Asignarea parțială este: <strong>{partial_str}</strong></p>"
        "<p><strong>Cerință:</strong> Care va fi asignarea completă dacă aplicăm algoritmul "
        "Backtracking cu euristica MRV și Forward Checking?</p>"
        "<p>Indicați valorile finale pentru X, Y și Z.</p>"
    )

    sol_str = ", ".join(f"{v} = {solution[v]}" for v in vars_list)
    solution_text = f"Asignația completă determinată de algoritm este: {sol_str}."

    lines = []
    lines.append(
        "Algoritmul pornește de la asignarea parțială și selectează de fiecare dată variabila "
        "cu cel mai mic domeniu rămas (MRV). Pentru fiecare valoare testată, Forward Checking "
        "elimină din domeniile celorlalte variabile valorile care ar încălca imediat o constrângere."
    )
    lines.append(
        "Astfel se evită explorarea unor ramuri care sigur nu pot duce la soluție. "
        "Arborele de căutare este construit din noduri de forma „X = valoare”, marcate cu:<br>"
        "• negru (încercare),<br>"
        "• verde (valoare acceptată în soluția finală),<br>"
        "• roșu (ramură tăiată / eșec la verificarea constrângerilor),<br>"
        "• albastru (nod final în care toate variabilele sunt asignate)."
    )
    lines.append(f"Soluția finală găsită este: {sol_str}.")
    explanation_html = "<br>".join(lines)
    constraint_names = [name for name, _ in constraints]
    return {
        "type": "csp",
        "vars": vars_list,
        "domains": domains,
        "constraints": constraint_names,
        "partial": partial,
        "solution_assignment": solution,
        "statement_html": statement_html,
        "solution_text": solution_text,
        "solution_explanation": explanation_html,
    }


# =============================================================================
# Natural Language Parser for CSP Problems
# =============================================================================

import re


def normalize_csp_text(text):
    """Normalizează textul: înlocuire diacritice și simboluri unicode."""
    # Păstrăm o copie cu litere mari pentru variabile
    original = text

    # Înlocuire simboluri unicode
    text = text.replace('≠', '!=')
    text = text.replace('≤', '<=')
    text = text.replace('≥', '>=')
    text = text.replace('–', '-')  # en-dash to hyphen
    text = text.replace('—', '-')  # em-dash to hyphen

    return text


def normalize_for_matching(text):
    """Normalizează textul pentru pattern matching (lowercase, fără diacritice)."""
    text = text.lower()
    replacements = {
        'ă': 'a', 'â': 'a', 'î': 'i', 'ș': 's', 'ț': 't',
        'Ă': 'a', 'Â': 'a', 'Î': 'i', 'Ș': 's', 'Ț': 't'
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text


def extract_variables(text):
    """Extrage lista de variabile (litere mari singulare) din text."""
    # Găsește toate literele mari care apar singure (nu în cuvinte)
    # Excludem cuvinte comune care încep cu majusculă
    excluded = {'D', 'V'}  # D() pentru domeniu, etc.

    variables = []
    # Pattern pentru litere mari singulare sau urmate de cifre
    for match in re.finditer(r'\b([A-Z])(?![a-z])', text):
        var = match.group(1)
        if var not in variables and var not in excluded:
            variables.append(var)

    return sorted(variables)


def extract_domains(text, variables):
    """Extrage domeniile pentru variabile din text."""
    domains = {}
    default_domain = None
    text_norm = normalize_for_matching(text)

    # Mai întâi căutăm domenii specifice per variabilă
    var_specific_domains = extract_domains_per_variable(text, variables)

    # Pattern 1: {1, 2, 3} - set notation pentru domeniu global
    set_match = re.search(r'\{([^}]+)\}', text)
    if set_match:
        # Verificăm că nu e un domeniu specific pentru o variabilă
        before_brace = text[:set_match.start()].strip()
        if not re.search(r'[A-Z]\s*$', before_brace):  # Nu e "X {1,2,3}"
            values = re.findall(r'-?\d+', set_match.group(1))
            if values:
                default_domain = [int(v) for v in values]

    # Pattern 2: 1-5 sau 1 până la 5 - range global
    if default_domain is None:
        range_patterns = [
            r'domeniu\w*\s+(?:comun\s+)?(?:este\s+|e\s+)?(\d+)\s*[-–]\s*(\d+)',
            r'(?:toate\s+)?variabilele\s+(?:au|iau)\s+(?:domeniu\w*\s+)?(\d+)\s*[-–]\s*(\d+)',
            r'domeniu\w*\s*[:\s]+(\d+)\s*[-–]\s*(\d+)',
            r'valori\w*\s+(\d+)\s*[-–]\s*(\d+)',  # "cu valori 1-5"
            r'(\d+)\s+pana\s+la\s+(\d+)',
            r'de\s+la\s+(\d+)\s+la\s+(\d+)',
        ]
        for pattern in range_patterns:
            range_match = re.search(pattern, text_norm)
            if range_match:
                start, end = int(range_match.group(1)), int(range_match.group(2))
                default_domain = list(range(start, end + 1))
                break

    # Pattern 3: valorile 1, 2, 3 sau domeniul 1, 2, 3
    if default_domain is None:
        list_match = re.search(r'(?:valori\w*|domeniu\w*|din)\s*[:\s]*(\d+(?:\s*,\s*\d+)+)', text_norm)
        if list_match:
            values = re.findall(r'-?\d+', list_match.group(1))
            if values:
                default_domain = [int(v) for v in values]

    # Pattern 4: domeniu implicit din context (ex: "valorile 1, 2, 3, 4, 5")
    if default_domain is None:
        vals_match = re.search(r'valori\w*\s+(\d+(?:\s*,\s*\d+)*(?:\s+(?:si|sau|și|or)\s+\d+)?)', text_norm)
        if vals_match:
            values = re.findall(r'\d+', vals_match.group(1))
            if values:
                default_domain = [int(v) for v in values]

    # Pattern 5: "pot fi 1, 2, 3 sau 4" sau "pot lua 1, 2, 3"
    if default_domain is None:
        pot_fi_match = re.search(r'(?:pot|poate)\s+(?:fi|lua|avea)\s+(\d+(?:\s*,\s*\d+)*(?:\s+(?:si|sau|și|or)\s+\d+)?)', text_norm)
        if pot_fi_match:
            values = re.findall(r'\d+', pot_fi_match.group(1))
            if values:
                default_domain = [int(v) for v in values]

    # Aplică domeniile: prioritate pentru domenii specifice per variabilă
    for var in variables:
        if var in var_specific_domains:
            domains[var] = var_specific_domains[var]
        elif default_domain:
            domains[var] = list(default_domain)
        else:
            # Domeniu implicit dacă nu s-a găsit nimic
            domains[var] = [1, 2, 3]

    return domains


def extract_domains_per_variable(text, variables):
    """Extrage domenii specifice pentru fiecare variabilă."""
    domains = {}
    text_norm = normalize_for_matching(text)
    text_upper = text  # Păstrăm și versiunea cu majuscule pentru variabile

    for var in variables:
        var_lower = var.lower()

        # Pattern 1: "X are domeniul {1, 2, 3}" sau "X în {1, 2, 3}"
        pattern1 = rf'{var}\s+(?:are\s+)?(?:domeniul|in|din)\s*[:\s]*\{{([^}}]+)\}}'
        match = re.search(pattern1, text_upper, re.IGNORECASE)
        if match:
            values = re.findall(r'-?\d+', match.group(1))
            if values:
                domains[var] = [int(v) for v in values]
                continue

        # Pattern 2: "X: 1-5" sau "X = 1-5"
        pattern2 = rf'{var}\s*[:\s=]+\s*(\d+)\s*[-–]\s*(\d+)'
        match = re.search(pattern2, text_upper, re.IGNORECASE)
        if match:
            start, end = int(match.group(1)), int(match.group(2))
            domains[var] = list(range(start, end + 1))
            continue

        # Pattern 3: "domeniul lui X este 1, 2, 3" sau "domeniul lui X e {1,2,3}"
        pattern3 = rf'domeniu\w*\s+(?:lui\s+|pentru\s+)?{var_lower}\s+(?:este|e|=)\s*[:\s]*(?:\{{)?([^}},]+(?:,\s*\d+)*)(?:\}})?'
        match = re.search(pattern3, text_norm)
        if match:
            values = re.findall(r'-?\d+', match.group(1))
            if values:
                domains[var] = [int(v) for v in values]
                continue

        # Pattern 4: "X poate fi 1, 2 sau 3" sau "X poate lua valorile 1, 2, 3"
        pattern4 = rf'{var_lower}\s+(?:poate\s+(?:fi|lua|avea)|ia\s+valori\w*)\s+(\d+(?:\s*,\s*\d+)*(?:\s+(?:sau|si|și|or)\s+\d+)?)'
        match = re.search(pattern4, text_norm)
        if match:
            values = re.findall(r'\d+', match.group(1))
            if values:
                domains[var] = [int(v) for v in values]
                continue

        # Pattern 5: "D(X) = {1, 2, 3}" sau "D_X = {1, 2, 3}"
        pattern5 = rf'D\s*[\(_]\s*{var}\s*[\)_]?\s*=\s*\{{([^}}]+)\}}'
        match = re.search(pattern5, text_upper)
        if match:
            values = re.findall(r'-?\d+', match.group(1))
            if values:
                domains[var] = [int(v) for v in values]
                continue

        # Pattern 6: "X din {1, 2, 3}" sau "X din multimea {1,2,3}"
        pattern6 = rf'{var}\s+din\s+(?:multimea\s+)?\{{([^}}]+)\}}'
        match = re.search(pattern6, text_upper, re.IGNORECASE)
        if match:
            values = re.findall(r'-?\d+', match.group(1))
            if values:
                domains[var] = [int(v) for v in values]
                continue

    return domains


def extract_constraints(text, variables):
    """Extrage constrângerile din text."""
    constraints = []
    text_norm = normalize_for_matching(text)
    seen_constraints = set()  # Pentru a evita duplicate

    # 1. Verifică AllDiff
    alldiff_patterns = [
        r'(?:toate|toti|all)\s*(?:diferite|diferiti|different|diff)',
        r'alldiff',
        r'toate\s+variabilele\s+(?:sa\s+fie\s+)?diferite',
        r'fiecare\s+variabil[aă]\s+(?:are|ia|sa\s+aiba)\s+(?:o\s+)?valoare\s+(?:diferita|unica|distincta)',
        r'valori\s+(?:distincte|unice|diferite)',
        r'nu\s+(?:pot|trebuie\s+sa)\s+(?:exista|fie)\s+(?:doua|2)\s+variabile\s+(?:cu\s+)?aceeasi\s+valoare',
    ]
    for pattern in alldiff_patterns:
        if re.search(pattern, text_norm):
            constraint_key = ('alldiff', tuple(variables))
            if constraint_key not in seen_constraints:
                constraints.append({
                    'type': 'alldiff',
                    'vars': list(variables),
                    'text': f'AllDiff({", ".join(variables)})'
                })
                seen_constraints.add(constraint_key)
            break

    # 2. Constrângeri binare simple cu simboluri: X != Y, X < Y, etc.
    binary_symbol_patterns = [
        (r'([A-Z])\s*!=\s*([A-Z])', '!='),
        (r'([A-Z])\s*<>\s*([A-Z])', '!='),
        (r'([A-Z])\s*<\s*([A-Z])(?!=)', '<'),
        (r'([A-Z])\s*>\s*([A-Z])(?!=)', '>'),
        (r'([A-Z])\s*<=\s*([A-Z])', '<='),
        (r'([A-Z])\s*>=\s*([A-Z])', '>='),
        (r'([A-Z])\s*==\s*([A-Z])', '=='),
        (r'([A-Z])\s*=\s*([A-Z])(?![=])', '=='),  # X = Y (nu X == Y)
    ]

    for pattern, relation in binary_symbol_patterns:
        for match in re.finditer(pattern, text):
            var1, var2 = match.group(1), match.group(2)
            if var1 in variables and var2 in variables and var1 != var2:
                constraint_key = ('binary', var1, var2, relation)
                if constraint_key not in seen_constraints:
                    constraints.append({
                        'type': 'binary',
                        'vars': [var1, var2],
                        'relation': relation,
                        'text': f'{var1} {relation} {var2}'
                    })
                    seen_constraints.add(constraint_key)

    # 3. Constrângeri în limbaj natural - EXTINS
    natural_patterns = [
        # != (diferit) - multe variante
        (r'([A-Z])\s+(?:sa\s+fie\s+)?(?:diferit[aă]?|distinct[aă]?)\s+(?:de|fata\s+de|fat[aă]\s+de)\s+([A-Z])', '!='),
        (r'([A-Z])\s+(?:nu\s+e(?:ste)?|sa\s+nu\s+fie|nu\s+trebuie\s+sa\s+fie)\s+egal[aă]?\s+(?:cu\s+)?([A-Z])', '!='),
        (r'([A-Z])\s+trebuie\s+sa\s+(?:fie\s+)?diferit[aă]?\s+(?:de|fata\s+de)\s+([A-Z])', '!='),
        (r'([A-Z])\s+difer[aă]\s+de\s+([A-Z])', '!='),
        (r'([A-Z])\s+(?:si|și)\s+([A-Z])\s+(?:sa\s+fie\s+|sunt\s+)?diferit[ei]', '!='),
        (r'([A-Z])\s+(?:si|și)\s+([A-Z])\s+(?:nu\s+pot\s+fi|nu\s+sunt)\s+egal[ei]', '!='),
        (r'([A-Z])\s+nu\s+(?:poate\s+fi|e|este)\s+(?:la\s+fel\s+)?(?:ca\s+)?([A-Z])', '!='),
        (r'intre\s+([A-Z])\s+(?:si|și)\s+([A-Z])\s+(?:sa\s+fie\s+|e\s+|este\s+)?diferent[aă]', '!='),

        # < (mai mic) - multe variante
        (r'([A-Z])\s+(?:sa\s+fie\s+)?(?:mai\s+mic[aă]?|minor)\s+(?:decat|decât|decit|ca)\s+([A-Z])', '<'),
        (r'([A-Z])\s+(?:e(?:ste)?|trebuie\s+sa\s+fie)\s+(?:mai\s+mic[aă]?|minor)\s+(?:decat|decât|decit|ca)\s+([A-Z])', '<'),
        (r'([A-Z])\s+strict\s+mai\s+mic[aă]?\s+(?:decat|decât|ca)\s+([A-Z])', '<'),
        (r'([A-Z])\s+(?:sa\s+fie\s+)?sub\s+([A-Z])', '<'),
        (r'([A-Z])\s+(?:sa\s+fie\s+)?inferior\s+(?:lui\s+)?([A-Z])', '<'),
        (r'([A-Z])\s+(?:sa\s+fie\s+)?(?:mai\s+)?jos\s+(?:de|decât|decat|ca)\s+([A-Z])', '<'),
        (r'([A-Z])\s+sub\s+valoarea\s+(?:lui\s+)?([A-Z])', '<'),

        # > (mai mare) - multe variante
        (r'([A-Z])\s+(?:sa\s+fie\s+)?(?:mai\s+mare|major)\s+(?:decat|decât|decit|ca)\s+([A-Z])', '>'),
        (r'([A-Z])\s+(?:e(?:ste)?|trebuie\s+sa\s+fie)\s+(?:mai\s+mare|major)\s+(?:decat|decât|decit|ca)\s+([A-Z])', '>'),
        (r'([A-Z])\s+strict\s+mai\s+mare\s+(?:decat|decât|ca)\s+([A-Z])', '>'),
        (r'([A-Z])\s+(?:sa\s+fie\s+)?peste\s+([A-Z])', '>'),
        (r'([A-Z])\s+(?:sa\s+fie\s+)?superior\s+(?:lui\s+)?([A-Z])', '>'),
        (r'([A-Z])\s+(?:sa\s+fie\s+)?(?:mai\s+)?sus\s+(?:de|decât|decat|ca)\s+([A-Z])', '>'),
        (r'([A-Z])\s+(?:sa\s+fie\s+)?deasupra\s+(?:lui\s+|valorii\s+)?([A-Z])', '>'),
        (r'([A-Z])\s+depaseste\s+(?:pe\s+)?([A-Z])', '>'),

        # <= (mai mic sau egal) - multe variante
        (r'([A-Z])\s+(?:sa\s+fie\s+)?mai\s+mic[aă]?\s+sau\s+egal[aă]?\s+(?:cu\s+)?([A-Z])', '<='),
        (r'([A-Z])\s+(?:sa\s+fie\s+)?cel\s+mult\s+(?:cat|cât|egal\s+cu\s+)?([A-Z])', '<='),
        (r'([A-Z])\s+(?:sa\s+fie\s+)?maxim\s+([A-Z])', '<='),
        (r'([A-Z])\s+nu\s+depaseste\s+(?:pe\s+)?([A-Z])', '<='),
        (r'([A-Z])\s+(?:nu\s+e|nu\s+este)\s+mai\s+mare\s+(?:decat|decât|ca)\s+([A-Z])', '<='),
        (r'([A-Z])\s+(?:sa\s+nu\s+fie\s+)?(?:sa\s+nu\s+depaseasca|nu\s+poate\s+depasi)\s+([A-Z])', '<='),

        # >= (mai mare sau egal) - multe variante
        (r'([A-Z])\s+(?:sa\s+fie\s+)?mai\s+mare\s+sau\s+egal[aă]?\s+(?:cu\s+)?([A-Z])', '>='),
        (r'([A-Z])\s+(?:sa\s+fie\s+)?cel\s+putin\s+(?:cat|cât|egal\s+cu\s+)?([A-Z])', '>='),
        (r'([A-Z])\s+(?:sa\s+fie\s+)?minim\s+([A-Z])', '>='),
        (r'([A-Z])\s+(?:nu\s+e|nu\s+este)\s+sub\s+([A-Z])', '>='),
        (r'([A-Z])\s+(?:nu\s+e|nu\s+este)\s+mai\s+mic[aă]?\s+(?:decat|decât|ca)\s+([A-Z])', '>='),

        # == (egal cu) - multe variante
        (r'([A-Z])\s+(?:sa\s+fie\s+)?egal[aă]?\s+cu\s+([A-Z])', '=='),
        (r'([A-Z])\s+(?:e(?:ste)?|trebuie\s+sa\s+fie)\s+(?:la\s+fel\s+ca|identic[aă]?\s+cu)\s+([A-Z])', '=='),
        (r'([A-Z])\s+(?:si|și)\s+([A-Z])\s+(?:sa\s+fie\s+|sunt\s+)?egal[ei]', '=='),
        (r'([A-Z])\s+(?:are|ia)\s+aceeasi\s+valoare\s+(?:ca\s+(?:si\s+)?)?([A-Z])', '=='),
    ]

    for pattern, relation in natural_patterns:
        for match in re.finditer(pattern, text_norm, re.IGNORECASE):
            var1, var2 = match.group(1).upper(), match.group(2).upper()
            if var1 in variables and var2 in variables and var1 != var2:
                constraint_key = ('binary', var1, var2, relation)
                if constraint_key not in seen_constraints:
                    constraints.append({
                        'type': 'binary',
                        'vars': [var1, var2],
                        'relation': relation,
                        'text': f'{var1} {relation} {var2}'
                    })
                    seen_constraints.add(constraint_key)

    # 4. Constrângeri aritmetice: X + Y = 6, X * 2 <= Y
    arith_constraints = parse_arithmetic_constraints(text, variables)
    for c in arith_constraints:
        constraint_key = ('arithmetic', c['text'])
        if constraint_key not in seen_constraints:
            constraints.append(c)
            seen_constraints.add(constraint_key)

    # 5. Constrângeri aritmetice în limbaj natural
    natural_arith = parse_natural_arithmetic_constraints(text_norm, variables)
    for c in natural_arith:
        constraint_key = ('arithmetic', c['text'])
        if constraint_key not in seen_constraints:
            constraints.append(c)
            seen_constraints.add(constraint_key)

    return constraints


def parse_arithmetic_constraints(text, variables):
    """Parsează constrângeri aritmetice din text."""
    constraints = []

    # Pattern: VAR OP VAR/NUM REL VAR/NUM
    # Ex: X + Y = 6, X * 2 <= Y, X - Y > 0
    # Atenție: trebuie să excludem constrângerile binare simple (X < Y fără operații)
    pattern = r'([A-Z])\s*([+\-*/])\s*([A-Z]|\d+)\s*([=<>!]+)\s*([A-Z]|\d+)'

    for match in re.finditer(pattern, text):
        var1 = match.group(1)
        op = match.group(2)
        operand2_str = match.group(3)
        relation = match.group(4)
        result_str = match.group(5)

        # Verifică că var1 e o variabilă validă
        if var1 not in variables:
            continue

        # Procesează operand2
        if operand2_str.isalpha():
            operand2 = operand2_str.upper()
            if operand2 not in variables:
                continue
        else:
            operand2 = int(operand2_str)

        # Normalizează relația
        if relation == '=':
            relation = '=='

        # Procesează rezultat
        if result_str.isalpha():
            result = result_str.upper()
            if result not in variables:
                continue
        else:
            result = int(result_str)

        constraints.append({
            'type': 'arithmetic',
            'var1': var1,
            'op': op,
            'operand2': operand2,
            'relation': relation,
            'result': result,
            'text': f'{var1} {op} {operand2} {relation} {result}'
        })

    return constraints


def parse_natural_arithmetic_constraints(text_norm, variables):
    """Parsează constrângeri aritmetice exprimate în limbaj natural."""
    constraints = []

    # Pattern-uri pentru suma
    sum_patterns = [
        # "suma lui X și Y este 10" sau "suma X + Y = 10"
        (r'suma\s+(?:lui\s+)?([a-z])\s+(?:si|și|plus|\+)\s+([a-z])\s+(?:este|e|=|egal[aă]?\s+cu)\s+(\d+)', '+', '=='),
        # "X plus Y egal cu 10" sau "X + Y e 10"
        (r'([a-z])\s+plus\s+([a-z])\s+(?:egal[aă]?\s+cu|este|e|=)\s+(\d+)', '+', '=='),
        # "suma lor este 10" (necesită context) - skip pentru simplitate
    ]

    # Pattern-uri pentru diferență
    diff_patterns = [
        # "diferența X minus Y e pozitivă" -> X - Y > 0
        (r'diferent[aă]\s+(?:lui\s+|dintre\s+)?([a-z])\s+(?:minus|\-)\s+([a-z])\s+(?:e\s+|este\s+)?pozitiv[aă]', '-', '>', 0),
        # "diferența X și Y este 5"
        (r'diferent[aă]\s+(?:lui\s+|dintre\s+)?([a-z])\s+(?:si|și)\s+([a-z])\s+(?:este|e|=)\s+(\d+)', '-', '=='),
        # "X minus Y egal cu 3"
        (r'([a-z])\s+minus\s+([a-z])\s+(?:egal[aă]?\s+cu|este|e|=)\s+(\d+)', '-', '=='),
    ]

    # Pattern-uri pentru produs
    prod_patterns = [
        # "produsul lui X și Y este 12"
        (r'produsul\s+(?:lui\s+)?([a-z])\s+(?:si|și|ori|\*|cu)\s+([a-z])\s+(?:este|e|=|egal[aă]?\s+cu)\s+(\d+)', '*', '=='),
        # "X ori Y egal cu 12"
        (r'([a-z])\s+(?:ori|inmultit\s+cu|\*)\s+([a-z])\s+(?:egal[aă]?\s+cu|este|e|=)\s+(\d+)', '*', '=='),
        # "produsul lor e mai mic ca 20" -> X * Y < 20 (necesită context)
    ]

    # Pattern-uri cu multiplicator
    mult_patterns = [
        # "de două ori X mai mic decât Y" -> 2 * X < Y
        (r'de\s+(\d+|doua|trei|patru|cinci)\s+ori\s+([a-z])\s+(?:mai\s+mic[aă]?\s+(?:decat|decât|ca)|sub)\s+([a-z])', '*', '<'),
        # "dublul lui X mai mare decât Y" -> 2 * X > Y
        (r'dublul\s+(?:lui\s+)?([a-z])\s+(?:mai\s+mare\s+(?:decat|decât|ca)|peste)\s+([a-z])', '*', '>', 2),
        # "triplul lui X egal cu Y" -> 3 * X == Y
        (r'triplul\s+(?:lui\s+)?([a-z])\s+(?:egal[aă]?\s+cu|este|e|=)\s+([a-z])', '*', '==', 3),
    ]

    # Procesează suma
    for pattern, op, rel in sum_patterns:
        for match in re.finditer(pattern, text_norm):
            var1 = match.group(1).upper()
            var2 = match.group(2).upper()
            result = int(match.group(3))
            if var1 in variables and var2 in variables:
                constraints.append({
                    'type': 'arithmetic',
                    'var1': var1,
                    'op': op,
                    'operand2': var2,
                    'relation': rel,
                    'result': result,
                    'text': f'{var1} {op} {var2} {rel} {result}'
                })

    # Procesează diferență
    for item in diff_patterns:
        if len(item) == 4:
            pattern, op, rel, const_result = item
            for match in re.finditer(pattern, text_norm):
                var1 = match.group(1).upper()
                var2 = match.group(2).upper()
                if var1 in variables and var2 in variables:
                    constraints.append({
                        'type': 'arithmetic',
                        'var1': var1,
                        'op': op,
                        'operand2': var2,
                        'relation': rel,
                        'result': const_result,
                        'text': f'{var1} {op} {var2} {rel} {const_result}'
                    })
        else:
            pattern, op, rel = item
            for match in re.finditer(pattern, text_norm):
                var1 = match.group(1).upper()
                var2 = match.group(2).upper()
                result = int(match.group(3))
                if var1 in variables and var2 in variables:
                    constraints.append({
                        'type': 'arithmetic',
                        'var1': var1,
                        'op': op,
                        'operand2': var2,
                        'relation': rel,
                        'result': result,
                        'text': f'{var1} {op} {var2} {rel} {result}'
                    })

    # Procesează produs
    for pattern, op, rel in prod_patterns:
        for match in re.finditer(pattern, text_norm):
            var1 = match.group(1).upper()
            var2 = match.group(2).upper()
            result = int(match.group(3))
            if var1 in variables and var2 in variables:
                constraints.append({
                    'type': 'arithmetic',
                    'var1': var1,
                    'op': op,
                    'operand2': var2,
                    'relation': rel,
                    'result': result,
                    'text': f'{var1} {op} {var2} {rel} {result}'
                })

    # Procesează multiplicatori
    for item in mult_patterns:
        if len(item) == 4:
            # Pattern cu multiplicator constant: (pattern, op, rel, const_mult)
            pattern, op, rel, const_mult = item
            for match in re.finditer(pattern, text_norm):
                var1 = match.group(1).upper()
                var2 = match.group(2).upper()
                if var1 in variables and var2 in variables:
                    constraints.append({
                        'type': 'arithmetic',
                        'var1': var1,
                        'op': op,
                        'operand2': const_mult,
                        'relation': rel,
                        'result': var2,
                        'text': f'{var1} {op} {const_mult} {rel} {var2}'
                    })
        elif len(item) == 3:
            # Pattern cu multiplicator din regex: (pattern, op, rel)
            pattern, op, rel = item
            for match in re.finditer(pattern, text_norm):
                mult_str = match.group(1)
                # Convertește cuvinte la numere
                mult_map = {'doua': 2, 'trei': 3, 'patru': 4, 'cinci': 5}
                mult = mult_map.get(mult_str, int(mult_str) if mult_str.isdigit() else 2)
                var1 = match.group(2).upper()
                var2 = match.group(3).upper()
                if var1 in variables and var2 in variables:
                    constraints.append({
                        'type': 'arithmetic',
                        'var1': var1,
                        'op': op,
                        'operand2': mult,
                        'relation': rel,
                        'result': var2,
                        'text': f'{var1} {op} {mult} {rel} {var2}'
                    })

    return constraints


def validate_parsed_csp(variables, domains, constraints):
    """Validează că CSP-ul parsat e complet și corect."""
    errors = []
    warnings = []

    if not variables:
        errors.append("Nu am găsit variabile. Folosește litere mari (X, Y, Z) pentru variabile.")

    if not domains or not any(domains.values()):
        errors.append("Nu am găsit domeniul. Specifică valorile: {1, 2, 3} sau 1-5.")

    if not constraints:
        warnings.append("Nu am găsit constrângeri. Poți adăuga manual sau specifică: X != Y, X < Y, etc.")

    # Verifică că variabilele din constrângeri sunt definite
    for c in constraints:
        if c['type'] == 'binary' or c['type'] == 'alldiff':
            for v in c['vars']:
                if v not in variables:
                    errors.append(f"Variabila '{v}' din constrângere nu a fost găsită în lista de variabile.")
        elif c['type'] == 'arithmetic':
            if c['var1'] not in variables:
                errors.append(f"Variabila '{c['var1']}' din expresie nu a fost găsită.")
            if isinstance(c['operand2'], str) and c['operand2'] not in variables:
                errors.append(f"Variabila '{c['operand2']}' din expresie nu a fost găsită.")
            if isinstance(c['result'], str) and c['result'] not in variables:
                errors.append(f"Variabila '{c['result']}' din expresie nu a fost găsită.")

    return errors, warnings


def parse_csp_text(text):
    """
    Funcția principală de parsing.
    Returnează dict cu: variables, domains, constraints, errors, warnings
    """
    # Normalizează textul
    text = normalize_csp_text(text)

    # Extrage componentele
    variables = extract_variables(text)
    domains = extract_domains(text, variables)
    constraints = extract_constraints(text, variables)

    # Validează
    errors, warnings = validate_parsed_csp(variables, domains, constraints)

    return {
        'variables': variables,
        'domains': domains,
        'constraints': constraints,
        'errors': errors,
        'warnings': warnings
    }
