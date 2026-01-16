
from flask import Flask, render_template, request, session, redirect, url_for, jsonify
from questions.theory_manager import get_theory
from utils.answer_checker import check_answer
from questions.nash import create_nash_question_data, find_pure_nash, build_nash_explanation
from questions.minimax import create_minimax_question_data, build_tree2, build_tree3, alpha_beta, build_minimax_svg, build_minimax_explanation
from questions.csp import create_csp_question_data, parse_csp_text
from questions.qlearning import (
    create_qlearning_question_data,
    evaluate_qlearning_answer,
    solve_qlearning,
    build_grid_svg as build_qlearning_grid_svg,
    build_solution_explanation_html as build_qlearning_explanation_html,
    ALPHA_VALUES,
    GAMMA_VALUES as QLEARNING_GAMMA_VALUES,
    GRID_SIZES as QLEARNING_GRID_SIZES,
    ACTIONS,
    ACTION_NAMES
)
from questions.value_iteration import (
    create_value_iteration_question_data,
    evaluate_value_iteration_answer,
    solve_value_iteration,
    build_grid_svg as build_vi_grid_svg,
    build_solution_explanation_html as build_vi_explanation_html,
    GAMMA_VALUES as VI_GAMMA_VALUES,
    P_INTENDED_VALUES,
    GRID_SIZES as VI_GRID_SIZES
)
from questions.arc_consistency import (
    create_arc_consistency_question_data,
    evaluate_arc_consistency_answer,
    solve_arc_consistency,
    build_csp_svg as build_ac_svg,
    build_solution_explanation_html as build_ac_explanation_html,
    CONSTRAINT_TYPES as AC_CONSTRAINT_TYPES,
    THEMES as AC_THEMES
)
from questions.bayesian_network import (
    create_bayesian_question_data,
    evaluate_bayesian_answer,
    solve_custom_bayesian,
    build_network_svg as build_bn_svg,
    build_solution_explanation_html as build_bn_explanation_html,
    NETWORKS as BN_NETWORKS,
    QUERY_TYPES as BN_QUERY_TYPES
)
from questions.strategies import (
    generate_random_question as generate_strategy_question,
    generate_specific_question as generate_specific_strategy,
    generate_custom_question,
    check_strategy_answer,
    get_strategies_list,
    question_to_dict,
    dict_to_question,
    STRATEGIES
)

app = Flask(__name__)
app.secret_key = "CHANGE_ME_WITH_A_RANDOM_SECRET_KEY"

# Store questions in memory (for local use - avoids session cookie size limits)
questions_store = {}


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    import uuid

    num_questions = int(request.form.get("num_questions", "1"))
    topics = request.form.getlist("topics")
    difficulty = request.form.get("difficulty", "medium")  # easy, medium, hard

    if not topics:
        topics = ["nash", "minimax", "csp", "qlearning", "value_iteration", "arc_consistency", "bayesian_network"]

    questions = []
    for i in range(num_questions):
        topic = topics[i % len(topics)]
        if topic == "nash":
            q = create_nash_question_data(difficulty=difficulty)
        elif topic == "minimax":
            q = create_minimax_question_data(difficulty=difficulty)
        elif topic == "csp":
            q = create_csp_question_data(difficulty=difficulty)
        elif topic == "qlearning":
            q = create_qlearning_question_data(difficulty=difficulty)
        elif topic == "value_iteration":
            q = create_value_iteration_question_data(difficulty=difficulty)
        elif topic == "arc_consistency":
            q = create_arc_consistency_question_data(difficulty=difficulty)
        elif topic == "bayesian_network":
            q = create_bayesian_question_data(difficulty=difficulty)
        else:
            continue
        questions.append(q)

    # Store questions in memory with unique ID (avoids cookie size limit)
    test_id = str(uuid.uuid4())
    questions_store[test_id] = questions
    session["test_id"] = test_id

    return render_template("test.html", questions=questions)


