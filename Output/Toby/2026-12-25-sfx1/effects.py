#!/usr/bin/env python3
"""Battle effects: 4 families x 3 takes (synthesised here, or cut from CC0 recordings) + what the game plays today."""
import numpy as np
from scipy import signal
from common import SR, WORK, GAME, MP3, load, save_mp3, normalize, fade, loudness, db

DL = WORK / 'dl'
TARGET = -17.0                      # momentary LUFS, every effect (old game sounds too, so the comparison is fair)
rng = np.random.default_rng(25)

def T(sec): return np.arange(int(sec * SR)) / SR
def noise(sec): return rng.uniform(-1, 1, int(sec * SR))
def filt(x, kind, f, order=2): return signal.sosfilt(signal.butter(order, f, kind, fs=SR, output='sos'), x)
def env(sec, attack, decay):                      # linear attack, exponential decay (decay = time constant)
    t = T(sec); return np.minimum(1, t / max(attack, 1e-4)) * np.exp(-np.maximum(0, t - attack) / decay)
def sweep(f0, f1, sec, shape=np.sin):
    t = T(sec); f = f0 * (f1 / f0) ** (t / sec); return shape(2 * np.pi * np.cumsum(f) / SR)
def saw(ph): return signal.sawtooth(ph)
def square(ph): return signal.square(ph)
def drive(x, k): return np.tanh(k * x) / np.tanh(k)
def mix(*layers):
    """layers = (start_seconds, gain, array)"""
    out = np.zeros(max(int(s * SR) + len(a) for s, g, a in layers))
    for s, g, a in layers:
        a = a.copy(); n = min(len(a), int(.02 * SR)); a[-n:] *= np.linspace(1, 0, n)     # no click where a layer ends
        i = int(s * SR); out[i:i + len(a)] += g * a
    return out
def moving_band(x, f0, f1, width=.6, f_mid=None):
    """noise through a band-pass whose centre moves (STFT mask)."""
    f, t, Z = signal.stft(x, SR, nperseg=512, noverlap=384)
    u = t / max(t[-1], 1e-6)
    centre = f0 * (f1 / f0) ** u if f_mid is None else np.interp(u, [0, .6, 1], [f0, f_mid, f1])
    Z *= np.exp(-.5 * ((np.log(np.maximum(f, 20))[:, None] - np.log(centre)[None, :]) / width) ** 2)
    return signal.istft(Z, SR, nperseg=512, noverlap=384)[1][:len(x)]
def clip_cc0(name, start=0.0, sec=None, speed=1.0):
    x = load(DL / name)
    x = x[int(start * SR):]
    if speed != 1.0:
        x = signal.resample(x, int(len(x) / speed))
    if sec: x = x[:int(sec * SR)]
    return fade(x / (np.abs(x).max() + 1e-9), .001, .05)
def from_first_sound(name, floor=.08, **kw):
    x = load(DL / name)
    i = max(0, int(np.argmax(np.abs(x) > floor * np.abs(x).max())) - int(.004 * SR))
    return clip_cc0(name, start=i / SR, **kw)

# ---- slash ----------------------------------------------------------------
def S1():   # thin, sharp: whoosh then a bright blade ring
    whoosh = moving_band(noise(.24), 500, 6500, .55) * np.linspace(0, 1, int(.24 * SR)) ** 2
    cut = filt(noise(.09), 'highpass', 3500) * env(.09, .001, .018)
    ring = sum(a * np.sin(2 * np.pi * f * T(.6)) * env(.6, .001, d) for f, a, d in
               [(2870, 1, .16), (4310, .7, .12), (6120, .5, .09), (7790, .35, .07)])
    return mix((0, 1.6, whoosh), (.215, 1.0, cut), (.215, .28, ring))

def S2():   # heavy blade into a body: low whoosh, thump, crunch
    whoosh = moving_band(noise(.3), 160, 1700, .6) * np.linspace(0, 1, int(.3 * SR)) ** 2.2
    air = from_first_sound('x_swishes/swishes/swish-9.wav', speed=.6)
    thump = sweep(150, 46, .4) * env(.4, .002, .11)
    crunch = drive(filt(noise(.2), 'bandpass', [250, 3200]) * env(.2, .001, .045), 3)
    edge = filt(noise(.05), 'highpass', 2500) * env(.05, .001, .012)
    return mix((0, 1.5, whoosh), (.1, .35, air), (.27, .95, thump), (.27, .75, crunch), (.27, .6, edge), (.34, .25, crunch))

