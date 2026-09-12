# Séance 3 — Informatique appliquée (S5) — source des diapositives

Une diapo = un bloc `## Diapo <N> — <titre>`, se termine à `---`. Champs : voir
`_Setup/NOTE_GABARIT_PPTX.md`. Matière reprise de `docs/04_BLOC3_Python-Trace.md` et des
scripts `scripts/analyse_essais.py` / `scripts/trace_essais.py` (squelettes à trous, lus
tels quels — rien inventé sur leur contenu).

---

## Diapo 0 — Couverture
**Disposition** : Couverture
**Segment / timing** : Ouverture

**Contenu affiché** :
Informatique appliquée
S5 · Génie Maritime — 8 h, 4 blocs de 2 h, en binômes
Séance 3 — Python

**Notes d'orateur** :
Environnement et premières commandes Unix/git acquis. Public : n'a jamais écrit de
script Python avant ce bloc.

---

## Diapo 1 — Progression : quatre séances, un seul fil
**Disposition** : Progression
**Segment / timing** : transition

**Contenu affiché** :
Quatre séances, un seul fil

**Progression** :
actif: 3
1 — Environnement
WSL, Ubuntu, VS Code, script d'installation
2 — Shell & Git
Commandes Unix sur le vrai CSV, premiers pas git
3 — Python
Lire, calculer, tracer, la loi en cube par le calcul
4 — ParaView
Ouvrir, colorer, filtrer, exporter un fichier 3D
liaison: Les quatre blocs travaillent la même donnée, un relevé d'essais de vitesse.

**Notes d'orateur** :
Le repère se déplace : la même diapositive qu'aux séances 1 et 2, `actif: 3` cette fois.

---

## Diapo 2 — Rappel : où on en est
**Disposition** : Rappel
**Segment / timing** : Bloc 3 (2 h)

**Contenu affiché** :
Où on en est

**Rappel** :
L'environnement marche (séance 1), les commandes Unix et git sont vues (séance 2).
Aujourd'hui : le même fichier, mais lu, calculé et tracé — la loi en cube apparaît cette
fois par le calcul, pas par une figure qu'on vous montre.

**Notes d'orateur** :
Le repère de module (bodies[1]) est rempli automatiquement depuis le Segment/timing.

---

## Diapo 3 — Figure : ce que vous avez vu en séance 1
**Disposition** : Figure
**Segment / timing** : transition

**Contenu affiché** :
Aujourd'hui, vous retrouvez cette courbe par le calcul — pas seulement en la regardant.

**Figure(s)** : `FIG:S5-001` — `Images/FIG-S5-001-loi-cube.png` — Essais de vitesse,
18 points mesurés, modèle P=k·V³ calé sur les données

**Crédit** : données pédagogiques (navire fictif), figure produite pour ce cours

**Notes d'orateur** :
Réemploi de la figure de séance 1 (`generer_figures_S01.py`), déjà à la palette de la
charte — ne pas en fabriquer une autre. Volontairement la figure en ÉCHELLE NORMALE, pas
la log-log (`FIG-S5-002`) : celle-ci reste réservée, sa pente ne doit pas être montrée
avant que les étudiants ne la mesurent eux-mêmes au tracé.

---

## Diapo 4 — Section : lancer Python, les briques de base
**Disposition** : Section
**Segment / timing** : 0h00-0h15

**Contenu affiché** :
Lancer Python, les briques de base (15 min)

**Notes d'orateur** :
(pur diviseur)

---

## Diapo 5 — Corps : variables, listes, boucle, test
**Disposition** : Corps
**Segment / timing** : 0h00-0h15

**Contenu affiché** :
`python3` ouvre l'invite interactive, ou un fichier `.py` exécuté par `python3 fichier.py`.
`V = 12.0` puis `P = 1996` puis `print(P / V**3)` — proche de 1,15
`for v in [8.0, 10.0, 12.0, 14.0]: print(v, "noeuds ->", v**3, "V^3")`

**Notes d'orateur** :
Exercice éclair : afficher, pour chaque vitesse de `vitesses`, la valeur `v**3`.

---

## Diapo 6 — Section : lire le fichier de données
**Disposition** : Section
**Segment / timing** : 0h15-0h35

**Contenu affiché** :
Lire le fichier de données (20 min)

**Notes d'orateur** :
(pur diviseur)

---

## Diapo 7 — Comparaison : à la main, puis avec pandas
**Disposition** : Comparaison
**Segment / timing** : 0h15-0h35

**Comparaison** :
A — À la main, pour comprendre
`open(...).read().splitlines()`, puis une boucle qui coupe chaque ligne sur la virgule et
remplit deux listes `V` et `P`.
B — Avec pandas, l'outil normal
`df = pd.read_csv("data/essais_vitesse.csv")` puis `df.head()`

**Notes d'orateur** :
Les deux lisent le même fichier — la boucle à la main montre ce que pandas fait pour vous
en une ligne.

---

## Diapo 8 — Section : calculer
**Disposition** : Section
**Segment / timing** : 0h35-1h05

**Contenu affiché** :
Calculer — `analyse_essais.py` (30 min)

**Notes d'orateur** :
(pur diviseur)

---

## Diapo 9 — Corps : le squelette à compléter (livrable 1)
**Disposition** : Corps
**Segment / timing** : 0h35-1h05

