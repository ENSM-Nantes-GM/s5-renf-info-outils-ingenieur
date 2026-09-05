# Programme — Informatique appliquée (S5)

**8 h, en 4 blocs de 2 h, en binômes.** Public : premières années, aucun prérequis
(ni ligne de commande, ni Python). Installation faite **en devoir entre les blocs**
(voir `00_PRE-VOL_Installation.md`).

## Fil conducteur

Une seule donnée maritime, simple et réelle dans sa forme : un **relevé d'essais de
vitesse** d'un navire — vitesse `V` (nœuds) et puissance `P` (kW), 18 points
(`data/essais_vitesse.csv`). Au fil des blocs, on la lit, on la calcule, on la trace,
et on fait apparaître la **loi en cube** $P \approx k\,V^{3}$ : « aller deux fois plus
vite coûte environ huit fois plus de puissance ». Concret, à leur portée, et ça prépare
le S7 sans rien en supposer.

---

## Bloc 1 — Environnement et shell (2 h)

**Objectif** : être à l'aise dans le terminal et comprendre où sont les fichiers.

- Rattrapage des installations en retard (binômes : on avance sur la machine qui marche).
- Windows ↔ Linux : où vivent les fichiers, `\\wsl$\...`, pourquoi on travaille dans `/home/`.
- Se déplacer et regarder : `pwd`, `ls`, `cd`, `tree`, `cat`, `less`, `head`, `tail`.
- Chercher : `grep`, `find`, complétion avec `Tab`, historique avec `↑`.
- Ouvrir le dépôt dans VS Code (`code .`), terminal intégré.

**Livrable** : retrouver une valeur précise dans un fichier texte (ex. la puissance à
13 nœuds dans `data/essais_vitesse.csv`) et expliquer la commande utilisée.

→ `docs/02_BLOC1_Shell.md`

---

## Bloc 2 — Python, les bases utiles (2 h)

**Objectif** : lire un fichier de données, boucler dessus, calculer.

- Lancer Python : `python3`, un script `.py`, l'exécuter depuis le terminal.
- Variables, nombres, listes, `for`, `if`.
- Lire `data/essais_vitesse.csv` (d'abord à la main avec `open()`, puis avec `pandas`).
- Calculer : moyenne, minimum/maximum, le rapport $P/V^3$ pour chaque ligne.

**Livrable** : un script qui affiche la **puissance moyenne**, la **vitesse maximale**
de l'essai, et constate que $P/V^3$ est à peu près **constant**.

→ `docs/03_BLOC2_Python.md`

---

## Bloc 3 — Tracé et post-traitement (2 h)

**Objectif** : produire une figure propre et lisible.

- `matplotlib` : `plot`, points vs courbe, `xlabel`, `ylabel`, `title`, `legend`, `grid`.
- Superposer les points mesurés et le modèle $k\,V^3$ ajusté.
- Échelle log-log : la loi en cube devient une **droite de pente 3**.
- Exporter en PNG propre (`savefig`, `dpi`, taille).

**Livrable** : une figure `P(V)` légendée, avec points de mesure + modèle cube, exportée
en PNG, plus une phrase de commentaire.

→ `docs/04_BLOC3_Trace.md`

---

## Bloc 4 — Consolidation + démonstration ParaView (2 h)

**Objectif** : consolider, et donner un aperçu de la suite.

- 1 h 30 : reprise/finition des livrables, mini-quiz, aide entre binômes.
- 30 min : **démonstration ParaView** par l'enseignant, sur des données préparées d'avance.
  Cadrage explicite : *« voici ce que vous ferez en deuxième cycle »*. Ce n'est **pas** une
  compétence évaluée — sans bagage CFD, ce ne serait que de l'appui sur des boutons.

**Livrable** : les 3 livrables des blocs 1–3 réunis, au propre, dans le dépôt du binôme.

→ `docs/05_BLOC4_Consolidation.md`

---

## Évaluation

| Livrable | Bloc | Poids indicatif |
|---|---|---|
| Bloc de vérification d'installation renvoyé (pré-vol) | avant B1 | présence |
| Valeur retrouvée dans un fichier + commande expliquée | B1 | 25 % |
| Script : moyenne + extremum + $P/V^3$ constant | B2 | 30 % |
| Figure `P(V)` légendée et exportée + commentaire | B3 | 35 % |
| Dépôt du binôme propre et à jour | B4 | 10 % |

Travail en binôme : les deux noms sur chaque livrable, dépôt partagé.
