# Cassette track A

| | |
|---|---|
| Source | 24h@CTF 2022, fichiers conservés par [francesco-scar](https://github.com/francesco-scar/CTF-writeups) |
| Catégorie | stéganographie audio |
| Fichiers | `original.wav`, `secret.wav` (`python fetch.py 05-cassette-track-a`) |
| Outils | Audacity · Python (NumPy, SciPy) |

## Énoncé

On reçoit deux enregistrements : l'original, et une copie qui cache un message secret. Le flag a la forme `FLAG{...}`.

## Ma méthode

La copie est l'original auquel on a ajouté un message, il faut donc soustraire les deux sons. Dans Audacity, j'ai inversé la piste `original`, puis exporté les deux pistes ensemble, ce qui les additionne. La musique s'annule et il reste un son très faible, que j'ai amplifié. Le message ne s'entend pas, il se lit sur le spectrogramme.

## Ce que j'en retiens

