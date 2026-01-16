
import random
from collections import deque

# =============================================================================
# THEMES - Different stories for variety
# =============================================================================

THEMES = {
    "map_coloring": {
        "icon": "🗺️",
        "names": [
            "Colorarea hărții",
            "Map Coloring Challenge",
            "Cartograful",
            "Regiunile colorate",
            "Atlas colorat",
            "Harta împărțită"
        ],
        "stories": [
            "Colorează harta cu {num_colors} culori astfel încât regiunile vecine să fie diferite. Aplică AC-3!",
            "Un cartograf trebuie să coloreze {num_vars} regiuni cu doar {num_colors} culori. Vecinii nu pot avea aceeași culoare!",
            "Provocare geografică: {num_vars} țări, {num_colors} culori disponibile. Găsește domeniile consistente!",
            "Harta veche are {num_vars} teritorii. Cu {num_colors} pigmenți disponibili, cum le colorăm fără conflicte?",
            "Atlasul regal cere ca regiunile vecine să difere. Ai {num_colors} culori pentru {num_vars} zone.",
            "Competiție de cartografie: colorează cele {num_vars} regiuni respectând vecinătățile!"
        ],
        "variables": ["România", "Ungaria", "Serbia", "Bulgaria", "Ucraina", "Moldova", "Polonia", "Slovacia", "Croația", "Slovenia", "Austria", "Cehia"],
        "domains": ["Roșu", "Albastru", "Verde", "Galben", "Violet", "Portocaliu"]
    },
    "scheduling": {
        "icon": "📅",
        "names": [
            "Programarea cursurilor",
            "Orarul perfect",
            "Schedule Master",
            "Planificatorul",
            "Agenda optimă",
            "Time Slots"
        ],
        "stories": [
            "Programează {num_vars} cursuri în {num_colors} intervale orare. Profesorii nu pot fi în două locuri simultan!",
            "Facultatea are {num_vars} examene și doar {num_colors} săli. Evită suprapunerile!",
            "Creează orarul pentru {num_vars} materii cu {num_colors} sloturi disponibile. Constrângerile sunt stricte!",
            "Directorul cere un orar valid: {num_vars} activități, {num_colors} ore, fără conflicte!",
            "Planifică {num_vars} întâlniri în {num_colors} intervale. Unii participanți sunt la mai multe!",
            "Optimizează programul: {num_vars} evenimente, {num_colors} timpi posibili, zero suprapuneri!"
        ],
        "variables": ["Matematică", "Fizică", "Chimie", "Informatică", "Engleză", "Istorie", "Geografie", "Biologie", "Filosofie", "Economie", "Muzică", "Sport"],
        "domains": ["Luni 8:00", "Luni 10:00", "Marți 8:00", "Marți 10:00", "Miercuri 8:00", "Miercuri 10:00"]
    },
    "sudoku": {
        "icon": "🔢",
        "names": [
            "Mini-Sudoku",
            "Puzzle numeric",
            "Number Place",
            "Grila magică",
            "Cifre și logică",
            "Sudoku Challenge"
        ],
        "stories": [
            "Completează grila cu cifrele 1-{num_colors}. Fiecare rând și coloană trebuie să fie unică!",
            "Puzzle de logică: {num_vars} celule, {num_colors} cifre posibile. Aplică consistența arcelor!",
            "Grila numerică așteaptă: plasează {num_colors} cifre în {num_vars} poziții respectând regulile.",
            "Provocare Sudoku simplificată: {num_vars} variabile, domenii {num_colors}. Reduce și rezolvă!",
            "Maestrul numerelor: completează grila cu {num_colors} simboluri unice per linie/coloană.",
            "Mini-puzzle: {num_vars} căsuțe, {num_colors} opțiuni fiecare. Logica e cheia!"
        ],
        "variables": ["X₁₁", "X₁₂", "X₂₁", "X₂₂", "X₁₃", "X₂₃", "X₃₁", "X₃₂", "X₃₃", "X₁₄", "X₂₄", "X₃₄"],
        "domains": ["1", "2", "3", "4", "5", "6"]
    },
    "seating": {
        "icon": "🪑",
        "names": [
            "Aranjarea mesei",
            "Petrecerea perfectă",
            "Seat Planner",
            "Cina diplomatică",
            "Nunta aranjată",
            "Invitații"
        ],
        "stories": [
            "Aranjează {num_vars} invitați la masă. Unii nu se suportă, alții vor să stea împreună!",
            "Cina de gală: {num_vars} persoane, {num_colors} locuri. Respectă preferințele și antipatiile!",
            "Nunta vine! Așază {num_vars} invitați pe {num_colors} scaune fără conflicte familiale.",
            "Diplomație la masă: {num_vars} ambasadori, {num_colors} poziții. Vecinătățile contează!",
            "Party planner: {num_vars} oaspeți, {num_colors} locuri. Cine lângă cine?",
            "Reuniunea de clasă: {num_vars} colegi, {num_colors} scaune. Evită certurile vechi!"
        ],
        "variables": ["Maria", "Ion", "Ana", "Mihai", "Elena", "Dan", "Ioana", "Andrei", "Carmen", "Vlad", "Sofia", "Alex"],
        "domains": ["Loc 1", "Loc 2", "Loc 3", "Loc 4", "Loc 5", "Loc 6"]
    },
    "resources": {
        "icon": "🔧",
        "names": [
            "Alocarea resurselor",
            "Resource Manager",
            "Distribuția taskurilor",
            "Load Balancer",
            "Repartizare optimă",
            "Task Assignment"
        ],
        "stories": [
            "Distribuie {num_vars} taskuri pe {num_colors} servere. Unele taskuri nu pot rula împreună!",
            "Manager de resurse: {num_vars} procese, {num_colors} nuclee CPU. Evită conflictele de memorie!",
            "Cloud computing: alocă {num_vars} joburi la {num_colors} mașini virtuale respectând constrângerile.",
            "Fabrica inteligentă: {num_vars} operații, {num_colors} roboți. Coordonează fără coliziuni!",
            "Data center: {num_vars} aplicații, {num_colors} noduri. Dependențele trebuie respectate!",
            "Orchestrator: {num_vars} containere, {num_colors} poduri. Asigură izolarea!"
        ],
        "variables": ["Task_A", "Task_B", "Task_C", "Task_D", "Task_E", "Task_F", "Job_1", "Job_2", "Job_3", "Job_4", "Proc_X", "Proc_Y"],
        "domains": ["Server α", "Server β", "Server γ", "Server δ", "Node 1", "Node 2"]
    },
    "frequency": {
        "icon": "📡",
        "names": [
            "Alocarea frecvențelor",
            "Radio Spectrum",
            "Channel Assignment",
            "Turnurile GSM",
            "Bandwidth Manager",
            "Wireless Planner"
        ],
        "stories": [
            "Alocă frecvențe pentru {num_vars} turnuri radio. Turnurile apropiate nu pot folosi aceeași frecvență!",
            "Rețeaua mobilă are {num_vars} antene și {num_colors} canale disponibile. Evită interferențele!",
            "Planifică spectrul: {num_vars} emițătoare, {num_colors} frecvențe. Vecinii interferează!",
            "Inginerie telecom: {num_vars} celule GSM, {num_colors} benzi. Optimizează acoperirea!",
            "WiFi enterprise: {num_vars} access pointuri, {num_colors} canale. Fără suprapuneri!",
            "Licențiere spectrum: {num_vars} operatori în zone adiacente, {num_colors} frecvențe licențiate."
        ],
        "variables": ["Turn_Nord", "Turn_Sud", "Turn_Est", "Turn_Vest", "Turn_Centru", "Antenă_A", "Antenă_B", "Antenă_C", "Antenă_D", "Cell_1", "Cell_2", "Cell_3"],
        "domains": ["900 MHz", "1800 MHz", "2100 MHz", "2600 MHz", "700 MHz", "3500 MHz"]
    },
    "puzzle": {
        "icon": "🧩",
        "names": [
            "Puzzle logic",
            "Einstein's Riddle",
            "Ghicitoarea",
            "Logica pură",
            "Brain Teaser",
            "Misterul variabilelor"
        ],
        "stories": [
            "Rezolvă puzzle-ul logic cu {num_vars} variabile și {num_colors} valori posibile. Constrângerile sunt date!",
            "Einstein ar fi mândru: {num_vars} necunoscute, {num_colors} opțiuni, reguli stricte!",
            "Detectivul logic: {num_vars} indicii sub formă de variabile, {num_colors} suspecți. Cine e vinovat?",
            "Misterul matematic: {num_vars} simboluri, {num_colors} valori. Descifrează codul!",
            "Provocare IQ: {num_vars} variabile interconectate, {num_colors} domenii. Găsește consistența!",
            "Jocul deducției: din {num_vars} necunoscute cu {num_colors} posibilități, elimină imposibilul!"
        ],
        "variables": ["X", "Y", "Z", "W", "V", "U", "P", "Q", "R", "S", "T", "M"],
        "domains": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
    }
}