@app.route("/evaluate", methods=["POST"])
def evaluate():
    test_id = session.get("test_id", "")
    questions = questions_store.get(test_id, [])
    evaluated = []

    for idx, q in enumerate(questions):
        q_type = q["type"]
        solution_text = q["solution_text"]
        solution_explanation = q["solution_explanation"]
        statement_html = q["statement_html"]
        score = 0
        user_summary = ""

        if q_type == "nash":
            exists_answer = request.form.get(f"q{idx}_nash_exists", "yes")
            row_str = request.form.get(f"q{idx}_nash_row", "0")
            col_str = request.form.get(f"q{idx}_nash_col", "0")
            try:
                row_idx = int(row_str)
                col_idx = int(col_str)
            except ValueError:
                row_idx, col_idx = 0, 0

            has_ne = q["has_ne"]
            ne_positions = {(pos[0], pos[1]) for pos in q["ne_positions"]}

            if exists_answer == "no":
                user_summary = "ai răspuns: nu există echilibru Nash pur."
                if not has_ne:
                    score = 100
                else:
                    score = 0
            else:
                user_summary = (
                    f"ai răspuns: există echilibru Nash pur, cu profilul "
                    f"(A{row_idx + 1}, B{col_idx + 1})."
                )
                if not has_ne:
                    score = 0
                else:
                    base = 50
                    extra = 50 if (row_idx, col_idx) in ne_positions else 0
                    score = base + extra

        elif q_type == "minimax":
            root_str = request.form.get(f"q{idx}_minimax_root", "").strip()
            leaves_str = request.form.get(f"q{idx}_minimax_leaves", "").strip()
            root_val_user = None
            leaves_user = None
            try:
                if root_str != "":
                    root_val_user = int(root_str)
            except ValueError:
                root_val_user = None
            try:
                if leaves_str != "":
                    leaves_user = int(leaves_str)
            except ValueError:
                leaves_user = None

            correct_root = q["root_value"]
            correct_leaves = q["visited_leaves"]

            parts = []
            if root_val_user is not None:
                parts.append(f"Valoare rădăcină = {root_val_user}")
            else:
                parts.append("Valoare rădăcină nedefinită")
            if leaves_user is not None:
                parts.append(f"frunze evaluate = {leaves_user}")
            else:
                parts.append("număr frunze nedefinit")
            user_summary = ", ".join(parts)

            score_root = 50 if (root_val_user == correct_root) else 0
            score_leaves = 50 if (leaves_user == correct_leaves) else 0
            score = score_root + score_leaves

        elif q_type == "csp":
            vars_list = q["vars"]
            solution = q["solution_assignment"]
            user_vals = {}
            correct_count = 0
            parts = []
            for v in vars_list:
                val_str = request.form.get(f"q{idx}_csp_{v}", "").strip()
                try:
                    val = int(val_str) if val_str != "" else None
                except ValueError:
                    val = None
                user_vals[v] = val
                parts.append(f"{v} = {val if val is not None else 'nedefinit'}")
                if val is not None and val == solution[v]:
                    correct_count += 1
            user_summary = ", ".join(parts)
            total = len(vars_list) if vars_list else 1
            score = int(correct_count * 100 / total)

        elif q_type == "qlearning":
            states = q["states"]
            actions = q["actions"]
            goal_state = q["goal_state"]
            trap_state = q["trap_state"]

            # Collect user Q-values using indices
            user_Q = {}
            for s_idx, s in enumerate(states):
                user_Q[s] = {}
                for a_idx, a in enumerate(actions):
                    key = f"q{idx}_Q_{s_idx}_{a_idx}"
                    try:
                        user_Q[s][a] = float(request.form.get(key, "0"))
                    except ValueError:
                        user_Q[s][a] = 0.0

            # Collect user policy using indices
            user_policy = {}
            for s_idx, s in enumerate(states):
                if s != goal_state and s != trap_state:
                    policy_key = f"q{idx}_policy_{s_idx}"
                    policy_val = request.form.get(policy_key, "")
                    # Convert action index back to action name
                    if policy_val == "oricare":
                        user_policy[s] = "oricare"
                    else:
                        try:
                            action_idx = int(policy_val)
                            user_policy[s] = actions[action_idx] if 0 <= action_idx < len(actions) else ""
                        except (ValueError, IndexError):
                            user_policy[s] = ""

            # Evaluate
            score = evaluate_qlearning_answer(q, user_Q, user_policy)

            # Build user summary
            policy_parts = [f"{s}→{user_policy.get(s, '?')}" for s in states if s != goal_state and s != trap_state]
            user_summary = f"Politica: {', '.join(policy_parts)}"

        elif q_type == "value_iteration":
            rows = q["rows"]
            cols = q["cols"]
            walls = q["walls"]
            terminals_keys = set(q["terminals"].keys())
            walls_keys = set(f"{w[0]},{w[1]}" for w in walls)

            # Collect user utilities
            user_utilities = {}
            for r in range(rows):
                for c in range(cols):
                    key = f"{r},{c}"
                    if key in terminals_keys or key in walls_keys:
                        continue
                    form_key = f"q{idx}_U_{r}_{c}"
                    try:
                        user_utilities[key] = float(request.form.get(form_key, "0"))
                    except ValueError:
                        user_utilities[key] = 0.0

            # Collect user policy
            user_policy = {}
            for r in range(rows):
                for c in range(cols):
                    key = f"{r},{c}"
                    if key in terminals_keys or key in walls_keys:
                        continue
                    form_key = f"q{idx}_policy_{r}_{c}"
                    user_policy[key] = request.form.get(form_key, "")

            # Evaluate
            score = evaluate_value_iteration_answer(q, user_utilities, user_policy)

            # Build user summary
            policy_parts = [f"({r},{c})→{user_policy.get(f'{r},{c}', '?')}"
                          for r in range(rows) for c in range(cols)
                          if f"{r},{c}" not in terminals_keys and f"{r},{c}" not in walls_keys]
            user_summary = f"Politica: {', '.join(policy_parts[:5])}..."

        elif q_type == "arc_consistency":
            variables = q["variables"]

            # Check if user marked as consistent
            user_consistent = request.form.get(f"q{idx}_consistent", "yes") == "yes"

            # Collect user domains
            user_domains = {}
            for var in variables:
                domain_str = request.form.get(f"q{idx}_domain_{var}", "").strip()
                if domain_str:
                    # Parse domain string (comma-separated or range)
                    try:
                        if "-" in domain_str and "," not in domain_str:
                            # Range format: 1-5
                            parts = domain_str.split("-")
                            start, end = int(parts[0]), int(parts[1])
                            user_domains[var] = list(range(start, end + 1))
                        else:
                            # Comma-separated: 1,2,3,4
                            vals = [int(v.strip()) for v in domain_str.split(",") if v.strip()]
                            user_domains[var] = vals
                    except:
                        user_domains[var] = []
                else:
                    user_domains[var] = []

            # Evaluate
            score = evaluate_arc_consistency_answer(q, user_domains, user_consistent)

            # Build user summary
            if not user_consistent:
                user_summary = "Inconsistent (cel puțin un domeniu vid)"
            else:
                domains_str = ", ".join([f"D({v})={{{','.join(map(str, user_domains.get(v, [])))}}}" for v in variables[:3]])
                user_summary = f"Consistent: {domains_str}..."

        elif q_type == "bayesian_network":
            # Obține probabilitatea de la utilizator
            prob_str = request.form.get(f"q{idx}_probability", "")
            try:
                user_probability = float(prob_str) if prob_str else None
            except:
                user_probability = None

            # Evaluare
            score = evaluate_bayesian_answer(q, user_probability)

            # User summary
            if user_probability is not None:
                user_summary = f"P = {user_probability:.4f}"
            else:
                user_summary = "Nu a fost introdus răspuns"

        evaluated.append({
            "statement_html": statement_html,
            "solution_text": solution_text,
            "solution_explanation": solution_explanation,
            "user_summary": user_summary,
            "score": score,
        })

    return render_template("results.html", evaluated=evaluated)


# Custom problem pages
@app.route("/custom/nash", methods=["GET"])
def custom_nash():
    return render_template("custom_nash.html")


@app.route("/custom/minimax", methods=["GET"])
def custom_minimax():
    return render_template("custom_minimax.html")


@app.route("/custom/csp", methods=["GET"])
def custom_csp():
    return render_template("custom_csp.html")


