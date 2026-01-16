
import random

# =============================================================================
# THEMES - Different stories for variety
# =============================================================================

THEMES = {
    "dungeon": {
        "icon": "🧙",
        "names": [
            "Temnița cu comori",
            "Dungeon Explorer",
            "Caverna dragonului",
            "Labirintul magic",
            "Hruba blestemată",
            "Catacombele uitate"
        ],
        "stories": [
            "Aventurierul {icon} pornește din <b>{start}</b> și explorează temnița căutând {goal} și evitând {trap}. Podelele sunt alunecoase!",
            "În adâncurile pământului, {icon} pleacă din <b>{start}</b> căutând {goal}. Legendele spun că {trap} păzește comoara.",
            "Temnița e întunecată și periculoasă. {icon} începe din <b>{start}</b> și trebuie să găsească {goal} înainte să-l prindă {trap}.",
            "Harta veche indică {goal} în această grotă. {icon} pornește din <b>{start}</b>, dar {trap} face explorarea riscantă!",
            "Ultimul aventurier care a căutat {goal} nu s-a mai întors din cauza {trap}. {icon} începe din <b>{start}</b>. Tu vei reuși?",
            "{icon} coboară în catacombe din poziția <b>{start}</b>. Ținta: {goal}. Pericolul: {trap}. Pereții sunt umezi și alunecoși."
        ],
        "goals": [("💎", "diamant"), ("👑", "coroană"), ("🏆", "potir sacru"), ("💰", "cufăr cu aur"), ("🗝️", "cheie magică"), ("📜", "pergament antic"), ("⚔️", "sabie legendară"), ("🔮", "cristal magic")],
        "traps": [("🐉", "dragon"), ("💀", "capcană mortală"), ("👻", "fantomă"), ("🕷️", "păianjen gigant"), ("🔥", "lavă"), ("⚡", "capcană electrică"), ("🌀", "vortex"), ("🦇", "lilieci")]
    },
    "frozen_lake": {
        "icon": "🏃",
        "names": [
            "Lacul înghețat",
            "Frozen Adventure",
            "Traversarea gheții",
            "Iarna periculoasă",
            "Expediția arctică",
            "Tundra albă"
        ],
        "stories": [
            "Din poziția <b>{start}</b>, traversează lacul înghețat pentru a ajunge la {goal}. Atenție la {trap}! Gheața e alunecoasă.",
            "{icon} pornește din <b>{start}</b> și trebuie să ajungă la {goal} pe gheața subțire. Un pas greșit înseamnă {trap}!",
            "Viscolul bate, dar {goal} te așteaptă pe malul celălalt. {icon} pleacă din <b>{start}</b>. Evită {trap} și nu aluneca!",
            "Singura cale spre {goal} e peste lac. {icon} începe din <b>{start}</b>. Gheața crapă în unele locuri - acolo e {trap}.",
            "Expediția spre {goal} pornește din <b>{start}</b> și traversează teritoriu periculos. {trap} pândește sub gheață.",
            "{icon} alunecă pe lac din poziția <b>{start}</b>. Direcția e imprecisă! Ținta: {goal}. Pericol: {trap}."
        ],
        "goals": [("🏠", "cabană"), ("⛺", "tabără"), ("🏔️", "refugiu montan"), ("🔥", "foc de tabără"), ("🛷", "sanie salvare"), ("🚁", "elicopter"), ("⛷️", "pârtie"), ("🏕️", "cort")],
        "traps": [("🕳️", "crăpătură în gheață"), ("💀", "apă înghețată"), ("❄️", "avalanșă"), ("🌊", "gheață subțire"), ("🐻‍❄️", "urs polar"), ("🌨️", "viscol"), ("🥶", "hipotermie"), ("⛏️", "crevasă")]
    },
    "mars": {
        "icon": "🤖",
        "names": [
            "Misiunea pe Marte",
            "Mars Rover",
            "Planeta roșie",
            "Expediția marțiană",
            "Curiosity 2.0",
            "Red Planet Explorer"
        ],
        "stories": [
            "Roverul {icon} pornește din <b>{start}</b> și navighează pe Marte către {goal}, evitând {trap}. Roțile alunecă pe nisip!",
            "NASA a trimis {icon} din poziția <b>{start}</b> să găsească {goal}. Senzorii detectează {trap} în apropiere.",
            "Comunicarea cu Pământul e întreruptă. {icon} pleacă din <b>{start}</b> și trebuie să ajungă la {goal} evitând {trap}.",
            "Furtuna de praf face navigarea dificilă. {icon} începe din <b>{start}</b>, caută {goal}, dar {trap} amenință misiunea.",
            "Ultimele rezerve de energie! {icon} pornește din <b>{start}</b> și trebuie să ajungă la {goal} înainte să întâlnească {trap}.",
            "Pe solul marțian, {icon} execută manevre imprecise din <b>{start}</b>. Destinație: {goal}. Obstacol: {trap}."
        ],
        "goals": [("🏁", "bază"), ("📡", "antenă"), ("⛽", "stație combustibil"), ("🔬", "laborator"), ("🛸", "capsulă"), ("💎", "cristal marțian"), ("🧪", "probe"), ("🏠", "habitat")],
        "traps": [("🕳️", "crater"), ("🌪️", "furtună de nisip"), ("☄️", "meteorit"), ("🌑", "zonă întunecată"), ("⚡", "radiație"), ("🏜️", "nisip mobil"), ("🌋", "geyser"), ("❄️", "gheață carbonic")]
    },
    "ocean": {
        "icon": "🚢",
        "names": [
            "Navigația periculoasă",
            "Călătoria pe mare",
            "Furtuna perfectă",
            "Căpitanul curajos",
            "Oceanul furios",
            "Expediția navală"
        ],
        "stories": [
            "Corabia {icon} pornește din <b>{start}</b> și navighează spre {goal}, evitând {trap}. Curenții sunt imprevizibili!",
            "Furtuna a deviat cursul! {icon} pleacă din <b>{start}</b> și trebuie să ajungă la {goal} ocolind {trap}.",
            "Harta e veche, busola nesigură. {icon} începe din <b>{start}</b>, caută {goal} în timp ce {trap} amenință.",
            "Echipajul contează pe tine! Ghidează {icon} din <b>{start}</b> spre {goal}, departe de {trap}.",
            "Valurile aruncă nava în direcții neașteptate. {icon} pornește din <b>{start}</b>. Ținta: {goal}. Pericol: {trap}.",
            "Legenda spune că {goal} aduce noroc. {icon} pleacă din <b>{start}</b>, dar {trap} a scufundat multe corăbii înainte."
        ],
        "goals": [("🏝️", "insulă"), ("⚓", "port sigur"), ("🗺️", "comoară"), ("🏴‍☠️", "întâlnire pirați"), ("🌅", "țărm"), ("⛵", "flotă aliată"), ("🐋", "recif de corali"), ("🏖️", "plajă")],
        "traps": [("🌊", "val uriaș"), ("🦈", "rechini"), ("🌀", "vârtej"), ("⛈️", "furtună"), ("🪨", "stânci"), ("🐙", "kraken"), ("💀", "epavă blestemată"), ("🧊", "aisberg")]
    },
    "hospital": {
        "icon": "🚑",
        "names": [
            "Ambulanța de urgență",
            "Cursa contra cronometru",
            "Salvarea pacientului",
            "Cod roșu",
            "Paramedicul",
            "Urgența medicală"
        ],
        "stories": [
            "Ambulanța {icon} pornește din <b>{start}</b> și trebuie să ajungă la {goal} evitând {trap}. Traficul e imprevizibil!",
            "Fiecare secundă contează! {icon} pleacă din <b>{start}</b>, navighează spre {goal}, dar {trap} blochează drumul.",
            "Pacientul așteaptă la {goal}. {icon} începe din <b>{start}</b>. Evită {trap} pentru a ajunge la timp!",
            "Sirena urlă! {icon} pornește din <b>{start}</b> și se îndreaptă spre {goal}. {trap} face navigarea dificilă.",
            "Dispatch: urgență la {goal}! {icon} pleacă din <b>{start}</b>. Atenție la {trap}! Alunecările sunt frecvente.",
            "GPS-ul e nesigur în zona asta. {icon} pornește din <b>{start}</b>, caută {goal} evitând {trap}."
        ],
        "goals": [("🏥", "spital"), ("🏠", "pacient"), ("💊", "farmacie"), ("🩺", "clinică"), ("🧪", "laborator"), ("🏨", "centru medical"), ("⛑️", "punct prim ajutor"), ("🩹", "urgențe")],
        "traps": [("🚧", "blocaj rutier"), ("🚗", "ambuteiaj"), ("🚦", "semafor defect"), ("🚸", "zonă școlară"), ("🏗️", "șantier"), ("🅿️", "parcare ilegală"), ("🚙", "accident"), ("⛽", "coadă benzinărie")]
    },
    "jungle": {
        "icon": "🐒",
        "names": [
            "Aventura în junglă",
            "Safari periculos",
            "Regatul maimuțelor",
            "Pădurea tropicală",
            "Expediția amazoniană",
            "Tarzan"
        ],
        "stories": [
            "Maimuțica {icon} pornește din <b>{start}</b> și sare din copac în copac spre {goal}, evitând {trap}. Lianele sunt alunecoase!",
            "În jungla deasă, {icon} pleacă din <b>{start}</b> și caută {goal}. {trap} pândește în umbra frunzișului.",
            "Expediția spre {goal} pornește din <b>{start}</b> și traversează teritoriu periculos. {trap} face călătoria imprevizibilă.",
            "{icon} începe din <b>{start}</b> și a zărit {goal} în depărtare! Dar între el și țintă stă {trap}.",
            "Zgomotele junglei sunt înșelătoare. {icon} navighează din <b>{start}</b> spre {goal}, atent la {trap}.",
            "Ploaia tropicală face ramurile alunecoase. {icon} pornește din <b>{start}</b> și trebuie să ajungă la {goal}, nu la {trap}!"
        ],
        "goals": [("🍌", "banane"), ("🥥", "nucă de cocos"), ("💎", "templu ascuns"), ("🏠", "sat"), ("🌊", "râu"), ("🦜", "cuib"), ("🍯", "miere"), ("🏔️", "vârf de deal")],
        "traps": [("🐍", "șarpe"), ("🐆", "leopard"), ("🕷️", "tarantulă"), ("🐊", "crocodil"), ("🌿", "plante carnivore"), ("🦟", "roi de insecte"), ("⚡", "fulger"), ("🌊", "cascadă")]
    },
    "castle": {
        "icon": "🤴",
        "names": [
            "Evadarea din castel",
            "Prințul captiv",
            "Cetatea întunecată",
            "Fuga regală",
            "Labirintul castelului",
            "Coridoarele secrete"
        ],
        "stories": [
            "Prințul {icon} pornește din <b>{start}</b> și trebuie să ajungă la {goal} prin coridoarele alunecoase ale castelului, evitând {trap}.",
            "Cetatea e sub asediu! {icon} pleacă din <b>{start}</b>, caută {goal} pentru a scăpa, dar {trap} patrulează holurile.",
            "Pasajele secrete duc spre {goal}. {icon} începe din <b>{start}</b> și trebuie să evite {trap} pentru a supraviețui.",
            "În castelul vechi, podelele sunt nesigure. {icon} pornește din <b>{start}</b> și se îndreaptă spre {goal}, departe de {trap}.",
            "Evadarea e posibilă doar prin {goal}! {icon} pleacă din <b>{start}</b>, dar {trap} face misiunea aproape imposibilă.",
            "{icon} fuge prin castel din poziția <b>{start}</b>. Covoarele vechi fac pașii nesiguri. Salvarea: {goal}. Pericolul: {trap}."
        ],
        "goals": [("🚪", "ieșire"), ("🐴", "grajduri"), ("🗝️", "cheia libertății"), ("👸", "prințesă"), ("⚔️", "armură"), ("🏰", "turn"), ("🚂", "tunel secret"), ("🌙", "balcon")],
        "traps": [("💂", "gardă"), ("🐺", "lupi"), ("⚔️", "capcană"), ("👻", "fantomă"), ("🔥", "foc"), ("🕳️", "trapă"), ("🦇", "lilieci"), ("⛓️", "temniță")]
    }
}

