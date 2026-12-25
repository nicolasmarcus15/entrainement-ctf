from pathlib import Path
from Crypto.Util.strxor import strxor

FILES = Path(__file__).parent / "files"

texte_hex = (FILES / "output.txt").read_text().strip()
chiffre = bytes.fromhex(texte_hex)

debut_chiffre = chiffre[:4]
debut_clair = b"FCSC"
debut_cle = strxor(debut_clair, debut_chiffre)

cle = debut_cle * 20
flag = strxor(chiffre, cle[:len(chiffre)])

print(flag.decode())
