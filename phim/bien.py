#!/usr/bin/env python3
"""Biên dịch kịch bản một tập → phim.json, phu-de.srt.  python3 phim/bien.py <thư mục tập> [--nhap]
Kịch bản kb.txt: xem phim/README.md. --nhap: chưa có giọng thì ước lượng thời lượng để dựng hình trước."""
import hashlib, json, re, sys
from pathlib import Path
import numpy as np
D = Path(sys.argv[1]); NHAP = '--nhap' in sys.argv; FPS = 24
GIONG = dict(KE='THA-001', HA='THA-001', CO='THA-002', BA='THA-003', BE='THA-004', QUAI='THA-005', MAY='THA-006', CU='THA-007', BAC='THA-008', ANH='THA-009', VAT='THA-010', TOA='THA-011', NHI='THA-012')
NHIP = dict(KE=5.2, HA=5.2, BA=4.2, QUAI=4.6); THIEU = []
NOI = dict(HA='ha', CO='cobanhmi', BA='banoi', BE='bena', CU='truongphuong', BAC='nongdan')
def so(x): return float(x)
def sotach(x): return [float(v) for v in x.split(',')]
tieng = lambda s: len(re.findall(r'\w+', s))
def doc_wav(p):
    import soundfile as sf; x, r = sf.read(p, dtype='float32'); return (x if x.ndim == 1 else x.mean(1)), r
def cum_cau(c):
    P = [p.strip() for p in re.findall(r'[^,.!?…:;]+[,.!?…:;"”]*', c) if p.strip()]; R = []
    for p in P:
        if R and len(R[-1]) + len(p) < 30 and not re.search(r'[.!?…]["”]?$', R[-1]): R[-1] += ' ' + p
        else: R.append(p)
    Q = []
    for p in R:  # cụm quá dài: bẻ đôi ở giữa
        while len(p) > 46:
            w = p.split(' '); k = next(i for i in range(1, len(w)) if len(' '.join(w[:i])) >= min(len(p) / 2, 38)); Q.append(' '.join(w[:k])); p = ' '.join(w[k:])
        Q.append(p)
    return Q
def moc_cum(P, d, x=None, r=0):
    N = [len(p) + (4 if re.search(r'[.!?…]["”]?$', p) else 2 if p[-1] in ',:;' else 0) for p in P]; T = np.cumsum([0] + N) / sum(N) * d; T = list(T)
    if x is not None and len(P) > 1:  # kéo mốc về chỗ ngưng thật trong giọng
        h = int(r * .02); e = np.array([np.abs(x[i:i + h]).max() for i in range(0, len(x) - h, h)]); im = e < e.max() * .06; L = []; i = 0
        while i < len(im):
            if im[i]:
                j = i
                while j < len(im) and im[j]: j += 1
                if j - i >= 4: L.append((i * .02, j * .02))
                i = j
            i += 1
        a = 0
        for i in range(1, len(P)):
            u = [(abs((p + q) / 2 - T[i]), q) for p, q in L if q > a + .3 and q < d - .2 and abs((p + q) / 2 - T[i]) < .8]
            if u and N[i - 1] > len(P[i - 1]): T[i] = min(u)[1] - .04
            T[i] = max(T[i], a + .3); a = T[i]
    return [(p, round(T[i], 2), round(T[i + 1], 2)) for i, p in enumerate(P)]
