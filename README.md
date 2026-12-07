# Théorie des jeux dans une métaheuristique

Implémentation reproductible d'un algorithme génétique dont la sélection des
opérateurs de mutation est fixe, proportionnelle aux récompenses (roulette),
ou mise à jour par un réplicateur de jeu stylisé. Le rapport final est
`docs/rapport.md`.

## Installation

Python 3.8 ou plus récent est requis. Le cœur du projet utilise NumPy;
Matplotlib et SciPy servent uniquement aux campagnes, statistiques et figures.

```bash
python3 -m pip install -r requirements.txt
python3 -m unittest discover -s tests
```

## Vérification rapide

La commande suivante exécute les trois sélecteurs sur deux instances et
produit des CSV compressés et des figures dans `results/quick/` :

```bash
python3 experiments/run_experiments.py --phase quick --workers 1
```

## Campagnes complètes

Exécuter l'ensemble des étapes dans l'ordre prévu : grille de validation,
runs de référence pour les TSP synthétiques, test, ablations, sensibilité,
statistiques et mise à jour des tableaux du rapport.

```bash
python3 experiments/run_experiments.py --phase all --workers 8
```

Pour reprendre ou relancer une étape séparément, les commandes sont :

```bash
python3 experiments/run_experiments.py --phase tune --workers 8
python3 experiments/run_experiments.py --phase reference --workers 8
python3 experiments/run_experiments.py --phase test --workers 8
python3 experiments/run_experiments.py --phase ablation --workers 8
python3 experiments/run_experiments.py --phase credit-ablation --workers 8
python3 experiments/run_experiments.py --phase sensitivity --workers 8
python3 experiments/run_experiments.py --phase analyze
```

Chaque répétition est déterminée par sa graine et peut être exécutée dans un
processus séparé. Les CSV sont écrits au fil de l'eau pour conserver les runs
terminés si une campagne est interrompue. `--workers 0` choisit jusqu'à huit
processus automatiquement.

## Protocole et données

- Validation disjointe : Schwefel-10D, Sphere-20D, TSP-30 et TSP-40, graines
  5001–5010.
- Test : 12 instances, graines 1001–1030, budgets 2400 et un budget supérieur
  proportionnel à la dimension.
- Références TSP synthétiques : graines 9001–9030, runs fixes à budget long;
  leur meilleur résultat devient le seuil de référence publié.
- TSPLIB95 : fichiers locaux `eil51`, `berlin52`, `st70`, `kroA100`, distances
  EUC_2D arrondies. Les sources, miroirs des données et optima sont dans
  `src/problems/data/README.md`.
- Le choix du meilleur opérateur statique est gelé sur validation. Aucun
  paramètre nominal n'est choisi à partir des résultats du test ou de la
  meilleure cellule de sensibilité.

## Sorties

- `results_v1/` : copie figée des résultats de la version 1.
- `results/chosen_params.json` et `results/tuning_*.csv` : grille de
  validation et réglages gelés.
- `results/reference_*.csv` et `results/reference_targets.json` : seuils des
  TSP synthétiques.
- `results/test_runs.csv` : résultats par graine et configuration.
- `results/test_history.csv.gz` : traces par génération compressées.
- `results/ablation_*.csv` et `results/credit_ablation_*.csv` : différences
  appariées entre étapes et modes de crédit.
- `results/sensitivity_runs.csv` : analyses séparées des paramètres.
- `results/summary.csv`, `results/statistical_tests.csv` et
  `results/aggregate_*.csv` : résumés, Wilcoxon avec Holm, A12, IC bootstrap,
  test exact des succès et rangs agrégés.
- `results/*.png` : figures de convergence, stratégies, équilibre,
  sensibilité et distributions.

Les tableaux et la discussion de `docs/rapport.md` sont actualisés depuis les
CSV par `python3 experiments/run_experiments.py --phase analyze`. Les valeurs
brutes des CSV font foi; le rapport arrondit leur affichage.
