"""Nhạc cụ và bộ trộn tổng hợp bằng toán học (không mẫu thu, không mô hình). Dùng chung cho am-thanh/nhac.py và tieng_dong.py."""
import sys, os, re, subprocess, functools
import numpy as np
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
SR = 48000; f32 = np.float32; PI = np.pi
def filt(x, f, kind='low', o=2): return sosfilt(butter(o, np.array(f) / (SR / 2), kind, output='sos'), x)
def T(d): return np.arange(int(d * SR)) / SR
def adsr(n, a, r, s=1.0, d=.08):
    e = np.ones(n) * s; A = min(int(a * SR) + 1, n); D = min(int(d * SR), n - A); R = min(int(r * SR) + 1, n); e[:A] = np.linspace(0, 1, A) ** 1.2
    if D > 0: e[A:A + D] = np.linspace(1, s, D)
    e[-R:] *= np.linspace(1, 0, R) ** 1.4; return e
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
nz = lambda n, s: np.random.default_rng(int(s) & 0xffff).standard_normal(n)
# ——— nhạc cụ: hàm(midi, giây, seed) → sóng mono ———
def ks(m, d, seed=0, bright=.5, damp=.996, pick=.17, body=(180, 420, 900), bg=.35):
    f = hz(m); N = SR / f - .5; Ni = int(N); fr = N - Ni; n = int((d + .25) * SR); x = np.zeros(n); e = nz(Ni + 1, seed + m * 7); e = filt(np.concatenate([e, e]), min(.45 * SR, 900 + 9000 * bright * (f / 220) ** .3))[Ni + 1:]; p = max(1, int(Ni * pick)); e = e - np.roll(e, p); x[:Ni + 1] = e / (np.abs(e).max() + 1e-9)
    a = np.zeros(Ni + 3); a[0] = 1; g = damp ** (220 / f * .5 + .5); c = [(1 - fr) * .5, .5, fr * .5]; a[Ni] -= g * c[0]; a[Ni + 1] -= g * c[1]; a[Ni + 2] -= g * c[2]
    y = lfilter([1], a, x); y = y + bg * sum(filt(y, [b * .8, b * 1.25], 'band', 1) for b in body); y *= adsr(n, .001, .22); return y / (np.abs(y).max() + 1e-9)
def nguyet(m, d, s=0): return ks(m, d, s, .45, .9945, .21, (260, 520, 1100), .5)
def tranh(m, d, s=0):
    y = ks(m, max(d, 1.1), s, .8, .9978, .11, (300, 750, 1600), .3); t = np.arange(len(y)) / SR; vib = np.cumsum(1 + .0035 * np.sin(2 * PI * 5.2 * t) * np.clip((t - .22) / .3, 0, 1)); return np.interp(vib, np.arange(len(y)), y)
