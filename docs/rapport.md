# Théorie des jeux dans une métaheuristique

## Résumé

Ce travail étudie si une règle inspirée de la théorie des jeux évolutionnaire
peut améliorer le choix des mutations dans un algorithme génétique (AG). Une
interface de sélection commune permet de comparer une distribution fixe, une
roulette adaptative, la mise à jour du réplicateur et des opérateurs statiques
pris séparément. La version 2 corrige l'attribution du crédit, augmente le
nombre d'opérateurs et sépare la validation du test. Les résultats négatifs,
les coûts de calcul et les limites du modèle sont rapportés avec les résultats
favorables.

## A. État de l'art

### A.1 Algorithmes génétiques et sélection adaptative des opérateurs

Un algorithme génétique fait évoluer une population de solutions. Il choisit
des parents, les recombine, applique une mutation puis conserve les solutions
les plus prometteuses. Cette trame est commune à plusieurs problèmes, mais
les opérateurs qui produisent les enfants dépendent de leur représentation.
Pour des vecteurs réels, une mutation peut ajouter un bruit gaussien ou
réinitialiser certaines coordonnées. Pour une tournée de voyageur de commerce
(TSP), elle peut échanger deux villes, inverser un segment ou déplacer un
groupe de villes. Un choix unique d'opérateur ne convient donc pas
nécessairement à toutes les phases de la recherche ni à tous les problèmes.

La sélection adaptative d'opérateurs, ou AOS, tente d'exploiter cette
variation. Elle comprend deux décisions distinctes : mesurer le mérite d'un
opérateur à partir des résultats qu'il a produits, puis convertir ce crédit
en probabilités de sélection. Le crédit peut être une amélioration immédiate,
un progrès relatif, une contribution à la diversité ou un résultat attribué à
plusieurs descendants. Ces choix sont substantiels : un opérateur peut
sembler bon parce qu'il a reçu des parents de meilleure qualité, et une
récompense très petite peut rendre une règle d'apprentissage presque
immobile.

Consoli et ses coauteurs combinent apprentissage en ligne et analyse du
paysage de fitness pour choisir des opérateurs de croisement dans un problème
d'arc routing capacitaire. Leur étude montre que la qualité relative d'un
opérateur dépend du contexte de recherche et qu'une sélection adaptative
constitue une décision algorithmiquement distincte de la simple disponibilité
de plusieurs opérateurs (Consoli et al., 2016). Le présent travail reprend
cette séparation entre attribution du crédit et choix de l'opérateur, tout en
utilisant des mutations dans un AG.

Une comparaison utile doit inclure une référence adaptative simple. Une
roulette proportionnelle aux récompenses répond à cette exigence : elle
augmente le poids des opérateurs qui viennent d'obtenir de meilleurs crédits,
avec un plancher qui évite leur disparition. La comparaison avec cette
roulette permet de distinguer l'intérêt éventuel de la dynamique du
réplicateur de l'effet plus général de l'adaptation en ligne. Des contrôles à
opérateur unique apportent une autre référence : ils indiquent si une
méthode adaptative fait mieux que la meilleure mutation statique de la
famille testée.

L'attribution pose un problème de comparaison entre descendants. Si un
opérateur reçoit souvent des parents déjà performants, il peut obtenir de
bons enfants sans avoir causé l'amélioration. À l'inverse, une référence
médiocre peut rendre un gain relatif artificiellement grand. Les travaux
d'AOS utilisent donc des signaux différents, et une étude ne peut pas
interpréter une fréquence d'opérateur sans décrire comment le crédit a été
calculé. Ici, la comparaison au meilleur parent répond à une question
pratique : l'enfant est-il meilleur que les deux solutions qui l'ont créé ?

La littérature distingue aussi l'adaptation des paramètres de l'adaptation
des opérateurs. Dans la première, l'algorithme ajuste par exemple une amplitude
de mutation; dans la seconde, il choisit entre des règles de variation qui
peuvent produire des effets qualitativement différents. Le pool K=5 de cette
étude rassemble plusieurs échelles de perturbation et des mouvements
combinatoires. Il rend la question plus informative que la compétition entre
deux variantes seulement, mais il rend aussi le contrôle par meilleur
opérateur statique essentiel : une grande diversité n'est utile que si elle
contient une règle adaptée au problème.

### A.2 Théorie des jeux évolutionnaire et optimisation

La théorie des jeux évolutionnaire décrit comment la fréquence de stratégies
évolue selon leurs gains. Dans la dynamique du réplicateur, une stratégie
dont l'utilité dépasse l'utilité moyenne augmente en fréquence; une stratégie
moins performante diminue. Cette idée a été intégrée à plusieurs
métaheuristiques, mais les « joueurs » et les « stratégies » ne désignent pas
toujours les mêmes objets.

Yang présente GameEA, un algorithme évolutionnaire inspiré de la théorie des
jeux, avec estimation de gains, imitation et apprentissage par croyance. Les
joueurs y sont liés à la population de solutions et aux interactions
évolutionnaires de l'algorithme complet (Yang, 2017). Leboucher et ses
coauteurs utilisent un modèle de jeu dans une variante d'optimisation par
essaim particulaire : les stratégies influencent les directions de recherche
des particules et l'étude vise notamment l'équilibre entre intensification et
diversification (Leboucher et al., 2018). Liu et Nishi contrôlent de même
plusieurs stratégies de recherche dans un PSO, puis évaluent leur approche
sur les fonctions CEC 2014 (Liu et Nishi, 2022). Ces travaux inspirent le
choix d'un mécanisme de fréquence, mais leurs interactions et leurs
représentations ne sont pas identiques à celles retenues ici.

Cuevas, Luque, Aguirre, Navarro et Rodríguez combinent stratégies
d'évolution et théorie des jeux évolutionnaire pour adapter la stratégie de
recherche à partir des performances observées dans la population (Cuevas et
al., 2024). La comparaison souligne une différence de portée : un jeu peut
être un composant d'adaptation au sein d'une métaheuristique ou faire partie
d'une méthode évolutionnaire complète. Dans ce projet, le réplicateur ne
remplace ni la sélection des parents, ni le croisement, ni le remplacement.
Il ne choisit que la mutation à appliquer à chaque enfant.

La dynamique du réplicateur est apparentée à des règles d'apprentissage
multiplicatif. Sans terme de congestion, l'exponentielle favorise les
stratégies qui reçoivent une utilité plus élevée que la moyenne, puis la
normalisation maintient une distribution. La forme de jeu ajoute ici une
externalité : l'utilité d'un opérateur dépend de sa fréquence, même si les
récompenses viennent de mesures empiriques. Cette dépendance peut préserver
plusieurs opérateurs, mais elle peut également freiner une stratégie qui
fonctionne mieux seule. C'est une hypothèse à évaluer, et non un avantage
théorique garanti.

Les références de la théorie des jeux couvrent des mécanismes plus riches que
celui du projet, notamment imitation, croyance ou interaction entre membres
d'une population. Ces différences empêchent de comparer uniquement les noms
des algorithmes. Il faut comparer les mécanismes réellement implantés et
expliquer ce que représente chaque joueur. Le présent modèle traite un
descendant comme une occasion d'observer un opérateur; la stratégie est une
mutation; le gain est un progrès sur une référence de fitness. Il n'y a ni
choix stratégique délibéré, ni adversaire, ni joueur persistant entre
générations.

### A.3 Positionnement et question étudiée

Les exemples précédents n'établissent pas qu'une formulation en jeu améliore
par elle-même un optimiseur. Le résultat dépend du crédit, du pool
d'opérateurs, de l'intervalle de mise à jour, de l'échelle des gains et du
budget d'évaluations. Une adaptation peut aussi profiter d'un pool de
mutations de meilleure qualité sans que le réplicateur ait un rôle propre.
Il faut donc maintenir la même représentation, le même budget et la même
politique de sélection pour comparer la règle de mise à jour elle-même.

