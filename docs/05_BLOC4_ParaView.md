# Bloc 4 — TP ParaView (2 h)

**Binômes.** Objectif : ouvrir, regarder, filtrer et exporter un fichier de données 3D.
**Pas d'interprétation d'écoulement, pas de vocabulaire CFD non défini** — on manipule,
on ne conclut pas. Cadrage à annoncer : *« voici ce que vous ferez en deuxième cycle, une
fois que vous aurez la mécanique des fluides — aujourd'hui, on apprivoise l'outil. »*

> **Décisions vérifiées avant d'écrire ce TP** (voir rapport de lot) :
> - **ParaView Windows natif**, plutôt que ParaView dans WSL — évite toute question
>   d'affichage graphique (WSLg) sur des machines d'école possiblement hétérogènes.
>   *Non vérifié en conditions réelles sur machine d'école : à confirmer par l'enseignant
>   avant la séance (voir écart signalé en fin de rapport de lot).*
> - **Jeu de données** : un extrait déjà calculé du TD Poiseuille (PerfNav/FON-S7),
>   converti en un **fichier unique** (`data/tp4_poiseuille.vtu`, 1,6 Mo, 4000 cellules) —
>   pas le TD hélice. Ouverture testée : **< 0,1 s**. Filtrage + export testés et
>   fonctionnels (voir `enseignant/corriges/bloc4_capture*.png`).

---

## Avant la séance — installer ParaView

ParaView n'est pas dans le script du bloc 1 (il n'est utile qu'ici). À faire à l'avance
sur chaque machine :

1. **[https://www.paraview.org/download/](https://www.paraview.org/download/)** →
   choisir **Windows**, version stable la plus récente.
2. Lancer l'installateur `.exe` (~300-400 Mo). Pas de configuration particulière.
3. Vérifier : lancer ParaView, `File > Open`, aucune fenêtre d'erreur au démarrage.

*(Si l'enseignant préfère l'intégrer au script du bloc 1, il suffit d'ajouter le
téléchargement/silent-install ParaView à `scripts/installer_poste.ps1` — non fait ici
pour ne pas alourdir le bloc 1, qui a déjà son propre point dur de minutage.)*

---

## 0 h 00 – 0 h 10 · Consolidation express

Rassemblez dans votre clone du dépôt les 3 livrables des blocs 1–3 (bloc de
vérification, script `analyse_essais.py` complété, figure `essais_vitesse.png`).
On y ajoute la capture ParaView à la fin de ce bloc.

---

## 0 h 10 – 0 h 30 · Ouvrir et regarder

1. Lancez ParaView. `File > Open...` → sélectionnez `data/tp4_poiseuille.vtu` → **Apply**
   (bouton vert dans le panneau Properties).
2. Une forme apparaît : un long rectangle fin. C'est un **canal** vu de dessus — mais
   c'est bien un objet **3D** (il a une petite épaisseur) : faites-le tourner légèrement
   à la souris (clic gauche + glisser) pour vous en convaincre. Zoom (molette), déplacement
   (clic molette ou clic droit + glisser).
3. Dans le panneau **Information** (à côté de Properties), repérez : nombre de points,
   nombre de cellules, et les deux champs disponibles : `U` (vitesse) et `p` (pression).
   *(Ordre de grandeur attendu : ~8000 points, ~4000 cellules — si vos chiffres sont très
   différents, vous n'avez probablement pas ouvert le bon fichier.)*

---

## 0 h 30 – 1 h 00 · Colorer

1. Dans la barre d'outils, le menu déroulant qui affiche **« Solid Color »** → choisissez
   **`U`** → sous-menu **Magnitude**.
2. Cliquez le bouton **« Rescale to Data Range »** (icône avec des flèches, à côté du menu
   de coloration) pour que l'échelle de couleurs corresponde aux valeurs présentes.
3. Affichez la légende (**bouton "Show color legend"**, ou cochez-la dans Properties) :
   quelles sont les valeurs min/max de `U` affichées ?
4. Refaites la même chose avec le champ **`p`** : que remarquez-vous sur la façon dont la
   couleur varie le long du canal (d'un bout à l'autre) ?

---

## 1 h 00 – 1 h 30 · Filtrer — une coupe

1. **Filters > Common > Slice** (ou bouton coupe dans la barre d'outils).
2. Dans Properties, section **Slice Type** : cliquez le bouton rapide **« Z Normal »**
   (fixe l'orientation de la coupe), puis **Apply**.
3. Recolorez la coupe (elle est sélectionnée automatiquement) par `p`, comme au point
   précédent, et **Rescale to Data Range**.
4. Comparez avec la capture de référence de l'enseignant si vous êtes bloqués — le dégradé
   de couleur doit être **net et continu** d'un bout à l'autre du canal, sans zones vides
   ni couleur uniforme. Une coupe qui n'affiche **rien** signifie en général que le plan de
   coupe ne traverse pas les données : revérifiez le bouton « Z Normal » à l'étape 2.

*(Bonus si le temps le permet : `Filters > Common > Threshold` sur `U` Magnitude pour
n'afficher que les zones de vitesse la plus élevée — au centre du canal.)*

---

## 1 h 30 – 1 h 50 · Exporter

1. `File > Save Screenshot...` (ou l'icône appareil photo dans la barre d'outils).
2. Choisissez une résolution raisonnable (1920×1080 suffit), enregistrez dans
   `rendus/capture_bloc4_<nom1>_<nom2>.png` de votre clone du dépôt.
3. Vérifiez l'image obtenue : la coupe colorée doit être visible et lisible, avec sa
   légende de couleur.

---

## 1 h 50 – 2 h 00 · Bilan

**Livrable** (dans votre clone du dépôt) :
- les 3 livrables des blocs 1–3, rassemblés et à jour ;
- la capture ParaView de la coupe colorée par pression.

**Objectif de sortie** : un fichier de données 3D n'est plus un mystère — vous savez
l'ouvrir, changer sa coloration, le couper, et en sortir une image. Ce que ces couleurs
*signifient physiquement* (couche limite, gradient de pression, nombre de Reynolds...)
est le programme d'un cours de mécanique des fluides, pas de celui-ci.
