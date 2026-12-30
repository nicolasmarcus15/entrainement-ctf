# Épreuves de CTF · CTF challenges

J'ai participé le 5 décembre 2026 à TRACS, un hackathon coorganisé par ViaRézo, l'association réseau de CentraleSupélec, et la DGSE. La compétition accueillait près de 500 participants et était composée de problèmes informatiques, mais aussi d'épreuves physiques, pas sur un ordinateur. Les problèmes informatiques de type capture the flag (CTF) ont attiré ma curiosité, et c'est la motivation de ce dépôt GitHub.

Dans un CTF, on reçoit un fichier (une capture réseau, un message chiffré, un son, un signal radio) et il faut y retrouver un texte caché, le flag. Je souhaite apprendre à résoudre ce genre de problèmes et à me servir des outils qui vont avec, comme Wireshark ou Audacity. Quand c'est possible, je veux aussi refaire la solution en Python, pour comprendre ce que fait l'outil.

Le règlement de TRACS interdit de publier ses épreuves. J'ai donc choisi des épreuves publiques d'autres compétitions, dans des domaines variés : réseau, cryptographie, fichiers, son, radio et recherche en sources ouvertes (OSINT).

## Les épreuves

| # | Épreuve | Source | Catégorie | Outil | Script |
|---|---|---|---|---|---|
| 1 | [Cap ou Pcap](writeups/01-cap-ou-pcap) | FCSC 2020 | forensique réseau | Wireshark | Scapy |
| 2 | [Clair connu](writeups/02-clair-connu) | FCSC 2021 | crypto | CyberChef | Python |
| 3 | [Bébé nageur](writeups/03-bebe-nageur) | 404 CTF 2024 | crypto | dCode | Python |
| 4 | [Le Mystère du roman d'amour](writeups/04-mystere-roman-amour) | 404 CTF 2023 | forensique | vim, Aperi'Solve | Pillow |
| 5 | [Cassette track A](writeups/05-cassette-track-a) | 24h@CTF 2022 | stéganographie audio | Audacity | NumPy |
| 6 | [Waterfall](writeups/06-waterfall) | FCSC 2021 | radio | Inspectrum | NumPy, Matplotlib |
| + | [OSINT Exercise #001](writeups/07-gralhix-001) | Gralhix | OSINT | Google Maps, Street View | |
| 8 | [À l'ancienne](writeups/08-a-l-ancienne) | FCSC 2022 | forensique réseau | Wireshark | Python |
| 9 | [Note de bas de page](writeups/09-note-de-bas-de-page) | 404 CTF 2023 | forensique | | |
| 10 | [Le petit bain](writeups/10-le-petit-bain) | 404 CTF 2024 | crypto | | Python |
| 11 | [Poor Random Number Generator 1/2](writeups/11-poor-random-1) | 404 CTF 2024 | crypto | | |
| 12 | [Castafiore](writeups/12-castafiore) | FCSC 2024 | son, radio | Audacity | Python |
| 13 | [Des p'tits trous](writeups/13-des-ptits-trous) | FCSC 2023 | divers | | |
| + | [OSINT Exercise #029](writeups/14-gralhix-029) | Gralhix | OSINT | Google | |
| 15 | [QRCode](writeups/15-qrcode) | FCSC 2022 | divers | | |
| 16 | [Petites Notes](writeups/16-petites-notes) | FCSC 2019 | forensique réseau | | |
| 17 | [Dérèglement](writeups/17-dereglement) | FCSC 2021 | forensique | | |
| 18 | [FFTea](writeups/18-fftea) | FCSC 2024 | radio | | |
| 19 | [La PIN](writeups/19-la-pin) | FCSC 2021 | crypto | | |
| 20 | [SMIC (2)](writeups/20-smic-2) | FCSC 2020 | crypto | | |

Chaque dossier contient l'énoncé. Les fichiers des épreuves ne sont pas copiés ici : `fetch.py` les télécharge depuis leur source et vérifie leur empreinte.

## Lancer

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python fetch.py
```

Les outils graphiques s'installent avec `setup/install_tools.sh` (Homebrew), et `setup/check_tools.sh` dit ce qui manque.

## Crédits

- FCSC : épreuves de l'ANSSI, archivées sur [Hackropole](https://hackropole.fr), licence Etalab 2.0.
- 404 CTF : épreuves de [HackademINT](https://github.com/HackademINT) (Télécom SudParis), licence MIT.
- 24h@CTF 2022 : fichiers de Cassette track A conservés par [francesco-scar](https://github.com/francesco-scar/CTF-writeups).
- Gralhix : exercices OSINT de [Sofia Santos](https://gralhix.com).
