# Bloc 4 — TP ParaView (2 h)

**Binômes.**

> 🟡 **À réécrire entièrement (LOT 5).** Ce fichier date de l'ancien découpage (démo de
> 30 min, non évaluée, en fin de bloc 4). Le nouveau découpage en fait un **TP complet de
> visualisation de données** (ouvrir, regarder, filtrer, exporter — pas d'interprétation
> d'écoulement). La trame ci-dessous est laissée telle quelle jusqu'à la rédaction LOT 5 ;
> elle ne reflète plus l'objectif du bloc.

---

## 0 h 00 – 1 h 30 · Consolidation

- Finition des 3 livrables (blocs 1, 2, 3) : les mettre au propre dans `rendus/` du dépôt du binôme.
- Vérifier que chaque script se relance **depuis zéro** sans erreur (`python3 scripts/...`).
- Mini-quiz de récapitulation (terminal : se déplacer / chercher ; Python : lire un CSV, boucler,
  moyenne/max ; matplotlib : axes, légende, export).
- Entraide entre binômes ; l'enseignant passe valider chaque dépôt.
- **Objectif de sortie** : chaque étudiant sait, seul, ouvrir un terminal, lire un fichier de
  données avec Python, et en tirer une figure exportée.

---

## 1 h 30 – 2 h 00 · Démonstration ParaView (par l'enseignant)

**C'est une démonstration, pas une compétence évaluée.** Sans bagage CFD, manipuler ParaView
se résume à appuyer sur des boutons — ça n'a pas sa place en S5. On montre, on ne fait pas faire.

Cadrage annoncé aux étudiants : *« Voilà le genre d'outil que vous utiliserez en deuxième
cycle, une fois que vous aurez la mécanique des fluides. Aujourd'hui, on regarde. »*

Déroulé (données **préparées d'avance** par l'enseignant — un cas déjà calculé et léger, **pas**
le TD hélice) :
1. Ouvrir un cas, se déplacer dans la vue 3D (rotation, zoom).
2. Colorer un champ (vitesse, pression), montrer l'échelle de couleurs.
3. Une coupe (Slice), une ligne de courant (Stream Tracer).
4. Faire le lien avec ce qu'on a fait aujourd'hui : ici aussi, derrière l'image, il y a des
   **nombres dans des fichiers** — c'est ce qu'on a appris à lire.

> À préparer : le jeu de données de démo + éventuellement un état ParaView `.pvsm` prêt à charger.