# =============================================================================
# PARAMETERS WITH VARIATION
# =============================================================================

REWARD_PAIRS = [
    (1, -1), (5, -5), (10, -10), (10, -5), (15, -10), (20, -10), (20, -20),
    (50, -25), (50, -50), (50, -30), (75, -50), (100, -50), (100, -75), (100, -100),
    (150, -100), (200, -100), (200, -150),
    (100, -10), (100, -25), (50, -10), (20, -50), (30, -75), (50, -100),
]

GRID_SIZES = [
    (2, 2), (2, 3), (2, 4), (2, 5),
    (3, 2), (3, 3), (3, 4), (3, 5),
    (4, 2), (4, 3), (4, 4),
    (5, 2), (5, 3)
]

GAMMA_VALUES = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 0.99, 1.0]

P_INTENDED_VALUES = [0.6, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1.0]

NUM_ITERATIONS_RANGE = (1, 4)

LIVING_REWARDS = [-0.5, -0.2, -0.1, -0.04, -0.01, 0, 0.01, 0.1]

CELL_NAMING_STYLES = ["coords", "coords_rc", "letters", "numbers", "chess", "excel"]

QUESTION_TEMPLATES = [
    "Aplică algoritmul Value Iteration pentru {num_iter} iterație/iterații și determină utilitățile finale și politica optimă.",
    "Calculează utilitățile folosind Value Iteration ({num_iter} iterație/iterații). Care e acțiunea optimă din fiecare stare?",
    "Folosind ecuația Bellman, actualizează utilitățile pentru {num_iter} iterație/iterații. Extrage politica.",
    "Execută {num_iter} iterație/iterații ale algoritmului Value Iteration. Ce utilități obții și care e strategia optimă?",
    "Rezolvă MDP-ul cu Value Iteration ({num_iter} iterație/iterații). Determină U(s) pentru toate stările și politica.",
    "Procesează {num_iter} iterație/iterații Value Iteration și găsește politica optimă pentru agent."
]