@app.route("/custom/qlearning", methods=["GET"])
def custom_qlearning():
    return render_template("custom_qlearning.html",
                          alphas=ALPHA_VALUES,
                          gammas=QLEARNING_GAMMA_VALUES,
                          grid_sizes=QLEARNING_GRID_SIZES,
                          actions=ACTIONS,
                          action_names=ACTION_NAMES)


@app.route("/custom/value_iteration", methods=["GET"])
def custom_value_iteration():
    return render_template("custom_value_iteration.html",
                          gammas=VI_GAMMA_VALUES,
                          p_values=P_INTENDED_VALUES,
                          grid_sizes=VI_GRID_SIZES)


@app.route("/custom/arc_consistency", methods=["GET"])
def custom_arc_consistency():
    return render_template("custom_arc_consistency.html",
                          constraint_types=AC_CONSTRAINT_TYPES,
                          themes=AC_THEMES)


@app.route("/custom/bayesian", methods=["GET"])
def custom_bayesian():
    return render_template("custom_bayesian.html",
                          networks=BN_NETWORKS,
                          query_types=BN_QUERY_TYPES)


# API endpoints for solving custom problems
@app.route("/solve_nash", methods=["POST"])
def solve_nash():
    data = request.get_json()
    payoff1 = data.get("payoff1", [])
    payoff2 = data.get("payoff2", [])

    if not payoff1 or not payoff2:
        return jsonify({"error": "Matricele de payoff sunt goale"}), 400

    ne_positions = find_pure_nash(payoff1, payoff2)
    explanation = build_nash_explanation(payoff1, payoff2, ne_positions)

    if not ne_positions:
        solution_text = "Nu există niciun echilibru Nash pur în acest joc."
    elif len(ne_positions) == 1:
        i, j = ne_positions[0]
        solution_text = f"Există un singur echilibru Nash pur: (A{i + 1}, B{j + 1})."
    else:
        eq_str = ", ".join([f"(A{i + 1}, B{j + 1})" for (i, j) in ne_positions])
        solution_text = f"Există mai multe echilibre Nash pure: {eq_str}."

    return jsonify({
        "solution_text": solution_text,
        "explanation": explanation,
        "ne_positions": [[i, j] for (i, j) in ne_positions]
    })


@app.route("/preview_minimax", methods=["POST"])
def preview_minimax():
    data = request.get_json()
    depth = data.get("depth", 2)
    leaves = data.get("leaves", [])

    instance = build_minimax_instance(depth, leaves)
    svg = build_minimax_svg(instance)

    return jsonify({"svg": svg})


@app.route("/solve_minimax", methods=["POST"])
def solve_minimax():
    data = request.get_json()
    depth = data.get("depth", 2)
    leaves = data.get("leaves", [])

    instance = build_minimax_instance(depth, leaves)

    # Build tree and run alpha-beta
    if depth == 2:
        tree = build_tree2(leaves[0:2], leaves[2:4])
    else:
        left_pairs = [leaves[0:2], leaves[2:4]]
        right_pairs = [leaves[4:6], leaves[6:8]]
        tree = build_tree3(left_pairs, right_pairs)

    visited = [0]
    root_val = alpha_beta(tree, float("-inf"), float("inf"), visited)

    instance["root_value"] = root_val
    instance["visited_leaves"] = visited[0]

    svg = build_minimax_svg(instance)
    explanation = build_minimax_explanation(instance)

    solution_text = f"Valoarea rădăcinii = {root_val}, frunze evaluate = {visited[0]}."

    return jsonify({
        "solution_text": solution_text,
        "svg": svg,
        "explanation": explanation
    })


def build_minimax_instance(depth, leaves):
    """Helper function to build instance dict from depth and leaves."""
    if depth == 2:
        return {
            "depth": 2,
            "left_leaves_2": leaves[0:2],
            "right_leaves_2": leaves[2:4],
            "root_value": 0,
            "visited_leaves": 0
        }
    else:
        return {
            "depth": 3,
            "left_pairs_3": [leaves[0:2], leaves[2:4]],
            "right_pairs_3": [leaves[4:6], leaves[6:8]],
            "root_value": 0,
            "visited_leaves": 0
        }


@app.route("/solve_qlearning", methods=["POST"])
def solve_qlearning_route():
    data = request.get_json()

    rows = int(data.get("rows", 2))
    cols = int(data.get("cols", 3))
    states = data.get("states", [])
    observations = data.get("observations", [])
    alpha = float(data.get("alpha", 0.1))
    gamma = float(data.get("gamma", 0.9))
    goal_state = data.get("goal_state", "")
    trap_state = data.get("trap_state", "")
    goal_reward = int(data.get("goal_reward", 10))
    trap_reward = int(data.get("trap_reward", -10))
    step_reward = int(data.get("step_reward", 0))

    if not states:
        return jsonify({"error": "Nu exista stări definite"}), 400

    if not observations:
        return jsonify({"error": "Nu exista observatii definite"}), 400

    # Build instance
    instance = {
        "states": states,
        "actions": list(ACTIONS),
        "observations": observations,
        "alpha": alpha,
        "gamma": gamma,
        "rows": rows,
        "cols": cols,
        "goal_state": goal_state,
        "trap_state": trap_state,
        "goal_idx": states.index(goal_state) if goal_state in states else 0,
        "trap_idx": states.index(trap_state) if trap_state in states else 1,
        "goal_icon": "⭐",
        "trap_icon": "💀",
        "goal_reward": goal_reward,
        "trap_reward": trap_reward,
        "step_reward": step_reward,
        "formula_display": "Q(s,a) ← Q(s,a) + α[R + γ·max Q(s',a') - Q(s,a)]"
    }

    solution = solve_qlearning(instance)
    explanation = build_qlearning_explanation_html(solution, instance)
    svg = build_qlearning_grid_svg(instance, solution)

    # Build policy text
    policy_parts = []
    for s in states:
        p = solution["policy"].get(s, {})
        if not p.get("is_terminal"):
            policy_parts.append(f"{s} → {p.get('action', '?')}")

    return jsonify({
        "Q": solution["Q"],
        "policy": {s: p.get("action", "") for s, p in solution["policy"].items()},
        "policy_text": ", ".join(policy_parts),
        "explanation": explanation,
        "svg": svg
    })


