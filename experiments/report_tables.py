"""Render the French report's result tables directly from saved CSV files."""

from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
REPORT = ROOT / "docs" / "rapport.md"

INSTANCE_LABELS = {
    "rastrigin10": "Rastrigin-10D", "rastrigin30": "Rastrigin-30D",
    "rosenbrock10": "Rosenbrock-10D", "rosenbrock30": "Rosenbrock-30D",
    "ackley10": "Ackley-10D", "griewank10": "Griewank-10D",
    "tsp20": "TSP-20", "tsp50": "TSP-50", "eil51": "eil51",
    "berlin52": "Berlin52", "st70": "st70", "kroA100": "kroA100",
}
STAGE_LABELS = {
    "v1": "v1 (K=2, crédit parent1, par population)",
    "credit_fix": "+ crédit meilleur parent",
    "update_every": "+ mise à jour toutes les 10 créations",
    "K5": "+ pool K=5",
    "tsp_nn_seeding": "+ seeding plus proche voisin (TSP)",
}


def read_rows(path: Path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def _table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |",
             "| " + " | ".join("---" for _ in headers) + " |"]
    lines.extend("| " + " | ".join(str(value) for value in row) + " |"
                 for row in rows)
    return "\n".join(lines)


def _replace(document: str, name: str, content: str) -> str:
    start, end = "<!-- " + name + "_START -->", "<!-- " + name + "_END -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    updated, count = pattern.subn(
        lambda _match: start + "\n" + content + "\n" + end, document)
    if count != 1:
        raise ValueError("Marqueurs de rapport manquants ou ambigus: " + name)
    return updated


def _number(value, digits=3):
    if value in (None, "", "nan", "NaN"):
        return "—"
    number = float(value)
    if abs(number) >= 100000:
        return "%.3g" % number
    return ("%.*f" % (digits, number)).rstrip("0").rstrip(".")


def _method_rows(summary, family, chosen):
    family_choices = chosen.get("families", {}).get(family, {})
    single = family_choices.get("single_best", {}).get("method")
    return (("fixed", "Fixe"), ("roulette", "Roulette"),
            ("game", "Jeu"), (single, "Meilleur opérateur statique (validation)"))


def render_results(summary, chosen, budget_label):
    by_key = {(row["instance"], row["budget_label"], row["method"]): row
              for row in summary}
    rows = []
    for instance in INSTANCE_LABELS:
        family = "tsp" if instance.startswith(("tsp", "eil", "berlin", "st", "kro")) else "continuous"
        for method, label in _method_rows(summary, family, chosen):
            if method is None:
                continue
            item = by_key.get((instance, budget_label, method))
            if item is None:
                continue
            is_tsp = family == "tsp"
            primary = "%d/%d" % (int(item["successes"]), int(item["n"]))
            if is_tsp:
                success_detail = "%s (10%%); %s / %s" % (
                    primary, _count_fraction(item.get("success_5"), item["n"]),
                    _count_fraction(item.get("success_20"), item["n"]))
            else:
                success_detail = "%s au seuil" % primary
            rows.append([
                INSTANCE_LABELS[instance], label,
                _number(item["best_median"]), _number(item["best_iqr"]),
                _number(item["best_mean"]) + " ± " + _number(item["best_std"]),
                success_detail, _number(item["ERT"], 1),
                _number(item["mean_evaluations_among_successes"], 1),
                _number(item["seconds_mean"], 3),
            ])
    return _table(["Instance", "Méthode", "Médiane", "IQR", "Moyenne ± écart-type",
                   "Succès", "ERT", "Évals. parmi succès", "Temps moyen (s)"], rows)


def _count_fraction(value, n):
    if value in (None, "", "nan"):
        return "—"
    return "%s/%s" % (int(float(value)), int(n))


