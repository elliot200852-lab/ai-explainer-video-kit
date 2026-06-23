# AGENTS.md — 給 AI 代理的安裝與操作指引

> **使用者：** 把這個 repo 的連結（或整包資料夾）交給你的 AI 代理（Claude Code、或任何能讀檔＋跑終端機的 AI），
> 說一句：「**讀這個 repo 的 AGENTS.md，幫我把這套解說影片 pipeline 在我電腦上裝起來。**」
> 其餘安裝、設定、跑範例，AI 會照本檔完成。

---

## 這個 kit 是什麼

一套「**把一個 HTML 動態網頁 → 變成有旁白＋字幕（可選背景音樂）的解說影片**」的自動化流程，外加多語語音（TTS / 聲音克隆）、臺語轉換與注音標註工具。

設計目標：**使用者把 repo 給 AI，AI 就把整套裝好、設好；之後使用者用自然語言就能產影片。**

核心流程：
```
HTML 合成頁（HyperFrame）
 → render 成影片（含旁白音軌）
 → 腳本／逐字稿 → 產生精準字幕(SRT)
 → 字幕「燒進畫面」
 → （使用者提供的）背景音樂混入＋講話時自動壓低(ducking)
 → 輸出 mp4
```

## 你（AI）要做的事，依序

1. **偵測環境**：作業系統（本 kit 以 **macOS + Homebrew** 為主開發；Linux/Windows 的對應見 `INSTALL.md`）、是否有 Python 3、Node、Homebrew。
2. **安裝依賴**：照 `INSTALL.md`（總表見下「依賴清單」）。逐項裝、逐項驗證可用。
3. **安裝技能**：把 `skills/<name>/` 整個複製到使用者的技能目錄：
   - Claude Code → `~/.claude/skills/<name>/`（複製後重啟 session 才會載入）。
   - 其他 AI 工具 → 放到它讀技能/提示的位置，或直接把該 `SKILL.md` 當系統提示。
4. **引導「只有人能做」的步驟**：
   - **錄自己的聲音**（voice-clone 要用使用者本人錄音當參考音；**不要用任何他人聲音**）。
   - 申請必要帳號/金鑰（如 HeyGen、或選用的雲端服務）。
5. **跑最小範例驗證**：依各 `SKILL.md` 的 smoke test 跑一次，確認鏈路通。

## 依賴清單（詳見 `INSTALL.md` 與 `docs/tools-and-sources.md`）

| 工具 | 用途 | 必需？ |
|---|---|---|
| **ffmpeg-full**（含 libass） | 燒字幕、混音（一般 ffmpeg 無字幕濾鏡） | ✅ 必需 |
| **whisper**（openai-whisper） | 把現成影片的語音轉字幕 | 影片轉字幕時需要 |
| **Python 3 + taibun** | 漢字 → 臺羅（臺語用） | 臺語功能需要 |
| **VoxCPM2 Voice Cloner** | 中/英旁白聲音克隆（上游 `openbmb/VoxCPM2`，Apache-2.0） | 要本人旁白時需要 |
| **HeyGen HyperFrames** | HTML → 影片（`npx hyperframes`） | 產影片需要 |
| **ButTaiwan 注音字體** | 注音「課本風」字體（選用） | 選用 |
| **意傳媠聲 API** | 臺語語音合成（線上、免安裝） | 臺語語音時用 |

## 技能總覽（細節見各 `skills/<name>/SKILL.md`）

| 技能 | 做什麼 | 觸發語例 |
|---|---|---|
| `video-pipeline` | HTML→影片＋旁白＋字幕＋（自選）配樂 全鏈 | 「把這個 HTML 做成有字幕的影片」 |
| `hyperframe-video` | HTML/GSAP → mp4（HeyGen HyperFrames 啟動器） | 「把這頁變影片」 |
| `voice-clone` | 用「使用者本人」克隆嗓音做中/英 TTS（VoxCPM2） | 「用我的聲音念這段」 |
| `tai-gi-convert` | 國語 → 臺灣台語（臺文漢字＋臺羅並列） | 「轉成臺語／標臺羅」 |
| `tai-gi-voice-script` | 中文 → 道地臺語語音（意傳媠聲，吃臺羅） | 「把這篇唸成臺語」 |
| `bopomofo-annotate` | 故事逐字標注音 → Word（真 ruby）＋ Markdown | 「幫我加注音／注音版」 |

## 重要原則（請務必遵守）

- 🚫 **不要把影片/音檔/字型等大二進位 commit 進任何 git repo**——放使用者本機（如桌面）或雲端。
- 🎵 **背景音樂一律由使用者提供**——不要自己上網抓音樂/音效（版權）。
- 🎙️ **聲音克隆只用使用者本人錄的聲音**——絕不使用他人聲音冒名。
- ⏳ render / 燒字幕 / TTS 是長工 → 在能背景執行的環境用背景跑，避免 timeout。
- 🖥️ 本 kit 預設 macOS；其他 OS 請把 Homebrew 指令換成對應套件管理器（見 INSTALL.md）。

## 授權
本 kit 自有的腳本/文件採 MIT（見 `LICENSE`）。所收錄/指向的上游工具各有授權，見 `docs/tools-and-sources.md`，請遵守各自條款。
