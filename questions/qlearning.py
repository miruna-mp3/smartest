
import random

# =============================================================================
# THEMES - Different stories for variety
# =============================================================================

THEMES = {
    "robot": {
        "icon": "🤖",
        "names": ["Robotul de depozit", "Robotul curățător", "Asistentul automat", "RoboHelper", "AutoBot"],
        "stories": [
            "Un robot de depozit {icon} pornește din poziția <b>{start}</b> și trebuie să învețe cel mai scurt drum către {goal}. Pe traseu trebuie să evite {trap} care îi poate cauza daune. Folosind algoritmul Q-learning, robotul explorează mediul și învață din experiență care sunt cele mai bune acțiuni în fiecare stare.",
            "Robotul {icon} se află inițial în starea <b>{start}</b>. Misiunea sa: să ajungă la stația de încărcare {goal} evitând zonele periculoase cu {trap}. Prin încercare și eroare (trial and error), robotul trebuie să descopere politica optimă de navigare.",
            "În depozitul automatizat, robotul {icon} începe din locația <b>{start}</b>. Obiectivul este să colecteze {goal} navigând prin grid, dar atenție: {trap} poate opri misiunea! Agentul folosește Q-learning pentru a învăța valorile optime ale acțiunilor.",
            "Fabrica inteligentă: robotul {icon} pornește din <b>{start}</b> și trebuie să găsească ruta optimă către {goal}. Obstacolele {trap} sunt periculoase și trebuie evitate. Algoritmul Q-learning ajută robotul să învețe din experiențele anterioare.",
            "Misiune de livrare: robotul {icon} pleacă din punctul <b>{start}</b> cu destinația {goal}. Pe drum, {trap} reprezintă pericole ce trebuie ocolite. Folosind recompense și penalizări, robotul învață strategia optimă de deplasare."
        ],
        "goals": [("📦", "pachet"), ("🔋", "încărcare"), ("⭐", "țintă"), ("🎯", "destinație"), ("💡", "senzor")],
        "traps": [("🚫", "zonă interzisă"), ("⚡", "șoc electric"), ("🕳️", "groapă"), ("🔧", "defect"), ("💥", "coliziune")]
    },
    "mouse": {
        "icon": "🐭",
        "names": ["Șoricelul flămând", "Micul explorator", "Jerry", "Ronțăilă", "Șoarecele isteț"],
        "stories": [
            "Un șoricel flămând {icon} se află în bucătărie, pornind din <b>{start}</b>. Obiectivul său este să ajungă la {goal}, dar trebuie să evite cu orice preț {trap}! Folosind Q-learning, șoricelul învață din fiecare mișcare ce strategii funcționează cel mai bine.",
            "În labirintul bucătăriei, șoricelul {icon} începe aventura din poziția <b>{start}</b>. Visul său: să ajungă la delicioasa {goal}. Coșmarul: să fie prins de {trap}. Ajută-l să învețe politica optimă de navigare prin grid!",
            "Șoricelul {icon} explorează o nouă bucătărie, pornind din <b>{start}</b>. Undeva în grid se află {goal} - o recompensă irezistibilă. Dar atenție: {trap} pândește! Algoritmul Q-learning îl va ajuta să găsească drumul cel mai sigur.",
            "Aventura lui Jerry {icon}: pleacă din <b>{start}</b> în căutarea lui {goal}. Pe traseu, {trap} reprezintă un pericol mortal. Prin învățare prin întărire (reinforcement learning), șoricelul nostru va descoperi strategia perfectă.",
            "Misiunea șoricelului {icon}: pornind din starea <b>{start}</b>, trebuie să ajungă la {goal} evitând {trap}. Fiecare acțiune aduce o recompensă sau o penalizare, iar șoricelul învață din experiență care este calea optimă."
        ],
        "goals": [("🧀", "brânză"), ("🍪", "biscuiți"), ("🥜", "alune"), ("🍞", "pâine"), ("🥧", "plăcintă")],
        "traps": [("🐱", "pisică"), ("🪤", "capcană"), ("🦉", "bufniță"), ("🐍", "șarpe"), ("🧹", "mătură")]
    },
    "mars": {
        "icon": "🚀",
        "names": ["Roverul Curiosity", "Exploratorul Marțian", "Mars Bot", "Perseverance", "Spirit"],
        "stories": [
            "Roverul marțian {icon} a aterizat în poziția <b>{start}</b> pe suprafața Planetei Roșii. Misiunea sa: să colecteze {goal} pentru analiză științifică. Trebuie să evite {trap} care ar putea avaria echipamentul. Folosind Q-learning, roverul învață să navigheze terenul ostil.",
            "Pe Marte, roverul {icon} pornește explorarea din <b>{start}</b>. NASA a identificat {goal} ca obiectiv principal, dar senzorii au detectat și {trap} în zonă. Algoritmul de învățare prin întărire ghidează deciziile roverului.",
            "Sol 847: Roverul {icon} se află în locația <b>{start}</b>. Centrul de comandă a stabilit că trebuie să ajungă la {goal}. Atenție: {trap} a fost detectat în apropiere! Roverul folosește experiența acumulată pentru a determina traiectoria optimă.",
            "Misiune pe Marte: roverul {icon} inițiază secvența de explorare din punctul <b>{start}</b>. Obiectiv: {goal}. Pericole identificate: {trap}. Sistemul de Q-learning procesează observațiile și calculează acțiunile optime.",
            "Expeditie marțiană: {icon} pleacă din <b>{start}</b> către {goal}. Terenul accidentat include zone periculoase cu {trap}. Inteligența artificială a roverului învață din fiecare pas care sunt cele mai sigure manevre."
        ],
        "goals": [("🪨", "mostră rocă"), ("🏁", "bază"), ("📡", "antenă"), ("🔬", "laborator"), ("⛽", "combustibil")],
        "traps": [("🕳️", "crater"), ("🌪️", "furtună"), ("☄️", "meteorit"), ("🏜️", "nisip mobil"), ("❄️", "îngheț")]
    },
    "game": {
        "icon": "🎮",
        "names": ["Hero Quest", "Pixel Adventure", "Dungeon Explorer", "Knight Runner", "Quest Master"],
        "stories": [
            "Nivelul începe! Eroul {icon} apare în poziția <b>{start}</b> pe hartă. Misiunea: să colecteze {goal} pentru a avansa la următorul nivel. Dar atenție la {trap} - dacă îl atingi, pierzi o viață! Folosește strategia Q-learning pentru a găsi drumul optim.",
            "Bine ai venit în dungeon! Personajul tău {icon} pornește din <b>{start}</b>. Premiul {goal} te așteaptă, dar {trap} blochează multe căi. Învață din fiecare mișcare pentru a descoperi strategia câștigătoare!",
            "Quest nou: eroul {icon} spawn-ează în <b>{start}</b>. Obiectiv: {goal}. Obstacol: {trap}. Fiecare acțiune are consecințe - recompense pentru progres, penalizări pentru greșeli. Algoritmul Q-learning te ajută să găsești soluția.",
            "Aventură RPG: cavalereul {icon} începe călătoria din <b>{start}</b>. Comoara {goal} îl așteaptă, dar drumul e plin de {trap}. Prin explorare și învățare, eroul nostru va descoperi politica optimă de navigare.",
            "Level up challenge: {icon} pornește din <b>{start}</b> cu misiunea de a ajunge la {goal}. Evită {trap} și colectează recompense maxime! Algoritmul de învățare prin întărire calculează cele mai bune mișcări."
        ],
        "goals": [("⭐", "stea"), ("💎", "diamant"), ("🏆", "trofeu"), ("🗝️", "cheie"), ("💰", "comoară")],
        "traps": [("👾", "monstru"), ("🔥", "foc"), ("💀", "capcană mortală"), ("🦇", "liliac"), ("🕷️", "păianjen")]
    },
    "submarine": {
        "icon": "🛟",
        "names": ["Submarinul galben", "Nautilus", "Deep Explorer", "Căpitanul Nemo", "Aquanaut", "Scafandrul"],
        "stories": [
            "Submarinul {icon} coboară în adâncuri pornind din poziția <b>{start}</b>. Misiunea: să recupereze {goal} de pe fundul oceanului. Dar în apele întunecate pândește {trap}! Folosind Q-learning, submarinul învață să navigheze în siguranță.",
            "Expediție subacvatică: {icon} pleacă din <b>{start}</b> în căutarea lui {goal}. Echipajul trebuie să evite {trap} pentru a supraviețui. Algoritmul de învățare prin întărire ghidează fiecare decizie de navigare.",
            "În adâncurile oceanului, submarinul {icon} pornește din <b>{start}</b>. Senzorii au detectat {goal} în zonă, dar și prezența lui {trap}. Sistemul AI calculează traiectoria optimă folosind experiențele anterioare.",
            "Căpitanul Nemo {icon} inițiază coborârea din punctul <b>{start}</b>. Comoara legendară {goal} se află undeva în grid, dar {trap} păzește apele. Q-learning ajută la determinarea celei mai sigure rute.",
            "Misiune de salvare subacvatică: {icon} pornește din <b>{start}</b> pentru a ajunge la {goal}. Curenții periculoși și {trap} fac navigarea dificilă. Agentul învață din fiecare mișcare care sunt acțiunile optime."
        ],
        "goals": [("🦪", "perlă"), ("🗝️", "cheie veche"), ("📦", "cufăr"), ("🏺", "amforă"), ("💎", "cristal"), ("🔱", "trident"), ("⚓", "ancoră de aur"), ("🧜", "statuie")],
        "traps": [("🦈", "rechin"), ("🐙", "caracatiță"), ("🌊", "curent"), ("🪸", "corali tăioși"), ("💀", "epavă"), ("🫧", "bulă de gaz"), ("🐚", "scoică gigant"), ("🦑", "calmar")]
    },
    "space": {
        "icon": "👨‍🚀",
        "names": ["Astronautul", "Space Explorer", "Cosmonaut", "Star Walker", "Căpitanul stelar", "Navigatorul cosmic"],
        "stories": [
            "Astronautul {icon} pornește misiunea spațială din sectorul <b>{start}</b>. Obiectivul: să ajungă la {goal} navigând prin câmpul de asteroizi. Pericolul {trap} amenință misiunea! Q-learning ajută la calcularea traiectoriei optime.",
            "În vastitatea cosmosului, nava {icon} pleacă din poziția <b>{start}</b> către {goal}. Senzorii au detectat {trap} în apropiere. Sistemul de navigație folosește învățarea prin întărire pentru a evita pericolele.",
            "Misiune NASA: astronautul {icon} decolează din <b>{start}</b> cu destinația {goal}. Spațiul cosmic e plin de pericole precum {trap}. Algoritmul Q-learning procesează datele și determină manevrele optime.",
            "Explorare galactică: {icon} pornește din sectorul <b>{start}</b>. Undeva în grid se află {goal}, dar {trap} blochează unele rute. Inteligența artificială a navei învață din experiență care sunt deciziile corecte.",
            "Ultima frontieră: {icon} lansează expediția din <b>{start}</b>. Ținta: {goal}. Obstacole: {trap}. Folosind recompense și penalizări, sistemul de navigație învață politica optimă de zbor."
        ],
        "goals": [("🌟", "stea"), ("🪐", "planetă"), ("☄️", "cometă"), ("🛸", "stație"), ("🌙", "lună"), ("💫", "pulsar"), ("🔭", "telescop"), ("🛰️", "satelit")],
        "traps": [("☀️", "radiație solară"), ("🕳️", "gaură neagră"), ("💥", "supernovă"), ("🪨", "asteroid"), ("👾", "alien"), ("🌀", "vortex"), ("❄️", "vid glacial"), ("⚡", "furtună magnetică")]
    },
    "forest": {
        "icon": "🦊",
        "names": ["Vulpea isteață", "Forest Runner", "Pădurarul", "Veverița", "Căprioara", "Iepurașul"],
        "stories": [
            "Vulpea {icon} se trezește în poiana <b>{start}</b> și pornește în căutare de hrană. Undeva în pădure se află {goal}, dar trebuie să evite {trap}! Prin Q-learning, vulpea învață care sunt potecile cele mai sigure.",
            "În pădurea adâncă, {icon} pleacă din <b>{start}</b> cu misiunea de a găsi {goal}. Pe drum, {trap} reprezintă un pericol constant. Algoritmul de învățare prin întărire ghidează fiecare pas al animalului.",
            "Aventură în codru: {icon} pornește din <b>{start}</b> către {goal}. Pădurea e plină de pericole ca {trap}, dar și de oportunități. Folosind experiența acumulată, agentul învață strategia optimă de supraviețuire.",
            "Dimineața în pădure: {icon} iese din vizuina sa <b>{start}</b> și pleacă după {goal}. Trebuie să fie atent la {trap} care pândește printre copaci. Q-learning ajută la găsirea drumului cel mai sigur.",
            "Povestea pădurii: {icon} începe călătoria din <b>{start}</b>. Ținta: delicioasa {goal}. Pericolul: {trap}. Prin încercare și eroare, micuțul explorator învață care sunt cele mai bune decizii în fiecare situație."
        ],
        "goals": [("🍄", "ciupercă"), ("🫐", "afine"), ("🥜", "ghindă"), ("🍯", "miere"), ("🪹", "cuib"), ("🌰", "castană"), ("🍎", "măr"), ("💐", "flori")],
        "traps": [("🐺", "lup"), ("🦅", "vultur"), ("🐻", "urs"), ("🦉", "bufniță"), ("🪵", "trunchi căzut"), ("🕸️", "pânză"), ("🌧️", "furtună"), ("❄️", "ger")]
    }
}