THEM = 0.
def bien(VB):
    H = {}; C = []; L = []; t = 0.; cho = []; ng = lambda b, d, v: round(b + (d * float(v[:-1]) / 100 if v.endswith('%') else float(v)), 3)
    def phat(d):  # đóng một nhịp: gán giờ cho mọi lệnh đang chờ
        nonlocal cho; s = C[-1]
        for k, a in cho: dat(s, k, a, t, d)
        cho = []
    def dat(s, k, a, b, d):
        off = 0; oo = [x for x in a if re.fullmatch(r'\+-?[\d.]+%?', x)]; a = [x for x in a if x not in oo]; t0 = ng(b, d, oo[0][1:]) if oo else b; kv = dict(x.split('=', 1) for x in a if re.match(r'^[a-z]+=', x)); a = [x for x in a if not re.match(r'^[a-z]+=', x)]
        if k == 'a' or k == 'q' or k == 'd':
            n, _, loai = a[0].partition(':'); m = {'t': t0, 'ng': k}; di = '~' in a; a = [x for x in a if x != '~']
            for x in a[1:]:
                if re.fullmatch(r'-?[\d.]+(,-?[\d.]+)*', x): m['p'] = sotach(x)
                else: m['act'] = x
            if di: m['di'] = round(float(kv.pop('di', 0)) or max(.4, b + d - t0), 2)
            if 'vk' in kv: v = kv.pop('vk').split(':'); m['vk'] = [int(v[0]), float(v[1]) if len(v) > 1 else .85]
            m.update(kv); s['nv'].setdefault(n, {'loai': loai or n, 'moc': []})['moc'].append(m)
        elif k == 'dam':
            n = int(a[0]) if a[0].isdigit() else None
            if n:
                x, z, w = sotach(a[1]); s['dam'] = n; g = int(kv.get('tu', 0))
                for i in range(n): dat(s, 'a', [f'dam{i}:dan{(g + i * 3) % 16}', f'{x + (i / max(1, n - 1) - .5) * w:.2f},{z - (i % 2) * .5:.2f},{-(i / max(1, n - 1) - .5) * .8:.2f}', *(a[2:])], t0, d)
            else:
                for i in range(s['dam']): dat(s, 'a', [f'dam{i}', *a], t0, d)
        elif k == 'f': s['fx'].append({'k': a[0], 'p': sotach(a[1]) if len(a) > 1 else [0, 0, 0, 1], 't': t0, 'd': (round(b + d - t0, 2) if a[2] == 'het' else float(a[2])) if len(a) > 2 else None, **kv, **({'canh': 1} if 'canh' in a else {})})
        elif k == 's': s_ = {'k': a[0], 't': t0, 'g': float(a[1]) if len(a) > 1 else .5}; len(a) > 2 and s_.update(d=float(a[2])); SFX.append(s_)
        elif k == 'c': s['cam'].append({'t': t0, 'k': a[0], 'a': a[1:], **{q: float(v) for q, v in kv.items()}})
        elif k == 't': TH.append({'t': t0, 'k': a[0], 'chu': ' '.join(a[1:]).replace('_', ' '), **{q: v for q, v in kv.items()}, 'n': d})
        elif k == 'r': s['rung'].append([t0, float(a[0]) if a else 1.])
        elif k == 'nhac': NH.append({'t': t0, 'k': a[0], 'g': float(a[1]) if len(a) > 1 else .5})
        else: raise SystemExit(f'lệnh lạ: {k} {a}')
    SFX, TH, NH = [], [], []
    for i, d in enumerate(VB.split('\n')):
        d = d.strip()
        if not d or d.startswith('//'): continue
        try:
            if not C and re.match(r'^[a-z_]+: ', d): k, v = d.split(': ', 1); H[k] = v; continue
            if d.startswith('# '):
                if C: assert not cho or all(k in 'sf' for k, _ in cho), 'lệnh thừa cuối cảnh'; phat(0); C[-1]['t1'] = t
                a = d[2:].split(); kv = dict(x.split('=', 1) for x in a[1:] if '=' in x); C.append({'nen': a[0], 'gio': kv.get('gio'), 'cc': int(kv.get('cc', len(C) % 5)), 't0': t, 'nv': {}, 'fx': [], 'cam': [], 'rung': []}); 
                if 'nhac' in kv: NH.append({'t': t, 'k': kv['nhac'].split(':')[0], 'g': float((kv['nhac'].split(':') + ['.5'])[1])})
                t += .3; continue
            m = re.match(r'^([A-Z]+)(?:@(\w+))?(?:\{([\d.]+)\})?: (.+)$', d)
            if m:
                ai, dich, nghi, chu = m.groups(); j = len(L) + 1; mid = hashlib.md5((GIONG[ai] + '|' + chu).encode()).hexdigest()[:10]; w = D / f'giong/{mid}.wav'; x = None; r = 0
                if w.exists() and not NHAP: x, r = doc_wav(w); g = len(x) / r
                else: g = tieng(chu) / NHIP.get(ai, 5) + .2; THIEU.append(mid)
                nghi = float(nghi or .24) + THEM; phat_t = t; q = {'id': mid, 't': round(t, 3), 'd': round(g, 3), 'ai': ai, 'noi': dich or NOI.get(ai), 'chu': chu, 'cum': moc_cum(cum_cau(chu), g, x, r)}
                if x is not None: h = int(r / FPS); e = np.array([np.sqrt((x[i:i + h] ** 2).mean()) for i in range(0, len(x), h)]); q['mieng'] = [round(float(min(1, v / np.percentile(e, 88))), 2) for v in e]
                else: q['mieng'] = [round(.5 + .45 * np.sin(i * 1.9) * np.sin(i * .7), 2) for i in range(int(g * FPS))]
                L.append(q); phat(g); t = round(t + g + nghi, 3); continue
            if re.match(r'^- [\d.]+', d): g = float(d[2:]); phat(g); t = round(t + g, 3); continue
            k, *a = d.split(); cho.append((k, a))
        except Exception as e: raise SystemExit(f'dòng {i + 1}: {d}\n  {type(e).__name__}: {e}')
    phat(0); C[-1]['t1'] = t
    if not H: return C[0]
    J = {'so': int(H['tap']), 'ten': H['ten'], 'vk': int(H.get('vk', H['tap'])), 'bia': H.get('bia', ''), 'biacanh': H.get('bia_canh'), 'biamau': H.get('bia_mau'), 'dur': round(t, 2), 'canh': C, 'loi': L, 'the': TH, 'sfx': SFX, 'nhac': NH, 'meta': H}
    return J