@app.route("/solve_value_iteration", methods=["POST"])
def solve_value_iteration_route():
    data = request.get_json()

    rows = int(data.get("rows", 3))
    cols = int(data.get("cols", 4))
    gamma = float(data.get("gamma", 0.9))
    p_intended = float(data.get("p_intended", 0.8))
    living_reward = float(data.get("living_reward", -0.04))
    num_iterations = int(data.get("num_iterations", 3))

    # Parse walls: list of [r,c] arrays
    walls_data = data.get("walls", [])
    walls = [(w[0], w[1]) for w in walls_data]

    # Parse terminals: dict of "r,c" -> reward
    terminals_data = data.get("terminals", {})
    terminals = {}
    for key, reward in terminals_data.items():
        parts = key.split(",")
        r, c = int(parts[0]), int(parts[1])
        terminals[(r, c)] = float(reward)

    if not terminals:
        return jsonify({"error": "Trebuie să existe cel puțin o stare terminală (goal sau trap)"}), 400

    # Find goal and trap positions
    goal_pos = None
    trap_pos = None
    for (r, c), reward in terminals.items():
        if reward > 0 and goal_pos is None:
            goal_pos = (r, c)
        elif reward < 0 and trap_pos is None:
            trap_pos = (r, c)

    # If no positive reward, use first terminal as goal
    if goal_pos is None and terminals:
        goal_pos = list(terminals.keys())[0]
    if trap_pos is None and len(terminals) > 1:
        trap_pos = [k for k in terminals.keys() if k != goal_pos][0]

    # Build instance
    instance = {
        "rows": rows,
        "cols": cols,
        "gamma": gamma,
        "p_intended": p_intended,
        "walls": walls,
        "terminals": terminals,
        "living_reward": living_reward,
        "num_iterations": num_iterations,
        "naming_style": "coords",
        "goal_pos": goal_pos,
        "trap_pos": trap_pos,
        "goal_icon": "+",
        "trap_icon": "-"
    }

    solution = solve_value_iteration(instance)
    explanation = build_vi_explanation_html(solution, instance)
    svg = build_vi_grid_svg(instance, solution["U_history"][-1], solution["policy"])

    # Build solution text
    policy_parts = []
    for r in range(rows):
        for c in range(cols):
            key = (r, c)
            if key not in walls and key not in terminals:
                action = solution["policy"].get(key, "?")
                policy_parts.append(f"({r},{c})→{action}")

    utilities_text = ", ".join(f"U({r},{c})={solution['U_history'][-1].get((r,c), 0):.2f}"
                               for r in range(rows) for c in range(cols)
                               if (r, c) not in walls and (r, c) not in terminals)

    return jsonify({
        "utilities": {f"{r},{c}": solution["U_history"][-1].get((r, c), 0)
                     for r in range(rows) for c in range(cols)},
        "policy": {f"{r},{c}": solution["policy"].get((r, c), "")
                  for r in range(rows) for c in range(cols)},
        "policy_text": ", ".join(policy_parts),
        "utilities_text": utilities_text,
        "explanation": explanation,
        "svg": svg
    })


@app.route("/solve_arc_consistency", methods=["POST"])
def solve_arc_consistency_route():
    data = request.get_json()

    variables = data.get("variables", [])
    domains_data = data.get("domains", {})
    constraints_data = data.get("constraints", [])

    if not variables:
        return jsonify({"error": "Nu există variabile definite"}), 400

    if not constraints_data:
        return jsonify({"error": "Nu există constrângeri definite"}), 400

    # Parse domains
    domains = {}
    for var in variables:
        domain_str = domains_data.get(var, "")
        if isinstance(domain_str, list):
            domains[var] = domain_str
        elif isinstance(domain_str, str):
            try:
                if "-" in domain_str and "," not in domain_str:
                    parts = domain_str.split("-")
                    start, end = int(parts[0].strip()), int(parts[1].strip())
                    domains[var] = list(range(start, end + 1))
                else:
                    domains[var] = [int(v.strip()) for v in domain_str.split(",") if v.strip()]
            except:
                domains[var] = []
        else:
            domains[var] = []

    # Parse constraints
    constraints = []
    for c in constraints_data:
        constraint = {
            "v1": c.get("v1"),
            "v2": c.get("v2"),
            "type": c.get("type", "neq"),
            "const": c.get("const")
        }
        constraints.append(constraint)

    # Build instance
    instance = {
        "variables": variables,
        "domains": domains,
        "constraints": constraints
    }

    solution = solve_arc_consistency(instance)
    explanation = build_ac_explanation_html(solution, instance)
    svg = build_ac_svg(instance, solution["domains_final"])

    # Format domains for response
    domains_final_str = {
        var: list(solution["domains_final"].get(var, []))
        for var in variables
    }

    return jsonify({
        "consistent": solution["consistent"],
        "domains_final": domains_final_str,
        "inconsistent_var": solution["inconsistent_var"],
        "explanation": explanation,
        "svg": svg
    })


