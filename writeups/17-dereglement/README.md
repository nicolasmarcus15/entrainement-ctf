# Dérèglement

| | |
|---|---|
| Source | FCSC 2021, archivé sur [Hackropole](https://hackropole.fr/fr/challenges/forensics/fcsc2021-forensics-dereglement/) |
| Catégorie | forensique · intro |
| Auteur | alx |
| Fichier | `2021-fcsc-reglement_de_participation.docx` (`python fetch.py 17-dereglement`) |

## Énoncé

> Un problème a été rencontré lors de la rédaction du règlement du FCSC et le fichier au format Microsoft Office est corrompu. Vous devez retrouver son contenu pour obtenir le flag.

## Ma méthode

Un fichier `.docx` est en fait une archive zip, et le texte du document est dans `word/document.xml`. J'ai donc décompressé le fichier sans passer par Word, dans le dossier `files/`.