# =============================================================================
# CONSTRAINT TYPES
# =============================================================================

CONSTRAINT_TYPES = {
    "neq": {
        "symbol": "≠",
        "name": "diferit de",
        "templates": [
            "{v1} ≠ {v2}",
            "{v1} trebuie să fie diferit de {v2}",
            "{v1} și {v2} nu pot avea aceeași valoare"
        ],
        "check": lambda x, y, c=None: x != y
    },
    "lt": {
        "symbol": "<",
        "name": "mai mic decât",
        "templates": [
            "{v1} < {v2}",
            "{v1} trebuie să fie strict mai mic decât {v2}",
            "valoarea lui {v1} e sub valoarea lui {v2}"
        ],
        "check": lambda x, y, c=None: x < y
    },
    "gt": {
        "symbol": ">",
        "name": "mai mare decât",
        "templates": [
            "{v1} > {v2}",
            "{v1} trebuie să fie strict mai mare decât {v2}",
            "valoarea lui {v1} depășește valoarea lui {v2}"
        ],
        "check": lambda x, y, c=None: x > y
    },
    "leq": {
        "symbol": "≤",
        "name": "cel mult",
        "templates": [
            "{v1} ≤ {v2}",
            "{v1} trebuie să fie cel mult egal cu {v2}",
            "valoarea lui {v1} nu depășește {v2}"
        ],
        "check": lambda x, y, c=None: x <= y
    },
    "geq": {
        "symbol": "≥",
        "name": "cel puțin",
        "templates": [
            "{v1} ≥ {v2}",
            "{v1} trebuie să fie cel puțin egal cu {v2}",
            "valoarea lui {v1} e minim cât {v2}"
        ],
        "check": lambda x, y, c=None: x >= y
    },
    "sum_eq": {
        "symbol": "+",
        "name": "suma egală cu",
        "templates": [
            "{v1} + {v2} = {const}",
            "suma {v1} și {v2} trebuie să fie {const}",
            "{v1} plus {v2} dă exact {const}"
        ],
        "check": lambda x, y, c: x + y == c
    },
    "diff_eq": {
        "symbol": "−",
        "name": "diferența egală cu",
        "templates": [
            "|{v1} − {v2}| = {const}",
            "diferența dintre {v1} și {v2} trebuie să fie {const}",
            "{v1} minus {v2} dă {const}"
        ],
        "check": lambda x, y, c: abs(x - y) == c
    },
    "sum_neq": {
        "symbol": "+≠",
        "name": "suma diferită de",
        "templates": [
            "{v1} + {v2} ≠ {const}",
            "suma {v1} și {v2} NU trebuie să fie {const}",
            "{v1} plus {v2} nu poate da {const}"
        ],
        "check": lambda x, y, c: x + y != c
    }
}