@app.route("/solve_csp", methods=["POST"])
def solve_csp_custom():
    data = request.get_json()
    variables = data.get("variables", [])
    domains = data.get("domains", {})
    constraints_data = data.get("constraints", [])

    if not variables:
        return jsonify({"error": "Nu există variabile definite"}), 400

    # Convert domains values to proper format
    for var in domains:
        domains[var] = [int(v) if isinstance(v, (int, float)) or (isinstance(v, str) and str(v).lstrip('-').isdigit()) else v for v in domains[var]]

    # Build constraint functions
    constraints = []
    for c in constraints_data:
        if c["type"] == "alldiff":
            vars_list = c["vars"]
            constraints.append((
                c["text"],
                lambda a, vl=vars_list: len(set(a.get(v) for v in vl if v in a)) == len([v for v in vl if v in a])
            ))
        elif c["type"] == "binary":
            var1, var2 = c["vars"]
            relation = c["relation"]
            constraint_name = c["text"]

            if relation == "!=":
                constraints.append((constraint_name, lambda a, v1=var1, v2=var2: a.get(v1) != a.get(v2) if v1 in a and v2 in a else True))
            elif relation == "<":
                constraints.append((constraint_name, lambda a, v1=var1, v2=var2: a.get(v1) < a.get(v2) if v1 in a and v2 in a else True))
            elif relation == ">":
                constraints.append((constraint_name, lambda a, v1=var1, v2=var2: a.get(v1) > a.get(v2) if v1 in a and v2 in a else True))
            elif relation == "<=":
                constraints.append((constraint_name, lambda a, v1=var1, v2=var2: a.get(v1) <= a.get(v2) if v1 in a and v2 in a else True))
            elif relation == ">=":
                constraints.append((constraint_name, lambda a, v1=var1, v2=var2: a.get(v1) >= a.get(v2) if v1 in a and v2 in a else True))
            elif relation == "==":
                constraints.append((constraint_name, lambda a, v1=var1, v2=var2: a.get(v1) == a.get(v2) if v1 in a and v2 in a else True))

        elif c["type"] == "arithmetic":
            # Constrângere aritmetică: var1 op operand2 relation result
            # Ex: X + Y == 6, X * 2 <= Y
            v1 = c["var1"]
            op = c["op"]
            op2 = c["operand2"]
            rel = c["relation"]
            res = c["result"]
            constraint_name = c["text"]

            def make_arith_constraint(var1, op, operand2, relation, result):
                def check(a):
                    # Obține valoarea var1
                    if var1 not in a:
                        return True
                    val1 = a[var1]

                    # Obține operand2 (poate fi variabilă sau constantă)
                    if isinstance(operand2, str):
                        if operand2 not in a:
                            return True
                        val2 = a[operand2]
                    else:
                        val2 = operand2

                    # Calculează expresia
                    if op == '+':
                        expr_val = val1 + val2
                    elif op == '-':
                        expr_val = val1 - val2
                    elif op == '*':
                        expr_val = val1 * val2
                    elif op == '/':
                        if val2 == 0:
                            return False
                        expr_val = val1 / val2
                    else:
                        return True

                    # Obține result (poate fi variabilă sau constantă)
                    if isinstance(result, str):
                        if result not in a:
                            return True
                        res_val = a[result]
                    else:
                        res_val = result

                    # Compară
                    if relation == '==':
                        return expr_val == res_val
                    elif relation == '!=':
                        return expr_val != res_val
                    elif relation == '<':
                        return expr_val < res_val
                    elif relation == '>':
                        return expr_val > res_val
                    elif relation == '<=':
                        return expr_val <= res_val
                    elif relation == '>=':
                        return expr_val >= res_val
                    return True
                return check

            constraints.append((constraint_name, make_arith_constraint(v1, op, op2, rel, res)))

    # Solve CSP
    solution, tree = solve_csp_backtrack(domains, constraints, {})
    svg = svg_csp_tree_custom(tree)

    if solution is None:
        solution_text = "Nu există soluție pentru această problemă CSP."
    else:
        sol_str = ", ".join(f"{k} = {v}" for k, v in sorted(solution.items()))
        solution_text = f"Soluție găsită: {sol_str}"

    explanation = (
        "Algoritmul folosește Backtracking cu euristica MRV (Minimum Remaining Values) și Forward Checking.<br>"
        "MRV selectează variabila cu cel mai mic domeniu rămas.<br>"
        "Forward Checking elimină din domeniile variabilelor neasignate valorile incompatibile cu asignarea curentă.<br>"
        "Dacă un domeniu devine vid, algoritmul face backtrack și încearcă altă valoare."
    )

    return jsonify({
        "solution_text": solution_text,
        "svg": svg,
        "explanation": explanation
    })


def check_constraints_custom(assign, constraints):
    """Check if assignment satisfies all constraints."""
    for name, func in constraints:
        try:
            if not func(assign):
                return False
        except (KeyError, TypeError):
            continue
    return True


def select_mrv_variable_custom(assign, domains):
    """Select variable with minimum remaining values."""
    unassigned = [v for v in domains if v not in assign]
    if not unassigned:
        return None
    return min(unassigned, key=lambda v: len(domains[v]))


def forward_check_custom(var, value, domains, constraints, assign):
    """Apply forward checking after assigning var=value."""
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
            if not check_constraints_custom(assign_tmp2, constraints):
                to_remove.append(val)

        for val in to_remove:
            new_domains[other].remove(val)

        if len(new_domains[other]) == 0:
            return None

    return new_domains


def solve_csp_backtrack(domains, constraints, partial):
    """Main CSP solver with backtracking."""
    tree = []
    solution = csp_backtrack_custom(partial.copy(), domains, constraints, tree)
    return solution, tree


def csp_backtrack_custom(assign, domains, constraints, tree):
    """Recursive backtracking with MRV and forward checking."""
    if len(assign) == len(domains):
        tree.append({"var": None, "value": None, "status": "solution", "assign": dict(assign)})
        return assign

    var = select_mrv_variable_custom(assign, domains)
    if var is None:
        return None

    for val in domains[var]:
        tree.append({"var": var, "value": val, "status": "try", "assign": dict(assign)})

        if not check_constraints_custom({**assign, var: val}, constraints):
            tree.append({"var": var, "value": val, "status": "fc_fail", "assign": {**assign, var: val}})
            continue

        new_domains = forward_check_custom(var, val, domains, constraints, assign)
        if new_domains is None:
            tree.append({"var": var, "value": val, "status": "fc_fail", "assign": {**assign, var: val}})
            continue

        result = csp_backtrack_custom({**assign, var: val}, new_domains, constraints, tree)
        if result is not None:
            tree.append({"var": var, "value": val, "status": "ok", "assign": {**assign, var: val}})
            return result

    return None