# =============================================================================
# PARAMETERS WITH VARIATION
# =============================================================================

# Reward pairs (goal_reward, trap_reward) - balanced and interesting combinations
REWARD_PAIRS = [
    # Mici, echilibrate
    (5, -5),
    (10, -10),
    (10, -5),
    (15, -10),
    (20, -10),
    (20, -20),
    # Medii, echilibrate
    (50, -25),
    (50, -50),
    (50, -30),
    (75, -50),
    (100, -50),
    (100, -75),
    (100, -100),
    # Mari, echilibrate
    (150, -100),
    (200, -100),
    (200, -150),
    # Asimetrice interesante (goal mult mai mare)
    (100, -10),
    (100, -25),
    (50, -10),
    # Asimetrice interesante (trap mult mai mare ca penalizare)
    (20, -50),
    (30, -75),
    (50, -100),
    # Extreme dar echilibrate
    (500, -500),
    (1000, -1000),
]

# Step rewards with more variation
STEP_REWARDS = [-5, -3, -2, -1, -0.5, -0.1, 0, 0.5, 1, 2]

# Extended grid sizes
GRID_SIZES = [
    (2, 2), (2, 3), (2, 4), (2, 5), (2, 6),
    (3, 2), (3, 3), (3, 4), (3, 5),
    (4, 2), (4, 3), (4, 4), (4, 5),
    (5, 2), (5, 3), (5, 4),
    (6, 2), (6, 3)
]

