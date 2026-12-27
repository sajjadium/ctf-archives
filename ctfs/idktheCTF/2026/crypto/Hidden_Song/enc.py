import random
import secrets
import numpy as np
from scipy.io import wavfile

SEED = secrets.randbits(256)

sr, data = wavfile.read("original.wav")
pad = (-len(data)) % 4096
data = np.concatenate([np.zeros(4 * 4096, np.float32), data, np.zeros(pad, np.float32)])
frames = data.reshape(-1, 4096)

rng = random.Random(SEED)
out = np.empty_like(frames)

for i, frame in enumerate(frames):
    X = np.fft.rfft(frame)
    k = np.array([(rng.getrandbits(8) - 128) / 128.0 for _ in range(2 * (4096 // 2 - 1))])
    X[1:-1] += 1000 * (k[0::2] + 1j * k[1::2])
    out[i] = np.fft.irfft(X, n=4096)

wavfile.write("enc.wav", sr, out.ravel())

