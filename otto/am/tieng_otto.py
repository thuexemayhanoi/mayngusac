#!/usr/bin/env python3
"""60 tiếng động riêng của Otto, tổng hợp 100% bằng code. python3 tieng_otto.py [số …] -> tieng/sfxNN.ogg. Số trong LAP là tiếng nền, lặp liền mạch."""
import sys, os, json, subprocess, hashlib
G = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [G, os.path.join(G, '../../am-thanh')]
import tieng_dong as K; from tieng_dong import *
from nhac_otto import tuba, huyt
def R_(s): return np.random.default_rng(s)
def chop(y, hz_, sau=.5): t = np.arange(len(y)) / SR; return y * (1 - sau + sau * np.sin(2 * PI * hz_ * t))
def go(f, d=.12, k=34, s=0, sang=1.0): return ghep([(0, quet([f * 1.25, f], d, (1, .5, .22)) * E(d, k), 1), (0, bp(no(.02, s), 900 * sang, 7000) * E(.02, 260), .6)])
def ken(f0, f1, d, h=(1, .6, .55, .4, .3, .2)): return vien(quet([f0, f1], d, h), .012, .05)
def chuot(d, fs, w=.5): return quet(fs, d) * np.hanning(int(d * SR)) ** w
def thu(p, d, fm, s, br=.15, tr=0, jit=.01): return vien(hong(p, d, fm, br, s, jit, tr), .012, .05)
def giotn(f, d=.07): return quet([f, f * 2.1], d) * E(d, 26)
def vang2(y, d=.5, w=.18): return vang(y, d, w, 5000)
def b(n): return np.interp
S = {
 1: lambda: vang2(ghep([(0, go(1500, .05, 90, 1, 2), .9), (.03, bp(no(.05, 2), 1800, 6000) * E(.05, 90), .7)]), .3, .15),
 2: lambda: (lambda d: chop(quet(lambda t: 190 + 140 * t + 55 * np.sin(2 * PI * 1.1 * t) + 10 * filt(no(d, 3), 22) * 6, d, (1, .7, .6, .5, .4, .3)), 31, .8) * np.interp(T(d), [0, .1, .7, 1.25, 1.4], [0, .7, 1, .8, 0]))(1.4),
 3: lambda: vang2(ghep([(0, bell(83, 0)[:int(1.1 * SR)], 1), (.42, bell(79, 0)[:int(1.8 * SR)], .95)]), 1.2, .22),
 4: lambda: vang2(ghep([(0, bell(91, 0, 0, ((1, 1, 3.2), (2.03, .35, 6), (3.9, .4, 9), (6.1, .15, 20))), 1), (0, go(2600, .03, 160, 4), .5)]), .8, .16),
 5: lambda: ghep([(i * .075, bell(95 + (i % 2), 0, i, ((1, 1, 16), (2.4, .5, 24), (4.3, .3, 40)))[:int(.3 * SR)], .9 if i < 8 else .8) for i in [0, 1, 2, 3, 4, 8, 9, 10, 11, 12]]),
 6: lambda: ghep([(0, ken(392, 388, .16) + ken(494, 489, .16), .5), (.26, ken(392, 385, .42) + ken(494, 485, .42), .5)]),
 7: lambda: vang(ghep([(q, vien(sum(quet([f * .96, f, f, f * .97], d, (1, .35, .2)) for f in (311, 370, 466, 554)) * (1 + .1 * no(d, 7)) + .3 * bp(no(d, 8), 800, 5000), .05, .12), .25) for q, d in ((0, .5), (.72, 1.1))]), 1.4, .3),
 8: lambda: vang(ghep([(0, chuong(43, 0) if 0 else kim([98, 196, 233, 294, 392, 523, 660], 3.2, 1.1, 8), 1), (0, dap(70, .3, 12, .6, .4, (300, 3000)), .5)]), 2.2, .35, 3500),
 9: lambda: lap(ghep([(i * .5, go(2100 if i % 2 == 0 else 1550, .045, 110, 9 + i % 2, 1.5), 1) for i in range(9)], 4.5), .5),
 10: lambda: ghep([(k * .55 + i * .042, bell(88 if i % 2 else 92, 0, i, ((1, 1, 20), (2.7, .5, 30), (5.1, .25, 50)))[:int(.14 * SR)], .85) for k in range(3) for i in range(10)]),
 11: lambda: vang2(ghep([(0, thu([520, 640], .16, [A_, E_], 11, .2), .8), (.2, thu([600, 720], .14, [E_], 12, .2), .8), (.38, thu([700, 980, 940, 620, 420], .95, [O_, E_, A_, U_], 13, .22, .05), 1)]), .7, .2),
 12: lambda: vang2(ghep([(q, thu([f, f * 1.35, f * 1.05], .24, [A_, O_], 14 + i, .25, .12), 1) for i, (q, f) in enumerate(((0, 330), (.34, 300), (.95, 350)))]), .8, .2),
 13: lambda: vang2(ghep([(q, thu([f, f * 1.5, f * 1.15], d, [I_, E_, A_], 18 + i, .12), .9) for i, (q, f, d) in enumerate(((0, 820, .36), (.42, 860, .28), (.74, 900, .24), (1.0, 930, .2), (1.22, 950, .18)))]), .9, .25),
 14: lambda: thu([300, 360, 340, 330, 290], .95, [E_, E_, A_], 23, .18, .22, .02),
 15: lambda: ghep([(q, chop(thu([410, 380, 300], .15, [A_, E_], 24 + i, .3, .1), 62, .6), 1 - .12 * i) for i, q in enumerate((0, .21, .42))]),
 16: lambda: ghep([(q, thu([330, 480, 250], .17, [O_, A_, U_], 27 + i, .35, .05), 1) for i, q in enumerate((0, .3))]),
 17: lambda: lap(bp(no(9, 30), 160, 2600, 1) * (.12 + .5 * np.clip(np.sin(2 * PI * T(9) / 4.25 - 1.2), 0, 1) ** 1.6) + .5 * bp(no(9, 31), 2500, 9000, 1) * np.clip(np.sin(2 * PI * T(9) / 4.25 - 1.9), 0, 1) ** 2.4 * .5),
 18: lambda: lap(nen(8.5, 32, 220, 1000, .5, .21) + .35 * quet(lambda t: 560 + 120 * np.sin(2 * PI * .19 * t) + 40 * np.sin(2 * PI * .53 * t), 8.5) * (.06 + .05 * np.sin(2 * PI * .24 * T(8.5)))),
 19: lambda: lap(bp(no(6.5, 33), 1200, 11000, 1) * .30 + ghep([(t, giotn(f, .03), g) for t, f, g in zip(R_(34).uniform(0, 6.4, 230), R_(35).uniform(1400, 4200, 230), R_(36).uniform(.1, .5, 230))], 6.5)[:int(6.5 * SR)]),
 20: lambda: vang(ghep([(0, filt(no(2.4, 37), 320) * np.interp(T(2.4), [0, .08, .4, .8, 1.3, 2.4], [0, 1, .45, .8, .3, 0]), 3.2), (.02, dap(48, .7, 5, 1.1, .2), .6)]), 1.8, .35, 1500),
 21: lambda: lap(filt(no(6.5, 38), 380) * .7 + .12 * bp(no(6.5, 39), 900, 5000, 1) + ghep([(t, bp(no(.02, int(40 + i)), 1400, 9000) * E(.02, 190), g) for i, (t, g) in enumerate(zip(R_(41).uniform(0, 6.4, 90), R_(42).uniform(.3, 1.5, 90)))], 6.5)[:int(6.5 * SR)]),
 22: lambda: lap(bp(no(6.5, 43), 500, 4200, 1) * (.35 + .1 * np.sin(2 * PI * 1.3 * T(6.5))) + ghep([(t, giotn(f, .06), g) for t, f, g in zip(R_(44).uniform(0, 6.3, 110), R_(45).uniform(380, 1300, 110), R_(46).uniform(.2, .6, 110))], 6.5)[:int(6.5 * SR)]),
 23: lambda: vang2(ghep([(0, giotn(720, .08), 1), (.55, giotn(820, .07), .7), (1.05, giotn(690, .08), .9)]), .9, .28),
 24: lambda: ghep([(0, giotn(900, .05), 1), (0, bp(no(.03, 47), 1500, 9000) * E(.03, 180), .8)]),
 25: lambda: ghep([(i * .42, vut(.36, 500 + 90 * i, 1500 + 260 * i, 48 + i, .6, 1.2), .6) for i in range(3)] + [(i * .42, chuot(.36, [260 + i * 40, 330 + i * 60]), .25) for i in range(3)]),
 26: lambda: (lambda d: (.5 * bp(no(d, 51), 1400, 7000) + quet(lambda t: 620 * np.exp(-t * .9) + 60 * np.sin(2 * PI * 7 * t), d, (1, .7, .5, .4)) * (np.sin(2 * PI * np.cumsum(70 - 34 * T(d) / d) / SR) > -.2)) * np.interp(T(d), [0, .04, 1.2, 1.7], [0, 1, .7, 0]))(1.7),
 27: lambda: dap(92, .28, 17, .8, .7, (200, 1600), 52),
 28: lambda: vang(ghep([(0, dap(58, .8, 7, 1.6, .8, (150, 2600), 53), 1), (.06, da(.55, 54), .5), (.16, dap(120, .2, 20, .6, .5, (400, 3000), 55), .4)]), .7, .2),
 29: lambda: vang2(ghep([(t, kim([f, f * 1.51, f * 2.37, f * 3.3], .5, 9, int(56 + i)), g) for i, (t, f, g) in enumerate(zip([0, .09, .2, .28, .43, .55, .72, .93, 1.12, 1.3], [620, 940, 510, 1230, 760, 1480, 690, 1050, 890, 1310], [1, .8, .9, .7, .8, .5, .6, .45, .35, .25]))]), .6, .18),
 30: lambda: boing(150, 1.0, 3.6, 9),
 31: lambda: vut(.34, 700, 5200, 57, .5, 1.4),
 32: lambda: ghep([(0, bp(no(1.2, 58), 900, 4200, 1) * np.interp(T(1.2), [0, .05, .8, 1.2], [0, 1, .7, 0]), .5), (0, quet([1500, 980, 420], 1.2, (1, .3)) * np.interp(T(1.2), [0, .06, .9, 1.2], [0, .8, .6, 0]), .45)]),
 33: lambda: ghep([(i * .052, kim([420 + 38 * i, 860 + 70 * i, 1390 + 90 * i], .12, 26, int(59 + i)), .6 + .03 * i) for i in range(14)]),
 34: lambda: ghep([(i * .088 + .03 * (i // 5), ghep([(0, bp(no(.02, int(74 + i)), 1800, 8000) * E(.02, 230), 1), (.004, kim([1900, 3120], .05, 70, 3), .4)]), .9 - .03 * (i % 5)) for i in range(15)]),
 35: lambda: vang2(ghep([(q, ghep([(0, go(f, .1, 40, int(90 + i), .8), 1), (0, kim([f * 3.1, f * 5.3], .14, 30, 5), .3)]), g) for i, (q, f, g) in enumerate(((0, 330, .9), (.34, 335, 1), (.68, 350, .95)))]), .4, .12),
 36: lambda: ghep([(i * .24, bp(no(.21, int(95 + i)), 700 if i % 2 else 1000, 5200 if i % 2 else 7000, 1) * np.hanning(int(.21 * SR)) ** .6 * (1 + .6 * np.sin(2 * PI * 95 * T(.21))), .8 + .2 * (i % 2)) for i in range(7)]),
 37: lambda: (lambda d: quet(lambda t: np.interp(t, [0, .15, .5, .9, 1.0, 1.3], [140, 430, 440, 390, 380, 120]), d, (1, .7, .6, .45, .35, .2)) * np.interp(T(d), [0, .05, 1.1, 1.3], [0, .8, .8, 0]) * (1 + .35 * np.sin(2 * PI * 52 * T(d))))(1.3),
 38: lambda: ghep([(i * .32, quet([520, 760], .22, (1, .6, .5, .2)) * np.hanning(int(.22 * SR)) ** .5, .45) for i in range(5)] + [(i * .32 + .22, go(260, .07, 50, int(105 + i)), .7) for i in range(5)] + [(1.62, bp(no(.5, 111), 1200, 6000) * np.hanning(int(.5 * SR)), .5)]),
 39: lambda: ghep([(t, go(f, .05, 90, int(112 + i), 1.2), g) for i, (t, f, g) in enumerate(zip(np.cumsum(R_(113).uniform(.055, .16, 15)), R_(114).uniform(620, 1050, 15), R_(115).uniform(.6, 1, 15)))]),
 40: lambda: vang2(ghep([(0, celesta(84, 0)[:int(1.5 * SR)], 1), (.16, celesta(88, 0)[:int(1.5 * SR)], .7)]), 1, .2),
 41: lambda: lap(filt(no(6.5, 116), 240) * (1.5 + .9 * np.sin(2 * PI * 1.35 * T(6.5))) + .22 * bp(no(6.5, 117), 400, 2600, 1) * (1 + np.sin(2 * PI * 1.35 * T(6.5) + .9)) + ghep([(t, dap(88, .18, 24, .4, .3, (200, 1200), int(118 + i)), .45) for i, t in enumerate(np.arange(.3, 6.2, .74))], 6.5)),
 42: lambda: ghep([(0, bp(no(1.1, 128), 2200, 9000, 1) * np.interp(T(1.1), [0, .1, .9, 1.1], [0, 1, .9, 0]), .5), (1.15, ghep([(R_(130 + i).uniform(0, 1.3), giotn(R_(140 + i).uniform(240, 620), .09), .6) for i in range(30)]), .9), (2.5, bp(no(.5, 129), 1500, 8000, 1) * E(.5, 5), .6)]),
 43: lambda: bp(no(2.6, 150), 2500, 11000, 1) * np.interp(T(2.6), [0, .08, .5, 2.2, 2.6], [0, 1, .45, .35, 0]) + ghep([(t, bp(no(.015, int(151 + i)), 2500, 11000) * E(.015, 260), 1.3) for i, t in enumerate(R_(152).uniform(.05, 2.3, 60))], 2.6)[:int(2.6 * SR)],
 44: lambda: ghep([(k * .27, ghep([(t, bp(no(.022, int(200 + k * 9 + i)), 1000, 7500) * E(.022, 170), g) for i, (t, g) in enumerate(zip((0, .018, .034, .055, .08), (1, .8, .9, .5, .4)))]), 1 - .12 * k) for k in range(5)]),
 45: lambda: ghep([(i * .3, ghep([(0, chuot(.13, [210, 330, 170]), 1), (.05, giotn(380, .07), .5)]), 1) for i in range(4)]),
 46: lambda: vang2(ghep([(0, chuot(.3, [180, 420, 120], .6), 1), (.16, dap(95, .3, 12, 1.1, .2, (200, 900), 210), .8), (.4, thu([170, 120], .3, [O_, U_], 211, .3), .5)]), .5, .18),
 47: lambda: ghep([(i * .13, filt(no(.12, int(212 + i)), 900) * np.hanning(int(.12 * SR)) ** 1.3, 2.4 * (1 if i % 2 == 0 else .65)) for i in range(10)]),
 48: lambda: ghep([(0, chop(filt(no(1.1, 223), 620), 27, .75) * np.hanning(int(1.1 * SR)), 2.6), (0, thu([92, 104, 88], 1.1, [O_, U_], 224, .6, .25), .5), (1.35, chuot(.85, [380, 620, 500], 1) * .25 + .7 * bp(no(.85, 225), 900, 3600, 1) * np.hanning(int(.85 * SR)), .6)]),
 49: lambda: thu([210, 330, 380, 300, 190, 130], 1.7, [O_, A_, A_, A_, O_, U_], 226, .4),
 50: lambda: ghep([(0, thu([240, 420], .34, [A_, E_], 227, .5), .6), (.42, thu([300, 460], .2, [A_], 228, .5), .6), (.72, bp(no(.5, 229), 900, 8000) * E(.5, 7), 1.3), (.72, thu([520, 260], .28, [I_, U_], 230, .6), 1)]),
 51: lambda: ghep([(0, thu([260, 540, 430], .12, [I_, E_], 231, .2), 1), (.1, dap(160, .06, 60, .4, .3, (300, 2000), 232), .4)]),
 52: lambda: vang(ghep([(t, bp(no(.025, int(i)), 900, 5200) * E(.025, 120), g) for i, (t, g) in enumerate(zip(R_(233).uniform(0, 2.55, 420), R_(234).uniform(.3, 1, 420)))], 2.625) * np.interp(np.arange(int(2.625 * SR)) / SR, [0, .25, 1.7, 2.62], [.2, 1, .8, 0]), .9, .25),
 53: lambda: vang(ghep([(R_(240 + j).uniform(0, .35) + i * .17 * R_(260 + j).uniform(.85, 1.2), thu([p * 1.1 - i * 6, p * .86 - i * 6], .12, [A_], 280 + j * 9 + i, .25), .35 * (1 - .08 * i)) for j, p in enumerate((190, 230, 290, 340, 410, 250, 470)) for i in range(8)]), .8, .22),
 54: lambda: vang(ghep([(R_(360 + j).uniform(0, .12), thu([p, p * 1.45, p * 1.1, p * .8], 1.35, [O_, O_, U_], 370 + j, .18), .28) for j, p in enumerate((165, 200, 245, 300, 350, 415, 270))]), .9, .24),
 55: lambda: ghep([(t, da(.14, int(390 + i), 1.4), g) for i, (t, g) in enumerate(zip([0, .17, .36, .52, .71, .9], [.9, .7, 1, .6, .8, .7]))]),
 56: lambda: ghep([(i * .155, ghep([(0, dap(105 + 14 * (i % 2), .1, 34, .5, .8, (300, 2600), int(400 + i)), 1), (.03, bp(no(.05, int(420 + i)), 1500, 6000) * E(.05, 70), .25)]), .9) for i in range(9)]),
 57: lambda: ghep([(0, bp(no(.3, 430), 1500, 9500, 1) * np.hanning(int(.3 * SR)) ** .7 * (1 + .7 * filt(no(.3, 431), 60) * 6), 1), (.25, bp(no(.05, 432), 800, 5000) * E(.05, 70), .6)]),
 58: lambda: (lambda d: bp(no(d, 433), 1100, 9500, 1) * np.interp(T(d), [0, .05, .55, .7], [0, .7, 1, 0]) * (.5 + np.clip(filt(no(d, 434), 90) * 9, -.5, 2)))(.7),
 59: lambda: vang(ghep([(i * .055, celesta(m, 0)[:int(1.0 * SR)], .6 - .02 * i) for i, m in enumerate((79, 83, 86, 91, 88, 95, 98, 103))] + [(0, bp(no(1.0, 435), 7000, 15000, 1) * np.hanning(SR) * .25, .5)]), 1.4, .32, 9000),
 60: lambda: ghep([(t, chop(quet([118, 122], d, (1, .9, .8, .7, .6, .5, .4, .3)), 47, .9) * (1 + .8 * no(d, int(440 + i))) * np.hanning(int(d * SR)) ** .3, g) for i, (t, d, g) in enumerate(((0, .09, .8), (.13, .22, 1), (.42, .06, .7), (.52, .3, .9)))]),
}
LAP = {9, 17, 18, 19, 21, 22, 41}
def ve_(i):
    y = np.asarray(S[i](), float); y = filt(y, 40, 'high'); y = y if i in LAP else vien(y, .001, .03); assert np.isfinite(y).all() and np.abs(y).max() > 1e-6, i
    y = y / np.abs(y).max() * (.5 if i in LAP else .84); os.makedirs('tieng', exist_ok=True)
    X = np.abs(np.fft.rfft(y)) ** 2; f = np.fft.rfftfreq(len(y), 1 / SR); c = (X * f).sum() / X.sum()
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'libvorbis', '-q:a', '5', f'tieng/sfx{i:02d}.ogg'], input=y.astype(f32).tobytes(), check=True)
    return i, round(len(y) / SR, 2), round(20 * np.log10(np.sqrt((y ** 2).mean())), 1), round(c)
if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool(2) as p:
        for r in p.imap(ve_, [int(a) for a in sys.argv[1:]] or list(S)): print(*r, flush=True)
