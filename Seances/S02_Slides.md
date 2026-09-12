# Séance 2 — Informatique appliquée (S5) — source des diapositives

Une diapo = un bloc `## Diapo <N> — <titre>`, se termine à `---`. Champs : voir
`_Setup/NOTE_GABARIT_PPTX.md`. Matière reprise de `docs/03_BLOC2_Shell-Git.md` (à jour
après le LOT D — progression à tiroirs, socle niveaux 1-3, niveau 4 bonus assumé) et de
`enseignant/corriges/bloc2_corrige.md` (valeurs vérifiées par exécution réelle, reprises
ici telles quelles, jamais recalculées).

---

## Diapo 0 — Couverture
**Disposition** : Couverture
**Segment / timing** : Ouverture

**Contenu affiché** :
Informatique appliquée
S5 · Génie Maritime — 8 h, 4 blocs de 2 h, en binômes
Séance 2 — Shell & Git

**Notes d'orateur** :
L'environnement (bloc 1) est acquis, on ne réinstalle rien. Public : a suivi la séance 1,
sait ouvrir un terminal WSL et VS Code.

---

## Diapo 1 — Progression : quatre séances, un seul fil
**Disposition** : Progression
**Segment / timing** : transition

**Contenu affiché** :
Quatre séances, un seul fil

**Progression** :
actif: 2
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
Le repère se déplace : c'est la même diapositive qu'en séance 1, `actif: 2` cette fois.

---

## Diapo 2 — Rappel : où on en est
**Disposition** : Rappel
**Segment / timing** : Bloc 2 (2 h)

**Contenu affiché** :
Où on en est

**Rappel** :
La séance 1 a donné une machine qui marche (WSL, Ubuntu, VS Code). Aujourd'hui : les
premières commandes Unix sur le vrai fichier de données, puis ce que git montre de l'état
d'un dépôt. Rien à réinstaller.

**Notes d'orateur** :
Le repère de module (bodies[1]) est rempli automatiquement depuis le Segment/timing.

---

## Diapo 3 — Section : on se repère
**Disposition** : Section
**Segment / timing** : 0h00-0h15

**Contenu affiché** :
On se repère (15 min)

**Notes d'orateur** :
(pur diviseur)

---

## Diapo 4 — Corps : Windows et Linux, où sont mes fichiers ?
**Disposition** : Corps
**Segment / timing** : 0h00-0h15

**Contenu affiché** :
WSL, c'est un Linux entier qui tourne dans Windows — il a son propre disque.
- Vos fichiers Linux : `/home/<votre_nom>/` (raccourci : `~`)
- Depuis l'Explorateur Windows : `\\wsl$\Ubuntu-24.04\home\<votre_nom>\`
- Le disque Windows `C:` est visible depuis Linux dans `/mnt/c/`

Règle : on travaille dans `~`, pas dans `/mnt/c` — plus rapide, plus fiable.

**Notes d'orateur** :
Détail complet si besoin : `docs/03_BLOC2_Shell-Git.md`, section « On se repère ».

---

## Diapo 5 — Section : se déplacer, lister, lire
**Disposition** : Section
**Segment / timing** : 0h15-0h40

**Contenu affiché** :
Se déplacer, lister, lire (25 min)

**Notes d'orateur** :
(pur diviseur)

---

## Diapo 6 — Tableau : les commandes de base
**Disposition** : Tableau
**Segment / timing** : 0h15-0h40

**Contenu affiché** :
Tapez, observez, recommencez — Tab complète, ↑ rappelle
| Commande | Ce qu'elle fait |
|---|---|
| `pwd` | affiche où je suis |
| `ls`, `ls -l`, `ls -la` | liste le dossier (détails, + cachés) |
| `cd docs`, `cd ..`, `cd ~` | change de dossier |
| `cat` / `less` | affiche tout / page par page |
| `head -3` / `tail -5` | début / fin d'un fichier |
| `wc -l` | compte les lignes |

**Notes d'orateur** :
Aide-mémoire complet, avec les combinaisons `tail -n +2 \| wc -l` etc. : fin de
`docs/03_BLOC2_Shell-Git.md`.

---

## Diapo 7 — Corps : Exercice A
**Disposition** : Corps
**Segment / timing** : 0h15-0h40

**Contenu affiché** :
Sans quitter le terminal
1. Placez-vous dans le dépôt, affichez le chemin complet.
2. Listez `data/`. Combien de fichiers ?
3. Affichez les 3 premières lignes de `data/essais_vitesse.csv`. Que contient la 1re ligne ?
4. `wc -l data/essais_vitesse.csv` répond-il à « combien de mesures » ? Comparez avec
   `tail -n +2 data/essais_vitesse.csv | wc -l`. Pourquoi ces deux nombres diffèrent-ils ?

