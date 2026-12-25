from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

DOSSIER = Path(__file__).parent

signal = np.fromfile(DOSSIER / "files" / "waterfall.iq", dtype=np.complex64)

plt.figure(figsize=(20, 8))
plt.specgram(signal, NFFT=1024, Fs=1)
plt.xlabel("temps (échantillons)")
plt.ylabel("fréquence")

(DOSSIER / "out").mkdir(exist_ok=True)
plt.savefig(DOSSIER / "out" / "spectrogramme.png")
