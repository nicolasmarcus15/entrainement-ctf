# Le Mystère du roman d'amour

| | |
|---|---|
| Source | [404 CTF 2023](https://github.com/HackademINT/404CTF-2023/tree/main/AnalyseForensique) (HackademINT, Télécom SudParis), licence MIT |
| Catégorie | forensique · facile |
| Auteur | mh4ckt3mh4ckt1c4s |
| Fichier | `fichier-etrange.swp` (`python fetch.py 04-mystere-roman-amour`) |
| Outils | file, vim, Aperi'Solve, zbarimg · Python (Pillow) |

## Énoncé

> En train de faire les cent pas dans un couloir du café se trouve Joseph Rouletabille. Il est préoccupé par un mystère des plus intrigants : une de ses amies, qui écrit régulièrement des livres passionnants, a perdu le contenu de son dernier roman !! Elle a voulu ouvrir son oeuvre et son éditeur a crashé... Il semblerait qu'un petit malin a voulu lui faire une blague et a modifié ses fichiers. Elle n'a pu retrouver qu'un seul fichier étrange, que Joseph vous demande de l'aider à l'analyser afin de retrouver son précieux contenu et de comprendre ce qu'il s'est passé.
>
> Vous devez retrouver :
>
> - le PID du processus crashé
> - le chemin complet vers le fichier en question (espaces autorisés) : la forme exacte trouvée dans le challenge et la forme étendue commençant par un / permettent toutes les deux de valider le challenge
> - le nom de l'amie de Rouletabille
> - le nom de la machine
> - le contenu TEXTUEL du brouillon de son livre (si vous avez autre chose que du texte, continuez à chercher : vous devez trouver un contenu texte qui ressemble clairement au début d'un roman). Une fois ce contenu trouvé, il sera clairement indiqué quelle partie utiliser pour soumettre le flag (il s'agira d'une chaîne de caractères en leet)
>
> Le flag est la suite de ces éléments mis bout à bout, et séparés par un tiret du 6 (-), le tout enveloppé par `404CTF{...}`.
>
> Format du flag : `404CTF{PidDuProcessusCrashé-chemin/vers le/fichier-nomUser-nomDeLaMachine-contenuDuFichier}`
