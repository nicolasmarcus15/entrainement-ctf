from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt

FILES = Path(__file__).parent / "files"

freq, son = wavfile.read(FILES / "silent.wav")
son = son[:, 0].astype(float)

t = np.arange(len(son)) / freq
voix = son * np.cos(2 * np.pi * 13500 * t)

filtre = butter(6, 4000, fs=freq, output="sos")
voix = sosfiltfilt(filtre, voix)

voix = voix / abs(voix).max()
wavfile.write(FILES / "voix.wav", freq, (voix * 32767).astype("int16"))
