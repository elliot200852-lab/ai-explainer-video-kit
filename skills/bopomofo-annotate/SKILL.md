---
name: bopomofo-annotate
description: 注音（Bopomofo / 注音符號）標註。把一篇故事/文章的每個漢字標上國語注音，產出兩份：(a) Word .docx（真 ruby，注音排字上方；或選用注音字體出課本風）、(b) 行內注音的 Markdown（可校對/版控/重生 Word）。破音字由模型依上下文判讀。觸發：「把這個故事轉成 Bopomofo／注音標註／幫我加注音／標注音符號／注音版／做注音教材」。
---

# Bopomofo Annotate — 故事/文章標注音 → Word ＋ Markdown

把中文（國語）逐字標**注音符號**，產出：(a) Word `.docx`（給列印/學生用）、(b) 行內注音 Markdown（真值來源，可重生 Word）。

## 觸發詞
「把…轉成 Bopomofo／注音標註」「幫我加注音」「標注音符號」「注音版」「做注音教材」。

## 真值來源 = 模型逐字注音（破音字靠上下文）
由 AI 依上下文給每個漢字正確注音——破音字唯一可靠辦法（行 ㄒㄧㄥˊ/ㄏㄤˊ；重 ㄓㄨㄥˋ/ㄔㄨㄥˊ）。標點/空白/英數不標。輕聲在注音前加「˙」。

## 行內注音格式（Markdown 真值來源）
每個漢字後用半形括號帶注音：
```
# 雲(ㄩㄣˊ)朵(ㄉㄨㄛˇ)的(˙ㄉㄜ)故(ㄍㄨˋ)事(ㄕˋ)
秋(ㄑㄧㄡ)天(ㄊㄧㄢ)到(ㄉㄠˋ)了(˙ㄌㄜ)。
```
`# ` 開頭 → 標題；空行 → 空段。這份 .md 既是產 Word 的輸入，也是留存檔。

## 產 Word
```bash
python3 scripts/bopomofo-docx.py <行內注音.md> -o ~/Desktop/<檔名>.docx --title "標題" --size 16 --ruby-size 9
```

## 兩種模式
| 模式 | 怎麼出 | 注音長相 | 取捨 |
|---|---|---|---|
| **ruby（預設）** | `--mode ruby` | 注音排字**上方**（真 w:ruby） | ✅ 可攜、不需裝字體、**破音字 100% 正確**（照你給的） |
| **font（課本風）** | `--mode font --font BpmfZihiKaiStd` | 注音排字**右側**（字體自動畫） | ✅ 最像國小課本；⚠️ 需先裝字體、破音字得用網頁工具補 IVS |

裝注音字體（只在要 font 模式時）：
```bash
bash scripts/install-bpmf-font.sh BpmfZihiKaiStd   # ButTaiwan 開源字體，裝到 ~/Library/Fonts
```

## 其他途徑（非本技能自動）
- Word 內建「注音標示／拼音指南」：選字 → 注音標示 → 自動 ruby（破音字取預設可手改）。
- CMEX 注音標註編輯器（出 HTML ruby）：https://www.cmex.org.tw/phon/

## 引擎可共用
`bopomofo-docx.py` 的 ruby 引擎**標註不挑種類**：注音放括號＝注音 ruby、臺羅放括號＝臺羅 ruby（臺語文件也可共用）。

## 別踩雷
- ❌ Word 檔不要進 repo——預設 ~/Desktop。
- ❌ 破音字別偷懶套單一讀音——逐字看上下文。
- ⚠️ font 模式破音字非全自動（IVS）；破音字多時用預設 ruby 模式較準。
