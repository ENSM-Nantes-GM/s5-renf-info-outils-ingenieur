# Crédits images

**Règle** : toute image committée dans ce dépôt a une ligne ici — source et licence — y
compris les captures d'écran maison (« capture d'écran, [nom], [date] »). Aucune image
sans ligne de crédit correspondante. Ce dépôt est **public** : une image sans licence
claire ne se commite pas, on demande d'abord.

## Politique retenue (LOT 11, vérifiée avant tout usage)

| Outil | Statut vérifié | Usage dans ce dépôt |
|---|---|---|
| **Git** | Licence libre confirmée le 07/09/2026 : **CC BY 3.0**, auteur **Jason Long** (page vérifiée : https://git-scm.com/community/logos, formats PNG/EPS/SVG, ex. `Git-Logo-2Color.svg`, `Git-Icon-Black.svg`). Utilisable avec attribution simple. | Pas encore utilisé — candidat pour le module git du bloc 2 si une illustration s'avère utile. |
| **Ubuntu** | **Marque déposée** (Canonical) — pas une licence libre (https://design.ubuntu.com/brand/ubuntu-logo). Usage référentiel toléré en pratique mais risqué pour un dépôt public sans vérification au cas par cas. | **Non utilisé.** Préférer une vraie capture d'écran du terminal WSL/VS Code (voir ci-dessous). |
| **ParaView / Kitware** | **Marque déposée**, autorisation explicitement demandée avant usage (https://www.kitware.com/press-kit). | **Non utilisé.** Préférer une capture d'écran de l'interface pendant le TP bloc 4. |
| **WSL (Microsoft)** | Pas de kit de marque libre identifié, icône propriétaire. | **Non utilisé.** |

**Décision retenue** : pour Ubuntu/ParaView/WSL, utiliser de **vraies captures d'écran**
prises par l'enseignant (terminal WSL, VS Code ouvert sur le dépôt, interface ParaView
pendant le TP) plutôt que les logos officiels — zéro question de marque, et les étudiants
voient exactement ce qu'ils auront à l'écran. Le logo Git reste la seule exception
possible (licence libre confirmée), à utiliser seulement si une illustration apporte
quelque chose au module git du bloc 2 — pas systématique.

## Images actuellement dans le dépôt public

*(aucune à ce jour — LOT 11 prépare le mécanisme de crédit avant le premier usage réel,
conformément à la consigne « à vérifier avant usage »)*

Quand une image est ajoutée (ex. capture ParaView prise en séance pour illustrer
`docs/05_BLOC4_ParaView.md`), ajouter une ligne ici avant de committer, au format :

| Fichier | Source | Licence / crédit |
|---|---|---|
| `chemin/vers/image.png` | capture d'écran, [nom enseignant], [date] *(ou : URL source si logo/image externe)* | libre (production propre) *(ou : CC BY 3.0, auteur X)* |
