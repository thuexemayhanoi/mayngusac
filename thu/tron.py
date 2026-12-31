#!/usr/bin/env python3
"""Trộn tiếng cho phim thử: giọng + nhạc (tự hạ khi có giọng) + tiếng động. python3 thu/tron.py <thư mục giọng> <ra.wav>"""
import sys, subprocess, numpy as np, os; SR = 48000; G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def doc(p, k=2): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', str(k), '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, k).copy()
D = 27.6; n = int(D * SR); giong, nhac, dong = (np.zeros((n, 2), np.float32) for _ in range(3))
def dat(o, y, t, g=1., d=None):
    i = int(t * SR); y = y[:n - i] if d is None else y[:min(n - i, int(d * SR))].copy(); f = min(len(y) // 2, int(.25 * SR)); d and np.multiply(y[-f:], np.linspace(1, 0, f)[:, None], out=y[-f:]); o[i:i + len(y)] += y * g
for i, t in enumerate((.4, 3.3, 7.6, 12.6, 15.65, 20.9)): dat(giong, doc(f'{sys.argv[1]}/m{i + 1}.wav'), t)
N = lambda k: doc(f'{G}/am-thanh/nhac/{k}.ogg'); F = lambda k: doc(f'{G}/am-thanh/tieng-dong/{k}.ogg')
dat(nhac, N('modau1'), 0, .5, 7.5); dat(nhac, N('rinh1'), 7.3, .55, 5.2); dat(nhac, N('phovui2'), 12.4, .45, 3.2); dat(nhac, N('leothang2'), 15.4, .4, 2.6); dat(nhac, N('tran1')[int(6.86 * SR):], 17.95, .55, 2.8); dat(nhac, N('ketam3')[int(7.87 * SR):], 20.6, .55, 7)
for k, t, g in (('bua-vung', .1, .5), ('phep-lap', .5, .25), ('haihuoc-dap', .42, .4), ('gio-nhe', 2.7, .5), ('bua-go', 3.4, .3), ('haihuoc-treo', 4.2, .25), ('da-lan', 3.3, .2), ('haihuoc-boing', 6.6, .35), ('set-xa', 7.6, .5), ('quai-may_doa', 9.0, .5), ('gio-manh', 9.2, .35), ('nuoc-bong', 9.4, .4), ('haihuoc-pop', 12.7, .4), ('nguoi-nac', 15.0, .3), ('haihuoc-xi', 16.0, .15), ('bua-vung', 17.2, .7), ('set-gan', 17.93, .85), ('bua-trong', 17.95, .8), ('no-may', 18.5, .6), ('quai-may_thua', 18.35, .45), ('phep-tung', 19.0, .3), ('dam-reo', 20.8, .45), ('no-nho', 21.9, .4), ('haihuoc-tada', 21.8, .3), ('ban-lientuc', 22.4, .22), ('dam-reo', 24.2, .35), ('haihuoc-pop', 25.3, .4), ('phep-hoi', 25.4, .35)): dat(dong, F(k), t, g, 3.4 if k.startswith(('gio', 'set-xa')) else None)
e = np.abs(giong).max(1); w = int(.12 * SR); e = np.convolve(e, np.ones(w) / w, 'same'); h = 1 - .62 * np.clip(e / .05, 0, 1); h = np.convolve(h, np.ones(w) / w, 'same')[:, None]
y = giong * 1.0 + nhac * h * .62 + dong * (.45 + .55 * h) * .8
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '48000', sys.argv[2]], input=y.astype(np.float32).tobytes(), check=True)
print('giọng RMS', round(float(20 * np.log10(np.sqrt((giong[giong.any(1)] ** 2).mean()))), 1), 'nền dưới giọng', round(float(20 * np.log10(np.sqrt(((nhac * h * .62 + dong * (.45 + .55 * h) * .8)[e > .03] ** 2).mean()))), 1))
