#!/usr/bin/env python3
"""Measure the finished mp3 files (decoded again): true peak, loudness spread per family, length, onset,
and a STOI-style envelope score as a ROUGH stand-in for 'can the words still be heard' (it is not a listening test)."""
import json, sys
import numpy as np
from scipy import signal
from common import SR, VOICE, MP3, OUT, WORK, load, loudness, onset, db
import effects, voices

def true_peak(x): return db(np.abs(signal.resample_poly(x, 4, 1)).max())

def stoi_like(ref, y):
    fs = 10000
    a, b = (signal.resample_poly(v, 100, 441) for v in (ref, y))
    n = min(len(a), len(b)); a, b = a[:n], b[:n]
    A, B = (np.abs(signal.stft(v, fs, nperseg=256, noverlap=128, nfft=512)[2]) ** 2 for v in (a, b))
    f = np.fft.rfftfreq(512, 1 / fs)
    bands = [(f >= 150 * 2 ** ((k - .5) / 3)) & (f < 150 * 2 ** ((k + .5) / 3)) for k in range(15)]
    X, Y = (np.sqrt(np.array([S[m].sum(0) for m in bands])) for S in (A, B))
    loud = 20 * np.log10(X.sum(0) + 1e-12); keep = loud > loud.max() - 40
    X, Y = X[:, keep], Y[:, keep]
    seg = 30; scores = []
    for i in range(seg, X.shape[1] + 1):
        x, v = X[:, i - seg:i], Y[:, i - seg:i]
        v = v * (np.linalg.norm(x, axis=1) / (np.linalg.norm(v, axis=1) + 1e-12))[:, None]
        v = np.minimum(v, x * (1 + 10 ** (15 / 20)))
        x = x - x.mean(1, keepdims=True); v = v - v.mean(1, keepdims=True)
        scores.append(np.mean(np.sum(x * v, 1) / (np.linalg.norm(x, axis=1) * np.linalg.norm(v, axis=1) + 1e-12)))
    return float(np.mean(scores))

rows, fails = [], []
def add(group, name, x, ref=None, maxlen=None):
    r = dict(group=group, name=name, sec=len(x) / SR, peak=db(np.abs(x).max()), tp=true_peak(x), loud=loudness(x))
    if r['peak'] > -1.0 or r['tp'] > -1.0: fails.append(f'{name} peak {r["peak"]:.2f} / true peak {r["tp"]:.2f}')
    if maxlen and r['sec'] > maxlen: fails.append(f'{name} too long {r["sec"]:.2f}')
    if ref is not None:
        r['ratio'] = len(x) / len(ref); r['onset_ms'] = 1000 * (onset(x) - onset(ref)); r['stoi'] = stoi_like(ref, x)
        if abs(r['ratio'] - 1) > .05: fails.append(f'{name} length ratio {r["ratio"]:.3f}')
        if abs(r['onset_ms']) > 30: fails.append(f'{name} onset {r["onset_ms"]:.0f} ms')
    rows.append(r)

for letter, _, fam in effects.FAMILIES:
    for code, *_ in fam:
        add('effect-' + letter, code, load(MP3 / f'{code}.mp3'), maxlen=None if code.endswith('0') else 1.30)
for name, code, rec, fx in voices.jobs():
    group = 'alien' if name.startswith('alien') else 'unsure' if code.startswith('U-') else 'robot'
    add(group, name, load(MP3 / f'{name}.mp3'), ref=load(VOICE / f'skill-th-{rec}.mp3'))

groups = {}
for r in rows: groups.setdefault('effect' if r['group'].startswith('effect') else 'voice', []).append(r)
for g in sorted({r['group'] for r in rows}):
    rs = [r for r in rows if r['group'] == g]
    spread = max(r['loud'] for r in rs) - min(r['loud'] for r in rs)
    if spread > 2: fails.append(f'{g} loudness spread {spread:.2f} dB')
    print(f'{g:9s} n={len(rs):2d} loudness {min(r["loud"] for r in rs):.2f}..{max(r["loud"] for r in rs):.2f} (spread {spread:.2f}) '
          f'peak max {max(r["peak"] for r in rs):.2f} true-peak max {max(r["tp"] for r in rs):.2f}')
v = [r for r in rows if 'ratio' in r]
print(f'voices: length ratio {min(r["ratio"] for r in v):.3f}..{max(r["ratio"] for r in v):.3f}  '
      f'onset {min(r["onset_ms"] for r in v):+.1f}..{max(r["onset_ms"] for r in v):+.1f} ms')
print('envelope score (1.00 = same as the recording):')
for r in v:
    if not r['name'].endswith('0'): print(f'  {r["name"]:9s} {r["stoi"]:.2f}', end='')
print()
# every take inside a family must differ from the others
for letter, _, fam in effects.FAMILIES:
    xs = [load(MP3 / f'{c}.mp3') for c, *_ in fam]
    n = max(map(len, xs))
    sp = [np.log(np.abs(signal.stft(np.pad(x, (0, n - len(x))), SR, nperseg=2048)[2]) + 1e-4).ravel() for x in xs]
    worst = max(np.corrcoef(sp[i], sp[j])[0, 1] for i in range(1, len(sp)) for j in range(i + 1, len(sp)))
    print(f'family {letter}: highest spectrogram correlation between two new takes {worst:.2f}')
(WORK / 'check.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1))
print('files', len(rows), 'FAILS', fails or 'none')
