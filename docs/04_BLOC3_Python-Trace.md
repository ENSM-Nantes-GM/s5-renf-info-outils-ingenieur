# Bloc 3 — TP Python de post-traitement (2 h)

**Binômes.** Objectif : lire le fichier de données, calculer, tracer une figure propre,
et faire apparaître la loi en cube $P \approx k\,V^3$ — par le calcul et par le graphe.

> **Point dur (signalé au LOT 1, tranché par défaut au LOT 4)** : ce bloc fait tenir les
> bases Python *et* le post-traitement dans 2 h pour un public sans aucun prérequis.
> Choix retenu par défaut : `scripts/analyse_essais.py` et `scripts/trace_essais.py` sont
> des **squelettes à trous** (quelques lignes marquées `# A COMPLETER`), pas des pages
> blanches. Argument : sur 2 h sans prérequis, écrire `pandas`/`matplotlib` idiomatique
> depuis zéro mange le temps qui doit aller à la compréhension (loi en cube, log-log) ;
> compléter un calcul déjà cadré laisse ce temps disponible. **L'enseignant tranche** —
> si la page blanche est préférée, retirer les `...` des deux fichiers et garder le
> reste du minutage. Le second levier (travail inter-blocs, ex. lire le CSV en devoir
> avant la séance) reste disponible si 2 h s'avèrent trop justes à l'usage.

---

## 0 h 00 – 0 h 15 · Lancer Python, les briques de base

```bash
python3
```
ouvre l'invite interactive (`>>>`). On tape une ligne, elle s'exécute. `exit()` pour sortir.
Ou bien on écrit un fichier `.py` et on l'exécute : `python3 scripts/essai.py`.

```python
# nombres, variables, listes, boucle, test
V = 12.0
P = 1996
print(P / V**3)                      # proche de 1,15

vitesses = [8.0, 10.0, 12.0, 14.0]
for v in vitesses:
    print(v, "noeuds ->", v**3, "V^3")
```

**Exercice éclair** : affichez, pour chaque vitesse de `vitesses`, la valeur `v**3`.

---

## 0 h 15 – 0 h 35 · Lire le fichier de données

```python
# à la main, pour comprendre
lignes = open("data/essais_vitesse.csv").read().splitlines()
V, P = [], []
for ligne in lignes[1:]:                # on saute l'en-tête
    a, b = ligne.split(",")
    V.append(float(a)); P.append(float(b))

# avec pandas, l'outil normal
import pandas as pd
df = pd.read_csv("data/essais_vitesse.csv")
print(df.head())
```

---

## 0 h 35 – 1 h 05 · Calculer — `scripts/analyse_essais.py` (livrable 1)

Ouvrez `scripts/analyse_essais.py` : trois lignes sont marquées `# A COMPLETER`
(moyenne de `P`, index de la vitesse max avec `.idxmax()`, rapport `P / V**3`). Le
script **plante volontairement** tant qu'elles ne sont pas remplies — c'est le signal
que vous n'avez pas fini, pas un bug.

```bash
python3 scripts/analyse_essais.py
```

**Livrable 1** (`rendus/bloc3_<nom1>_<nom2>.py` de votre clone du dépôt, une fois complété) :
1. le script affiche **la puissance moyenne** et **la vitesse maximale** (+ sa puissance) ;
2. le tableau de `P / V**3` s'affiche sans erreur ;
3. **2–3 phrases** (dans un fichier `.md` à côté) : ce rapport est-il constant ? Qu'est-ce
   que ça dit sur la relation entre `P` et `V` ? *(indice : si $P = k\,V^3$ alors
   $P/V^3 = k$ = constante)*.

---

## 1 h 05 – 1 h 45 · Tracer — `scripts/trace_essais.py` (livrable 2)

### D'abord, à la main, pour voir

