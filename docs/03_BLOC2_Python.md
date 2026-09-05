# Bloc 2 — Python, les bases utiles (2 h)

**Binômes.** Objectif : lire le fichier de données, boucler dessus, calculer une moyenne
et un extremum. On écrit un vrai petit script.

---

## 0 h 00 – 0 h 20 · Lancer Python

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

## 0 h 20 – 0 h 50 · Les briques de base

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

## 0 h 50 – 1 h 30 · Lire le fichier de données

### Version « à la main » (pour comprendre)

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

### Version `pandas` (l'outil normal)

```python
import pandas as pd

df = pd.read_csv("data/essais_vitesse.csv")
print(df.head())
print(df["vitesse_noeuds"].tolist())
```

---

## 1 h 30 – 2 h 00 · Calculer (livrable)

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

**Livrable** — à déposer dans `rendus/bloc2_<nom1>_<nom2>.py` + `rendus/bloc2_<nom1>_<nom2>.md`
de votre dépôt de binôme :

1. le script qui affiche **la puissance moyenne** et **la vitesse maximale** (avec sa puissance) ;
2. le tableau de `P / V**3` ;
3. **2–3 phrases** : ce rapport est-il constant ? Qu'est-ce que ça dit sur la relation entre
   `P` et `V` ? (indice : si $P = k\,V^3$ alors $P/V^3 = k$ = constante).

> On trace tout ça proprement au bloc 3.

---

## Aide-mémoire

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

Lancer : `python3 scripts/analyse_essais.py` (depuis la racine du dépôt).
