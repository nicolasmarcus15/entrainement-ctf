# Waterfall

| | |
|---|---|
| Source | FCSC 2021, archivé sur [Hackropole](https://hackropole.fr/fr/challenges/hardware/fcsc2021-hardware-waterfall/) |
| Catégorie | radio · intro |
| Auteur | ElyKar |
| Fichier | `waterfall.iq`, 74 Mo (`python fetch.py 06-waterfall`) |
| Outils | Inspectrum · Python (NumPy, Matplotlib) |

## Énoncé

> L’une des manières d’étudier un signal est de regarder l’évolution des fréquences utilisées au cours du temps. Ceci peut se faire avec un spectrogramme du signal (aussi appelé diagramme en “chute d’eau”). Trouvez le message contenu dans le fichier `waterfall.iq`.
>
> Note : Le logiciel Inspectrum permet d’afficher le spectrogramme d’un signal, il permet également d’analyser des captures basiques.

## Ma méthode

Ce CTF permet de se familiariser avec le logiciel Inspectrum. Le flag est directement écrit dans le spectrogramme. Le script `solve.py` trace la même image avec Matplotlib et l'enregistre dans `out/`, mais l'outil est plus pratique : on peut zoomer et régler le contraste.

## Ce que j'en retiens