def svg_csp_tree_custom(tree):
    """Generate SVG visualization of CSP search tree with proper 2D layout."""
    if not tree:
        return ""

    # Construiește arborele de căutare ca o structură de noduri
    # Fiecare nod are: id, var, value, status, assign, children, parent

    class TreeNode:
        def __init__(self, idx, var, value, status, assign):
            self.idx = idx
            self.var = var
            self.value = value
            self.status = status
            self.assign = assign
            self.children = []
            self.parent = None
            self.x = 0
            self.y = 0

    # Creăm nodul rădăcină (Start)
    root = TreeNode(0, None, None, "start", {})
    nodes_by_assign = {(): root}  # assign tuple -> TreeNode

    # Parcurgem tree-ul și construim structura
    node_list = [root]

    for i, entry in enumerate(tree):
        var = entry.get("var")
        value = entry.get("value")
        status = entry.get("status")
        assign = entry.get("assign", {})

        if status == "start":
            continue  # Deja avem rădăcina

        # Pentru nodurile "try" și "fc_fail", creăm un nou nod în arbore
        if status in ("try", "fc_fail"):
            # Găsim părintele: assign fără variabila curentă
            parent_assign = {k: v for k, v in assign.items() if k != var}
            parent_key = tuple(sorted(parent_assign.items()))

            parent_node = nodes_by_assign.get(parent_key, root)

            # Verificăm dacă avem deja un nod pentru această asignare
            node_key = tuple(sorted(assign.items()))

            # Pentru "try", creăm nodul doar dacă nu există deja
            if status == "try":
                if node_key not in nodes_by_assign:
                    new_node = TreeNode(len(node_list), var, value, status, dict(assign))
                    new_node.parent = parent_node
                    parent_node.children.append(new_node)
                    nodes_by_assign[node_key] = new_node
                    node_list.append(new_node)

            # Pentru "fc_fail", actualizăm status-ul nodului existent sau creăm unul nou
            elif status == "fc_fail":
                if node_key in nodes_by_assign:
                    # Actualizăm status-ul dacă nodul există și e "try"
                    existing = nodes_by_assign[node_key]
                    if existing.status == "try":
                        existing.status = "fc_fail"
                else:
                    # Creăm nod nou cu status fc_fail
                    new_node = TreeNode(len(node_list), var, value, "fc_fail", dict(assign))
                    new_node.parent = parent_node
                    parent_node.children.append(new_node)
                    nodes_by_assign[node_key] = new_node
                    node_list.append(new_node)

        elif status == "ok":
            # Marcăm nodul ca parte din soluție
            node_key = tuple(sorted(assign.items()))
            if node_key in nodes_by_assign:
                nodes_by_assign[node_key].status = "ok"

        elif status == "solution":
            # Adăugăm nodul soluție
            parent_assign = dict(assign)
            parent_key = tuple(sorted(parent_assign.items()))
            parent_node = nodes_by_assign.get(parent_key, root)

            # Marcăm părintele ca OK
            if parent_node and parent_node.status == "try":
                parent_node.status = "ok"

            # Creăm nodul soluție
            sol_node = TreeNode(len(node_list), None, None, "solution", dict(assign))
            sol_node.parent = parent_node
            parent_node.children.append(sol_node)
            node_list.append(sol_node)

    # Calculăm pozițiile nodurilor folosind algoritmul Reingold-Tilford simplificat
    def calculate_width(node):
        """Calculează lățimea subarborelui."""
        if not node.children:
            return 1
        return sum(calculate_width(c) for c in node.children)

    def assign_positions(node, x_offset, depth):
        """Asignează pozițiile x și y nodurilor."""
        node.y = depth * 80 + 50

        if not node.children:
            node.x = x_offset * 70 + 50
            return x_offset + 1

        # Procesează copiii
        current_x = x_offset
        child_positions = []
        for child in node.children:
            child_start = current_x
            current_x = assign_positions(child, current_x, depth + 1)
            child_positions.append((child_start, current_x - 1))

        # Centrează părintele deasupra copiilor
        if node.children:
            first_child_x = node.children[0].x
            last_child_x = node.children[-1].x
            node.x = (first_child_x + last_child_x) / 2

        return current_x

    assign_positions(root, 0, 0)

    # Calculăm dimensiunile SVG
    all_x = [n.x for n in node_list]
    all_y = [n.y for n in node_list]

    if not all_x or not all_y:
        return ""

    width = max(400, int(max(all_x)) + 80)
    height = max(200, int(max(all_y)) + 80)

    # Generăm SVG
    svg = []
    svg.append(f'<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">')
    svg.append('<style>text{font-family:Arial,sans-serif;font-size:11px;}</style>')

    # Desenăm liniile (edges)
    for node in node_list:
        if node.parent:
            px, py = node.parent.x, node.parent.y
            cx, cy = node.x, node.y
            svg.append(f'<line x1="{px:.1f}" y1="{py + 20:.1f}" x2="{cx:.1f}" y2="{cy - 20:.1f}" stroke="#888" stroke-width="1.5"/>')

    # Desenăm nodurile
    for node in node_list:
        x, y = node.x, node.y

        # Culoarea în funcție de status
        colors = {
            "start": ("#333", "white"),
            "try": ("#666", "white"),
            "ok": ("#28a745", "#e8f5e9"),
            "fc_fail": ("#dc3545", "#ffebee"),
            "solution": ("#007bff", "#e3f2fd"),
        }
        stroke_color, fill_color = colors.get(node.status, ("#333", "white"))

        # Label
        if node.status == "solution":
            label = "SOL"
        elif node.var is None:
            label = "Start"
        else:
            label = f'{node.var}={node.value}'

        # Desenăm cercul
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="22" stroke="{stroke_color}" stroke-width="2" fill="{fill_color}"/>')

        # Desenăm textul
        svg.append(f'<text x="{x:.1f}" y="{y + 4:.1f}" text-anchor="middle" fill="{stroke_color}" font-weight="bold">{label}</text>')

    svg.append("</svg>")
    return "".join(svg)


@app.route("/parse_csp", methods=["POST"])
def parse_csp_endpoint():
    """Parsează text natural și returnează variabile, domenii, constrângeri."""
    data = request.get_json()
    text = data.get("text", "")

    if not text.strip():
        return jsonify({"error": "Textul este gol. Descrie problema CSP."}), 400

    result = parse_csp_text(text)

    if result["errors"]:
        return jsonify({
            "error": "<br>".join(result["errors"]),
            "warnings": result["warnings"]
        }), 400

    # Convertește domeniile în format pentru frontend (liste de stringuri)
    domains_formatted = {}
    for var, vals in result["domains"].items():
        domains_formatted[var] = ", ".join(str(v) for v in vals)

    return jsonify({
        "variables": result["variables"],
        "domains": domains_formatted,
        "constraints": result["constraints"],
        "warnings": result["warnings"]
    })


