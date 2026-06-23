# AI Explainer Video Kit

把一個 **HTML 動態網頁**，用 AI 一條龍做成「**有旁白＋字幕、可選背景音樂**」的解說影片——
再附多語語音（聲音克隆 / 臺語 TTS）與注音標註工具。

> 設計成「**把這個 repo 交給你的 AI，它就幫你全部裝好**」。你不用懂每個工具，只要會把連結貼給 AI。

---

## 怎麼用（最簡單）

1. 在你的 AI 代理（**Claude Code** 或任何能讀檔＋跑終端機的 AI）裡，給它這個 repo（連結或 clone 下來）。
2. 對它說：
   > **「讀這個 repo 的 `AGENTS.md`，幫我把這套解說影片 pipeline 在我電腦上裝起來。」**
3. AI 會：偵測環境 → 裝依賴（ffmpeg-full、whisper、HyperFrames…）→ 把 `skills/` 安裝到你的技能目錄 → 引導你錄自己的聲音 → 跑一次範例。
4. 之後你只要說「**把這個 HTML 做成有字幕的影片**」「**用我的聲音念這段**」等，AI 就會跑對應流程。

## 這套能做什麼

```
HTML 合成頁 → 影片(含旁白) → 逐字稿/腳本 → 精準字幕 → 字幕燒進畫面
            → （你提供的）背景音樂自動壓低混入 → 輸出 mp4
```

- **解說影片全鏈**：`video-pipeline`
- **網頁變影片**：`hyperframe-video`（HeyGen HyperFrames）
- **中/英旁白（你本人克隆嗓音）**：`voice-clone`（VoxCPM2）
- **國語→臺語（臺文＋臺羅）**：`tai-gi-convert`
- **道地臺語語音**：`tai-gi-voice-script`（意傳媠聲）
- **注音標註 → Word**：`bopomofo-annotate`

## 你需要先有

- macOS（主要支援；Linux/Windows 見 `INSTALL.md`）＋ [Homebrew](https://brew.sh)
- Python 3、Node.js（npx）
- 一個能讀檔＋跑終端機的 AI 代理（推薦 Claude Code）
- 要做旁白：一支麥克風（錄你自己的聲音）

## 內容導覽

| 檔案 | 內容 |
|---|---|
| `AGENTS.md` / `CLAUDE.md` | **給 AI 讀的安裝大腦**（AI 照這個裝） |
| `INSTALL.md` | 每個工具的安裝步驟（含各 OS） |
| `docs/tools-and-sources.md` | 所有工具的**下載來源＋授權** |
| `skills/` | 六個技能（SKILL.md ＋腳本） |
| `docs/` | 臺羅 vs 臺文參考等文件 |

## 重要原則

- 影片/音檔/字型**不要進 git**（大二進位）；放本機或雲端。
- **背景音樂自備**（版權）；聲音克隆**只用你本人錄音**。

## 授權
本 kit 自有腳本/文件：MIT（見 `LICENSE`）。上游工具各有授權，見 `docs/tools-and-sources.md`。

---
*這是一個可自由分享、不綁定任何組織或帳號的開放工具包。*
