"""
Modul pentru generarea întrebărilor de tip Rețele Bayesiene.
Implementează inferența prin enumerare pentru calculul probabilităților.
"""

import random
from itertools import product

# ================================================================================
# REȚELE BAYESIENE PREDEFINITE
# ================================================================================

NETWORKS = {
    "weather": {
        "icon": "🌧️",
        "names": [
            "Vremea și iarba udă",
            "Sprinkler Problem",
            "Misterul grădinii",
            "Ploaie sau aspersor?",
            "Detectivul meteorolog",
            "Grădina vecinului"
        ],
        "stories": [
            "Vecinul are iarba udă. A plouat sau și-a pornit aspersorul? Calculează probabilitățile!",
            "Observi că iarba e udă dimineața. Care e probabilitatea să fi plouat noaptea?",
            "Cerul e înnorat și iarba e udă. Ce s-a întâmplat de fapt? Folosește inferența bayesiană!",
            "Detectiv de grădină: iarba udă, cer senin. Aspersorul e vinovat sau a plouat și s-a însenintat?",
            "Enigma udă: date fiind observațiile, calculează probabilitatea fiecărei cauze.",
            "Grădinarul vrea să știe: trebuie să ude sau a făcut-o deja natura/aspersorul?"
        ],
        "nodes": ["Cloudy", "Sprinkler", "Rain", "WetGrass"],
        "node_names_ro": ["Înnorat", "Aspersor", "Ploaie", "IarbăUdă"],
        "node_abbrev": ["C", "S", "R", "W"],
        "edges": [("Cloudy", "Sprinkler"), ("Cloudy", "Rain"), ("Sprinkler", "WetGrass"), ("Rain", "WetGrass")],
        "cpt_ranges": {
            "Cloudy": {"base": (0.3, 0.7)},
            "Sprinkler": {"given_true": (0.05, 0.2), "given_false": (0.3, 0.6)},
            "Rain": {"given_true": (0.6, 0.9), "given_false": (0.1, 0.4)},
            "WetGrass": {
                "TT": (0.90, 0.99),
                "TF": (0.75, 0.95),
                "FT": (0.75, 0.95),
                "FF": (0.0, 0.15)
            }
        }
    },
    "alarm": {
        "icon": "🚨",
        "names": [
            "Sistemul de alarmă",
            "Burglar Alarm",
            "Hoț sau cutremur?",
            "Alarma misterioasă",
            "Apelul vecinilor",
            "Securitatea casei"
        ],
        "stories": [
            "Alarma a sunat! Vecinii John și Mary au sunat să te anunțe. A fost un hoț sau un cutremur?",
            "Primești telefon: alarma ta a pornit. Care e probabilitatea să fi fost spargere?",
            "John te sună despre alarmă, Mary nu. Ce poți deduce despre cauza alarmei?",
            "Cutremur mic în zonă, alarma ta a sunat. Dar a fost cutremurul sau altceva?",
            "Vecinii raportează diferit. Folosește rețeaua bayesiană pentru a afla adevărul!",
            "Sistemul de securitate a detectat ceva. Analizează probabilitățile posibilelor cauze."
        ],
        "nodes": ["Burglary", "Earthquake", "Alarm", "JohnCalls", "MaryCalls"],
        "node_names_ro": ["Spargere", "Cutremur", "Alarmă", "JohnSună", "MarySună"],
        "node_abbrev": ["B", "E", "A", "J", "M"],
        "edges": [("Burglary", "Alarm"), ("Earthquake", "Alarm"), ("Alarm", "JohnCalls"), ("Alarm", "MaryCalls")],
        "cpt_ranges": {
            "Burglary": {"base": (0.001, 0.02)},
            "Earthquake": {"base": (0.001, 0.03)},
            "Alarm": {
                "TT": (0.90, 0.99),
                "TF": (0.85, 0.97),
                "FT": (0.20, 0.40),
                "FF": (0.001, 0.01)
            },
            "JohnCalls": {"given_true": (0.80, 0.95), "given_false": (0.03, 0.10)},
            "MaryCalls": {"given_true": (0.60, 0.85), "given_false": (0.01, 0.05)}
        }
    },
    "medical": {
        "icon": "🏥",
        "names": [
            "Diagnosticul medical",
            "Simptome și boli",
            "Doctorul detectiv",
            "Febră și tuse",
            "Clinica bayesiană",
            "Analize medicale"
        ],
        "stories": [
            "Pacientul are febră și tuse. E gripă sau răceală? Calculează probabilitățile!",
            "Simptomele: febră prezentă, tuse absentă. Care e diagnosticul cel mai probabil?",
            "Sezonul de gripă: un pacient prezintă simptome. Ajută doctorul cu inferența bayesiană!",
            "Testul rapid e pozitiv, dar nu e 100% precis. Care e probabilitatea reală a bolii?",
            "Combină simptomele observate pentru a calcula probabilitatea fiecărei afecțiuni.",
            "Medicina bazată pe dovezi: folosește rețeaua pentru diagnostic diferențial."
        ],
        "nodes": ["Flu", "Cold", "Fever", "Cough", "Fatigue"],
        "node_names_ro": ["Gripă", "Răceală", "Febră", "Tuse", "Oboseală"],
        "node_abbrev": ["F", "C", "Fe", "Co", "Fa"],
        "edges": [("Flu", "Fever"), ("Flu", "Cough"), ("Flu", "Fatigue"), ("Cold", "Cough"), ("Cold", "Fatigue")],
        "cpt_ranges": {
            "Flu": {"base": (0.05, 0.15)},
            "Cold": {"base": (0.15, 0.35)},
            "Fever": {"given_true": (0.80, 0.95), "given_false": (0.05, 0.15)},
            "Cough": {
                "TT": (0.90, 0.99),
                "TF": (0.70, 0.90),
                "FT": (0.60, 0.80),
                "FF": (0.05, 0.15)
            },
            "Fatigue": {
                "TT": (0.85, 0.98),
                "TF": (0.60, 0.80),
                "FT": (0.50, 0.70),
                "FF": (0.10, 0.25)
            }
        }
    },
    "traffic": {
        "icon": "🚗",
        "names": [
            "Traficul și întârzierea",
            "De ce am întârziat?",
            "Accidentul misterios",
            "Rush hour",
            "Drumul spre muncă",
            "GPS-ul bayesian"
        ],
        "stories": [
            "Ai întârziat la muncă. Șeful întreabă: a fost trafic sau ai plecat târziu? Calculează!",
            "Accident pe rută, dar ai și dormit peste program. Care e cauza principală a întârzierii?",
            "GPS-ul arată trafic intens. Care e probabilitatea să ajungi la timp?",
            "Trendul de întârzieri: analizează cauzele folosind date istorice.",
            "Dimineață aglomerată: combină factorii pentru a estima ora de sosire.",
            "Planificatorul de rută: calculează probabilitățile diferitelor scenarii."
        ],
        "nodes": ["Accident", "RushHour", "Traffic", "LateWakeup", "Late"],
        "node_names_ro": ["Accident", "OrăDeVârf", "Trafic", "TrezitTârziu", "Întârziere"],
        "node_abbrev": ["A", "R", "T", "L", "La"],
        "edges": [("Accident", "Traffic"), ("RushHour", "Traffic"), ("Traffic", "Late"), ("LateWakeup", "Late")],
        "cpt_ranges": {
            "Accident": {"base": (0.02, 0.08)},
            "RushHour": {"base": (0.30, 0.50)},
            "Traffic": {
                "TT": (0.95, 0.99),
                "TF": (0.60, 0.85),
                "FT": (0.50, 0.75),
                "FF": (0.05, 0.20)
            },
            "LateWakeup": {"base": (0.10, 0.25)},
            "Late": {
                "TT": (0.95, 0.99),
                "TF": (0.70, 0.90),
                "FT": (0.60, 0.80),
                "FF": (0.01, 0.10)
            }
        }
    },
    "student": {
        "icon": "📚",
        "names": [
            "Examenul studentului",
            "Nota la test",
            "Inteligență sau efort?",
            "Admiterea la facultate",
            "Scrisoarea de recomandare",
            "Succesul academic"
        ],
        "stories": [
            "Studentul a luat notă mare. E inteligent, a studiat mult, sau examenul a fost ușor?",
            "Profesorul scrie o recomandare. Ce factori au influențat nota studentului?",
            "SAT score mare + GPA mediu. Care e probabilitatea admiterii?",
            "Analizează factorii care duc la succes academic folosind inferența bayesiană.",
            "Examen dificil, student pregătit. Calculează probabilitatea unei note bune.",
            "Predicția performanței: combină inteligența, efortul și dificultatea."
        ],
        "nodes": ["Intelligence", "StudyHard", "ExamDifficulty", "Grade", "Recommendation"],
        "node_names_ro": ["Inteligență", "Studiu", "Dificultate", "Notă", "Recomandare"],
        "node_abbrev": ["I", "S", "D", "G", "R"],
        "edges": [("Intelligence", "Grade"), ("StudyHard", "Grade"), ("ExamDifficulty", "Grade"),
                  ("Grade", "Recommendation"), ("Intelligence", "Recommendation")],
        "cpt_ranges": {
            "Intelligence": {"base": (0.20, 0.40)},
            "StudyHard": {"base": (0.40, 0.70)},
            "ExamDifficulty": {"base": (0.30, 0.50)},
            "Grade": {
                "TTT": (0.70, 0.90), "TTF": (0.85, 0.98),
                "TFT": (0.40, 0.60), "TFF": (0.60, 0.80),
                "FTT": (0.30, 0.50), "FTF": (0.50, 0.70),
                "FFT": (0.05, 0.20), "FFF": (0.20, 0.40)
            },
            "Recommendation": {
                "TT": (0.90, 0.99), "TF": (0.70, 0.85),
                "FT": (0.50, 0.70), "FF": (0.10, 0.30)
            }
        }
    },
    "spam": {
        "icon": "📧",
        "names": [
            "Filtrul de spam",
            "Email suspect",
            "Spam sau ham?",
            "Clasificatorul de email",
            "Inbox-ul curat",
            "Detectorul de phishing"
        ],
        "stories": [
            "Un email conține 'câștigător' și 'gratuit'. E spam sau nu? Calculează probabilitatea!",
            "Filtrul de spam trebuie să decidă. Analizează indicatorii și calculează P(Spam|observații).",
            "Email de la expeditor necunoscut cu link. Care e riscul să fie phishing?",
            "Machine learning la lucru: cum decide algoritmul dacă un email e spam?",
            "Cuvinte cheie detectate. Folosește inferența bayesiană pentru clasificare.",
            "Antrenează-ți intuiția: ce face un email să fie probabil spam?"
        ],
        "nodes": ["Spam", "FreeWord", "WinnerWord", "HasLink", "KnownSender"],
        "node_names_ro": ["Spam", "CuvântGratis", "CuvântCâștigător", "AreLink", "ExpeditorCunoscut"],
        "node_abbrev": ["Sp", "Fr", "Wi", "Li", "Kn"],
        "edges": [("Spam", "FreeWord"), ("Spam", "WinnerWord"), ("Spam", "HasLink"), ("Spam", "KnownSender")],
        "cpt_ranges": {
            "Spam": {"base": (0.20, 0.40)},
            "FreeWord": {"given_true": (0.70, 0.90), "given_false": (0.05, 0.15)},
            "WinnerWord": {"given_true": (0.60, 0.85), "given_false": (0.01, 0.05)},
            "HasLink": {"given_true": (0.80, 0.95), "given_false": (0.30, 0.50)},
            "KnownSender": {"given_true": (0.05, 0.15), "given_false": (0.70, 0.90)}
        }
    }
}

