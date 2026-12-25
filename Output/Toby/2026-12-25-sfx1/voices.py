#!/usr/bin/env python3
"""Robot / alien versions of the owner's recorded move names (audio/voice/skill-<lang>-*.mp3, read only).
Everything runs locally with numpy/scipy. The pitch of the voice is followed (Thai tones carry meaning).
usage: voices.py [th|en]"""
import sys
import numpy as np
from scipy import signal, ndimage
from common import SR, VOICE, MP3, load, save_mp3, normalize, onset, fade, loudness, db

TARGET = -18.0
N, HOP = 1024, 256

# ---- building blocks (all keep the length of the input) -----------------------
def filt(x, kind, f, order=2): return signal.sosfilt(signal.butter(order, f, kind, fs=SR, output='sos'), x)

def wsola(x, factor, win=1024, seek=384):
    """time-stretch by `factor` without changing pitch."""
    hop_out = win // 2; hop_in = hop_out / factor
    w = np.hanning(win + 1)[:-1]
    pad = np.concatenate([x, np.zeros(win * 3 + seek * 2)])
    out = np.zeros(int(len(x) * factor) + win * 2); norm = np.zeros_like(out)
    prev = 0
    for k in range(int(len(x) * factor / hop_out) + 1):
        pos = int(k * hop_in)
        if k:
            want = pad[prev + hop_out: prev + hop_out + win]
            lo = max(0, pos - seek)
            area = pad[lo: pos + seek + win]
            pos = lo + int(np.argmax(signal.fftconvolve(area, want[::-1], 'valid')))
        out[k * hop_out: k * hop_out + win] += pad[pos: pos + win] * w
        norm[k * hop_out: k * hop_out + win] += w
        prev = pos
    return (out / np.maximum(norm, .5))[:int(round(len(x) * factor))]

def pitch(x, semitones):
    if not semitones: return x.copy()
    r = 2 ** (semitones / 12)
    y = signal.resample(wsola(x, r), len(x))
    return y

def f0_track(x, fmin=75, fmax=480):
    frames = len(x) // HOP + 1
    pad = np.concatenate([np.zeros(N), x, np.zeros(N * 2)])
    f0, voiced = np.zeros(frames), np.zeros(frames, bool)
    lo, hi = int(SR / fmax), int(SR / fmin)
    for i in range(frames):
        s = pad[N + i * HOP - N: N + i * HOP + N]
        s = s - s.mean()
        S = np.fft.rfft(s, 8192); ac = np.fft.irfft(np.abs(S) ** 2)[:hi + 1]
        if ac[0] < 1e-6: continue
        ac = ac / ac[0] / (1 - np.arange(hi + 1) / len(s))
        k = lo + int(np.argmax(ac[lo:hi]))
        best = ac[k]
        for j in range(lo + 1, k):                      # prefer the shortest good period (no octave drop)
            if ac[j] > .85 * best and ac[j] >= ac[j - 1] and ac[j] >= ac[j + 1]:
                k = j; break
        f0[i], voiced[i] = SR / k, ac[k] > .45
    idx = np.arange(frames)
    if voiced.any():
        f0 = ndimage.median_filter(np.interp(idx, idx[voiced], f0[voiced]), 5)
    else:
        f0[:] = 150
    return f0, voiced

def smooth_env(mag, keep=55):
    cep = np.fft.irfft(np.log(mag + 1e-7), axis=0)
    cep[keep:-keep] = 0
    return np.exp(np.fft.rfft(cep, axis=0).real)

def vocoder(x, ratio=1.0, shape='saw', step=0, noise_only=False, extra=()):
    """channel vocoder: the words (spectral envelope) of x on a synthetic carrier that follows x's pitch.
    step > 0 snaps the pitch to that many semitones (the machine-like 'stair' sound)."""
    f0, voiced = f0_track(x)
    if step:
        f0 = 110 * 2 ** (np.round(12 * np.log2(f0 / 110) / step) * step / 12)
    t = np.arange(len(x)); at = np.arange(len(f0)) * HOP
    f = np.interp(t, at, f0) * ratio
    v = ndimage.uniform_filter1d(np.interp(t, at, voiced.astype(float)), int(.012 * SR))
    rng = np.random.default_rng(3)
    nz = rng.uniform(-1, 1, len(x))
    car = np.zeros(len(x))
    for mult in (1.0,) + tuple(extra):
        ph = 2 * np.pi * np.cumsum(f * mult) / SR
        car += signal.sawtooth(ph) if shape == 'saw' else signal.square(ph, duty=.28)
    car = nz if noise_only else car * v + nz * (1 - v) * .8
    _, _, X = signal.stft(x, SR, nperseg=N, noverlap=N - HOP)
    _, _, C = signal.stft(car, SR, nperseg=N, noverlap=N - HOP)
    Y = C / np.maximum(smooth_env(np.abs(C), 30), 1e-6) * smooth_env(np.abs(X))
    y = signal.istft(Y, SR, nperseg=N, noverlap=N - HOP)[1][:len(x)]
    y = np.pad(y, (0, len(x) - len(y)))
    y *= np.sqrt(np.mean(x ** 2) / max(np.mean(y ** 2), 1e-12))
    return y + .55 * filt(x, 'highpass', 4500)            # keep the real consonants