# =============================================================================
# PARAMETERS WITH MAXIMUM VARIATION
# =============================================================================

NUM_VARIABLES_RANGE = (2, 5)
DOMAIN_SIZE_RANGE = (3, 6)
NUM_CONSTRAINTS_RANGE = (2, 5)

VARIABLE_NAMING_STYLES = [
    "letters_upper",
    "letters_lower",
    "subscript",
    "names_ro",
    "greek",
    "indexed"
]

DOMAIN_DISPLAY_STYLES = ["set", "range", "list"]

CONSTANT_RANGE = (3, 12)

# =============================================================================
# QUESTION TEMPLATES
# =============================================================================

QUESTION_TEMPLATES = [
    "Aplică algoritmul AC-3 pentru a reduce domeniile variabilelor. Indică domeniile finale sau dacă problema e inconsistentă.",
    "Folosind Arc Consistency, elimină valorile inconsistente din domenii. Care sunt domeniile rezultate?",
    "Execută AC-3 pas cu pas. Ce valori rămân în fiecare domeniu după propagarea constrângerilor?",
    "Verifică consistența arcelor și reduce domeniile. Problema are soluție sau e inconsistentă?",
    "Propagă constrângerile folosind AC-3. Afișează domeniile finale pentru fiecare variabilă.",
    "Aplică algoritmul de consistență a arcelor. Notează ce valori elimini și de ce."
]

FORMULA_DISPLAYS = [
    "<span style='font-family: serif; font-size: 1.05em;'>Arc (X<sub>i</sub>, X<sub>j</sub>) e consistent ⟺ ∀ x ∈ D<sub>i</sub>, ∃ y ∈ D<sub>j</sub> cu C(x,y) satisfăcută</span>",
    "<span style='font-family: serif; font-size: 1.05em;'>REVISE(X<sub>i</sub>, X<sub>j</sub>): elimină din D<sub>i</sub> valorile fără suport în D<sub>j</sub></span>",
    "<span style='font-family: serif; font-size: 1.05em;'>Pentru arcul (X → Y): păstrează x ∈ D(X) doar dacă ∃ y ∈ D(Y) cu C(x,y) = true</span>",
    "<span style='font-family: serif; font-size: 1.05em;'>AC-3: repetă REVISE pentru toate arcele până nu mai sunt modificări</span>",
    "<span style='font-family: serif; font-size: 1.05em;'>Consistența arcului: x ∈ D<sub>i</sub> e consistent dacă are cel puțin un suport în D<sub>j</sub></span>"
]

