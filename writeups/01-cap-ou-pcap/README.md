# Cap ou Pcap

| | |
|---|---|
| Source | FCSC 2020, archivé sur [Hackropole](https://hackropole.fr/fr/challenges/forensics/fcsc2020-forensics-cap-ou-pcap/) |
| Catégorie | forensique réseau · intro |
| Auteur | alx |
| Fichier | `cap.pcap` (`python fetch.py 01-cap-ou-pcap`) |
| Outils | Wireshark · Python |

## Énoncé

> Voici la capture d’une communication réseau entre deux postes. Un fichier a été échangé et vous devez le retrouver. Le flag est présent dans le contenu du fichier.

## Ma méthode

Je n'avais jamais utilisé Wireshark, j'ai donc d'abord appris à m'en servir (interface, filtrage).

En suivant la première conversation TCP, on voit quelqu'un taper des commandes à distance sur l'autre machine. Il trouve un fichier `flag.zip`, puis lance cette commande :

```bash
xxd -p Documents/flag.zip | tr -d '\n' | ncat 172.20.20.133 20200
```

Le zip est donc envoyé en hexadécimal sur le port 20200. J'ai retrouvé le paquet qui va vers ce port et copié son contenu dans `solve.py`, qui le reconvertit en octets, ouvre le zip et lit `flag.txt`.

## Ce que j'en retiens

L'échange n'est pas chiffré (du TCP brut, sans SSH), donc on peut tout relire avec la capture, y compris le fichier volé.
