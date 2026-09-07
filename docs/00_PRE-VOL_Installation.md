# Pré-vol — installer son environnement AVANT le premier cours

> **Public : premières années.** On ne suppose rien : ni ligne de commande, ni Python.
> **À faire en devoir, chez soi, avant le bloc 1.** Comptez 30 à 60 min selon le réseau.
> En cas de blocage : `docs/00b_CA_NA_PAS_MARCHE.md`, et on répare ensemble au bloc 1 —
> au besoin en terminant à la maison juste après, avant le bloc 2 (voir
> `docs/02_BLOC1_Environnement.md`, section Bilan).
>
> **Ce guide sert aussi de référence pendant le bloc 1** (séance d'installation
> scriptée sur machines de l'école, voir `docs/02_BLOC1_Environnement.md` et
> `scripts/installer_poste.ps1`) : ce que vous faites ici à la main, le script du
> bloc 1 l'enchaîne pour vous. Faire le pré-vol avant n'est donc jamais du temps
> perdu — ça avance la séance.

On installe **trois choses**, dans cet ordre :

1. **WSL + Ubuntu** — un Linux qui tourne à l'intérieur de Windows.
2. **VS Code** — l'éditeur de code, côté Windows, connecté à Ubuntu.
3. **Python et 3 bibliothèques** — pour lire des données, calculer, tracer.

> Pas de OpenFOAM : ce n'est pas ce cours-ci. **ParaView** sert en revanche au bloc 4
> (TP de visualisation) — voir `docs/05_BLOC4_ParaView.md` pour son installation, séparée
> de ce pré-vol puisqu'elle n'est nécessaire qu'au dernier bloc.

---

## 0. Ce qu'il vous faut

| | Minimum |
|---|---|
| Windows | 10 (version 2004 / build 19041) ou Windows 11 |
| Mémoire (RAM) | 8 Go conseillés |
| Disque libre | 10 Go |
| Droits | **compte administrateur** de la machine |
| Réseau | une connexion correcte (téléchargements ~2 Go) |

Pour voir votre version de Windows : touche **Windows + R**, tapez `winver`, Entrée.

> **Mac ?** Sautez l'étape 1 (WSL). Installez VS Code, puis Python 3 via
> [python.org](https://www.python.org/downloads/) ou `brew install python`. Le reste est identique.

---

## 1. Installer WSL + Ubuntu (Windows)

1. Bouton **Démarrer** → clic droit → **Terminal (administrateur)**
   (ou cherchez « PowerShell », clic droit → **Exécuter en tant qu'administrateur**).
   Une fenêtre s'ouvre avec le mot **Administrateur** dans le titre.

2. Tapez exactement :
   ```powershell
   wsl --install -d Ubuntu-24.04
   ```
   Entrée. Le téléchargement démarre.

3. **Redémarrez le PC** quand c'est demandé.

4. Au redémarrage, une fenêtre **Ubuntu** s'ouvre toute seule et finit l'installation
   (~2 min). Elle vous demande de créer un compte Linux :
   ```
   Enter new UNIX username:   prenom          ← minuscules, sans espace
   New password:                              ← rien ne s'affiche pendant la frappe, c'est NORMAL
   Retype new password:
   ```
   **Notez ce mot de passe.** Il sera demandé à chaque commande `sudo`.

5. Toujours dans Ubuntu, mettez le système à jour (tapez votre mot de passe Linux) :
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```

> Détail pas à pas avec captures d'écran :
> `~/Work_ENSM/Etudiants/Logiciels&IDE&WSL/WSL_VSCode/Install_VSCode_WSL.md`
> (guide ENSM existant — la partie WSL + VS Code est identique).

---

## 2. Installer VS Code (Windows) et le connecter à Ubuntu

1. Sur **[https://code.visualstudio.com](https://code.visualstudio.com)** → **Download for Windows** → lancez le `.exe`.
   Pendant l'installation, cochez **« Ajouter à PATH »** et les deux **« Ouvrir avec Code »**.

2. Ouvrez VS Code. Dans le panneau **Extensions** (`Ctrl+Shift+X`), cherchez **WSL**
   et installez l'extension **WSL** de *Microsoft* (`ms-vscode-remote.remote-wsl`).

3. Ouvrez Ubuntu (menu Démarrer → Ubuntu) et tapez :
   ```bash
   cd ~
   code .
   ```
   VS Code s'ouvre. En **bas à gauche**, un badge doit afficher **`WSL: Ubuntu-24.04`**.
   Vous éditez alors des fichiers **Linux** depuis Windows. C'est l'objectif.

---

## 3. Récupérer le dépôt du cours

Dans le terminal Ubuntu :

```bash
cd ~
git clone https://github.com/ChrisVhk/Informatique-Appliquee-S5.git
cd Informatique-Appliquee-S5
code .
```
*(l'adresse exacte du dépôt vous sera confirmée par l'enseignant)*

---

## 4. Installer Python et les 3 bibliothèques

Python 3 est déjà là sous Ubuntu. On ajoute **numpy**, **matplotlib**, **pandas** :

```bash
sudo apt install -y python3-numpy python3-matplotlib python3-pandas python3-pip
```

---

## 5. VÉRIFIER — la seule chose à renvoyer

Depuis le dossier du dépôt (`~/Informatique-Appliquee-S5`), lancez **cette ligne** :

```bash
python3 scripts/verifie_mon_install.py
```

Le script affiche un bilan en clair (`[ OK ]` / `[ MANQUE ]` / `[ NOTE ]`) puis un
**bloc encadré**. **Copiez ce bloc et envoyez-le à l'enseignant** (mail ou dépôt de
devoir), avant le premier cours.

- Que des `[ OK ]` → rien d'autre à faire.
- Un `[ MANQUE ]` → voir `docs/00b_CA_NA_PAS_MARCHE.md`, puis renvoyez quand même le bloc.
- Ça ne se lance pas du tout → renvoyez une **photo de l'écran**, on répare au bloc 1.

---

## 6. En binôme : une machine qui marche suffit

Le cours se fait **en binômes**. **Si l'un des deux a un environnement qui fonctionne,
c'est suffisant pour démarrer à deux.** Personne ne reste bloqué :

- Chacun tente l'installation chez soi et **renvoie son bloc de vérification** (même s'il est incomplet).
- Au bloc 1, on répare les installations en retard **pendant que le binôme avance déjà** sur la machine qui marche.
- **Si les 2 h du bloc 1 ne suffisent pas** pour une machine, ce n'est pas bloquant sur le
  moment : elle se termine à la maison avant le bloc 2 (même script, même page de
  dépannage — voir `docs/02_BLOC1_Environnement.md`, section Bilan). L'objectif reste que
  **chaque** étudiant ait un environnement en état **avant le bloc 2**, pas forcément à la
  seconde où le bloc 1 se termine.

> Envoyer le bloc de vérification, même « raté », fait partie du devoir : c'est ce qui
> permet de préparer la réparation à l'avance.