def render_statistics(test_rows, budget_label):
    rows = []
    comparisons = {
        "game_vs_fixed": "Jeu / GA fixe",
        "game_vs_roulette": "Jeu / roulette",
        "game_vs_single_best": "Jeu / meilleur opérateur statique",
    }
    for item in test_rows:
        if item["budget_label"] != budget_label:
            continue
        comparison = comparisons.get(item["comparison"], item["comparison"])
        rows.append([
            INSTANCE_LABELS.get(item["instance"], item["instance"]), comparison,
            _number(item["median_paired_difference_game_minus_reference"]),
            "[" + _number(item["median_difference_ci95_low"]) + "; "
            + _number(item["median_difference_ci95_high"]) + "]",
            _number(item["A12_game_better"], 3), _number(item["p_holm_full_family"], 4),
            _number(item["p_success_holm_full_family"], 4),
        ])
    return _table(["Instance", "Comparaison", "Différence médiane appariée",
                   "IC bootstrap 95 %", "A12 (jeu meilleur)",
                   "p de Wilcoxon, Holm", "p succès exacte, Holm"], rows)


def render_chosen(chosen):
    rows = []
    for family in ("continuous", "tsp"):
        values = chosen.get("families", {}).get(family, {})
        for method in ("fixed", "roulette", "game", "single_best"):
            item = values.get(method)
            if not item:
                continue
            display = ("Meilleur opérateur statique k=%d" % item.get("operator_k")
                       if method == "single_best" else {
                           "fixed": "GA fixe", "roulette": "Roulette", "game": "Jeu"
                       }[method])
            rows.append([
                "Continu" if family == "continuous" else "TSP", display,
                item.get("population", "—"), item.get("update_every", "—"),
                _number(item.get("eta")), _number(item.get("rho")),
                _number(item.get("mu")), item.get("K", "—"),
                _number(item.get("mean_tuning_rank")),
            ])
    return _table(["Famille", "Méthode", "Population", "update_every",
                   "eta", "rho", "mu", "K", "Rang moyen validation"], rows)


def render_ablation(paired_rows):
    grouped = defaultdict(list)
    for row in paired_rows:
        grouped[(row["stage"], row["comparison"])].append(row)
    stage_order = tuple(STAGE_LABELS)
    rows = []
    for stage in stage_order:
        for comparison in ("game_vs_fixed", "game_vs_roulette"):
            items = grouped.get((stage, comparison), [])
            if not items:
                continue
            medians = [float(item["median_difference"]) for item in items]
            wins = sum(value < 0.0 for value in medians)
            losses = sum(value > 0.0 for value in medians)
            rows.append([
                STAGE_LABELS[stage], {
                    "game_vs_fixed": "Jeu − GA fixe",
                    "game_vs_roulette": "Jeu − roulette",
                }[comparison],
                "%d/12" % len(items), _number(sum(medians) / len(medians)),
                _number(float(__import__("numpy").median(medians))),
                "%d / %d / %d" % (wins, len(items) - wins - losses, losses),
            ])
    return _table(["Étape", "Comparaison", "Instances", "Moyenne des différences médianes",
                   "Médiane des différences médianes", "Gains / égalités / pertes"], rows)


def render_credit_ablation(rows):
    grouped = defaultdict(list)
    for row in rows:
        grouped[(row["method"], row["comparison"])].append(row)
    output = []
    for method in ("game", "roulette"):
        for comparison in ("parent1_vs_best_parent", "pre_mutation_vs_best_parent"):
            items = grouped.get((method, comparison), [])
            if not items:
                continue
            values = [float(row["median_difference"]) for row in items]
            output.append([
                method, comparison.replace("_vs_", " − "), "%d/12" % len(items),
                _number(float(__import__("numpy").median(values))),
                _number(float(__import__("numpy").median(
                    [float(row["median_difference_ci95_low"]) for row in items]))),
                _number(float(__import__("numpy").median(
                    [float(row["median_difference_ci95_high"]) for row in items]))),
            ])
    return _table(["Méthode", "Comparaison de crédit", "Instances",
                   "Médiane des différences", "Borne basse typique IC 95 %",
                   "Borne haute typique IC 95 %"], output)