def S3():   # recorded blades: two quick cuts, the second one clangs (CC0 StarNinjas + artisticdude)
    sw = from_first_sound('x_swishes/swishes/swish-7.wav', speed=1.15)
    one = from_first_sound('x_sword_-_starninjas_1/sword - StarNinjas/sword.6.ogg', sec=.3)
    two = from_first_sound('x_sword_clash_-_starninjas_0/sword_clash.2.ogg', sec=.6)
    return mix((0, .7, sw), (.09, .8, one), (.29, .6, sw), (.38, 1.0, two))

# ---- explosion ------------------------------------------------------------
def B1():   # deep boom, synthesised
    n = noise(1.25)
    body = np.zeros_like(n)
    for lo, decay in [(4500, .05), (1100, .16), (320, .34), (130, .5)]:
        body += filt(n, 'lowpass', lo, 3) * env(1.25, .002, decay) * (1.0 if lo > 1000 else 2.2)
    sub = fade(sweep(95, 28, 1.2) * env(1.2, .004, .3), .001, .3)
    click = filt(noise(.03), 'highpass', 1500) * env(.03, .0005, .006)
    return fade(drive((mix((0, .8, body), (0, .9, sub), (0, .7, click))) * .9, 2.2), .001, .25)

def B2():   # bright crack and debris (CC0 TinyWorlds + rubberduck stones)
    boom = from_first_sound('explosion.wav')
    stones = from_first_sound('x_sfx_100_v2/sfx100v2_stones_02.ogg', sec=.7)
    low = sweep(120, 45, .35) * env(.35, .002, .09)
    return fade(mix((0, 1.0, boom), (0, .5, low), (.16, .28, stones))[:int(1.25 * SR)], .001, .2)

def B3():   # a short suck-in, then a double blast (synth riser + CC0 Kenney)
    n = int(.34 * SR)
    riser = moving_band(noise(.34), 250, 4200, .5) * np.linspace(0, 1, n) ** 3
    tone = sweep(130, 900, .34, saw) * np.linspace(0, 1, n) ** 2.5
    crunch = from_first_sound('x_sci-fi_sounds/Audio/explosionCrunch_003.ogg', sec=.93)
    low = from_first_sound('x_sci-fi_sounds/Audio/lowFrequency_explosion_000.ogg', floor=.3, sec=.9)
    crack = filt(noise(.06), 'highpass', 1800) * env(.06, .0005, .014)
    return fade(mix((0, 1.3, riser), (0, .12, tone), (.35, 1.0, crunch), (.35, .8, low), (.35, .7, crack),
                    (.52, .55, crunch[:int(.6 * SR)]))[:int(1.29 * SR)], .001, .18)

# ---- beam -------------------------------------------------------------------
def L1():   # charge then a held, humming beam
    charge = sweep(220, 1500, .24) * np.linspace(0, 1, int(.24 * SR)) ** 2
    t = T(.95)
    hum = sum(saw(2 * np.pi * f * t + p) for f, p in [(110, 0), (111.7, 1), (220.9, 2), (331, 3)])
    hum = moving_band(hum, 900, 700, .9, f_mid=2400)
    hiss = moving_band(noise(.95), 2600, 4200, .5)
    am = .78 + .22 * np.sin(2 * np.pi * 38 * t)
    body = (hum / np.abs(hum).max() + .9 * hiss) * am * np.minimum(1, t / .006) * np.clip((.95 - t) / .28, 0, 1)
    zap = sweep(3800, 700, .09) * env(.09, .001, .03)
    return mix((0, .35, charge), (.24, 1.0, body), (.24, .8, zap))

def L2():   # two fast laser shots (CC0 Kenney laser + synth chirp)
    shot = from_first_sound('x_sci-fi_sounds/Audio/laserLarge_002.ogg', sec=.55)
    chirp = sweep(3600, 240, .2, square) * env(.2, .001, .06)
    chirp = filt(chirp, 'lowpass', 6000)
    one = mix((0, .8, shot), (0, .35, chirp))
    return fade(mix((0, .85, one), (.2, 1.0, one), (.42, .3, chirp))[:int(.9 * SR)], .001, .12)

