# Séance 1 — Informatique appliquée (S5) — source des diapositives

Une diapo = un bloc `## Diapo <N> — <titre>`, se termine à `---`. Champs : voir
`_Setup/NOTE_GABARIT_PPTX.md`. Matière reprise de `docs/01_PROGRAMME.md`,
`docs/02_BLOC1_Environnement.md`, `docs/00b_CA_NA_PAS_MARCHE.md`, `docs/00_PRE-VOL_Installation.md`.

---

## Diapo 0 — Couverture
**Disposition** : Couverture
**Segment / timing** : Ouverture

**Contenu affiché** :
Informatique appliquée
S5 · Génie Maritime — 8 h, 4 blocs de 2 h, en binômes
Séance 1 — Environnement

**Notes d'orateur** :
Premier contact avec ce module. Public sans prérequis : ni ligne de commande, ni Python.
Rassurer d'emblée là-dessus avant toute chose.

---

## Diapo 1 — Accroche : la question chiffrée
**Disposition** : Accroche
**Segment / timing** : Ouverture (5 min)

**Contenu affiché** :
Un navire double sa vitesse d'essai (8 → 16 nœuds).
Effet sur la puissance nécessaire ?

**Notes d'orateur** :
Laisser la salle proposer un ordre de grandeur avant de montrer la diapo suivante — seul
moment du fil conducteur où on attend une réponse avant de la donner. Les 18 mesures de
`data/essais_vitesse.csv` viennent d'un navire fictif, aucune source sous droits.

---

## Diapo 2 — Figure : la loi en cube
**Disposition** : Figure
**Segment / timing** : Ouverture (5 min, suite)

**Contenu affiché** :
×8,13 en puissance — pas ×2. C'est la loi en cube : P ≈ k·V³.

**Figure(s)** : `FIG:S5-001` — `Images/FIG-S5-001-loi-cube.png` — Essais de vitesse,
18 points mesurés, modèle P=k·V³ calé sur les données

**Crédit** : données pédagogiques (navire fictif), figure produite pour ce cours

**Notes d'orateur** :
×8,13 est la valeur RÉELLE mesurée entre les points à 8,0 et 16,0 nœuds du CSV (pas une
valeur théorique arrondie) — la théorie donne exactement ×8. Enchaîner : « ce jeu de
données très simple va porter les 4 blocs de ce module ».

---

## Diapo 3 — Figure : vue autrement
**Disposition** : Figure
**Segment / timing** : Ouverture (5 min, fin)

**Contenu affiché** :
En échelle log-log, la même loi devient une droite — de pente 3.

**Figure(s)** : `FIG:S5-002` — `Images/FIG-S5-002-log-log.png` — Mêmes essais, échelle
log-log, pente mesurée

**Crédit** : données pédagogiques (navire fictif), figure produite pour ce cours

**Notes d'orateur** :
Pente mesurée ≈ 2,98 sur les données réelles — les étudiants la retrouveront eux-mêmes
au bloc 3, avec `numpy.polyfit`, personne ne la leur montre avant.

---

## Diapo 4 — Section : le programme
**Disposition** : Section
**Segment / timing** : transition

**Contenu affiché** :
8 h, 4 blocs, un seul fil conducteur

**Notes d'orateur** :
(pur diviseur, rien à ajouter)

---

## Diapo 5 — Progression : quatre séances, un seul fil
**Disposition** : Progression
**Segment / timing** : transition (suite)

**Contenu affiché** :
Quatre séances, un seul fil

**Progression** :
actif: 1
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
Reprise de la diapositive que l'enseignant avait collée à la main en séance (perdue à la
régénération du LOT D, absente de la source à l'époque) — désormais produite par la
chaîne, `actif: 1` puisqu'on ouvre le bloc 1. Les séances suivantes reprendront cette
même diapositive avec `actif: 2`, `3`, `4`, repère déplacé.

---

## Diapo 6 — Tableau : les quatre blocs
**Disposition** : Tableau
**Segment / timing** : Présentation du programme (10 min)

**Contenu affiché** :
Un module, quatre blocs de 2 h
| Bloc | Contenu | Livrable |
|---|---|---|
| 1 — Environnement | WSL, Ubuntu, VS Code, script d'installation | bloc de vérification sans erreur |
| 2 — Shell & Git | commandes Unix sur le vrai CSV, premiers pas git | valeur retrouvée + commande |
| 3 — Python | lire, calculer, tracer, la loi en cube par le calcul | script + figure exportée |
| 4 — ParaView | ouvrir, colorer, filtrer, exporter un fichier 3D | capture d'écran |

**Notes d'orateur** :
Le fil conducteur (essais de vitesse) traverse les 4 blocs sans rien supposer d'acquis —
seul le bloc 4 change de jeu de données (Poiseuille, ParaView).

---

## Diapo 7 — Tableau : évaluation
**Disposition** : Tableau
**Segment / timing** : Présentation du programme (5 min)

**Contenu affiché** :
Comment c'est noté — facultative ici, ça compte dans la suite
| Livrable | Bloc | Poids |
|---|---|---|
| Bloc de vérification d'installation | B1 | présence |
| Progression à tiroirs, niveaux 1-3 (socle) | B2 | 15 % |
| Exercice git (commits, .gitignore) | B2 | 10 % |
| Script moyenne/extremum/P÷V³ | B3 | 25 % |
| Figure P(V) exportée + commentaire | B3 | 25 % |
| Clone à jour + capture ParaView | B4 | 25 % |

