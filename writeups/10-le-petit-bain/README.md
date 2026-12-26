# Le petit bain

| | |
|---|---|
| Source | [404 CTF 2024](https://github.com/HackademINT/404CTF-2024/tree/main/Cryptanalyse) (HackademINT, Télécom SudParis), licence MIT |
| Catégorie | crypto · facile |
| Auteurs | acmo0 et Little_endi4ane |
| Fichier | `challenge.py` (`python fetch.py 10-le-petit-bain`) |

## Énoncé

> Malheureusement, votre revanche contre votre rival s'est soldée par une défaite. En toute bonne foi, vous le suspectez d'avoir triché. Piqué au vif, vous fouillez son casier et tombez sur un étrange mot. À vous de le déchiffrer.

Le message chiffré est à la fin de `challenge.py`.

## Ma méthode

Chaque lettre passe par six fonctions `a*x + b` à la suite. En développant, on retrouve une seule fonction de la même forme, donc il suffit de trouver un couple `(a, b)` pour chacune des 6 positions d'un bloc.

L'`assert` du code donne les 12 premières lettres du flag, soit deux par position. J'essaie les 4290 couples et je garde celui qui marche pour les deux lettres.

Comme elle est appliquée 6 fois, la permutation remet chaque lettre à sa place.
