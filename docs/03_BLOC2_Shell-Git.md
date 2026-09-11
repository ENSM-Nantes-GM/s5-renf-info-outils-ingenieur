# Bloc 2 — TP commandes Unix & Git (2 h)

**Binômes.** Objectif : une progression à quatre niveaux sur le même fichier
(`data/essais_vitesse.csv`), du plus simple au plus avancé, puis comprendre ce que git
montre de l'état d'un dépôt. L'environnement (bloc 1) est acquis, on ne réinstalle rien.

> **Socle de la séance : niveaux 1 à 3.** C'est ce que tout le monde doit atteindre — la
> grande majorité du groupe doit y arriver, c'est le choix retenu pour ce cours de
> renforcement. Le niveau 4 est un **bonus assumé** : pas de pression s'il n'est pas
> atteint, mais il ouvre sur le bloc 3, à ne pas escamoter pour les binômes en avance.

---

## 0 h 00 – 0 h 15 · On se repère

### Windows ↔ Linux : où sont mes fichiers ?

- WSL, c'est un **Linux entier** qui tourne dans Windows. Il a son propre disque.
- Vos fichiers Linux : `/home/<votre_nom>/` (raccourci : `~`).
- Depuis l'Explorateur Windows, on y accède via `\\wsl$\Ubuntu-24.04\home\<votre_nom>\`.
- Le disque Windows `C:` est visible depuis Linux dans `/mnt/c/`.
- **Règle** : on travaille **dans `~`**, pas dans `/mnt/c`. C'est plus rapide et plus fiable.

---

## 0 h 15 – 0 h 40 · Se déplacer, lister, lire

Tapez, observez, recommencez. Le `Tab` complète les noms, la flèche `↑` rappelle la
commande précédente.

| Commande | Ce qu'elle fait | Exemple |
|---|---|---|
| `pwd` | affiche où je suis | `pwd` → `/home/vous/Informatique-Appliquee-S5` |
| `ls` | liste le dossier | `ls`, `ls -l` (détails), `ls -la` (+ cachés) |
| `cd` | change de dossier | `cd docs`, `cd ..` (remonter), `cd ~` (maison) |
| `tree` | arborescence | `tree -L 2` (2 niveaux) — si absent : `sudo apt install tree` |
| `cat` | affiche tout le fichier | `cat data/essais_vitesse.csv` |
| `less` | affiche page par page | `less docs/01_PROGRAMME.md` (`q` pour quitter) |
| `head` / `tail` | début / fin | `head -3 data/essais_vitesse.csv`, `tail -5 ...` |
| `wc -l` | compte les lignes | `wc -l data/essais_vitesse.csv` |

