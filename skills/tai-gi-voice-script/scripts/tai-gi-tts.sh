#!/bin/bash
# tai-gi-tts.sh — 臺語語音合成管線（意傳媠聲）
#   臺文漢字 →(taibun)→ 臺羅 → 意傳 hapsing API → 逐句串接 → MP3
#
# 用法：
#   tai-gi-tts.sh <input.txt> <output.mp3> [--tailo] [--upload]
#     input.txt : 一行一句。預設為「臺文漢字」；給 --tailo 則視為「臺羅」直接餵 API
#     output.mp3: 輸出路徑（建議 ~/Desktop/…）
#     --tailo   : 輸入已是臺羅，跳過 taibun 轉換
#     --upload  : 完成後用 gws 上傳到 Google Drive，印出連結
#
# 依賴：~/.taigi-venv（taibun）、ffmpeg、curl、gws（--upload 時）
# 限速：意傳「1 IP 1 分鐘最多 3 句」→ 每句間隔 22s。因含 sleep，**請以 run_in_background 執行**。
set -u
IN="${1:?需要輸入檔}"; OUT="${2:?需要輸出 mp3 路徑}"; shift 2 || true
MODE_TAILO=0; DO_UPLOAD=0
for a in "$@"; do case "$a" in --tailo) MODE_TAILO=1;; --upload) DO_UPLOAD=1;; esac; done

WORK="$(mktemp -d)"; trap 'rm -rf "$WORK"' EXIT
TAILO="$WORK/tailo.txt"

if [ "$MODE_TAILO" -eq 1 ]; then
  cp "$IN" "$TAILO"
else
  # 漢字 → 臺羅（taibun）
  ~/.taigi-venv/bin/python - "$IN" > "$TAILO" <<'PY'
import sys
from taibun import Converter
c = Converter(system='Tailo')
for l in open(sys.argv[1], encoding='utf-8'):
    l=l.strip()
    if l: print(c.get(l))
PY
  # taibun 已知脈絡誤讀的常見修正（可持續擴充）
  sed -i '' \
    -e 's/tsâi ē-tàng/tsiah ē-tàng/g' \
    -e 's/tong lâm-pîng/tang-lâm-pîng/g' \
    "$TAILO"
fi

echo "=== 餵意傳的臺羅 ==="; cat -n "$TAILO"
ffmpeg -hide_banner -loglevel error -y -f lavfi -i anullsrc=r=44100:cl=mono -t 0.35 "$WORK/sil.wav"

i=0; : > "$WORK/list.txt"
while IFS= read -r kip; do
  [ -z "$kip" ] && continue
  i=$((i+1))
  [ $i -gt 1 ] && sleep 22   # 限速
  ok=0
  for try in 1 2; do
    curl -sS -m 90 -G "https://hapsing.ithuan.tw/bangtsam" --data-urlencode "taibun=$kip" -o "$WORK/seg_$i.mp3" 2>/dev/null
    if head -c4 "$WORK/seg_$i.mp3" | grep -q ID3 && \
       ffmpeg -hide_banner -loglevel error -y -i "$WORK/seg_$i.mp3" -ar 44100 -ac 1 "$WORK/seg_$i.wav" 2>/dev/null && \
       [ -s "$WORK/seg_$i.wav" ]; then ok=1; break; fi
    sleep 25
  done
  if [ $ok -eq 1 ]; then
    d=$(ffprobe -hide_banner -loglevel error -show_entries format=duration -of csv=p=0 "$WORK/seg_$i.wav")
    echo "[$i] OK ${d}s"
    echo "file '$WORK/seg_$i.wav'" >> "$WORK/list.txt"
    echo "file '$WORK/sil.wav'"    >> "$WORK/list.txt"
  else
    echo "[$i] FAIL（意傳回非音檔）：$(head -c 100 "$WORK/seg_$i.mp3")"
  fi
done < "$TAILO"

mkdir -p "$(dirname "$OUT")"
ffmpeg -hide_banner -loglevel error -y -f concat -safe 0 -i "$WORK/list.txt" -c:a libmp3lame -q:a 2 "$OUT"
echo "已存檔: ${OUT} （總長 $(ffprobe -hide_banner -loglevel error -show_entries format=duration -of csv=p=0 "$OUT")s）"

if [ "$DO_UPLOAD" -eq 1 ]; then
  RESP=$(cd "$HOME/Desktop" && gws drive files create --upload "$OUT" --upload-content-type audio/mpeg \
        --json "{\"name\":\"$(basename "$OUT")\"}" 2>/dev/null)
  ID=$(echo "$RESP" | python3 -c "import sys,json;print(json.load(sys.stdin).get('id',''))" 2>/dev/null)
  [ -n "$ID" ] && echo "DRIVE_LINK=https://drive.google.com/file/d/$ID/view" || echo "DRIVE_FAIL: $RESP"
  rm -f "$HOME/Desktop/download.html" 2>/dev/null
fi
echo "=== 完成 ==="