# ================================================================================
# TIPURI DE QUERY-URI
# ================================================================================

QUERY_TYPES = {
    "marginal": {
        "name": "Probabilitate marginală",
        "templates": [
            "Calculează probabilitatea marginală P({var}).",
            "Care este P({var})?",
            "Determină probabilitatea ca {var} să fie adevărat.",
            "Calculează P({var} = true) prin marginalizare."
        ],
        "formula": "P({var}) = Σ P({var}, alte_variabile)"
    },
    "conditional_single": {
        "name": "Probabilitate condițională simplă",
        "templates": [
            "Calculează P({query} | {evidence}).",
            "Știind că {evidence_text}, care e probabilitatea ca {query_text}?",
            "Dacă {evidence_text}, care e P({query})?",
            "Determină probabilitatea condițională P({query} | {evidence})."
        ],
        "formula": "P({query} | {evidence}) = P({query}, {evidence}) / P({evidence})"
    },
    "conditional_multiple": {
        "name": "Probabilitate condițională multiplă",
        "templates": [
            "Calculează P({query} | {evidence1}, {evidence2}).",
            "Date fiind {evidence1_text} și {evidence2_text}, care e P({query})?",
            "Știind că {evidence1_text} și {evidence2_text}, calculează probabilitatea ca {query_text}.",
            "Inferență cu evidență multiplă: P({query} | {evidence1}, {evidence2}) = ?"
        ],
        "formula": "P(Q | E₁, E₂) = P(Q, E₁, E₂) / P(E₁, E₂)"
    },
    "diagnostic": {
        "name": "Raționament diagnostic",
        "templates": [
            "Raționament diagnostic: observăm {effect}, care e probabilitatea cauzei {cause}?",
            "Efectul {effect} e prezent. Calculează P({cause} | {effect}).",
            "Diagnostic invers: de la efect la cauză. P({cause} | {effect}) = ?",
            "Observație: {effect}. Care e probabilitatea ca {cause} să fi fost cauza?"
        ],
        "formula": "P(Cauză | Efect) = P(Efect | Cauză) × P(Cauză) / P(Efect)"
    }
}

