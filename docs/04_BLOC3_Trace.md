# Bloc 3 — Tracé et post-traitement (2 h)

**Binômes.** Objectif : produire **une figure propre, légendée, exportée** de la relation
puissance–vitesse, et y faire apparaître la loi en cube.

> 🟡 Guide en cours de rédaction — trame ci-dessous, à étoffer.

---

## 0 h 00 – 0 h 40 · Premiers tracés avec matplotlib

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

## 0 h 40 – 1 h 20 · Superposer le modèle en cube

```python
import numpy as np

k = (P / V**3).mean()              # calé sur les données (vu au bloc 2)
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

## 1 h 20 – 2 h 00 · Figure finale (livrable)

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
