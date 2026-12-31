#!/usr/bin/env python3
"""27 bản nhạc nền tự sáng tác cho Thu Hà, tổng hợp 100% bằng code. Lặp liền mạch.
Dùng: python3 am-thanh/nhac.py [tên …]   → am-thanh/nhac/<tên>.ogg (48 kHz stereo)
Chủ đề Thu Hà (motif 5 nốt 1 2 4 5 1') trở lại ở mở đầu, trận đánh, trùm cuối và kết ấm để cả series có một nét nhạc riêng."""
import sys, os, subprocess, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nhac_cu as N; from nhac_cu import *
def saw(m, d, s=0, cut=2600, dk=5):   # dây điện tử gảy, 3 lớp lệch
    n = int((d + .12) * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for dt in (-.09, 0, .08): ph = (hz(m + dt) * t + dt) % 1; y += 2 * ph - 1
    lo, hi = filt(y, cut), filt(y, min(12000, cut * 3)); e = np.exp(-t * dk); return (lo * (1 - e) + hi * e) * adsr(n, .004, .1, .7, .15) * .22
def pluck8(m, d, s=0): n = int(.45 * SR); t = np.arange(n) / SR; f = hz(m); y = np.sign(np.sin(2 * PI * f * t)) * .5 + np.sin(2 * PI * f * t); return filt(y, 5200) * np.exp(-t * 9) * adsr(n, .002, .1) * .5
def lead(m, d, s=0):   # sáo điện tử: vuông mềm, rung nhẹ
    n = int((d + .08) * SR); t = np.arange(n) / SR; p = m + .16 * np.sin(2 * PI * 5.6 * t) * np.clip((t - .15) / .25, 0, 1) - .5 * np.exp(-t / .02); ph = 2 * PI * np.cumsum(hz(p)) / SR; y = sum(np.sin(k * ph) / k for k in (1, 3, 5, 7)) + .4 * np.sin(2 * ph); return filt(y, 4800) * adsr(n, .012, .08, .82, .1) * .42
def sub(m, d, s=0): n = int((d + .06) * SR); t = np.arange(n) / SR; f = hz(m); return np.tanh(2.2 * np.sin(2 * PI * f * t) + .5 * np.sin(4 * PI * f * t)) * adsr(n, .005, .06, .85) * .8
def theremin(m, d, s=0, frm=None):
    n = int((d + .15) * SR); t = np.arange(n) / SR; p = np.full(n, float(m)); frm is not None and np.add(p, (frm - m) * np.clip(1 - t / (d * .4), 0, 1) ** 2, out=p); p += .3 * np.sin(2 * PI * 6 * t); ph = 2 * PI * np.cumsum(hz(p)) / SR; return (np.sin(ph) + .18 * np.sin(2 * ph)) * adsr(n, .08, .15, .9) * .7
PERC.update({'kick': lambda s: np.tanh(1.6 * drum(52, 7.5, 1.9, .12, (1000, 5000), .5, s)), 'snare': lambda s: drum(190, 18, .3, .2, (900, 6000), .35, s) * .6 + filt(nz(int(.35 * SR), s), [1500, 9000], 'band', 1) * np.exp(-T(.35) * 17) * .8, 'hat': lambda s: filt(nz(4200, s), [7000, 15000], 'band', 1) * np.exp(-np.arange(4200) / 620) * .7, 'hatmo': lambda s: filt(nz(15000, s), [6500, 15000], 'band', 1) * np.exp(-np.arange(15000) / 4200) * .5,
             'clap': lambda s: filt(nz(int(.3 * SR), s), [900, 5000], 'band', 1) * (np.exp(-T(.3) * 26) + sum(np.exp(-np.abs(T(.3) - q) * 700) for q in (.0, .012, .024))) * .5, 'tac': lambda s: bell(91, 0, 0, ((1, 1, 60), (1.7, .5, 90)))[:6000] * .7})
KIT = {   # mỗi bộ gõ: [(tiếng, mẫu, bước, to, trái-phải)] — 'nhe' và 'manh'
 'pho': {'nhe': [('com', 'X..xX.o.', .5, .3, -.2), ('senh', 'o.x.o.x.', .5, .14, .5)], 'manh': [('kick', 'X...x...', .5, .5, 0), ('com', 'X..xX.xo', .5, .34, -.2), ('comcao', '..x...xx', .5, .24, .1), ('senh', 'oxxxoxxx', .5, .13, .5), ('clap', '..x...x.', .5, .16, .2)]},
 'vui8': {'nhe': [('kick', 'x.......', .5, .4, 0), ('hat', '..x...x.', .5, .2, .3), ('mo', 'x..x..x.', .5, .13, -.4)], 'manh': [('kick', 'X..xX...', .5, .55, 0), ('clap', '..X...X.', .5, .28, .1), ('hat', 'xoxoxoxo', .5, .2, .3), ('mo', 'x..x..x.', .5, .14, -.4)]},
 'rinh': {'nhe': [('mo', 'x.......', .5, .2, -.4), ('tac', '....x...', .5, .12, .4)], 'manh': [('mo', 'x..x....', .5, .22, -.4), ('tac', '....x..x', .5, .14, .4), ('dai', 'x.......', .5, .3, 0), ('lac', '..x...x.', .5, .14, .2)]},
 'tran': {'nhe': [('dai', 'X.....x.', .5, .45, 0), ('chau', '...x...x', .5, .28, -.3)], 'manh': [('dai', 'X..x..X.X..x.xX.', .25, .55, 0), ('chau', '..x...x...x..xxx', .25, .34, -.3), ('kick', 'X...X...X...X...', .25, .42, 0), ('snare', '....X.......X..o', .25, .3, .1), ('senh', 'x.x.x.x.x.x.x.x.', .25, .13, .5)]},
 'dien': {'nhe': [('kick', 'X.......', .5, .4, 0), ('hat', '.x.x.x.x', .5, .14, .3)], 'manh': [('kick', 'X..x..x.X..x....', .25, .55, 0), ('snare', '....X.......X...', .25, .34, .05), ('hat', 'xoxoxoxoxoxoxoxo', .25, .16, .3), ('hatmo', '..............x.', .25, .2, -.2)]},
 'leo': {'nhe': [('chau', 'x...x...', .5, .3, -.2)], 'manh': [('chau', 'xoxoxoxo', .25, .36, -.2), ('kick', 'X...', .25, .45, 0), ('comcao', '..xx', .25, .2, .3), ('hat', 'xx', .25, .12, .2)]},
 'khong': {'nhe': [], 'manh': []},
 'hoi': {'nhe': [('trongcom', '', .5, 0, 0)], 'manh': [('dai', 'X.xXX.x.', .5, .42, 0), ('com', 'X.xxX.xx', .5, .32, -.2), ('chum', 'x...x...', .5, .12, .3), ('tangsau', '.x.x.xxx', .5, .16, .4)]},
}
def bai(seed, bpm, sc, R, A, B, rA, rB, ld, dem='arp', kit='pho', form='aAbB', ld2=None, bs=bass, rev=1.6, wet=.22, g=.28, up=0, up2=0, them=None, hop='5', swing=0, dyn=None, pd=None):
    """form: chữ thường = nhẹ, chữ hoa = mạnh, '-' = câu nghỉ chỉ có đệm. rA/rB: 4 nốt trầm, mỗi nốt 4 phách."""
    s = Song(bpm, 16 * len(form), seed, rev, wet, swing); s.dyn = dyn or [.78 if c.islower() or c == '-' else 1 for c in form]
    for m in (A, B): L = mel(m, sc, R)[1]; assert abs(L - 16) < 1e-6, (seed, m, L)
    for i, c in enumerate(form):
        b = i * 16; M = {'a': A, 'b': B}.get(c.lower()); ro = rB if c.lower() == 'b' else rA; hvy = c.isupper()
        if M:
            sl = {'slide': 1} if ld in (nhi, viol, bow, bau, theremin) else {'grace': 2} if ld in (sao, dizi, shaku, ney) else {}
            line(s, ld, M, sc, R + up, b, g, -.12, **sl)
            if ld2 and (hvy or i % 2): line(s, ld2, M, sc, R + up2, b, g * .62, .3)
        for k, r in enumerate(ro):
            T3 = {'5': [12, 19, 24], 'M': [12, 16, 19, 24], 'm': [12, 15, 19, 24], 'd': [12, 15, 18, 24], '4': [12, 17, 19, 24]}[hop if len(hop) == 1 else hop[k]]; ch = [r + q for q in T3]; b4 = b + k * 4
            if bs is sub: [s.note(sub, r, b4 + j, .42, .3) for j in ((0, 1.5, 3) if hvy else (0,))]
            else: s.note(bs, r, b4, 1.5, .4); hvy and s.note(bs, r + 7, b4 + 2, 1.2, .28); hvy and s.note(bs, r, b4 + 3.5, .5, .22)
            if dem == 'arp': arp(s, trung if pd is None else pd, [[q + 12 for q in ch]], b4, 4, [0, 1, 2, 1, 0, 2, 1, 2], .5, .15, .4)
            elif dem == 'arp16': arp(s, pd or pluck8, [[q + 12 for q in ch]], b4, 4, [0, 2, 1, 3, 2, 1, 4, 2] if hvy else [0, None, 1, None, 2, None, 1, None], .25, .1, .4, .3)
            elif dem == 'stac': [s.note(stac, [ch[0], ch[-1], ch[1], ch[-1]][j % 4], b4 + j * .5, .3, .24 if j % 2 == 0 else .15, -.2) for j in range(8)]
            elif dem == 'pizz': [s.note(pizz, ch[j % len(ch)] + 12, b4 + j, .4, .3, .25) for j in range(4)]
            elif dem == 'saw': [s.note(saw, ch[0] if j % 3 else ch[-1], b4 + j * .5, .32, .3 if j % 2 == 0 else .2, .1) for j in range(8)]
            elif dem == 'ong': chd(s, accord, [ch], b4, 4, .3)
            if dem == 'pad' or hvy: chd(s, pad, [ch], b4, 4, .1 if dem != 'pad' else .15)
        for p, txt, st, v, pn in KIT[kit]['manh' if hvy else 'nhe']:
            if txt: n = len(txt) * st; s.pat(p, txt, b, int(16 / n), st, v, pn)
        if hvy: s.hit('chum', b, .16, .3)
        if i and hvy and not form[i - 1].isupper(): [s.hit('chau', b - 1 + j * .25, .18 + j * .07) for j in range(4)]
        them and them(s, i, b, hvy, ro)
    return s.out()
def cong(s, i, b, h, ro): i % 2 == 0 and s.hit('cong', b, .3)
def hop_ca(s, i, b, h, ro): h and [chd(s, choir, [[r + 24, r + 31, r + 36]], b + k * 4, 4, .14) for k, r in enumerate(ro)]
def cong_ca(*a): cong(*a); hop_ca(*a)
def tim(s, i, b, h, ro): [s.hit('dai', b + k * 2 + q, .34 if q == 0 else .22) for k in range(8) for q in (0, .4)]
def leodan(s, i, b, h, ro): [s.note(stac, 50 + i * 2 + (j % 4) * (1 if j % 2 else 3), b + j * .25, .15, .06 + j / 64 * .12, .3 if j % 2 else -.3) for j in range(64)]
def lenday(s, i, b, h, ro): [s.hit('chau', b + 8 + j * .25, .06 + j / 32 * .3) for j in range(32)]
def chuongg(s, i, b, h, ro): [s.note(celesta, ro[k] + 36 + q, b + k * 4 + j * 1.5, 1, .1, .35) for k in range(4) for j, q in enumerate((0, 7))]
D4 = [38, 43, 45, 38]; D5 = [38, 45, 43, 38]
B = {
 'modau1': lambda: bai(1, 128, BAC, 62, "1_ 2_ 3 4 1' | 5_ 4_ 3_ 4_ 2:2 | 1_ 2_ 3 4 2' | 1'_ 5_ 4_ 5_ 1':2", "3' 2'_ 1'_ 2' 5 | 1'_ 5_ 4 3:2 | 2_ 3_ 4_ 5_ 1'_ 5_ 4 | 5 2' 1':2", D4, [43, 45, 38, 45], sao, 'arp', 'pho', 'aABA', nguyet, up=12, pd=pluck8, rev=1.2),
 'modau2': lambda: bai(2, 140, CUNG, 60, "1' 5_ 6_ 5 3 | 2_ 3_ 5 1:2 | 1' 5_ 6_ 1' 2' | 3'_ 2'_ 1'_ 6_ 1':2".replace('6', '4').replace('5', '4'), "3 3_ 4_ 5 3 | 2 2_ 3_ 4:2 | 5 4_ 3_ 2 3 | 1_ 2_ 3_ 5_ 1':2", [36, 41, 43, 36], [45, 41, 43, 43], lead, 'saw', 'vui8', 'aABA', trung, bs=sub, up=12, up2=12, hop='M', rev=.9, wet=.16),
 'modau3': lambda: bai(3, 118, NAM, 64, "1 3_ 4_ 5:2 | 4_ 3_ 4 1:2 | 1 3_ 4_ 5 1' | 5_ 4_ 3_ 2_ 1:2", "1' 2'_ 1'_ 5:2 | 4_ 5_ 1' 4:2 | 3_ 4_ 5_ 4_ 3 1 | 2_ 3_ 2_ 1_ 1:2", [40, 45, 47, 40], [36, 38, 40, 40], tranh, 'stac', 'tran', 'aABA', nhi, up2=12, them=cong, rev=1.5, g=.34),
 'modau4': lambda: bai(4, 132, MAJ, 60, "5_ 5_ 1' 5_ 4_ 3 | 4_ 3_ 2_ 3_ 1:2 | 5_ 5_ 1' 2' 3' | 2'_ 1'_ 7_ 2'_ 1':2", "6 6_ 5_ 4 6 | 5 5_ 4_ 3:2 | 4_ 5_ 6 5_ 4_ 3 | 2 5 1:2", [36, 41, 36, 43], [41, 36, 41, 43], marimba, 'pizz', 'vui8', 'aABA', sao, up=12, up2=12, hop='M', rev=1, wet=.18, g=.4),
 'phovui1': lambda: bai(5, 108, BAC, 60, "4_ 5_ 1' 5_ 4_ 3 | 2 3_ 4_ 2:2 | 4_ 5_ 1' 2'_ 1'_ 5 | 4_ 3_ 2_ 3_ 1:2", "1' 1'_ 5_ 4 5 | 3_ 4_ 3_ 2_ 1:2 | 2 4 5_ 4_ 5_ 1'_ | 5 4_ 3_ 1:2", [36, 41, 43, 36], [41, 36, 43, 36], sao, 'arp', 'pho', 'aAbBaA', nguyet, up=12, rev=1.2),
 'phovui2': lambda: bai(6, 116, CUNG, 65, "3_ 3_ 5 3_ 2_ 1 | 2_ 3_ 2_ 1_ 4,:2 | 3_ 3_ 5 1' 5 | 3_ 2_ 1_ 2_ 1:2".replace('5', '4'), "1' 1'_ 4_ 3:2 | 4 4_ 3_ 2:2 | 3_ 2_ 1_ 2_ 3 4 | 2 3_ 2_ 1:2", [41, 46, 48, 41], [38, 43, 48, 41], accord, 'pizz', 'vui8', 'aAbBaA', fagot, up=0, up2=-12, hop='M', rev=.8, wet=.14, swing=.3, g=.6),
 'phovui3': lambda: bai(7, 96, NAM, 57, "5 4_ 5_ 1':2 | 5_ 4_ 3 1:2 | 3 4_ 5_ 4 3 | 2_ 3_ 2_ 1_ 1:2", "1'_ 2'_ 1' 5:2 | 4_ 5_ 4 3:2 | 1_ 3_ 4 5_ 4_ 3 | 4 2 1:2", [33, 38, 40, 33], [36, 38, 40, 33], nguyet, 'arp', 'pho', 'abABaA', sao, up=12, up2=24, rev=1.4, g=.36, pd=pizz),
 'rinh1': lambda: bai(8, 88, HAR, 57, "1 -_ 3_ 2 -_ 1_ | 7,:1.5 1_ -:2 | 1 -_ 3_ 5 -_ 4_ | 3:1.5 2_ -:2", "6 -_ 5_ 4 -_ 3_ | 2:1.5 3_ -:2 | 5_ -_ 4_ -_ 3_ -_ 2_ -_ | 1 -:3", [33, 33, 38, 40], [41, 38, 40, 33], pizz, 'khong', 'rinh', 'abaA', fagot, up=12, hop='m', them=tim, rev=2, wet=.3, g=.5),
 'rinh2': lambda: bai(9, 76, PHR, 52, "1:3 2 | 1:2 -:2 | 4:3 3 | 2:2 -:2", "5:3 6 | 5:2 -:2 | 4:2 2:2 | 1:4", [28, 29, 33, 28], [28, 33, 29, 28], shaku, 'pad', 'rinh', 'abAB', bow, up=12, them=chuongg, hop='4', rev=2.8, wet=.4),
 'leothang1': lambda: bai(10, 126, NAM, 62, "1 1_ 3_ 1 4 | 1 1_ 3_ 5:2 | 1' 1'_ 5_ 4 5 | 4_ 3_ 2_ 3_ 1:2", "3 3_ 4_ 5 3 | 4 4_ 5_ 1':2 | 5 5_ 1'_ 2' 1' | 2'_ 2'_ 2'_ 2'_ 3':2", [38, 38, 41, 43], [41, 43, 45, 45], stac, 'stac', 'leo', 'abAB', horn, up=12, them=leodan, rev=1.2, g=.4, dyn=[.55, .7, .86, 1]),
 'leothang2': lambda: bai(11, 134, MIN, 57, "1_ 2_ 3_ 1_ 2 5 | 3_ 4_ 5_ 3_ 4:2 | 5_ 6_ 5_ 4_ 5 1' | 7_ 6_ 5_ 7_ 5:2", "1'_ 7_ 1'_ 2'_ 3':2 | 2'_ 1'_ 2'_ 3'_ 4':2 | 3' 2' 1' 7 | 5'_ 5'_ 5'_ 5'_ 5':2", [33, 36, 38, 40], [41, 38, 41, 40], pluck8, 'saw', 'dien', 'abAB', lead, bs=sub, up=12, up2=12, hop='5', them=lenday, rev=1, wet=.16, g=.42, dyn=[.55, .72, .88, 1]),
 'leothang3': lambda: bai(12, 112, HIJ, 62, "1 2_ 3_ 2 1 | 3_ 4_ 5 4:2 | 5 6_ 5_ 4 3 | 4_ 3_ 2_ 3_ 1:2", "5_ 5_ 6 5:2 | 7_ 6_ 5_ 6_ 5:2 | 1'_ 7_ 6_ 5_ 4 3 | 2 2 1:2", [38, 39, 43, 38], [43, 39, 43, 38], oud, 'arp', 'hoi', 'abAB', dizi, up2=12, them=lenday, rev=1.3, g=.42, dyn=[.6, .75, .9, 1], pd=pizz),
 'tran1': lambda: bai(13, 140, BAC, 62, "1_ 2_ 3 4 1' | 4 5_ 4_ 3 2 | 1_ 2_ 3 4 2' | 1':2 5:2", "3':2 2' 1' | 2':2 5:2 | 1' 5_ 4_ 5 3 | 4 5 1':2", [38, 36, 41, 43], [41, 43, 38, 38], horn, 'stac', 'tran', 'aABAB', nhi, up2=12, them=cong_ca, rev=1.6, g=.34),
 'tran2': lambda: bai(14, 150, NAM, 57, "1'_ 5_ 4_ 5_ 1' 5 | 4_ 3_ 4_ 5_ 4:2 | 3_ 4_ 5_ 1'_ 2' 1' | 5_ 4_ 3_ 4_ 1:2", "1'_ 1'_ 3' 2' 1' | 5_ 5_ 2' 1' 5 | 4 5_ 1'_ 5 4 | 3 5 1':2", [33, 36, 31, 33], [41, 36, 43, 33], lead, 'saw', 'dien', 'aABAB', tranh, bs=sub, up=12, up2=12, them=hop_ca, rev=1, wet=.18, g=.34),
 'tran3': lambda: bai(15, 124, HAR, 62, "1:1.5 2_ 3 1 | 5 4_ 3_ 2:2 | 6:1.5 5_ 4 6 | 5 7 1':2", "1'_ 7_ 1'_ 2'_ 3' 1' | 7_ 6_ 7_ 1'_ 7:2 | 4'_ 3'_ 2'_ 1'_ 7 2' | 1':4", [38, 43, 46, 45], [38, 45, 43, 38], viol, 'stac', 'tran', 'aABAB', horn, up=12, hop='m', them=cong, rev=1.8, wet=.26),
 'tran4': lambda: bai(16, 132, BAC, 57, "4_ 4_ 5_ 4_ 3 1 | 2_ 2_ 3_ 2_ 4:2 | 4_ 5_ 1'_ 5_ 4 3 | 2 5 1:2", "1' 5 1'_ 2'_ 1' | 5_ 4_ 5_ 1'_ 5:2 | 3 4 5_ 1'_ 5_ 4_ | 3_ 2_ 1_ 2_ 1:2", [33, 31, 36, 40], [36, 38, 40, 33], dizi, 'arp', 'hoi', 'aABAB', nguyet, up=12, up2=0, them=cong, rev=1.3, pd=pizz),
 'vutru1': lambda: bai(17, 92, LYD, 57, "5:2 1':2 | 7:3 5 | 4:2 6:2 | 5:4", "3':2 2' 1' | 7:2 5:2 | 6:1.5 7_ 1' 2' | 3':4", [33, 40, 35, 33], [38, 35, 38, 40], theremin, 'arp16', 'dien', 'abAB', celesta, bs=sub, up=12, up2=12, hop='M', rev=3, wet=.42, g=.24),
 'vutru2': lambda: bai(18, 72, MAJ, 62, "1:3 5 | 6:2 5:2 | 4:3 6 | 5:4", "1':3 7 | 6:2 1':2 | 5:2 3:2 | 2:2 1:2", [38, 43, 36, 38], [43, 45, 40, 38], celesta, 'pad', 'khong', 'abab', choir, up=12, up2=0, hop='M', them=chuongg, rev=3.6, wet=.5, g=.3),
 'nguy1': lambda: bai(19, 104, HAR, 50, "1:2 2 1 | 7,:2 1:2 | 4:2 3 2 | 1:2 7,:2", "6:2 5 4 | 5:2 7:2 | 1' 7 6 5 | 7:4", [26, 26, 31, 33], [34, 33, 31, 33], horn, 'stac', 'leo', 'aAbB', bow, hop='d', them=tim, rev=2, wet=.3),
 'nguy2': lambda: bai(20, 146, PHR, 57, "1_ 1_ 2_ 1_ 4 2 | 1_ 1_ 2_ 1_ 5:2 | 6_ 5_ 4_ 5_ 4 2 | 1:4", "5_ 5_ 6_ 5_ 1' 6 | 5_ 5_ 6_ 5_ 2':2 | 1'_ 7_ 6_ 5_ 6 4 | 2:2 1:2", [33, 34, 31, 33], [33, 34, 31, 34], saw, 'saw', 'dien', 'aAbB', stac, bs=sub, up=12, up2=12, them=lenday, rev=1.1, wet=.2, g=.5),
 'lang1': lambda: bai(21, 66, NAM, 62, "5:2 4 5 | 1':3 5 | 4:2 3 2 | 1:4", "3:2 4 5 | 1':2 2' 1' | 5 4 3:2 | 1:4", [38, 34, 43, 38], [41, 38, 43, 38], bau, 'pad', 'khong', 'abab', tranh, up2=12, hop='5', rev=2.8, wet=.4, g=.36),
 'lang2': lambda: bai(22, 72, MIN, 57, "3:1.5 2_ 1:2 | 5:1.5 4_ 3:2 | 4 3 2 1 | 2:4", "6:1.5 5_ 4:2 | 5:1.5 3_ 1:2 | 2 3 4 2 | 1:4", [33, 36, 38, 40], [41, 36, 38, 33], viol, 'ong', 'khong', 'abab', harp, up=12, up2=12, hop='m', rev=2.4, wet=.34, g=.24),
 'ketam1': lambda: bai(23, 104, BAC, 62, "1_ 2_ 3 4 1' | 5_ 4_ 3_ 4_ 5:2 | 4_ 5_ 1' 2' 1' | 5_ 4_ 5_ 2'_ 1':2", "3':1.5 2'_ 1' 2' | 5:1.5 4_ 3:2 | 4 5 1' 5 | 2' 5 1':2", D4, [43, 41, 38, 45], sao, 'arp', 'pho', 'aABA', tranh, up=12, up2=12, them=chuongg, rev=1.7),
 'ketam2': lambda: bai(24, 88, MAJ, 65, "3 4_ 5_ 1':2 | 7_ 6_ 5 3:2 | 4 5_ 6_ 5 3 | 2 5 1:2", "6 6_ 7_ 1' 6 | 5 3 5:2 | 4_ 3_ 4_ 6_ 5 3 | 2:2 1:2", [41, 38, 46, 48], [38, 41, 46, 48], lyre, 'pad', 'pho', 'aAbB', viol, up=12, up2=0, hop=['M', 'm', 'M', 'M'], rev=1.8, wet=.28, g=.4),
 'ketam3': lambda: bai(25, 122, CUNG, 62, "4 4_ 3_ 4 1' | 2'_ 1'_ 4 3:2 | 2 3_ 4_ 1' 4 | 3_ 2_ 1_ 2_ 1:2", "1' 2' 3'_ 2'_ 1' | 4 1' 4:2 | 3_ 4_ 1'_ 4_ 3 2 | 1_ 2_ 4_ 2_ 1:2", [38, 43, 45, 38], [43, 38, 45, 38], reed, 'arp', 'hoi', 'aABA', nguyet, up=12, up2=0, rev=1.3, g=.26),
 'trungthu': lambda: bai(26, 114, CUNG, 60, "3_ 4_ 1' 4_ 3_ 2 | 3_ 2_ 1_ 2_ 3:2 | 4_ 1'_ 2' 1'_ 4_ 3 | 2_ 3_ 2_ 4,_ 1:2", "1'_ 1'_ 4 1'_ 2'_ 3' | 2'_ 1'_ 4_ 3_ 4:2 | 3 4_ 3_ 2_ 1_ 2 | 3_ 4_ 2_ 3_ 1:2", [36, 43, 41, 36], [45, 43, 41, 36], dizi, 'arp', 'hoi', 'aAbBaB', tranh, up=12, up2=12, them=chuongg, rev=1.5),
 'trumcuoi': lambda: bai(27, 144, NAM, 57, "1_ 1_ 1'_ 5_ 4 5 | 3_ 4_ 3_ 1_ 2:2 | 1_ 2_ 3 4 1' | 5:2 2':2", "1':2 5_ 1'_ 2' | 3':2 2' 1' | 4_ 5_ 1'_ 2'_ 3' 4' | 5':2 1':2", [33, 32, 36, 40], [41, 36, 43, 45], horn, 'stac', 'tran', 'aABABB', lead, bs=sub, up2=12, them=cong_ca, rev=2, wet=.26, g=.36, dyn=[.6, .85, .95, .85, 1, 1]),
}
TEN = {'modau': 'nh_modau', 'phovui': 'nh_vui', 'rinh': 'nh_ramlen', 'leothang': 'nh_leothang', 'tran': 'nh_tranhung', 'vutru': 'nh_vutru', 'nguy': 'nh_khungbo', 'lang': 'nh_buon', 'ketam': 'nh_ketam', 'trungthu': 'nh_trungthu', 'trumcuoi': 'nh_trum'}
if __name__ == '__main__':
    O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nhac'); os.makedirs(O, exist_ok=True); J = os.path.join(O, 'nhac.json'); D = json.load(open(J)) if os.path.exists(J) else {}
    for n in (sys.argv[1:] or B):
        y = B[n](); assert np.isfinite(y).all(); subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:linear=true', '-ar', str(SR), '-c:a', 'libvorbis', '-q:a', '4', f'{O}/{n}.ogg'], input=y.tobytes(), check=True)
        D[n] = {'nhom': TEN[re.sub(r'\d', '', n)], 'giay': round(len(y) / SR, 2), 'noi': round(float(np.abs(y[0] - y[-1]).max()), 4)}; print(n, D[n], flush=True); json.dump(D, open(J, 'w'), ensure_ascii=False, indent=1)
