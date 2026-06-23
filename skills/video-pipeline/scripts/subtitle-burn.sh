#!/bin/bash
# subtitle-burn.sh — 把 SRT 字幕「燒進畫面」（hardsub），用含 libass 的 ffmpeg-full。
# 用法: subtitle-burn.sh <video> <srt> <output.mp4> [--font "PingFang TC"] [--size 18] [--marginv 60]
set -u
VIDEO="${1:?需要影片}"; SRT="${2:?需要 srt}"; OUT="${3:?需要輸出}"; shift 3
FONT="PingFang TC"; SIZE=18; MARGINV=60
while [ $# -gt 0 ]; do case "$1" in
  --font) FONT="$2"; shift 2;; --size) SIZE="$2"; shift 2;; --marginv) MARGINV="$2"; shift 2;; *) shift;; esac; done

FF="$(brew --prefix ffmpeg-full 2>/dev/null)/bin/ffmpeg"; [ -x "$FF" ] || FF="ffmpeg"
"$FF" -hide_banner -filters 2>/dev/null | grep -q " subtitles " || {
  echo "✗ 這顆 ffmpeg 無 subtitles 濾鏡（需 ffmpeg-full / libass）：brew install ffmpeg-full"; exit 1; }

WORK="$(mktemp -d)"; trap 'rm -rf "$WORK"' EXIT
cp "$SRT" "$WORK/s.srt"   # 複製到無特殊字元路徑，避開 subtitles filter 跳脫地獄
STYLE="FontName=${FONT},FontSize=${SIZE},PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=1,Alignment=2,MarginV=${MARGINV}"
mkdir -p "$(dirname "$OUT")"
"$FF" -hide_banner -loglevel error -y -i "$VIDEO" \
  -vf "subtitles=${WORK}/s.srt:force_style='${STYLE}'" \
  -c:a copy "$OUT" || { echo "✗ 燒錄失敗"; exit 1; }
echo "已存檔: ${OUT}（字幕已燒進畫面）"
