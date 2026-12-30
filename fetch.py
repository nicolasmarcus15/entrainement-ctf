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
    "08-a-l-ancienne": [
        (f"{HACKROPOLE}/challenges/fcsc2022-forensics-a-l-ancienne/public/cap",
         "27117fc9487e8ca1a54f7d6a55f39b3223153451a8df41bb02488c2a99dbf059"),
    ],
    "09-note-de-bas-de-page": [
        (f"{GITHUB_404}/404CTF-2023/main/AnalyseForensique/NoteDeBasDePage/backup.pst",
         "9985d7aabc8e82372a1161bec10b1c1f40550d866fe514fe6d1870e64c684cea"),
    ],
    "10-le-petit-bain": [
        (f"{GITHUB_404}/404CTF-2024/main/Cryptanalyse/le-petit-bain/challenge.py",
         "93202c09881f7283adf2e7e8a2523146b93f839aa15195a8b1907aa7ec78f4ab"),
    ],
    "11-poor-random-1": [
        (f"{GITHUB_404}/404CTF-2024/main/Cryptanalyse/prng1/challenge.zip",
         "305e9b7283d4474334599a197af4e0c06bd61712fbc9f48df80c036d823ac235"),
    ],
    "12-castafiore": [
        (f"{HACKROPOLE}/challenges/fcsc2024-hardware-castafiore/public/silent.wav",
         "3fd5227c166cb5dc9ff748518c17b240d0e4987e255ddc4bfc09263b60388824"),
    ],
    "13-des-ptits-trous": [
        (f"{HACKROPOLE}/challenges/fcsc2023-misc-des-ptits-trous/public/cards.tar.xz",
         "e71512ce8f22a657baad831c2949e8fc4900353360619d0822b2ef5d15c31653"),
    ],
    "15-qrcode": [
        (f"{HACKROPOLE}/challenges/fcsc2022-misc-qrcode/public/flag.png",
         "819c672647ba453b174297957a483b0cfa2d54f1d79a0dd1c3ffa6bec57f559f"),
    ],
    "16-petites-notes": [
        (f"{HACKROPOLE}/challenges/fcsc2019-forensics-petites-notes/public/petites-notes.pcapng",
         "361bd82027f20c130895701c4b0874d087dfa342359b729d19c8cc2098543f9d"),
    ],
    "17-dereglement": [
        (f"{HACKROPOLE}/challenges/fcsc2021-forensics-dereglement/public/2021-fcsc-reglement_de_participation.docx",
         "7538e4b5a4b392e6810e1bd6360dcf000424cf66c6b1dcc8f296751785c1b020"),
    ],
    "18-fftea": [
        (f"{HACKROPOLE}/challenges/fcsc2024-hardware-fftea/public/fftea",
         "8462002efc548f92c9523d2c886cc8b056d1660f74984a4f85353193a82b61d5"),
        (f"{HACKROPOLE}/challenges/fcsc2024-hardware-fftea/public/craft_signal.py",
         "8afb4d7ad4f4d980a01f60b118c55e89744471a2b5d292627baac4806f170281"),
    ],
    "19-la-pin": [
        (f"{HACKROPOLE}/challenges/fcsc2021-crypto-lapin/public/lapin.py",
         "e707023e08c9277c9b8c2780b354a0fd9eb99dfe0851920bb165e700031916b9"),
        (f"{HACKROPOLE}/challenges/fcsc2021-crypto-lapin/public/output.txt",
         "c86cb72fb89811cab60b17ae4dc46c7a1a79c99ea7247ccea4c2026574449306"),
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