def koto(m, d, s=0): return ks(m, max(d, 1.2), s, .95, .9972, .08, (240, 620, 1500), .4)
def zheng(m, d, s=0): return tranh(m, d, s + 3)
def oud(m, d, s=0): return ks(m, d, s, .3, .993, .24, (140, 300, 640), .8)
def lute(m, d, s=0): return ks(m, d, s, .5, .9965, .2, (200, 410, 820), .45)
def lyre(m, d, s=0): return ks(m, max(d, .9), s, .6, .9968, .3, (220, 440, 1300), .35)
def harp(m, d, s=0): return ks(m, max(d, 1.5), s, .38, .998, .4, (160, 330, 700), .3)
def shami(m, d, s=0): y = ks(m, d, s, 1.0, .987, .06, (420, 980, 2100), .7); k = min(len(y), 900); y[:k] += .5 * filt(nz(k, s), [500, 3000], 'band') * np.exp(-np.arange(k) / 160); return y
def pizz(m, d, s=0): return ks(m, .5, s, .22, .978, .3, (190, 380, 760), .8)
def bass(m, d, s=0): n = int((d + .15) * SR); t = np.arange(n) / SR; f = hz(m); y = sum(a * np.sin(2 * PI * f * k * t) * np.exp(-t * (1.6 + .9 * k)) for k, a in ((1, 1), (2, .5), (3, .22), (4, .1))); return y * adsr(n, .006, .12)
def bau(m, d, s=0, frm=None, bend=0):
    n = int((d + .5) * SR); t = np.arange(n) / SR; p = np.full(n, float(m)); g = min(.17, d * .35)
    if frm is not None: p += (frm - m) * np.clip(1 - t / g, 0, 1) ** 1.6
    if bend: p += bend * np.exp(-((t - d * .62) / (.09 + d * .05)) ** 2)
    p += .34 * np.sin(2 * PI * 5.4 * t) * np.clip((t - .25) / .4, 0, 1) * np.clip(1.3 - t / (d + .5), .3, 1); ph = 2 * PI * np.cumsum(hz(p)) / SR
    y = sum(a * np.sin(k * ph) * np.exp(-t * (.75 + .38 * k)) for k, a in ((1, 1), (2, .42), (3, .3), (4, .12), (5, .1), (6, .05))); k = min(n, 700); y[:k] += .1 * nz(k, s) * np.exp(-np.arange(k) / 90); return y * adsr(n, .004, .35)
def wind(m, d, s, harm, breath, vr, vd, att, grace=0, bp=(1500, 6000)):
    n = int((d + .06) * SR); t = np.arange(n) / SR; p = np.full(n, float(m)) - .35 * np.exp(-t / .03)
    if grace: p += grace * (t < .055)
    p += vd * np.sin(2 * PI * vr * t + s) * np.clip((t - .18) / .35, 0, 1); ph = 2 * PI * np.cumsum(hz(p)) / SR; e = adsr(n, att, min(.09, d * .4), .86, .12); y = sum(a * np.sin(k * ph + k) for k, a in enumerate(harm, 1)); br = filt(nz(n, s + m), bp, 'band', 1); return (y / sum(harm) + breath * br * (1 + 1.8 * np.exp(-t / .035))) * e * (1 + .1 * np.sin(2 * PI * vr * t + s) * np.clip((t - .18) / .35, 0, 1))
def sao(m, d, s=0, gr=0): return wind(m, d, s, [1, .34, .16, .05, .03], .05, 5.4, .2, .035, gr)
def dizi(m, d, s=0, gr=0): return wind(m, d, s, [1, .5, .42, .22, .2, .12, .1], .04, 5.8, .18, .02, gr, (3000, 9000))
def shaku(m, d, s=0, gr=0): return wind(m, d, s, [1, .22, .22, .04, .03], .13, 4.2, .34, .08, gr, (900, 4500))
def ney(m, d, s=0, gr=0): return wind(m, d, s, [1, .45, .2, .12, .05], .12, 4.8, .22, .06, gr, (1200, 5000))
def reed(m, d, s=0, gr=0): return filt(wind(m, d, s, [.5, .8, 1, .85, .62, .5, .36, .26, .18, .12], .015, 5.6, .16, .018, gr), [260, 5200], 'band', 1)
def bow(m, d, s=0, frm=None, cut=3600, vd=.24):
    n = int((d + .1) * SR); t = np.arange(n) / SR; p = np.full(n, float(m))
    if frm is not None: p += (frm - m) * np.clip(1 - t / min(.12, d * .3), 0, 1) ** 2
    p += vd * np.sin(2 * PI * 5.6 * t + s) * np.clip((t - .14) / .3, 0, 1); ph = np.cumsum(hz(p)) / SR; K = int(min(26, 9000 / hz(m))); y = sum(np.sin(2 * PI * k * ph) / k ** 1.05 for k in range(1, K + 1)); y = y + .5 * filt(y, [450, 750], 'band', 1) + .8 * filt(y, [1100, 1700], 'band', 1) + .02 * nz(n, s); return filt(y, cut) * adsr(n, .055, .09, .9, .1) * .5