# Extended alpha and gamma values
ALPHA_VALUES = [0.01, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.6, 0.7, 0.75, 0.8, 0.9, 1.0]
GAMMA_VALUES = [0.0, 0.05, 0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 0.99, 1.0]

# Extended observations range
NUM_OBSERVATIONS_RANGE = (3, 12)

# Action styles for variety
ACTION_STYLES = [
    {"names": ["Sus", "Jos", "Stânga", "Dreapta"], "short": ["S", "J", "St", "Dr"]},
    {"names": ["Nord", "Sud", "Vest", "Est"], "short": ["N", "S", "V", "E"]},
    {"names": ["Up", "Down", "Left", "Right"], "short": ["U", "D", "L", "R"]},
    {"names": ["Forward", "Back", "Left", "Right"], "short": ["W", "S", "A", "D"]},
    {"names": ["Înainte", "Înapoi", "Stânga", "Dreapta"], "short": ["În", "Îp", "St", "Dr"]},
    {"names": ["North", "South", "West", "East"], "short": ["N", "S", "W", "E"]},
    {"names": ["Amonte", "Aval", "Babord", "Tribord"], "short": ["Am", "Av", "Bb", "Tr"]},
    {"names": ["↑", "↓", "←", "→"], "short": ["↑", "↓", "←", "→"]},
    {"names": ["⬆", "⬇", "⬅", "➡"], "short": ["⬆", "⬇", "⬅", "➡"]},
    {"names": ["△", "▽", "◁", "▷"], "short": ["△", "▽", "◁", "▷"]}
]

# State naming styles
STATE_NAMING_STYLES = [
    "letters_upper",      # A, B, C, D
    "letters_lower",      # a, b, c, d
    "numbers",            # S0, S1, S2
    "numbers_simple",     # 0, 1, 2, 3
    "coords",             # (0,0), (0,1)
    "coords_rc",          # R0C0, R0C1
    "names_ro",           # Denumiri românești
    "names_fantasy",      # Denumiri fantasy
    "names_scifi",        # Denumiri sci-fi
    "greek",              # α, β, γ, δ
    "roman",              # I, II, III, IV
    "phonetic"            # Alpha, Bravo, Charlie
]

