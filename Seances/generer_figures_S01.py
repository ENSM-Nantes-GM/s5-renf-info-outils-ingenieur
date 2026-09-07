#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Génère les deux figures du fil conducteur pour Seances/S01_Slides.md, à la palette
de la charte ENSM (audit charte 07-08/09, LOT 3) : MARINE pour les mesures, CORAIL
pour le modèle, GREY pour les annotations.

Usage (depuis la racine du dépôt) :
    python3 Seances/generer_figures_S01.py
Produit (gitignorés, régénérables — pas de source binaire à committer) :
    Images/FIG-S5-001-loi-cube.png
    Images/FIG-S5-002-log-log.png
"""
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RACINE = Path(__file__).resolve().parent.parent
CSV = RACINE / "data" / "essais_vitesse.csv"
IMG_DIR = RACINE / "Images"
IMG_DIR.mkdir(exist_ok=True)

# --- Charte ENSM (_Setup/generer_gabarit_ENSM_cours.py) ---------------------------
MARINE = "#1A346D"   # mesures -- texte courant, couleur de lecture (11,96:1 sur blanc)
CORAIL = "#EB5600"   # modèle -- accent chaud unique
GREY   = "#595959"   # annotations, texte secondaire
PALE   = "#E8F4F2"   # fond décoratif si besoin


def _luminance_relative(hex_color):
    """Luminance relative WCAG -- sert à vérifier le contraste avant de générer."""
    hex_color = hex_color.lstrip("#")
    r, g, b = (int(hex_color[i:i + 2], 16) / 255 for i in (0, 2, 4))

    def lin(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = lin(r), lin(g), lin(b)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _contraste(hex_a, hex_b):
    la, lb = _luminance_relative(hex_a), _luminance_relative(hex_b)
    la, lb = max(la, lb), min(la, lb)
    return (la + 0.05) / (lb + 0.05)


def verifier_contraste():
    blanc = "#FFFFFF"
    c_marine_corail = _contraste(MARINE, CORAIL)
    c_marine_blanc = _contraste(MARINE, blanc)
    c_corail_blanc = _contraste(CORAIL, blanc)
    print(f"Contraste MARINE/CORAIL (entre les deux séries) : {c_marine_corail:.2f}:1")
    print(f"Contraste MARINE/blanc (mesures sur fond)        : {c_marine_blanc:.2f}:1")
    print(f"Contraste CORAIL/blanc (modèle sur fond)         : {c_corail_blanc:.2f}:1")
    # Seuil retenu : >= 3:1 pour deux séries d'un graphique (WCAG "non-text contrast"),
    # pas le 4.5:1 du texte courant -- un trait de courbe n'est pas du texte à lire.
    assert c_marine_corail >= 3.0, "MARINE et CORAIL trop proches visuellement"
    assert c_marine_blanc >= 3.0 and c_corail_blanc >= 3.0, "une série se distingue mal du fond blanc"
    print("OK -- contrastes suffisants pour distinguer les deux séries et le fond.")


def main():
    verifier_contraste()

    df = pd.read_csv(CSV)
    V = df["vitesse_noeuds"].to_numpy()
    P = df["puissance_kW"].to_numpy()

    k = float(np.mean(P / V**3))
    exposant = float(np.polyfit(np.log(V), np.log(P), 1)[0])
    V_lisse = np.linspace(V.min(), V.max(), 100)
    P_modele = k * V_lisse**3

    # Facteur mesuré (pas théorique) entre les deux points réels 8,0 et 16,0 nœuds --
    # présents dans le jeu de données, vérifiable par quiconque relit le CSV.
    p8 = float(df.loc[df["vitesse_noeuds"] == 8.0, "puissance_kW"].iloc[0])
    p16 = float(df.loc[df["vitesse_noeuds"] == 16.0, "puissance_kW"].iloc[0])
    facteur = p16 / p8

    # Ratio du placeholder PICTURE de la disposition "Figure" du gabarit ENSM
    # (11.93 x 4.45 in, lu dans TEMPLATE_ENSM_cours.pptx) -- python-pptx REMPLIT le
    # placeholder (crop-to-fill, pas de letterbox) : une figure au mauvais ratio se
    # fait rogner en haut/bas (constaté en LOT 3, contrôle visuel post-génération).
    # Titre matplotlib omis : la diapo porte déjà son propre titre (placeholder Title).
    FIGSIZE = (11.93, 4.45)

    # --- Figure 1 : loi en cube, échelle normale, annotée --------------------------
    fig, ax = plt.subplots(figsize=FIGSIZE)
    ax.plot(V, P, "o", color=MARINE, label="essais", markersize=7, zorder=3)
    ax.plot(V_lisse, P_modele, "-", color=CORAIL, linewidth=2.5,
            label=f"modèle  P = {k:.2f} · V³", zorder=2)
    ax.annotate(
        f"8,0 → 16,0 nœuds : ×{facteur:.2f} en puissance",
        xy=(16.0, p16), xytext=(9.0, p16 * 0.80),
        color=GREY, fontsize=12,
        arrowprops=dict(arrowstyle="->", color=GREY, lw=1.2),
    )
    ax.set_xlabel("Vitesse [nœuds]", color=MARINE, fontsize=12)
    ax.set_ylabel("Puissance [kW]", color=MARINE, fontsize=12)
    ax.tick_params(colors=GREY, labelsize=11)
    ax.grid(True, alpha=0.25, color=GREY)
    ax.legend(labelcolor=MARINE, fontsize=12, loc="upper left")
    for spine in ax.spines.values():
        spine.set_color(GREY)
    fig.tight_layout()
    out1 = IMG_DIR / "FIG-S5-001-loi-cube.png"
    fig.savefig(out1, dpi=150, facecolor="white")
    plt.close(fig)

    # --- Figure 2 : log-log, pente mesurée ------------------------------------------
    fig, ax = plt.subplots(figsize=FIGSIZE)
    ax.loglog(V, P, "o", color=MARINE, label="essais", markersize=7, zorder=3)
    ax.loglog(V_lisse, P_modele, "-", color=CORAIL, linewidth=2.5,
              label=f"pente mesurée ≈ {exposant:.2f}", zorder=2)
    ax.set_xlabel("Vitesse [nœuds] (échelle log)", color=MARINE, fontsize=12)
    ax.set_ylabel("Puissance [kW] (échelle log)", color=MARINE, fontsize=12)
    ax.tick_params(colors=GREY, which="both", labelsize=11)
    ax.grid(True, which="both", alpha=0.25, color=GREY)
    ax.legend(labelcolor=MARINE, fontsize=12, loc="upper left")
    for spine in ax.spines.values():
        spine.set_color(GREY)
    fig.tight_layout()
    out2 = IMG_DIR / "FIG-S5-002-log-log.png"
    fig.savefig(out2, dpi=150, facecolor="white")
    plt.close(fig)

    print(f"k = {k:.3f}  exposant mesuré = {exposant:.3f}  facteur 8->16 nds = x{facteur:.2f}")
    print(f"écrit : {out1}")
    print(f"écrit : {out2}")


if __name__ == "__main__":
    main()