# ================================================================================
# PARAMETRI DE VARIAȚIE
# ================================================================================

PROB_DISPLAY_STYLES = ["decimal", "percentage"]
PRECISION_OPTIONS = [2, 3, 4]
NODE_NAMING_STYLES = ["english", "romanian", "abbreviated"]

BOOL_DISPLAY = {
    "true": ["true", "adevărat", "da", "T", "1"],
    "false": ["false", "fals", "nu", "F", "0"]
}

QUESTION_TEMPLATES = [
    "Folosind inferența prin enumerare, calculează {query_text}.",
    "Aplică formula lui Bayes pentru a determina {query_text}.",
    "Calculează {query_text} folosind rețeaua bayesiană dată.",
    "Determină {query_text} prin marginalizare și normalizare.",
    "Rezolvă inferența: {query_text}.",
    "Folosind tabelele CPT date, calculează {query_text}."
]

FORMULA_DISPLAYS = [
    "P(Q | E) = α · Σ<sub>h</sub> P(Q, E, h) unde α e constanta de normalizare",
    "P(Q | E) = P(Q, E) / P(E) = P(Q, E) / Σ<sub>q</sub> P(q, E)",
    "Inferență prin enumerare: P(X | e) = α · Σ<sub>y</sub> P(X, e, y)",
    "Regula lui Bayes: P(A | B) = P(B | A) · P(A) / P(B)",
    "P(Query | Evidence) = [P(Evidence | Query) × P(Query)] / P(Evidence)"
]

INTRO_VARIATIONS = [
    "Consideră următoarea rețea bayesiană:",
    "Fie rețeaua bayesiană definită mai jos:",
    "Analizează rețeaua de probabilități condiționate:",
    "Se dă următoarea rețea bayesiană cu tabelele CPT:",
    "Studiază rețeaua probabilistică:",
    "Avem rețeaua bayesiană cu structura și probabilitățile:",
    "Considerăm modelul grafic probabilistic:",
    "Fie următorul model bayesian:"
]

CPT_INTROS = [
    "Tabelele de probabilități condiționate (CPT) sunt:",
    "Probabilitățile condiționate ale rețelei:",
    "Distribuțiile de probabilitate pentru fiecare nod:",
    "Parametrii rețelei (CPT-uri):",
    "Tabelele CPT asociate nodurilor:",
    "Probabilitățile modelului:"
]


# ================================================================================
# FUNCȚII DE GENERARE CPT
# ================================================================================

def get_parents(node, edges):
    """Returnează lista de părinți pentru un nod."""
    return [src for src, dst in edges if dst == node]


def generate_cpt_values(network_key):
    """
    Generează valori CPT random în intervalele specificate.
    Returnează dict cu probabilitățile pentru fiecare nod.
    """
    network = NETWORKS[network_key]
    nodes = network["nodes"]
    edges = network["edges"]
    cpt_ranges = network["cpt_ranges"]

    cpts = {}

    for node in nodes:
        parents = get_parents(node, edges)
        ranges = cpt_ranges[node]

        if not parents:
            # Nod rădăcină - probabilitate simplă
            low, high = ranges["base"]
            cpts[node] = {(): round(random.uniform(low, high), 3)}
        elif len(parents) == 1:
            # Un părinte - two entries
            cpts[node] = {
                (True,): round(random.uniform(*ranges["given_true"]), 3),
                (False,): round(random.uniform(*ranges["given_false"]), 3)
            }
        elif len(parents) == 2:
            # Doi părinți - four entries (TT, TF, FT, FF)
            cpts[node] = {
                (True, True): round(random.uniform(*ranges["TT"]), 3),
                (True, False): round(random.uniform(*ranges["TF"]), 3),
                (False, True): round(random.uniform(*ranges["FT"]), 3),
                (False, False): round(random.uniform(*ranges["FF"]), 3)
            }
        elif len(parents) == 3:
            # Trei părinți - eight entries
            cpts[node] = {
                (True, True, True): round(random.uniform(*ranges["TTT"]), 3),
                (True, True, False): round(random.uniform(*ranges["TTF"]), 3),
                (True, False, True): round(random.uniform(*ranges["TFT"]), 3),
                (True, False, False): round(random.uniform(*ranges["TFF"]), 3),
                (False, True, True): round(random.uniform(*ranges["FTT"]), 3),
                (False, True, False): round(random.uniform(*ranges["FTF"]), 3),
                (False, False, True): round(random.uniform(*ranges["FFT"]), 3),
                (False, False, False): round(random.uniform(*ranges["FFF"]), 3)
            }

    return cpts