KB, _, BIA = (D / 'kb.txt').read_text('utf8').partition('\n#! '); J = bien(KB)
if not 151.5 <= J['dur'] <= 174 and len(J['loi']) > 20:  # Shorts dài 2:30–2:55: nới hoặc siết quãng nghỉ giữa các câu
    THEM = max(-.12, min(.5, ((152.5 if J['dur'] < 151.5 else 173) - J['dur']) / len(J['loi']))); THIEU.clear(); J = bien(KB)
if BIA: q = THEM; THEM = 0.; J['canhbia'] = bien('# ' + BIA); THEM = q
(D / 'phim.json').write_text(json.dumps(J, ensure_ascii=False), 'utf8')
# soát mã: người nói, máy quay, đạo cụ… có thật trong cảnh không (bắt lỗi trước khi vẽ)
MA = json.loads((Path(__file__).parent / 'ma.json').read_text('utf8')); LOIMA = []
for c in J['canh']:
    ten = f"cảnh {c['nen']} {c['t0']:.0f}s"; co = {n: min(m['t'] for m in v['moc'] if 'p' in m) if any('p' in m for m in v['moc']) else 9e9 for n, v in c['nv'].items()}
    if c['nen'] not in MA['tp'] + MA['cn']: LOIMA.append(f"{ten}: không có bối cảnh")
    for n, v in c['nv'].items():
        k = v['moc'][0]['ng']; l = v['loai']; ok = re.fullmatch(r'dan\d+', l) or l in MA['nv'] if k == 'a' else l in MA['qu'] if k == 'q' else l in MA['dc'] or re.fullmatch(r'vk\d+', l)
        if not ok: LOIMA.append(f'{ten}: {k} {l} không có trong kho')
        if co[n] > 1e9: LOIMA.append(f'{ten}: {n} chưa có chỗ đứng')
        LOIMA += [f"{ten}: động tác {m['act']} lạ" for m in v['moc'] if k == 'a' and m.get('act') and m['act'] not in MA['dt']]
    LOIMA += [f"{ten}: hiệu ứng {f['k']} lạ" for f in c['fx'] if f['k'] not in MA['hu']] + [f"{ten}: hiệu ứng {f['k']} có hình người mẫu, đừng dùng" for f in c['fx'] if f['k'] in 'suong bongtoi hutmau rungdat trongluc dongbang hoada phanthan lapghep voBang'.split()]
    for m in c['cam']:
        if m['k'] in ('nhom', 'mat', 'can', 'vua', 'thap', 'cao'): LOIMA += [f"{ten}: máy quay tìm {x}" for x in m['a'] if x not in co or co[x] > m['t'] + .01]
    LOIMA += [f"{ten}: người nói {l['noi']} không có ({l['chu'][:20]})" for l in J['loi'] if c['t0'] <= l['t'] < c['t1'] and l['noi'] and (l['noi'] not in co or co[l['noi']] > l['t'] + .01) and l['ai'] != 'KE']
LOIMA += [f"tiếng {x['k']} lạ" for x in J['sfx'] if x['k'] not in MA['sd']] + [f"nhạc {x['k']} lạ" for x in J['nhac'] if x['k'] not in MA['nh']]
if LOIMA: print('  ⚠ ' + '\n  ⚠ '.join(dict.fromkeys(LOIMA)))
(D / 'loi.json').write_text(json.dumps([{'id': l['id'], 'giong': GIONG[l['ai']], 'chu': l['chu']} for l in J['loi']], ensure_ascii=False, indent=0), 'utf8')
g = lambda s: f'{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{int(s % 60):02d},{int(round(s % 1 * 1000)) % 1000:03d}'
K = [(l['t'] + a, l['t'] + b, p) for l in J['loi'] for p, a, b in l['cum']]
(D / 'phu-de.srt').write_text('\n'.join(f'{i + 1}\n{g(a)} --> {g(min(b, K[i + 1][0] if i + 1 < len(K) else b))}\n{p}\n' for i, (a, b, p) in enumerate(K)), 'utf8')
print(f"tập {J['so']}: {J['dur']} giây, {len(J['canh'])} cảnh, {len(J['loi'])} câu, {sum(tieng(l['chu']) for l in J['loi'])} tiếng, lời chiếm {sum(l['d'] for l in J['loi']) / J['dur']:.0%}{f' · còn {len(THIEU)} câu chưa đọc' if THIEU else ''}")
