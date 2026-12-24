#!/bin/zsh
cd "$(dirname "$0")/.."

check() {
    if eval "$2" >/dev/null 2>&1; then echo "ok        $1"; else echo "MANQUANT  $1"; fi
}

check "python du projet (.venv)"   "[ -x .venv/bin/python ]"
check "paquets Python"             ".venv/bin/python -c 'import numpy, scipy, matplotlib, PIL, Crypto, scapy'"
check "tshark (Wireshark en ligne de commande)" "command -v tshark"
check "Wireshark.app"              "[ -d /Applications/Wireshark.app ]"
check "Audacity.app"               "[ -d /Applications/Audacity.app ]"
check "sox"                        "command -v sox"
check "inspectrum"                 "command -v inspectrum"
check "binwalk"                    "command -v binwalk"
check "exiftool"                   "command -v exiftool"
check "zbarimg (lecture de QR codes)" "command -v zbarimg"
check "vim"                        "command -v vim"
check "xxd"                        "command -v xxd"
check "fichiers des épreuves"      "[ -f writeups/06-waterfall/files/waterfall.iq ]"
