# Bloc 1 — Environnement (WSL, Ubuntu 24.04, VS Code) (2 h)

**Binômes.** Objectif : à la fin des 2 h, chaque binôme a une machine qui marche et sait
où vivent ses fichiers.

> 🟡 **À rédiger (LOT 2).** Nouveau bloc du découpage du 07/09 : sur machines de l'école
> avec droits administrateur, l'installation devient **scriptée et faite en séance**
> (plutôt qu'un pré-vol à la maison uniquement). Contenu prévu :
> - script d'installation unique et idempotent (WSL/Ubuntu 24.04, VS Code + extension WSL,
>   Python + numpy/matplotlib/pandas), construit à partir de `00_PRE-VOL_Installation.md`
>   et des sources ENSM existantes (`Work_ENSM/Etudiants/Logiciels&IDE&WSL/`) — pas réécrit
>   de zéro ;
> - minutage tenant compte du redémarrage obligatoire après `wsl --install` et du
>   téléchargement (~2 Go) ;
> - `scripts/verifie_mon_install.py` comme porte de sortie de séance ;
> - `docs/00b_CA_NA_PAS_MARCHE.md` conservé comme outil de dépannage de l'enseignant
>   pendant la séance.
