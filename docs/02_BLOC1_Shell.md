# Bloc 1 — Environnement et shell (2 h)

**Binômes.** Objectif : savoir se déplacer dans un terminal Linux et retrouver une
information dans des fichiers. On ne code pas encore.

---

## 0 h 00 – 0 h 30 · On répare et on se repère

### Rattrapage installations

- Chaque binôme lance, sur **chaque** machine :
  ```bash
  cd ~/Informatique-Appliquee-S5
  python3 scripts/verifie_mon_install.py
  ```
- Si une machine a des `[ MANQUE ]` : on suit `docs/00b_CA_NA_PAS_MARCHE.md` **pendant que
  le binôme avance sur la machine qui marche**. Une machine en état suffit pour démarrer.

### Windows ↔ Linux : où sont mes fichiers ?

- WSL, c'est un **Linux entier** qui tourne dans Windows. Il a son propre disque.
- Vos fichiers Linux : `/home/<votre_nom>/` (raccourci : `~`).
- Depuis l'Explorateur Windows, on y accède via `\\wsl$\Ubuntu-24.04\home\<votre_nom>\`.
- Le disque Windows `C:` est visible depuis Linux dans `/mnt/c/`.
- **Règle** : on travaille **dans `~`**, pas dans `/mnt/c`. C'est plus rapide et plus fiable.

---

## 0 h 30 – 1 h 15 · Se déplacer, lister, lire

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
4. Combien de lignes de données (sans l'en-tête) ?

### Ouvrir le tout dans VS Code

```bash
code .
```
Le terminal intégré s'ouvre avec `` Ctrl+ù `` (ou `` Ctrl+` ``). Vous y tapez les **mêmes**
commandes. L'explorateur de fichiers à gauche montre la même arborescence.

---

## 1 h 15 – 2 h 00 · Chercher une information

| Commande | Ce qu'elle fait | Exemple |
|---|---|---|
| `grep` | cherche un texte dans un fichier | `grep "13.0" data/essais_vitesse.csv` |
| `grep -n` | + numéro de ligne | `grep -n "puissance" data/*.csv` |
| `grep -i` | ignore majuscules/minuscules | `grep -i "vitesse" docs/01_PROGRAMME.md` |
| `find` | cherche des fichiers par nom | `find . -name "*.md"` |
| `grep -r` | cherche dans toute une arbo | `grep -r "loi en cube" .` |

**Exercice B (livrable)** — en binôme, à rendre à la fin du bloc :

> Dans `data/essais_vitesse.csv`, **quelle puissance a été relevée à 13,0 nœuds ?**
> Donnez :
> 1. la valeur,
> 2. **la commande exacte** que vous avez tapée pour la trouver,
> 3. une phrase expliquant ce que fait cette commande.
>
> Bonus : donnez la commande qui affiche **uniquement** la ligne des 13,0 nœuds **et** celle
> des 16,0 nœuds, en une seule fois.

Déposez la réponse dans un fichier `rendus/bloc1_<nom1>_<nom2>.md` **de votre dépôt de binôme**
(pas celui du cours).

---

## Aide-mémoire à garder

```
pwd            où suis-je
ls -l          que contient ce dossier
cd X / cd ..   entrer dans X / remonter
cat / less     lire un fichier
head / tail    voir le début / la fin
wc -l          compter les lignes
grep "texte" fichier     chercher "texte"
find . -name "*.csv"     retrouver des fichiers
Tab   complète    ↑   commande précédente    Ctrl+C   interrompt
```