def get_probability(node, value, parent_values, cpts):
    """
    Obține P(node = value | parents = parent_values).
    """
    cpt = cpts[node]

    if parent_values is None or len(parent_values) == 0:
        parent_key = ()
    else:
        parent_key = tuple(parent_values)

    prob_true = cpt.get(parent_key, 0.5)

    if value:
        return prob_true
    else:
        return 1 - prob_true


# ================================================================================
# FUNCȚII DE INFERENȚĂ
# ================================================================================

def calculate_joint_probability(assignment, network_key, cpts):
    """
    Calculează P(X₁=x₁, X₂=x₂, ..., Xₙ=xₙ) folosind regula lanțului.
    P(X₁, ..., Xₙ) = Π P(Xᵢ | Parents(Xᵢ))

    assignment: dict {node: True/False}
    """
    network = NETWORKS[network_key]
    nodes = network["nodes"]
    edges = network["edges"]

    prob = 1.0

    for node in nodes:
        parents = get_parents(node, edges)
        parent_values = [assignment[p] for p in parents] if parents else []
        node_value = assignment[node]

        p = get_probability(node, node_value, parent_values, cpts)
        prob *= p

    return prob


def enumerate_all(variables, evidence, network_key, cpts, hidden_vars):
    """
    Inferență prin enumerare completă.
    Calculează suma probabilităților joint peste toate combinațiile de variabile ascunse.
    """
    if not hidden_vars:
        # Nu mai sunt variabile ascunse - calculează probabilitatea joint
        assignment = {**variables, **evidence}
        return calculate_joint_probability(assignment, network_key, cpts)

    # Ia prima variabilă ascunsă
    var = hidden_vars[0]
    remaining = hidden_vars[1:]

    # Sumează peste ambele valori posibile
    total = 0.0
    for val in [True, False]:
        new_vars = {**variables, var: val}
        total += enumerate_all(new_vars, evidence, network_key, cpts, remaining)

    return total


def calculate_probability(query_var, query_val, evidence, network_key, cpts):
    """
    Calculează P(query_var = query_val | evidence).

    Returnează (probability, calculation_steps)
    """
    network = NETWORKS[network_key]
    nodes = network["nodes"]
    edges = network["edges"]

    # Identifică variabilele ascunse
    evidence_vars = set(evidence.keys())
    hidden_vars = [n for n in nodes if n != query_var and n not in evidence_vars]

    steps = []
    steps.append(f"Variabila query: {query_var} = {query_val}")
    steps.append(f"Evidență: {evidence}")
    steps.append(f"Variabile ascunse: {hidden_vars}")

    # Calculează P(query_var = True, evidence)
    query_true = {query_var: True}
    prob_query_true_evidence = enumerate_all(query_true, evidence, network_key, cpts, hidden_vars)

    # Calculează P(query_var = False, evidence)
    query_false = {query_var: False}
    prob_query_false_evidence = enumerate_all(query_false, evidence, network_key, cpts, hidden_vars)

    # P(evidence)
    prob_evidence = prob_query_true_evidence + prob_query_false_evidence

    steps.append(f"P({query_var}=T, E) = {prob_query_true_evidence:.6f}")
    steps.append(f"P({query_var}=F, E) = {prob_query_false_evidence:.6f}")
    steps.append(f"P(E) = {prob_evidence:.6f}")

    # Normalizare
    if prob_evidence > 0:
        if query_val:
            result = prob_query_true_evidence / prob_evidence
        else:
            result = prob_query_false_evidence / prob_evidence
    else:
        result = 0.0

    alpha = 1.0 / prob_evidence if prob_evidence > 0 else 0
    steps.append(f"α = 1/P(E) = {alpha:.6f}")
    steps.append(f"P({query_var}={query_val} | E) = {result:.6f}")

    return result, steps


def solve_bayesian_query(instance):
    """
    Rezolvă query-ul bayesian complet.
    """
    network_key = instance["network_key"]
    cpts = instance["cpts"]
    query_var = instance["query_var"]
    query_val = instance["query_val"]
    evidence = instance["evidence"]
    precision = instance.get("precision", 4)

    network = NETWORKS[network_key]
    nodes = network["nodes"]
    edges = network["edges"]

    # Calculează probabilitatea
    probability, basic_steps = calculate_probability(query_var, query_val, evidence, network_key, cpts)

    # Calcule detaliate pentru explicație
    evidence_vars = set(evidence.keys())
    hidden_vars = [n for n in nodes if n != query_var and n not in evidence_vars]

    detailed_calculations = []

    # Generează toate combinațiile pentru tabelul de calcul
    all_combinations = list(product([True, False], repeat=len(hidden_vars))) if hidden_vars else [()]

    for query_value in [True, False]:
        sum_prob = 0.0
        combo_details = []

        for combo in all_combinations:
            assignment = {query_var: query_value}
            assignment.update(evidence)
            for i, var in enumerate(hidden_vars):
                assignment[var] = combo[i]

            joint_prob = calculate_joint_probability(assignment, network_key, cpts)
            sum_prob += joint_prob

            combo_details.append({
                "assignment": assignment.copy(),
                "joint_prob": joint_prob
            })

        detailed_calculations.append({
            "query_val": query_value,
            "combinations": combo_details,
            "sum": sum_prob
        })

    # Normalizare
    total_evidence = sum(d["sum"] for d in detailed_calculations)
    alpha = 1.0 / total_evidence if total_evidence > 0 else 0

    return {
        "probability": round(probability, precision),
        "probability_raw": probability,
        "basic_steps": basic_steps,
        "detailed_calculations": detailed_calculations,
        "hidden_vars": hidden_vars,
        "alpha": alpha,
        "total_evidence": total_evidence
    }


# ================================================================================
# FUNCȚII DE FORMATARE
# ================================================================================

def format_probability(prob, style="decimal", precision=4):
    """Formatează probabilitatea în stilul cerut."""
    if style == "percentage":
        return f"{prob * 100:.{max(0, precision-2)}f}%"
    else:  # decimal
        return f"{prob:.{precision}f}"


def format_bool(value, style_idx=0):
    """Formatează valoarea boolean în stilul ales."""
    options = BOOL_DISPLAY["true" if value else "false"]
    return options[style_idx % len(options)]


