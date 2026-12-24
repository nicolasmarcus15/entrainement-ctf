#!/bin/zsh
# Outils des épreuves, avec Homebrew. Les deux applications (--cask) peuvent demander le mot de passe du Mac.
set -e

brew install wireshark sox binwalk exiftool zbar inspectrum
brew install --cask wireshark-app audacity