def delayed(x, delay_samples):
    t = np.arange(len(x))
    return np.interp(t - delay_samples, t, x, left=0)
def comb(x, ms, fb):
    d = int(ms / 1000 * SR); a = np.zeros(d + 1); a[0] = 1; a[d] = -fb
    return signal.lfilter([1], a, x) * (1 - fb * .5)
def flanger(x, base_ms=2.5, depth_ms=1.8, rate=1.1, amt=.7):
    t = np.arange(len(x)) / SR
    return (x + amt * delayed(x, (base_ms + depth_ms * np.sin(2 * np.pi * rate * t)) * SR / 1000)) / (1 + amt * .6)
def ring(x, f, amt):
    return (1 - amt) * x + amt * x * np.sin(2 * np.pi * f * np.arange(len(x)) / SR) * 1.6
def drive(x, k):
    p = np.abs(x).max() + 1e-9
    return np.tanh(k * x / p) / np.tanh(k) * p
def crush(x, hold, bits):
    p = np.abs(x).max() + 1e-9
    y = x[(np.arange(len(x)) // hold) * hold] / p
    q = 2 ** (bits - 1)
    return np.round(y * q) / q * p
def shelf(x, low_db=0.0, at=220):
    return x + (10 ** (low_db / 20) - 1) * filt(x, 'lowpass', at)
def speech_bounds(x):
    n = int(.01 * SR); e = np.array([np.sqrt(np.mean(x[i:i + n] ** 2)) for i in range(0, len(x), n)])
    on = np.nonzero(e > e.max() * .1)[0]
    return on[0] * n, (on[-1] + 1) * n
def glitch(x, events):
    """events = (position 0..1 inside the words, piece_ms, kind): repeat / drop / jump - length unchanged."""
    y = x.copy(); a, b = speech_bounds(x)
    for where, ms, kind in events:
        n = int(ms / 1000 * SR); i = a + int(where * (b - a))
        i = max(n, min(i, len(x) - 3 * n))
        r = np.ones(n); k = int(.002 * SR); r[:k] = np.linspace(0, 1, k); r[-k:] = np.linspace(1, 0, k)
        if kind == 'repeat':
            piece = y[i - n:i].copy() * r
            y[i:i + n] = piece; y[i + n:i + 2 * n] = piece
        elif kind == 'drop':
            y[i:i + n] *= 1 - r
        elif kind == 'jump':
            seg = y[i:i + 2 * n].copy(); y[i:i + 2 * n] = pitch(np.tile(seg, 3), 7)[2 * n:4 * n]
    return y
def reverb(x, sec, wet, tail, pre_ms=20, seed=5):
    """airy reverb; the file may grow by `tail` (share of its length, at most 5 %)."""
    rng = np.random.default_rng(seed)
    t = np.arange(int(sec * SR)) / SR
    ir = rng.standard_normal(len(t)) * np.exp(-t / (sec / 4))
    ir = filt(filt(ir, 'highpass', 500), 'lowpass', 6000)
    ir = np.concatenate([np.zeros(int(pre_ms / 1000 * SR)), ir / np.sqrt(np.sum(ir ** 2))])
    y = signal.fftconvolve(x, ir)
    n = int(len(x) * (1 + tail))
    out = (1 - wet * .4) * np.pad(x, (0, n - len(x))) + wet * y[:n]
    return fade(out, .001, .09)
def freq_shift(x, hz):
    return np.real(signal.hilbert(x) * np.exp(2j * np.pi * hz * np.arange(len(x)) / SR))
def phaser(x, rate=.8):
    _, t, Z = signal.stft(x, SR, nperseg=N, noverlap=N - HOP)
    f = np.fft.rfftfreq(N, 1 / SR)
    centre = 1100 * 2 ** (1.4 * np.sin(2 * np.pi * rate * t))
    notch = .25 + .75 * np.abs(np.cos(np.pi * np.log2(np.maximum(f, 50))[:, None] - np.pi * np.log2(centre)[None, :]))
    y = signal.istft(Z * notch, SR, nperseg=N, noverlap=N - HOP)[1][:len(x)]
    return np.pad(y, (0, len(x) - len(y)))
def rms_match(y, x): return y * np.sqrt(np.mean(x ** 2) / max(np.mean(y ** 2), 1e-12))
def blend(*parts): return sum(g * p for g, p in parts)

# ---- characters: light / medium / strong --------------------------------------
def c8(x, lvl):            # big and heavy: lower, metal body
    if lvl == 1: return comb(shelf(pitch(x, -2), 4), 7.0, .28)
    if lvl == 2:
        low = pitch(x, -4)
        y = blend((1, low), (.35, filt(pitch(x, -12), 'lowpass', 900)))
        return drive(comb(ring(shelf(y, 4), 38, .22), 8.3, .45), 1.8)
    y = blend((.6, pitch(x, -5)), (.7, vocoder(x, .5)), (.3, filt(pitch(x, -12), 'lowpass', 900)))
    return drive(comb(ring(shelf(y, 4), 45, .2), 9.1, .58), 2.4)

def watson(x, lvl):        # small and clean: a tidy synthetic voice, no dirt
    if lvl == 1: return comb(blend((.65, pitch(x, 1.5)), (.35, vocoder(pitch(x, 1.5), shape='pulse'))), 2.4, .3)
    if lvl == 2: return filt(comb(blend((.3, pitch(x, 2)), (.7, vocoder(pitch(x, 2), shape='pulse', step=1))), 2.0, .35), 'highpass', 160)
    return filt(comb(vocoder(pitch(x, 3), shape='pulse', step=2), 1.7, .45), 'highpass', 220)

def lumen(x, lvl):         # light robots, two units: glassy doubles
    if lvl == 1: return flanger(blend((1, x), (.22, filt(pitch(x, 12), 'highpass', 900))), 1.6, 1.0, .9, .45)
    twin = blend((1, x), (.7, delayed(pitch(x, 4), .011 * SR)))
    if lvl == 2: return ring(flanger(blend((.55, twin), (.5, rms_match(vocoder(x, 1.0, extra=(2.0,)), twin))), 2.0, 1.4, 1.2, .6), 880, .14)
    v = vocoder(x, 1.0, step=1, extra=(1.5, 2.0))
    return ring(flanger(blend((.85, v), (.25, pitch(x, 12))), 2.6, 2.0, 1.6, .75), 1180, .24)

def scammer(x, lvl):       # AI Scammer: a call that keeps breaking up
    if lvl == 1:
        y = crush(filt(x, 'bandpass', [260, 5200]), 3, 10)
        return glitch(y, [(.45, 45, 'repeat')])
    if lvl == 2:
        y = blend((.6, pitch(x, -1.5)), (.45, vocoder(x, 1.0, step=2)))
        y = filt(crush(y, 4, 8), 'lowpass', 7500)
        return glitch(y, [(.3, 55, 'repeat'), (.72, 40, 'drop')])
    y = blend((.35, x), (.8, vocoder(x, 1.0, shape='pulse', step=3)))
    y = filt(crush(y, 6, 7), 'lowpass', 8500)
    return glitch(y, [(.18, 55, 'repeat'), (.48, 70, 'jump'), (.68, 35, 'drop'), (.82, 45, 'repeat')])

def trojan(x, lvl):        # Trojan-9: an attacking virus, harsh and buzzing
    if lvl == 1: return comb(ring(drive(x, 2.2), 55, .16), 4.0, .3)
    if lvl == 2:
        y = blend((1, pitch(x, -2)), (.3, filt(pitch(x, -12), 'lowpass', 1200)))
        return ring(drive(y, 3.6), 62, .36)
    y = blend((.7, pitch(x, -3)), (.55, vocoder(x, .5, shape='pulse')))
    return filt(ring(crush(drive(y, 5.0), 3, 9), 74, .46), 'lowpass', 8000)

# ---- the visitor from the old star: floating, layered, no metal ----------------
def alien(x, kind):
    t = np.arange(len(x)) / SR
    wob = lambda y, ms, rate, ph: delayed(y, (ms + ms * .8 * np.sin(2 * np.pi * rate * t + ph)) * SR / 1000)
    if kind == 1:           # three voices at once
        y = blend((1, x), (.5, wob(pitch(x, 7), 26, .9, 0)), (.45, wob(pitch(x, -5), 42, .7, 2)))
        return reverb(y, .9, .32, .045)
    if kind == 2:           # drifting, under water / in space
        y = blend((1, x), (.55, wob(x, 14, 1.7, 0)), (.45, wob(x, 22, 1.1, 2.4)), (.35, freq_shift(x, 28)))
        return reverb(phaser(y, 1.3), 1.0, .36, .045, seed=9)
    w = vocoder(x, noise_only=True)                                                        # whisper from far away
    y = blend((.85, x), (.8, rms_match(w, x)), (.22, delayed(pitch(x, 3), .105 * SR)), (.18, delayed(w, .21 * SR)))
    return reverb(y, 1.4, .42, .045, pre_ms=55, seed=11)

# ---- for the owner to decide: light touch only ----------------------------------
def archon(x): return comb(blend((.7, pitch(x, -2)), (.35, vocoder(x, .5))), 5.6, .28)
def nexar(x):  return ring(comb(x, 4.6, .38), 95, .13)
def buffer_(x): return crush(comb(blend((.65, pitch(x, 1.5)), (.38, vocoder(pitch(x, 1.5), shape='pulse', step=1))), 2.2, .25), 2, 11)

LEVELS = [(1, 'อ่อน'), (2, 'กลาง'), (3, 'เข้ม')]
# (file key, code stem, who, move name shown, recording id, effect)
ROBOTS = [
    ('c8', 'R-ซี8', 'ยักษ์เหล็กซี-8', 'ตัวใหญ่ หนัก: เสียงต่ำลง มีตัวถังเหล็ก', 'boss-colMove8', c8),
    ('watson', 'R-วัตสัน', 'WATSON-03', 'หุ่นเล็ก สะอาด: เสียงสังเคราะห์เรียบ ไม่แตก', 'guard-cyberhell', watson),
    ('lumen', 'R-ลูเมน', 'ลูเมน-01/02', 'หุ่นคู่: เสียงซ้อนสองตัว ใสแบบแก้ว', 'boss-scanBeam', lumen),
    ('scam1', 'R-สแกมA', 'AI Scammer (ท่าที่ 1)', 'สายโทรที่ขาด ๆ: บิตแตก สะดุด', 'boss-phishingFlood', scammer),
    ('scam2', 'R-สแกมB', 'AI Scammer (ท่าที่ 2)', 'สายโทรที่ขาด ๆ: บิตแตก สะดุด', 'boss-deleteRow', scammer),
    ('trojan', 'R-โทรจัน', 'โทรจัน-9', 'ไวรัสบุกโจมตี: หยาบ พร่า หึ่ง', 'boss-gateRush', trojan),
]
ALIEN = [('alien1', 'E1', 'สามเสียงซ้อนกัน'), ('alien2', 'E2', 'ลอย วูบวาบ เหมือนอยู่ในอวกาศ'), ('alien3', 'E3', 'กระซิบก้องจากที่ไกล')]
ALIEN_ID = 'boss-colMove7'
UNSURE = [
    ('archon', 'U-อาร์คอน', 'อาร์คอน-ศูนย์', 'boss-revokeBolt', archon),
    ('nexar', 'U-เน็กซาร', 'เน็กซาร', 'boss-logSweep', nexar),
    ('buffer', 'U-บัฟเฟอร์', 'บัฟเฟอร์ (ลูกทีมหุ่นโซน 4)', 'crew-boon', buffer_),
]

def jobs():
    """(output name, code, recording id, function x -> y or None for the untouched recording)"""
    for key, stem, _, _, rec, fx in ROBOTS:
        yield key + '-0', stem + '-เดิม', rec, None
        for lvl, name in LEVELS:
            yield f'{key}-{lvl}', f'{stem}-{name}', rec, lambda x, fx=fx, lvl=lvl: fx(x, lvl)
    yield 'alien0', 'E0', ALIEN_ID, None
    for i, (key, code, _) in enumerate(ALIEN):
        yield key, code, ALIEN_ID, lambda x, k=i + 1: alien(x, k)
    for key, code, _, rec, fx in UNSURE:
        yield key + '-0', code + '-เดิม', rec, None
        yield key + '-1', code, rec, fx

def process(x, fx):
    """run one effect, keep the first sound where it was, level it."""
    if fx is None:
        return normalize(x, TARGET)
    y = fx(x)
    start = max(0, int((onset(x) - .006) * SR)); ramp = int(.004 * SR)
    y[:start] = 0; y[start:start + ramp] *= np.linspace(0, 1, ramp)
    if onset(y) - onset(x) > .02:          # a soft first sound got lost in the effect: put the recording's own start back
        end = min(len(x), int((onset(x) + .2) * SR)); w = np.linspace(1, 0, end - start) ** .25
        w[:ramp] *= np.linspace(0, 1, ramp)
        y = y.copy(); y[start:end] = y[start:end] * (1 - w) + rms_match(x, y)[start:end] * w
    return normalize(fade(y, .0005, .012), TARGET)

if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'th'
    folder = MP3 if lang == 'th' else MP3 / lang
    for name, code, rec, fx in jobs():
        x = load(VOICE / f'skill-{lang}-{rec}.mp3')
        y = process(x, fx)
        save_mp3(folder / f'{name}.mp3', y)
        print(f'{name:10s} {len(y)/len(x):.3f}x onset {1000*(onset(y)-onset(x)):+5.0f} ms peak {db(np.abs(y).max()):6.2f} loud {loudness(y):6.2f}')