FORMULA_DISPLAYS = [
    "<span style='font-family: serif; font-size: 1.1em;'>U(s) ← R(s) + γ · max<sub>a</sub> Σ P(s'|s,a) · U(s')</span>",
    "<span style='font-family: serif; font-size: 1.1em;'>U(s) = R(s) + γ × max<sub>a</sub> Σ T(s,a,s') × U(s')</span>",
    "<span style='font-family: serif; font-size: 1.1em;'>U<sub>k+1</sub>(s) = R(s) + γ · max<sub>a</sub> Σ<sub>s'</sub> P(s'|s,a) · U<sub>k</sub>(s')</span>",
    "<span style='font-family: serif; font-size: 1.1em;'>U(s) ← R(s) + γ · max<sub>a</sub> Σ<sub>s'</sub> P(s'|s,a) · U(s')</span>"
]

TRANSITION_DESCRIPTIONS = [
    "Agentul se mișcă în direcția dorită cu probabilitatea {p}, altfel alunecă lateral (câte {p_side} pentru fiecare parte).",
    "Cu probabilitatea {p}, acțiunea reușește. Cu {p_side} fiecare, agentul deviază la stânga sau dreapta.",
    "Mediul e stochastic: {p} șanse să mergi unde vrei, {p_side}+{p_side} șanse să aluneci lateral.",
    "Mișcarea e imprecisă! Succes: {p}. Deviere laterală: {p_side} per parte.",
    "Datorită condițiilor (gheață/nisip/etc), agentul ajunge unde vrea doar în {p_percent}% din cazuri.",
    "Tranzițiile sunt probabilistice: P(succes)={p}, P(stânga)={p_side}, P(dreapta)={p_side}."
]