def get_node_display_name(node, network_key, naming_style):
    """Returnează numele afișat pentru un nod."""
    network = NETWORKS[network_key]
    idx = network["nodes"].index(node)

    if naming_style == "romanian":
        return network["node_names_ro"][idx]
    elif naming_style == "abbreviated":
        return network["node_abbrev"][idx]
    else:
        return node


# ================================================================================
# FUNCȚII DE CONSTRUIRE HTML
# ================================================================================

def build_cpt_html(node, parents, cpt, network_key, naming_style):
    """
    Generează HTML pentru un tabel CPT formatat.
    """
    node_display = get_node_display_name(node, network_key, naming_style)

    html = f'<div class="cpt-table">'

    if not parents:
        # Nod rădăcină
        prob_true = cpt.get((), 0.5)
        html += f'<p><strong>P({node_display})</strong></p>'
        html += '<table class="cpt">'
        html += f'<tr><th>P({node_display} = T)</th><th>P({node_display} = F)</th></tr>'
        html += f'<tr><td>{prob_true:.3f}</td><td>{1-prob_true:.3f}</td></tr>'
        html += '</table>'
    else:
        parent_displays = [get_node_display_name(p, network_key, naming_style) for p in parents]
        html += f'<p><strong>P({node_display} | {", ".join(parent_displays)})</strong></p>'
        html += '<table class="cpt">'

        # Header
        html += '<tr>'
        for p in parent_displays:
            html += f'<th>{p}</th>'
        html += f'<th>P({node_display}=T)</th><th>P({node_display}=F)</th></tr>'

        # Rows
        if len(parents) == 1:
            for val in [True, False]:
                prob_true = cpt.get((val,), 0.5)
                html += f'<tr><td>{"T" if val else "F"}</td>'
                html += f'<td>{prob_true:.3f}</td><td>{1-prob_true:.3f}</td></tr>'
        elif len(parents) == 2:
            for v1 in [True, False]:
                for v2 in [True, False]:
                    prob_true = cpt.get((v1, v2), 0.5)
                    html += f'<tr><td>{"T" if v1 else "F"}</td><td>{"T" if v2 else "F"}</td>'
                    html += f'<td>{prob_true:.3f}</td><td>{1-prob_true:.3f}</td></tr>'
        elif len(parents) == 3:
            for v1 in [True, False]:
                for v2 in [True, False]:
                    for v3 in [True, False]:
                        prob_true = cpt.get((v1, v2, v3), 0.5)
                        html += f'<tr><td>{"T" if v1 else "F"}</td><td>{"T" if v2 else "F"}</td><td>{"T" if v3 else "F"}</td>'
                        html += f'<td>{prob_true:.3f}</td><td>{1-prob_true:.3f}</td></tr>'

        html += '</table>'

    html += '</div>'
    return html


def build_network_svg(instance, highlight_query=None, highlight_evidence=None):
    """
    Generează SVG pentru rețeaua bayesiană.
    """
    network_key = instance["network_key"]
    network = NETWORKS[network_key]
    nodes = network["nodes"]
    edges = network["edges"]
    naming_style = instance.get("naming_style", "english")

    # Poziții pentru diferite rețele
    positions = {
        "weather": {
            "Cloudy": (200, 50),
            "Sprinkler": (100, 150),
            "Rain": (300, 150),
            "WetGrass": (200, 250)
        },
        "alarm": {
            "Burglary": (100, 50),
            "Earthquake": (300, 50),
            "Alarm": (200, 150),
            "JohnCalls": (100, 250),
            "MaryCalls": (300, 250)
        },
        "medical": {
            "Flu": (100, 50),
            "Cold": (300, 50),
            "Fever": (50, 150),
            "Cough": (200, 150),
            "Fatigue": (350, 150)
        },
        "traffic": {
            "Accident": (100, 50),
            "RushHour": (300, 50),
            "Traffic": (200, 130),
            "LateWakeup": (350, 130),
            "Late": (275, 220)
        },
        "student": {
            "Intelligence": (50, 50),
            "StudyHard": (200, 50),
            "ExamDifficulty": (350, 50),
            "Grade": (200, 150),
            "Recommendation": (200, 250)
        },
        "spam": {
            "Spam": (200, 50),
            "FreeWord": (50, 150),
            "WinnerWord": (150, 150),
            "HasLink": (250, 150),
            "KnownSender": (350, 150)
        }
    }

    pos = positions.get(network_key, {})

    # Dimensiuni SVG
    width = 420
    height = 300

    svg = f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}">'

    # Definește săgeata
    svg += '''
    <defs>
        <marker id="arrowhead" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto">
            <polygon points="0 0, 10 3.5, 0 7" fill="#666"/>
        </marker>
    </defs>
    '''

    # Desenează muchiile
    for src, dst in edges:
        if src in pos and dst in pos:
            x1, y1 = pos[src]
            x2, y2 = pos[dst]

            # Calculează punctele de start/end pe marginea elipselor
            dx = x2 - x1
            dy = y2 - y1
            dist = (dx**2 + dy**2)**0.5
            if dist > 0:
                # Ajustează pentru raza elipsei
                x1_adj = x1 + (dx/dist) * 40
                y1_adj = y1 + (dy/dist) * 20
                x2_adj = x2 - (dx/dist) * 40
                y2_adj = y2 - (dy/dist) * 20

                svg += f'<line x1="{x1_adj}" y1="{y1_adj}" x2="{x2_adj}" y2="{y2_adj}" '
                svg += 'stroke="#666" stroke-width="2" marker-end="url(#arrowhead)"/>'

    # Desenează nodurile
    for node in nodes:
        if node not in pos:
            continue

        x, y = pos[node]
        node_display = get_node_display_name(node, network_key, naming_style)

        # Culoare nod
        fill = "#fff"
        stroke = "#333"
        stroke_width = 2

        if highlight_query and node == highlight_query:
            fill = "#fff3cd"  # galben pentru query
            stroke = "#ffc107"
            stroke_width = 3
        elif highlight_evidence and node in highlight_evidence:
            if highlight_evidence[node]:
                fill = "#d4edda"  # verde pentru evidence=true
                stroke = "#28a745"
            else:
                fill = "#f8d7da"  # roșu pentru evidence=false
                stroke = "#dc3545"
            stroke_width = 3

        svg += f'<ellipse cx="{x}" cy="{y}" rx="40" ry="20" fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}"/>'
        svg += f'<text x="{x}" y="{y+5}" text-anchor="middle" font-size="12" font-family="Arial">{node_display}</text>'

    svg += '</svg>'
    return svg


