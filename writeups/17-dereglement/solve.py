import re
import zipfile
from pathlib import Path

FILES = Path(__file__).parent / "files"

archive = zipfile.ZipFile(FILES / "2021-fcsc-reglement_de_participation.docx")
xml = archive.read("word/document.xml").decode()

morceaux = re.findall(r"<w:t(?: [^>]*)?>(.*?)</w:t>", xml)
texte = "".join(morceaux)

print(re.search(r"FCSC\{.*?\}", texte).group())
