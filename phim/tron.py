#!/usr/bin/env python3
"""Trộn tiếng một tập theo phim.json: giọng + nhạc (tự hạ khi có giọng) + tiếng động.  python3 phim/tron.py <thư mục tập> <ra.wav>"""
import json, subprocess, sys, numpy as np, os
SR = 48000; G = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = sys.argv[1]; J = json.load(open(D + '/phim.json')); n = int(J['dur'] * SR); K = {}
def doc(p):
    if p not in K: K[p] = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
    return K[p]
LAP = {k for k, v in json.load(open(f'{G}/am-thanh/tieng-dong/tieng-dong.json')).items() if isinstance(v, dict) and v.get('lap')}
giong, nhac, dong = (np.zeros((n, 2), np.float32) for _ in range(3))
def dat(o, y, t, g=1., d=None, vao=0., ra=.02, lap=False):
    i = max(0, int(t * SR)); m = min(n - i, int(d * SR) if d else len(y))
    if m <= 0: return
    if lap and m > len(y): y = np.tile(y, (m // len(y) + 1, 1))
    y = y[:m] * g; a, b = min(len(y) // 2, int(vao * SR)), min(len(y) // 2, int(ra * SR))
    if a: y[:a] *= np.linspace(0, 1, a)[:, None] ** .7
    if b: y[-b:] *= np.linspace(1, 0, b)[:, None] ** .7
    o[i:i + len(y)] += y
for l in J['loi']: dat(giong, doc(f"{D}/giong/{l['id']}.wav"), l['t'])
N = J['nhac']
for i, m in enumerate(N):
    t1 = N[i + 1]['t'] if i + 1 < len(N) else J['dur']; dat(nhac, doc(f"{G}/am-thanh/nhac/{m['k']}.ogg"), m['t'] - .15 * (i > 0), m['g'], t1 - m['t'] + .35, .05 if not i else .3, .35 if i + 1 < len(N) else 1.2, True)
for s in J['sfx']: dat(dong, doc(f"{G}/am-thanh/tieng-dong/{s['k']}.ogg"), s['t'], s['g'], s.get('d') or (4 if s['k'] in LAP else None), 0, .4 if s.get('d') or s['k'] in LAP else .02, s['k'] in LAP)
e = np.abs(giong).max(1); w = int(.12 * SR); q = np.ones(w) / w; e = np.convolve(e, q, 'same'); h = 1 - .62 * np.clip(e / .05, 0, 1); h = np.convolve(h, q, 'same')[:, None]
nen = nhac * h * .62 + dong * (.45 + .55 * h) * .8; y = giong + nen; f = lambda a: 20 * np.log10(np.sqrt((a ** 2).mean()) + 1e-9)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-af', 'loudnorm=I=-14:TP=-2:LRA=9', '-ar', '48000', sys.argv[2]], input=y.astype(np.float32).tobytes(), check=True)
print(f"giọng cao hơn nền {f(giong[e > .03]) - f(nen[e > .03]):.1f} dB")
