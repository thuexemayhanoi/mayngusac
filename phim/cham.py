#!/usr/bin/env python3
"""cham.py <thư mục tập> — tập vẫn ngắn hơn 2:31 sau khi nới quãng nghỉ thì đọc chậm lại một chút (tối đa 12%, giữ nguyên cao độ). Bản gốc nằm ở giong/goc/."""
import json, shutil, subprocess, sys
from pathlib import Path
D = Path(sys.argv[1]); J = json.loads((D / 'phim.json').read_text('utf8')); dai = J['dur']; loi = sum(l['d'] for l in J['loi']); G = D / 'giong' / 'goc'
if dai < 151.2 and not G.exists():
    f = min(1.12, (152.4 - dai + loi) / loi); G.mkdir()
    loc = f'rubberband=tempo={1 / f:.5f}:pitchq=quality' if 'rubberband' in subprocess.run(['ffmpeg', '-hide_banner', '-filters'], capture_output=True, text=True).stdout else f'atempo={1 / f:.5f}'
    for w in sorted((D / 'giong').glob('*.wav')):
        shutil.move(w, G / w.name); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(G / w.name), '-af', loc, str(w)], check=True)
    print(f'đọc chậm lại {f - 1:.1%} (dài {dai} giây)')