def build_solution_explanation_html(solution, instance):
    """
    Construiește HTML cu explicație detaliată.
    """
    network_key = instance["network_key"]
    network = NETWORKS[network_key]
    nodes = network["nodes"]
    edges = network["edges"]
    cpts = instance["cpts"]
    query_var = instance["query_var"]
    query_val = instance["query_val"]
    evidence = instance["evidence"]
    naming_style = instance.get("naming_style", "english")
    precision = instance.get("precision", 4)

    query_display = get_node_display_name(query_var, network_key, naming_style)
    hidden_vars = solution["hidden_vars"]

    html = '<div class="explanation">'

    # Pasul 1: Identificare variabile
    html += '<div class="step">'
    html += '<h4>Pasul 1: Identificarea variabilelor</h4>'
    html += f'<p><strong>Query:</strong> {query_display} = {"T" if query_val else "F"}</p>'

    if evidence:
        ev_parts = []
        for var, val in evidence.items():
            var_display = get_node_display_name(var, network_key, naming_style)
            ev_parts.append(f'{var_display} = {"T" if val else "F"}')
        html += f'<p><strong>Evidență:</strong> {", ".join(ev_parts)}</p>'
    else:
        html += '<p><strong>Evidență:</strong> niciuna (probabilitate marginală)</p>'

    if hidden_vars:
        hidden_displays = [get_node_display_name(v, network_key, naming_style) for v in hidden_vars]
        html += f'<p><strong>Variabile ascunse:</strong> {", ".join(hidden_displays)}</p>'
    else:
        html += '<p><strong>Variabile ascunse:</strong> niciuna</p>'
    html += '</div>'

    # Pasul 2: Formula
    html += '<div class="step">'
    html += '<h4>Pasul 2: Formula de inferență</h4>'
    html += '<div class="formula-box">'

    if evidence:
        ev_str = ", ".join([get_node_display_name(v, network_key, naming_style) + "=" + ("T" if val else "F")
                          for v, val in evidence.items()])
        html += f'<p>P({query_display} | {ev_str}) = P({query_display}, {ev_str}) / P({ev_str})</p>'
    else:
        if hidden_vars:
            hv_str = ", ".join([get_node_display_name(v, network_key, naming_style) for v in hidden_vars])
            html += f'<p>P({query_display}) = Σ<sub>{hv_str}</sub> P({query_display}, {hv_str})</p>'
        else:
            html += f'<p>P({query_display}) se citește direct din CPT</p>'
    html += '</div></div>'

    # Pasul 3: Calcule detaliate
    html += '<div class="step">'
    html += '<h4>Pasul 3: Calculul probabilităților joint</h4>'

    for calc in solution["detailed_calculations"]:
        qv = calc["query_val"]
        html += f'<p><strong>Pentru {query_display} = {"T" if qv else "F"}:</strong></p>'

        if calc["combinations"]:
            html += '<table class="calc-table">'
            html += '<thead><tr>'

            # Header - toate variabilele
            all_vars = [query_var] + list(evidence.keys()) + hidden_vars
            for v in all_vars:
                html += f'<th>{get_node_display_name(v, network_key, naming_style)}</th>'
            html += '<th>P(joint)</th></tr></thead><tbody>'

            for combo in calc["combinations"]:
                html += '<tr>'
                for v in all_vars:
                    val = combo["assignment"].get(v, False)
                    html += f'<td>{"T" if val else "F"}</td>'
                html += f'<td>{combo["joint_prob"]:.6f}</td></tr>'

            html += '</tbody>'
            html += f'<tfoot><tr><td colspan="{len(all_vars)}"><strong>Σ</strong></td>'
            html += f'<td><strong>{calc["sum"]:.6f}</strong></td></tr></tfoot>'
            html += '</table>'
        else:
            html += f'<p>P(joint) = {calc["sum"]:.6f}</p>'

    html += '</div>'

    # Pasul 4: Normalizare
    html += '<div class="step">'
    html += '<h4>Pasul 4: Normalizare</h4>'

    total = solution["total_evidence"]
    alpha = solution["alpha"]

    true_sum = next((c["sum"] for c in solution["detailed_calculations"] if c["query_val"]), 0)
    false_sum = next((c["sum"] for c in solution["detailed_calculations"] if not c["query_val"]), 0)

    html += f'<p>P({query_display}=T, E) = {true_sum:.6f}</p>'
    html += f'<p>P({query_display}=F, E) = {false_sum:.6f}</p>'
    html += f'<p>P(E) = {true_sum:.6f} + {false_sum:.6f} = {total:.6f}</p>'
    html += f'<p>α = 1 / P(E) = 1 / {total:.6f} = {alpha:.6f}</p>'

    html += '</div>'

    # Pasul 5: Rezultat final
    html += '<div class="step result">'
    html += '<h4>Pasul 5: Rezultatul final</h4>'

    prob_true = true_sum * alpha if total > 0 else 0
    prob_false = false_sum * alpha if total > 0 else 0

    ev_str = ""
    if evidence:
        ev_str = " | " + ", ".join([get_node_display_name(v, network_key, naming_style) + "=" + ("T" if val else "F")
                                   for v, val in evidence.items()])

    html += f'<p>P({query_display}=T{ev_str}) = α × {true_sum:.6f} = <strong>{prob_true:.{precision}f}</strong></p>'
    html += f'<p>P({query_display}=F{ev_str}) = α × {false_sum:.6f} = <strong>{prob_false:.{precision}f}</strong></p>'

    # Verificare
    html += f'<p class="verification">Verificare: {prob_true:.{precision}f} + {prob_false:.{precision}f} = {prob_true + prob_false:.{precision}f} ✓</p>'

    # Răspuns final
    html += f'<p class="final-answer"><strong>Răspuns: P({query_display}={"T" if query_val else "F"}{ev_str}) = {solution["probability"]:.{precision}f}</strong></p>'

    html += '</div></div>'

    return html