La question est la suivante : **sur quelles instances, le choix de mutation
par un réplicateur stylisé apporte-t-il un gain mesurable par rapport à une
roulette, à une distribution fixe et au meilleur opérateur statique ?** Le
protocole garde les négatifs visibles, appaire les graines et rapporte les
médianes et les intervalles interquartiles en plus des moyennes. Les TSP
TSPLIB sont chargés depuis des fichiers locaux pour rendre les résultats
reproductibles (Reinelt, 1991). Les synthétiques permettent d'ajouter des
tailles sans dépendre de données externes.

## B. Modélisation du jeu

### B.1 Crédit et matrice de gains

Les objectifs sont minimisés. Pour l'enfant issu des parents $p_1,p_2$, la
mutation produit un descendant après le croisement. Le crédit n'est donc pas
attribué automatiquement à la seule mutation : le point de comparaison doit
être explicite. Trois options sont implémentées : `parent1` compare l'enfant
au premier parent et reproduit la règle historique; `best_parent` compare
l'enfant au meilleur des deux parents et constitue le choix par défaut; et
`pre_mutation` compare l'enfant à la solution issue du croisement avant la
mutation. Cette dernière option évalue une fois de plus le descendant avant
mutation et cette évaluation est comptée dans le budget.

Pour une référence de fitness $f_{ref}$ et un enfant de fitness $f_{enf}$,
le crédit brut est

\[
r=\min\!\left(1,\frac{\max(0,f_{ref}-f_{enf})}{|f_{ref}|+10^{-12}}\right).
\]

