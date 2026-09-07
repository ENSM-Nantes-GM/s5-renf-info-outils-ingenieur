# Bloc 1 — Environnement (WSL, Ubuntu 24.04, VS Code) (2 h)

**Binômes, sur machines de l'école (droits administrateur disponibles).**
Objectif : à la fin des 2 h, chaque binôme a une machine qui marche et sait où vivent
ses fichiers. **Pas de commandes Unix ici** — c'est le bloc 2.

> Ce bloc scripte ce que `00_PRE-VOL_Installation.md` explique pas à pas. Les deux
> coexistent : le pré-vol reste la référence détaillée (et le repli si l'installation
> a déjà été faite à la maison) ; ce bloc en fait le **support de séance**, minuté,
> avec un seul script à lancer.

---

## 0 h 00 – 0 h 05 · Lancer le script

Sur chaque machine du binôme, dans PowerShell :

```powershell
powershell -ExecutionPolicy Bypass -File installer_poste.ps1
```

*(le fichier `scripts/installer_poste.ps1` est fourni sur une clé/un partage réseau
avant la séance — au premier lancement, il n'y a pas encore de dépôt cloné pour aller
le chercher dedans).*

Le script enchaîne, en vérifiant à chaque étape si c'est déjà fait avant d'agir :
1. WSL + Ubuntu-24.04
2. VS Code (+ extension WSL)
3. Python + numpy/matplotlib/pandas (côté Linux)
4. clonage du dépôt du cours
5. `scripts/verifie_mon_install.py` — le bilan final

---

## 0 h 05 – 1 h 00 · Le redémarrage, le point de rupture

**Si WSL n'était pas installé**, le script s'arrête après `wsl --install` et demande un
**redémarrage**. C'est le seul moment de la séance qui n'est pas sous notre contrôle
(durée variable selon la machine). Pendant que les machines redémarrent :

- Windows ↔ Linux : où vivent les fichiers, pourquoi on travaillera dans `/home/`
  plutôt que sur `C:\` (voir `00_PRE-VOL_Installation.md` §1).
- Présentation du fil conducteur du cours (relevé d'essais de vitesse, loi en cube).
- Les binômes dont la machine redémarre plus vite peuvent relancer immédiatement le
  script — **en binôme, une machine qui marche suffit pour repartir**, l'autre machine
  se répare pendant que le binôme avance déjà.

Au retour de redémarrage, **une étape reste manuelle et ne se scripte pas** : le tout
premier lancement d'Ubuntu demande un nom d'utilisateur et un mot de passe Linux
(`00_PRE-VOL_Installation.md` §1.4). Une fois ce compte créé, on relance le **même**
script — il reprend à l'étape suivante.

---

## 1 h 00 – 1 h 45 · Rattrapage et vérification

- On relance `installer_poste.ps1` sur les machines qui ont redémarré : VS Code,
  l'extension WSL, Python et les 3 bibliothèques s'installent (ou se confirment déjà
  présents), le dépôt est cloné, `verifie_mon_install.py` tourne.
- **Porte de sortie de la séance** : tant que `verifie_mon_install.py` affiche un
  `[ MANQUE ]`, on n'a pas fini. `docs/00b_CA_NA_PAS_MARCHE.md` sert ici, en direct,
  pendant que l'enseignant circule.
- Les machines qui ont déjà tout (pré-vol fait à la maison) relancent quand même le
  script une fois : deuxième passage attendu, rien ne doit être réinstallé.

---

## 1 h 45 – 2 h 00 · Bilan

**Livrable** : bloc de vérification (`verifie_mon_install.py`) sans `[ MANQUE ]`, sur
chaque machine du binôme.

**Si un binôme n'y arrive pas dans les 2 h** : il termine l'installation **à la maison**,
en autonomie, en relançant `installer_poste.ps1` (ou en suivant
`00_PRE-VOL_Installation.md` si le script ne s'applique pas hors machine d'école) et
`docs/00b_CA_NA_PAS_MARCHE.md` en cas de blocage. La machine doit être prête **avant le
bloc 2** — sans quoi le binôme perd aussi la séance suivante, qui suppose l'environnement
acquis.

- Ouvrir le dépôt dans VS Code (`code .`) et vérifier le badge `WSL: Ubuntu-24.04` en
  bas à gauche.
- Objectif de sortie : chaque étudiant sait où sont ses fichiers Linux et peut relancer
  seul `python3 scripts/verifie_mon_install.py`.

---

## Notes enseignant sur le minutage

- Téléchargement WSL/Ubuntu (~2 Go) + redémarrage : compter 15 à 25 min pour les
  machines qui partent de zéro. Sur un parc de machines d'école déjà utilisé pour
  d'autres cours, une partie a probablement déjà WSL — le script le détecte et saute
  l'étape (pas de redémarrage, pas d'attente).
- Le script n'installe qu'une fois : relancé une seconde fois, la partie Python/paquets
  ne réappelle `sudo` que si quelque chose manque encore.
