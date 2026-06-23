# INSTALL — 安裝所有依賴

> AI 代理：照本檔逐項安裝、逐項驗證。預設 **macOS + Homebrew**；其他 OS 見每節的對應。
> 來源／授權對照見 `docs/tools-and-sources.md`。

## 0. 前置
- macOS：先裝 [Homebrew](https://brew.sh)。
- Python 3（`python3 --version`）、Node.js（`node -v` / `npx -v`）。

---

## 1. ffmpeg-full（含 libass）— 字幕燒錄＋混音 ✅必需
一般 `ffmpeg` 常缺 libass、**燒不了字幕**；本 kit 需要含 libass 的版本。

```bash
# macOS（keg-only，路徑 /opt/homebrew/opt/ffmpeg-full/bin/ffmpeg）
brew install ffmpeg-full
# 驗證：應列出 subtitles 濾鏡
/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg -hide_banner -filters | grep " subtitles "
```
- **Linux**：`sudo apt install ffmpeg`（多數發行版已含 libass；用 `ffmpeg -filters | grep subtitles` 確認）。
- **Windows**：下載 gyan.dev / BtbN 的 full build（含 libass），加入 PATH。
> 腳本會優先用 `$(brew --prefix ffmpeg-full)/bin/ffmpeg`，找不到才退回 `ffmpeg`。非 macOS 請確保 PATH 上的 `ffmpeg` 有 libass。

## 2. Whisper — 影片語音轉字幕（要替現成影片上字幕時）
```bash
pip install -U openai-whisper      # 需要 ffmpeg 在 PATH
whisper --help | head              # 驗證；首次轉錄會下載模型到 ~/.cache/whisper
```
替代：`whisper.cpp`（更快、CPU 友善）或 `faster-whisper`。

## 3. Python venv + taibun — 漢字→臺羅（臺語功能）
```bash
python3 -m venv ~/.taigi-venv
~/.taigi-venv/bin/pip install -U pip taibun
~/.taigi-venv/bin/python -c "from taibun import Converter; print(Converter(system='Tailo').get('逐家好'))"
```
（`tai-gi-tts.sh` 預設用 `~/.taigi-venv` 的 taibun。）

## 4. VoxCPM2 Voice Cloner — 中/英旁白聲音克隆（要本人旁白時）
上游模型：**`openbmb/VoxCPM2`**（Apache-2.0）。流程＝先錄一段自己的參考音（webui），之後用文字＋參考音克隆。
- 安裝 VoxCPM（依上游 README，通常 `pip install voxcpm` + 首次下載模型權重）。
- 錄音是**唯一人工步驟**：用一個簡單的 Gradio 錄音介面取名→看稿→錄→存（存成 `voices/<名稱>/ref_voice.wav` + `prompt.txt`）。
- ⚠️ 逐字稿 `prompt.txt` 要對應你「實際念的內容」（不是畫面預設稿），否則克隆變差。
- 細節與「念中文/英文」的對應見 `skills/voice-clone/SKILL.md`。

## 5. HeyGen HyperFrames — HTML → 影片（產影片時）
無需全域安裝，用 npx：
```bash
mkdir -p ~/Desktop/my-video && cd ~/Desktop/my-video
npx --yes hyperframes@latest init        # 產生 index.html / meta.json / package.json 骨架
npx --yes hyperframes skills             # 安裝 HeyGen 自帶子技能（captions/overlays 等），裝完重啟 AI session
npm run check && npm run render          # 檢查 → render 出 renders/*.mp4
```
上游：`heygen-com/hyperframes`。細節見 `skills/hyperframe-video/SKILL.md`。

## 6. ButTaiwan 注音字體 — 注音「課本風」（選用）
```bash
bash skills/bopomofo-annotate/scripts/install-bpmf-font.sh BpmfZihiKaiStd   # 裝到 ~/Library/Fonts
```
預設走「真 ruby」不需字體；要課本風才裝。

## 7. 意傳媠聲 — 臺語語音 API（線上、免安裝）
端點：`https://hapsing.ithuan.tw/bangtsam?taibun=<臺羅>`（**參數名 taibun，實際吃臺羅**；回傳 mp3）。限速約「1 IP 1 分鐘 3 句」。`tai-gi-tts.sh` 已內建呼叫＋限速。

---

## 8. 安裝技能到你的 AI
把 `skills/<name>/` 整個複製到你的技能目錄：
```bash
# Claude Code
cp -R skills/* ~/.claude/skills/        # 複製後重啟 Claude Code session
```
其他 AI 工具：放到它讀技能的位置，或把該 `SKILL.md` 內容當系統提示。

## 9. 驗證
- `video-pipeline`：拿一個 HyperFrame 專案 render → 上字幕 → （選）配樂（見 SKILL.md）。
- `tai-gi-tts.sh`：用一句臺文漢字跑出 mp3。
- `bopomofo-docx.py`：用一句帶注音的文字產出 .docx。