**Notes d'orateur** :
Cette note ne compte pas dans cette UE. Le niveau qu'elle mesure, lui, compte dans la
suite — d'où le tableau chiffré malgré tout. Travail en binôme, les deux noms sur chaque
livrable, tout dans `rendus/` du même clone — pas de dépôt séparé par binôme (voir
bloc 2, module git). Le niveau 4 du bloc 2 (bonus) ne pèse rien dans ce tableau, exprès.

---

## Diapo 8 — Section : bloc 1, l'environnement
**Disposition** : Section
**Segment / timing** : transition vers le bloc 1

**Contenu affiché** :
Bloc 1 — Environnement

**Notes d'orateur** :
(pur diviseur)

---

## Diapo 9 — Rappel : objectif de la séance
**Disposition** : Rappel
**Segment / timing** : Bloc 1 (2 h)

**Contenu affiché** :
Objectif de la séance

**Rappel** :
À la fin des 2 h : chaque binôme a une machine qui marche et sait où vivent ses
fichiers. Pas de commandes Unix ici — c'est le bloc 2.

**Notes d'orateur** :
Le repère de module (bodies[1]) est rempli automatiquement depuis le Segment/timing.

---

## Diapo 10 — Tableau : ce qu'il faut sur chaque machine
**Disposition** : Tableau
**Segment / timing** : Bloc 1, avant de lancer le script

**Contenu affiché** :
Prérequis machine
| | |
|---|---|
| Windows | 10 (2004+/build 19041) ou Windows 11 |
| Mémoire | 8 Go conseillés |
| Disque libre | 10 Go |
| Droits | compte administrateur |
| Réseau | ~2 Go à télécharger (WSL + Ubuntu) |

**Notes d'orateur** :
Sur machines de l'école, droits admin disponibles — c'est ce qui rend l'installation en
séance possible. Détail pas à pas si besoin : `docs/00_PRE-VOL_Installation.md`.

---

## Diapo 11 — Corps : le script, étape par étape
**Disposition** : Corps
**Segment / timing** : Bloc 1, 0h00-0h05

**Contenu affiché** :
`installer_poste.ps1` : un script, cinq étapes
1. WSL + Ubuntu-24.04
2. VS Code + extension WSL
3. Python + numpy / matplotlib / pandas
4. Clonage du dépôt du cours
5. `verifie_mon_install.py` — le bilan final

Chaque étape vérifie d'abord si elle est déjà faite avant d'agir : relancer le script ne
casse rien, ne réinstalle rien d'inutile.

**Notes d'orateur** :
Le point de rupture : après `wsl --install`, redémarrage obligatoire, durée variable —
prévu dans le minutage (diapo suivante), pas subi.

---

## Diapo 12 — Rappel : le redémarrage
**Disposition** : Rappel
**Segment / timing** : Bloc 1, 0h05-1h00 (le point de rupture)

**Contenu affiché** :
Le redémarrage

**Rappel** :
Si WSL n'était pas installé, le script s'arrête après `wsl --install` et demande un
redémarrage. Une étape reste manuelle et ne se scripte pas : le tout premier lancement
d'Ubuntu demande un nom d'utilisateur et un mot de passe Linux — à noter, il sera
redemandé à chaque `sudo`.

**Notes d'orateur** :
En binôme, une machine qui marche suffit pour repartir — l'autre se répare pendant que
le binôme avance déjà. Présenter le fil conducteur pendant l'attente (déjà fait, diapos 1-3).

---

## Diapo 13 — Corps : si ça bloque
**Disposition** : Corps
**Segment / timing** : Bloc 1, en cas de blocage

**Contenu affiché** :
Trois pannes reviennent tout le temps
- Virtualisation désactivée dans le BIOS → l'activer, ou repli sur la machine du binôme.
- Pas de droits administrateur → machine de l'école déjà admin, sinon signaler avant la séance.
- Windows trop ancien (< build 19041) → mettre à jour, ou travailler à deux sur une machine.

Dans tous les cas : `docs/00b_CA_NA_PAS_MARCHE.md`, et on répare ensemble pendant que le
binôme avance sur l'autre machine.

**Notes d'orateur** :
Si un binôme n'y arrive vraiment pas dans les 2 h : il termine à la maison avant le bloc 2,
même script, même page de dépannage — pas bloquant sur le moment.

---

## Diapo 14 — Clôture
**Disposition** : Cloture
**Segment / timing** : Bilan (2 h)

**Contenu affiché** :
Fin du bloc 1 : `verifie_mon_install.py` sans erreur, sur chaque machine.

**Notes d'orateur** :
Annoncer la suite à l'oral : bloc 2, premières commandes Unix, sur ce même jeu de
données (contenu court à l'écran par construction, voir NOTE_GABARIT_PPTX.md — la
disposition Cloture ne prend qu'une ligne courte, le symbole de coin occupe le bas-droit).
Vérifier avant de libérer la salle : badge `WSL: Ubuntu-24.04` visible en bas à gauche de
VS Code sur chaque poste.