INTRO_VARIATIONS = [
    "Consideră următorul Proces de Decizie Markov (MDP):",
    "Un agent navighează în mediul descris mai jos:",
    "Analizează următoarea problemă de Value Iteration:",
    "Fie următorul grid în care agentul învață politica optimă:",
    "Se dă configurația MDP de mai jos:",
    "Studiază următorul mediu cu tranziții stochastice:",
    "Avem un agent care trebuie să navigheze în:",
    "Considerăm problema de planificare:"
]

ACTIONS = ["N", "S", "E", "W"]
ACTION_NAMES = {"N": "Nord (↑)", "S": "Sud (↓)", "E": "Est (→)", "W": "Vest (←)"}
ACTION_ARROWS = {"N": "↑", "S": "↓", "E": "→", "W": "←"}
ACTION_DELTAS = {"N": (-1, 0), "S": (1, 0), "E": (0, 1), "W": (0, -1)}


# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def get_cell_name(row, col, style, rows, cols):
    """Generate cell name based on naming style."""
    if style == "coords":
        return f"({row},{col})"
    elif style == "coords_rc":
        return f"R{row}C{col}"
    elif style == "letters":
        idx = row * cols + col
        return chr(65 + idx) if idx < 26 else f"S{idx}"
    elif style == "numbers":
        return str(row * cols + col + 1)
    elif style == "chess":
        return f"{chr(97 + col)}{rows - row}"
    elif style == "excel":
        return f"{chr(65 + col)}{row + 1}"
    return f"({row},{col})"


def get_lateral_actions(action):
    """Get the two lateral actions for a given action."""
    if action == "N" or action == "S":
        return ["W", "E"]
    else:
        return ["N", "S"]


def calculate_transition_probs(row, col, action, rows, cols, walls, p_intended):
    """
    Calculate transition probabilities for an action.
    Returns dict {(new_row, new_col): probability}
    """
    transitions = {}
    p_side = (1.0 - p_intended) / 2.0

    # Get all actions with their probabilities
    actions_probs = [(action, p_intended)]
    for lateral in get_lateral_actions(action):
        actions_probs.append((lateral, p_side))

    for act, prob in actions_probs:
        dr, dc = ACTION_DELTAS[act]
        new_row, new_col = row + dr, col + dc

        # Check bounds and walls
        if new_row < 0 or new_row >= rows or new_col < 0 or new_col >= cols:
            new_row, new_col = row, col  # Stay in place
        elif (new_row, new_col) in walls:
            new_row, new_col = row, col  # Stay in place

        key = (new_row, new_col)
        transitions[key] = transitions.get(key, 0) + prob

    return transitions


