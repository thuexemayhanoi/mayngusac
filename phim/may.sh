#!/bin/bash
# may.sh <mã> — làm trọn một tập: đọc giọng → biên dịch → trộn → vẽ → ghép → ảnh bìa → tự kiểm. Mã dạng mnc-002. Chỉ in trạng thái, không in lời.
set -u; W=$(cd "$(dirname "$0")" && pwd); N=${1#mnc-}; K=$W/kit; F=$K/films/_mnc; D=$F/tap/$N; O=$W/out; mkdir -p "$O"; L=$O/build.log; T0=$(date +%s); ID=$1
say() { echo "[$(( $(date +%s) - T0 )) s] $*" | tee -a "$O/status.txt"; }; die() { say "LỖI ở bước $1"; exit 1; }
SIZE=${SIZE:-1080x1920}; VPY=$HOME/.vieneu-tts/venv/bin/python; export VIENEU_DIR=$W/vieneu-tts/scripts; cd "$F" || die thumuc
[ -d am-thanh/nhac ] || { git clone -q --depth 1 https://github.com/thuexemayhanoi/mayngusac "$W/repo" >> "$L" 2>&1 && cp -r "$W/repo/am-thanh" . || die "kho âm thanh"; }
$VPY -c "import librosa" 2>/dev/null || python3 -m pip --python "$VPY" install -q librosa >> "$L" 2>&1 || die librosa
python3 phim/bien.py "$D" --nhap >> "$L" 2>&1 || die "kịch bản"; mkdir -p "$D/giong"
python3 -c "
import json,os;L=json.load(open('$D/loi.json'));s=set();json.dump([l for l in L if not os.path.exists('$D/giong/'+l['id']+'.wav') and not (l['id'] in s or s.add(l['id']))],open('$D/giong/can.json','w'),ensure_ascii=False)"
$VPY giong/doc.py doc "$D/giong/can.json" "$D/giong" > "$O/giong.txt" 2>> "$L" || die giọng
python3 phim/bien.py "$D" > "$O/bien.txt" 2>> "$L" || die "ghép giọng"; C=$(python3 phim/cham.py "$D" 2>> "$L") || die "chậm giọng"; [ -n "$C" ] && { say "$C"; python3 phim/bien.py "$D" > "$O/bien.txt" 2>> "$L" || die "ghép giọng"; }; say "$(cat "$O/bien.txt")"
python3 phim/tron.py "$D" "$D/mix.wav" > "$O/tron.txt" 2>> "$L" || die trộn; say "$(cat "$O/tron.txt")"; cp "$D/phim.json" "$D/phu-de.srt" "$O/"; [ -f "$D/giong/loi-do.json" ] && cp "$D/giong/loi-do.json" "$O/"
ICD=$(ls /usr/share/vulkan/icd.d/lvp_icd*.json 2>/dev/null | head -1); [ -n "$ICD" ] && export LEMO_ANGLE=vulkan VK_ICD_FILENAMES=$ICD GALLIVM_PERF=no_aos_sampling LP_PERF=no_rast_linear; NA=${NA:-$(nproc)}; export LP_NUM_THREADS=1
DUR=$(python3 -c "import json;print(json.load(open('$D/phim.json'))['dur'])"); FR=$(python3 -c "print(round($DUR*24))"); M=$(( (FR + 299) / 300 )); mkdir -p "$D/k"; cd "$K"
ve() { i=$1; for r in 1 2 3; do [ -s "$D/k/$i.mp4" ] && return; a=$(( FR * i / M )); b=$(( FR * (i + 1) / M )); timeout 5400 node "$LIB/core/render/video.mjs" films/_mnc --fps 24 --workers 1 --size "$SIZE" --q "tap=$N&q=fast&from=$(python3 -c "print(f'{$a/24:.6f}')")&to=$(python3 -c "print(f'{$b/24:.6f}')")" --out "$D/k/t$i.mp4" > "$O/ve$i.log" 2>&1 && mv "$D/k/t$i.mp4" "$D/k/$i.mp4"; done; }
export -f ve; export D O FR M LIB SIZE N; seq 0 $((M - 1)) | xargs -P "$NA" -I{} bash -c 've {}'; for i in $(seq 0 $((M - 1))); do [ -s "$D/k/$i.mp4" ] || die "vẽ khúc $i"; done; say "vẽ xong $FR khung, $NA tác nhân"
for i in $(seq 0 $((M - 1))); do echo "file '$D/k/$i.mp4'"; done > "$D/k/ds.txt"; V=$O/$ID.mp4; VF="scale=1080:1920:flags=lanczos,format=yuv420p"
ffmpeg -v error -y -f concat -safe 0 -i "$D/k/ds.txt" -i "$D/mix.wav" -map 0:v -map 1:a -vf "$VF" -c:v libx264 -preset medium -tune animation -crf 20 -g 48 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -aac_pns 0 -movflags +faststart -shortest "$V" >> "$L" 2>&1 || die ghép
node "$LIB/core/render/still.mjs" films/_mnc 0 --size 1080x1920 --q "tap=$N&bia=1" --prefix bia_ --out "$O" >> "$L" 2>&1; mv "$O"/bia_*.jpg "$O/bia.jpg" 2>/dev/null
DD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V"); NF=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$V"); ffmpeg -v error -y -i "$V" -vf "fps=1/$(python3 -c "print($DD/48)"),scale=225:400,tile=12x4" -frames:v 1 -q:v 3 "$O/bang.jpg" >> "$L" 2>&1
A=$(ffmpeg -hide_banner -nostats -i "$V" -map 0:a -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E '^\s+I:|Peak:' | tail -2 | tr -s ' \n' ' '); B=$(ffmpeg -hide_banner -nostats -i "$V" -vf scale=160:-1,blackdetect=d=0.8:pix_th=0.06,freezedetect=n=0.0003:d=3 -an -f null - 2>&1 | grep -cE "black_start|freeze_start")
say "TẬP $N: $DD giây · $NF/$FR khung · $(du -m "$V" | cut -f1) MB ·$A· đen/đứng hình $B"
