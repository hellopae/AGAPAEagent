"""SFX1 shared helpers: paths, load/save, loudness (BS.1770 K-weighting), peak limiter, onset.
Audio is only ever written under Output/Review (git-excluded) or a scratch folder - never next to these scripts."""
import os, subprocess
from pathlib import Path
import numpy as np
from scipy import signal, ndimage

SR = 44100
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]                                   # AGAPAE Agent repo
OUT = ROOT / 'Output/Review/2026-12-25-sfx-robot'
MP3 = OUT / 'mp3'
GAME = Path(os.environ.get('AVEGEE_GAME', Path.home() / 'agapae-work/.toby-worktrees/px3'))   # read only
WORK = Path(os.environ.get('SFX1_WORK', '/tmp/sfx1-work'))   # downloads + renders of the current game sounds
VOICE = GAME / 'audio/voice'

def load(path, sr=SR):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64).copy()

def save_mp3(path, x):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
                    '-c:a', 'libmp3lame', '-b:a', '192k', str(path)],
                   input=np.asarray(x, np.float32).tobytes(), check=True)

def db(v):
    return 20 * np.log10(max(float(v), 1e-12))

def _biquad(kind, f0, q, gain_db=0.0):
    w = 2 * np.pi * f0 / SR; c, s = np.cos(w), np.sin(w); al = s / (2 * q); A = 10 ** (gain_db / 40)
    if kind == 'hs':
        r = 2 * np.sqrt(A) * al
        b = [A*((A+1)+(A-1)*c+r), -2*A*((A-1)+(A+1)*c), A*((A+1)+(A-1)*c-r)]
        a = [(A+1)-(A-1)*c+r, 2*((A-1)-(A+1)*c), (A+1)-(A-1)*c-r]
    else:
        b = [(1+c)/2, -(1+c), (1+c)/2]; a = [1+al, -2*c, 1-al]
    return np.array(b) / a[0], np.array(a) / a[0]

def loudness(x):
    """Momentary loudness: the loudest 400 ms window, K-weighted, in LUFS. Short sounds are padded with silence."""
    y = signal.lfilter(*_biquad('hs', 1681.97, 0.7072, 4.0), x)
    y = signal.lfilter(*_biquad('hp', 38.14, 0.5003), y)
    n = int(.4 * SR)
    c = np.concatenate([[0], np.cumsum(np.concatenate([np.zeros(n), y, np.zeros(n)]) ** 2)])
    return -0.691 + 10 * np.log10(max(((c[n:] - c[:-n]).max()) / n, 1e-12))

def limit(x, ceil_db):
    """Look-ahead peak limiter (offline): the smoothed gain is never above the gain each sample needs."""
    ceil = 10 ** (ceil_db / 20)
    need = np.minimum(1.0, ceil / np.maximum(np.abs(x), 1e-12))
    w = int(.004 * SR) | 1
    g = ndimage.uniform_filter1d(ndimage.minimum_filter1d(need, w), w)
    return x * np.minimum(g, need)

def normalize(x, target, ceil_db=-2.6):
    gain = 10 ** ((target - loudness(x)) / 20)
    for _ in range(8):
        y = limit(x * gain, ceil_db)
        miss = target - loudness(y)
        if abs(miss) < .15:
            break
        gain *= 10 ** (min(miss, 6) / 20)
    return y

def onset(x, floor_db=-30):
    """First moment (s) the 5 ms RMS rises above (its own maximum + floor_db)."""
    n, hop = int(.005 * SR), int(.001 * SR)
    c = np.concatenate([[0], np.cumsum(x ** 2)])
    e = np.sqrt((c[n::hop] - c[:-n:hop]) / n)
    return float(np.argmax(e > e.max() * 10 ** (floor_db / 20))) * hop / SR

def fade(x, fin=.002, fout=.02):
    y = x.copy(); a, b = max(1, int(fin * SR)), max(1, int(fout * SR))
    y[:a] *= np.linspace(0, 1, a); y[-b:] *= np.linspace(1, 0, b)
    return y