def solve_value_iteration(instance):
    """
    Solve Value Iteration.
    Returns {"U_history": [utilities per iteration], "policy": policy, "explanation_steps": steps}
    """
    rows = instance["rows"]
    cols = instance["cols"]
    gamma = instance["gamma"]
    p_intended = instance["p_intended"]
    walls = set(instance.get("walls", []))
    terminals = instance["terminals"]  # {(r,c): reward}
    living_reward = instance["living_reward"]
    num_iterations = instance["num_iterations"]

    # Initialize utilities
    U = {}
    for r in range(rows):
        for c in range(cols):
            if (r, c) in walls:
                continue
            if (r, c) in terminals:
                U[(r, c)] = terminals[(r, c)]
            else:
                U[(r, c)] = 0.0

    explanation_steps = []
    U_history = [dict(U)]

    explanation_steps.append({
        "type": "init",
        "text": f"Inițializăm U(s) = 0 pentru stările non-terminale. Stările terminale au U = recompensa lor. γ = {gamma}, P(succes) = {p_intended}"
    })

    # Value Iteration
    for iteration in range(num_iterations):
        U_new = dict(U)
        iteration_details = []

        for r in range(rows):
            for c in range(cols):
                if (r, c) in walls or (r, c) in terminals:
                    continue

                # Calculate expected utility for each action
                action_values = {}
                action_details = {}

                for action in ACTIONS:
                    transitions = calculate_transition_probs(r, c, action, rows, cols, walls, p_intended)
                    expected = 0.0
                    trans_parts = []

                    for (nr, nc), prob in transitions.items():
                        expected += prob * U[(nr, nc)]
                        trans_parts.append(f"{prob:.2f}×U({nr},{nc})={prob:.2f}×{U[(nr, nc)]:.2f}")

                    action_values[action] = expected
                    action_details[action] = " + ".join(trans_parts) + f" = {expected:.2f}"

                # Bellman update
                best_action = max(action_values, key=action_values.get)
                best_value = action_values[best_action]
                new_utility = living_reward + gamma * best_value
                U_new[(r, c)] = round(new_utility, 2)

                iteration_details.append({
                    "state": (r, c),
                    "action_values": action_values,
                    "action_details": action_details,
                    "best_action": best_action,
                    "best_value": best_value,
                    "new_utility": round(new_utility, 2),
                    "old_utility": U[(r, c)]
                })

        U = U_new
        U_history.append(dict(U))

        explanation_steps.append({
            "type": "iteration",
            "iteration_num": iteration + 1,
            "details": iteration_details,
            "utilities": dict(U)
        })

    # Extract policy
    policy = {}
    for r in range(rows):
        for c in range(cols):
            if (r, c) in walls or (r, c) in terminals:
                continue

            action_values = {}
            for action in ACTIONS:
                transitions = calculate_transition_probs(r, c, action, rows, cols, walls, p_intended)
                expected = sum(prob * U[(nr, nc)] for (nr, nc), prob in transitions.items())
                action_values[action] = expected

            best_action = max(action_values, key=action_values.get)
            policy[(r, c)] = best_action

    return {
        "U": U,
        "U_history": U_history,
        "policy": policy,
        "explanation_steps": explanation_steps
    }


# =============================================================================
# HTML BUILDERS
# =============================================================================

