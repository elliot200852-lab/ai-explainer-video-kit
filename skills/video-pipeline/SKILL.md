---
name: video-pipeline
description: 解說影片自動化 pipeline。把一個 HTML 合成（HyperFrame）從頭到尾做成「有旁白＋字幕（可選配樂）」的成品影片。HTML→render→旁白(voice-clone 中/英 或意傳臺語)→逐字稿→字幕燒進畫面→（使用者提供的）背景音樂混入＋講話自動壓低→輸出 mp4。觸發：「做解說影片 pipeline／把這個 HTML 變成有字幕的影片／影片上字幕／跑影片 pipeline」。不做 B-roll、不做卡拉OK字幕、音樂一律由使用者提供（不自己找）。
---

# Video Pipeline — HTML → 有旁白＋字幕的解說影片

```
HTML 合成（HyperFrame index.html）
 → A1 render：npm run render → mp4（含旁白音軌）
 → A2 字幕：腳本/分段逐字稿 → SRT（或 whisper 轉錄既有影片）→ 燒進畫面（ffmpeg-full libass）
 → B  配樂：使用者提供的音樂 → 混入＋講話自動壓低(ducking)
 → mp4
```

## 觸發詞
「做解說影片 pipeline」「把這個 HTML 變成有字幕的影片」「影片上字幕」「跑影片 pipeline」「explainer pipeline」。

## 範圍
- ✅ render＋旁白＋字幕燒進畫面 ＋ 使用者提供音樂的配樂混音。
- ❌ 不做 B-roll、❌ 不做卡拉OK逐字浮現、❌ 不自己找音樂（**音樂一律使用者提供**）。
- 音效：執行時詢問使用者要不要加（素材也由使用者提供）。

## 依賴
- **ffmpeg-full**（含 libass，燒字幕必需；一般 ffmpeg 無 subtitles 濾鏡）。macOS：`/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg`。
- `hyperframe-video`（HTML→mp4）、`voice-clone`（中/英旁白）/`tai-gi-voice-script`（臺語旁白）。
- whisper（轉錄既有影片用）；ffmpeg（amix/sidechaincompress 混音）。

## 腳本
- `scripts/build-srt-from-segments.py --md <逐字稿.md> --segdir <專案> --out subs.srt` — 由「分段逐字稿＋各段語音時長」建精準 SRT（生成式影片用，免轉錄）。
- `scripts/subtitle-burn.sh <video> <srt> <out.mp4> [--font "PingFang TC"] [--size 17] [--marginv 55]` — 把 SRT 燒進畫面（hardsub，底部置中、白字黑邊；marginv 越小越貼底）。
- `scripts/audio-mix.sh <video> <music> <out.mp4> [--music-vol 0.04] [--no-duck]` — 混入使用者音樂，預設講話時自動壓低（ducking）。預設背景音量 0.04（很低、當背景墊音）。

## 標準流程
1. **取得 HTML 合成**：用 `hyperframe-video` 起/找專案（`index.html`+`package.json`）。
2. **render**：`cd <專案> && npm run render`（背景跑，輸出 `renders/*.mp4`，已含旁白音軌）。
3. **字幕**：
   - 有腳本/分段逐字稿 → `build-srt-from-segments.py`（字幕＝腳本，靠各段語音時長對時，最準）。
   - 既有影片無腳本 → `whisper <video> --language zh --output_format srt`（轉錄）。
   - 依語言選 SRT 語言；多語版＝同視覺各 render/燒一支。
4. **燒字幕**：`subtitle-burn.sh`（背景跑；長片重編碼約 1–2 分）。
5. **配樂（可選）**：問使用者要不要配樂＋音效；要 → 使用者給音樂檔 → `audio-mix.sh`。
6. **出片**：mp4 不要進 git（大二進位）；放本機/雲端。

## 別踩雷
- ❌ 燒字幕用一般 ffmpeg 會失敗（無 libass）→ 用 `ffmpeg-full`。
- ❌ 影片/mp4 不進 repo——放本機或雲端。
- ⚠️ SRT 長度要對得上影片長度（render log 的階段耗時 ≠ 片長，以 ffprobe 為準）。
- ⚠️ 音樂由使用者提供；缺音樂就先只上字幕。
