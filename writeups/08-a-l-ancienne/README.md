# À l'ancienne

| | |
|---|---|
| Source | FCSC 2022, archivé sur [Hackropole](https://hackropole.fr/fr/challenges/forensics/fcsc2022-forensics-a-l-ancienne/) |
| Catégorie | forensique réseau · ★ |
| Auteur | alx |
| Fichier | `cap` (`python fetch.py 08-a-l-ancienne`) |

## Énoncé

> Vous devez récupérer et analyser les données échangées dans cette capture.
>
> On préfère prévenir, avant de paniquer, il va falloir se décontracter et décompresser pour faire ça tranquillement.

## Ma méthode

Dans Wireshark, la capture contient presque uniquement des requêtes DNS, avec des noms de domaine très longs et illisibles. Les données sont cachées dans ces noms. Je les ai extraits avec `tshark`, dans le dossier `files/` :

```bash
tshark -r cap -Y 'dns.flags.response == 0' -T fields -e dns.qry.name > noms.txt
```

Chaque nom est coupé par des `-.` : la fin est le nom du fichier envoyé, le reste un morceau de son contenu, en base64. `solve.py` recolle les morceaux, remet les `+` à la place des `*`, décode puis décompresse avec gzip.

On obtient cinq fichiers : `passwd`, trois images et un document Word, qui contient le flag.
