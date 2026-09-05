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