INTRO_VARIATIONS = [
    "Consideră următoarea problemă de satisfacere a constrângerilor (CSP):",
    "Fie problema CSP definită astfel:",
    "Analizează următorul sistem de variabile și constrângeri:",
    "Se dă problema de constrângeri:",
    "Avem CSP-ul următor:",
    "Studiază problema de satisfacere a restricțiilor:",
    "Considerăm variabilele și constrângerile de mai jos:",
    "Fie sistemul CSP:"
]

DOMAIN_INTROS = [
    "Domeniile inițiale sunt:",
    "Variabilele au domeniile:",
    "Valorile posibile pentru fiecare variabilă:",
    "Domeniile de definiție:",
    "Spațiul valorilor pentru fiecare variabilă:",
    "Inițial, domeniile sunt:"
]

CONSTRAINT_INTROS = [
    "Constrângerile problemei sunt:",
    "Restricțiile care trebuie satisfăcute:",
    "Condițiile impuse:",
    "Relațiile dintre variabile:",
    "Constrângerile CSP:",
    "Regulile problemei:"
]

RESULT_TEMPLATES = [
    "După aplicarea AC-3, domeniile devin:",
    "Domeniile reduse sunt:",
    "Rezultatul propagării constrângerilor:",
    "Valorile consistente rămase:",
    "Domeniile finale după AC-3:"
]

INCONSISTENT_TEMPLATES = [
    "Problema este INCONSISTENTĂ! Domeniul variabilei {var} a devenit vid.",
    "AC-3 detectează inconsistență: D({var}) = ∅",
    "Nu există soluție! Variabila {var} rămâne fără valori posibile.",
    "INCONSISTENT - domeniul lui {var} e gol după propagare.",
    "Problema nu are soluție: {var} nu mai are valori în domeniu."
]


# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def get_variable_names(num_vars, style, theme_vars=None):
    """Generate variable names based on style."""
    if style == "letters_upper":
        return [chr(65 + i) for i in range(num_vars)]  # X, Y, Z, W
    elif style == "letters_lower":
        return [chr(120 - i) if i < 3 else chr(119 - i) for i in range(num_vars)]  # x, y, z, w
    elif style == "subscript":
        return [f"X{chr(0x2080 + i + 1)}" for i in range(num_vars)]  # X₁, X₂, X₃
    elif style == "names_ro" and theme_vars:
        return random.sample(theme_vars, min(num_vars, len(theme_vars)))
    elif style == "greek":
        greek = ["α", "β", "γ", "δ", "ε", "ζ", "η", "θ"]
        return greek[:num_vars]
    else:  # indexed
        return [f"V{chr(0x2080 + i + 1)}" for i in range(num_vars)]  # V₁, V₂, V₃


def format_domain(domain, style="set"):
    """Format a domain based on style."""
    if not domain:
        return "∅"

    vals = sorted(domain) if all(isinstance(v, (int, float)) for v in domain) else list(domain)

    if style == "set":
        return "{" + ", ".join(str(v) for v in vals) + "}"
    elif style == "range" and len(vals) >= 2 and all(isinstance(v, int) for v in vals):
        if vals == list(range(vals[0], vals[-1] + 1)):
            return f"[{vals[0]}..{vals[-1]}]"
        return "{" + ", ".join(str(v) for v in vals) + "}"
    else:  # list
        return ", ".join(str(v) for v in vals)


def format_constraint(constraint, style="math"):
    """Format a constraint nicely."""
    v1, v2, ctype, const = constraint["v1"], constraint["v2"], constraint["type"], constraint.get("const")

    cinfo = CONSTRAINT_TYPES[ctype]

    if const is not None:
        template = random.choice(cinfo["templates"])
        return template.format(v1=v1, v2=v2, const=const)
    else:
        template = random.choice(cinfo["templates"])
        return template.format(v1=v1, v2=v2)


# =============================================================================
# AC-3 ALGORITHM
# =============================================================================

def get_all_arcs(variables, constraints):
    """Return all arcs for the given constraints."""
    arcs = []
    for c in constraints:
        v1, v2 = c["v1"], c["v2"]
        arcs.append((v1, v2, c))
        # Add reverse arc
        reverse_c = {
            "v1": v2,
            "v2": v1,
            "type": c["type"],
            "const": c.get("const"),
            "reverse": True
        }
        arcs.append((v2, v1, reverse_c))
    return arcs


def check_constraint(x_val, y_val, constraint):
    """Check if constraint is satisfied for given values."""
    ctype = constraint["type"]
    const = constraint.get("const")
    is_reverse = constraint.get("reverse", False)

    # For reverse constraints, we need to swap the check logic for some types
    if is_reverse and ctype in ["lt", "gt", "leq", "geq"]:
        reverse_map = {"lt": "gt", "gt": "lt", "leq": "geq", "geq": "leq"}
        ctype = reverse_map[ctype]

    check_fn = CONSTRAINT_TYPES[ctype]["check"]

    try:
        return check_fn(x_val, y_val, const)
    except:
        return False


