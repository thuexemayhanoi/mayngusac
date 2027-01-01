#!/usr/bin/env python3
"""24 bản nhạc nền riêng của Otto, tổng hợp 100% bằng code (không mẫu thu, không mô hình). python3 nhac_otto.py [số …] -> nhac/nhacNN.ogg
Nét nhạc của Otto (5 5 1' 3' 2' 1') trở lại ở bài 1, 5, 15, 21, 22, 24 để cả loạt phim có một chữ ký chung."""
import sys, os, subprocess, json
G = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [G, os.path.join(G, '../../am-thanh')]
import nhac as NH; from nhac import *
MAJ = [0, 2, 4, 5, 7, 9, 11]; MIX = [0, 2, 4, 5, 7, 9, 10]; DOR = [0, 2, 3, 5, 7, 9, 10]; MIN = [0, 2, 3, 5, 7, 8, 10]; HAR = [0, 2, 3, 5, 7, 8, 11]; LYD = [0, 2, 4, 6, 7, 9, 11]; BLU = [0, 3, 5, 6, 7, 10]; TOAN = [0, 2, 4, 6, 8, 10]; CHR = list(range(12))
def huyt(m, d, s=0):   # huýt sáo
    n = int((d + .06) * SR); t = np.arange(n) / SR; p = m + .22 * np.sin(2 * PI * 5.6 * t) * np.clip((t - .12) / .25, 0, 1) - 1.1 * np.exp(-t / .022); ph = 2 * PI * np.cumsum(hz(p)) / SR
    return (np.sin(ph) + .07 * np.sin(2 * ph) + .05 * filt(nz(n, s + m), [1800, 6000], 'band', 1)) * adsr(n, .028, .07, .88, .1) * .62
def clar(m, d, s=0): return filt(wind(m, d, s, [1, .08, .62, .06, .36, .05, .2, .03, .1], .012, 5.2, .12, .02), 4200)
def tuba(m, d, s=0):
    n = int((min(d, .55) + .1) * SR); t = np.arange(n) / SR; ph = 2 * PI * np.cumsum(hz(m - .5 * np.exp(-t / .02))) / SR; e = adsr(n, .016, .1, .7, .12); return sum(np.sin(k * ph) * e ** (1 + .3 * k) / k ** 1.05 for k in range(1, 9)) * .62
def banjo(m, d, s=0): return ks(m, .6, s, 1.0, .982, .07, (380, 860, 1900), .9) * .8
def uke(m, d, s=0): return ks(m, .8, s, .55, .989, .2, (340, 680, 1300), .7)
def organ(m, d, s=0):
    n = int((d + .05) * SR); t = np.arange(n) / SR; v = 1 + .0025 * np.sin(2 * PI * 6.3 * t); ph = 2 * PI * np.cumsum(hz(m) * v) / SR; return (np.sin(ph) + .55 * np.sin(2 * ph) + .4 * np.sin(3 * ph) + .25 * np.sin(4 * ph) + .1 * np.sin(8 * ph)) * adsr(n, .01, .05, .92) * .3
def calli(m, d, s=0):   # đàn hơi hội chợ
    n = int((d + .05) * SR); t = np.arange(n) / SR; ph = 2 * PI * np.cumsum(hz(m + .1 * np.sin(2 * PI * 7 * t))) / SR; return (np.sin(ph) + .3 * np.sin(2 * ph) + .22 * np.sin(3 * ph) + .12 * filt(nz(n, s + m), [2000, 8000], 'band', 1)) * adsr(n, .018, .05, .9) * .5