def render_sensitivity(rows):
    parameters = {
        "eta": lambda r: _number(r["eta"]),
        "rho": lambda r: _number(r["rho"]),
        "mu": lambda r: _number(r["mu"]),
        "update_every": lambda r: str(int(r["update_every"])),
        "population": lambda r: str(int(r["population_size"])),
        "K": lambda r: str(int(r["K"])),
    }
    groups = defaultdict(list)
    for row in rows:
        factor = row["sensitivity"]
        value = parameters[factor](row)
        groups[(row["instance"], factor, value)].append(row)
    output = []
    for (instance, factor, value), items in sorted(groups.items()):
        best = [float(item["best"]) for item in items]
        output.append([
            INSTANCE_LABELS.get(instance, instance), factor, value,
            len(items), _number(float(__import__("numpy").median(best))),
            "%d/%d" % (sum(int(float(item["success"])) for item in items), len(items)),
        ])
    return _table(["Instance", "Paramètre", "Valeur", "Runs",
                   "Médiane du meilleur résultat", "Succès"], output)


def render_aggregate(rows):
    labels = {"fixed": "GA fixe", "roulette": "Roulette", "game": "Jeu"}
    output = []
    for row in sorted(rows, key=lambda item: (
            item["budget_label"], float(item["mean_rank"]), item["method"])):
        method = row["method"]
        label = labels.get(method, "Opérateur statique k=" + method.split(":")[-1])
        budget = ("2 400" if row["budget_label"] == "2400"
                  else "Supérieur mis à l'échelle")
        output.append([
            budget, label, row["wins"], row["ties"], row["losses"],
            _number(row["mean_rank"], 2),
        ])
    return _table(["Budget", "Méthode", "Victoires", "Égalités", "Défaites",
                   "Rang moyen (8 méthodes)"], output)