def L3():   # light / magic beam: glassy chord that rises, air around it
    t = T(1.2)
    chord = sum(a * np.sin(2 * np.pi * np.cumsum(f * (1 + .006 * np.sin(2 * np.pi * v * t)) *
                                                  (1 + .18 * np.minimum(1, t / .5))) / SR)
                for f, a, v in [(740, 1, 6), (1109, .8, 7.3), (1480, .6, 8.1), (2217, .45, 9.4), (2960, .25, 10.7)])
    chord *= np.minimum(1, t / .012) * np.exp(-t / .55) * (.75 + .25 * np.sin(2 * np.pi * 17 * t))
    air = moving_band(noise(1.2), 900, 7000, .45) * env(1.2, .03, .42)
    boom = sweep(180, 70, .3) * env(.3, .002, .08)
    return fade(mix((0, .42, chord), (0, 1.4, air), (0, .7, boom)), .001, .25)

# ---- thunder ----------------------------------------------------------------
def T1():   # one close strike
    n = int(1.2 * SR)
    cracks = np.zeros(n)
    for at, a in [(0, 1), (.011, .55), (.019, .8), (.034, .45), (.052, .7), (.085, .3), (.13, .22)]:
        burst = filt(noise(.05), 'highpass', 900) * env(.05, .0003, .007)
        i = int(at * SR); cracks[i:i + len(burst)] += a * burst
    sheet = filt(noise(1.2), 'bandpass', [350, 5000]) * env(1.2, .002, .09)
    rumble = filt(noise(1.2), 'lowpass', 190, 4)
    wobble = filt(np.abs(noise(1.2)), 'lowpass', 11, 2); wobble /= wobble.max()
    rumble = rumble / np.abs(rumble).max() * wobble * env(1.2, .03, .42)
    return fade(drive(1.1 * cracks + .55 * sheet + 1.0 * rumble, 1.8), .0005, .3)