def revise(xi, xj, domains, constraint):
    """
    REVISE function from AC-3.
    Returns (revised: bool, removed_values: list)
    """
    revised = False
    removed = []

    new_domain = list(domains[xi])

    for x in domains[xi]:
        # Check if there exists at least one y in D(xj) that satisfies constraint
        has_support = False
        for y in domains[xj]:
            if check_constraint(x, y, constraint):
                has_support = True
                break

        if not has_support:
            new_domain.remove(x)
            removed.append(x)
            revised = True

    if revised:
        domains[xi] = new_domain

    return revised, removed


def solve_arc_consistency(instance):
    """
    Solve AC-3 algorithm.
    Returns solution dict with domains, consistency status, and explanation steps.
    """
    variables = instance["variables"]
    constraints = instance["constraints"]
    domains = {v: list(d) for v, d in instance["domains"].items()}

    explanation_steps = []

    # Initialize queue with all arcs
    queue = deque()
    arcs = get_all_arcs(variables, constraints)

    for arc in arcs:
        queue.append(arc)

    explanation_steps.append({
        "type": "init",
        "text": f"Inițializăm coada cu toate arcele. Total: {len(queue)} arce."
    })

    step_num = 0

    while queue:
        xi, xj, constraint = queue.popleft()
        step_num += 1

        old_domain = list(domains[xi])
        revised, removed = revise(xi, xj, domains, constraint)

        step_info = {
            "type": "revise",
            "step_num": step_num,
            "arc": (xi, xj),
            "constraint": constraint,
            "domain_before": old_domain,
            "domain_after": list(domains[xi]),
            "removed": removed,
            "revised": revised
        }

        if revised:
            step_info["text"] = f"REVISE({xi}, {xj}): Eliminăm {removed} din D({xi})"

            if not domains[xi]:
                # Domain became empty - inconsistent
                explanation_steps.append(step_info)
                explanation_steps.append({
                    "type": "inconsistent",
                    "var": xi,
                    "text": f"D({xi}) = ∅ → Problema este INCONSISTENTĂ!"
                })

                return {
                    "consistent": False,
                    "domains_final": domains,
                    "explanation_steps": explanation_steps,
                    "inconsistent_var": xi
                }

            # Add all arcs (xk, xi) where xk != xj to queue
            added_arcs = []
            for c in constraints:
                if c["v1"] == xi and c["v2"] != xj:
                    new_arc = (c["v2"], xi, {"v1": c["v2"], "v2": xi, "type": c["type"], "const": c.get("const"), "reverse": True})
                    if new_arc not in queue:
                        queue.append(new_arc)
                        added_arcs.append((c["v2"], xi))
                elif c["v2"] == xi and c["v1"] != xj:
                    new_arc = (c["v1"], xi, {"v1": c["v1"], "v2": xi, "type": c["type"], "const": c.get("const")})
                    if new_arc not in queue:
                        queue.append(new_arc)
                        added_arcs.append((c["v1"], xi))

            step_info["added_arcs"] = added_arcs
        else:
            step_info["text"] = f"REVISE({xi}, {xj}): Nicio eliminare"

        explanation_steps.append(step_info)

    explanation_steps.append({
        "type": "done",
        "text": "Coada este goală. AC-3 s-a terminat cu succes."
    })

    return {
        "consistent": True,
        "domains_final": domains,
        "explanation_steps": explanation_steps,
        "inconsistent_var": None
    }


# =============================================================================
# SVG GENERATION
# =============================================================================

