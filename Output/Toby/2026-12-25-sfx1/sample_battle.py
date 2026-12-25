#!/usr/bin/env python3
"""~31 s battle sample: the V9.1 picture from 135.65 to 167.05 s with a NEW soundtrack mixed from separate sources
(battle music + move names + new effects). The old soundtrack of the video is not used at all.
The music bed and the voice levelling are copied from trailer-v9-1/mix.py (tf1 worktree, read only)."""
import json, os, subprocess as sp
from pathlib import Path
import numpy as np
from scipy import signal as sg
from scipy.ndimage import minimum_filter1d, uniform_filter1d
from scipy.io import wavfile
import common, effects, voices
from common import OUT, WORK, SR, load

TF1 = Path(os.environ.get('AVEGEE_TF1', Path.home() / 'agapae-work/.toby-worktrees/tf1'))   # read only
TV = TF1 / 'output/trailer-v9-1'
V91 = common.ROOT / 'Output/Review/2026-12-25-trailer-v9-1/AVEGEE-V9-1-TH.mp4'
A, B, FPS = 135.65, 167.05, 60
FRAMES = round((B - A) * FPS)
R = 48000; CUT = 18.75; GAIN_DB = 1.1; TEMPO = 1.0588235294117647; BAR = 60 / 144 * 4
S = lambda s: int(round(s * R))

def pcm(path, channels=2, pre=(), af=()):
    return np.frombuffer(sp.check_output(['ffmpeg', '-v', 'error', *pre, '-i', str(path), *af, '-ar', str(R), '-ac', str(channels),
                                          '-f', 'f32le', '-']), np.float32).reshape(-1, channels).copy()

