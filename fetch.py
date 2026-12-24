"""Télécharge les fichiers des épreuves depuis leur source.

    python fetch.py                  toutes les épreuves
    python fetch.py 06-waterfall     une seule
"""
import hashlib
import sys
import urllib.request
from pathlib import Path

HACKROPOLE = "https://hackropole.fr"
GITHUB_404 = "https://raw.githubusercontent.com/HackademINT"
CASSETTE = "https://francesco-scar.github.io/CTF-writeups/24h@CTF/2022-02-05/Cassette_track_A/resources"

FILES = {
    "01-cap-ou-pcap": [
        (f"{HACKROPOLE}/challenges/fcsc2020-forensics-cap-ou-pcap/public/cap.pcap",
         "20ac157ee412240ee0f944effd41f870d093b005bb7168c0e629a193c8d0febe"),
    ],
    "02-clair-connu": [
        (f"{HACKROPOLE}/challenges/fcsc2021-crypto-clair-connu/public/clair-connu.py",
         "d6b11ab5782a431a757419f0ac29814b3a0f941bc644bf34ca7060fc1f22825e"),
        (f"{HACKROPOLE}/challenges/fcsc2021-crypto-clair-connu/public/output.txt",
         "d767baf363d2bd6dd5091b95e9af0c40d4d4eaf6886ca0cb2ec41460f54c0cfe"),
    ],
    "03-bebe-nageur": [
        (f"{GITHUB_404}/404CTF-2024/main/Cryptanalyse/bebe-nageur/challenge.py",
         "9b9f86b0f87528587e6ed06ec7495be0db06d8ed3259e76a0abafa872a7c47b7"),
    ],
    "04-mystere-roman-amour": [
        (f"{GITHUB_404}/404CTF-2023/main/AnalyseForensique/LeMystereDuRomanDAmour/fichier-etrange.swp",
         "554cdbd3a04fc8f8e4900efb9df84e7b53cc5825aacfdaaa2b5e1deecb7c6e08"),
    ],
    "05-cassette-track-a": [
        (f"{CASSETTE}/original.wav", "d3ebacfa454e61401c2fe21a4c49872a24a063021ac1004bfa5f8532cbf3ac06"),
        (f"{CASSETTE}/secret.wav", "9e71b7fedc3e7737f540699aedc4d89ffd0421fae095cc0afe244f7b5b946a33"),
    ],
    "06-waterfall": [
        (f"{HACKROPOLE}/filer/fcsc2021-hardware-waterfall/public_filer/waterfall.iq",
         "445c04fd72b33915bd694ebdf062c4083108848fa17e4a55c9ec6f3d54baa80d"),
    ],
}


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def fetch(name):
    folder = Path(__file__).parent / "writeups" / name / "files"
    folder.mkdir(parents=True, exist_ok=True)
    for url, expected in FILES[name]:
        path = folder / url.rsplit("/", 1)[1]
        if not path.exists():
            print(f"{name}: {path.name}...")
            request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(request) as response, open(path, "wb") as f:
                while block := response.read(1 << 20):
                    f.write(block)
        if expected and sha256(path) != expected:
            path.unlink()
            sys.exit(f"{path.name}: mauvais hash, fichier supprimé")
    print(f"{name}: ok")


if __name__ == "__main__":
    for name in sys.argv[1:] or FILES:
        fetch(name)