```python
import matplotlib.pyplot as plt
plt.plot(V, P, "o")
plt.xlabel("Vitesse [noeuds]"); plt.ylabel("Puissance [kW]")
plt.title("Essais de vitesse"); plt.grid(True)
plt.show()
```

### Puis le squelette à compléter

Ouvrez `scripts/trace_essais.py`. Deux blancs à combler :

1. **`k`** — le facteur du modèle $P = k\,V^3$, calé sur vos données (même calcul qu'au
   livrable 1 : moyenne de `P / V**3`).
2. **L'échelle log-log** — remplacez `ax2.plot(...)` par `ax2.loglog(...)` (même
   signature) pour les points *et* le modèle, puis mesurez la pente réelle avec
   `np.polyfit(np.log(V), np.log(P), 1)[0]`.

**C'est ce deuxième blanc qui est le moment du bloc** : en échelle normale, la loi en
cube est une courbe qui monte vite ; en log-log, elle devient une **droite**, et sa pente
mesurée doit tomber près de **3**. Vous devez la voir apparaître vous-même en lançant le
script — personne ne vous la montre avant.

```bash
python3 scripts/trace_essais.py
```

Tant que les blancs ne sont pas remplis, le script s'arrête avec une erreur claire
(`unsupported operand type(s) for *: 'ellipsis' and ...`) — normal, complétez la ligne
indiquée par le message.

---

## 1 h 45 – 2 h 00 · Figure finale (livrable 2, suite)

Une fois le script complet et lancé sans erreur, il produit
`sortie/essais_vitesse.png` (deux panneaux : échelle normale + log-log) et affiche
l'exposant mesuré dans le terminal, suivi d'une ligne `✅` ou `⚠️` : le script compare
lui-même votre exposant à 3 (tolérance ±0,3) — un `⚠️` ne veut pas dire que le script a
un bug, ça veut dire que **votre résultat**, lui, est à revérifier (calcul de `k` ou de
l'échelle log-log).

Exigences avant de rendre :
- **regardez la figure** — ouvrez `sortie/essais_vitesse.png` dans VS Code, ne vous fiez
  pas au seul « ça tourne sans erreur » ;
- copiez-la dans `rendus/figure_bloc3_<nom1>_<nom2>.png` de votre clone du dépôt ;
- ajoutez 2 phrases de commentaire : la puissance croît-elle proportionnellement à la
  vitesse ? à son carré ? à son cube ? que coûte, en puissance, le passage de 11 à
  14 nœuds (le script l'affiche) ?
- **comparez votre exposant mesuré avec un autre binôme.** Il doit être proche du leur
  et de 3, mais pas forcément identique au chiffre près — c'est normal (bruit de mesure
  sur les données), à distinguer d'un écart franc qui, lui, signale une erreur de calcul.

**Pour les binômes en avance** : au lieu de fixer le modèle à $P = k\,V^3$, laissez
l'exposant libre — ajustez $P = k\,V^n$ par régression sur les données en échelle log-log
(`np.polyfit` vous donne déjà $n$ et $\ln k$ d'un coup) et calculez l'écart résiduel entre
modèle et mesures. Est-ce que $n$ tombe plus près de 3 qu'avec le modèle imposé ?

---

## Aide-mémoire

```python
import pandas as pd
df = pd.read_csv("fichier.csv")
df["colonne"].mean()   .min()   .max()   .idxmax()

import numpy as np
np.linspace(a, b, 100)                       # 100 points entre a et b
np.polyfit(np.log(x), np.log(y), 1)[0]       # pente d'une droite log-log

import matplotlib.pyplot as plt
plt.plot(x, y, "o", label="...")             # points
plt.loglog(x, y, "o", label="...")           # points, échelle log-log
plt.xlabel(...); plt.ylabel(...); plt.legend(); plt.grid(True)
plt.savefig("chemin.png", dpi=150, bbox_inches="tight")
```

Lancer : `python3 scripts/analyse_essais.py` puis `python3 scripts/trace_essais.py`
(depuis la racine du dépôt).
