<#
    installer_poste.ps1 — Informatique appliquee S5 (ENSM)
    ---------------------------------------------------------------
    Installation scriptee et idempotente : WSL + Ubuntu-24.04, VS Code
    + extension WSL, Python + numpy/matplotlib/pandas, clone du depot,
    verification finale (scripts/verifie_mon_install.py).

    Usage, dans PowerShell (idealement en administrateur pour la 1ere
    execution — necessaire a `wsl --install`) :

        powershell -ExecutionPolicy Bypass -File installer_poste.ps1

    Le script ne casse rien a relancer plusieurs fois : chaque etape
    verifie d'abord si elle est deja faite avant d'agir.

    Point de rupture connu : apres `wsl --install`, un REDEMARRAGE est
    obligatoire. Le script s'arrete alors avec une consigne claire ;
    relancez EXACTEMENT la meme commande apres le redemarrage.
#>

$ErrorActionPreference = "Stop"
$DISTRO    = "Ubuntu-24.04"
$REPO_URL  = "https://github.com/ENSM-Nantes-GM/s5-renf-info-outils-ingenieur.git"
$REPO_NAME = "Informatique-Appliquee-S5"

function Write-Step($msg) { Write-Host "`n==> $msg" -ForegroundColor Cyan }
function Write-Ok($msg)   { Write-Host "  [OK] $msg" -ForegroundColor Green }
function Write-Warn($msg) { Write-Host "  [ATTENTION] $msg" -ForegroundColor Yellow }

# 1. WSL + Ubuntu-24.04 -------------------------------------------------
Write-Step "WSL + Ubuntu-24.04"
# wsl --list renvoie de l'UTF-16 avec des octets nuls entre les caracteres
# sur certaines consoles : on les retire avant de comparer.
$distros = (wsl --list --quiet 2>$null) -replace "`0", ""
if ($distros -match [regex]::Escape($DISTRO)) {
    Write-Ok "$DISTRO deja installe."
} else {
    Write-Warn "$DISTRO absent -- installation (necessite les droits administrateur)."
    wsl --install -d $DISTRO
    Write-Warn "REDEMARREZ le PC maintenant. Au redemarrage, Ubuntu s'ouvre seul et vous"
    Write-Warn "demande un nom d'utilisateur + mot de passe Linux (etape manuelle, notez-le)."
    Write-Warn "Une fois cette etape faite, relancez CE MEME script."
    exit 0
}

# 2. VS Code --------------------------------------------------------------
Write-Step "VS Code"
if (Get-Command code -ErrorAction SilentlyContinue) {
    Write-Ok "VS Code deja installe."
} elseif (Get-Command winget -ErrorAction SilentlyContinue) {
    Write-Warn "VS Code absent -- installation via winget."
    winget install -e --id Microsoft.VisualStudioCode --accept-source-agreements --accept-package-agreements
} else {
    Write-Warn "VS Code absent et winget indisponible sur cette machine."
    Write-Warn "Installez-le manuellement : https://code.visualstudio.com (cochez 'Ajouter au PATH')"
    Write-Warn "puis relancez ce script."
    exit 1
}

# 3. Extension VS Code WSL -------------------------------------------------
Write-Step "Extension VS Code WSL"
$ext = code --list-extensions 2>$null
if ($ext -match "ms-vscode-remote.remote-wsl") {
    Write-Ok "Extension WSL deja installee."
} else {
    code --install-extension ms-vscode-remote.remote-wsl
}

# 4. Cote Linux : paquets Python + clone du depot + verification finale ---
Write-Step "Environnement Linux (paquets Python, depot, verification)"
# Idempotent par construction : chaque paquet est verifie avant d'etre
# installe -- si tout est deja present, aucun appel sudo n'est fait (donc
# aucun mot de passe redemande a un second passage).
$linuxScript = @"
set -e
PKGS="git python3-numpy python3-matplotlib python3-pandas python3-pip tree"
MISSING=""
for p in `$PKGS; do
  dpkg -s "`$p" >/dev/null 2>&1 || MISSING="`$MISSING `$p"
done
if [ -n "`$MISSING" ]; then
  echo "Paquets manquants :`$MISSING -- installation..."
  sudo apt-get update -qq
  sudo apt-get install -y -qq `$MISSING
else
  echo "Tous les paquets sont deja presents -- rien a reinstaller."
fi

if [ ! -d "`$HOME/$REPO_NAME" ]; then
  git clone $REPO_URL "`$HOME/$REPO_NAME"
else
  echo "Depot deja present dans `$HOME/$REPO_NAME -- pas de re-clonage."
fi

cd "`$HOME/$REPO_NAME"
python3 scripts/verifie_mon_install.py
"@
wsl -d $DISTRO -- bash -c $linuxScript

Write-Step "Termine"
Write-Ok "Relisez le bilan ci-dessus. Un `[ MANQUE `] ? -> docs/00b_CA_NA_PAS_MARCHE.md."