@app.route("/solve_bayesian", methods=["POST"])
def solve_bayesian_route():
    data = request.get_json()

    network_key = data.get("network_key", "weather")
    cpts_data = data.get("cpts", {})
    query_var = data.get("query_var", "")
    query_val = data.get("query_val", True)
    evidence_data = data.get("evidence", {})

    if not query_var:
        return jsonify({"error": "Nu a fost selectată variabila query"}), 400

    if network_key not in BN_NETWORKS:
        return jsonify({"error": "Rețea necunoscută"}), 400

    # Convertește evidence în format boolean
    evidence = {}
    for var, val in evidence_data.items():
        if isinstance(val, bool):
            evidence[var] = val
        elif isinstance(val, str):
            evidence[var] = val.lower() in ("true", "t", "1", "yes", "da")
        else:
            evidence[var] = bool(val)

    # Convertește query_val în boolean
    if isinstance(query_val, str):
        query_val = query_val.lower() in ("true", "t", "1", "yes", "da")
    else:
        query_val = bool(query_val)

    try:
        result = solve_custom_bayesian(network_key, cpts_data, query_var, query_val, evidence)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": f"Eroare la calcul: {str(e)}"}), 500


# =====================================================
# STRATEGII - Alege Strategia Optimă
# =====================================================

# Store pentru întrebări strategie (evită limite cookie)
strategy_store = {}


@app.route("/strategy", methods=["GET"])
def strategy_page():
    """Pagina pentru alegerea strategiei optime."""
    return render_template("strategy.html")


