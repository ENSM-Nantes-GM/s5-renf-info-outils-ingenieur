# Bloc 3 — TP Python de post-traitement (2 h)

**Binômes.** Objectif : lire le fichier de données, calculer, tracer une figure propre,
et faire apparaître la loi en cube $P \approx k\,V^3$ — par le calcul et par le graphe.

> 🟡 **Fusion mécanique en attente de rédaction (LOT 4)** : ce fichier assemble pour
> l'instant `03_BLOC2_Python.md` (partie A) et `04_BLOC3_Trace.md` (partie B) tels
> qu'ils existaient, sans réécriture de contenu (LOT 1). Le point dur signalé au LOT 1 —
> bases Python + post-traitement dans 2 h pour un public sans prérequis — reste entier :
> LOT 4 tranche le minutage réel, la fusion des deux exercices « livrable » en un seul,
> et l'arbitrage script-à-trous / page-blanche (décision enseignant, voir programme).

---

## Partie A — Python, les bases utiles

### 0 h 00 – 0 h 20 · Lancer Python

Deux façons :

```bash
python3
```
ouvre l'invite interactive (`>>>`). On tape une ligne, elle s'exécute. `exit()` pour sortir.

Ou bien on écrit un fichier `mon_script.py` et on l'exécute :
```bash
python3 mon_script.py
```

Créez `scripts/essai.py` dans VS Code :
```python
print("Bonjour")
V = 12
print("vitesse :", V, "noeuds")
```
puis `python3 scripts/essai.py`.

---

### 0 h 20 – 0 h 50 · Les briques de base

```python
# nombres et variables
V = 12.0
P = 1996
rapport = P / V**3          # ** = puissance  ->  proche de 1,15
print(rapport)

# listes
vitesses = [8.0, 10.0, 12.0, 14.0]
print(vitesses[0])          # premier élément
print(len(vitesses))        # combien d'éléments

# boucle
for v in vitesses:
    print(v, "noeuds ->", v * 0.514, "m/s")

# test
for v in vitesses:
    if v >= 12.0:
        print(v, "c'est rapide")
```

**Exercice A** — affichez, pour chaque vitesse de la liste `vitesses`, la valeur `v**3`.

---

### 0 h 50 – 1 h 30 · Lire le fichier de données

#### Version « à la main » (pour comprendre)

```python
lignes = open("data/essais_vitesse.csv").read().splitlines()
print(lignes[0])            # l'en-tête : vitesse_noeuds,puissance_kW

V = []
P = []
for ligne in lignes[1:]:            # on saute l'en-tête
    a, b = ligne.split(",")         # coupe sur la virgule
    V.append(float(a))
    P.append(float(b))

print("nombre de points :", len(V))
print("premières vitesses :", V[:3])
```

#### Version `pandas` (l'outil normal)

```python
import pandas as pd

df = pd.read_csv("data/essais_vitesse.csv")
print(df.head())
print(df["vitesse_noeuds"].tolist())
```

---

### 1 h 30 – 2 h 00 · Calculer

Complétez `scripts/analyse_essais.py` :

```python
import pandas as pd

df = pd.read_csv("data/essais_vitesse.csv")
V = df["vitesse_noeuds"]
P = df["puissance_kW"]

# 1. puissance moyenne
P_moy = P.mean()
print("puissance moyenne :", round(P_moy, 1), "kW")

# 2. vitesse maximale de l'essai + la puissance à ce point
i = V.idxmax()
print("vitesse max :", V[i], "noeuds, soit", P[i], "kW")

# 3. le rapport P / V^3 pour chaque ligne : est-il à peu près constant ?
df["P_sur_V3"] = P / V**3
print(df[["vitesse_noeuds", "puissance_kW", "P_sur_V3"]])
print("P/V^3 : min", round(df['P_sur_V3'].min(), 3),
      " max", round(df['P_sur_V3'].max(), 3))
```

1. le script qui affiche **la puissance moyenne** et **la vitesse maximale** (avec sa puissance) ;
2. le tableau de `P / V**3` ;
3. **2–3 phrases** : ce rapport est-il constant ? Qu'est-ce que ça dit sur la relation entre
   `P` et `V` ? (indice : si $P = k\,V^3$ alors $P/V^3 = k$ = constante).

> On trace tout ça proprement dans la partie B, ci-dessous.

#### Aide-mémoire

```python
x = 3.0            variable
x ** 2            puissance
[a, b, c]          liste            len(liste)   longueur
for e in liste:    boucle
if condition:      test

import pandas as pd
df = pd.read_csv("fichier.csv")
df["colonne"]              une colonne
df["colonne"].mean()      moyenne      .min() .max() .idxmax()
df.head()                 aperçu
```

---

## Partie B — Tracé et export de figure

### Premiers tracés avec matplotlib

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/essais_vitesse.csv")
V = df["vitesse_noeuds"]
P = df["puissance_kW"]

plt.plot(V, P, "o")                 # "o" = des points, pas une ligne
plt.xlabel("Vitesse [noeuds]")
plt.ylabel("Puissance [kW]")
plt.title("Essais de vitesse")
plt.grid(True)
plt.show()
```

À voir ensemble : `plot` vs `scatter`, styles (`"o"`, `"-"`, `"o-"`), couleurs, `figure(figsize=...)`.

---

### Superposer le modèle en cube

```python
import numpy as np

k = (P / V**3).mean()              # calé sur les données (vu en partie A)
V_lisse = np.linspace(V.min(), V.max(), 100)
P_modele = k * V_lisse**3

plt.plot(V, P, "o", label="essais")
plt.plot(V_lisse, P_modele, "-", label=f"modèle  P = {k:.2f} · V³")
plt.legend()
```

Puis l'**échelle log-log** : la loi en cube devient une **droite**.
```python
plt.xscale("log"); plt.yscale("log")
```
On peut mesurer la pente : `np.polyfit(np.log(V), np.log(P), 1)[0]` ≈ **3**.

---

### Figure finale (livrable)

Exigences :
- points de mesure **+** courbe modèle ;
- axes **nommés avec unités**, titre, légende, grille ;
- taille raisonnable, export **PNG** lisible :
  ```python
  plt.savefig("rendus/figure_bloc3_<nom1>_<nom2>.png", dpi=150, bbox_inches="tight")
  ```

**Livrable** (`rendus/` du dépôt de binôme) : la figure PNG + 2 phrases de commentaire
(la puissance croît-elle proportionnellement à la vitesse ? à son carré ? à son cube ?
que coûte, en puissance, le passage de 11 à 14 nœuds ?).

Un script de référence complet : [`../scripts/trace_essais.py`](../scripts/trace_essais.py).