def glock(m, d, s=0): return celesta(m, d, s)[:int(1.4 * SR)]
def epiano(m, d, s=0): n = int((d + .3) * SR); t = np.arange(n) / SR; f = hz(m); return (np.sin(2 * PI * f * t + 1.1 * np.exp(-t * 6) * np.sin(2 * PI * f * 14 * t) * .25 + .8 * np.exp(-t * 3) * np.sin(2 * PI * f * t)) * np.exp(-t * 1.5)) * adsr(n, .003, .2) * .7
CUR = (MAJ, 60)
def ba(r): sc, R = CUR; return 4 if (r + 4 - R) % 12 in sc else 3
def nam(r): sc, R = CUR; return 7 if (r + 7 - R) % 12 in sc else 6 if (r + 6 - R) % 12 in sc else 8
def hoa(txt, sc, R, cuoi):   # chọn hợp âm cho từng ô nhịp theo chính giai điệu
    global CUR; CUR = (sc, R); N, L = mel(txt, sc, R); o = []; UT = {0: .9, 3: .45, 4: .5, 5: .2, 1: .1, 6: -.1, 2: -.5}
    for k in range(4):
        D = []
        for q in range(7):
            r = R + sc[q]; C = {r % 12, (r + ba(r)) % 12, (r + nam(r)) % 12}
            if nam(r) != 7: continue
            v = UT[q] - (.5 if o and o[-1][1] == q else 0) + (.9 if q == 0 and (k == 0 or (k == 3 and cuoi)) else 0) + (.35 if k == 3 and not cuoi and q in (0, 4) else 0)
            for m, b, d in N:
                if k * 4 <= b < k * 4 + 4:
                    w = d * (1.5 if b % 2 == 0 else 1); p = m % 12; v += w * (1 if p in C else -1.6 if (p - 1) % 12 in C else -.1)
            D.append((v, q))
        q = max(D)[1]; r = (R + sc[q]) % 12 + 24; r += 12 if r < 31 else 0; o.append((r, q))
    return [r for r, q in o]
def bai(seed, bpm, sc, R, A, B, rA, rB, ld, dem='arp', kit='pho', form='aAbB', ld2=None, bs=bass, rev=1.6, wet=.22, g=.28, up=0, up2=0, them=None, hop='5', swing=0, dyn=None, pd=None, tu=1):
    """form: chữ thường = nhẹ, chữ hoa = mạnh, '-' = câu nghỉ chỉ có đệm. rA/rB: 4 nốt trầm, mỗi nốt 4 phách."""
    s = Song(bpm, 16 * len(form), seed, rev, wet, swing); s.dyn = dyn or [.78 if c.islower() or c == '-' else 1 for c in form]
    for m in (A, B): L = mel(m, sc, R)[1]; assert abs(L - 16) < 1e-6, (seed, m, L)
    global CUR; CUR = (sc, R); HA = HB = None
    if len(sc) == 7 and tu: rA, rB = hoa(A, sc, R, 0), hoa(B, sc, R, 1)
    for i, c in enumerate(form):
        b = i * 16; M = {'a': A, 'b': B}.get(c.lower()); ro = rB if c.lower() == 'b' else rA; hvy = c.isupper()
        if M:
            sl = {'slide': 1} if ld in (nhi, viol, bow, bau, theremin) else {'grace': 2} if ld in (sao, dizi, shaku, ney) else {}
            line(s, ld, M, sc, R + up, b, g, -.12, **sl)
            if ld2 and (hvy or i % 2): line(s, ld2, M, sc, R + up2, b, g * .62, .3)
        for k, r in enumerate(ro):
            T3 = [12, 12 + ba(r), 12 + nam(r), 24] if hop == 'M' or len(sc) == 7 else {'5': [12, 19, 24], 'a': [12, 16, 20, 24]}[hop]; ch = [r + q for q in T3]; b4 = b + k * 4
            if bs is sub: [s.note(sub, r, b4 + j, .42, .3) for j in ((0, 1.5, 3) if hvy else (0,))]
            else: s.note(bs, r, b4, 1.5, .4); hvy and s.note(bs, r + 7, b4 + 2, 1.2, .28); hvy and s.note(bs, r, b4 + 3.5, .5, .22)
            if dem == 'arp': arp(s, trung if pd is None else pd, [[q + 12 for q in ch]], b4, 4, [0, 1, 2, 1, 0, 2, 1, 2], .5, .15, .4)
            elif dem == 'arp16': arp(s, pd or pluck8, [[q + 12 for q in ch]], b4, 4, [0, 2, 1, 3, 2, 1, 4, 2] if hvy else [0, None, 1, None, 2, None, 1, None], .25, .1, .4, .3)
            elif dem == 'stac': [s.note(stac, [ch[0], ch[-1], ch[1], ch[-1]][j % 4], b4 + j * .5, .3, .24 if j % 2 == 0 else .15, -.2) for j in range(8)]
            elif dem == 'pizz': [s.note(pizz, ch[j % len(ch)] + 12, b4 + j, .4, .3, .25) for j in range(4)]
            elif dem == 'saw': [s.note(saw, ch[0] if j % 3 else ch[-1], b4 + j * .5, .32, .3 if j % 2 == 0 else .2, .1) for j in range(8)]
            elif dem == 'ong': chd(s, accord, [ch], b4, 4, .3)
            if dem == 'pad' or hvy: chd(s, pad, [ch], b4, 4, .1 if dem != 'pad' else .15)
        for p, txt, st, v, pn in NH.KIT[kit]['manh' if hvy else 'nhe']:
            if txt: n = len(txt) * st; s.pat(p, txt, b, int(16 / n), st, v, pn)
        if hvy: s.hit('chum', b, .16, .3)
        if i and hvy and not form[i - 1].isupper(): [s.hit('chau', b - 1 + j * .25, .18 + j * .07) for j in range(4)]
        them and them(s, i, b, hvy, ro)
    return s.out()