@app.route("/strategy/generate", methods=["POST"])
def strategy_generate():
    """
    Generează o întrebare despre strategie.

    Body (opțional):
        - problem_type: "n_queens" | "hanoi" | "graph_coloring" | "knights_tour"
        - custom_params: dict cu parametri custom (n, k, nodes, edges, etc.)
        - Dacă lipsește problem_type, generează random
    """
    data = request.get_json() or {}
    problem_type = data.get("problem_type")
    custom_params = data.get("custom_params")

    try:
        if problem_type and custom_params:
            # Generează cu parametri custom
            question = generate_custom_question(problem_type, custom_params)
        elif problem_type:
            # Generează cu parametri random pentru tipul specificat
            question = generate_specific_strategy(problem_type)
        else:
            # Generează complet random
            question = generate_strategy_question()

        # Salvează în store cu ID unic
        import uuid
        q_id = str(uuid.uuid4())
        strategy_store[q_id] = question_to_dict(question)
        session["strategy_question_id"] = q_id

        # Returnează întrebarea (FĂRĂ răspunsul corect!)
        return jsonify({
            "problem_type": question.problem_type,
            "problem_name": question.problem_name,
            "description": question.description,
            "params": question.params
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/strategy/check", methods=["POST"])
def strategy_check():
    """
    Verifică răspunsul userului.

    Body:
        - answer: string cu strategia aleasă de user
    """
    data = request.get_json() or {}
    user_answer = data.get("answer", "").strip()

    if not user_answer:
        return jsonify({"error": "Răspuns gol!"}), 400

    q_id = session.get("strategy_question_id")
    q_data = strategy_store.get(q_id)

    if not q_data:
        return jsonify({"error": "Generează o întrebare întâi!"}), 400

    # Reconstruim StrategyQuestion din dict
    question = dict_to_question(q_data)

    # Verifică
    result = check_strategy_answer(user_answer, question)

    # Statistici în sesiune
    session["strategy_total"] = session.get("strategy_total", 0) + 1
    if result["is_correct"]:
        session["strategy_correct"] = session.get("strategy_correct", 0) + 1

    return jsonify(result)


@app.route("/strategy/answer", methods=["GET"])
def strategy_answer():
    """Arată răspunsul corect (pentru Learn Mode)."""
    q_id = session.get("strategy_question_id")
    q_data = strategy_store.get(q_id)

    if not q_data:
        return jsonify({"error": "Generează o întrebare întâi!"}), 400

    return jsonify({
        "correct_strategy": q_data["correct_strategy_name"],
        "explanation": q_data["explanation"]
    })


@app.route("/strategy/list", methods=["GET"])
def strategy_list():
    """Returnează lista de strategii valide."""
    return jsonify({
        "strategies": get_strategies_list()
    })


@app.route("/strategy/stats", methods=["GET"])
def strategy_stats():
    """Statistici pentru modulul de strategii."""
    total = session.get("strategy_total", 0)
    correct = session.get("strategy_correct", 0)
    return jsonify({
        "total": total,
        "correct": correct,
        "accuracy": round(correct / max(total, 1) * 100, 1)
    })


# =====================================================
# TEORIA IA - Intrebari teoretice cu Sentence Transformer
# =====================================================

# Store pentru sesiuni theory quiz
theory_sessions = {}


@app.route("/theory", methods=["GET"])
def theory_page():
    """Pagina quiz teorie."""
    return render_template("theory.html")


@app.route("/theory/random", methods=["POST"])
def theory_random():
    """
    Returneaza o intrebare random.
    Body: { course?: string, difficulty?: string, exclude?: string[] }
    """
    data = request.get_json() or {}
    course = data.get("course")
    difficulty = data.get("difficulty")
    exclude = data.get("exclude", [])

    try:
        theory = get_theory()
        q = theory.get_random(course=course, difficulty=difficulty, exclude=exclude)

        return jsonify({
            "id": q["id"],
            "question": q["question_display"],
            "type": q.get("type", "definition"),
            "difficulty": q.get("difficulty", "mediu"),
            "topic": q.get("topic", ""),
            "course_id": q.get("course_id", "")
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/theory/check", methods=["POST"])
def theory_check():
    """
    Verifica raspunsul utilizatorului.
    Body: { question_id: string, answer: string }
    """
    data = request.get_json() or {}
    qid = data.get("question_id")
    user_answer = data.get("answer", "")

    if not qid:
        return jsonify({"error": "question_id lipseste"}), 400

    try:
        theory = get_theory()
        q = theory.get_by_id(qid)

        if not q:
            return jsonify({"error": "Intrebare negasita"}), 404

        result = check_answer(user_answer, q)

        # Mapping pentru afișare cu diacritice
        key_concepts = q.get("key_concepts", [])
        key_concepts_display = q.get("key_concepts_display", key_concepts)
        concept_map = dict(zip(key_concepts, key_concepts_display))

        # Convertește matched/missing la versiunea cu diacritice
        matched_display = [concept_map.get(c, c) for c in result.matched]
        missing_display = [concept_map.get(c, c) for c in result.missing]

        # Convertește concept_details la versiunea cu diacritice
        concept_details_display = {
            concept_map.get(k, k): v
            for k, v in result.concept_details.items()
        }

        # Regenerează feedback cu diacritice
        if result.wrong:
            feedback_display = f"Atenție! Termeni greșiți menționați: {', '.join(result.wrong)}"
        elif result.is_correct:
            if result.semantic_score >= 0.9:
                feedback_display = "Excelent! Răspuns foarte bun!"
            elif result.semantic_score >= 0.8:
                feedback_display = "Corect! Răspuns bun!"
            else:
                feedback_display = "Corect!"
        elif result.is_partial:
            weak = [concept_map.get(c, c) for c, s in result.concept_details.items() if s < 0.6][:3]
            if weak:
                feedback_display = f"Parțial corect ({int(result.score*100)}%). Dezvoltă mai mult: {', '.join(weak)}"
            else:
                feedback_display = f"Parțial corect ({int(result.score*100)}%). Încearcă să elaborezi."
        else:
            if missing_display:
                feedback_display = f"Incomplet ({int(result.score*100)}%). Lipsesc: {', '.join(missing_display[:3])}"
            else:
                feedback_display = f"Răspunsul nu e suficient de relevant ({int(result.score*100)}%)."

        response = {
            "score": result.score,
            "is_correct": result.is_correct,
            "is_partial": result.is_partial,
            "matched": matched_display,
            "missing": missing_display,
            "wrong": result.wrong,
            "feedback": feedback_display,
            "semantic_score": result.semantic_score,
            "concept_score": result.concept_score,
            "keyword_bonus": result.keyword_bonus,
            "concept_details": concept_details_display
        }

        # Arată răspunsul corect dacă scorul e sub 70%
        if result.score < 0.7:
            response["correct_answer"] = q.get("answer_display", "")
            response["source"] = q.get("source", "")

        return jsonify(response)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/theory/hint", methods=["GET"])
def theory_hint():
    """
    Returnează un hint pentru întrebare.
    Query: ?id=question_id&level=1|2|3
    """
    qid = request.args.get("id")
    level = int(request.args.get("level", 1))

    if not qid:
        return jsonify({"error": "id lipseste"}), 400

    try:
        theory = get_theory()
        q = theory.get_by_id(qid)

        if not q:
            return jsonify({"error": "Intrebare negasita"}), 404

        key_concepts = q.get("key_concepts", [])
        key_concepts_display = q.get("key_concepts_display", key_concepts)
        answer = q.get("answer_display", "")

        if level == 1:
            # Hint 1: Arată câte concepte cheie sunt
            hint = f"Răspunsul trebuie să conțină {len(key_concepts)} concepte cheie."
        elif level == 2:
            # Hint 2: Arată primele 2 concepte (cu diacritice)
            if key_concepts_display:
                shown = key_concepts_display[:2]
                hint = f"Concepte importante: {', '.join(shown)}..."
            else:
                hint = "Gândește-te la definiția de bază."
        else:
            # Hint 3: Arată prima propoziție din răspuns
            first_sentence = answer.split('.')[0] + '.' if '.' in answer else answer[:100] + '...'
            hint = f"Începutul răspunsului: {first_sentence}"

        return jsonify({
            "hint": hint,
            "level": level,
            "max_level": 3
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/theory/answer", methods=["GET"])
def theory_answer():
    """
    Returneaza raspunsul complet (Learn Mode).
    Query: ?id=question_id
    """
    qid = request.args.get("id")

    if not qid:
        return jsonify({"error": "id lipseste"}), 400

    try:
        theory = get_theory()
        q = theory.get_by_id(qid)

        if not q:
            return jsonify({"error": "Intrebare negasita"}), 404

        # Folosește versiunea cu diacritice pentru afișare
        key_concepts_display = q.get("key_concepts_display", q.get("key_concepts", []))

        return jsonify({
            "id": q["id"],
            "question": q["question_display"],
            "answer": q["answer_display"],
            "key_concepts": key_concepts_display,
            "source": q.get("source", "")
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/theory/ask", methods=["POST"])
def theory_ask():
    """
    Cauta intrebarea similara cu query-ul userului (semantic search).
    Body: { query: string }
    """
    data = request.get_json() or {}
    query = data.get("query", "")

    if not query.strip():
        return jsonify({"error": "Query gol"}), 400

    try:
        theory = get_theory()
        q = theory.find_by_text(query)

        if not q:
            return jsonify({
                "found": False,
                "message": "Nu am gasit o intrebare similara. Incearca sa reformulezi."
            })

        # Folosește versiunea cu diacritice pentru afișare
        key_concepts_display = q.get("key_concepts_display", q.get("key_concepts", []))

        return jsonify({
            "found": True,
            "id": q["id"],
            "question": q["question_display"],
            "answer": q["answer_display"],
            "key_concepts": key_concepts_display,
            "source": q.get("source", "")
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/theory/courses", methods=["GET"])
def theory_courses():
    """Lista de cursuri disponibile."""
    try:
        theory = get_theory()
        courses = theory.get_courses()
        return jsonify({"courses": courses})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/theory/stats", methods=["GET"])
def theory_stats():
    """Statistici despre banca de intrebari."""
    try:
        theory = get_theory()
        stats = theory.get_stats()
        return jsonify(stats)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    # Pre-încarcă modelul Sentence Transformer la pornire
    print("\n=== Initializare Quiz IA ===")
    try:
        from utils.embeddings import get_embeddings
        emb = get_embeddings()
        emb.ensure_initialized()
        print("=== Gata! Aplicatia porneste... ===\n")
    except Exception as e:
        print(f"ATENTIE: Nu s-a putut incarca modelul: {e}")
        print("Functia 'Intreaba' nu va functiona.\n")

    app.run(debug=True)
