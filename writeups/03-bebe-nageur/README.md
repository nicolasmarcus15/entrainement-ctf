# Bébé nageur

| | |
|---|---|
| Source | [404 CTF 2024](https://github.com/HackademINT/404CTF-2024/tree/main/Cryptanalyse) (HackademINT, Télécom SudParis), licence MIT |
| Catégorie | crypto · intro |
| Auteurs | acmo0 et Little_endi4ane |
| Fichier | `challenge.py` (`python fetch.py 03-bebe-nageur`) |
| Outils | dCode · Python |

## Énoncé

> Vous ressortez de votre premier cours de natation et quelqu'un vous a laissé un petit mot dans votre casier. Vous suspectez votre rival que vous venez juste de battre à plate couture lors d'une course effrénée dans le bassin des bébés nageurs. Déchiffrez ce message.

Le message chiffré est à la fin de `challenge.py`.

## Ce que j'en retiens

Le problème repose sur le fait que 67 est premier : tout `a` non nul a un inverse modulo 67, donc on peut déchiffrer.

Il n'y a que 4290 couples `(a, b)` possibles. On les essaie tous et on garde le seul message qui commence par `404CTF{`.
