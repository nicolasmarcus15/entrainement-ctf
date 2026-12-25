# Clair connu

| | |
|---|---|
| Source | FCSC 2021, archivé sur [Hackropole](https://hackropole.fr/fr/challenges/crypto/fcsc2021-crypto-clair-connu/) |
| Catégorie | crypto · intro |
| Auteur | Cryptanalyse |
| Fichiers | `clair-connu.py`, `output.txt` (`python fetch.py 02-clair-connu`) |
| Outils | CyberChef · Python |

## Énoncé

> Votre but est de déchiffrer le flag.

## Ce que j'en retiens

Ce CTF est plutôt facile. Il permet de forger son intuition sur le XOR.

La clé fait 80 octets, mais c'est le même bloc de 4 octets répété 20 fois. Il suffit donc de retrouver ces 4 octets.
Le flag commence toujours par `FCSC`. En faisant le XOR de ces 4 caractères avec le début du message chiffré, on obtient la clé, puis tout le message.
Si la clé avait été aléatoire et aussi longue que le message, sans répétition, je n'aurais retrouvé que les premiers octets de la clé, et le reste du flag serait resté indéchiffrable.