# Location names for state naming
STATE_NAMES_RO = [
    "Start", "Hol", "Cameră", "Coridor", "Ieșire", "Depozit",
    "Birou", "Lift", "Scări", "Parcare", "Recepție", "Cantină",
    "Bibliotecă", "Laborator", "Atelier", "Magazie", "Terasă", "Subsol",
    "Etaj", "Acoperiș", "Curte", "Grădină", "Garaj", "Pivniță",
    "Bucătărie", "Sufragerie", "Dormitor", "Balcon", "Pod", "Debara",
    "Cămară", "Oficiu", "Vestiar", "Sală", "Holul", "Intrare"
]

STATE_NAMES_FANTASY = [
    "Tărâm", "Castel", "Pădure", "Peșteră", "Turn", "Templu",
    "Mlaștină", "Deșert", "Munte", "Vale", "Râu", "Lac",
    "Sat", "Oraș", "Piață", "Port", "Drum", "Punte",
    "Altar", "Criptă", "Ruine", "Grotă", "Izvor", "Poiană"
]

STATE_NAMES_SCIFI = [
    "Bridge", "Engine", "Cargo", "Airlock", "Hangar", "Lab",
    "Quarters", "Medbay", "Armory", "Core", "Deck", "Hub",
    "Station", "Module", "Pod", "Bay", "Chamber", "Sector"
]

PHONETIC_ALPHABET = [
    "Alpha", "Bravo", "Charlie", "Delta", "Echo", "Foxtrot",
    "Golf", "Hotel", "India", "Juliet", "Kilo", "Lima",
    "Mike", "November", "Oscar", "Papa", "Quebec", "Romeo",
    "Sierra", "Tango", "Uniform", "Victor", "Whiskey", "X-ray"
]

GREEK_LETTERS = ["α", "β", "γ", "δ", "ε", "ζ", "η", "θ", "ι", "κ", "λ", "μ", "ν", "ξ", "ο", "π", "ρ", "σ", "τ", "υ"]

ROMAN_NUMERALS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX"]

# Question templates for variety
QUESTION_TEMPLATES = [
    "Calculează valorile Q după procesarea tuturor observațiilor și determină politica optimă pentru fiecare stare.",
    "Aplică algoritmul Q-learning pe observațiile date. Care sunt valorile Q finale și ce acțiune ar trebui să aleagă agentul în fiecare stare?",
    "Folosind formula Q-learning, actualizează tabelul Q și identifică politica optimă.",
    "Procesează observațiile în ordine și completează tabelul Q. Care este strategia optimă rezultată?",
    "Calculează pas cu pas valorile Q și determină cea mai bună acțiune pentru fiecare stare.",
    "Aplică algoritmul de învățare Q-learning și găsește politica optimă a agentului."
]

# Default actions (used for backwards compatibility)
ACTIONS = ["N", "S", "E", "W"]
ACTION_NAMES = {"N": "Nord", "S": "Sud", "E": "Est", "W": "Vest"}


# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def get_state_names(rows, cols, style):
    """Generate state names based on naming style."""
    total = rows * cols

    if style == "letters_upper":
        return [chr(65 + i) for i in range(min(total, 26))]
    elif style == "letters_lower":
        return [chr(97 + i) for i in range(min(total, 26))]
    elif style == "numbers":
        return [f"S{i}" for i in range(total)]
    elif style == "numbers_simple":
        return [str(i) for i in range(total)]
    elif style == "coords":
        names = []
        for r in range(rows):
            for c in range(cols):
                names.append(f"({r},{c})")
        return names
    elif style == "coords_rc":
        names = []
        for r in range(rows):
            for c in range(cols):
                names.append(f"R{r}C{c}")
        return names
    elif style == "names_ro":
        return STATE_NAMES_RO[:total]
    elif style == "names_fantasy":
        return STATE_NAMES_FANTASY[:total]
    elif style == "names_scifi":
        return STATE_NAMES_SCIFI[:total]
    elif style == "greek":
        return GREEK_LETTERS[:total]
    elif style == "roman":
        return ROMAN_NUMERALS[:total]
    elif style == "phonetic":
        return PHONETIC_ALPHABET[:total]
    else:
        # Default to letters
        return [chr(65 + i) for i in range(min(total, 26))]


def get_action_style():
    """Get a random action style."""
    style = random.choice(ACTION_STYLES)
    actions = style["short"]
    action_names = dict(zip(actions, style["names"]))
    return actions, action_names


def get_next_state_idx(s_idx, action_idx, rows, cols):
    """Calculate next state index based on action index and grid layout.
    Action indices: 0=Up/North, 1=Down/South, 2=Left/West, 3=Right/East
    """
    row = s_idx // cols
    col = s_idx % cols

    if action_idx == 0:  # Up/North
        new_row = max(0, row - 1)
        new_col = col
    elif action_idx == 1:  # Down/South
        new_row = min(rows - 1, row + 1)
        new_col = col
    elif action_idx == 2:  # Left/West
        new_row = row
        new_col = max(0, col - 1)
    elif action_idx == 3:  # Right/East
        new_row = row
        new_col = min(cols - 1, col + 1)
    else:
        new_row, new_col = row, col

    return new_row * cols + new_col