def build_csp_svg(instance, domains_current=None, highlight_removed=None):
    """Generate SVG for CSP problem visualization."""
    variables = instance["variables"]
    constraints = instance["constraints"]
    domains = domains_current or instance["domains"]
    initial_domains = instance["domains"]

    num_vars = len(variables)

    # Calculate positions in a circle
    width = 500
    height = 400
    center_x = width // 2
    center_y = height // 2
    radius = min(width, height) // 3

    import math
    positions = {}
    for i, var in enumerate(variables):
        angle = (2 * math.pi * i / num_vars) - math.pi / 2
        x = center_x + radius * math.cos(angle)
        y = center_y + radius * math.sin(angle)
        positions[var] = (x, y)

    svg = []
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">')
    svg.append('<style>')
    svg.append('text { font-family: Arial, sans-serif; font-size: 11px; }')
    svg.append('.var-name { font-weight: bold; font-size: 14px; }')
    svg.append('.domain { font-size: 10px; fill: #333; }')
    svg.append('.constraint-label { font-size: 10px; fill: #666; }')
    svg.append('.removed { fill: #dc3545; text-decoration: line-through; }')
    svg.append('</style>')

    # Draw edges (constraints)
    drawn_edges = set()
    for c in constraints:
        v1, v2 = c["v1"], c["v2"]
        edge_key = tuple(sorted([v1, v2]))
        if edge_key in drawn_edges:
            continue
        drawn_edges.add(edge_key)

        x1, y1 = positions[v1]
        x2, y2 = positions[v2]

        svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#888" stroke-width="2"/>')

        # Constraint label
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        symbol = CONSTRAINT_TYPES[c["type"]]["symbol"]
        label = symbol
        if c.get("const") is not None:
            label = f"{symbol}{c['const']}"
        svg.append(f'<text x="{mid_x}" y="{mid_y - 5}" text-anchor="middle" class="constraint-label">{label}</text>')

    # Draw nodes (variables)
    node_radius = 35
    for var in variables:
        x, y = positions[var]

        # Node circle
        svg.append(f'<circle cx="{x}" cy="{y}" r="{node_radius}" fill="#e3f2fd" stroke="#1976d2" stroke-width="2"/>')

        # Variable name
        svg.append(f'<text x="{x}" y="{y - 5}" text-anchor="middle" class="var-name">{var}</text>')

        # Domain
        domain_vals = domains.get(var, [])
        domain_str = format_domain(domain_vals, "set")
        if len(domain_str) > 15:
            domain_str = domain_str[:12] + "...}"
        svg.append(f'<text x="{x}" y="{y + 12}" text-anchor="middle" class="domain">{domain_str}</text>')

    svg.append('</svg>')
    return "".join(svg)


# =============================================================================
# HTML BUILDERS
# =============================================================================

def build_solution_explanation_html(solution, instance):
    """Build detailed explanation HTML."""
    lines = []

    # Formula box
    formula = random.choice(FORMULA_DISPLAYS)
    lines.append("<div style='padding: 0.75rem; background: #f8f9fa; border-radius: 6px; border-left: 3px solid #333; margin-bottom: 1rem;'>")
    lines.append(f"<p style='margin: 0 0 0.5rem 0;'><strong>Algoritmul AC-3:</strong></p>")
    lines.append(f"<p style='margin: 0; text-align: center;'>{formula}</p>")
    lines.append("</div>")

    # Initial domains
    lines.append("<p><strong>Domeniile inițiale:</strong></p>")
    lines.append("<ul>")
    for var in instance["variables"]:
        domain_str = format_domain(instance["domains"][var], "set")
        lines.append(f"<li>D({var}) = {domain_str}</li>")
    lines.append("</ul>")

    # Steps
    lines.append("<hr><p><strong>Pașii algoritmului AC-3:</strong></p>")

    for step in solution["explanation_steps"]:
        if step["type"] == "init":
            lines.append(f"<p><em>{step['text']}</em></p>")

        elif step["type"] == "revise":
            xi, xj = step["arc"]

            if step["revised"]:
                lines.append(f"<p><strong>Pas {step['step_num']}:</strong> Procesăm arcul ({xi} → {xj})</p>")
                lines.append("<ul>")
                lines.append(f"<li>D({xi}) înainte: {format_domain(step['domain_before'], 'set')}</li>")

                for removed_val in step["removed"]:
                    lines.append(f"<li style='color: #dc3545;'>Eliminăm <strong>{removed_val}</strong> din D({xi}) - nu are suport în D({xj})</li>")

                lines.append(f"<li>D({xi}) după: {format_domain(step['domain_after'], 'set')}</li>")

                if step.get("added_arcs"):
                    arcs_str = ", ".join([f"({a[0]}, {a[1]})" for a in step["added_arcs"]])
                    lines.append(f"<li>Adăugăm în coadă: {arcs_str}</li>")

                lines.append("</ul>")
            else:
                lines.append(f"<p style='color: #666;'>Pas {step['step_num']}: ({xi} → {xj}) - nicio modificare</p>")

        elif step["type"] == "inconsistent":
            lines.append(f"<p style='color: #dc3545; font-weight: bold;'>⚠️ {step['text']}</p>")

        elif step["type"] == "done":
            lines.append(f"<p><em>{step['text']}</em></p>")

    # Final result
    lines.append("<hr>")
    if solution["consistent"]:
        lines.append("<p><strong style='color: #28a745;'>✓ Problema este CONSISTENTĂ</strong></p>")
        lines.append("<p><strong>Domeniile finale:</strong></p>")
        lines.append("<ul>")
        for var in instance["variables"]:
            domain_str = format_domain(solution["domains_final"][var], "set")
            lines.append(f"<li>D({var}) = {domain_str}</li>")
        lines.append("</ul>")
    else:
        var = solution["inconsistent_var"]
        lines.append(f"<p><strong style='color: #dc3545;'>✗ Problema este INCONSISTENTĂ</strong></p>")
        lines.append(f"<p>Variabila <strong>{var}</strong> a rămas cu domeniul vid (∅).</p>")

    return "".join(lines)