def music(rows, total):
    """the bed exactly as mix.py builds it, on the whole trailer timeline."""
    y = np.zeros((S(total), 2), np.float32)
    logo_t = next(r['t'] for r in rows if r['kind'] == 'logo')
    src = pcm(TF1 / 'audio/bgm-battle.mp3', 2, ['-ss', '9.75'], ['-af', f'atempo={TEMPO}'])
    need = S(logo_t - CUT + .3); loop_at = S(72 * BAR); back = S(16 * BAR); x = S(.8)
    bed = src[:loop_at + x].copy()
    while len(bed) < need:
        seg = src[back:loop_at + x].copy(); w = np.linspace(0, np.pi / 2, x)[:, None]
        bed[-x:] = bed[-x:] * np.cos(w) + seg[:x] * np.sin(w)
        bed = np.concatenate([bed, seg[x:]])
    bed = bed[:need]
    block = 4800
    power = (bed[:len(bed) // block * block] ** 2).mean(axis=1).reshape(-1, block).mean(axis=1)
    level = np.sqrt(np.convolve(np.pad(power, (17, 17), mode='edge'), np.hanning(35) / np.hanning(35).sum(), 'valid'))
    bed *= np.interp(np.arange(len(bed)) / block, np.arange(len(level)) + .5, .104 / np.maximum(.03, level))[:, None].astype(np.float32)
    n = S(.3); ramp = np.ones(len(bed), np.float32); ramp[-n:] = np.linspace(1, 0, n)
    y[S(CUT):S(CUT) + len(bed)] += bed * ramp[:, None]
    return y[S(A):S(B)]

N = S(B - A)

def place(track, at, a):
    i = S(at)
    if i < 0: a = a[-i:]; i = 0
    m = min(len(track) - i, len(a))
    if m > 0: track[i:i + m] += a[:m]

def main_hit(x, near, width=.06):
    """time (s) of the sharpest rise of level around `near` inside an effect = the moment the ear calls the hit."""
    n, hop = int(.004 * R), int(.0005 * R)
    c = np.concatenate([[0], np.cumsum(np.concatenate([np.zeros(n), x]) ** 2)])
    t = np.arange(0, len(x), hop)
    e = np.sqrt(np.maximum(c[t + n] - c[t], 0) / n)              # level of the 4 ms ending at t
    rise = np.diff(np.concatenate([[0], e]))
    sel = (t / R >= near - width) & (t / R <= near + width)
    return float(t[sel][np.argmax(rise[sel])]) / R

def effect_bank():
    built = effects.build()
    bank = {k: sg.resample_poly(v, 160, 147) for k, v in built.items()}
    extra = load(effects.DL / 'x_sci-fi_sounds/Audio/impactMetal_000.ogg')
    bank['metal'] = sg.resample_poly(common.normalize(extra, -17), 160, 147)
    return bank

# (picture frame in the clip, what is seen, effect, hit position inside the effect in s, level in LUFS in the mix, max length s)
CUES = [
    (102, 'มิโนทอร์พุ่งชน จอวาบ', 'B2', 0.0, -12, 1.0),
    (276, 'เมดูซา: แสงหินระเบิดใส่ทีม', 'L3', 0.0, -13, 1.2),
    (476, 'เอเลี่ยนยิงลำแสงออก (ชาร์จช่วงลูกแสง)', 'L1', 0.24, -13, 0.90),
    (484, 'ลำแสงถึงตัวทีม จอวาบฟ้า', 'S2', 0.27, -14, 0.6),
    (660, 'หมัดเหล็กกระแทก จอวาบ', 'B1', 0.0, -11.5, 1.2),
    (660, 'หมัดเหล็กกระแทก (เสียงโลหะ)', 'metal', 0.0, -14, 0.6),
    (848, 'ธอร์: สายฟ้าเส้นแรกที่ตัวบอส', 'T2', 0.0, -18, 0.20),
    (860, 'สายฟ้าผ่าใส่ทีม จอวาบ', 'T1', 0.0, -11.5, 1.2),
    (862, 'ไฟช็อตค้างบนตัวทีม', 'T2', 0.0, -18, 0.6),
    (1039, 'ลูซิเฟอร์: เสาแสงลงถึงพื้น (ดูดพลังช่วงเสาแสงกำลังลง)', 'B3', 0.35, -12, 1.29),
    (1206, 'ประสาน คนที่ 1 ฟัน (96)', 'S2', 0.27, -13, 0.67),
    (1290, 'ประสาน คนที่ 2 ฟัน (112)', 'S1', 0.215, -13, 0.7),
    (1374, 'ประสาน คนที่ 3 ฟัน (128)', 'S3', 0.38, -13, 0.98),
    (1458, 'ประสาน คนที่ 4 ฟัน (96)', 'S2', 0.27, -13, 0.67),
    (1542, 'ประสาน คนที่ 5 ฟัน (112)', 'S1', 0.215, -13, 0.7),
    (1626, 'ประสาน คนที่ 6 ฟันหนัก (192)', 'S2', 0.27, -12.5, 0.67),
    (1626, 'ประสาน คนที่ 6 กระแทก', 'B2', 0.0, -15, 0.8),
    (1807, 'ท่าปิดท้าย: คลื่นดาบถึงตัวบอส (100)', 'B3', 0.35, -11.5, 1.29),
    (1807, 'ท่าปิดท้าย: คมดาบ', 'S1', 0.215, -13, 0.8),
]
# quiet air under things that move: (start frame, length s, level, low-pass Hz, what)
WHOOSH = [(86, .27, -22, 2600, 'มิโนทอร์พุ่ง'), (646, .24, -21, 2600, 'หมัดเหล็กลอยมา'), (1112, .5, -24, 3000, 'การ์ดท่าประสาน'),
          (1692, .35, -20, 4200, 'ยามาพุ่ง (การ์ด)'), (1734, .45, -20, 3200, 'ฟันวงทอง (การ์ด)')]
KEEP_CRIES = {'crew-giant-th-attack-B.mp3', 'crew-male-th-attack-C.mp3'}
CONVERTED = {'skill-th-boss-colMove7.mp3': ('เอเลี่ยน E2', lambda x: voices.alien(x, 2)),
             'skill-th-boss-colMove8.mp3': ('ยักษ์เหล็กซี-8 ระดับกลาง', lambda x: voices.c8(x, 2))}
is_cry = lambda f: '-attack-' in f or '-hurt-' in f

def voice_clip(name):
    path = next((TF1 / 'audio/voice').rglob(name))
    if name in CONVERTED:
        a = sg.resample_poly(voices.process(load(path), CONVERTED[name][1]), 160, 147)
    else:
        a = pcm(path, 1)[:, 0].astype(float)
    fr = a[:len(a) // 960 * 960].reshape(-1, 960); rms = np.sqrt((fr ** 2).mean(axis=1))        # mix.py voice levelling
    return a * min(.82 / max(1e-6, np.abs(a).max()), .17 / max(1e-6, np.sqrt(np.mean(rms[rms > .016] ** 2))))

def duck(windows, floor, attack=.12, release=.3):
    g = np.ones(N, np.float32)
    for a, b in windows:
        t = [a - attack, a, b, b + release]
        lo, hi = max(0, S(t[0])), min(N, S(t[3]))
        if hi > lo:
            g[lo:hi] = np.minimum(g[lo:hi], np.interp(np.arange(lo, hi) / R, t, [1, floor, floor, 1]))
    return g

def loud48(x):
    return common.loudness(sg.resample_poly(x, 147, 160))

def ebu(path, ss=None, dur=None):
    pre = ['-ss', str(ss), '-t', str(dur)] if ss is not None else []
    log = sp.run(['ffmpeg', '-hide_banner', *pre, '-i', str(path), '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                 capture_output=True, text=True).stderr.split('Summary:')[1]
    val = lambda k: float(log.split(k)[1].split()[0])
    return dict(I=val('I:'), LRA=val('LRA:'), TP=val('Peak:'))

def main():
    J = json.load(open(TV / 'shots.json')); rows = J['shots']
    AU = json.load(open(TV / 'work/audio-th.json'))
    old = [v for v in AU['voices'] if A - .01 <= v['start'] < B]
    cries_old = [v for v in old if is_cry(v['file'])]
    kept = [v for v in old if not is_cry(v['file']) or v['file'] in KEEP_CRIES]

    bed = music(rows, J['total'])
    fx = np.zeros(N); air = np.zeros(N); voc = np.zeros(N)
    bank = effect_bank()
    rng = np.random.default_rng(41)
    def wind(at, dur, lufs, top):
        t = np.arange(S(dur)) / R
        a = sg.sosfilt(sg.butter(2, [150, top], fs=R, btype='band', output='sos'), rng.normal(size=len(t))) * np.sin(np.pi * (t / dur) ** 2) ** 2
        place(air, at, a * 10 ** ((lufs - loud48(a)) / 20))
    for r in rows:                                   # the soft swish on each picture cut, as in V9.1
        if A - .3 < r['t'] - .24 < B - .3 and r['code'] != 'TA0' and r['kind'] != 'logo':
            wind(r['t'] - .24 - A, .27, -25, 1900)
    for frame, dur, lufs, top, _ in WHOOSH:
        wind(frame / FPS, dur, lufs, top)
    table, fx_windows = [], []
    for frame, seen, code, inside, lufs, length in CUES:
        x = bank[code]
        x = x[:S(length)].copy()
        tail = min(len(x), int(.08 * R)); x[-tail:] *= np.linspace(1, 0, tail)
        x *= 10 ** ((lufs - loud48(x)) / 20)
        moment = main_hit(x, inside)
        start = frame / FPS - moment
        place(fx, start, x)
        fx_windows.append((frame / FPS, frame / FPS + .45))
        solo = np.zeros(N); place(solo, start, x)
        measured = main_hit(solo, frame / FPS)
        table.append(dict(frame=frame, video=frame / FPS, trailer=A + frame / FPS, seen=seen, code=code, sfx=measured, diff_ms=1000 * (measured - frame / FPS)))

    voice_rows, name_windows = [], []
    for v in kept:
        a = voice_clip(v['file']); at = v['start'] - A
        place(voc, at, a)
        if not is_cry(v['file']): name_windows.append((at, at + len(a) / R))
        voice_rows.append(dict(t=round(at, 3), file=v['file'], dur=round(len(a) / R, 3), kind='เสียงร้อง' if is_cry(v['file']) else 'ชื่อท่า',
                               converted=CONVERTED.get(v['file'], ('', None))[0]))
    bed *= duck(name_windows, .3, .15)[:, None]                       # music gives way to the names ...
    bed *= duck(fx_windows, .55, .04, .35)[:, None]                   # ... and to the hits
    effects_track = (fx * duck(name_windows, .55, .08, .2) + air).astype(np.float32)
    y = bed + (effects_track + voc.astype(np.float32))[:, None]
    n = S(.15); y[-n:] *= np.linspace(1, 0, n)[:, None]; y[:S(.01)] *= np.linspace(0, 1, S(.01))[:, None]

    WORK.mkdir(parents=True, exist_ok=True)
    before = ebu(V91, A, B - A)
    def master(gain_db):
        z = y * 10 ** (gain_db / 20)
        need = np.minimum(1, .6 / np.maximum(1e-9, np.abs(z).max(axis=1)))          # room for AAC overshoot
        w = S(.008); g = uniform_filter1d(minimum_filter1d(need, 2 * w + 1), w)
        return (z * g[:, None]).astype(np.float32)
    gain = GAIN_DB
    for _ in range(4):
        out = master(gain); wavfile.write(WORK / 'sample.wav', R, out)
        miss = before['I'] - ebu(WORK / 'sample.wav')['I']
        if abs(miss) < .2: break
        gain += miss
    for name, a in (('fx', fx), ('bed', bed), ('voc', voc)):
        np.save(WORK / f'stem-{name}.npy', a.astype(np.float32))

    OUT.mkdir(parents=True, exist_ok=True)
    video = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-vf', 'scale=1280:720']
    aac = ['-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart']
    cut = ['ffmpeg', '-v', 'error', '-y', '-ss', str(A), '-i', str(V91)]
    jobs = [cut + ['-i', str(WORK / 'sample.wav'), '-map', '0:v', '-map', '1:a', '-frames:v', str(FRAMES), *video, *aac, '-shortest', str(OUT / 'sample-battle.mp4')],
            cut + ['-map', '0:v', '-map', '0:a', '-frames:v', str(FRAMES), '-t', str(B - A), *video, *aac, str(OUT / 'original-battle.mp4')]]
    procs = [sp.Popen(j) for j in jobs]
    assert [p.wait() for p in procs] == [0, 0]

    # --- measurements of what was actually written ---
    got = pcm(OUT / 'sample-battle.mp4', 2)
    n = min(len(got), len(out))
    ref, x = out[:n, 0], got[:n, 0]
    c = sg.correlate(x, ref, 'full', 'fft'); lag = (int(np.argmax(c)) - (n - 1)) / R * 1000
    mono = lambda a: a.mean(axis=1) if a.ndim == 2 else a
    names = []
    for v in voice_rows:
        if v['kind'] != 'ชื่อท่า': continue
        i, j = S(v['t']), min(N, S(v['t'] + v['dur']))
        rest = mono(bed)[i:j] + effects_track[i:j]
        rms = lambda a: 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-9)
        names.append(dict(file=v['file'], over_rest_db=round(rms(voc[i:j]) - rms(rest), 1)))
    level = lambda a, t: 20 * np.log10(np.sqrt(np.mean(a[S(t):S(t + .15)] ** 2)) + 1e-9)
    punch = [round(level(fx, r['video']) - level(mono(bed), r['video']), 1) for r in table]      # effects vs music, 150 ms after each hit
    after = ebu(OUT / 'sample-battle.mp4')
    rep = dict(cues=table, voices=voice_rows, cries_before=[(round(v['start'] - A, 3), v['file']) for v in cries_old],
               loud_before=before, loud_after=after, mux_lag_ms=lag, names_over_rest_db=names, fx_over_music_db=punch, gain_db=gain)
    (WORK / 'sample-report.json').write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    for r in table:
        print(f'{r["video"]:7.3f}s f{r["frame"]:4d} {r["code"]:5s} sfx {r["sfx"]:7.3f} diff {r["diff_ms"]:+5.1f} ms  {r["seen"]}')
    print('worst picture/sound gap ms', round(max(abs(r['diff_ms']) for r in table), 1), '| mux lag ms', round(lag, 2))
    print('cries before', len(cries_old), 'now', sum(v['kind'] == 'เสียงร้อง' for v in voice_rows), [v['file'] for v in voice_rows if v['kind'] == 'เสียงร้อง'])
    print('names', sum(v['kind'] == 'ชื่อท่า' for v in voice_rows), 'over everything else (dB):', [r['over_rest_db'] for r in names])
    print('effects over music, 150 ms after each hit (dB):', min(punch), '..', max(punch))
    print('V9.1 same span', before, '\nsample      ', after)

if __name__ == '__main__':
    main()
