#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bloc 3 -- squelette a completer : figure puissance / vitesse des essais.

Ce script n'est PAS fonctionnel tel quel : les lignes marquees "A COMPLETER"
manquent. Une fois complete :

    python3 scripts/trace_essais.py

doit produire sortie/essais_vitesse.png (echelle normale + log-log) et
afficher l'exposant mesure de la loi P ~ V^n (attendu : proche de 3).
"""
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # pas d'écran nécessaire
import matplotlib.pyplot as plt

RACINE = Path(__file__).resolve().parent.parent
CSV = RACINE / "data" / "essais_vitesse.csv"
SORTIE = RACINE / "sortie"
SORTIE.mkdir(exist_ok=True)

df = pd.read_csv(CSV)
V = df["vitesse_noeuds"].to_numpy()
P = df["puissance_kW"].to_numpy()

# --- Étape 1 : caler le modèle P = k*V^3 sur les données -------------------
# A COMPLETER : k, moyenne de P / V**3 (vu au bloc 3, partie calcul)
k = ...
V_lisse = np.linspace(V.min(), V.max(), 100)
P_modele = k * V_lisse**3

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

# --- Premier tracé : points de mesure + modèle, échelle normale -----------
ax1.plot(V, P, "o", label="essais")
ax1.plot(V_lisse, P_modele, "-", label=f"modèle  $P = {k:.2f}\\,V^3$")
ax1.set_xlabel("Vitesse [nœuds]")
ax1.set_ylabel("Puissance [kW]")
ax1.set_title("Essais de vitesse — échelle normale")
ax1.grid(True, alpha=0.3)
ax1.legend()

# --- Étape 2 : échelle log-log -- la loi en cube doit devenir une droite --
# A COMPLETER : tracez V,P et V_lisse,P_modele sur ax2 en échelle log-log
# (indice : ax2.loglog(...) remplace ax2.plot(...), même signature)
...

# A COMPLETER : mesurez la pente réelle de la droite log-log avec
# np.polyfit(np.log(V), np.log(P), 1) -- le premier élément renvoyé est la
# pente. Comparez-la à 3.
exposant = ...

ax2.set_xlabel("Vitesse [nœuds]  (échelle log)")
ax2.set_ylabel("Puissance [kW]  (échelle log)")
ax2.set_title("Échelle log-log — la loi en cube devient une droite")
ax2.grid(True, which="both", alpha=0.3)
ax2.legend()

fig.suptitle("Puissance nécessaire vs vitesse — loi en cube $P \\propto V^3$")
fig.tight_layout()
out = SORTIE / "essais_vitesse.png"
fig.savefig(out, dpi=150, bbox_inches="tight")

print(f"k (P/V^3 moyen)      : {k:.3f}")
print(f"exposant mesuré      : {exposant:.3f}  (attendu ~ 3)")
print(f"coût 11 -> 14 nœuds  : x{(14/11)**3:.2f} en puissance (modèle cube)")
print(f"figure               : {out}")

if abs(exposant - 3) < 0.3:
    print("✅ exposant cohérent avec une loi en cube")
else:
    print("⚠️  exposant loin de 3 -- relisez le calcul de k et de l'échelle log-log")