NH.KIT.update({
 'oom': {'nhe': [('hat', '..x...x.', .5, .13, .3), ('tac', 'x...x...', .5, .05, -.4)], 'manh': [('kick', 'x...x...', .5, .42, 0), ('snare', '..o...o.', .5, .3, .1), ('hat', 'oxoxoxox', .5, .12, .3), ('lac', '.x.x.x.x', .5, .1, -.3)]},
 'tau': {'nhe': [('snare', 'x.oxx.ox', .25, .13, .1), ('kick', 'x...', .5, .3, 0)], 'manh': [('snare', 'x.oxX.oxx.oxX.ox', .25, .22, .1), ('kick', 'X.x.X.x.', .5, .42, 0), ('hat', '..x...x.', .5, .14, .3)]},
 'bossa': {'nhe': [('hat', 'xoxoxoxo', .5, .09, .3), ('tac', 'x..x..x...x..x..', .25, .10, -.3)], 'manh': [('hat', 'xoxoxoxoxoxoxoxo', .25, .09, .3), ('kick', 'x..xx..x', .5, .3, 0), ('tac', 'x..x..x...x..x..', .25, .14, -.3), ('lac', '.o.o.o.o', .5, .08, .5)]},
 'conga': {'nhe': [('com', 'x.x.x..X', .5, .32, -.2), ('lac', 'xoxoxoxo', .5, .12, .4)], 'manh': [('com', 'x.x.x..X', .5, .36, -.2), ('comcao', '.x.x.xx.', .5, .22, .2), ('kick', 'x...x..X', .5, .5, 0), ('lac', 'xoxoxoxoxoxoxoxo', .25, .12, .4), ('tac', 'x..x..x...x.x...', .25, .16, -.4), ('clap', '.......X', .5, .2, 0)]},
 'dongho': {'nhe': [('tac', 'X.o.x.o.', .5, .16, -.3)], 'manh': [('tac', 'XoxoXoxo', .5, .17, -.3), ('mo', '..x...x.', .5, .10, .4), ('kick', 'x...x...', .5, .26, 0), ('hat', '.o.o.o.o', .5, .09, .2)]},
 'tuyet': {'nhe': [('lac', 'x.x.x.x.', .5, .16, .3)], 'manh': [('lac', 'X.xxX.xx', .25, .17, .3), ('kick', 'x...x...', .5, .3, 0), ('snare', '....o...', .5, .16, 0)]},
 'em': {'nhe': [], 'manh': [('kick', 'x.......', .5, .22, 0), ('hat', '..o...o.', .5, .07, .3)]},
})
def oom(m1=tuba, m2=uke, g1=.42, g2=.17):   # đệm bùm-chát
    def f(s, i, b, h, ro):
        for k, r in enumerate(ro):
            for j in (0, 2): s.note(m1, r + (7 if j else 0), b + k * 4 + j, .5, g1)
            for j in (1, 3): [s.note(m2, r + 24 + q, b + k * 4 + j, .4, g2, .25) for q in (0, ba(r), nam(r))]
    return f
