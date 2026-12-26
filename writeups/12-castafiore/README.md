# Castafiore

| | |
|---|---|
| Source | FCSC 2024, archivé sur [Hackropole](https://hackropole.fr/fr/challenges/hardware/fcsc2024-hardware-castafiore/) |
| Catégorie | son, radio · ★ |
| Auteur | ElyKar |
| Fichier | `silent.wav` (`python fetch.py 12-castafiore`) |

## Énoncé

> Depuis peu, votre téléphone réagit à des commandes vocales inconnues, mais vous n’entendez rien. À partir d’un enregistrement audio, comprenez pourquoi.
>
> Format du flag : `FCSC{[0-9]+}`

## Ma méthode

Sur le spectrogramme d'Audacity 4, on voit une voix, mais beaucoup trop aiguë (vers 13 500 Hz).

Dans `solve.py`, je la ramène dans les graves en multipliant le son par un cosinus à 13 500 Hz, puis je coupe les aigus. On entend alors une voix qui dicte le flag.
