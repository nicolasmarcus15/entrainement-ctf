# QRCode

| | |
|---|---|
| Source | FCSC 2022, archivé sur [Hackropole](https://hackropole.fr/fr/challenges/misc/fcsc2022-misc-qrcode/) |
| Catégorie | divers · intro |
| Auteur | Cryptanalyse |
| Fichier | `flag.png` (`python fetch.py 15-qrcode`) |

## Énoncé

> Nous avons récupéré ce QRcode que nous n’arrivons pas à lire : pouvez-vous nous aider ?

## Ma méthode

En comparant avec un QR code normal, on voit qu'il manque les carrés noirs au centre des trois cadres, en haut à gauche, en haut à droite et en bas à gauche. Le téléphone s'en sert pour repérer le QR code, donc sans eux il ne lit rien.

Il suffit de les redessiner. Un module fait 10 pixels et le carré du centre en fait 3, donc 30 pixels de côté.