def im(m, d, s=0): return np.zeros(480)
def chuoi(*F): return lambda *a: [f(*a) for f in F]
def chuongcuoi(s, i, b, h, ro): h and [s.note(glock, ro[k] + 48 + q, b + k * 4 + j * .5, .5, .07, .4) for k in range(4) for j, q in enumerate((0, ba(ro[k]), nam(ro[k]), 12))]
def sung(s, i, b, h, ro): h and [chd(s, horn, [[r + 24, r + 24 + ba(r), r + 24 + nam(r)]], b + k * 4 + j, .3, .09) for k, r in enumerate(ro) for j in (1.5, 3)]
M1 = "5_ 5_ 1' 3'_ 2'_ 1' | 6_ 6_ 1' 6:2 | 5_ 5_ 7 2'_ 4'_ 2' | 3'_ 2'_ 1'_ 5_ 1':2"
C1, C2 = [36, 41, 36, 43], [41, 36, 41, 43]
def doi_(L, k): return [x + k for x in L]
B = {
 1: lambda: bai(101, 124, MAJ, 60, M1, "4'_ 3'_ 2' 1'_ 7_ 6 | 5 6_ 7_ 1':2 | 4_ 4_ 6 1' 6 | 5 7 1':2", C1, C2, huyt, 'khong', 'oom', 'aABA', clar, bs=im, up=12, up2=0, hop='M', them=chuoi(oom(), chuongcuoi), rev=1, wet=.15, g=.34),
 2: lambda: bai(102, 138, LYD, 65, "1_ 2_ 3_ 4_ 5_ 6_ 7_ 1'_ | 2':2 1':2 | 1_ 3_ 5_ 7_ 2'_ 3'_ 5'_ 3'_ | 1':4", "3'_ 3'_ 5' 3'_ 2'_ 1' | 2' 7 5:2 | 3'_ 3'_ 5' 6'_ 5'_ 3' | 1':4", [41, 43, 41, 41], [41, 43, 41, 41], glock, 'pizz', 'dongho', 'aB', clar, up=12, up2=0, hop='M', rev=1.6, wet=.26, g=.26),
 3: lambda: bai(103, 108, MIN, 57, "1 -_ 1_ 2 3 | 2 -_ 1_ 7,:2 | 1 -_ 1_ 2 3 | 5:2 4 2", "1' -_ 1'_ 7 6 | 5_ 6_ 5_ 4_ 3:2 | 4 5 6 7 | 1'_ 7_ 1'_ 2'_ 1':2", [33, 31, 33, 40], [41, 36, 38, 40], fagot, 'pizz', 'rinh', 'aaAB', clar, up=0, up2=12, hop='5', rev=1.2, wet=.2, g=.6, dyn=[.5, .64, .82, 1]),
 4: lambda: bai(104, 156, MAJ, 62, "1'_ 1'_ 1'_ 7_ 6 5 | 4_ 5_ 6_ 4_ 5:2 | 1'_ 1'_ 1'_ 7_ 6 1' | 2'_ 1'_ 7_ 6_ 5:2", "3'_ 4'_ 3'_ 2'_ 1' 5 | 6_ 7_ 6_ 5_ 4:2 | 2'_ 3'_ 2'_ 1'_ 7 5 | 6_ 7_ 1'_ 2'_ 1':2", doi_([36, 41, 36, 43], 2), doi_([36, 41, 43, 36], 2), accord, 'khong', 'tau', 'ABAB', clar, bs=im, up=0, up2=12, hop='M', them=chuoi(oom(tuba, banjo, .42, .13), sung), rev=.8, wet=.12, g=.6),
 5: lambda: bai(105, 170, MIX, 55, M1.replace("6_ 6_ 1' 6:2", "6_ 1'_ 6_ 1'_ 6:2").replace('5_ 5_ 7 ', '5_ 5_ 7 '), "1'_ 2'_ 3'_ 1'_ 2'_ 3'_ 1' | 7_ 1'_ 2'_ 7_ 5:2 | 6_ 1'_ 6_ 5_ 4_ 5_ 6 | 5_ 6_ 7_ 2'_ 1':2", doi_([36, 41, 36, 43], -5), doi_([36, 46, 41, 43], -5), banjo, 'khong', 'tau', 'aABA', viol, up=12, up2=12, hop='M', them=oom(tuba, uke, .34, .12), rev=.7, wet=.1, g=.44),
 6: lambda: bai(106, 84, LYD, 65, "5:2 1' 3' | 2':3 7 | 1' 2' 3' 5' | 4':2 2':2", "6':2 5' 3' | 2':2 1':2 | 7 1' 2' 3' | 1':4", [41, 43, 41, 43], [38, 36, 43, 41], huyt, 'pad', 'em', 'aAbB', harp, up=0, up2=0, hop='5', them=chuoi(lambda s, i, b, h, ro: [s.note(harp, ro[k] + 24 + q, b + k * 4 + j * .5, 1, .16, .3) for k in range(4) for j, q in enumerate((0, 7, 12, 19, 24, 19, 12, 7))]), rev=2.8, wet=.4, g=.26),
 7: lambda: bai(107, 70, MAJ, 62, "3':1.5 2'_ 1' 5 | 6:2 5:2 | 4 5 6 1' | 7:2 2':2", "3':1.5 4'_ 5' 3' | 2':2 1':2 | 6 1' 7 5 | 1':4", doi_([36, 41, 41, 43], 2), doi_([45, 43, 41, 36], 2), epiano, 'pad', 'khong', 'abab', clar, up=0, up2=-12, hop='5', them=chuongg, rev=3, wet=.42, g=.34),
 8: lambda: bai(108, 116, DOR, 62, "1 1_ 2_ 3 5 | 4 4_ 3_ 2:2 | 1 1_ 2_ 3 5 | 4_ 3_ 2_ 7,_ 1:2", "1' 1'_ 7_ 5 5 | 6 6_ 5_ 4:2 | 5_ 6_ 7 1' 5 | 4_ 3_ 2_ 3_ 1:2", [38, 36, 38, 36], [38, 43, 38, 36], accord, 'khong', 'oom', 'aAbB', viol, bs=im, up=0, up2=0, hop='5', them=lambda s, i, b, h, ro: [(s.note(tuba, r + (7 if j == 2 else 0), b + k * 4 + j, .5, .42), [s.note(uke, r + 24 + q, b + k * 4 + j + 1, .4, .17, .2) for q in (0, 7, 12)]) for k, r in enumerate(ro) for j in (0, 2)], rev=1.2, wet=.18, g=.6),
 9: lambda: bai(109, 100, MAJ, 55, "3 5_ 6_ 5 3 | 2_ 3_ 2_ 1_ 1:2 | 3 5_ 6_ 1' 6 | 5:2 2:2", "6 1'_ 6_ 5 3 | 4 6_ 4_ 3:2 | 2 3_ 5_ 6 5 | 3_ 2_ 1_ 2_ 1:2", doi_([36, 36, 41, 43], -5), doi_([41, 36, 43, 36], -5), reed, 'khong', 'tau', 'aAbBa-', uke, up=12, up2=12, hop='M', them=lambda s, i, b, h, ro: [s.note(banjo, ro[k] + 24 + q, b + k * 4 + j * .5, .5, .2, .3) for k in range(4) for j, q in enumerate((0, nam(ro[k]), 12, ba(ro[k]), 7, 12, ba(ro[k]), 7))], rev=1, wet=.16, g=.34, swing=.2),
 10: lambda: bai(110, 96, MAJ, 60, "5:1.5 3_ 2 1 | 6:1.5 5_ 3:2 | 4:1.5 6_ 1' 7 | 6 5:3", "3':1.5 2'_ 1' 6 | 5:1.5 6_ 5:2 | 4 5 6 1' | 7:2 5:2", [36, 45, 38, 43], [41, 36, 38, 43], organ, 'khong', 'bossa', 'aAbB', marimba, up=0, up2=12, hop='5', them=lambda s, i, b, h, ro: [s.note(epiano, r + 24 + q, b + k * 4 + j, .7, .14, .2) for k, r in enumerate(ro) for j in (0, 1.5, 3) for q in (0, ba(r), nam(r), 14 if ba(r) == 4 else 12)], rev=1.1, wet=.18, g=.34),
 11: lambda: bai(111, 104, HAR, 57, "5 1'_ 7_ 1' 3' | 2'_ 1'_ 7_ 1'_ 5:2 | 4 6_ 5_ 4 2 | 3_ 2_ 7,_ 2_ 1:2", "3' 3'_ 2'_ 1' 5 | 6_ 7_ 1'_ 6_ 5:2 | 4_ 5_ 6 5 4 | 3 7, 1:2", [33, 40, 38, 33], [33, 38, 40, 33], accord, 'khong', 'oom', 'aAbB', clar, bs=im, up=12, up2=12, hop='5', them=lambda s, i, b, h, ro: [(s.note(bass, r + (7 if j == 2 else 0), b + k * 4 + j, .8, .4), [s.note(uke, r + 24 + q, b + k * 4 + j + 1, .3, .18, .2) for q in (0, ba(r), nam(r))]) for k, r in enumerate(ro) for j in (0, 2)], rev=1.1, wet=.17, swing=.25, g=.52),
 12: lambda: bai(112, 96, LYD, 57, "1:2 5:2 | 4:3 2 | 3:2 7:2 | 6:4", "1':2 2' 3' | 7:2 5:2 | 6_ 7_ 1' 2' 4' | 3':4", [33, 35, 33, 35], [38, 40, 35, 33], theremin, 'arp16', 'dien', 'abAB', epiano, bs=sub, up=12, up2=12, hop='M', rev=2.8, wet=.38, g=.26),
 13: lambda: bai(113, 104, MAJ, 65, "5 3' 2' 1' | 5:3 5_ 5_ | 5 3' 2' 1' | 6:3 -".replace('5:3 5_ 5_', '6:2 5:2'), "6 4' 3' 2' | 7:2 5:2 | 5'_ 5'_ 4' 2' 7 | 1':4", doi_([36, 41, 36, 41], 5), doi_([41, 43, 43, 36], 5), glock, 'khong', 'tuyet', 'aAbB', huyt, up=12, up2=0, hop='M', them=lambda s, i, b, h, ro: [s.note(pizz, r + 24 + q, b + k * 4 + j, .4, .26, -.2) for k, r in enumerate(ro) for j, q in enumerate((0, 7, ba(r), 7))], rev=2, wet=.3, g=.22),
 14: lambda: bai(114, 76, TOAN, 60, "1 2 3 4 | 5:2 6:2 | 1' 6 5 4 | 3:4", "3 5 1' 2' | 3':2 1':2 | 2' 1' 6 4 | 2:4", [36, 38, 40, 36], [40, 38, 36, 38], harp, 'pad', 'khong', 'abab', glock, up=12, up2=12, hop='a', them=lambda s, i, b, h, ro: [chd(s, choir, [[r + 24, r + 28, r + 32]], b + k * 4, 4, .10) for k, r in enumerate(ro)], rev=3.4, wet=.48, g=.34),
 15: lambda: bai(115, 142, MAJ, 60, M1, "3'_ 2'_ 1'_ 2'_ 3' 5' | 4'_ 3'_ 2'_ 3'_ 4' 6' | 5'_ 4'_ 3'_ 2'_ 1' 6 | 7_ 2'_ 1'_ 7_ 1':2", C1, [36, 41, 36, 43], calli, 'khong', 'oom', 'aABA', glock, bs=im, up=12, up2=12, hop='M', them=chuoi(oom(tuba, calli, .42, .09), lambda s, i, b, h, ro: h and s.hit('chum', b + 8, .12, .3)), rev=1, wet=.16, g=.3),
 16: lambda: bai(116, 144, BLU, 52, "1_ 1_ 2 1_ 6,_ 1 | 3_ 4_ 3_ 2_ 1:2 | 1_ 1_ 2 1_ 3_ 4 | 5_ 4_ 3_ 2_ 1:2", "1'_ 6_ 5 1'_ 6_ 5 | 5_ 4_ 3_ 2_ 1:2 | 1'_ 1'_ 2' 1'_ 6_ 5 | 3_ 4_ 5_ 6_ 1':2", [28, 28, 33, 35], [33, 28, 35, 28], saw, 'saw', 'dien', 'aABA', lead, bs=sub, up=12, up2=12, hop='5', rev=.8, wet=.12, g=.5),
 17: lambda: bai(117, 104, HAR, 60, "5:1.5 5_ 1':2 | 3':1.5 2'_ 1':2 | 4':1.5 3'_ 2' 1' | 7:4", "3':2 5':2 | 4' 2' 7 5 | 1' 3' 2' 7 | 1':4", [36, 36, 41, 43], [36, 43, 43, 36], viol, 'stac', 'tran', 'aAbB', horn, up=12, up2=0, hop='5', them=hop_ca, rev=2.6, wet=.34, g=.32),
 18: lambda: bai(118, 122, MIX, 60, "5_ 5_ 5 6_ 5_ 3 | 5_ 5_ 5 -_ 1'_ 1' | 5_ 5_ 5 6_ 5_ 3 | 2_ 3_ 2 -_ 1_ 1", "1'_ 1'_ 1' 2'_ 1'_ 6 | 7_ 7_ 7 -_ 5_ 5 | 6_ 6_ 6 7_ 6_ 4 | 5_ 6_ 7 -_ 1'_ 1'", [36, 36, 36, 41], [41, 36, 41, 36], horn, 'khong', 'conga', 'aAbBA', marimba, up=12, up2=12, hop='M', them=lambda s, i, b, h, ro: [s.note(epiano, r + 24 + q, b + k * 4 + j, .4, .13, .25) for k, r in enumerate(ro) for j in (.5, 1.5, 2, 3) for q in (ba(r), nam(r), 12)], rev=.9, wet=.14, g=.3),
 19: lambda: bai(119, 120, MAJ, 67, "1' 5 3 5 | 1'_ 2'_ 3' 2' 5 | 6 4 6 1' | 7_ 1'_ 2' 1':2", "3' 1' 5 1' | 2'_ 3'_ 4' 3' 1' | 2' 7 5 7 | 1':2 5:2", doi_([36, 43, 41, 43], 7 - 12), doi_([36, 41, 43, 36], 7 - 12), glock, 'pizz', 'dongho', 'aAbB', clar, up=12, up2=0, hop='M', rev=1.2, wet=.2, g=.2),
 20: lambda: bai(120, 60, MAJ, 60, "3:2 5:2 | 6:3 5 | 4:2 3:2 | 2:4", "3:2 5:2 | 1':3 7 | 6:2 4:2 | 3:2 1:2", [36, 41, 41, 43], [45, 41, 38, 36], epiano, 'pad', 'khong', 'ab', harp, up=0, up2=12, hop='5', rev=3.2, wet=.44, g=.4),
 21: lambda: bai(121, 128, MAJ, 60, M1, M1, C1, C1, horn, 'khong', 'oom', 'A', glock, bs=im, up=0, up2=12, hop='M', them=chuoi(oom(), chuongcuoi, lambda s, i, b, h, ro: (s.hit('chum', b, .2), s.hit('chum', b + 14, .24))), rev=1.3, wet=.2, g=.4),
 22: lambda: bai(122, 82, MAJ, 60, "5_ 5_ 1' 3'_ 2'_ 1' | 6_ 6_ 1' 5:2 | 4 5_ 6_ 5 3 | 2:2 5:2", "6 1'_ 6_ 5 3 | 4 6 5:2 | 5_ 5_ 1' 3'_ 2'_ 1' | 2'_ 1'_ 7_ 2'_ 1':2", [36, 41, 41, 43], [41, 41, 36, 43], uke, 'khong', 'em', 'abAB', huyt, up=0, up2=0, hop='M', them=lambda s, i, b, h, ro: [s.note(uke, r + 24 + [0, 7, 12, 12 + ba(r), 12, 7][j % 6], b + k * 4 + j * .5, .8, .15, .3) for k, r in enumerate(ro) for j in range(8)], rev=1.8, wet=.28, g=.46),
 23: lambda: bai(123, 100, CHR, 45, "1_ -_ 4_ -_ 5_ -_ 6_ 7_ | 8_ -_ 7_ -_ 6:2 | 1_ -_ 4_ -_ 5_ -_ 6_ 7_ | 8 4 1:2", "8_ -_ 9_ -_ 8_ -_ 6_ 4_ | 1'_ -_ 9'_ -_ 1' -:1 | 6_ 7_ 8_ -_ 4_ -_ 5_ 6_ | 1:2 -:2".replace("9'_", "9_"), [33, 33, 33, 28], [38, 33, 38, 33], fagot, 'khong', 'rinh', 'abAB', pizz, bs=im, up=0, up2=12, hop='5', them=lambda s, i, b, h, ro: [s.note(pizz, r + (0 if j % 2 == 0 else 7) + 12, b + k * 4 + j, .3, .4, -.2) for k, r in enumerate(ro) for j in range(4)], rev=1.3, wet=.22, g=.62),
 24: lambda: bai(124, 132, MAJ, 62, M1, M1, doi_(C1, 2), doi_(C1, 2), huyt, 'khong', 'vui8', 'A', glock, bs=sub, up=12, up2=12, hop='M', them=chuoi(oom(bass, uke, .3, .2), chuongcuoi), rev=.9, wet=.14, g=.34),
}
def ve_(i):
    y = B[i](); assert np.isfinite(y).all(); os.makedirs('nhac', exist_ok=True); f = f'nhac/nhac{i:02d}.ogg'
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-18:TP=-1.5:LRA=11:linear=true', '-ar', str(SR), '-c:a', 'libvorbis', '-q:a', '5', f], input=y.tobytes(), check=True); return i, round(len(y) / SR, 2), round(float(np.abs(y[0] - y[-1]).max()), 3)
if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool(2) as p:
        for r in p.imap_unordered(ve_, [int(a) for a in sys.argv[1:]] or list(B)): print(*r, flush=True)