**Notes d'orateur** :
La question 4 est le premier signal du piège d'en-tête qui revient aux niveaux 2 et 3 —
ne pas trancher la réponse ici, elle se retrouve en tiroir suivant.

---

## Diapo 8 — Section : la progression à tiroirs
**Disposition** : Section
**Segment / timing** : 0h40-1h35

**Contenu affiché** :
La progression à tiroirs (55 min)

**Notes d'orateur** :
(pur diviseur)

---

## Diapo 9 — Tableau : quatre tiroirs, un seul fichier
**Disposition** : Tableau
**Segment / timing** : 0h40-1h35

**Contenu affiché** :
`data/essais_vitesse.csv` — chaque niveau rouvre le fichier avec un outil de plus
| Niveau | Outil | Socle ou bonus |
|---|---|---|
| 1 — retrouver | `grep` | socle |
| 2 — compter et trier | `wc`, `sort` | socle |
| 3 — filtrer | `awk` | socle |
| 4 — le tiroir du fond | calcul à la main | bonus assumé, sans pression |

**Notes d'orateur** :
Socle = niveaux 1 à 3, la grande majorité du groupe doit les atteindre (décidé par
l'enseignant le 11/09). Niveau 4 : bonus assumé — pas de pression s'il n'est pas atteint,
mais il ouvre sur le bloc 3, à ne pas escamoter pour les binômes en avance. Rendu : un
fichier par binôme, `rendus/bloc2_<nom1>_<nom2>.md`, valeur + commande exacte + phrase par
niveau atteint — vérifiable sans l'enseignant (deux binômes qui trouvent le même chiffre
par deux chemins différents se sont mutuellement validés).

---

## Diapo 10 — Corps : niveau 1, retrouver
**Disposition** : Corps
**Segment / timing** : 0h40-1h35 (socle)

**Contenu affiché** :
`grep "^13.0," data/essais_vitesse.csv`
L'ancre `^` en début de ligne évite de matcher par accident un nombre qui contiendrait la
même suite de chiffres ailleurs sur la ligne.

Tâche : quelle puissance a été relevée à 13,0 nœuds ?

**Notes d'orateur** :
Réponse vérifiée (`enseignant/corriges/bloc2_corrige.md`) : 2490 kW.

---

## Diapo 11 — Corps : niveau 2, compter et trier
**Disposition** : Corps
**Segment / timing** : 0h40-1h35 (socle)

**Contenu affiché** :
`wc -l` compte les lignes — mais l'en-tête n'est pas une mesure.
`tail -n +2 fichier | wc -l` compte les VRAIES mesures.

Tâche 1 : combien de mesures le fichier contient-il ?
Tâche 2 : retrouvez la vitesse minimale et la vitesse maximale testées, sans regarder à
l'œil (`sort -t, -k1,1n`) — essayez d'abord sans exclure l'en-tête, regardez ce que `sort`
en fait, puis corrigez.

**Notes d'orateur** :
Vérifié (corrigé) : 19 lignes dont l'en-tête → 18 mesures. `sort` sans exclusion place
l'en-tête EN TÊTE du tri numérique (un champ non numérique vaut 0) — précisément ce que
l'exercice demande de repérer. Une fois corrigé : minimum 7,0 nœuds / 406 kW, maximum
16,0 nœuds / 4831 kW. C'est ICI qu'apparaît pour la première fois le réflexe « exclure
l'en-tête avant de traiter les données » — il revient identique au niveau 3.

---

## Diapo 12 — Exemple : niveau 3, le même piège sous une autre forme
**Disposition** : Exemple
**Segment / timing** : 0h40-1h35 (socle)

**Contenu affiché** :
Niveau 3, filtrer — le même piège sous une autre forme

**Exemple** :
`awk -F, '$2 > ___' fichier` — `awk` sait comparer une colonne à un nombre, ce que `grep`
ne sait pas faire. Remplacez `___` par `2000`.

Lancée SANS exclure l'en-tête, cette commande matche l'en-tête lui-même : `awk` compare le
texte `puissance_kW` à `2000` comme une comparaison de chaînes, le résultat est vrai pour
une mauvaise raison. Le réflexe du niveau 2 (exclure l'en-tête D'ABORD) s'applique à tout
nouvel outil, pas seulement à `sort`.

Tâche 1 : la première vitesse dont la puissance dépasse 2000 kW ?
Tâche 2 : combien de mesures au total dépassent 2000 kW ?

