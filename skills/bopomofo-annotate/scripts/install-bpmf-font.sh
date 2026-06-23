#!/usr/bin/env bash
# install-bpmf-font.sh — 從 ButTaiwan/bpmfvs 下載並安裝注音字體到 ~/Library/Fonts
# 用於 bopomofo-annotate 的「font 模式」（換字體就標注音的課本風）。
# 字體只裝進使用者字體庫，不進任何 git repo（binary 紀律）。
#
# 用法：
#   ./install-bpmf-font.sh                 # 預設裝 BpmfZihiKaiStd（字嗨注音標楷，最像課本）
#   ./install-bpmf-font.sh BpmfGenYoMin    # 指定字體：BpmfGenYoMin/BpmfGenYoGothic/BpmfIansui/
#                                          #          BpmfZihiKaiStd/BpmfZihiSerif/BpmfZihiSans
set -euo pipefail

FONT="${1:-BpmfZihiKaiStd}"
REPO="ButTaiwan/bpmfvs"
DEST="$HOME/Library/Fonts"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

echo "→ 查 ${REPO} 最新 release 的 ${FONT}.zip …"
# 取最新 release 裡符合 <FONT>.zip 的下載連結
URL="$(curl -fsSL "https://api.github.com/repos/${REPO}/releases/latest" \
  | grep -oE "https://[^\"]*${FONT}[^\"]*\.zip" | head -1)"

if [[ -z "${URL}" ]]; then
  echo "✗ 找不到 ${FONT}.zip。可用字體：BpmfGenYoMin / BpmfGenYoGothic / BpmfIansui / BpmfZihiKaiStd / BpmfZihiSerif / BpmfZihiSans" >&2
  echo "  也可手動到 https://github.com/${REPO}/releases 下載。" >&2
  exit 1
fi

echo "→ 下載 ${URL}"
curl -fsSL "$URL" -o "$TMP/font.zip"
unzip -oq "$TMP/font.zip" -d "$TMP/font"
mkdir -p "$DEST"
find "$TMP/font" -type f \( -iname '*.ttf' -o -iname '*.otf' -o -iname '*.ttc' \) -exec cp {} "$DEST/" \;

echo "✓ 已安裝到 ${DEST} ："
find "$TMP/font" -type f \( -iname '*.ttf' -o -iname '*.otf' -o -iname '*.ttc' \) -exec basename {} \;
echo "  （在 Word / Pages 字體選單即可看到；font 模式 --font 用字體的英文名）"