def build_statement_html(instance):
    """
    Construiește HTML pentru enunțul întrebării.
    """
    network_key = instance["network_key"]
    network = NETWORKS[network_key]
    cpts = instance["cpts"]
    query_var = instance["query_var"]
    query_val = instance["query_val"]
    evidence = instance["evidence"]
    naming_style = instance.get("naming_style", "english")

    name_idx = instance.get("name_idx", 0)
    story_idx = instance.get("story_idx", 0)
    intro_idx = instance.get("intro_idx", 0)
    cpt_intro_idx = instance.get("cpt_intro_idx", 0)
    question_template_idx = instance.get("question_template_idx", 0)
    formula_idx = instance.get("formula_idx", 0)

    title = network["names"][name_idx % len(network["names"])]
    story = network["stories"][story_idx % len(network["stories"])]
    intro = INTRO_VARIATIONS[intro_idx % len(INTRO_VARIATIONS)]
    cpt_intro = CPT_INTROS[cpt_intro_idx % len(CPT_INTROS)]

    # Query formatat
    query_display = get_node_display_name(query_var, network_key, naming_style)

    if evidence:
        ev_parts = []
        for var, val in evidence.items():
            var_display = get_node_display_name(var, network_key, naming_style)
            ev_parts.append(f'{var_display} = {"T" if val else "F"}')
        query_formatted = f'P({query_display} = {"T" if query_val else "F"} | {", ".join(ev_parts)})'
    else:
        query_formatted = f'P({query_display} = {"T" if query_val else "F"})'

    html = f'<div class="bn-problem">'
    html += f'<h3>{network["icon"]} {title}</h3>'
    html += f'<p class="story">{story}</p>'

    html += f'<p><strong>{intro}</strong></p>'

    # SVG rețea
    svg = build_network_svg(instance, highlight_query=query_var, highlight_evidence=evidence)
    html += f'<div class="network-svg">{svg}</div>'

    # Tabele CPT
    html += f'<p><strong>{cpt_intro}</strong></p>'
    html += '<div class="cpt-tables">'

    nodes = network["nodes"]
    edges = network["edges"]

    for node in nodes:
        parents = get_parents(node, edges)
        cpt = cpts[node]
        html += build_cpt_html(node, parents, cpt, network_key, naming_style)

    html += '</div>'

    # Formula
    html += '<div class="formula-box">'
    html += f'<p><strong>Formula:</strong> {FORMULA_DISPLAYS[formula_idx % len(FORMULA_DISPLAYS)]}</p>'
    html += '</div>'

    # Cerința
    template = QUESTION_TEMPLATES[question_template_idx % len(QUESTION_TEMPLATES)]
    question_text = template.format(query_text=query_formatted)
    html += f'<p class="question-ask"><strong>Cerință:</strong> {question_text}</p>'

    html += '</div>'

    # CSS inline pentru formatare
    html += '''
    <style>
    .bn-problem { margin-bottom: 1rem; }
    .bn-problem .story { font-style: italic; color: #555; margin-bottom: 1rem; }
    .network-svg { margin: 1rem 0; }
    .network-svg svg { border: 1px solid #ddd; background: #fafafa; border-radius: 4px; }
    .cpt-tables { display: flex; flex-wrap: wrap; gap: 1rem; margin: 1rem 0; }
    .cpt-table { background: #f9f9f9; padding: 0.5rem; border-radius: 4px; border: 1px solid #e0e0e0; }
    .cpt-table p { margin: 0 0 0.5rem 0; font-size: 0.9rem; }
    .cpt { border-collapse: collapse; font-size: 0.85rem; }
    .cpt th, .cpt td { border: 1px solid #ddd; padding: 4px 8px; text-align: center; }
    .cpt th { background: #f0f0f0; }
    .formula-box { padding: 0.75rem; background: #f8f9fa; border-radius: 6px; border-left: 3px solid #333; margin: 1rem 0; }
    .question-ask { font-size: 1.1rem; margin-top: 1rem; }
    </style>
    '''

    return html, query_formatted


# ================================================================================
# FUNCȚII DE GENERARE INSTANȚĂ
# ================================================================================

def generate_bayesian_instance(difficulty="medium"):
    """
    Generează o instanță completă de rețea bayesiană.

    Dificultate:
    - easy: rețele simple (4 noduri), fără evidență sau 1 evidență, precizie 2 zecimale
    - medium: orice rețea, 1-2 evidențe, precizie 3 zecimale
    - hard: rețele complexe (5 noduri), 2 evidențe, precizie 4 zecimale
    """
    # Selectează rețele în funcție de dificultate
    if difficulty == "easy":
        # Rețele simple cu 4 noduri
        simple_networks = ["weather", "alarm"]
        network_key = random.choice(simple_networks)
    elif difficulty == "hard":
        # Rețele complexe cu 5 noduri
        complex_networks = ["medical", "traffic", "student", "spam"]
        network_key = random.choice(complex_networks)
    else:  # medium
        network_key = random.choice(list(NETWORKS.keys()))

    network = NETWORKS[network_key]
    nodes = network["nodes"]
    edges = network["edges"]

    # Generează CPT-uri
    cpts = generate_cpt_values(network_key)

    # Variații de stil
    naming_style = random.choice(NODE_NAMING_STYLES)
    prob_style = random.choice(PROB_DISPLAY_STYLES)

    # Precizie în funcție de dificultate
    if difficulty == "easy":
        precision = 2
    elif difficulty == "hard":
        precision = 4
    else:
        precision = random.choice([2, 3])

    # Alege tip query în funcție de dificultate
    if difficulty == "easy":
        # Preferă query-uri simple
        query_type = random.choice(["marginal", "conditional_single"])
    elif difficulty == "hard":
        # Preferă query-uri complexe
        query_type = random.choice(["conditional_multiple", "diagnostic", "conditional_single"])
    else:
        query_type = random.choice(list(QUERY_TYPES.keys()))

    # Alege variabila query (preferă noduri fără copii pentru diagnostic)
    children = {dst for src, dst in edges}
    roots = [n for n in nodes if n not in children]
    leaves = [n for n in nodes if not any(src == n for src, dst in edges)]

    if query_type == "diagnostic" and roots:
        query_var = random.choice(roots)  # Query pe cauză
    else:
        query_var = random.choice(nodes)

    query_val = random.choice([True, False])

    # Alege evidență
    evidence = {}
    available_for_evidence = [n for n in nodes if n != query_var]

    if query_type == "marginal":
        # Fără evidență
        pass
    elif query_type == "conditional_single":
        if available_for_evidence:
            ev_var = random.choice(available_for_evidence)
            evidence[ev_var] = random.choice([True, False])
    elif query_type == "conditional_multiple":
        num_evidence = min(2, len(available_for_evidence))
        ev_vars = random.sample(available_for_evidence, num_evidence)
        for ev_var in ev_vars:
            evidence[ev_var] = random.choice([True, False])
    elif query_type == "diagnostic":
        # Alege un efect ca evidență
        if leaves:
            effect_candidates = [l for l in leaves if l != query_var]
            if effect_candidates:
                ev_var = random.choice(effect_candidates)
                evidence[ev_var] = random.choice([True, False])

    # Indici pentru variație text
    name_idx = random.randint(0, len(network["names"]) - 1)
    story_idx = random.randint(0, len(network["stories"]) - 1)
    intro_idx = random.randint(0, len(INTRO_VARIATIONS) - 1)
    cpt_intro_idx = random.randint(0, len(CPT_INTROS) - 1)
    question_template_idx = random.randint(0, len(QUESTION_TEMPLATES) - 1)
    formula_idx = random.randint(0, len(FORMULA_DISPLAYS) - 1)

    instance = {
        "network_key": network_key,
        "cpts": cpts,
        "query_var": query_var,
        "query_val": query_val,
        "evidence": evidence,
        "query_type": query_type,
        "naming_style": naming_style,
        "prob_style": prob_style,
        "precision": precision,
        "name_idx": name_idx,
        "story_idx": story_idx,
        "intro_idx": intro_idx,
        "cpt_intro_idx": cpt_intro_idx,
        "question_template_idx": question_template_idx,
        "formula_idx": formula_idx
    }

    return instance


