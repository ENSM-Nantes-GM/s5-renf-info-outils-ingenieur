# Bloc 2 — TP commandes Unix & Git (2 h)

**Binômes.** Objectif : savoir se déplacer dans un terminal Linux, retrouver une
information dans un fichier de données, et comprendre ce que git montre de l'état d'un
dépôt. L'environnement (bloc 1) est acquis, on ne réinstalle rien.

---

## 0 h 00 – 0 h 15 · On se repère

### Windows ↔ Linux : où sont mes fichiers ?

- WSL, c'est un **Linux entier** qui tourne dans Windows. Il a son propre disque.
- Vos fichiers Linux : `/home/<votre_nom>/` (raccourci : `~`).
- Depuis l'Explorateur Windows, on y accède via `\\wsl$\Ubuntu-24.04\home\<votre_nom>\`.
- Le disque Windows `C:` est visible depuis Linux dans `/mnt/c/`.
- **Règle** : on travaille **dans `~`**, pas dans `/mnt/c`. C'est plus rapide et plus fiable.

---

## 0 h 15 – 1 h 00 · Se déplacer, lister, lire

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

## 1 h 00 – 2 h 00 · TP — retrouver un résultat dans les essais de vitesse

Nouvelles commandes pour ce TP :

| Commande | Ce qu'elle fait | Exemple |
|---|---|---|
| `grep "texte" fichier` | cherche un texte dans un fichier | `grep "13.0" data/essais_vitesse.csv` |
| `grep -n` | + numéro de ligne | `grep -n "puissance" data/*.csv` |
| `grep -i` | ignore majuscules/minuscules | `grep -i "vitesse" docs/01_PROGRAMME.md` |
| `grep "^13.0,"` | ancre en **début de ligne** — évite de matcher par accident un nombre qui contiendrait la même suite de chiffres ailleurs sur la ligne | `grep "^13.0," data/essais_vitesse.csv` |
| `find` | cherche des fichiers par nom | `find . -name "*.md"` |
| `grep -r` | cherche dans toute une arbo | `grep -r "loi en cube" .` |
| `sort -t, -k1,1n` | trie un CSV numériquement sur la 1re colonne | `sort -t, -k1,1n data/essais_vitesse.csv` |
| `|` (tube) | envoie la sortie d'une commande dans une autre | `tail -n +2 fichier \| sort ...` |

**Le TP (livrable)** — en binôme, répondez aux 3 questions ci-dessous dans
`rendus/bloc2_<nom1>_<nom2>.md` **de votre dépôt de binôme** (pas celui du cours). Pour
chaque question : **la valeur trouvée**, **la commande exacte** utilisée, et **une
phrase** expliquant ce qu'elle fait.

> Chaque commande doit être une commande que vous avez **réellement tapée et exécutée**
> — pas une commande recopiée d'ici sans l'avoir lancée.

**Question 1 — combien de mesures ?**
Combien le fichier `data/essais_vitesse.csv` contient-il **de mesures** (pas de lignes —
l'en-tête n'est pas une mesure) ?
*(reprenez ce que vous avez observé en Exercice A.4)*

**Question 2 — une valeur précise.**
Quelle puissance a été relevée à **13,0 nœuds** ?

**Question 3 — les extrêmes, sans les supposer.**
Sans regarder le fichier à l'œil pour deviner l'ordre des lignes, retrouvez la vitesse
**minimale** et la vitesse **maximale** testées, chacune avec sa puissance. *Indice* :
`sort -t, -k1,1n data/essais_vitesse.csv` trie le fichier par vitesse croissante — mais
essayez d'abord sans exclure l'en-tête avec `tail -n +2`, regardez ce que `sort` en fait,
puis corrigez.

**Bonus** :
- une seule commande qui affiche **uniquement** les lignes à 13,0 nœuds **et** à 16,0
  nœuds (indice : `grep -E` accepte un `|` *dans son motif*, entre parenthèses) ;
- `grep "13.0"` (sans le `^` ni la virgule) fonctionne très bien sur ce fichier — mais
  pourquoi n'est-ce **pas garanti en général** ? Sur quel genre de fichier ça casserait ?

**Vérifiable sans l'enseignant** : les 3 valeurs sont fixes (elles sont dans le fichier).
Deux binômes qui trouvent le même chiffre par deux commandes différentes — l'un avec
`head`/`tail`, l'autre avec `sort` — se sont mutuellement validés : comparez vos réponses
avec un autre binôme avant de rendre.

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
find . -name "*.csv"     retrouver des fichiers
sort -t, -k1,1n fichier  trier un CSV numériquement sur la 1re colonne
Tab   complète    ↑   commande précédente    Ctrl+C   interrompt
```
