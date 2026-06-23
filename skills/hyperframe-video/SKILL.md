---
name: hyperframe-video
description: HyperFrames（HeyGen 的「HTML 合成 → 影片」工具）啟動器。把 HTML/GSAP 合成 render 成 mp4——教學簡介片、faceless explainer、網站/活動宣傳片、motion graphic 等。觸發：「做一支影片／生成影片／render 影片／把這頁變影片／hyperframe／explainer 影片／影片配旁白」。本技能是薄啟動器：起影片專案、確保 HeyGen 自帶 skill 可用、串旁白，並強制「render 成品不進 repo」。
---

# HyperFrame Video — HTML 合成 → mp4（HeyGen HyperFrames）

把一個 HTML 合成檔（`index.html`，含 GSAP timeline + `data-*` 時間屬性）render 成影片。背後是 **HeyGen HyperFrames**（`npx hyperframes`，無需全域安裝）。真正的合成/動畫/render 由 HeyGen 自帶的 `/hyperframes` router 與其子 skill 接手。

## 觸發詞
「做一支影片」「生成影片」「render 影片」「把這頁/這個網站變影片」「hyperframe」「explainer/faceless 影片」「motion graphic」「影片配旁白」。

## 兩層架構
1. **本技能（薄層）**＝入口路由 + 輸出紀律 + 串旁白。
2. **HeyGen 自帶 skill（專業層）**＝真正幹活，需先安裝：
   - `/hyperframes`（路由器，先讀它）、`/faceless-explainer`、`/website-to-video`、`/embedded-captions`（字幕）、`/graphic-overlays`（字卡）、`/motion-graphics` 等。

### 確保 HeyGen skill 可用（第一次）
```bash
npx --yes hyperframes skills      # 安裝/更新 HeyGen skill bundle，裝完重啟 AI session
```

## 標準流程
1. **起專案**（不要在會被 commit 的 repo 內——影片會長出大二進位）：
   ```bash
   mkdir -p ~/Desktop/<片名>-video && cd ~/Desktop/<片名>-video
   npx --yes hyperframes init    # 生成 index.html / meta.json / package.json 骨架
   ```
2. **旁白（要的話）**：先用 `voice-clone`（中/英）或 `tai-gi-voice-script`（臺語）生 `narration.wav`，放專案根，`index.html` 用 `<audio>` 引用（影片 `<video>` 要 muted、音軌走獨立 `<audio>`）。
3. **合成/動畫**：讀 `/hyperframes`→它導到對的子 skill。timed 元素要 `data-start`/`data-duration`/`data-track-index` + `class="clip"`；timeline 掛 `window.__timelines`；只用 deterministic 邏輯（無 `Date.now()`/`Math.random()`/fetch）。
4. **檢查**：`npm run check`（lint+validate+inspect），修掉 error 再 render。
5. **預覽**：`npm run dev`（長駐 server，AI 內要背景跑，別前景 timeout）。
6. **Render**：`npm run render` → `renders/*.mp4`。
7. **要上字幕/配樂** → 接 `video-pipeline`。

## 別踩雷
- ❌ 不在會 commit 的 repo 內起影片專案；mp4/wav 不進 git。
- ❌ `npm run dev` 不要前景跑（會 timeout）。
- ⚠️ 找不到 `/hyperframes` → 先 `npx hyperframes skills` 再重啟，別硬猜 data-* 規則。
- ⚠️ render 前一定 `npm run check` 過。
