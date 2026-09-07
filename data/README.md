# Données — `essais_vitesse.csv`

Relevé d'**essais de vitesse** d'un navire (chalutier hauturier, ~55 m — données
**pédagogiques**, ni confidentielles ni réelles).

| Colonne | Sens | Unité |
|---|---|---|
| `vitesse_noeuds` | vitesse du navire pendant l'essai | nœud (1 nœud ≈ 0,514 m/s) |
| `puissance_kW` | puissance délivrée à l'arbre d'hélice | kilowatt |

18 points, de 6 à 16 nœuds.

## Ce qu'on en fait dans le cours

On cherche la relation entre la puissance et la vitesse. Pour un navire, la puissance
nécessaire croît **très vite** avec la vitesse : approximativement

$$P \approx k \cdot V^{3}$$

« aller deux fois plus vite coûte environ huit fois plus de puissance ». Le tracé
(bloc 3) et un petit calcul (bloc 2) font apparaître cette **loi en cube**.

> Ce jeu de données ne contient aucune information nominative ni aucun extrait sous droits.

---

## `tp4_poiseuille.vtu` — bloc 4 (TP ParaView)

Un seul fichier de données 3D, **au format VTK/XML** (`.vtu`, ASCII) — pas un dossier de
cas OpenFOAM : ParaView l'ouvre directement, sans qu'aucun logiciel de calcul (OpenFOAM)
ne soit installé.

**Origine** : dernier pas de temps (régime établi) d'un écoulement de Poiseuille plan
(canal 2D, TD1 du cours PerfNav/FON-S7 — cas déjà calculé par l'enseignant, réutilisé ici
tel quel). Champs disponibles :

| Champ | Sens | Unité |
|---|---|---|
| `U` | vitesse du fluide (vecteur) | m/s |
| `p` | pression (cinématique, $p/\rho$) | m²/s² |

Maillage : 4000 cellules, 8282 points — s'ouvre en moins d'une seconde. Aucune
interprétation d'écoulement n'est demandée aux étudiants en bloc 4 : on ouvre, on
colore, on filtre, on exporte une image. Le contenu physique (loi de Poiseuille) relève
du cours PerfNav/FON-S7, pas de ce cours.

> Réutilisation d'un cas déjà produit par l'enseignant pour un autre cours ENSM — pas un
> extrait sous droits tiers.