**Exercice A** — sans quitter le terminal :
1. Placez-vous dans le dépôt, affichez le chemin complet.
2. Listez `data/`. Combien de fichiers ?
3. Affichez les 3 premières lignes de `data/essais_vitesse.csv`. Que contient la 1re ligne ?
4. `wc -l data/essais_vitesse.csv` répond-il à « combien de **mesures** contient ce
   fichier » ? Comparez avec `tail -n +2 data/essais_vitesse.csv | wc -l`. Les deux
   nombres sont différents — pourquoi ? *(on s'en resert dans le TP ci-dessous)*

### Ouvrir le tout dans VS Code

```bash
code .
```
Le terminal intégré s'ouvre avec `` Ctrl+ù `` (ou `` Ctrl+` ``). Vous y tapez les **mêmes**
commandes. L'explorateur de fichiers à gauche montre la même arborescence.

---

## 0 h 40 – 1 h 35 · La progression à tiroirs

Un seul fichier, `data/essais_vitesse.csv`, quatre niveaux. Chaque niveau rouvre le
fichier avec un outil de plus — vous ne repartez pas de zéro, vous creusez. **Niveaux 1
à 3 : le socle**, tout le monde doit y arriver. **Niveau 4 : bonus assumé**, si le temps
le permet — pas de pression sinon, mais ne le sautez pas si vous êtes en avance, il
ouvre sur le bloc 3.

**Le rendu** — un fichier par binôme, `rendus/bloc2_<nom1>_<nom2>.md` **de votre clone
du dépôt du cours** (dans `rendus/`, ignoré — voir module git plus bas). Pour **chaque
niveau atteint** : la valeur trouvée, **la commande exacte** utilisée, une phrase
expliquant ce qu'elle fait.

> Chaque commande doit être une commande que vous avez **réellement tapée et exécutée**
> — pas une commande recopiée d'ici sans l'avoir lancée.

**Vérifiable sans l'enseignant** : les valeurs sont fixes. Deux binômes qui trouvent le
même chiffre par deux chemins différents se sont mutuellement validés — comparez vos
réponses avec un autre binôme avant de rendre. En renforcement, cette boucle de retour
est la principale récompense disponible.

---

### Niveau 1 — retrouver

| Commande | Ce qu'elle fait | Exemple |
|---|---|---|
| `grep "texte" fichier` | cherche un texte dans un fichier | `grep "13.0" data/essais_vitesse.csv` |
| `grep "^13.0,"` | ancre en **début de ligne** — évite de matcher par accident un nombre qui contiendrait la même suite de chiffres ailleurs sur la ligne | `grep "^13.0," data/essais_vitesse.csv` |

**Tâche** : quelle puissance a été relevée à **13,0 nœuds** ?

---

### Niveau 2 — compter et trier

| Commande | Ce qu'elle fait | Exemple |
|---|---|---|
| `wc -l` | compte les lignes | `wc -l data/essais_vitesse.csv` |
| `tail -n +2` | tout sauf la 1re ligne | `tail -n +2 data/essais_vitesse.csv` |
| `sort -t, -k1,1n` | trie un CSV numériquement sur la 1re colonne | `sort -t, -k1,1n data/essais_vitesse.csv` |
| `|` (tube) | envoie la sortie d'une commande dans une autre | `tail -n +2 fichier \| sort ...` |

**Tâche 1** — combien le fichier contient-il **de mesures** (pas de lignes — l'en-tête
n'est pas une mesure) ? *(reprenez ce que vous avez observé en Exercice A.4)*

**Tâche 2** — sans regarder le fichier à l'œil pour deviner l'ordre des lignes,
retrouvez la vitesse **minimale** et la vitesse **maximale** testées, chacune avec sa
puissance. *Indice* : `sort -t, -k1,1n data/essais_vitesse.csv` trie par vitesse
croissante — mais essayez d'abord **sans** exclure l'en-tête avec `tail -n +2`, regardez
ce que `sort` en fait, puis corrigez. Retenez ce réflexe, il revient au niveau suivant.

---

### Niveau 3 — filtrer

Nouvelle commande : `awk`, qui sait comparer une colonne à un nombre — ce que `grep`
ne sait pas faire.

```bash
awk -F, '$2 > ___' fichier      # -F, : les colonnes sont séparées par une virgule
                                 # $2  : la 2e colonne (puissance_kW)
```

**Tâche 1** — remplacez `___` par `2000` : quelle est la **première** vitesse dont la
puissance dépasse 2000 kW ?

**Tâche 2** — combien de mesures au total dépassent 2000 kW ? *(indice : la même
commande, avec `wc -l` derrière un tube)*

> **Le même piège qu'au niveau 2 vous attend ici, sous une autre forme.** Lancez la
> commande du niveau 3 **sans** l'avoir fait précéder de `tail -n +2` : que se passe-t-il
> sur la première ligne du résultat ? `awk` compare `puissance_kW` (le texte de
> l'en-tête) à `2000` comme si c'était un nombre — et le résultat de cette comparaison
> n'est pas celui qu'on attend. Le réflexe du niveau 2 (exclure l'en-tête **avant** de
> traiter les données) s'applique à tout nouvel outil, pas seulement à `sort`.

---

### Niveau 4 — le tiroir du fond *(bonus assumé)*

Deux mesures du fichier, 8,0 et 16,0 nœuds — la vitesse a doublé.

**Tâche** : retrouvez la puissance à ces deux vitesses (deux `grep`, comme au niveau 1),
puis calculez le rapport (la plus grande puissance divisée par la plus petite). La
vitesse a doublé — la puissance a-t-elle doublé elle aussi ?

> Vous venez de retrouver, avec un shell et une calculatrice, ce que le bloc 3 appelle la
> **loi en cube**. Personne ne vous l'a montrée — elle était dans vos propres chiffres.

---

## 1 h 35 – 2 h 00 · Git : premiers pas

Vous avez tapé `git clone` en séance 1, à la main, sans que personne n'ait le temps
d'expliquer ce que cette commande faisait. Voici ce qu'elle a posé sur votre disque.

Vous travaillez depuis le début dans un **clone** du dépôt du cours — il n'y a pas de
dépôt séparé « à vous ». Ce module regarde ce que git voit dans **ce clone-là**, sans
rien envoyer nulle part (pas de compte à créer, pas de remote, pas de `push` : votre
historique reste **local à votre machine**).

| Commande | Ce qu'elle fait | Exemple |
|---|---|---|
| `git status` | état du dépôt : rien à signaler, modifié, ajouté, non suivi | `git status` |
| `git log --oneline` | historique des commits, un par ligne, du plus récent au plus ancien | `git log --oneline` |
| `git show <hash>` | détail d'un commit précis : quels fichiers, quel changement | `git show <hash> --stat` |
| `git diff` | ce qui a changé mais n'est pas encore ajouté (`add`) | `git diff docs/01_PROGRAMME.md` |
| `git add <fichier>` | prépare un fichier pour le prochain commit | `git add carnet_marie_paul.md` |
| `git commit -m "message"` | enregistre un instantané des fichiers ajoutés | `git commit -m "premier essai"` |
| `cat .gitignore` | liste ce que git a pour consigne d'ignorer, et pourquoi (voir les commentaires) | `cat .gitignore` |

**Exercice (livrable, vérifiable sans l'enseignant)** :

1. `git log --oneline` — combien de commits contient l'historique du dépôt à ce jour ?
   Notez ce nombre : **N**.
2. Retrouvez, dans cet historique, le commit qui a renommé ce bloc en « Shell & Git »
   (indice : `git log --oneline` puis lisez les messages — pas besoin de deviner, le
   message le dit). Notez son identifiant court (les 7 premiers caractères).
3. Créez, **à la racine du dépôt**, un fichier `carnet_<vosdeuxprenoms>.md` avec une
   ligne : votre binôme et la date du jour. Lancez `git status` : dans quelle catégorie
   apparaît-il ?
4. Créez, dans `rendus/` (créez le dossier s'il n'existe pas), un second fichier
   quelconque. Relancez `git status`. **Ce second fichier n'apparaît pas** — pourquoi ?
   Ouvrez `.gitignore` et trouvez la ligne responsable. *(C'est voulu : votre travail
   individuel ne doit jamais remonter vers le dépôt du cours — c'est aussi pour ça qu'il
   n'y a pas de dépôt séparé par binôme : un seul dépôt, un `.gitignore` qui protège les
   dossiers de travail de chacun.)*
5. `git add carnet_<vosdeuxprenoms>.md`, puis `git status` à nouveau : qu'est-ce qui a
   changé dans l'affichage ?
6. `git commit -m "carnet de bord"`, puis `git log --oneline` : le nombre de commits est
   maintenant **N + 1**. Vérifiez-le.

**Vérifiable sans l'enseignant** : le nombre de commits avant/après (N puis N+1), et le
nom du fichier retrouvé dans `.gitignore`, sont des faits vérifiables par n'importe quel
autre binôme sur sa propre machine — ils doivent trouver un N différent (leur historique
avance au même rythme que le vôtre, c'est le même dépôt cloné) mais **le même
comportement** sur les étapes 3 à 6.

> Ce commit reste **local à votre clone** — il ne part nulle part, il n'y a pas de
> remote configuré pour vous, et ce n'est pas grave si votre historique personnel diverge
> d'un binôme à l'autre à partir de maintenant : il vous appartient.

---

## Aide-mémoire à garder

```
pwd            où suis-je
ls -l          que contient ce dossier
cd X / cd ..   entrer dans X / remonter
cat / less     lire un fichier
head / tail    voir le début / la fin
wc -l          compter les lignes
tail -n +2 f | wc -l     compter les mesures (sans l'en-tête)
grep "^texte," fichier   chercher "texte" en début de ligne
sort -t, -k1,1n fichier  trier un CSV numériquement sur la 1re colonne
awk -F, '$2>N' fichier   filtrer sur la 2e colonne (toujours après tail -n +2 !)
Tab   complète    ↑   commande précédente    Ctrl+C   interrompt

git status              état du dépôt (modifié / ajouté / non suivi)
git log --oneline       historique des commits
git diff fichier        ce qui a changé, pas encore ajouté
git add fichier         prépare un fichier pour le prochain commit
git commit -m "..."     enregistre un instantané
```