def build_statement_html(instance):
    """Build the problem statement HTML."""
    lines = []

    # Intro
    intro = random.choice(INTRO_VARIATIONS)
    lines.append(f"<p><em>{intro}</em></p>")

    # Story if theme-based
    if instance.get("story"):
        lines.append(f"<p><strong>{instance.get('theme_name', 'Problema')}:</strong> {instance['story']}</p>")

    # Variables and domains
    domain_intro = random.choice(DOMAIN_INTROS)
    lines.append(f"<p><strong>{domain_intro}</strong></p>")
    lines.append("<ul>")
    for var in instance["variables"]:
        domain_str = format_domain(instance["domains"][var], "set")
        lines.append(f"<li>D({var}) = {domain_str}</li>")
    lines.append("</ul>")

    # Constraints
    constraint_intro = random.choice(CONSTRAINT_INTROS)
    lines.append(f"<p><strong>{constraint_intro}</strong></p>")
    lines.append("<ol>")
    for c in instance["constraints"]:
        c_str = format_constraint(c)
        lines.append(f"<li>{c_str}</li>")
    lines.append("</ol>")

    # SVG visualization
    lines.append("<p><strong>Graful CSP:</strong></p>")
    lines.append(build_csp_svg(instance))

    # Formula
    formula = random.choice(FORMULA_DISPLAYS)
    lines.append("<div style='padding: 0.5rem 0.75rem; background: #f8f9fa; border-radius: 6px; border-left: 3px solid #333; margin: 0.5rem 0;'>")
    lines.append(f"<p style='margin: 0;'><strong>Formula:</strong> {formula}</p>")
    lines.append("</div>")

    # Question
    question = random.choice(QUESTION_TEMPLATES)
    lines.append(f"<p><strong>Cerință:</strong> {question}</p>")

    return "".join(lines)


# =============================================================================
# INSTANCE GENERATOR
# =============================================================================