Les opérateurs sont regroupés en $K$ stratégies. Pour chaque intervalle de
mise à jour, $R_i$ est la moyenne des crédits bruts observés pour
l'opérateur $i$, et $R'_i=R_i/\max_j R_j$ si ce maximum est positif
(sinon $R'_i=0$). La matrice utilisée est

\[
A_{ij}=\frac{R'_i+\rho(1-\mathbf{1}_{i=j})}{1+\rho},\qquad
u_i=(Ax)_i=\frac{R'_i+\rho(1-x_i)}{1+\rho}.
\]

Ici $x_i$ est la probabilité courante de choisir l'opérateur $i$, et
\(\rho\) règle la pénalité stylisée de congestion. Le jeu applique une
mise à jour multiplicative de type réplicateur :

\[
\tilde{x}_i=x_i\exp\!\left(\eta(u_i-x^\top Ax)\right),\qquad
x'_i=(1-\mu)\frac{\tilde{x}_i}{\sum_j\tilde{x}_j}+\frac{\mu}{K}.
\]

Le plancher garantit $x'_i\geq\mu/K$. Les méthodes adaptatives reçoivent
le même crédit brut et se mettent à jour après le même nombre d'enfants; seule
la règle de mise à jour diffère.

### B.2 Équilibre et interprétation

À un point fixe intérieur du réplicateur sans plancher, les utilités actives
sont égales. Pour rho positif et un support complet, la solution est

\[
x_i^*=\frac{R'_i-\operatorname{moyenne}(R')}{\rho}+\frac{1}{K}.
\]

Si cette formule donne des composantes négatives, une projection sur le
simplexe détermine le support actif : $x_i^*=\max((R'_i-c)/\rho,0)$, où
\(c\) est choisi pour que les composantes somment à un. Quand rho vaut zéro,
les stratégies ayant le gain maximal reçoivent la masse de probabilité
(répartie également en cas d'égalité). Le code calcule aussi la distance
entre $x_t$ et $x^*$. Comme le plancher mu modifie le point fixe exact,
cette distance est un diagnostic par rapport à l'équilibre du jeu sans
plancher, pas une preuve de convergence vers ce point.

Cette règle doit être décrite honnêtement. La matrice (A) est une matrice
stylisée construite à partir de récompenses empiriques et d'un terme de
congestion supposé. Les opérateurs ne participent pas à une interaction
stratégique observée. Lorsque rho vaut zéro, la mise à jour est une forme
d'exponential weights sur des gains mesurés. L'expérience teste donc si cette
mise à jour et sa pénalité de congestion aident dans un AG, et non si un jeu
réaliste entre opérateurs a été établi.

## C. Implémentation

Le noyau `GeneticAlgorithm` demande au sélecteur une probabilité, choisit un
opérateur puis lui transmet le résultat du lot pour mise à jour. Les formules
de roulette et de jeu sont isolées dans `src/operator_selectors.py` et
`src/game_component.py`; `src/hybrid.py` et `src/baselines.py` construisent
les sélecteurs réellement utilisés par les campagnes. `SingleOperatorSelector(k)`
fournit les cinq références statiques.

Le pool continu K=5 contient des mutations gaussiennes avec sigma égal à
0.01, 0.1 ou 0.3 fois l'étendue du domaine, une mutation de Cauchy et la
réinitialisation uniforme d'un gène. Le pool TSP contient swap, inversion,
insertion, scramble et Or-opt. Le pool K=2 historique reste disponible pour
l'ablation v1.

Le cœur ne dépend que de NumPy. Matplotlib produit les figures dans
`experiments/`; SciPy calcule les rangs, les tests de Wilcoxon et les tests
exacts de succès. Cette séparation permet de lancer l'AG sans ces deux
dépendances d'analyse. Le code et ses annotations restent compatibles avec
Python 3.8 ou plus récent.

## D. Protocole expérimental

### D.1 Instances, graines et budget

Le jeu de validation est disjoint du test : Schwefel-10D, Sphere-20D,
TSP-30 et TSP-40 synthétiques. Les graines de validation sont 5001 à 5010.
Il n'y a pas d'autre fichier TSPLIB local en dehors des instances du test; le
choix optionnel d'une instance TSPLIB de validation n'a donc pas été ajouté.
Les paramètres sont choisis sur les rangs moyens des médianes par instance,
puis enregistrés dans `results/chosen_params.json` avant le test.

Le test comprend Rastrigin-10D et -30D, Rosenbrock-10D et -30D, Ackley-10D,
Griewank-10D, TSP-20 et TSP-50 synthétiques, ainsi que eil51, berlin52, st70
et kroA100. Les instances synthétiques sont générées avec des graines fixes.
Les expériences utilisent 30 graines indépendantes, 1001 à 1030, appariées
entre méthodes. Les distances des quatre instances TSPLIB suivent la
convention EUC_2D arrondie.

Deux budgets sont utilisés. Le budget de comparaison est 2400 évaluations.
Le budget supérieur est 24000 évaluations pour 10 dimensions continues ou 20
villes, puis il augmente linéairement avec la dimension ou le nombre de villes.
Toutes les évaluations sont comptées, y compris celles du crédit
`pre_mutation`. Les traces par génération sont livrées en `.csv.gz`.

Les seuils de succès continus sont $f\leq10$ pour Rastrigin-10D,
$f\leq30$ pour Rastrigin-30D, $f\leq50$ et $f\leq150$ pour
Rosenbrock-10D et -30D, $f\leq1$ pour Ackley-10D et $f\leq0.1$ pour
Griewank-10D. Pour les TSP, le seuil principal est un écart d'au plus 10 % à
l'optimum TSPLIB; les taux à 5 % et 20 % sont aussi donnés. Pour TSP-20 et
TSP-50, la référence est le meilleur résultat de 30 runs de GA fixe à budget
long, avec des graines 9001 à 9030 indépendantes des graines de test.

### D.2 Validation et analyses statistiques

La grille de validation couvre les tailles de population 10, 20, 30 et 60;
les intervalles de mise à jour 5, 10 ou la population; et, pour le jeu,
eta égal à 0.35, 2 ou 5, rho égal à 0, 0.25 ou 0.5, et mu égal à 0.05, 0.10
ou 0.20. La roulette varie mu dans les mêmes valeurs. Les méthodes adaptatives
partagent ensuite, dans chaque famille, une population, un intervalle de mise
à jour et un plancher choisis conjointement sur la validation; le jeu choisit
en plus ses eta et rho. Les cinq opérateurs seuls sont aussi testés sur la
validation pour désigner le meilleur contrôle statique. Les sensibilités
ultérieures varient eta, rho, mu, l'intervalle, la population et K, sans
modifier les paramètres nominaux déjà gelés.

Pour chaque configuration et instance, les tableaux rapportent la moyenne,
l'écart-type, la médiane, l'IQR, le taux de succès, l'ERT
(évaluations totales divisées par le nombre de succès), la moyenne des
évaluations avant succès parmi les runs réussis et le temps mural. Les
comparaisons jeu-baseline sont appariées par graine. Les valeurs finales
utilisent Wilcoxon bilatéral et correction de Holm sur la famille complète
des instances, budgets et références. L'effet est donné par A12 orienté de
sorte qu'une valeur supérieure à 0.5 favorise le jeu, et par l'intervalle
bootstrap à 95 % de la différence médiane appariée. Les taux de succès sont
comparés par un test exact apparié. Une vue agrégée donne aussi les
victoires, égalités, défaites et le rang moyen.

## E. Résultats

Les nombres qui suivent sont rendus automatiquement depuis les CSV sauvegardés
par `experiments/report_tables.py`. Les résultats négatifs et les données
manquantes restent visibles.

### E.1 Paramètres gelés sur validation

<!-- AUTO_TUNED_CONFIG_START -->
| Famille | Méthode | Population | update_every | eta | rho | mu | K | Rang moyen validation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Continu | GA fixe | 10 | 10 | 0.35 | 0.25 | 0.2 | 5 | 1.5 |
| Continu | Roulette | 10 | 10 | 0.35 | 0.25 | 0.2 | 5 | 2.5 |
| Continu | Jeu | 10 | 10 | 5 | 0.25 | 0.2 | 5 | 4 |
| Continu | Meilleur opérateur statique k=3 | 10 | 10 | 0.35 | 0.25 | 0.1 | 5 | 6.5 |
| TSP | GA fixe | 10 | 5 | 0.35 | 0.25 | 0.1 | 5 | 1 |
| TSP | Roulette | 10 | 5 | 0.35 | 0.25 | 0.1 | 5 | 1.5 |
| TSP | Jeu | 10 | 5 | 0.35 | 0.5 | 0.1 | 5 | 5 |
| TSP | Meilleur opérateur statique k=2 | 10 | 5 | 0.35 | 0.25 | 0.1 | 5 | 2.5 |
<!-- AUTO_TUNED_CONFIG_END -->

### E.2 Version 1 vers version 2

La version 1 est conservée dans `results_v1/` et n'est pas modifiée. Une garde
de régression vérifie exactement les meilleurs résultats du jeu pour les
graines 1001 à 1010 sur Rastrigin-10D, TSP-20 et Berlin52. La série d'ablation
utilise les mêmes graines pour suivre successivement la correction du crédit,
la mise à jour toutes les 10 créations, le pool K=5 puis le seeding TSP. Pour
chaque étape, les différences appariées jeu-fixe et jeu-roulette sont
calculées.

<!-- AUTO_ABLATION_START -->
| Étape | Comparaison | Instances | Moyenne des différences médianes | Médiane des différences médianes | Gains / égalités / pertes |
| --- | --- | --- | --- | --- | --- |
| v1 (K=2, crédit parent1, par population) | Jeu − GA fixe | 12/12 | -1.273 | -0.763 | 8 / 0 / 4 |
| v1 (K=2, crédit parent1, par population) | Jeu − roulette | 12/12 | -61.569 | -0.032 | 8 / 0 / 4 |
| + crédit meilleur parent | Jeu − GA fixe | 12/12 | -31.542 | -3.136 | 9 / 0 / 3 |
| + crédit meilleur parent | Jeu − roulette | 12/12 | 39.536 | 0.016 | 5 / 0 / 7 |
| + mise à jour toutes les 10 créations | Jeu − GA fixe | 12/12 | -78.201 | -6.51 | 10 / 0 / 2 |
| + mise à jour toutes les 10 créations | Jeu − roulette | 12/12 | -103.15 | 0.028 | 5 / 0 / 7 |
| + pool K=5 | Jeu − GA fixe | 12/12 | 79.128 | -0.007 | 6 / 0 / 6 |
| + pool K=5 | Jeu − roulette | 12/12 | 109.873 | 2.481 | 3 / 0 / 9 |
| + seeding plus proche voisin (TSP) | Jeu − GA fixe | 12/12 | -1.79 | 0 | 5 / 5 / 2 |
| + seeding plus proche voisin (TSP) | Jeu − roulette | 12/12 | 0.471 | 0 | 2 / 5 / 5 |
<!-- AUTO_ABLATION_END -->

### E.3 Comparaison à 2400 évaluations

Le meilleur opérateur statique est désigné exclusivement sur les instances de
validation. La comparaison principale présente les médianes et IQR à côté des
moyennes et écarts-types. Pour les TSP, les succès à 5 %, 10 % et 20 % de
l'optimum sont distincts du simple fait de battre une tournée gloutonne.

<!-- AUTO_RESULTS_2400_START -->
| Instance | Méthode | Médiane | IQR | Moyenne ± écart-type | Succès | ERT | Évals. parmi succès | Temps moyen (s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Rastrigin-10D | Fixe | 1.175 | 1.005 | 1.419 ± 0.846 | 30/30 au seuil | 2400 | 711.2 | 0.059 |
| Rastrigin-10D | Roulette | 2.034 | 2.063 | 2.236 ± 1.402 | 30/30 au seuil | 2400 | 764.5 | 0.071 |
| Rastrigin-10D | Jeu | 2.342 | 0.985 | 2.577 ± 1.312 | 30/30 au seuil | 2400 | 796.9 | 0.087 |
| Rastrigin-10D | Meilleur opérateur statique (validation) | 4.423 | 3.659 | 5.675 ± 3.549 | 26/30 au seuil | 2769.2 | 1209.1 | 0.059 |
| Rastrigin-30D | Fixe | 47.647 | 13.494 | 48.664 ± 9.34 | 0/30 au seuil | — | — | 0.064 |
| Rastrigin-30D | Roulette | 49.103 | 15.289 | 49.967 ± 9.574 | 0/30 au seuil | — | — | 0.076 |
| Rastrigin-30D | Jeu | 56.298 | 15.356 | 56.391 ± 12.286 | 0/30 au seuil | — | — | 0.084 |
| Rastrigin-30D | Meilleur opérateur statique (validation) | 64.56 | 22.873 | 64.151 ± 16.069 | 0/30 au seuil | — | — | 0.058 |
| Rosenbrock-10D | Fixe | 7.614 | 2.697 | 6.357 ± 2.367 | 30/30 au seuil | 2400 | 309.2 | 0.065 |
| Rosenbrock-10D | Roulette | 7.613 | 3.141 | 6.252 ± 2.196 | 30/30 au seuil | 2400 | 315 | 0.077 |
| Rosenbrock-10D | Jeu | 6.975 | 2.008 | 8.195 ± 10.965 | 29/30 au seuil | 2482.8 | 301 | 0.092 |
| Rosenbrock-10D | Meilleur opérateur statique (validation) | 7.48 | 1.208 | 6.395 ± 2.332 | 30/30 au seuil | 2400 | 349.6 | 0.065 |
| Rosenbrock-30D | Fixe | 63.7 | 48.175 | 71.673 ± 40.979 | 12/30 au seuil | 6000 | 1875.1 | 0.068 |
| Rosenbrock-30D | Roulette | 45.161 | 44.947 | 56.783 ± 29.783 | 16/30 au seuil | 4500 | 1910.4 | 0.081 |
| Rosenbrock-30D | Jeu | 36.233 | 40.924 | 51.569 ± 31.077 | 18/30 au seuil | 4000 | 1634 | 0.097 |
| Rosenbrock-30D | Meilleur opérateur statique (validation) | 29.686 | 50.277 | 50.568 ± 32.649 | 19/30 au seuil | 3789.5 | 1623.6 | 0.071 |
| Ackley-10D | Fixe | 0.167 | 0.08 | 0.183 ± 0.065 | 30/30 au seuil | 2400 | 1067.3 | 0.074 |
| Ackley-10D | Roulette | 0.125 | 0.046 | 0.128 ± 0.032 | 30/30 au seuil | 2400 | 886.8 | 0.082 |
| Ackley-10D | Jeu | 0.124 | 0.062 | 0.128 ± 0.044 | 30/30 au seuil | 2400 | 932.9 | 0.098 |
| Ackley-10D | Meilleur opérateur statique (validation) | 0.075 | 0.042 | 0.076 ± 0.03 | 30/30 au seuil | 2400 | 903.5 | 0.069 |
| Griewank-10D | Fixe | 0.301 | 0.138 | 0.297 ± 0.091 | 0/30 au seuil | — | — | 0.069 |
| Griewank-10D | Roulette | 0.268 | 0.08 | 0.279 ± 0.09 | 0/30 au seuil | — | — | 0.08 |
| Griewank-10D | Jeu | 0.205 | 0.072 | 0.233 ± 0.083 | 0/30 au seuil | — | — | 0.094 |
| Griewank-10D | Meilleur opérateur statique (validation) | 0.161 | 0.059 | 0.172 ± 0.053 | 2/30 au seuil | 36000 | 2062.5 | 0.067 |
| TSP-20 | Fixe | 442.314 | 60.988 | 451.379 ± 42.868 | 9/30 (10%); 4/30 / 19/30 | 8000 | 1732.8 | 0.085 |
| TSP-20 | Roulette | 453.31 | 55.413 | 453.521 ± 37.211 | 7/30 (10%); 4/30 / 16/30 | 10285.7 | 1857.4 | 0.102 |
| TSP-20 | Jeu | 450.775 | 62.607 | 457.069 ± 36.301 | 6/30 (10%); 1/30 / 17/30 | 12000 | 1919 | 0.123 |
| TSP-20 | Meilleur opérateur statique (validation) | 461.524 | 71.892 | 463.355 ± 42.118 | 9/30 (10%); 1/30 / 15/30 | 8000 | 1776.2 | 0.088 |
| TSP-50 | Fixe | 1122.028 | 78.245 | 1119.602 ± 52.864 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.104 |
| TSP-50 | Roulette | 1107.845 | 89.077 | 1110.93 ± 65.819 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.123 |
| TSP-50 | Jeu | 1122.98 | 98.306 | 1123.437 ± 78.133 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.153 |
| TSP-50 | Meilleur opérateur statique (validation) | 1086.067 | 111.504 | 1087.799 ± 63.653 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.107 |
| eil51 | Fixe | 746 | 46.75 | 743.333 ± 34.933 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.099 |
| eil51 | Roulette | 752 | 48.75 | 752.867 ± 36.808 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.125 |
| eil51 | Jeu | 746 | 53 | 750.767 ± 41.846 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.149 |
| eil51 | Meilleur opérateur statique (validation) | 722 | 66.75 | 729.433 ± 45.191 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.114 |
| Berlin52 | Fixe | 12978.5 | 498.25 | 13149 ± 586.771 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.108 |
| Berlin52 | Roulette | 12836 | 574.75 | 12783.9 ± 522.296 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.13 |
| Berlin52 | Jeu | 13097 | 777 | 13027.7 ± 608.746 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.15 |
| Berlin52 | Meilleur opérateur statique (validation) | 12695 | 707.25 | 12671.467 ± 639.979 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.115 |
| st70 | Fixe | 1627 | 77 | 1614.167 ± 70.081 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.108 |
| st70 | Roulette | 1633 | 83 | 1631.267 ± 73.252 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.122 |
| st70 | Jeu | 1626 | 71.5 | 1619.467 ± 67.209 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.149 |
| st70 | Meilleur opérateur statique (validation) | 1578.5 | 91 | 1583.6 ± 75.299 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.11 |
| kroA100 | Fixe | 75146 | 4672 | 75372.467 ± 2886.161 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.106 |
| kroA100 | Roulette | 73577 | 5139.75 | 74369.933 ± 3839.934 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.146 |
| kroA100 | Jeu | 73850 | 4874.5 | 74755.667 ± 3457.658 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.173 |
| kroA100 | Meilleur opérateur statique (validation) | 71553.5 | 4066.25 | 71982.933 ± 3784.389 | 0/30 (10%); 0/30 / 0/30 | — | — | 0.132 |
<!-- AUTO_RESULTS_2400_END -->

### E.4 Budget supérieur et inférences appariées

<!-- AUTO_RESULTS_LARGE_START -->
| Instance | Méthode | Médiane | IQR | Moyenne ± écart-type | Succès | ERT | Évals. parmi succès | Temps moyen (s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Rastrigin-10D | Fixe | 0 | 0 | 0 ± 0 | 30/30 au seuil | 24000 | 711.2 | 0.644 |
| Rastrigin-10D | Roulette | 0 | 0 | 0 ± 0 | 30/30 au seuil | 24000 | 764.5 | 0.742 |
| Rastrigin-10D | Jeu | 0 | 0 | 0 ± 0 | 30/30 au seuil | 24000 | 796.9 | 0.948 |
| Rastrigin-10D | Meilleur opérateur statique (validation) | 0 | 0 | 0 ± 0 | 30/30 au seuil | 24000 | 1414.6 | 0.642 |
| Rastrigin-30D | Fixe | 0.024 | 0.014 | 0.025 ± 0.01 | 30/30 au seuil | 72000 | 13625.7 | 1.977 |
| Rastrigin-30D | Roulette | 0.024 | 0.011 | 0.025 ± 0.009 | 30/30 au seuil | 72000 | 14680.5 | 2.392 |
| Rastrigin-30D | Jeu | 0.018 | 0.01 | 0.053 ± 0.183 | 30/30 au seuil | 72000 | 15117.2 | 2.797 |
| Rastrigin-30D | Meilleur opérateur statique (validation) | 0.013 | 0.009 | 0.107 ± 0.374 | 30/30 au seuil | 72000 | 18899.6 | 1.93 |
| Rosenbrock-10D | Fixe | 6.157 | 1.692 | 5.087 ± 2.007 | 30/30 au seuil | 24000 | 309.2 | 0.693 |
| Rosenbrock-10D | Roulette | 5.986 | 2.289 | 4.862 ± 1.981 | 30/30 au seuil | 24000 | 315 | 0.807 |
| Rosenbrock-10D | Jeu | 5.653 | 1.33 | 4.795 ± 1.919 | 30/30 au seuil | 24000 | 436.5 | 0.968 |
| Rosenbrock-10D | Meilleur opérateur statique (validation) | 5.306 | 1.497 | 4.475 ± 1.753 | 30/30 au seuil | 24000 | 349.6 | 0.669 |
| Rosenbrock-30D | Fixe | 26.646 | 2.69 | 30.47 ± 17.311 | 27/30 au seuil | 80000 | 4390.3 | 2.026 |
| Rosenbrock-30D | Roulette | 26.734 | 0.741 | 30.914 ± 16.489 | 27/30 au seuil | 80000 | 2794.3 | 2.399 |
| Rosenbrock-30D | Jeu | 26.521 | 0.923 | 25.715 ± 2.108 | 30/30 au seuil | 72000 | 4435 | 2.813 |
| Rosenbrock-30D | Meilleur opérateur statique (validation) | 26.301 | 0.991 | 29.088 ± 13.726 | 28/30 au seuil | 77142.9 | 4354.8 | 2.023 |
| Ackley-10D | Fixe | 0.009 | 0.004 | 0.009 ± 0.002 | 30/30 au seuil | 24000 | 1067.3 | 0.709 |
| Ackley-10D | Roulette | 0.008 | 0.003 | 0.009 ± 0.002 | 30/30 au seuil | 24000 | 886.8 | 0.846 |
| Ackley-10D | Jeu | 0.009 | 0.002 | 0.009 ± 0.002 | 30/30 au seuil | 24000 | 932.9 | 0.995 |
| Ackley-10D | Meilleur opérateur statique (validation) | 0.005 | 0.002 | 0.005 ± 0.001 | 30/30 au seuil | 24000 | 903.5 | 0.704 |
| Griewank-10D | Fixe | 0.042 | 0.03 | 0.041 ± 0.021 | 30/30 au seuil | 24000 | 8460 | 0.697 |
| Griewank-10D | Roulette | 0.034 | 0.036 | 0.038 ± 0.022 | 30/30 au seuil | 24000 | 7675.2 | 0.804 |
| Griewank-10D | Jeu | 0.04 | 0.022 | 0.041 ± 0.019 | 30/30 au seuil | 24000 | 6998.7 | 0.948 |
| Griewank-10D | Meilleur opérateur statique (validation) | 0.029 | 0.029 | 0.031 ± 0.02 | 30/30 au seuil | 24000 | 4389.4 | 0.669 |
| TSP-20 | Fixe | 386.375 | 0 | 386.375 ± 0 | 30/30 (10%); 30/30 / 30/30 | 24000 | 3331.9 | 0.866 |
| TSP-20 | Roulette | 386.375 | 0 | 386.375 ± 0 | 30/30 (10%); 30/30 / 30/30 | 24000 | 3874.4 | 1.029 |
| TSP-20 | Jeu | 386.375 | 0 | 386.375 ± 0 | 30/30 (10%); 30/30 / 30/30 | 24000 | 3973.2 | 1.37 |
| TSP-20 | Meilleur opérateur statique (validation) | 386.375 | 0 | 393.654 ± 18.894 | 26/30 (10%); 26/30 / 30/30 | 27692.3 | 3676.9 | 0.988 |
| TSP-50 | Fixe | 663.89 | 35.317 | 667.863 ± 27.415 | 3/30 (10%); 0/30 / 25/30 | 6e+05 | 51590.3 | 2.566 |
| TSP-50 | Roulette | 652.441 | 55.098 | 653.046 ± 32.142 | 10/30 (10%); 1/30 / 26/30 | 1.8e+05 | 43143.3 | 2.91 |
| TSP-50 | Jeu | 657.421 | 49.505 | 655.018 ± 34.94 | 10/30 (10%); 2/30 / 27/30 | 1.8e+05 | 45413.9 | 3.484 |
| TSP-50 | Meilleur opérateur statique (validation) | 677.982 | 46.921 | 679.398 ± 32.823 | 3/30 (10%); 0/30 / 19/30 | 6e+05 | 37760.7 | 2.539 |
| eil51 | Fixe | 486 | 30.75 | 489.567 ± 22.857 | 7/30 (10%); 0/30 / 25/30 | 2.62e+05 | 47975.1 | 2.691 |
| eil51 | Roulette | 476 | 24.25 | 480.533 ± 15.874 | 7/30 (10%); 0/30 / 29/30 | 2.62e+05 | 50111 | 2.961 |
| eil51 | Jeu | 487 | 34 | 489.267 ± 22.077 | 5/30 (10%); 1/30 / 23/30 | 3.67e+05 | 43497.2 | 3.7 |
| eil51 | Meilleur opérateur statique (validation) | 487 | 21.5 | 489.433 ± 17.82 | 2/30 (10%); 0/30 / 25/30 | 9.18e+05 | 59320 | 2.772 |
| Berlin52 | Fixe | 8885 | 685 | 8845.833 ± 382.079 | 1/30 (10%); 0/30 / 19/30 | 1.87e+06 | 35712 | 2.668 |
| Berlin52 | Roulette | 8702.5 | 516.5 | 8700.833 ± 373.8 | 4/30 (10%); 0/30 / 25/30 | 4.68e+05 | 52617 | 3.093 |
| Berlin52 | Jeu | 8582 | 384.75 | 8619.067 ± 357.319 | 4/30 (10%); 0/30 / 27/30 | 4.68e+05 | 48343 | 3.645 |
| Berlin52 | Meilleur opérateur statique (validation) | 8833 | 685.75 | 8867.733 ± 443.481 | 3/30 (10%); 0/30 / 19/30 | 6.24e+05 | 39509 | 2.82 |
| st70 | Fixe | 865 | 71.5 | 875.233 ± 49.74 | 0/30 (10%); 0/30 / 2/30 | — | — | 3.923 |
| st70 | Roulette | 851.5 | 62.5 | 865 ± 48.514 | 0/30 (10%); 0/30 / 4/30 | — | — | 4.084 |
| st70 | Jeu | 888.5 | 45.25 | 882.067 ± 39.329 | 0/30 (10%); 0/30 / 2/30 | — | — | 4.569 |
| st70 | Meilleur opérateur statique (validation) | 871.5 | 93.5 | 867.233 ± 55.905 | 0/30 (10%); 0/30 / 4/30 | — | — | 3.48 |
| kroA100 | Fixe | 33215.5 | 2333.75 | 33053.6 ± 1748.205 | 0/30 (10%); 0/30 / 0/30 | — | — | 5.719 |
| kroA100 | Roulette | 33533 | 2998 | 33591.067 ± 2356.309 | 0/30 (10%); 0/30 / 0/30 | — | — | 5.872 |
| kroA100 | Jeu | 32949.5 | 3074.75 | 33004.533 ± 1989.109 | 0/30 (10%); 0/30 / 0/30 | — | — | 7.539 |
| kroA100 | Meilleur opérateur statique (validation) | 33594.5 | 2309.5 | 33522.067 ± 2117.017 | 0/30 (10%); 0/30 / 0/30 | — | — | 5.853 |
<!-- AUTO_RESULTS_LARGE_END -->

Les tests ci-dessous incluent la différence médiane, son intervalle bootstrap,
l'effet A12, la valeur p de Wilcoxon corrigée et la comparaison exacte des
succès. La correction de Holm couvre les deux budgets, les 12 instances et
les trois références adaptatives ou statiques prévues.

<!-- AUTO_TESTS_START -->
| Instance | Comparaison | Différence médiane appariée | IC bootstrap 95 % | A12 (jeu meilleur) | p de Wilcoxon, Holm | p succès exacte, Holm |
| --- | --- | --- | --- | --- | --- | --- |
| Ackley-10D | Jeu / GA fixe | -0.047 | [-0.077; -0.014] | 0.78 | 0.0584 | 1 |
| Ackley-10D | Jeu / roulette | 0.008 | [-0.02; 0.021] | 0.523 | 1 | 1 |
| Ackley-10D | Jeu / meilleur opérateur statique | 0.046 | [0.027; 0.068] | 0.16 | 0.0001 | 1 |
| Berlin52 | Jeu / GA fixe | -188.5 | [-333; 245] | 0.526 | 1 | 1 |
| Berlin52 | Jeu / roulette | 149.5 | [-99; 558.5] | 0.384 | 1 | 1 |
| Berlin52 | Jeu / meilleur opérateur statique | 340.5 | [-111.5; 647] | 0.316 | 1 | 1 |
| eil51 | Jeu / GA fixe | -11 | [-22.5; 28] | 0.446 | 1 | 1 |
| eil51 | Jeu / roulette | -0.5 | [-29; 22] | 0.517 | 1 | 1 |
| eil51 | Jeu / meilleur opérateur statique | 22.5 | [-8.5; 62.5] | 0.356 | 1 | 1 |
| Griewank-10D | Jeu / GA fixe | -0.076 | [-0.124; -0.006] | 0.712 | 0.472 | 1 |
| Griewank-10D | Jeu / roulette | -0.059 | [-0.071; -0.033] | 0.679 | 0.2939 | 1 |
| Griewank-10D | Jeu / meilleur opérateur statique | 0.055 | [-0; 0.089] | 0.266 | 0.2776 | 1 |
| kroA100 | Jeu / GA fixe | -1579.5 | [-3547; 1498.5] | 0.576 | 1 | 1 |
| kroA100 | Jeu / roulette | -727 | [-2498; 3572.5] | 0.471 | 1 | 1 |
| kroA100 | Jeu / meilleur opérateur statique | 2291.5 | [856; 4397] | 0.277 | 0.1797 | 1 |
| Rastrigin-10D | Jeu / GA fixe | 1.035 | [0.714; 1.324] | 0.229 | 0.0453 | 1 |
| Rastrigin-10D | Jeu / roulette | 0.992 | [-1.035; 1.297] | 0.404 | 1 | 1 |
| Rastrigin-10D | Jeu / meilleur opérateur statique | -2.793 | [-3.95; -0.97] | 0.861 | 0.0013 | 1 |
| Rastrigin-30D | Jeu / GA fixe | 12.808 | [7.675; 15.65] | 0.308 | 0.7925 | 1 |
| Rastrigin-30D | Jeu / roulette | 6.12 | [-0.414; 14.144] | 0.35 | 1 | 1 |
| Rastrigin-30D | Jeu / meilleur opérateur statique | -5.887 | [-14.79; 5.176] | 0.648 | 1 | 1 |
| Rosenbrock-10D | Jeu / GA fixe | -0.188 | [-0.596; 0.177] | 0.582 | 1 | 1 |
| Rosenbrock-10D | Jeu / roulette | -0.201 | [-0.719; 0.212] | 0.538 | 1 | 1 |
| Rosenbrock-10D | Jeu / meilleur opérateur statique | -0.193 | [-0.65; 0.365] | 0.534 | 1 | 1 |
| Rosenbrock-30D | Jeu / GA fixe | -18.495 | [-35.227; -2.284] | 0.68 | 1 | 1 |
| Rosenbrock-30D | Jeu / roulette | -2.675 | [-8.339; 2.269] | 0.608 | 1 | 1 |
| Rosenbrock-30D | Jeu / meilleur opérateur statique | 0.781 | [-1.176; 14.758] | 0.447 | 1 | 1 |
| st70 | Jeu / GA fixe | 9 | [-39; 44.5] | 0.468 | 1 | 1 |
| st70 | Jeu / roulette | 12 | [-45; 33] | 0.539 | 1 | 1 |
| st70 | Jeu / meilleur opérateur statique | 38 | [-21.5; 88.5] | 0.35 | 1 | 1 |
| TSP-20 | Jeu / GA fixe | -3.908 | [-20.589; 36.972] | 0.437 | 1 | 1 |
| TSP-20 | Jeu / roulette | -3.901 | [-13.867; 24.761] | 0.479 | 1 | 1 |
| TSP-20 | Jeu / meilleur opérateur statique | -1.256 | [-34.309; 13.993] | 0.539 | 1 | 1 |
| TSP-50 | Jeu / GA fixe | 9.843 | [-66.655; 61.457] | 0.48 | 1 | 1 |
| TSP-50 | Jeu / roulette | 10.457 | [-21.594; 40.5] | 0.433 | 1 | 1 |
| TSP-50 | Jeu / meilleur opérateur statique | 41.43 | [-1.234; 74.634] | 0.361 | 1 | 1 |

| Instance | Comparaison | Différence médiane appariée | IC bootstrap 95 % | A12 (jeu meilleur) | p de Wilcoxon, Holm | p succès exacte, Holm |
| --- | --- | --- | --- | --- | --- | --- |
| Ackley-10D | Jeu / GA fixe | 0.001 | [-0.001; 0.002] | 0.478 | 1 | 1 |
| Ackley-10D | Jeu / roulette | 0.001 | [-0; 0.002] | 0.402 | 1 | 1 |
| Ackley-10D | Jeu / meilleur opérateur statique | 0.005 | [0.003; 0.005] | 0.009 | 0 | 1 |
| Berlin52 | Jeu / GA fixe | -249.5 | [-521.5; 36] | 0.677 | 1 | 1 |
| Berlin52 | Jeu / roulette | -67.5 | [-212.5; 69.5] | 0.562 | 1 | 1 |
| Berlin52 | Jeu / meilleur opérateur statique | -231 | [-416.525; -115] | 0.69 | 0.4967 | 1 |
| eil51 | Jeu / GA fixe | 9 | [-13; 20] | 0.487 | 1 | 1 |
| eil51 | Jeu / roulette | 11 | [-2.5; 16.5] | 0.368 | 1 | 1 |
| eil51 | Jeu / meilleur opérateur statique | 7.5 | [-15; 23.5] | 0.502 | 1 | 1 |
| Griewank-10D | Jeu / GA fixe | -0 | [-0.012; 0.01] | 0.498 | 1 | 1 |
| Griewank-10D | Jeu / roulette | 0.007 | [-0.006; 0.012] | 0.446 | 1 | 1 |
| Griewank-10D | Jeu / meilleur opérateur statique | 0.013 | [0.006; 0.018] | 0.353 | 1 | 1 |
| kroA100 | Jeu / GA fixe | 371.5 | [-901; 1357.5] | 0.498 | 1 | 1 |
| kroA100 | Jeu / roulette | -439 | [-1083; 625.5] | 0.559 | 1 | 1 |
| kroA100 | Jeu / meilleur opérateur statique | -513.5 | [-2003.5; 940] | 0.563 | 1 | 1 |
| Rastrigin-10D | Jeu / GA fixe | 0 | [-0; 0] | 0.496 | 1 | 1 |
| Rastrigin-10D | Jeu / roulette | 0 | [-0; 0] | 0.403 | 1 | 1 |
| Rastrigin-10D | Jeu / meilleur opérateur statique | 0 | [0; 0] | 0.038 | 0 | 1 |
| Rastrigin-30D | Jeu / GA fixe | -0.004 | [-0.009; 0.002] | 0.638 | 1 | 1 |
| Rastrigin-30D | Jeu / roulette | -0.004 | [-0.008; 0.002] | 0.664 | 1 | 1 |
| Rastrigin-30D | Jeu / meilleur opérateur statique | 0.004 | [0.001; 0.009] | 0.261 | 0.6359 | 1 |
| Rosenbrock-10D | Jeu / GA fixe | -0.251 | [-0.6; -0.076] | 0.668 | 1 | 1 |
| Rosenbrock-10D | Jeu / roulette | -0.203 | [-0.467; 0.069] | 0.572 | 1 | 1 |
| Rosenbrock-10D | Jeu / meilleur opérateur statique | 0.42 | [-0.081; 0.585] | 0.343 | 1 | 1 |
| Rosenbrock-30D | Jeu / GA fixe | -0.128 | [-0.649; 0.79] | 0.576 | 1 | 1 |
| Rosenbrock-30D | Jeu / roulette | -0.088 | [-0.399; 0.048] | 0.618 | 1 | 1 |
| Rosenbrock-30D | Jeu / meilleur opérateur statique | 0.278 | [-0.212; 0.406] | 0.377 | 1 | 1 |
| st70 | Jeu / GA fixe | 12.5 | [-13.5; 33] | 0.442 | 1 | 1 |
| st70 | Jeu / roulette | 20.5 | [-5; 50] | 0.364 | 1 | 1 |
| st70 | Jeu / meilleur opérateur statique | 12 | [-26.5; 54.5] | 0.421 | 1 | 1 |
| TSP-20 | Jeu / GA fixe | 0 | [0; 0] | 0.583 | 1 | 1 |
| TSP-20 | Jeu / roulette | -0 | [-0; 0] | 0.683 | 1 | 1 |
| TSP-20 | Jeu / meilleur opérateur statique | 0 | [-0; 0] | 0.68 | 0.15 | 1 |
| TSP-50 | Jeu / GA fixe | -7.6 | [-27.473; 7.236] | 0.602 | 1 | 1 |
| TSP-50 | Jeu / roulette | 1.057 | [-25.096; 14.249] | 0.477 | 1 | 1 |
| TSP-50 | Jeu / meilleur opérateur statique | -24.361 | [-51.14; -9.433] | 0.684 | 0.6359 | 1 |
<!-- AUTO_TESTS_END -->

### Vue agrégée sur les 12 instances

Le rang moyen classe les huit méthodes d'après leur médiane par instance
(rang 1 = meilleure). Les nombres de victoires, égalités et défaites comptent
les comparaisons appariées à chaque instance contre les sept autres méthodes.

<!-- AUTO_AGGREGATE_START -->
| Budget | Méthode | Victoires | Égalités | Défaites | Rang moyen (8 méthodes) |
| --- | --- | --- | --- | --- | --- |
| 2 400 | Opérateur statique k=1 | 59 | 0 | 25 | 3.08 |
| 2 400 | Jeu | 52 | 1 | 31 | 3.62 |
| 2 400 | Roulette | 51 | 0 | 33 | 3.75 |
| 2 400 | GA fixe | 48 | 1 | 35 | 3.96 |
| 2 400 | Opérateur statique k=2 | 40 | 0 | 44 | 4.67 |
| 2 400 | Opérateur statique k=3 | 34 | 0 | 50 | 5.17 |
| 2 400 | Opérateur statique k=4 | 31 | 0 | 53 | 5.42 |
| 2 400 | Opérateur statique k=0 | 20 | 0 | 64 | 6.33 |
| Supérieur mis à l'échelle | Jeu | 51 | 8 | 25 | 3.25 |
| Supérieur mis à l'échelle | Roulette | 55 | 7 | 22 | 3.29 |
| Supérieur mis à l'échelle | Opérateur statique k=1 | 48 | 7 | 29 | 3.54 |
| Supérieur mis à l'échelle | GA fixe | 42 | 7 | 35 | 4.04 |
| Supérieur mis à l'échelle | Opérateur statique k=3 | 38 | 7 | 39 | 4.71 |
| Supérieur mis à l'échelle | Opérateur statique k=0 | 33 | 7 | 44 | 5.12 |
| Supérieur mis à l'échelle | Opérateur statique k=2 | 23 | 8 | 53 | 5.92 |
| Supérieur mis à l'échelle | Opérateur statique k=4 | 17 | 7 | 60 | 6.12 |
<!-- AUTO_AGGREGATE_END -->

### E.5 Sensibilité et équilibre

La sensibilité fait varier les paramètres autour de leur valeur gelée; la
meilleure cellule observée n'est pas réutilisée comme réglage nominal. Les
fréquences $x_t$ sont comparées aux équilibres $x^*$, et leur distance est
tracée sur une instance continue et un TSP.

<!-- AUTO_SENSITIVITY_START -->
| Instance | Paramètre | Valeur | Runs | Médiane du meilleur résultat | Succès |
| --- | --- | --- | --- | --- | --- |
| Rastrigin-10D | K | 2 | 30 | 3.973 | 30/30 |
| Rastrigin-10D | K | 5 | 30 | 2.342 | 30/30 |
| Rastrigin-10D | eta | 0.35 | 30 | 2.038 | 30/30 |
| Rastrigin-10D | eta | 10 | 30 | 1.971 | 30/30 |
| Rastrigin-10D | eta | 2 | 30 | 2.021 | 30/30 |
| Rastrigin-10D | eta | 5 | 30 | 2.342 | 30/30 |
| Rastrigin-10D | mu | 0.05 | 30 | 3.036 | 30/30 |
| Rastrigin-10D | mu | 0.1 | 30 | 2.178 | 30/30 |
| Rastrigin-10D | mu | 0.2 | 30 | 2.342 | 30/30 |
| Rastrigin-10D | population | 10 | 30 | 2.342 | 30/30 |
| Rastrigin-10D | population | 20 | 30 | 2.731 | 30/30 |
| Rastrigin-10D | population | 30 | 30 | 4.202 | 30/30 |
| Rastrigin-10D | population | 60 | 30 | 5.575 | 30/30 |
| Rastrigin-10D | rho | 0 | 30 | 2.209 | 30/30 |
| Rastrigin-10D | rho | 0.25 | 30 | 2.342 | 30/30 |
| Rastrigin-10D | rho | 0.5 | 30 | 1.386 | 30/30 |
| Rastrigin-10D | update_every | 10 | 30 | 2.342 | 30/30 |
| Rastrigin-10D | update_every | 5 | 30 | 1.239 | 30/30 |
| TSP-20 | K | 2 | 30 | 435.153 | 8/30 |
| TSP-20 | K | 5 | 30 | 450.775 | 6/30 |
| TSP-20 | eta | 0.35 | 30 | 450.775 | 6/30 |
| TSP-20 | eta | 10 | 30 | 463.14 | 5/30 |
| TSP-20 | eta | 2 | 30 | 431.605 | 13/30 |
| TSP-20 | eta | 5 | 30 | 445.175 | 10/30 |
| TSP-20 | mu | 0.05 | 30 | 458.322 | 7/30 |
| TSP-20 | mu | 0.1 | 30 | 450.775 | 6/30 |
| TSP-20 | mu | 0.2 | 30 | 450.949 | 8/30 |
| TSP-20 | population | 10 | 30 | 450.775 | 6/30 |
| TSP-20 | population | 20 | 30 | 439.653 | 11/30 |
| TSP-20 | population | 30 | 30 | 464.77 | 7/30 |
| TSP-20 | population | 60 | 30 | 506.364 | 0/30 |
| TSP-20 | rho | 0 | 30 | 439.418 | 11/30 |
| TSP-20 | rho | 0.25 | 30 | 453.537 | 6/30 |
| TSP-20 | rho | 0.5 | 30 | 450.775 | 6/30 |
| TSP-20 | update_every | 10 | 30 | 441.022 | 11/30 |
| TSP-20 | update_every | 5 | 30 | 450.775 | 6/30 |
<!-- AUTO_SENSITIVITY_END -->

La campagne produit des courbes de convergence avec moyenne et écart-type,
ainsi que médiane et IQR. Elle enregistre également les proportions
d'opérateurs et la distance à l'équilibre.

![Convergence Rastrigin-10D au budget comparable](../results/convergence_rastrigin10_2400.png)

![Convergence TSP-20 au budget comparable](../results/convergence_tsp20_2400.png)

![Fréquences et équilibres sur Rastrigin-10D](../results/equilibrium_rastrigin10.png)

![Fréquences et équilibres sur TSP-20](../results/equilibrium_tsp20.png)

### E.6 Attribution du crédit

Les trois crédits sont comparés séparément sous le même budget. Le mode
`pre_mutation` utilise davantage d'évaluations intermédiaires par enfant, qui
sont toutes comptées.

<!-- AUTO_CREDIT_ABLATION_START -->
| Méthode | Comparaison de crédit | Instances | Médiane des différences | Borne basse typique IC 95 % | Borne haute typique IC 95 % |
| --- | --- | --- | --- | --- | --- |
| game | parent1 − best_parent | 12/12 | -0.851 | -7.507 | 5.218 |
| game | pre_mutation − best_parent | 12/12 | 71.394 | 44.149 | 89.078 |
| roulette | parent1 − best_parent | 12/12 | 0.112 | -13.261 | 24.607 |
| roulette | pre_mutation − best_parent | 12/12 | 57.473 | 36.428 | 89.904 |
<!-- AUTO_CREDIT_ABLATION_END -->

## F. Analyse et discussion

<!-- AUTO_DISCUSSION_START -->
Au 2 400 évaluations, les différences médianes appariées jeu − GA fixe favorisent le jeu sur 8/12 instances, sont nulles sur 0 et le défavorisent sur 4. Après correction de Holm, 1 comparaison est significative: Rastrigin-10D (désavantage du jeu, p ajustée = 0.0453, A12 = 0.229).

Au 2 400 évaluations, les différences médianes appariées jeu − roulette favorisent le jeu sur 6/12 instances, sont nulles sur 0 et le défavorisent sur 6. Après correction de Holm, aucune comparaison n'est significative.

Au 2 400 évaluations, les différences médianes appariées jeu − meilleur opérateur statique choisi sur validation favorisent le jeu sur 4/12 instances, sont nulles sur 0 et le défavorisent sur 8. Après correction de Holm, 2 comparaisons sont significatives: Ackley-10D (désavantage du jeu, p ajustée = 0.000139, A12 = 0.160); Rastrigin-10D (avantage du jeu, p ajustée = 0.00126, A12 = 0.861).

Au budget supérieur mis à l'échelle, les différences médianes appariées jeu − GA fixe favorisent le jeu sur 6/12 instances, sont nulles sur 1 et le défavorisent sur 5. Après correction de Holm, aucune comparaison n'est significative.

Au budget supérieur mis à l'échelle, les différences médianes appariées jeu − roulette favorisent le jeu sur 6/12 instances, sont nulles sur 0 et le défavorisent sur 6. Après correction de Holm, aucune comparaison n'est significative.

Au budget supérieur mis à l'échelle, les différences médianes appariées jeu − meilleur opérateur statique choisi sur validation favorisent le jeu sur 3/12 instances, sont nulles sur 1 et le défavorisent sur 8. Après correction de Holm, 2 comparaisons sont significatives: Ackley-10D (désavantage du jeu, p ajustée = 1.34e-07, A12 = 0.009); Rastrigin-10D (désavantage du jeu, p ajustée = 2.64e-07, A12 = 0.038).

Le temps moyen des runs du jeu représente 1.43 fois celui du GA fixe à 2 400 évaluations et 1.34 fois au budget supérieur. Les tableaux donnent les médianes et IQR à côté des moyennes et écarts-types.

La campagne plus longue utilise un budget proportionnel à la dimension (24 000 évaluations pour 10 dimensions ou 20 villes, puis mise à l'échelle linéaire). Les succès TSP sont mesurés par rapport à l'optimum TSPLIB, ou à la meilleure tournée d'une référence indépendante pour les TSP synthétiques. Les tests portent sur les graines de test et ne servent pas à retuner les paramètres.

Réponse à la question : le jeu n'apporte pas de gain général robuste. À 2 400 évaluations, il fait mieux que l'opérateur statique choisi sur Rastrigin-10D, mais moins bien sur Ackley-10D; il est aussi significativement moins bon que le GA fixe sur Rastrigin-10D. Au budget supérieur, aucune comparaison contre le GA fixe ou la roulette ne reste significative, et le jeu est significativement moins bon que l'opérateur statique choisi sur Ackley-10D et Rastrigin-10D. Il coûte davantage en temps. Les résultats suggèrent que la qualité du pool d'opérateurs et la taille de population pèsent au moins autant que la règle du jeu; cette observation reste limitée aux instances et budgets étudiés. Les optima de référence des TSP synthétiques sont des seuils issus de runs longs, pas des optima prouvés.
<!-- AUTO_DISCUSSION_END -->

Le modèle ne représente pas une interaction stratégique mesurée entre
opérateurs; il applique une pénalité de congestion supposée à des récompenses
empiriques. Les conclusions ne valent que pour les instances, les opérateurs,
les budgets et les paramètres annoncés. Les références heuristiques des TSP
synthétiques sont des seuils de comparaison issus de runs longs, pas des
optima prouvés.

## Contenu livré et reproduction

- `src/` : noyau GA, sélecteurs, fonctions continues et TSP.
- `src/problems/data/` : quatre fichiers TSPLIB95 et leur provenance.
- `experiments/` : campagnes, statistiques, figures et génération des
  tableaux du rapport.
- `results_v1/` : résultats v1 archivés tels quels.
- `results/` : CSV des nouvelles campagnes, paramètres gelés, historiques
  compressés `.csv.gz`, statistiques et figures générées.
- `tests/` : tests unitaires et garde exacte de régression v1.

Les commandes de reproduction complètes sont dans le README. Les CSV sont la
source des tableaux; les valeurs du rapport ne sont pas ressaisies à la main.

## Références bibliographiques

1. Consoli, P. A., Mei, Y., Minku, L. L. et Yao, X. (2016). « Dynamic
   selection of evolutionary operators based on online learning and fitness
   landscape analysis ». *Soft Computing*, 20, 3889–3914.
   https://doi.org/10.1007/s00500-016-2126-x
2. Yang, G. (2017). « Game Theory-Inspired Evolutionary Algorithm for Global
   Optimization ». *Algorithms*, 10(4), article 111.
   https://doi.org/10.3390/a10040111
3. Leboucher, C., Shin, H.-S., Chelouah, R., Le Ménec, S., Siarry, P.,
   Formoso, M., Tsourdos, A. et Kotenkoff, A. (2018). « An Enhanced Particle
   Swarm Optimisation Method Integrated With Evolutionary Game Theory ».
   *IEEE Transactions on Games*, 10(2), 221–230.
   https://doi.org/10.1109/TG.2017.2787343
4. Liu, H. et Nishi, T. (2022). « Strategy dynamics particle swarm
   optimizer ». *Information Sciences*, 582, 665–703.
   https://doi.org/10.1016/j.ins.2021.10.028
5. Cuevas, E., Luque, A., Aguirre, N., Navarro, M. A. et Rodríguez, A.
   (2024). « Metaheuristic optimization with dynamic strategy adaptation: An
   evolutionary game theory approach ». *Physica A: Statistical Mechanics and
   its Applications*, 645, article 129831.
   https://doi.org/10.1016/j.physa.2024.129831
6. Reinelt, G. (1991). « TSPLIB—A Traveling Salesman Problem Library ».
   *ORSA Journal on Computing*, 3(4), 376–384.
https://doi.org/10.1287/ijoc.3.4.376

