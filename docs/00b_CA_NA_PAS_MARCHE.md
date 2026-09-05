# « Ça n'a pas marché »

Trois pannes réelles reviennent tout le temps. Voici comment les reconnaître et quoi faire.
**Dans tous les cas : renvoyez quand même votre bloc de vérification (ou une photo de l'écran),
et venez au bloc 1 — on répare ensemble. En binôme, une machine qui marche suffit pour démarrer.**

---

## Panne 1 — « La virtualisation est désactivée » (BIOS)

**Symptômes** — pendant `wsl --install` ou au premier lancement d'Ubuntu :

```
Erreur : Virtual Machine Platform not enabled
WslRegisterDistribution failed with error: 0x80370102
Please enable the Virtual Machine Platform Windows feature and ensure virtualization
is enabled in the BIOS.
```

**Cause** — la virtualisation matérielle (VT-x / AMD-V / SVM) est désactivée dans le BIOS/UEFI.

**À faire :**

1. D'abord, essayez côté Windows (PowerShell administrateur) :
   ```powershell
   dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
   dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
   ```
   Redémarrez, réessayez `wsl --install -d Ubuntu-24.04`.

2. Si l'erreur persiste, il faut **activer la virtualisation dans le BIOS** :
   - Redémarrer et appuyer sur la touche du BIOS au démarrage (souvent `F2`, `F10`, `Suppr` ou `Échap` — indiquée brièvement à l'écran).
   - Chercher une option nommée **Intel VT-x**, **Intel Virtualization Technology**,
     **AMD-V**, **SVM Mode** ou **Virtualization** (souvent dans *Advanced* ou *CPU Configuration*).
   - La passer sur **Enabled**, **Save & Exit**.
   - Vérifier ensuite dans Windows : **Gestionnaire des tâches → Performance → Processeur**,
     ligne « Virtualisation : **Activé** ».

> Sur un PC de l'école ou géré par une DSI, vous n'aurez peut-être pas accès au BIOS →
> voir Panne 2.

---

## Panne 2 — « Je n'ai pas les droits administrateur »

**Symptômes** — `wsl --install` répond « Cette opération nécessite une élévation » /
« L'accès est refusé », ou vous ne pouvez pas ouvrir de « Terminal (administrateur) ».

**Cause** — compte Windows sans droits d'installation (PC familial verrouillé, PC de l'école).

**À faire :**

- **Chez vous** : connectez-vous avec le compte administrateur de la machine (souvent celui
  des parents / le compte principal), faites l'installation, puis vous pourrez utiliser
  Ubuntu depuis votre compte habituel.
- **PC de l'école / DSI** : signalez-le à l'enseignant **avant le cours**. Deux options :
  - une salle où WSL est déjà installé ;
  - vous travaillez **sur la machine de votre binôme** (le cours est en binôme, c'est prévu).
- **Solution de secours individuelle** sans rien installer : un environnement Python en ligne
  (par ex. un notebook web). À voir avec l'enseignant — ce n'est pas l'idéal pour apprendre le
  terminal, mais ça débloque.

---

## Panne 3 — « Mon Windows est trop ancien »

**Symptômes** — `wsl --install` échoue, ou `winver` affiche une version **antérieure à
Windows 10 2004 (build 19041)**, ou Windows 8 / 7.

**Cause** — WSL 2 exige Windows 10 build 19041 ou plus récent.

**À faire :**

1. **Windows 10 pas à jour** : *Paramètres → Windows Update → Rechercher des mises à jour*,
   installer **toutes** les mises à jour, redémarrer, revérifier `winver`. Souvent ça suffit.
2. **Windows 10 vraiment trop ancien et non montable / Windows 8 ou 7** :
   - travailler sur la machine du **binôme** ;
   - ou, si la machine a assez de disque, installer **Ubuntu en double amorçage** (avec
     l'enseignant) — plus lourd, réservé aux cas sans autre option ;
   - ou environnement Python en ligne en dépannage (voir Panne 2).

---

## Ça se lance mais le script de vérification signale un `[ MANQUE ]`

| Ligne du script | Quoi faire |
|---|---|
| `Python ... TROP ANCIEN` | `sudo apt install python3` puis relancer le terminal |
| `git MANQUE` | `sudo apt install git` |
| `numpy / matplotlib / pandas absent` | `sudo apt install -y python3-numpy python3-matplotlib python3-pandas` |
| `... (PAS WSL)` | Vous êtes dans **PowerShell**. Ouvrez le terminal **Ubuntu** (menu Démarrer → Ubuntu). |
| `dossier sur /mnt (Windows)` | `cd ~` puis refaites `git clone` dans `/home/<vous>/` |
| `données introuvables` | placez-vous à la racine du dépôt : `cd ~/Informatique-Appliquee-S5` |

Après correction, relancez :
```bash
python3 scripts/verifie_mon_install.py
```
et renvoyez le nouveau bloc.
