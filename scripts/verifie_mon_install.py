#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Vérification de l'environnement — Informatique appliquée (S5)

UNE SEULE LIGNE À LANCER, dans le terminal, depuis le dossier du dépôt :

    python3 scripts/verifie_mon_install.py

Le script ne casse jamais : il liste ce qui va et ce qui ne va pas, en clair,
puis affiche un bloc à recopier et à renvoyer à l'enseignant.
Aucune bibliothèque à installer : il n'utilise que Python standard.
"""

import sys
import os
import platform
import shutil
import subprocess

OK, KO, WARN = "[ OK ]", "[ MANQUE ]", "[ NOTE ]"
lignes = []          # (statut, message)
bloc_retour = []     # résumé compact à renvoyer


def dit(statut, message, detail_retour=None):
    lignes.append((statut, message))
    bloc_retour.append(f"{statut} {detail_retour or message}")


# 1. Python -----------------------------------------------------------------
v = sys.version_info
if v >= (3, 10):
    dit(OK, f"Python {v.major}.{v.minor}.{v.micro}", f"Python {v.major}.{v.minor}")
elif v >= (3, 8):
    dit(WARN, f"Python {v.major}.{v.minor} — un peu ancien mais utilisable",
        f"Python {v.major}.{v.minor} (ancien)")
else:
    dit(KO, f"Python {v.major}.{v.minor} — trop ancien, il faut au moins 3.8",
        f"Python {v.major}.{v.minor} TROP ANCIEN")

# 2. Système : Linux / WSL ? ----------------------------------------------
systeme = platform.system()
release = platform.release()
est_wsl = "microsoft" in release.lower() or "wsl" in release.lower()
if systeme == "Linux" and est_wsl:
    dit(OK, "Vous êtes bien dans WSL (Linux sous Windows)", "WSL Linux")
elif systeme == "Linux":
    dit(OK, "Vous êtes sous Linux", "Linux (non-WSL)")
elif systeme == "Darwin":
    dit(WARN, "Vous êtes sous macOS — ça marche aussi pour ce cours", "macOS")
else:
    dit(KO, f"Système '{systeme}' : vous n'êtes pas dans WSL. "
            "Ouvrez le terminal Ubuntu, pas PowerShell.", f"{systeme} (PAS WSL)")

# 3. Distribution Ubuntu (si Linux) --------------------------------------
if systeme == "Linux":
    distro = ""
    try:
        with open("/etc/os-release", encoding="utf-8") as f:
            for l in f:
                if l.startswith("PRETTY_NAME="):
                    distro = l.split("=", 1)[1].strip().strip('"')
    except OSError:
        pass
    if distro:
        dit(OK if "ubuntu" in distro.lower() else WARN, f"Distribution : {distro}", distro)

# 4. Dossier de travail ------------------------------------------------------
cwd = os.getcwd()
if cwd.startswith("/mnt/c") or cwd.startswith("/mnt/"):
    dit(WARN, f"Vous travaillez dans {cwd} (disque Windows). "
              "Préférez un dossier dans /home/<vous>/ : c'est plus rapide et plus fiable.",
        "dossier sur /mnt (Windows)")
elif cwd.startswith(os.path.expanduser("~")):
    dit(OK, f"Dossier de travail : {cwd}", "dossier dans /home OK")
else:
    dit(WARN, f"Dossier de travail : {cwd}", cwd)

# 5. Outils en ligne de commande ------------------------------------------
for outil, requis in [("git", True), ("code", False), ("pip3", False)]:
    chemin = shutil.which(outil)
    if chemin:
        version = ""
        try:
            version = subprocess.run([outil, "--version"], capture_output=True,
                                     text=True, timeout=5).stdout.splitlines()[0]
        except Exception:
            pass
        dit(OK, f"{outil} présent — {version}".rstrip(" —"), f"{outil} OK")
    elif requis:
        dit(KO, f"{outil} absent — installez-le : sudo apt install {outil}", f"{outil} MANQUE")
    else:
        dit(WARN, f"{outil} non trouvé (pas bloquant pour l'instant)", f"{outil} absent")

# 6. Bibliothèques Python du cours ---------------------------------------
import importlib.util  # noqa: E402

for module, paquet_apt in [("numpy", "python3-numpy"),
                           ("matplotlib", "python3-matplotlib"),
                           ("pandas", "python3-pandas")]:
    spec = importlib.util.find_spec(module)
    if spec is None:
        dit(WARN, f"Bibliothèque '{module}' absente — on l'installera au bloc 2 "
                  f"(sudo apt install {paquet_apt})", f"{module} absent")
    else:
        ver = ""
        try:
            ver = getattr(importlib.import_module(module), "__version__", "")
        except Exception:
            pass
        dit(OK, f"Bibliothèque '{module}' présente {ver}".rstrip(), f"{module} {ver}".rstrip())

# 7. Accès au fichier de données du cours --------------------------------
data = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "data", "essais_vitesse.csv")
if os.path.isfile(data):
    n = sum(1 for _ in open(data, encoding="utf-8")) - 1
    dit(OK, f"Fichier de données trouvé ({n} lignes) : data/essais_vitesse.csv", "données OK")
else:
    dit(WARN, "Fichier data/essais_vitesse.csv non trouvé — lancez le script "
              "depuis la racine du dépôt (dossier qui contient docs/ et data/).",
        "données introuvables")

# ------------------------------------------------------------------------
print()
print("=" * 64)
print("  VÉRIFICATION DE L'ENVIRONNEMENT — Informatique appliquée (S5)")
print("=" * 64)
for statut, message in lignes:
    print(f"  {statut:10} {message}")

nb_ko = sum(1 for s, _ in lignes if s == KO)
nb_warn = sum(1 for s, _ in lignes if s == WARN)
print("-" * 64)
if nb_ko == 0 and nb_warn == 0:
    print("  Tout est prêt. Rien à faire avant le premier cours.")
elif nb_ko == 0:
    print(f"  L'essentiel est là ({nb_warn} point(s) 'NOTE' — on s'en occupe en cours).")
else:
    print(f"  {nb_ko} point(s) BLOQUANT(S) — voir docs/00b_CA_NA_PAS_MARCHE.md,")
    print("  et renvoyez le bloc ci-dessous à l'enseignant AVANT le premier cours.")

print()
print("  >>> À COPIER-COLLER ET RENVOYER À L'ENSEIGNANT <<<")
print("  " + "- " * 30)
print(f"  machine   : {platform.system()} / {platform.release()}")
print(f"  python    : {sys.version.split()[0]}   dossier : {os.getcwd()}")
for r in bloc_retour:
    print(f"  {r}")
print("  " + "- " * 30)
