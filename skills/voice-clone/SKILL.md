---
name: voice-clone
description: 用「你自己錄的」克隆嗓音把文字變語音（VoxCPM2）。把任意中文/英文文字，用你事先錄好的參考音生成旁白 .wav。觸發：「用我的聲音念這段／克隆語音／生成旁白／配音／做語音／TTS」。背後是 VoxCPM2（上游 openbmb/VoxCPM2，Apache-2.0）。預設輸出到桌面，不寫進任何 repo。⚠️ 只用你本人錄的聲音，不要用他人聲音冒名。
---

# Voice Clone — 用你自己的克隆嗓音做 TTS（VoxCPM2）

把文字用你事先錄好的克隆聲音生成語音檔。模型＝**VoxCPM2**（`openbmb/VoxCPM2`，Apache-2.0）。**人類只做「錄參考音」一步，生成全交給工具。**

## 觸發詞
「用我的聲音念/說」「克隆語音」「生成旁白/配音/口白」「念這段稿」「做語音」「voice clone」「TTS 配音」。

## 安裝（見 INSTALL.md §4）
依上游安裝 VoxCPM（`pip install voxcpm` + 首次下載模型權重）。需要一個簡單的錄音 UI（Gradio）來錄參考音。

## 錄你自己的聲音（唯一人工步驟）
1. 開錄音 UI（Gradio）：取名（例 `my-voice`）→ 看稿 → 對麥克風自然朗讀 → 存。
   - 存成 `voices/<名稱>/ref_voice.wav` + `prompt.txt`（逐字稿）。
2. ⚠️ **`prompt.txt` 要等於你「實際念的內容」**——若 UI 顯示的是預設示範稿、你卻念了別的，錄完要手動把 `prompt.txt` 改成你真正念的逐字稿（克隆會拿它和參考音對齊，對不上品質會差）。
3. 建議：安靜環境、平穩語速、念準。
> ⚠️ 只用**你本人**的聲音；不要拿別人的聲音來克隆冒名。

## 生成語音
```bash
# 以 voices/<名稱> 的參考音克隆，輸出到桌面（不要寫進 repo）
voxcpm clone "要生成的文字" --voice <名稱> --output ~/Desktop/narration.wav
# 長稿走檔案：--file script.txt
```
（實際 CLI 介面依你安裝的 VoxCPM 版本；核心是 `model.generate(text, prompt_wav_path, prompt_text)`。）

## 挑聲音的規則（依語言分別錄）
- 念**中文** → 用你的「中文參考音」。
- 念**英文** → 用你的「英文參考音」（用中文參考音念英文，音色/韻律會跑掉——這就是分語言各錄一個的原因）。
- 念**臺語** → **不要用 VoxCPM**（華語模型念臺語不道地）→ 改走 `tai-gi-voice-script`（意傳媠聲）。

## 與其他技能銜接
- 生成的 narration.wav → 餵 `hyperframe-video`（影片旁白，index.html `<audio>` 引用）→ 再接 `video-pipeline` 上字幕/配樂。

## 別踩雷
- ❌ .wav 不寫進 repo——預設 ~/Desktop。
- ❌ 不擅改使用者的定稿文字去「順口」——TTS 念的是原話。
- ⚠️ 錄音 UI 多半不會自動開瀏覽器、要手動開（如 http://127.0.0.1:7860）並允許麥克風權限。
