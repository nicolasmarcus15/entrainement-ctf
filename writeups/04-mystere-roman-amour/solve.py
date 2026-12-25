from pathlib import Path

import numpy as np
from PIL import Image

FILES = Path(__file__).parent / "files"

image = np.array(Image.open(FILES / "recupere.png"))
bleu = image[:, :, 2]
dernier_bit = bleu & 1

Image.fromarray((dernier_bit * 255).astype("uint8")).show()