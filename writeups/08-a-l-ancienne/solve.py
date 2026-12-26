import base64
import gzip
from pathlib import Path

FILES = Path(__file__).parent / "files"

noms = (FILES / "noms.txt").read_text().split()

fichiers = {}

for nom in noms:
    morceaux = nom.split("-.")
    fin = base64.b64decode(morceaux[-1]).decode()
    donnees = "".join(morceaux[:-1])
    fichiers[fin] = fichiers.get(fin, "") + donnees

for nom, texte in fichiers.items():
    texte = texte.replace("*", "+")
    compresse = base64.b64decode(texte)
    resultat = gzip.decompress(compresse)
    (FILES / nom).write_bytes(resultat)