def generate_valid_observations(states, actions, goal_idx, trap_idx, goal_reward, trap_reward, step_reward, num_obs, rows, cols):
    """Generate valid observations with various patterns."""
    observations = []
    total_states = len(states)

    # Ensure at least one observation reaches the goal
    possible_from_goal = []
    for action_idx, action in enumerate(actions):
        for s_idx in range(total_states):
            if s_idx != goal_idx and s_idx != trap_idx:
                next_idx = get_next_state_idx(s_idx, action_idx, rows, cols)
                if next_idx == goal_idx:
                    possible_from_goal.append((s_idx, action, action_idx))

    if possible_from_goal:
        s_idx, action, _ = random.choice(possible_from_goal)
        observations.append({
            "state": states[s_idx],
            "action": action,
            "next_state": states[goal_idx],
            "reward": goal_reward,
            "state_idx": s_idx,
            "next_state_idx": goal_idx
        })

    # Ensure at least one observation reaches the trap
    possible_from_trap = []
    for action_idx, action in enumerate(actions):
        for s_idx in range(total_states):
            if s_idx != goal_idx and s_idx != trap_idx:
                next_idx = get_next_state_idx(s_idx, action_idx, rows, cols)
                if next_idx == trap_idx:
                    possible_from_trap.append((s_idx, action, action_idx))

    if possible_from_trap:
        s_idx, action, _ = random.choice(possible_from_trap)
        observations.append({
            "state": states[s_idx],
            "action": action,
            "next_state": states[trap_idx],
            "reward": trap_reward,
            "state_idx": s_idx,
            "next_state_idx": trap_idx
        })

    # Generate remaining observations with variety
    remaining = num_obs - len(observations)

    # Decide on observation patterns
    patterns = ["random", "wall_hit", "repeated"]
    pattern_weights = [0.6, 0.2, 0.2]

    for _ in range(remaining):
        pattern = random.choices(patterns, weights=pattern_weights)[0]

        if pattern == "wall_hit" and total_states > 2:
            # Agent hits wall - stays in same state
            # Find edge states
            edge_states = []
            for s_idx in range(total_states):
                if s_idx == goal_idx or s_idx == trap_idx:
                    continue
                row = s_idx // cols
                col = s_idx % cols
                # Check if on edge
                if row == 0 or row == rows - 1 or col == 0 or col == cols - 1:
                    edge_states.append(s_idx)

            if edge_states:
                s_idx = random.choice(edge_states)
                row = s_idx // cols
                col = s_idx % cols
                # Pick action that hits wall
                wall_actions = []
                if row == 0:
                    wall_actions.append(0)  # North
                if row == rows - 1:
                    wall_actions.append(1)  # South
                if col == 0:
                    wall_actions.append(2)  # West
                if col == cols - 1:
                    wall_actions.append(3)  # East

                if wall_actions:
                    action_idx = random.choice(wall_actions)
                    observations.append({
                        "state": states[s_idx],
                        "action": actions[action_idx],
                        "next_state": states[s_idx],  # Same state!
                        "reward": step_reward,
                        "state_idx": s_idx,
                        "next_state_idx": s_idx
                    })
                    continue

        if pattern == "repeated" and observations:
            # Repeat an existing observation (tests if student applies formula correctly)
            obs_to_repeat = random.choice(observations)
            observations.append(dict(obs_to_repeat))
            continue

        # Default: random observation
        s_idx = random.randint(0, total_states - 1)
        attempts = 0
        while (s_idx == goal_idx or s_idx == trap_idx) and attempts < 10:
            s_idx = random.randint(0, total_states - 1)
            attempts += 1

        if s_idx == goal_idx or s_idx == trap_idx:
            s_idx = 0 if goal_idx != 0 and trap_idx != 0 else 1

        action_idx = random.randint(0, len(actions) - 1)
        next_idx = get_next_state_idx(s_idx, action_idx, rows, cols)

        # Determine reward
        if next_idx == goal_idx:
            reward = goal_reward
        elif next_idx == trap_idx:
            reward = trap_reward
        else:
            reward = step_reward

        observations.append({
            "state": states[s_idx],
            "action": actions[action_idx],
            "next_state": states[next_idx],
            "reward": reward,
            "state_idx": s_idx,
            "next_state_idx": next_idx
        })

    # Shuffle observations
    random.shuffle(observations)
    return observations