**Contenu affiché** :
Trois lignes marquées `# A COMPLETER` — le script plante volontairement tant qu'elles n'y sont pas.
1. `P_moy = ...` — puissance moyenne (indice : `.mean()`)
2. `i = ...` — index de la vitesse maximale (indice : `.idxmax()`)
3. `df["P_sur_V3"] = ...` — le rapport `P / V³` pour chaque ligne

**Notes d'orateur** :
Le script plante volontairement tant que les trois lignes ne sont pas remplies — c'est le
signal que le travail n'est pas fini, pas un bug. Livrable 1
(`rendus/bloc3_<nom1>_<nom2>.py` une fois complété) : le script affiche la puissance
moyenne et la vitesse maximale, le tableau `P/V³` s'affiche sans erreur, et 2-3 phrases
(fichier `.md` à côté) : ce rapport est-il constant ? Si `P = k·V³` alors `P/V³ = k` =
constante.

---

## Diapo 10 — Section : tracer
**Disposition** : Section
**Segment / timing** : 1h05-1h45

**Contenu affiché** :
Tracer — `trace_essais.py` (40 min)

**Notes d'orateur** :
(pur diviseur)

---

## Diapo 11 — Corps : d'abord à la main, puis le squelette
**Disposition** : Corps
**Segment / timing** : 1h05-1h45

**Contenu affiché** :
D'abord à la main, pour voir :
`plt.plot(V, P, "o")` puis `plt.xlabel(...)`, `plt.ylabel(...)`, `plt.title(...)`,
`plt.grid(True)`, `plt.show()`
Puis le squelette `trace_essais.py` — deux blancs :
1. `k` — le facteur du modèle P = k·V³, calé sur vos données (même calcul qu'au livrable 1)
2. L'échelle log-log — remplacer `ax2.plot(...)` par `ax2.loglog(...)`, même signature

**Notes d'orateur** :
Tant que les blancs ne sont pas remplis, le script s'arrête avec une erreur claire
(`unsupported operand type(s) for *: 'ellipsis' and ...`) — normal, compléter la ligne
indiquée par le message.

---

## Diapo 12 — Accroche : le deuxième blanc
**Disposition** : Accroche
**Segment / timing** : 1h05-1h45

**Contenu affiché** :
En échelle normale, la loi en cube est une courbe qui monte vite.
En échelle log-log, elle devient une droite — vous allez la voir apparaître.

**Notes d'orateur** :
C'est le moment du bloc. Ne pas montrer la figure log-log avant qu'ils ne l'aient produite
eux-mêmes (réserve : `Images/FIG-S5-002-log-log.png` existe déjà pour la séance 1, mais
n'a rien à faire sur cette diapositive). La pente mesurée doit tomber près de 3 — c'est le
script lui-même qui compare (`np.polyfit(np.log(V), np.log(P), 1)[0]`), avec un ✅ ou ⚠️
affiché en fin d'exécution (tolérance ±0,3) : mentionner que ce contrôle existe déjà, ne
pas le réexpliquer en détail.

---

## Diapo 13 — Section : figure finale
**Disposition** : Section
**Segment / timing** : 1h45-2h00

**Contenu affiché** :
Figure finale (15 min)

**Notes d'orateur** :
(pur diviseur)

---

## Diapo 14 — Corps : exigences avant de rendre
**Disposition** : Corps
**Segment / timing** : 1h45-2h00

**Contenu affiché** :
Une fois le script complet : une figure à deux panneaux, et l'exposant mesuré à l'écran.
- Regardez la figure — ouvrez-la dans VS Code, ne vous fiez pas au seul « ça tourne »
- Copiez-la dans `rendus/figure_bloc3_<nom1>_<nom2>.png`
- 2 phrases : la puissance croît-elle proportionnellement à V ? à V² ? à V³ ? que coûte,
  en puissance, le passage de 11 à 14 nœuds (le script l'affiche) ?
- Comparez votre exposant avec un autre binôme — proche du sien et de 3, pas forcément
  identique (bruit de mesure, normal ; un écart franc, lui, signale une erreur de calcul)

**Notes d'orateur** :
Le fichier produit est `sortie/essais_vitesse.png`. Livrable 2. Le rapprochement avec un
autre binôme est la même boucle de retour qu'au bloc 2 — la principale récompense
disponible en renforcement.

---

## Diapo 15 — Exemple : pour les binômes en avance
**Disposition** : Exemple
**Segment / timing** : 1h45-2h00 (si le temps le permet)

**Contenu affiché** :
Pour les binômes en avance

**Exemple** :
Au lieu de fixer le modèle à P = k·V³, laissez l'exposant libre : ajustez P = k·Vⁿ par
régression sur les données en échelle log-log (`np.polyfit` donne `n` et `ln k` d'un
coup) et calculez l'écart résiduel entre modèle et mesures.

Est-ce que `n` tombe plus près de 3 qu'avec le modèle imposé ?

**Notes d'orateur** :
Extension, pas un troisième livrable — à proposer seulement si le socle (livrables 1 et 2)
est déjà fait et vérifié.

---

## Diapo 16 — Clôture
**Disposition** : Cloture
**Segment / timing** : Bilan (2 h)

**Contenu affiché** :
Fin du bloc 3 : la loi en cube retrouvée par le calcul, sur vos propres chiffres.

**Notes d'orateur** :
Annoncer la suite à l'oral : bloc 4, ParaView, un jeu de données différent (Poiseuille),
premier contact avec la visualisation 3D — cadrage explicite : « ce que vous ferez en
deuxième cycle, une fois la mécanique des fluides acquise », pas d'interprétation
d'écoulement attendue aujourd'hui.