def nhi(m, d, s=0, frm=None): return bow(m, d, s, frm, 3000, .3)
def viol(m, d, s=0, frm=None): return bow(m, d, s, frm, 4600, .22)
@functools.lru_cache(400)
def _pad(m, d, cut, att):
    n = int((d + .7) * SR); t = np.arange(n) / SR; o = np.zeros((n, 2)); K = int(min(14, 5000 / hz(m)))
    for i, dt in enumerate((-.11, -.05, .04, .1, .0)):
        ph = hz(m + dt + .03 * np.sin(2 * PI * (.7 + .13 * i) * t + i)); ph = np.cumsum(ph) / SR + i * .37; y = sum(np.sin(2 * PI * k * ph) / k ** 1.25 for k in range(1, K + 1)); pn = i / 4; o[:, 0] += y * (1 - pn * .7); o[:, 1] += y * (.3 + pn * .7)
    return np.stack([filt(o[:, c], cut) for c in (0, 1)], 1) * adsr(n, att, .7)[:, None] * .2
def pad(m, d, s=0): return _pad(m, round(d, 3), 1500, .5)
def stac(m, d, s=0): return _pad(m, .16, 2600, .015)
def choir(m, d, s=0):
    n = int((d + .8) * SR); t = np.arange(n) / SR; o = np.zeros((n, 2)); K = int(min(18, 4500 / hz(m)))
    for i in range(4):
        ph = np.cumsum(hz(m + .07 * (i - 1.5) + .12 * np.sin(2 * PI * (4.7 + .3 * i) * t + i * 2) * np.clip(t - .3, 0, 1))) / SR + i * .3; y = sum(np.sin(2 * PI * k * ph) / k for k in range(1, K + 1)); v = .25 * filt(y, 500) + filt(y, [620, 900], 'band', 1) + .6 * filt(y, [1000, 1400], 'band', 1) + .2 * filt(y, [2400, 3200], 'band', 1); pn = i / 3; o[:, 0] += v * (1 - pn * .7); o[:, 1] += v * (.3 + pn * .7)
    return o * adsr(n, .45, .8)[:, None] * .22
def horn(m, d, s=0):
    n = int((d + .15) * SR); t = np.arange(n) / SR; e = adsr(n, .05, .14, .8, .15); ph = np.cumsum(hz(m - .25 * np.exp(-t / .03))) / SR; K = int(min(16, 5000 / hz(m))); return sum(np.sin(2 * PI * k * ph) * e ** (1 + .28 * k) / k ** .75 for k in range(1, K + 1)) * .42
