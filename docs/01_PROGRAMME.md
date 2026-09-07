# Programme — Informatique appliquée (S5)

**8 h, en 4 blocs de 2 h, en binômes, sur machines de l'école (droits administrateur
disponibles).** Public : premières années, aucun prérequis (ni ligne de commande, ni
Python).

> **Découpage du 07/09.** L'installation (bloc 1) se fait **en séance**, scriptée — le
> pré-vol maison (`00_PRE-VOL_Installation.md`) devient un support de préparation en plus
> de la séance, pas un substitut. Le bloc 4 devient un **TP** de visualisation ParaView, pas
> une démonstration de 30 min. Ces deux points sont des propositions de l'accompagnement
> pédagogique, pas des décisions arrêtées — voir « Points ouverts » ci-dessous.

## Fil conducteur

Une seule donnée maritime, simple et réelle dans sa forme : un **relevé d'essais de
vitesse** d'un navire — vitesse `V` (nœuds) et puissance `P` (kW), 18 points
(`data/essais_vitesse.csv`). Au fil des blocs, on la lit, on la calcule, on la trace,
et on fait apparaître la **loi en cube** $P \approx k\,V^{3}$ : « aller deux fois plus
vite coûte environ huit fois plus de puissance ». Concret, à leur portée, et ça prépare
le S7 sans rien en supposer.

---

## Bloc 1 — Environnement (WSL, Ubuntu 24.04, VS Code) (2 h)

**Objectif** : à la fin des 2 h, chaque binôme a une machine qui marche et sait où vivent
ses fichiers.

- Installation **scriptée** : WSL + Ubuntu 24.04, VS Code + extension WSL, Python et les
  3 bibliothèques (numpy, matplotlib, pandas) — un script unique, idempotent.
- Redémarrage obligatoire après `wsl --install` : prévu dans le minutage, pas subi.
- Windows ↔ Linux : où vivent les fichiers, pourquoi on travaille dans `/home/`.
- Porte de sortie de la séance : `scripts/verifie_mon_install.py` doit passer.

**Livrable** : bloc de vérification d'environnement, sans `[ MANQUE ]`.

→ `docs/02_BLOC1_Environnement.md`

---

## Bloc 2 — TP commandes Unix & Git (2 h)

**Objectif** : savoir se déplacer dans un terminal Linux, retrouver une information dans
un fichier de données, et comprendre ce que git montre de l'état d'un dépôt.

- Se déplacer et regarder : `pwd`, `ls`, `cd`, `tree`, `cat`, `less`, `head`, `tail`.
- Chercher : `grep`, `find`, complétion avec `Tab`, historique avec `↑`.
- Ouvrir le dépôt dans VS Code (`code .`), terminal intégré.
- Une progression de tâches sur `data/essais_vitesse.csv` : chaque commande sert à obtenir
  un résultat qu'on ne pouvait pas obtenir autrement.
- Git, premiers pas : `status`, `log`, `diff`, `add`, `commit` — dans le clone local,
  sans remote, sans rien pousser nulle part.

**Livrable** : une valeur retrouvée dans `data/essais_vitesse.csv`, la commande exacte qui
l'a produite, et une phrase expliquant ce qu'elle fait. Vérifiable sans l'enseignant.

→ `docs/03_BLOC2_Shell-Git.md`

---

## Bloc 3 — TP Python de post-traitement (2 h)

**Objectif** : lire le fichier de données, calculer, tracer une figure propre, et faire
apparaître la loi en cube — par le calcul et par le graphe.

- Variables, listes, `for`, `if` ; lire `data/essais_vitesse.csv` (`open()` puis `pandas`).
- Calculer : moyenne, extremum, le rapport $P/V^3$.
- `matplotlib` : points vs courbe, axes légendés, export PNG.
- Échelle log-log : la loi en cube devient une droite de pente 3 — **produite par eux**.

> **Point dur** (signalé au LOT 1, à instruire) : ce bloc fusionne les bases Python *et*
> le post-traitement dans 2 h, pour un public sans aucun prérequis — c'est le vrai risque
> du nouveau découpage. Deux leviers possibles, à trancher par l'enseignant : un script à
> trous plutôt qu'une page blanche pour `scripts/analyse_essais.py` / `scripts/trace_essais.py`,
> et/ou du travail inter-blocs (préparation avant la séance).

**Livrable** : script (moyenne, extremum, $P/V^3$) + figure `P(V)` légendée (points +
modèle cube) exportée en PNG, avec commentaire.

→ `docs/04_BLOC3_Python-Trace.md`

---

## Bloc 4 — TP ParaView (2 h)

**Objectif** : ouvrir, regarder, filtrer, exporter — pas d'interprétation d'écoulement, pas
de vocabulaire CFD non défini. Manipuler, ne pas conclure.

- Ouvrir un jeu de données 3D, se déplacer dans la vue (rotation, zoom).
- Colorer un champ, filtrer (coupe, seuil), exporter une image ou un extrait.
- Cadrage explicite : *« voici ce que vous ferez en deuxième cycle, une fois la mécanique
  des fluides acquise »*.

**Livrable** : les 3 livrables des blocs 1–3 réunis au propre dans votre clone du dépôt, plus
une capture de la manipulation ParaView.

→ `docs/05_BLOC4_ParaView.md`

---

## Évaluation

| Livrable | Bloc | Poids indicatif |
|---|---|---|
| Bloc de vérification d'installation, sans `[ MANQUE ]` | B1 | présence |
| Valeur retrouvée dans un fichier + commande expliquée | B2 | 25 % |
| Script : moyenne + extremum + $P/V^3$ constant | B3 | 25 % |
| Figure `P(V)` légendée et exportée + commentaire | B3 | 25 % |
| Clone du dépôt propre et à jour + capture ParaView | B4 | 25 % |

Travail en binôme : les deux noms sur chaque livrable, dans `rendus/` de votre clone
local (pas de dépôt séparé par binôme — voir bloc 2, module git).

---

## Points ouverts (décisions enseignant)

1. Installation en séance (proposition) ou pré-vol maintenu strictement à la maison.
2. TP ParaView de visualisation (proposition) ou démo de 30 min conservée.
3. Bloc 3 : script à trous ou page blanche pour les deux exercices.

Si l'enseignant tranche autrement sur 1 ou 2, seuls les blocs 1 et 4 changent — le reste
du programme (blocs 2 et 3, fil conducteur, évaluation) tient.
