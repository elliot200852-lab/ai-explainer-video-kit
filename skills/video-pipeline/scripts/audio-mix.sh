#!/bin/bash
# audio-mix.sh — 把「使用者提供的」背景音樂混到影片既有音軌(旁白)下（Phase B）。
# 預設用 sidechaincompress 自動壓低：講話時音樂變小，沒講話時回來。
# 用法: audio-mix.sh <video> <music> <output.mp4> [--music-vol 0.18] [--no-duck]
set -u
VIDEO="${1:?需要影片}"; MUSIC="${2:?需要音樂(使用者提供)}"; OUT="${3:?需要輸出}"; shift 3
MV=0.04; DUCK=1   # 預設背景音量 0.04（2026-06-23 David 校準：當背景墊音、講話清楚）
while [ $# -gt 0 ]; do case "$1" in
  --music-vol) MV="$2"; shift 2;; --no-duck) DUCK=0; shift;; *) shift;; esac; done

# amix / sidechaincompress 一般 ffmpeg 即有
if [ "$DUCK" -eq 1 ]; then
  FC="[1:a]volume=${MV}[m];[m][0:a]sidechaincompress=threshold=0.03:ratio=12:attack=20:release=400[md];[0:a][md]amix=inputs=2:duration=first:dropout_transition=0[a]"
else
  FC="[1:a]volume=${MV}[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=0[a]"
fi
mkdir -p "$(dirname "$OUT")"
# 先把音樂乾淨解碼成 wav 再 loop（避免 mp3/m4a 在 -stream_loop 接縫處 Header missing）
WORK="$(mktemp -d)"; trap 'rm -rf "$WORK"' EXIT
ffmpeg -hide_banner -loglevel error -y -i "$MUSIC" -ar 44100 -ac 2 "$WORK/music.wav" || { echo "✗ 音樂解碼失敗"; exit 1; }
ffmpeg -hide_banner -loglevel error -y -i "$VIDEO" -stream_loop -1 -i "$WORK/music.wav" \
  -filter_complex "$FC" -map 0:v -map "[a]" -c:v copy -shortest "$OUT" || { echo "✗ 混音失敗"; exit 1; }
echo "已存檔: ${OUT}（音樂已混入，$([ "$DUCK" -eq 1 ] && echo '講話時自動壓低' || echo '固定音量')）"