def bell(m, d, s=0, parts=((1, 1, 3), (2.76, .5, 5), (5.4, .22, 9), (8.9, .08, 14))): n = int(2.2 * SR); t = np.arange(n) / SR; f = hz(m); return sum(a * np.sin(2 * PI * f * r * t) * np.exp(-t * k) for r, a, k in parts if f * r < 18000) * adsr(n, .001, .3)
def celesta(m, d, s=0): return bell(m, d, s, ((1, 1, 2.6), (2, .12, 4), (4.0, .35, 8), (10.1, .05, 20)))
def chuong(m, d, s=0): return bell(m, d, s, ((.5, .4, 1.1), (1, 1, 1.4), (1.19, .5, 1.8), (1.5, .3, 2.2), (2, .5, 2.4), (2.74, .3, 3.6), (4.1, .15, 6)))
def marimba(m, d, s=0): n = int(.7 * SR); t = np.arange(n) / SR; f = hz(m); return (np.sin(2 * PI * f * t) * np.exp(-t * 7) + .35 * np.sin(2 * PI * f * 3.93 * t) * np.exp(-t * 22) + .12 * np.sin(2 * PI * f * 9.6 * t) * np.exp(-t * 50)) * adsr(n, .001, .1)
def trung(m, d, s=0): y = marimba(m, d, s); k = 1400; y[:k] += .16 * filt(nz(k, s), [900, 4000], 'band', 1) * np.exp(-np.arange(k) / 200); return y
def accord(m, d, s=0):
    n = int((d + .05) * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for dt in (-.06, .07): ph = hz(m + dt) * t; y += sum(np.sin(2 * PI * k * ph) * a for k, a in enumerate((1, .6, .7, .35, .4, .2, .2, .1), 1))
    return filt(y, 4200) * adsr(n, .025, .06, .85, .1) * .16
def fagot(m, d, s=0): return filt(wind(m, min(d, .8), s, [.7, 1, .8, .7, .35, .25, .15, .1], .01, 5, .08, .015), 2300)
# ——— gõ ———
def drum(f, dec, sweep=.6, noise=.2, nf=(200, 2500), d=1.2, s=1): n = int(d * SR); t = np.arange(n) / SR; ph = 2 * PI * np.cumsum(f * (1 + sweep * np.exp(-t * 28))) / SR; y = np.sin(ph) * np.exp(-t * dec) + .35 * np.sin(1.59 * ph) * np.exp(-t * dec * 1.8); return y + noise * filt(nz(n, s), nf, 'band', 1) * np.exp(-t * 45)
PERC = {'dai': lambda s: drum(62, 4.2, .7, .35, (120, 1500), 1.6, s), 'chau': lambda s: drum(92, 6, .5, .4, (200, 2600), 1.1, s), 'com': lambda s: drum(175, 11, .35, .3, (400, 3500), .6, s), 'comcao': lambda s: drum(260, 16, .25, .45, (900, 5000), .45, s), 'tangsau': lambda s: np.tanh(drum(1050, 60, .1, .9, (1500, 7000), .2, s)),
        'mo': lambda s: bell(79, 0, 0, ((1, 1, 32), (2.4, .4, 60)))[:12000] * .9, 'mocao': lambda s: bell(86, 0, 0, ((1, 1, 38), (2.4, .4, 70)))[:12000] * .8, 'senh': lambda s: filt(nz(5000, s), [3500, 11000], 'band', 1) * np.exp(-np.arange(5000) / 420) * .9, 'lac': lambda s: filt(nz(9000, s), [6000, 14000], 'band', 1) * np.exp(-np.arange(9000) / 1700) * .45,
        'chum': lambda s: filt(nz(int(1.6 * SR), s), [3500, 15000], 'band', 1) * np.exp(-T(1.6) * 3.2) * .5 + bell(88, 0)[:int(1.6 * SR)] * .05, 'cong': lambda s: sum(a * np.sin(2 * PI * f * T(4) + i) * np.exp(-T(4) * k) for i, (f, a, k) in enumerate(((98, 1, .8), (147, .6, 1.1), (196.7, .5, 1.3), (263, .35, 1.7), (331, .25, 2.2), (512, .14, 3)))) * np.minimum(1, T(4) / .012) * .5,
        'dum': lambda s: drum(98, 9, .45, .15, (200, 1500), .7, s), 'tek': lambda s: np.tanh(1.4 * drum(620, 38, .1, .9, (1800, 7500), .25, s)) * .8, 'ka': lambda s: np.tanh(drum(480, 45, .1, .8, (1200, 6000), .2, s)) * .5, 'tam': lambda s: filt(nz(9000, s), [4500, 13000], 'band', 1) * (np.exp(-np.arange(9000) / 1500) + .6 * np.exp(-((np.arange(9000) - 1100) / 500) ** 2)) * .5, 'giot': lambda s: np.sin(2 * PI * np.cumsum(700 + 900 * np.minimum(1, T(.35) / .05)) / SR) * np.exp(-T(.35) * 17) * .7}
PCH = {}
# ——— bộ trộn ———
DYN = {}
BALANCE = {}
class Song:
    def __init__(s, bpm, beats, seed, rev=1.8, wet=.24, swing=0): s.q = 60 / bpm; s.L = beats * s.q; s.n = int((s.L + 7) * SR); s.dry = np.zeros((s.n, 2), np.float64); s.send = np.zeros((s.n, 2), np.float64); s.rng = np.random.default_rng(seed); s.rev, s.wet, s.swing, s.seed = rev, wet, swing, seed; s.c = {}; s.E = {}; s.dyn = DYN.get(sys._getframe(1).f_code.co_name); s.bal = BALANCE.get(sys._getframe(1).f_code.co_name, {})
    def put(s, y, t, g, pan=0, send=1.0):
        i = int(t * SR)
        if i < 0: y = y[-i:]; i = 0
        y = y[:s.n - i]
        if y.ndim == 1: a = (pan + 1) * PI / 4; y = np.stack([y * np.cos(a), y * np.sin(a)], 1) * 1.2
        s.dry[i:i + len(y)] += y * g; s.send[i:i + len(y)] += y * g * send
    def tm(s, b): f = b % 1; return (b + (s.swing * .5 if .4 < f < .6 else 0)) * s.q
    def note(s, ins, m, b, d, g=.3, pan=0, send=1.0, hum=.006, **kw):
        g *= s.bal.get(ins.__name__, 1)
        if kw: y = ins(m, d * s.q, int(s.rng.integers(9)), **kw)
        else:
            k = (ins.__name__, m, round(d * s.q, 3), int(s.rng.integers(3)))
            if k not in s.c: s.c[k] = ins(m, d * s.q, k[3])
            y = s.c[k]
        s.log(ins.__name__, y, g)
        s.put(y, max(0, s.tm(b) + s.rng.normal(0, hum)), g * (1 + s.rng.normal(0, .07)), pan, send)
    def log(s, n, y, g):   # năng lượng nghe được (bỏ dưới 150 Hz) của từng nhạc cụ, để cân bản phối: BAL=1 python3 music4.py …
        if 'BAL' in os.environ: s.E[n] = s.E.get(n, 0) + (filt(y if y.ndim == 1 else y[:, 0], 150, 'high') ** 2).sum() * g * g
    def hit(s, p, b, g=.4, pan=0, send=.7):
        k = (p, int(s.rng.integers(3))); g *= s.bal.get(p, 1)
        if k not in PCH: PCH[k] = PERC[p](k[1] + 1)
        s.log('·' + p, PCH[k], g)
        s.put(PCH[k], max(0, s.tm(b) + s.rng.normal(0, .004)), g * (1 + s.rng.normal(0, .09)), pan, send)
    def pat(s, p, txt, b0, bars, step=.5, g=.4, pan=0):
        """mẫu gõ: X mạnh, x vừa, o nhẹ, . nghỉ"""
        t = txt.replace(' ', '')
        for r in range(bars):
            for i, c in enumerate(t):
                if c != '.': s.hit(p, b0 + (r * len(t) + i) * step, g * {'X': 1, 'x': .68, 'o': .4}[c], pan)
    def out(s, lufs=-20):
        n = int(s.rev * SR * 1.4); r = np.random.default_rng(s.seed + 99); t = np.arange(n) / SR; ir = np.stack([filt(filt(r.standard_normal(n) * np.exp(-t * 6.9 / s.rev), 5200, 'low', 1), 180, 'high', 1) for _ in (0, 1)], 1); ir[:int(.012 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum(0)); w = np.stack([fftconvolve(s.send[:, c], ir[:, c])[:s.n] for c in (0, 1)], 1); x = s.dry + w * s.wet * 1.6
        if s.dyn: k = len(s.dyn); c = (np.arange(k) + .5) / k * s.L; c = np.concatenate([[c[-1] - s.L], c, [c[0] + s.L]]); v = [s.dyn[-1], *s.dyn, s.dyn[0]]; x = x * np.interp((np.arange(s.n) / SR) % s.L, c, v)[:, None]   # dáng to nhỏ theo từng đoạn, khép vòng
        m = int(s.L * SR); y = x[:m].copy(); tl = x[m:]; y[:len(tl)] += tl; y = np.stack([filt(y[:, c], 32, 'high') for c in (0, 1)], 1); pk = np.percentile(np.abs(y), 99.9); y = np.tanh(y / pk * .5) / .5; s.E and print('  ', ' '.join(f'{k} {10 * np.log10(v / sum(s.E.values())):.0f}' for k, v in sorted(s.E.items(), key=lambda q: -q[1]))); return (y / np.abs(y).max() * .82).astype(f32)
def mel(txt, scale, root):
    """'5 6_ 1'_ 2':2 -' → [(midi, phách, dài)]: bậc 1..n của thang âm, ' lên quãng tám, , xuống, _ nửa phách, = một phần tư, :k dài k phách, - nghỉ, # và b biến âm"""
    o, b = [], 0.0
    for w in txt.replace('|', ' ').split():
        q = re.fullmatch(r"(-|\d)([#b]?)([',]*)(_|=|\.|:[\d.]+)?", re.sub(r"([',]+)([#b])", r"\2\1", w)); assert q, w; d = {'_': .5, '=': .25, '.': 1.5, None: 1}.get(q[4]) or float(q[4][1:])
        if q[1] != '-': i = int(q[1]) - 1; o.append((root + scale[i % len(scale)] + 12 * (i // len(scale)) + 12 * q[3].count("'") - 12 * q[3].count(',') + {'#': 1, 'b': -1, '': 0}[q[2]], b, d))
        b += d
    return o, b
def line(s, ins, txt, scale, root, b0, g=.3, pan=0, leg=.96, slide=0, grace=0, up=0, send=1.0):
    pan *= .55; N, L = mel(txt, scale, root); pv = None
    for i, (m, b, d) in enumerate(N):
        kw = {}
        if slide and pv is not None and abs(pv - m) <= 5 and i % 2 == 0: kw['frm'] = pv + up
        if grace and d >= 1 and i % 3 == 0: kw['gr'] = grace
        s.note(ins, m + up, b0 + b, d * leg, g * (1.1 if b % 4 == 0 else 1), pan, send, **kw); pv = m
    return L
def arp(s, ins, chords, b0, per, pat, step, g=.2, pan=0, d=1.0):
    for i, c in enumerate(chords):
        for j in range(int(per / step)): k = pat[j % len(pat)]; k is None or s.note(ins, c[k % len(c)] + 12 * (k // len(c)), b0 + i * per + j * step, d, g * (1.15 if j == 0 else .9), pan)
def chd(s, ins, chords, b0, per, g=.12, pan=0):
    for i, c in enumerate(chords):
        for m in c: s.note(ins, m, b0 + i * per, per * .97, g, pan, hum=.0)
def fit(txt, scale, root, deft, pool, per):
    """hoà âm theo giai điệu: mỗi ô nhịp chọn hợp âm hợp nhất với nốt đang hát (ưu tiên hợp âm định sẵn)"""
    N, _ = mel(txt, scale, root); o = []
    for k, c0 in enumerate(deft):
        def sc(c):
            v = .8 if c is c0 else 0
            for m, b, d in N:
                w = max(0, min(b + d, (k + 1) * per) - max(b, k * per)) * (1.5 if abs(b - k * per) < .1 else 1); q = min(min((m - x) % 12, (x - m) % 12) for x in c); v += w * (1 if q == 0 else -1.3 if q == 1 else 0)
            return v
        o.append(max([c0] + pool, key=sc))
    return o
BAC = [0, 2, 5, 7, 9]; NAM = [0, 3, 5, 7, 10]; CUNG = [0, 2, 4, 7, 9]; MAJ = [0, 2, 4, 5, 7, 9, 11]; MIN = [0, 2, 3, 5, 7, 8, 10]; HAR = [0, 2, 3, 5, 7, 8, 11]; HIJ = [0, 1, 4, 5, 7, 8, 10]; MIYA = [0, 1, 5, 7, 8]; PHR = [0, 1, 3, 5, 7, 8, 10]; LYD = [0, 2, 4, 6, 7, 9, 11]