def build_grid_svg(instance, utilities=None, policy=None, show_rewards=True):
    """Generate SVG visualization of the grid."""
    rows = instance["rows"]
    cols = instance["cols"]
    walls = set(instance.get("walls", []))
    terminals = instance["terminals"]
    goal_pos = instance["goal_pos"]
    trap_pos = instance["trap_pos"]
    goal_icon = instance.get("goal_icon", "⭐")
    trap_icon = instance.get("trap_icon", "💀")
    naming_style = instance.get("naming_style", "coords")

    cell_size = 80
    padding = 20
    width = cols * cell_size + 2 * padding
    height = rows * cell_size + 2 * padding

    svg = []
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">')
    svg.append('<style>')
    svg.append('text { font-family: Arial, sans-serif; font-size: 11px; }')
    svg.append('.cell-name { font-size: 9px; fill: #666; }')
    svg.append('.utility { font-size: 12px; font-weight: bold; }')
    svg.append('.reward { font-size: 10px; }')
    svg.append('.icon { font-size: 20px; }')
    svg.append('.arrow { font-size: 18px; fill: #333; }')
    svg.append('</style>')

    for r in range(rows):
        for c in range(cols):
            x = padding + c * cell_size
            y = padding + r * cell_size

            # Cell color
            if (r, c) in walls:
                fill = "#555"
            elif (r, c) == goal_pos:
                fill = "#d4edda"
            elif (r, c) == trap_pos:
                fill = "#f8d7da"
            else:
                fill = "#ffffff"

            svg.append(f'<rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" fill="{fill}" stroke="#333" stroke-width="1"/>')

            if (r, c) in walls:
                svg.append(f'<text x="{x + cell_size/2}" y="{y + cell_size/2 + 5}" text-anchor="middle" fill="white">ZID</text>')
                continue

            # Cell name
            cell_name = get_cell_name(r, c, naming_style, rows, cols)
            svg.append(f'<text x="{x + 5}" y="{y + 12}" class="cell-name">{cell_name}</text>')

            # Icons for goal/trap
            if (r, c) == goal_pos:
                svg.append(f'<text x="{x + cell_size/2}" y="{y + 35}" text-anchor="middle" class="icon">{goal_icon}</text>')
                if show_rewards:
                    svg.append(f'<text x="{x + cell_size/2}" y="{y + 55}" text-anchor="middle" class="reward" fill="green">+{terminals[(r,c)]}</text>')
            elif (r, c) == trap_pos:
                svg.append(f'<text x="{x + cell_size/2}" y="{y + 35}" text-anchor="middle" class="icon">{trap_icon}</text>')
                if show_rewards:
                    svg.append(f'<text x="{x + cell_size/2}" y="{y + 55}" text-anchor="middle" class="reward" fill="red">{terminals[(r,c)]}</text>')
            else:
                # Show utility if provided
                if utilities and (r, c) in utilities:
                    svg.append(f'<text x="{x + cell_size/2}" y="{y + 40}" text-anchor="middle" class="utility">{utilities[(r,c)]:.2f}</text>')

                # Show policy arrow if provided
                if policy and (r, c) in policy:
                    arrow = ACTION_ARROWS.get(policy[(r, c)], "?")
                    svg.append(f'<text x="{x + cell_size/2}" y="{y + 60}" text-anchor="middle" class="arrow">{arrow}</text>')

    svg.append('</svg>')
    return "".join(svg)


def build_solution_explanation_html(solution, instance):
    """Build detailed explanation HTML."""
    lines = []
    naming_style = instance.get("naming_style", "coords")
    rows = instance["rows"]
    cols = instance["cols"]
    gamma = instance["gamma"]
    p_intended = instance["p_intended"]
    living_reward = instance["living_reward"]

    # Formula
    formula = random.choice(FORMULA_DISPLAYS)
    lines.append("<div style='padding: 0.75rem; background: #f8f9fa; border-radius: 6px; border-left: 3px solid #333; margin-bottom: 1rem;'>")
    lines.append(f"<p style='margin: 0 0 0.5rem 0;'><strong>Formula Bellman:</strong></p>")
    lines.append(f"<p style='margin: 0; text-align: center;'>{formula}</p>")
    lines.append(f"<p style='margin: 0.5rem 0 0 0; font-size: 0.9rem; color: #555;'>Unde: γ = {gamma}, R(s) = {living_reward} pentru stări non-terminale, P(succes) = {p_intended}</p>")
    lines.append("</div>")

    # Steps
    for step in solution["explanation_steps"]:
        if step["type"] == "init":
            lines.append(f"<p><em>{step['text']}</em></p>")
        elif step["type"] == "iteration":
            lines.append(f"<hr><h4>Iterația {step['iteration_num']}:</h4>")

            for detail in step["details"]:
                r, c = detail["state"]
                cell_name = get_cell_name(r, c, naming_style, rows, cols)
                lines.append(f"<p><strong>Starea {cell_name}:</strong></p>")
                lines.append("<ul>")

                for action in ACTIONS:
                    val = detail["action_values"][action]
                    action_name = ACTION_NAMES[action]
                    lines.append(f"<li>{action_name}: E[U] = {val:.2f}</li>")

                lines.append(f"<li><strong>Max = {detail['best_value']:.2f} ({ACTION_NAMES[detail['best_action']]})</strong></li>")
                lines.append(f"<li style='font-family: serif;'>U({cell_name}) = {living_reward} + {gamma} × {detail['best_value']:.2f} = <strong>{detail['new_utility']:.2f}</strong></li>")
                lines.append("</ul>")

    # Final utilities table
    lines.append("<hr><h4>Utilitățile finale:</h4>")
    lines.append('<table border="1" cellpadding="5" style="border-collapse: collapse;">')
    lines.append("<tr><th>Stare</th><th>U(s)</th></tr>")

    for (r, c), u in sorted(solution["U"].items()):
        cell_name = get_cell_name(r, c, naming_style, rows, cols)
        if (r, c) not in instance["terminals"] and (r, c) not in set(instance.get("walls", [])):
            lines.append(f"<tr><td>{cell_name}</td><td>{u:.2f}</td></tr>")

    lines.append("</table>")

    # Policy
    lines.append("<h4>Politica optimă:</h4>")
    lines.append("<ul>")
    for (r, c), action in sorted(solution["policy"].items()):
        cell_name = get_cell_name(r, c, naming_style, rows, cols)
        lines.append(f"<li><strong>{cell_name}</strong>: {ACTION_ARROWS[action]} {ACTION_NAMES[action]}</li>")
    lines.append("</ul>")

    return "".join(lines)


