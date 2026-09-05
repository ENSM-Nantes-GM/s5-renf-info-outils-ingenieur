#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de référence (bloc 3) — figure puissance / vitesse des essais de vitesse.

    python3 scripts/trace_essais.py

Produit sortie/essais_vitesse.png (échelle normale + log-log) et affiche l'exposant
mesuré de la loi P ~ V^n (attendu : proche de 3).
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

k = float(np.mean(P / V**3))                     # modèle calé sur les données
exposant = float(np.polyfit(np.log(V), np.log(P), 1)[0])
V_lisse = np.linspace(V.min(), V.max(), 100)
P_modele = k * V_lisse**3

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

ax1.plot(V, P, "o", label="essais")
ax1.plot(V_lisse, P_modele, "-", label=f"modèle  $P = {k:.2f}\\,V^3$")
ax1.set_xlabel("Vitesse [nœuds]")
ax1.set_ylabel("Puissance [kW]")
ax1.set_title("Essais de vitesse — échelle normale")
ax1.grid(True, alpha=0.3)
ax1.legend()

ax2.loglog(V, P, "o", label="essais")
ax2.loglog(V_lisse, P_modele, "-", label=f"pente mesurée ≈ {exposant:.2f}")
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
