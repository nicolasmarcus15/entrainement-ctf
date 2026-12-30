# FFTea

| | |
|---|---|
| Source | FCSC 2024, archivé sur [Hackropole](https://hackropole.fr/fr/challenges/hardware/fcsc2024-hardware-fftea/) |
| Catégorie | radio · intro |
| Auteur | ElyKar |
| Fichiers | `fftea`, `craft_signal.py` (`python fetch.py 18-fftea`) |

## Énoncé

> La transformée de Fourier permet de représenter un signal temporel dans le domaine fréquentiel : avec cet outil, il est possible de savoir, pour une capture radio, quelles sont les fréquences actives dans la bande de fréquence capturée.
>
> C’est une opération parfaitement réversible : on peut effectuer l’opération inverse sans perte d’information.
>
> Ici, nul besoin de faire une analyse de Fourier: utilisez simplement une transformée de Fourier de taille 64 sur le tableau de données contenu dans le fichier `fftea`, le résultat contient le flag. Le code de génération du fichier est donné.
>
> **Note :** Le format de fichier d’entrée est une suite de nombres complexes sur 64 bits (un nombre flottant sur 32 bits pour la partie réelle et la partie imaginaire). Il est possible de lire le contenu du tableau en Python avec la fonction `fromfile` du paquet `numpy` ainsi: `data = numpy.fromfile("fftea", dtype=numpy.complex64)`.
