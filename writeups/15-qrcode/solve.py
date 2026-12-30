from pathlib import Path

from PIL import Image, ImageDraw

FILES = Path(__file__).parent / "files"

image = Image.open(FILES / "flag.png")
dessin = ImageDraw.Draw(image)

# coin en haut à gauche
x, y = 60, 60
dessin.rectangle((x, y, x + 29, y + 29), fill=0)

# coin en haut à droite ((largeur, longueur) = (450, 450))

x, y = 60, 360
dessin.rectangle((x, y, x + 29, y + 29), fill=0)


#coin en bas à droite 
x, y = 360, 60
dessin.rectangle((x, y, x + 29, y + 29), fill=0)


image.save(FILES / "repare.png")
