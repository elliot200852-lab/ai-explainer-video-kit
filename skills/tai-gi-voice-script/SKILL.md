---
name: tai-gi-voice-script
description: 中文 → 道地臺語語音（意傳媠聲）。把中文文章變成臺語語音 MP3：中文→(轉臺語·臺文+臺羅)→taibun 產臺羅→意傳媠聲 API 合成→串成 MP3。觸發：「把這篇唸成臺語／生成臺語語音／臺語配音／臺語朗讀／臺語 TTS／臺語音檔」。聲音是意傳的臺語聲（教育部標準發音）。臺語不用 VoxCPM 克隆嗓音（華語模型念臺語不道地）。
---

# Tâi-gí TTS — 中文 → 道地臺語語音（意傳媠聲）

```
中文文章 →（轉成臺語臺文漢字，tai-gi-convert）
        → taibun 把臺文漢字轉臺羅
        → 意傳媠聲 API（吃臺羅、出教育部標準臺語）
        → 逐句串接 → MP3
```
> 聲音＝意傳的臺語聲（非個人克隆嗓音）。要本人音色的中/英配音才走 `voice-clone`。

## 觸發詞
「把這篇唸成臺語」「生成臺語語音/配音/朗讀」「臺語 TTS」「臺語音檔」。

## 依賴
- `~/.taigi-venv` 的 **taibun**（漢字→臺羅，見 INSTALL.md §3）、ffmpeg、curl。
- 意傳 API：`https://hapsing.ithuan.tw/bangtsam?taibun=<臺羅>`（**參數名 taibun 但實際吃臺羅**；餵漢字會被截斷）。限速約 1 分鐘 3 句。

## 腳本
`scripts/tai-gi-tts.sh <input.txt> <output.mp3> [--tailo] [--upload]`
- input：一行一句臺文漢字（預設）；`--tailo` 表輸入已是臺羅。
- 內部：taibun 轉臺羅（套常見修正）→ 逐句打意傳（每句間隔 22s 避限速）→ 串接 MP3。
- 因含 sleep，**在能背景執行的環境用背景跑**。

## 標準流程
1. 把中文用 `tai-gi-convert` 規則轉成臺語**臺文漢字**（並列臺羅給使用者看）。
2. 把臺文漢字一行一句寫到暫存檔。
3. 跑 `tai-gi-tts.sh <檔> <out.mp3>`（背景）。
4. 回報 MP3 路徑（MP3 不進 repo）。

## 品質與限制
- taibun 偶有破音/文白選擇誤判（例：才 tsâi↔tsiah、東 tong↔tang——腳本已內建這兩個常見修正，可再加）。臺羅有疑慮先把臺羅攤出/手動修再合成。
- 專有名詞會用臺語讀音念，未必等於慣用稱呼。
