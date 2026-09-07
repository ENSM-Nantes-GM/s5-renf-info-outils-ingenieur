#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bloc 3 -- squelette a completer : moyenne, extremum, rapport P/V^3.

Ce script n'est PAS fonctionnel tel quel : trois lignes sont marquees
"A COMPLETER". Remplacez chaque "..." par le calcul demande dans le
commentaire au-dessus, puis lancez :

    python3 scripts/analyse_essais.py
"""
import pandas as pd

df = pd.read_csv("data/essais_vitesse.csv")
V = df["vitesse_noeuds"]
P = df["puissance_kW"]

# 1. A COMPLETER : puissance moyenne des essais (indice : .mean())
P_moy = ...
print("puissance moyenne :", round(P_moy, 1), "kW")

# 2. A COMPLETER : index de la vitesse maximale (indice : .idxmax())
i = ...
print("vitesse max :", V[i], "noeuds, soit", P[i], "kW")

# 3. A COMPLETER : le rapport P / V^3 pour chaque ligne
df["P_sur_V3"] = ...
print(df[["vitesse_noeuds", "puissance_kW", "P_sur_V3"]])
print("P/V^3 : min", round(df["P_sur_V3"].min(), 3),
      " max", round(df["P_sur_V3"].max(), 3))