def generate_qlearning_instance(difficulty="medium"):
    """
    Generate a completely randomized Q-learning instance.

    Dificultate:
    - easy: grid mic (2x2, 2x3), 3-5 observații
    - medium: grid mediu (2x3, 3x3), 4-8 observații
    - hard: grid mare (3x4, 4x3, 4x4), 6-12 observații
    """
    # Choose theme randomly
    theme_key = random.choice(list(THEMES.keys()))
    theme = THEMES[theme_key]

    # Choose variants from theme
    agent_name = random.choice(theme["names"])
    goal_icon, goal_name = random.choice(theme["goals"])
    trap_icon, trap_name = random.choice(theme["traps"])
    story_template = random.choice(theme["stories"])

    # Grid size based on difficulty
    if difficulty == "easy":
        grid_options = [(2, 2), (2, 3)]
        obs_range = (3, 5)
    elif difficulty == "hard":
        grid_options = [(3, 4), (4, 3), (4, 4), (3, 5), (4, 5)]
        obs_range = (6, 12)
    else:  # medium
        grid_options = [(2, 3), (3, 2), (3, 3), (2, 4)]
        obs_range = (4, 8)

    rows, cols = random.choice(grid_options)
    total_states = rows * cols

    # State naming style random
    naming_style = random.choice(STATE_NAMING_STYLES)
    states = get_state_names(rows, cols, naming_style)

    # If we don't have enough state names, fall back to letters
    if len(states) < total_states:
        states = [chr(65 + i) for i in range(total_states)]

    # Action style random
    actions, action_names = get_action_style()

    # Positions for goal and trap (random, not fixed!)
    all_positions = list(range(total_states))
    random.shuffle(all_positions)
    goal_idx = all_positions[0]
    trap_idx = all_positions[1]

    # Rewards from paired values
    goal_reward, trap_reward = random.choice(REWARD_PAIRS)
    step_reward = random.choice(STEP_REWARDS)

    # Alpha, gamma random
    alpha = random.choice(ALPHA_VALUES)
    gamma = random.choice(GAMMA_VALUES)

    # Number of observations based on difficulty
    num_obs = random.randint(*obs_range)

    # Generate observations
    observations = generate_valid_observations(
        states, actions, goal_idx, trap_idx,
        goal_reward, trap_reward, step_reward,
        num_obs, rows, cols
    )

    # Question template random
    question_template = random.choice(QUESTION_TEMPLATES)

    # Pick a start state (any state that's not goal or trap)
    available_starts = [i for i in range(total_states) if i != goal_idx and i != trap_idx]
    start_idx = random.choice(available_starts) if available_starts else 0

    # Build story
    story = story_template.format(
        icon=theme["icon"],
        goal=f"{goal_icon} ({goal_name})",
        trap=f"{trap_icon} ({trap_name})",
        start=states[start_idx]
    )

    return {
        "theme_key": theme_key,
        "theme_icon": theme["icon"],
        "agent_name": agent_name,
        "goal_icon": goal_icon,
        "goal_name": goal_name,
        "trap_icon": trap_icon,
        "trap_name": trap_name,
        "story": story,
        "rows": rows,
        "cols": cols,
        "states": states,
        "actions": actions,
        "action_names": action_names,
        "goal_idx": goal_idx,
        "trap_idx": trap_idx,
        "goal_state": states[goal_idx],
        "trap_state": states[trap_idx],
        "goal_reward": goal_reward,
        "trap_reward": trap_reward,
        "step_reward": step_reward,
        "alpha": alpha,
        "gamma": gamma,
        "observations": observations,
        "question_template": question_template,
        "naming_style": naming_style,
        "formula_display": "<span style='font-family: serif; font-size: 1.1em;'>Q(s,a) ← Q(s,a) + α[R + γ · max<sub>a'</sub> Q(s',a') − Q(s,a)]</span>"
    }


# =============================================================================
# Q-LEARNING SOLVER
# =============================================================================

def solve_qlearning(instance):
    """
    Solve Q-learning problem.
    Returns Q-table, policy, and explanation steps.
    """
    states = instance["states"]
    actions = instance["actions"]
    observations = instance["observations"]
    alpha = instance["alpha"]
    gamma = instance["gamma"]
    goal_state = instance.get("goal_state")
    trap_state = instance.get("trap_state")

    # Initialize Q-table with zeros
    Q = {s: {a: 0.0 for a in actions} for s in states}

    explanation_steps = []

    # Initial state
    explanation_steps.append({
        "type": "init",
        "text": f"Inițializăm Q(s,a) = 0 pentru toate stările și acțiunile. α = {alpha}, γ = {gamma}"
    })

    # Process each observation
    for i, obs in enumerate(observations):
        s = obs["state"]
        a = obs["action"]
        s_next = obs["next_state"]
        r = obs["reward"]

        old_q = Q[s][a]

        # Calculate max Q(s', a') for next state
        # If next state is terminal (goal or trap), max Q is 0
        if s_next == goal_state or s_next == trap_state:
            max_q_next = 0.0
        else:
            max_q_next = max(Q[s_next].values())

        # Q-learning update
        new_q = old_q + alpha * (r + gamma * max_q_next - old_q)
        Q[s][a] = new_q

        # Round for display
        new_q_rounded = round(new_q, 2)
        Q[s][a] = new_q_rounded

        step_detail = {
            "type": "update",
            "obs_num": i + 1,
            "state": s,
            "action": a,
            "next_state": s_next,
            "reward": r,
            "old_q": round(old_q, 2),
            "max_q_next": round(max_q_next, 2),
            "new_q": new_q_rounded,
            "formula": f"Q({s},{a}) = {round(old_q, 2)} + {alpha} × [{r} + {gamma} × {round(max_q_next, 2)} - {round(old_q, 2)}] = {new_q_rounded}"
        }
        explanation_steps.append(step_detail)

    # Calculate optimal policy
    policy = {}
    for s in states:
        if s == goal_state or s == trap_state:
            # Terminal states - no action needed
            policy[s] = {"action": "-", "value": 0, "is_terminal": True}
        else:
            max_val = max(Q[s].values())
            best_actions = [a for a in actions if Q[s][a] == max_val]
            # If all values are 0, any action is valid
            if max_val == 0 and all(Q[s][a] == 0 for a in actions):
                policy[s] = {"action": "oricare", "value": 0, "is_terminal": False}
            else:
                policy[s] = {"action": best_actions[0], "value": max_val, "is_terminal": False, "all_best": best_actions}

    return {
        "Q": Q,
        "policy": policy,
        "explanation_steps": explanation_steps
    }


# =============================================================================
# HTML BUILDERS
# =============================================================================