def build_statement_html(instance):
    """Build the problem statement HTML."""
    lines = []

    # Intro and story
    intro = random.choice(INTRO_VARIATIONS)
    lines.append(f"<p><em>{intro}</em></p>")
    lines.append(f"<p><strong>{instance['agent_name']}</strong>: {instance['story']}</p>")

    # Grid
    lines.append("<p><strong>Gridul:</strong></p>")
    lines.append(build_grid_svg(instance))

    # Legend
    lines.append(f"<p><small>Legendă: {instance['goal_icon']} = Goal (+{instance['goal_reward']}), "
                f"{instance['trap_icon']} = Trap ({instance['trap_reward']}), "
                f"R(non-terminal) = {instance['living_reward']}</small></p>")

    # Transition description
    p_side = (1.0 - instance["p_intended"]) / 2.0
    trans_desc = random.choice(TRANSITION_DESCRIPTIONS).format(
        p=instance["p_intended"],
        p_side=round(p_side, 2),
        p_percent=int(instance["p_intended"] * 100)
    )
    lines.append(f"<p><strong>Model de tranziție:</strong> {trans_desc}</p>")

    # Parameters
    lines.append(f"<p><strong>Parametri:</strong> γ = {instance['gamma']}</p>")

    # Formula
    lines.append("<div style='padding: 0.5rem 0.75rem; background: #f8f9fa; border-radius: 6px; border-left: 3px solid #333; margin: 0.5rem 0;'>")
    lines.append(f"<p style='margin: 0;'><strong>Formula:</strong> {instance['formula_display']}</p>")
    lines.append("</div>")

    # Question
    lines.append(f"<p><strong>Cerință:</strong> {instance['question_template']}</p>")

    return "".join(lines)


# =============================================================================
# MAIN GENERATOR
# =============================================================================

def generate_value_iteration_instance(difficulty="medium"):
    """
    Generate a completely randomized Value Iteration instance.

    Dificultate:
    - easy: grid mic (2x2, 2x3), 1-2 iterații, fără ziduri
    - medium: grid mediu (2x3, 3x3), 2-3 iterații, 0-1 ziduri
    - hard: grid mare (3x4, 4x3, 4x4), 3-4 iterații, 1-2 ziduri
    """
    # Choose theme
    theme_key = random.choice(list(THEMES.keys()))
    theme = THEMES[theme_key]

    agent_name = random.choice(theme["names"])
    goal_icon, goal_name = random.choice(theme["goals"])
    trap_icon, trap_name = random.choice(theme["traps"])
    story_template = random.choice(theme["stories"])

    # Grid based on difficulty
    if difficulty == "easy":
        grid_options = [(2, 2), (2, 3)]
        iter_range = (1, 2)
        wall_options = [0]
    elif difficulty == "hard":
        grid_options = [(3, 4), (4, 3), (4, 4), (3, 5)]
        iter_range = (3, 4)
        wall_options = [1, 1, 2]
    else:  # medium
        grid_options = [(2, 3), (3, 2), (3, 3), (2, 4)]
        iter_range = (2, 3)
        wall_options = [0, 0, 1]

    rows, cols = random.choice(grid_options)
    total_cells = rows * cols

    # Naming style
    naming_style = random.choice(CELL_NAMING_STYLES)

    # Place goal and trap randomly
    all_positions = [(r, c) for r in range(rows) for c in range(cols)]
    random.shuffle(all_positions)
    goal_pos = all_positions[0]
    trap_pos = all_positions[1]

    # Walls based on difficulty
    num_walls = random.choice(wall_options) if total_cells > 4 else 0
    walls = []
    available_for_walls = [p for p in all_positions[2:] if p != goal_pos and p != trap_pos]
    if num_walls > 0 and len(available_for_walls) >= num_walls:
        walls = random.sample(available_for_walls, num_walls)

    # Start position (for story)
    available_starts = [p for p in all_positions if p != goal_pos and p != trap_pos and p not in walls]
    start_pos = random.choice(available_starts) if available_starts else all_positions[2]
    start_name = get_cell_name(start_pos[0], start_pos[1], naming_style, rows, cols)

    # Rewards
    goal_reward, trap_reward = random.choice(REWARD_PAIRS)
    living_reward = random.choice(LIVING_REWARDS)

    # Parameters
    gamma = random.choice(GAMMA_VALUES)
    p_intended = random.choice(P_INTENDED_VALUES)
    num_iterations = random.randint(*iter_range)

    # Templates
    question_template = random.choice(QUESTION_TEMPLATES).format(num_iter=num_iterations)
    formula_display = random.choice(FORMULA_DISPLAYS)

    # Build story
    story = story_template.format(
        icon=theme["icon"],
        goal=f"{goal_icon} ({goal_name})",
        trap=f"{trap_icon} ({trap_name})",
        start=start_name
    )

    # Terminals
    terminals = {
        goal_pos: goal_reward,
        trap_pos: trap_reward
    }

    return {
        "theme_key": theme_key,
        "agent_name": agent_name,
        "goal_icon": goal_icon,
        "goal_name": goal_name,
        "trap_icon": trap_icon,
        "trap_name": trap_name,
        "story": story,
        "rows": rows,
        "cols": cols,
        "goal_pos": goal_pos,
        "trap_pos": trap_pos,
        "walls": walls,
        "terminals": terminals,
        "goal_reward": goal_reward,
        "trap_reward": trap_reward,
        "living_reward": living_reward,
        "gamma": gamma,
        "p_intended": p_intended,
        "num_iterations": num_iterations,
        "naming_style": naming_style,
        "question_template": question_template,
        "formula_display": formula_display,
        "start_pos": start_pos
    }