**Notes d'orateur** :
Piège ASSUMÉ, pas un accident de rédaction — la doc le présente explicitement comme la
suite du niveau 2, sous une autre forme, et ne le corrige pas silencieusement. Réponses
vérifiées (corrigé) : 12,5 nœuds / 2213 kW est la première au-dessus de 2000 (12,0 donne
1996, juste en dessous) ; 8 mesures au total dépassent 2000 kW.

---

## Diapo 13 — Corps : niveau 4, le tiroir du fond (bonus assumé)
**Disposition** : Corps
**Segment / timing** : 0h40-1h35 (bonus, sans créneau dédié)

**Contenu affiché** :
Deux mesures du fichier, 8,0 et 16,0 nœuds — la vitesse a doublé.
Retrouvez la puissance à ces deux vitesses (deux `grep`, comme au niveau 1), puis calculez
le rapport (la plus grande puissance divisée par la plus petite).

La vitesse a doublé. La puissance, elle, a-t-elle doublé ?

**Notes d'orateur** :
Réponse vérifiée : 4831 / 594 ≈ 8,1 — vous venez de retrouver, avec un shell et une
calculatrice, ce que le bloc 3 appelle la loi en cube. Personne ne l'a montrée avant :
elle était dans leurs propres chiffres. Cohérent avec le ×8,13 annoté sur la figure de
séance 1 et l'exposant 2,979 mesuré au bloc 3 — trois calculs indépendants, même
phénomène.

---

## Diapo 14 — Section : git, premiers pas
**Disposition** : Section
**Segment / timing** : 1h35-2h00

**Contenu affiché** :
Git : premiers pas (25 min)

**Notes d'orateur** :
(pur diviseur)

---

## Diapo 15 — Accroche : le git clone de la semaine dernière
**Disposition** : Accroche
**Segment / timing** : 1h35-2h00

**Contenu affiché** :
Vous avez tapé `git clone` la semaine dernière, sans le temps de l'expliquer.
Voici ce que cette commande a posé sur votre disque.

**Notes d'orateur** :
Accroche fournie par le terrain (retour enseignant, séance 1), pas par le plan initial —
le module regarde ce que git voit dans CE clone-là, sans rien envoyer nulle part (pas de
compte, pas de remote, pas de push : l'historique reste local à la machine).

---

## Diapo 16 — Tableau : git, les commandes
**Disposition** : Tableau
**Segment / timing** : 1h35-2h00

**Contenu affiché** :
Ce que git montre de l'état du dépôt — rien ne part nulle part
| Commande | Ce qu'elle fait |
|---|---|
| `git status` | état : rien à signaler, modifié, ajouté, non suivi |
| `git log --oneline` | historique des commits, du plus récent au plus ancien |
| `git diff fichier` | ce qui a changé, pas encore ajouté |
| `git add fichier` | prépare un fichier pour le prochain commit |
| `git commit -m "message"` | enregistre un instantané |
| `cat .gitignore` | ce que git ignore, et pourquoi |

**Notes d'orateur** :
Le commit reste local au clone de l'étudiant — pas de remote configuré, pas grave si les
historiques divergent d'un binôme à l'autre à partir de maintenant.

---

## Diapo 17 — Corps : l'exercice git
**Disposition** : Corps
**Segment / timing** : 1h35-2h00

**Contenu affiché** :
Livrable vérifiable sans l'enseignant
1. `git log --oneline` — combien de commits (N) ?
2. Retrouvez le commit qui a renommé ce bloc en « Shell & Git ».
3. Créez `carnet_<vosdeuxprenoms>.md` à la racine — `git status` le classe où ?
4. Créez un second fichier dans `rendus/` — il n'apparaît PAS. Pourquoi ? (`.gitignore`)
5. `git add carnet_...md`, puis `git status` — qu'est-ce qui a changé ?
6. `git commit -m "carnet de bord"` — le nombre de commits est maintenant N + 1.

**Notes d'orateur** :
`rendus/` est ignoré délibérément : le travail individuel ne remonte jamais vers le dépôt
du cours — c'est aussi pour ça qu'il n'y a pas de dépôt séparé par binôme.

---

## Diapo 18 — Clôture
**Disposition** : Cloture
**Segment / timing** : Bilan (2 h)

**Contenu affiché** :
Fin du bloc 2 : socle (niveaux 1-3) atteint, git compris sur votre propre clone.

**Notes d'orateur** :
Décidé par l'enseignant le 11/09 : dans les cinq dernières minutes, faire le niveau 4 AU
TABLEAU (même si peu de binômes bonus l'ont atteint) — pour que la loi en cube apparaisse
pour tout le monde avant le bloc 3, pas seulement pour les binômes en avance. Annoncer la
suite à l'oral : bloc 3, Python, le même fichier, le calcul et le tracé.
