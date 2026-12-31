"""Đọc lời cho Thu Hà bằng bộ giọng lấy từ repo bong.
  VIENEU_DIR=<thư mục vieneu_tts.py> ~/.vieneu-tts/venv/bin/python giong/doc.py mau [THA-001 ...]     # đọc câu mẫu
  VIENEU_DIR=... ~/.vieneu-tts/venv/bin/python giong/doc.py doc loi.json <thư mục ra>                  # [{"id","giong","chu"}]
Mỗi câu đọc vài lần (đổi seed), máy nghe lại để chọn bản đúng lời nhất, rồi mới chỉnh cao độ, tốc độ và độ lớn."""
import json, os, subprocess, sys, tempfile
from pathlib import Path
import librosa, numpy as np, soundfile as sf
sys.path.insert(0, os.environ.get('VIENEU_DIR') or str(Path(__file__).resolve().parent.parent / 'cong-cu/vieneu/scripts'))
import audio_qa as aq, textproc as tp, vieneu_tts as vt
G = Path(__file__).resolve().parent; C = json.loads((G / 'giong.json').read_text('utf8')); SR = 48000
may = vt.Engine(os.environ.get('PREC', 'int8')); lex = tp.Lexicon.load(None); asr = vt.make_asr(type('A', (), dict(asr=True, asr_model=None, threads=0)))
dv = lambda v: v / np.linalg.norm(v); emb = lambda t: np.asarray(may.tts.get_preset_voice(t)['speaker_emb'], np.float32); _p = {}
def giong(g):
    if g['ma'] not in _p:
        v = dv(sum(w * dv(emb(t)) for t, w in g['pha'].items())); _p[g['ma']] = {'speaker_emb': v * np.linalg.norm(emb(g['nhip'])), 'codes': may.tts.get_preset_voice(g['nhip'])['codes']}
    return _p[g['ma']]
def f0(x):
    f, c, _ = librosa.pyin(librosa.resample(x, orig_sr=SR, target_sr=16000), fmin=120, fmax=600, sr=16000, frame_length=1024); f = f[c]
    return (float(np.median(f)), float(np.std(12 * np.log2(f / np.median(f))))) if len(f) else (0., 0.)
def cat(x):
    h = SR // 100; e = np.array([np.sqrt((x[i:i + h] ** 2).mean()) for i in range(0, len(x) - h, h)]); k = np.where(e > e.max() * .018)[0]
    return x[max(0, k[0] - 2) * h:(k[-1] + 7) * h]
def doc(g, chu, lan=4):
    noi = tp.to_spoken(chu, lex); tot = None
    for s in range(lan):
        np.random.seed(101 + s * 17); x = np.asarray(may.tts.infer(noi, voice=giong(g), apply_watermark=False, temperature=g['nhiet'], **({'phoneme_dict': lex.phoneme} if lex.phoneme else {})), np.float32); x = cat(x)
        sai = aq.cer(may.norm(noi), may.norm(tp.to_spoken(asr.transcribe(x, SR), lex))); td = tp.count_syllables(may.norm(noi)) / (len(x) / SR); m, dn = f0(x)
        diem = sai * 10 + max(0, 3.2 - td) + max(0, td - 6.2) - min(dn, 4) * .12
        if tot is None or diem < tot[0]: tot = (diem, x, dict(sai_loi=round(sai, 3), chu_giay=round(td, 2), seed=101 + s * 17))
        if sai < .02 and s >= 1: break
    x, kq = tot[1], tot[2]
    with tempfile.TemporaryDirectory() as t:
        a, b = t + '/a.wav', t + '/b.wav'; sf.write(a, x / np.abs(x).max() * .7, SR); r = g['cao']
        loc = [f'asetrate={int(SR * r)}', f'aresample={SR}:resampler=soxr' if 0 else f'aresample={SR}', f'atempo={g["nhanh"] / r:.4f}', 'highpass=f=95']
        if g.get('run'): loc.append('vibrato=f=5.2:d=0.09,tremolo=f=5.2:d=0.12')
        loc += ['equalizer=f=260:t=q:w=1:g=-1.5', 'equalizer=f=3400:t=q:w=1.2:g=2', 'highshelf=f=9000:g=1.5', 'deesser=i=0.3', 'acompressor=threshold=-22dB:ratio=2.6:attack=8:release=120:makeup=2', 'alimiter=limit=0.84']
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a, '-af', ','.join(loc), '-ar', str(SR), '-ac', '1', '-c:a', 'pcm_f32le', b], check=True); y, _ = sf.read(b, dtype='float32')
    import re
    p = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], input=y.tobytes(), capture_output=True).stderr.decode()
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', p)[-1]); y = y * 10 ** ((-16 - I) / 20) if I > -60 else y; y = np.tanh(y / .89) * .89 if np.abs(y).max() > .84 else y
    m, dn = f0(y); sai2 = aq.cer(may.norm(noi), may.norm(tp.to_spoken(asr.transcribe(y, SR), lex)))
    return y, {**kq, 'sai_sau_chinh': round(sai2, 3), 'f0_hz': round(m), 'len_xuong_nua_cung': round(dn, 2), 'giay': round(len(y) / SR, 2)}
if __name__ == '__main__':
    k = sys.argv[1]; TG = {g['ma']: g for g in C['giong']}; kq = {}
    if k == 'mau':
        for m in sys.argv[2:] or TG:
            y, q = doc(TG[m], TG[m]['mau']); (G / 'mau').mkdir(exist_ok=True); sf.write('/tmp/g.wav', y, SR)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/g.wav', '-c:a', 'libmp3lame', '-b:a', '160k', '-metadata', 'comment=AI-generated voice', str(G / f'mau/{m}.mp3')], check=True); kq[m] = q; print(m, TG[m]['vai'], q, flush=True)
        f = G / 'do-giong.json'; cu = json.loads(f.read_text('utf8')) if f.exists() else {}; f.write_text(json.dumps({**cu, **kq}, ensure_ascii=False, indent=1), 'utf8')
    else:
        ra = Path(sys.argv[3]); ra.mkdir(parents=True, exist_ok=True)
        for c in json.loads(Path(sys.argv[2]).read_text('utf8')):
            y, q = doc(TG[c['giong']], c['chu'], c.get('lan', 4)); sf.write(ra / f"{c['id']}.wav", y, SR); kq[c['id']] = {**c, **q}; print(c['id'], q, flush=True)
        (ra / 'loi-do.json').write_text(json.dumps(kq, ensure_ascii=False, indent=1), 'utf8')