def T2():   # electric arc: buzzing, spitting
    t = T(.95)
    jitter = filt(noise(.95), 'lowpass', 60); jitter /= np.abs(jitter).max()
    buzz = square(2 * np.pi * np.cumsum(96 * (1 + .35 * jitter)) / SR)
    gate = np.repeat(rng.uniform(0, 1, len(t) // 300 + 1) ** 2.5, 300)[:len(t)]
    arc = filt(buzz * (.35 + .65 * np.abs(noise(.95))), 'highpass', 1400) * (.25 + .75 * gate)
    spits = np.where(rng.uniform(0, 1, len(t)) > .9975, rng.uniform(-1, 1, len(t)), 0)
    spits = filt(spits, 'highpass', 2500)
    e = np.minimum(1, t / .002) * (.35 + .65 * np.exp(-t / .12)) * np.clip((.95 - t) / .2, 0, 1)
    body = sweep(2600, 180, .12, saw) * env(.12, .001, .04)
    return mix((0, 1.0, arc * e), (0, 2.2, spits * e), (0, .6, body), (0, .5, sweep(110, 50, .25) * env(.25, .002, .07)))

def T3():   # real thunder roll with a crack on top (CC0 rubberduck)
    x = load(DL / 'x_sfx_100_v2/sfx100v2_thunder_01.ogg')
    k = int(.01 * SR); e = np.array([np.sqrt(np.mean(x[i:i + k] ** 2)) for i in range(0, len(x) - k, k)])
    first = int(np.argmax(e > .45 * e.max())) * k
    roll = x[max(0, first - int(.02 * SR)):][:int(1.28 * SR)]
    roll = roll / np.abs(roll).max()
    crack = filt(noise(.08), 'highpass', 1200) * env(.08, .0004, .016)
    return fade(mix((0, 1.0, roll), (0, .55, crack)), .001, .35)

def now_hit(): return np.load(WORK / 'cur/hit.npy').astype(float)
def now_boss(): return np.load(WORK / 'cur/boss.npy').astype(float)
def now_laser(): return load(GAME / 'audio/sfx/foe-cyber-attack-A.mp3')

# (code, label, maker, how it was made, source key(s) in SOURCES)
FAMILIES = [
    ('S', 'ฟันดาบ', [
        ('S0', 'ของเดิมในเกม (hit)', now_hit, 'โค้ดในเกม sfx.js', ['game']),
        ('S1', 'วืด แล้วคมวาว "ชิ้ง"', S1, 'สังเคราะห์เอง', ['self']),
        ('S2', 'ดาบหนัก ฟันเข้าเนื้อ "ฉึบ"', S2, 'สังเคราะห์ + เสียงหวือ CC0', ['self', 'swish']),
        ('S3', 'ฟันเร็วสองครั้ง ครั้งหลังกระทบเหล็ก', S3, 'ตัดจากเสียงอัด CC0', ['swish', 'sword', 'clash'])]),
    ('B', 'ระเบิด', [
        ('B0', 'ของเดิมในเกม (ท่าบอส)', now_boss, "โค้ดในเกม playUltimate('boss')", ['game']),
        ('B1', 'ตูมลึก หนัก', B1, 'สังเคราะห์เอง', ['self']),
        ('B2', 'เปรี้ยง มีเศษหินกระจาย', B2, 'ตัดจากเสียง CC0 + เสียงต่ำสังเคราะห์', ['explosion', 'rubberduck', 'self']),
        ('B3', 'ดูดพลังสั้น ๆ แล้วระเบิดซ้อนสองลูก', B3, 'สังเคราะห์ + ตัดจากเสียง CC0', ['self', 'kenney'])]),
    ('L', 'ลำแสง', [
        ('L0', 'ของเดิมในเกม (เลเซอร์ศัตรูไซเบอร์)', now_laser, 'foe-cyber-attack-A (Kenney CC0)', ['kenney']),
        ('L1', 'ชาร์จ แล้วลำแสงยิงค้าง', L1, 'สังเคราะห์เอง', ['self']),
        ('L2', 'เลเซอร์ยิงเร็วสองนัด', L2, 'ตัดจากเสียง CC0 + สังเคราะห์', ['kenney', 'self']),
        ('L3', 'ลำแสงเวท ใส วิ้ง', L3, 'สังเคราะห์เอง', ['self'])]),
    ('T', 'สายฟ้า', [
        ('T0', 'ของเดิมในเกม (hit ตัวเดียวกับฟัน)', now_hit, 'โค้ดในเกม sfx.js', ['game']),
        ('T1', 'ฟ้าผ่าใกล้ตัว "เปรี้ยง"', T1, 'สังเคราะห์เอง', ['self']),
        ('T2', 'ไฟช็อต "เปรี๊ยะ ๆ"', T2, 'สังเคราะห์เอง', ['self']),
        ('T3', 'ฟ้าร้องครืน เสียงอัดจริง', T3, 'ตัดจากเสียง CC0 + เสียงเปรี้ยงสังเคราะห์', ['rubberduck', 'self'])]),
]

O = 'https://opengameart.org/content/'
SOURCES = {   # key: (title, author, licence as shown on the page, url, files used)
    'self': ('สังเคราะห์ในสคริปต์ effects.py', 'โปรเจกต์ AVEGEE (เขียนโค้ดเอง)', 'ของเราเอง', '', '-'),
    'game': ('เสียงที่เกมใช้อยู่ (src/sfx.js)', 'โปรเจกต์ AVEGEE', 'ของเราเอง', '', 'BANK.hit, playUltimate boss'),
    'swish': ('Swishes Sound Pack', 'artisticdude', 'CC0', O + 'swishes-sound-pack', 'swish-7.wav, swish-9.wav'),
    'sword': ('20 Sword Sound Effects (Attacks and Clashes)', 'StarNinjas', 'CC0', O + '20-sword-sound-effects-attacks-and-clashes', 'sword.6.ogg'),
    'clash': ('20 Sword Sound Effects (Attacks and Clashes)', 'StarNinjas', 'CC0', O + '20-sword-sound-effects-attacks-and-clashes', 'sword_clash.2.ogg'),
    'explosion': ('Explosion', 'TinyWorlds', 'CC0', O + 'explosion-0', 'explosion.wav'),
    'rubberduck': ('100 CC0 SFX #2', 'rubberduck', 'CC0', O + '100-cc0-sfx-2', 'sfx100v2_stones_02.ogg, sfx100v2_thunder_01.ogg'),
    'kenney': ('Sci-Fi Sounds 1.0', 'Kenney (www.kenney.nl)', 'CC0', O + 'sci-fi-sounds',
               'laserLarge_002, explosionCrunch_003, lowFrequency_explosion_000, laserSmall_000 (L0), impactMetal_000 (คลิปตัวอย่าง: หมัดเหล็ก)'),
}

def build():
    """code -> finished audio (also used by the sample battle clip)."""
    out = {}
    for _, _, rows in FAMILIES:
        for code, _, maker, _, _ in rows:
            x = maker()
            x = fade(x, .0005, .01)
            out[code] = normalize(x, TARGET)
    return out

if __name__ == '__main__':
    for code, x in build().items():
        save_mp3(MP3 / f'{code}.mp3', x)
        print(f'{code} {len(x)/SR:5.2f}s peak {db(np.abs(x).max()):6.2f} loud {loudness(x):6.2f}')