def generate_arc_consistency_instance(difficulty="medium"):
    """
    Generate a completely randomized Arc Consistency instance.

    Dificultate:
    - easy: 2-3 variabile, domenii mici (3-4), 2 constrângeri simple
    - medium: 2-4 variabile, domenii medii (3-5), 2-4 constrângeri
    - hard: 3-5 variabile, domenii mari (4-6), 3-5 constrângeri complexe
    """

    # Choose theme
    theme_key = random.choice(list(THEMES.keys()))
    theme = THEMES[theme_key]

    theme_name = random.choice(theme["names"])

    # Parameters based on difficulty
    if difficulty == "easy":
        var_range = (2, 3)
        domain_range = (3, 4)
        constraint_range = (2, 2)
    elif difficulty == "hard":
        var_range = (3, 5)
        domain_range = (4, 6)
        constraint_range = (3, 5)
    else:  # medium
        var_range = (2, 4)
        domain_range = (3, 5)
        constraint_range = (2, 4)

    # Number of variables
    num_vars = random.randint(*var_range)

    # Variable naming style
    naming_style = random.choice(VARIABLE_NAMING_STYLES)

    # For numeric problems, use numeric domains
    use_numeric = theme_key in ["sudoku", "puzzle"] or random.random() < 0.7

    if use_numeric:
        variables = get_variable_names(num_vars, naming_style)

        # Generate numeric domains
        domains = {}
        base_size = random.randint(*domain_range)
        start_val = random.randint(1, 3)

        for var in variables:
            # Slight variation in domain size
            size = base_size + random.randint(-1, 1)
            size = max(2, min(size, 6))
            domains[var] = list(range(start_val, start_val + size))
    else:
        # Theme-based naming
        variables = get_variable_names(num_vars, "names_ro", theme["variables"])
        if len(variables) < num_vars:
            variables = get_variable_names(num_vars, "letters_upper")

        # Numeric domains even with theme names
        domains = {}
        base_size = random.randint(*domain_range)
        start_val = random.randint(1, 3)

        for var in variables:
            size = base_size + random.randint(-1, 1)
            size = max(2, min(size, 6))
            domains[var] = list(range(start_val, start_val + size))

    # Generate constraints
    num_constraints = random.randint(*NUM_CONSTRAINTS_RANGE)
    num_constraints = min(num_constraints, num_vars * (num_vars - 1) // 2)

    # Possible constraint types - weighted to have more neq and comparison
    constraint_type_weights = {
        "neq": 35,
        "lt": 20,
        "gt": 20,
        "leq": 5,
        "geq": 5,
        "sum_eq": 10,
        "diff_eq": 5
    }

    constraint_types_list = []
    for ct, weight in constraint_type_weights.items():
        constraint_types_list.extend([ct] * weight)

    constraints = []
    used_pairs = set()

    for _ in range(num_constraints * 3):  # Try multiple times to get enough
        if len(constraints) >= num_constraints:
            break

        # Pick two different variables
        if num_vars < 2:
            break

        v1, v2 = random.sample(variables, 2)
        pair = tuple(sorted([v1, v2]))

        if pair in used_pairs:
            continue

        ctype = random.choice(constraint_types_list)

        constraint = {
            "v1": v1,
            "v2": v2,
            "type": ctype
        }

        # Add constant for arithmetic constraints
        if ctype in ["sum_eq", "diff_eq", "sum_neq"]:
            # Calculate reasonable constant
            d1, d2 = domains[v1], domains[v2]
            if ctype == "sum_eq":
                possible_sums = [a + b for a in d1 for b in d2]
                if possible_sums:
                    constraint["const"] = random.choice(possible_sums)
                else:
                    continue
            elif ctype == "diff_eq":
                possible_diffs = [abs(a - b) for a in d1 for b in d2 if abs(a - b) > 0]
                if possible_diffs:
                    constraint["const"] = random.choice(list(set(possible_diffs)))
                else:
                    continue
            elif ctype == "sum_neq":
                constraint["const"] = random.randint(min(d1) + min(d2), max(d1) + max(d2))

        constraints.append(constraint)
        used_pairs.add(pair)

    # Ensure we have at least some constraints
    if len(constraints) < 2 and num_vars >= 2:
        v1, v2 = variables[0], variables[1]
        constraints.append({"v1": v1, "v2": v2, "type": "neq"})
        if num_vars > 2:
            constraints.append({"v1": v1, "v2": variables[2], "type": "neq"})

    # Build story
    num_colors = max(len(d) for d in domains.values())
    story = random.choice(theme["stories"]).format(num_vars=num_vars, num_colors=num_colors)

    return {
        "theme_key": theme_key,
        "theme_name": theme_name,
        "theme_icon": theme["icon"],
        "story": story,
        "variables": variables,
        "domains": domains,
        "constraints": constraints,
        "naming_style": naming_style
    }


# =============================================================================
# MAIN QUESTION CREATOR
# =============================================================================

def create_arc_consistency_question_data(difficulty="medium"):
    """Create complete Arc Consistency question data."""

    # Try to generate an interesting instance (with some eliminations)
    for _ in range(10):
        instance = generate_arc_consistency_instance(difficulty=difficulty)
        solution = solve_arc_consistency(instance)

        # Check if there are meaningful eliminations
        total_removed = sum(
            len(step.get("removed", []))
            for step in solution["explanation_steps"]
            if step["type"] == "revise"
        )

        # Accept if there are at least 2 eliminations or it's inconsistent
        if total_removed >= 2 or not solution["consistent"]:
            break

    statement_html = build_statement_html(instance)
    solution_explanation = build_solution_explanation_html(solution, instance)

    # Solution text
    if solution["consistent"]:
        domains_str = ", ".join([
            f"D({v})={format_domain(solution['domains_final'][v], 'set')}"
            for v in instance["variables"]
        ])
        solution_text = f"Consistent. Domeniile finale: {domains_str}"
    else:
        solution_text = f"Inconsistent! Variabila {solution['inconsistent_var']} are domeniul vid."

    return {
        "type": "arc_consistency",
        "variables": instance["variables"],
        "domains": {v: list(d) for v, d in instance["domains"].items()},
        "constraints": instance["constraints"],
        "consistent": solution["consistent"],
        "domains_final": {v: list(d) for v, d in solution["domains_final"].items()},
        "inconsistent_var": solution["inconsistent_var"],
        "statement_html": statement_html,
        "solution_text": solution_text,
        "solution_explanation": solution_explanation
    }


# =============================================================================
# EVALUATION FUNCTION
# =============================================================================

def evaluate_arc_consistency_answer(question_data, user_domains, user_consistent):
    """
    Evaluate user's answer.
    20% for correct consistent/inconsistent identification
    80% for correct domains (proportional)
    """
    correct_consistent = question_data["consistent"]
    correct_domains = question_data["domains_final"]

    score = 0

    # Consistency check (20%)
    if user_consistent == correct_consistent:
        score += 20

    if not correct_consistent:
        # If inconsistent, just check if user identified it
        return score if not user_consistent else 0

    # Domain check (80%)
    if correct_consistent and user_consistent:
        total_values = 0
        correct_values = 0

        for var in question_data["variables"]:
            correct_domain = set(correct_domains.get(var, []))
            user_domain = set(user_domains.get(var, []))

            total_values += len(correct_domain)
            correct_values += len(correct_domain & user_domain)

            # Penalize extra values
            extra = len(user_domain - correct_domain)
            correct_values -= extra * 0.5

        if total_values > 0:
            domain_score = max(0, (correct_values / total_values) * 80)
            score += domain_score

    return int(score)