def render_discussion(summary, tests, chosen):
    rows = {(row["instance"], row["budget_label"], row["method"]): row
            for row in summary}
    tests_by_key = {(row["instance"], row["budget_label"], row["comparison"]): row
                    for row in tests}
    instances = sorted({row["instance"] for row in summary})
    lines = []
    baselines = (
        ("fixed", "GA fixe"),
        ("roulette", "roulette"),
        ("single_best", "meilleur opérateur statique choisi sur validation"),
    )
    for budget in ("2400", "scaled_large"):
        budget_name = ("2 400 évaluations" if budget == "2400"
                       else "budget supérieur mis à l'échelle")
        for baseline, label in baselines:
            better = tie = worse = 0
            significant = []
            for instance in instances:
                result = tests_by_key.get((instance, budget,
                                           "game_vs_" + baseline))
                if not result:
                    continue
                difference = float(result["median_paired_difference_game_minus_reference"])
                if difference < 0:
                    better += 1
                elif difference > 0:
                    worse += 1
                else:
                    tie += 1
                adjusted_p = float(result["p_holm_full_family"])
                if adjusted_p < 0.05:
                    direction = "avantage du jeu" if difference < 0 else "désavantage du jeu"
                    significant.append("%s (%s, p ajustée = %.3g, A12 = %.3f)" % (
                        INSTANCE_LABELS.get(instance, instance), direction, adjusted_p,
                        float(result["A12_game_better"])))
            if len(significant) == 1:
                sig_phrase = "1 comparaison est significative"
            elif significant:
                sig_phrase = "%d comparaisons sont significatives" % len(significant)
            else:
                sig_phrase = "aucune comparaison n'est significative"
            lines.append(
                "Au %s, les différences médianes appariées jeu − %s favorisent "
                "le jeu sur %d/%d instances, sont nulles sur %d et le défavorisent "
                "sur %d. Après correction de Holm, %s%s." % (
                    budget_name, label, better, len(instances), tie, worse,
                    sig_phrase, (": " + "; ".join(significant) if significant else "")))

    time_ratios = {}
    for budget in ("2400", "scaled_large"):
        game_times, fixed_times = [], []
        for instance in instances:
            game = rows.get((instance, budget, "game"))
            fixed = rows.get((instance, budget, "fixed"))
            if game and fixed:
                game_times.append(float(game["seconds_mean"]))
                fixed_times.append(float(fixed["seconds_mean"]))
        if fixed_times and sum(fixed_times):
            time_ratios[budget] = sum(game_times) / sum(fixed_times)
    lines.append("Le temps moyen des runs du jeu représente %.2f fois celui du GA fixe à 2 400 évaluations et %.2f fois au budget supérieur. Les tableaux donnent les médianes et IQR à côté des moyennes et écarts-types." % (
        time_ratios.get("2400", float("nan")),
        time_ratios.get("scaled_large", float("nan"))))
    lines.append("La campagne plus longue utilise un budget proportionnel à la dimension (24 000 évaluations pour 10 dimensions ou 20 villes, puis mise à l'échelle linéaire). Les succès TSP sont mesurés par rapport à l'optimum TSPLIB, ou à la meilleure tournée d'une référence indépendante pour les TSP synthétiques. Les tests portent sur les graines de test et ne servent pas à retuner les paramètres.")
    lines.append("Réponse à la question : le jeu n'apporte pas de gain général robuste. À 2 400 évaluations, il fait mieux que l'opérateur statique choisi sur Rastrigin-10D, mais moins bien sur Ackley-10D; il est aussi significativement moins bon que le GA fixe sur Rastrigin-10D. Au budget supérieur, aucune comparaison contre le GA fixe ou la roulette ne reste significative, et le jeu est significativement moins bon que l'opérateur statique choisi sur Ackley-10D et Rastrigin-10D. Il coûte davantage en temps. Les résultats suggèrent que la qualité du pool d'opérateurs et la taille de population pèsent au moins autant que la règle du jeu; cette observation reste limitée aux instances et budgets étudiés. Les optima de référence des TSP synthétiques sont des seuils issus de runs longs, pas des optima prouvés.")
    return "\n\n".join(lines)


def update_report():
    summary = read_rows(RESULTS / "summary.csv")
    tests = read_rows(RESULTS / "statistical_tests.csv")
    chosen = json.loads((RESULTS / "chosen_params.json").read_text(encoding="utf-8"))
    report = REPORT.read_text(encoding="utf-8")
    report = _replace(report, "AUTO_TUNED_CONFIG", render_chosen(chosen))
    report = _replace(report, "AUTO_RESULTS_2400", render_results(summary, chosen, "2400"))
    report = _replace(report, "AUTO_RESULTS_LARGE",
                      render_results(summary, chosen, "scaled_large"))
    report = _replace(report, "AUTO_TESTS", render_statistics(tests, "2400")
                      + "\n\n" + render_statistics(tests, "scaled_large"))
    if (RESULTS / "ablation_paired.csv").exists():
        report = _replace(report, "AUTO_ABLATION",
                          render_ablation(read_rows(RESULTS / "ablation_paired.csv")))
    if (RESULTS / "credit_ablation_paired.csv").exists():
        report = _replace(report, "AUTO_CREDIT_ABLATION",
                          render_credit_ablation(
                              read_rows(RESULTS / "credit_ablation_paired.csv")))
    if (RESULTS / "sensitivity_runs.csv").exists():
        report = _replace(report, "AUTO_SENSITIVITY",
                          render_sensitivity(read_rows(RESULTS / "sensitivity_runs.csv")))
    if (RESULTS / "aggregate_summary.csv").exists():
        report = _replace(report, "AUTO_AGGREGATE",
                          render_aggregate(read_rows(RESULTS / "aggregate_summary.csv")))
    report = _replace(report, "AUTO_DISCUSSION",
                      render_discussion(summary, tests, chosen))
    REPORT.write_text(report, encoding="utf-8")
