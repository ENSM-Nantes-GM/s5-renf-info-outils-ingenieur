# Informatique appliquée — S5 (ENSM Génie Maritime)

Cours de **premières années**, 8 h en **4 blocs de 2 h**, en **binômes**, sur machines de
l'école. Aucun prérequis : ni ligne de commande, ni Python. On apprend à travailler dans un
environnement Linux (WSL), à lire des données avec Python, à en tirer une figure propre, et
à ouvrir un jeu de données 3D dans ParaView — sur un exemple maritime simple : un relevé
d'**essais de vitesse** d'un navire.

## Par où commencer

| Vous êtes… | Lisez |
|---|---|
| étudiant, avant le 1er cours | [`docs/00_PRE-VOL_Installation.md`](docs/00_PRE-VOL_Installation.md) puis lancez `python3 scripts/verifie_mon_install.py` |
| étudiant, ça bloque | [`docs/00b_CA_NA_PAS_MARCHE.md`](docs/00b_CA_NA_PAS_MARCHE.md) |
| enseignant / curieux | [`docs/01_PROGRAMME.md`](docs/01_PROGRAMME.md) |

## Structure

```
Informatique-Appliquee-S5/
├── docs/     — 00 pré-vol · 00b dépannage · 01 programme
│             · 02 bloc 1 (environnement) · 03 bloc 2 (shell & git) · 04 bloc 3 (python/tracé) · 05 bloc 4 (ParaView)
├── scripts/  — installer_poste.ps1 (installation scriptée bloc 1) · verifie_mon_install.py (vérification, une ligne)
├── data/     — essais_vitesse.csv (18 points V/P) + notice · tp4_poiseuille.vtu (bloc 4)
└── Seances/  — sources des supports de séance (voir note ci-dessous)
```

## Supports de séance (PPTX)

`Seances/S<NN>_Slides.md` est la **source** de chaque deck de séance ; `Seances/generer_pptx_S<NN>.py`
le fabrique à la charte ENSM. Les `.pptx` eux-mêmes, ainsi que le noyau `_Setup/` (gabarit, logos —
copie locale synchronisée depuis le dépôt de cours privé) **ne sont jamais committés** : ce sont des
artefacts régénérables et, pour le noyau, de l'identité visuelle ENSM qui n'a pas à être publique.
Régénérer après avoir synchronisé `_Setup/` (enseignant uniquement — voir `_Setup/SYNCHRONISER.md`
une fois synchronisé) :

```bash
python3 Seances/generer_pptx_S01.py
_Setup/verifier_deck.sh Seances/S01.pptx   # rendu à regarder, obligatoire
```

## Fil conducteur

`data/essais_vitesse.csv` : vitesse `V` (nœuds), puissance `P` (kW). On fait apparaître
la **loi en cube** $P \approx k\,V^3$ (aller 2× plus vite ≈ 8× plus de puissance).

## Rien de sensible

Dépôt **public**. Aucune donnée nominative, aucun extrait sous droits. Les données
d'essais sont pédagogiques (navire fictif).