def build_observations_html(observations, action_names=None):
    """Build HTML table for observations."""
    if action_names is None:
        action_names = ACTION_NAMES

    html = '<table border="1" cellpadding="6" cellspacing="0" style="border-collapse: collapse; margin: 1rem 0;">'
    html += '<tr style="background: #f0f0f0;">'
    html += '<th>#</th><th>Stare (s)</th><th>Acțiune (a)</th><th>Stare următoare (s\')</th><th>Recompensă (R)</th>'
    html += '</tr>'

    for i, obs in enumerate(observations):
        html += f'<tr>'
        html += f'<td style="text-align:center;">{i + 1}</td>'
        html += f'<td style="text-align:center;"><strong>{obs["state"]}</strong></td>'
        action_display = obs["action"]
        if obs["action"] in action_names:
            action_display = f'{obs["action"]} ({action_names[obs["action"]]})'
        html += f'<td style="text-align:center;">{action_display}</td>'
        html += f'<td style="text-align:center;"><strong>{obs["next_state"]}</strong></td>'
        reward_color = "green" if obs["reward"] > 0 else ("red" if obs["reward"] < 0 else "black")
        html += f'<td style="text-align:center; color:{reward_color};">{obs["reward"]}</td>'
        html += '</tr>'

    html += '</table>'
    return html


def build_q_table_html(Q, states, actions, highlight_max=False):
    """Build HTML table for Q-values."""
    html = '<table border="1" cellpadding="6" cellspacing="0" style="border-collapse: collapse; margin: 1rem 0;">'
    html += '<tr style="background: #f0f0f0;">'
    html += '<th>Stare \\ Acțiune</th>'
    for a in actions:
        html += f'<th>{a}</th>'
    html += '</tr>'

    for s in states:
        html += '<tr>'
        html += f'<td style="background: #f5f5f5;"><strong>{s}</strong></td>'

        max_val = max(Q[s].values()) if Q[s] else 0
        for a in actions:
            val = Q[s][a]
            cell_style = ""
            if highlight_max and val == max_val and val != 0:
                cell_style = "background: #d4edda; font-weight: bold;"
            html += f'<td style="text-align:center; {cell_style}">{val:.2f}</td>'
        html += '</tr>'

    html += '</table>'
    return html


def build_solution_explanation_html(solution, instance):
    """Build detailed explanation HTML."""
    lines = []

    # Formula used
    lines.append("<div style='padding: 0.75rem; background: #f8f9fa; border-radius: 6px; border-left: 3px solid #333; margin-bottom: 1rem;'>")
    lines.append(f"<p style='margin: 0 0 0.5rem 0;'><strong>Formula Q-learning:</strong></p>")
    lines.append(f"<p style='margin: 0; text-align: center;'>{instance['formula_display']}</p>")
    lines.append(f"<p style='margin: 0.5rem 0 0 0; font-size: 0.9rem; color: #555;'>Unde: α = {instance['alpha']} (rata de învățare), γ = {instance['gamma']} (factor de discount)</p>")
    lines.append("</div>")

    # Step by step
    lines.append("<hr><p><strong>Procesarea observațiilor pas cu pas:</strong></p>")

    for step in solution["explanation_steps"]:
        if step["type"] == "init":
            lines.append(f"<p><em>{step['text']}</em></p>")
        elif step["type"] == "update":
            lines.append(f"<p><strong>Observația {step['obs_num']}:</strong> "
                        f"({step['state']}, {step['action']}) → {step['next_state']}, R = {step['reward']}</p>")
            lines.append(f"<p style='margin-left: 20px;'>{step['formula']}</p>")

    # Final Q-table
    lines.append("<hr><p><strong>Tabelul Q final:</strong></p>")
    lines.append(build_q_table_html(solution["Q"], instance["states"], instance["actions"], highlight_max=True))

    # Optimal policy
    lines.append("<p><strong>Politica optimă:</strong></p>")
    lines.append("<ul>")
    for s, p in solution["policy"].items():
        if p.get("is_terminal"):
            lines.append(f"<li><strong>{s}</strong>: stare terminală (goal/trap)</li>")
        elif p["action"] == "oricare":
            lines.append(f"<li><strong>{s}</strong>: oricare acțiune (toate Q = 0)</li>")
        else:
            action_str = p["action"]
            if "all_best" in p and len(p["all_best"]) > 1:
                action_str = " sau ".join(p["all_best"])
            lines.append(f"<li><strong>{s}</strong>: {action_str} (Q = {p['value']:.2f})</li>")
    lines.append("</ul>")

    return "".join(lines)


def build_grid_svg(instance, solution=None):
    """Generate SVG visualization of the grid."""
    rows = instance["rows"]
    cols = instance["cols"]
    states = instance["states"]
    goal_idx = instance["goal_idx"]
    trap_idx = instance["trap_idx"]
    goal_icon = instance.get("goal_icon", "⭐")
    trap_icon = instance.get("trap_icon", "💀")
    actions = instance.get("actions", ACTIONS)

    cell_size = 80
    padding = 20
    width = cols * cell_size + 2 * padding
    height = rows * cell_size + 2 * padding

    svg = []
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">')
    svg.append('<style>')
    svg.append('text { font-family: Arial, sans-serif; font-size: 12px; }')
    svg.append('.state-name { font-size: 11px; font-weight: bold; }')
    svg.append('.icon { font-size: 24px; }')
    svg.append('.arrow { font-size: 16px; fill: #333; }')
    svg.append('</style>')

    # Create arrow map based on action style
    arrow_symbols = ["↑", "↓", "←", "→"]
    arrow_map = dict(zip(actions, arrow_symbols))

    # Draw cells
    for idx, state in enumerate(states):
        row = idx // cols
        col = idx % cols
        x = padding + col * cell_size
        y = padding + row * cell_size

        # Cell color
        if idx == goal_idx:
            fill = "#d4edda"  # Green for goal
        elif idx == trap_idx:
            fill = "#f8d7da"  # Red for trap
        else:
            fill = "#ffffff"  # White for normal

        svg.append(f'<rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" fill="{fill}" stroke="#333" stroke-width="1"/>')

        # State name
        svg.append(f'<text x="{x + 5}" y="{y + 15}" class="state-name">{state}</text>')

        # Icon for goal/trap
        if idx == goal_idx:
            svg.append(f'<text x="{x + cell_size/2}" y="{y + cell_size/2 + 8}" text-anchor="middle" class="icon">{goal_icon}</text>')
        elif idx == trap_idx:
            svg.append(f'<text x="{x + cell_size/2}" y="{y + cell_size/2 + 8}" text-anchor="middle" class="icon">{trap_icon}</text>')

        # Draw policy arrow if solution provided
        if solution and idx != goal_idx and idx != trap_idx:
            policy = solution["policy"].get(state, {})
            action = policy.get("action", "")
            if action and action != "oricare" and action != "-":
                # Draw arrow in center
                cx = x + cell_size / 2
                cy = y + cell_size / 2
                arrow = arrow_map.get(action, "")
                if arrow:
                    svg.append(f'<text x="{cx}" y="{cy + 5}" text-anchor="middle" class="arrow">{arrow}</text>')

    svg.append('</svg>')
    return "".join(svg)