# =============================================================================
# MAIN QUESTION CREATOR
# =============================================================================

def create_value_iteration_question_data(difficulty="medium"):
    """Create complete Value Iteration question data."""
    instance = generate_value_iteration_instance(difficulty=difficulty)
    solution = solve_value_iteration(instance)

    statement_html = build_statement_html(instance)
    solution_explanation = build_solution_explanation_html(solution, instance)

    # Solution text
    policy_parts = []
    for (r, c), action in sorted(solution["policy"].items()):
        cell_name = get_cell_name(r, c, instance["naming_style"], instance["rows"], instance["cols"])
        policy_parts.append(f"{cell_name}→{ACTION_ARROWS[action]}")

    solution_text = f"Politica optimă: {', '.join(policy_parts)}"

    return {
        "type": "value_iteration",
        "rows": instance["rows"],
        "cols": instance["cols"],
        "walls": instance["walls"],
        "terminals": {f"{r},{c}": v for (r, c), v in instance["terminals"].items()},
        "goal_pos": instance["goal_pos"],
        "trap_pos": instance["trap_pos"],
        "living_reward": instance["living_reward"],
        "gamma": instance["gamma"],
        "p_intended": instance["p_intended"],
        "num_iterations": instance["num_iterations"],
        "naming_style": instance["naming_style"],
        "U_solution": {f"{r},{c}": v for (r, c), v in solution["U"].items()},
        "policy_solution": {f"{r},{c}": v for (r, c), v in solution["policy"].items()},
        "statement_html": statement_html,
        "solution_text": solution_text,
        "solution_explanation": solution_explanation,
    }


# =============================================================================
# EVALUATION FUNCTION
# =============================================================================

def evaluate_value_iteration_answer(question_data, user_utilities, user_policy):
    """
    Evaluate user's answer.
    60% for utilities (with tolerance)
    40% for correct policy
    """
    correct_U = question_data["U_solution"]
    correct_policy = question_data["policy_solution"]
    walls = question_data["walls"]
    terminals_keys = set(question_data["terminals"].keys())
    walls_keys = set(f"{w[0]},{w[1]}" for w in walls)

    rows = question_data["rows"]
    cols = question_data["cols"]

    # Evaluate utilities (60%)
    total_u_cells = 0
    correct_u_cells = 0
    tolerance = 0.15

    for r in range(rows):
        for c in range(cols):
            key = f"{r},{c}"
            if key in terminals_keys or key in walls_keys:
                continue

            total_u_cells += 1
            user_val = user_utilities.get(key, 0)
            correct_val = correct_U.get(key, 0)

            if abs(user_val - correct_val) <= tolerance:
                correct_u_cells += 1

    u_score = (correct_u_cells / total_u_cells * 60) if total_u_cells > 0 else 60

    # Evaluate policy (40%)
    total_policy = 0
    correct_policy_count = 0

    for r in range(rows):
        for c in range(cols):
            key = f"{r},{c}"
            if key in terminals_keys or key in walls_keys:
                continue

            total_policy += 1
            user_action = user_policy.get(key, "")
            correct_action = correct_policy.get(key, "")

            if user_action == correct_action:
                correct_policy_count += 1

    policy_score = (correct_policy_count / total_policy * 40) if total_policy > 0 else 40

    return int(u_score + policy_score)