# ================================================================================
# FUNCȚII PRINCIPALE
# ================================================================================

def create_bayesian_question_data(difficulty="medium"):
    """
    Creează o întrebare completă de tip Bayesian Network.
    """
    instance = generate_bayesian_instance(difficulty=difficulty)
    solution = solve_bayesian_query(instance)

    statement_html, query_formatted = build_statement_html(instance)
    solution_explanation = build_solution_explanation_html(solution, instance)

    # Formatează răspunsul pentru afișare
    prob_formatted = format_probability(solution["probability"],
                                        instance["prob_style"],
                                        instance["precision"])

    # Solution text scurt
    solution_text = f'{query_formatted} = {prob_formatted}'

    # Serializează CPT-urile pentru stocare
    cpts_serializable = {}
    for node, cpt in instance["cpts"].items():
        cpts_serializable[node] = {str(k): v for k, v in cpt.items()}

    return {
        "type": "bayesian_network",
        "statement_html": statement_html,
        "solution_text": solution_text,
        "solution_explanation": solution_explanation,
        "probability": solution["probability"],
        "query_formatted": query_formatted,
        "precision": instance["precision"],
        "prob_style": instance["prob_style"],
        # Date pentru evaluare
        "network_key": instance["network_key"],
        "cpts": cpts_serializable,
        "query_var": instance["query_var"],
        "query_val": instance["query_val"],
        "evidence": {k: v for k, v in instance["evidence"].items()},
        "naming_style": instance["naming_style"]
    }


def evaluate_bayesian_answer(question_data, user_probability):
    """
    Evaluează răspunsul utilizatorului.

    Toleranțe:
    - Relativă: ±5% din valoarea corectă
    - Absolută: ±0.02
    """
    correct = question_data["probability"]

    if user_probability is None:
        return 0

    # Convertește din procent dacă e cazul
    if user_probability > 1:
        user_probability = user_probability / 100

    diff = abs(user_probability - correct)

    # Toleranță absolută
    abs_tolerance = 0.02

    # Toleranță relativă (5%)
    rel_tolerance = abs(correct * 0.05)

    tolerance = max(abs_tolerance, rel_tolerance)

    if diff <= tolerance:
        return 100
    elif diff <= tolerance * 2:
        return 75
    elif diff <= tolerance * 3:
        return 50
    elif diff <= tolerance * 5:
        return 25
    else:
        return 0


# ================================================================================
# FUNCȚII PENTRU CUSTOM SOLVER
# ================================================================================

def solve_custom_bayesian(network_key, cpts_data, query_var, query_val, evidence):
    """
    Rezolvă un query bayesian custom.
    """
    # Convertește CPT-urile din format serializat
    cpts = {}
    for node, cpt_data in cpts_data.items():
        cpts[node] = {}
        for key_str, value in cpt_data.items():
            # Parsează cheia tuple din string
            if key_str == "()" or key_str == "":
                key = ()
            else:
                # Parseăm "True" / "False" din string
                key_str_clean = key_str.strip("()")
                if key_str_clean:
                    parts = [p.strip() for p in key_str_clean.split(",")]
                    key = tuple(p == "True" for p in parts)
                else:
                    key = ()
            cpts[node] = {**cpts[node], key: float(value)}

    instance = {
        "network_key": network_key,
        "cpts": cpts,
        "query_var": query_var,
        "query_val": query_val,
        "evidence": evidence,
        "naming_style": "english",
        "precision": 4
    }

    solution = solve_bayesian_query(instance)
    explanation = build_solution_explanation_html(solution, instance)
    svg = build_network_svg(instance, highlight_query=query_var, highlight_evidence=evidence)

    return {
        "probability": solution["probability"],
        "explanation": explanation,
        "svg": svg
    }


# ================================================================================
# TEST
# ================================================================================

if __name__ == "__main__":
    # Test generare
    q = create_bayesian_question_data()
    print("=" * 60)
    print("Întrebare generată:")
    print(f"Rețea: {q['network_key']}")
    print(f"Query: {q['query_formatted']}")
    print(f"Probabilitate corectă: {q['probability']}")
    print(f"Precizie cerută: {q['precision']} zecimale")
    print("=" * 60)