def build_statement_html(instance):
    """Build the problem statement HTML."""
    lines = []

    # Story
    lines.append(f"<p><strong>{instance['agent_name']}</strong>: {instance['story']}</p>")

    # Grid visualization
    lines.append("<p><strong>Gridul de stări:</strong></p>")
    lines.append(build_grid_svg(instance))

    # Legend
    lines.append(f"<p><small>Legendă: {instance['goal_icon']} = Goal (stare țintă, R = {instance['goal_reward']}), "
                f"{instance['trap_icon']} = Trap (stare periculoasă, R = {instance['trap_reward']}), "
                f"Pas normal: R = {instance['step_reward']}</small></p>")

    # Parameters
    lines.append(f"<p><strong>Parametri:</strong> α = {instance['alpha']}, γ = {instance['gamma']}</p>")

    # Actions legend
    action_names = instance.get("action_names", ACTION_NAMES)
    actions_str = ", ".join([f"{a} = {action_names.get(a, a)}" for a in instance["actions"]])
    lines.append(f"<p><small>Acțiuni: {actions_str}</small></p>")

    # Observations
    lines.append("<p><strong>Observații (experiența agentului):</strong></p>")
    lines.append(build_observations_html(instance["observations"], action_names))

    # Formula
    lines.append("<div style='padding: 0.5rem 0.75rem; background: #f8f9fa; border-radius: 6px; border-left: 3px solid #333; margin: 0.5rem 0;'>")
    lines.append(f"<p style='margin: 0;'><strong>Formula:</strong> {instance['formula_display']}</p>")
    lines.append("</div>")

    # Question
    lines.append(f"<p><strong>Cerință:</strong> {instance['question_template']}</p>")

    return "".join(lines)


# =============================================================================
# MAIN QUESTION CREATOR
# =============================================================================

def create_qlearning_question_data(difficulty="medium"):
    """Create complete Q-learning question data."""
    instance = generate_qlearning_instance(difficulty=difficulty)
    solution = solve_qlearning(instance)

    statement_html = build_statement_html(instance)
    solution_explanation = build_solution_explanation_html(solution, instance)

    # Build solution text
    policy_parts = []
    for s in instance["states"]:
        p = solution["policy"][s]
        if not p.get("is_terminal"):
            policy_parts.append(f"{s}→{p['action']}")

    solution_text = f"Politica optimă: {', '.join(policy_parts)}"

    return {
        "type": "qlearning",
        "states": instance["states"],
        "actions": instance["actions"],
        "action_names": instance.get("action_names", ACTION_NAMES),
        "rows": instance["rows"],
        "cols": instance["cols"],
        "goal_state": instance["goal_state"],
        "trap_state": instance["trap_state"],
        "alpha": instance["alpha"],
        "gamma": instance["gamma"],
        "observations": instance["observations"],
        "Q_solution": solution["Q"],
        "policy_solution": solution["policy"],
        "statement_html": statement_html,
        "solution_text": solution_text,
        "solution_explanation": solution_explanation,
    }


# =============================================================================
# EVALUATION FUNCTION
# =============================================================================

def evaluate_qlearning_answer(question_data, user_Q, user_policy):
    """
    Evaluate user's answer.
    70% for Q-values (with tolerance ±0.15)
    30% for correct policy
    """
    correct_Q = question_data["Q_solution"]
    correct_policy = question_data["policy_solution"]
    states = question_data["states"]
    actions = question_data["actions"]
    goal_state = question_data["goal_state"]
    trap_state = question_data["trap_state"]

    # Evaluate Q-values (70%)
    total_q_cells = 0
    correct_q_cells = 0
    tolerance = 0.15

    for s in states:
        if s == goal_state or s == trap_state:
            continue  # Skip terminal states
        for a in actions:
            total_q_cells += 1
            user_val = user_Q.get(s, {}).get(a, 0)
            correct_val = correct_Q.get(s, {}).get(a, 0)
            if abs(user_val - correct_val) <= tolerance:
                correct_q_cells += 1

    q_score = (correct_q_cells / total_q_cells * 70) if total_q_cells > 0 else 70

    # Evaluate policy (30%)
    total_policy = 0
    correct_policy_count = 0

    for s in states:
        if s == goal_state or s == trap_state:
            continue  # Skip terminal states
        total_policy += 1
        user_action = user_policy.get(s, "")
        correct_action = correct_policy.get(s, {}).get("action", "")

        # Handle "oricare" case
        if correct_action == "oricare":
            correct_policy_count += 1  # Any answer is correct
        elif user_action == correct_action:
            correct_policy_count += 1
        elif "all_best" in correct_policy.get(s, {}) and user_action in correct_policy[s]["all_best"]:
            correct_policy_count += 1

    policy_score = (correct_policy_count / total_policy * 30) if total_policy > 0 else 30

    return int(q_score + policy_score)
