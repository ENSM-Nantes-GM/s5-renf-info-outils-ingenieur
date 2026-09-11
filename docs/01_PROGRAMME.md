# Programme — Informatique appliquée (S5)

**8 h, en 4 blocs de 2 h, en binômes, sur machines de l'école (droits administrateur
disponibles).** Public : premières années, aucun prérequis (ni ligne de commande, ni
Python).

> **Organisation.** L'installation (bloc 1) se fait **en séance**, scriptée. Le pré-vol
> maison (`00_PRE-VOL_Installation.md`) reste le mode d'emploi détaillé et le repli si
> l'installation doit être terminée chez soi — pas un substitut à la séance. Le bloc 4
> est un **TP** de visualisation ParaView.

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

**Objectif** : une progression à quatre niveaux sur `data/essais_vitesse.csv`, du plus
simple au plus avancé, puis comprendre ce que git montre de l'état d'un dépôt.

- Se déplacer et regarder : `pwd`, `ls`, `cd`, `tree`, `cat`, `less`, `head`, `tail`.
- La progression à tiroirs, quatre niveaux sur le même fichier : **retrouver** (`grep`),
  **compter et trier** (`wc`, `sort`), **filtrer** (`awk`), et un tiroir bonus qui fait
  apparaître la loi en cube à la main. **Socle : niveaux 1 à 3** — la grande majorité du
  groupe doit les atteindre ; le niveau 4 est un bonus assumé, sans pression.
- Git, premiers pas : `status`, `log`, `diff`, `add`, `commit` — dans le clone local (le
  même que celui cloné à la main en séance 1), sans remote, sans rien pousser nulle part.

**Livrable** : pour chaque niveau atteint, la valeur trouvée, la commande exacte qui l'a
produite, et une phrase expliquant ce qu'elle fait. Vérifiable sans l'enseignant.

→ `docs/03_BLOC2_Shell-Git.md`

---

## Bloc 3 — TP Python de post-traitement (2 h)

**Objectif** : lire le fichier de données, calculer, tracer une figure propre, et faire
apparaître la loi en cube — par le calcul et par le graphe.

- Variables, listes, `for`, `if` ; lire `data/essais_vitesse.csv` (`open()` puis `pandas`).
- Calculer : moyenne, extremum, le rapport $P/V^3$.
- `matplotlib` : points vs courbe, axes légendés, export PNG.
- Échelle log-log : la loi en cube devient une droite de pente 3 — **produite par eux**.

> **Bloc dense** : les bases Python *et* le post-traitement tiennent dans 2 h, pour un
> public sans prérequis. Pour que le temps aille à la compréhension plutôt qu'à la
> syntaxe, `scripts/analyse_essais.py` et `scripts/trace_essais.py` sont fournis en
> **squelettes à compléter**, pas en pages blanches.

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

> **Cette note ne compte pas dans cette UE.** Le niveau qu'elle mesure, lui, compte dans
> la suite : ce cours est un renforcement, et le tableau ci-dessous reste chiffré pour que
> l'exigence soit explicite plutôt que floue — sans devenir une note qui remonte.

| Livrable | Bloc | Poids indicatif |
|---|---|---|
| Bloc de vérification d'installation, sans `[ MANQUE ]` | B1 | présence |
| Progression à tiroirs, niveaux 1 à 3 (socle) : valeur + commande par niveau atteint | B2 | 15 % |
| Exercice git : nombre de commits avant/après, ligne du `.gitignore` identifiée | B2 | 10 % |
| Script : moyenne + extremum + $P/V^3$ constant | B3 | 25 % |
| Figure `P(V)` légendée et exportée + commentaire | B3 | 25 % |
| Clone du dépôt propre et à jour + capture ParaView | B4 | 25 % |

Le niveau 4 du bloc 2 (bonus assumé) ne pèse rien dans ce tableau — c'est volontaire, il
récompense autrement (voir `docs/03_BLOC2_Shell-Git.md`).

Travail en binôme : les deux noms sur chaque livrable, dans `rendus/` de votre clone
local (pas de dépôt séparé par binôme — voir bloc 2, module git).
