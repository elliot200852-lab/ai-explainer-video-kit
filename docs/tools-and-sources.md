# 工具下載來源與授權

本 kit **不內含**任何第三方二進位、模型權重、字型或聲音；以下是各工具的官方來源與授權，請依各自條款使用。

| 工具 | 用途 | 來源 | 授權 |
|---|---|---|---|
| **FFmpeg / ffmpeg-full** | 字幕燒錄、混音、轉檔 | https://ffmpeg.org ／ `brew install ffmpeg-full` | LGPL/GPL（依 build） |
| **OpenAI Whisper** | 語音轉字幕（轉錄/對齊） | https://github.com/openai/whisper （`pip install openai-whisper`） | MIT |
| **whisper.cpp**（替代） | 更快的 Whisper（CPU/Metal） | https://github.com/ggerganov/whisper.cpp | MIT |
| **taibun** | 臺文漢字 → 臺羅/注音 轉換 | https://pypi.org/project/taibun/ ／ https://github.com/andreihar/taibun | MIT |
| **VoxCPM2** | 聲音克隆 / TTS（中/英旁白） | https://huggingface.co/openbmb/VoxCPM2 ／ `pip install voxcpm` | Apache-2.0 |
| **HeyGen HyperFrames** | HTML/GSAP → mp4 影片合成 | https://github.com/heygen-com/hyperframes （`npx hyperframes`） | 見上游 repo |
| **ButTaiwan bpmfvs（注音字體）** | 注音 ruby 字體（課本風） | https://github.com/ButTaiwan/bpmfvs | 程式 Apache-2.0；字型可自由使用（保留作者標示） |
| **意傳媠聲 / 鬥拍字** | 臺語語音合成 API | https://suisiann.ithuan.tw ／ https://github.com/i3thuan5/TauPhahJi-BangTsam ／ API `https://hapsing.ithuan.tw/bangtsam?taibun=<臺羅>` | 見上游（開源服務） |

## 規範／字典參考（臺語、注音）
- 教育部臺灣台語常用詞辭典（sutian）：https://sutian.moe.edu.tw/
- 臺灣台語羅馬字拼音方案（臺羅）：https://tailo.moe.edu.tw/
- 臺灣台語推薦用字 700 字詞、臺羅使用手冊：教育部語文成果網 https://language.moe.gov.tw/
- 注音標註：CMEX 注音標註編輯器 https://www.cmex.org.tw/phon/ ；Word 內建「注音標示／拼音指南」

## 注意
- 各工具的模型權重、字型、API 服務由其官方提供；首次使用多需下載/連線。
- 商用前請逐一確認授權（特別是字型、影片素材、配樂）。
- 本 kit 自有腳本/文件採 MIT（見 `LICENSE`）。
