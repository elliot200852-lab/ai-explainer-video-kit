#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
bopomofo-docx.py — 把「行內注音標註的 Markdown / 純文字」轉成 Word .docx。

兩種模式：
  ruby（預設）：每個漢字用真正的 Word ruby（w:ruby）把注音排在字上方。
               可攜、不依賴字體、破音字 100% 照你給的注音（由模型依上下文判讀）。
  font        ：不放 ruby，直接把漢字設成注音字體（如 BpmfZihiKaiStd），
               由字體自動畫注音（課本風、注音排在字右側）。破音字需另用
               ButTaiwan 網頁工具補 IVS（本模式不自動處理破音字）。

輸入格式（行內注音，repo 內保留的 Markdown 真值來源）：
  每個漢字後面用半形括號帶注音，標點/空白/英數不標：
      秋(ㄑㄧㄡ)天(ㄊㄧㄢ)到(ㄉㄠˋ)了(˙ㄌㄜ)，風(ㄈㄥ)輕(ㄑㄧㄥ)輕(ㄑㄧㄥ)吹(ㄔㄨㄟ)。
  以 '# ' 開頭的行 → 標題（同樣會標 ruby）。空行 → 空段落。

用法：
  python3 bopomofo-docx.py 輸入.md -o ~/Desktop/輸出.docx
  python3 bopomofo-docx.py 輸入.md -o out.docx --base-font 標楷體 --size 16 --ruby-size 9
  python3 bopomofo-docx.py 輸入.md -o out.docx --mode font --font BpmfZihiKaiStd
"""
import argparse
import re
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.enum.text import WD_ALIGN_PARAGRAPH
except ImportError:
    sys.exit("需要 python-docx：pip install python-docx")

# 一個漢字後接 (注音)。漢字範圍含基本+擴展A+相容區+疊字符。
TOKEN_RE = re.compile(r'([㐀-鿿豈-﫿々])\(([^)]+)\)')


def set_run_fonts(rpr, font_name, sz_halfpt):
    rfonts = OxmlElement('w:rFonts')
    rfonts.set(qn('w:ascii'), font_name)
    rfonts.set(qn('w:hAnsi'), font_name)
    rfonts.set(qn('w:eastAsia'), font_name)
    rpr.append(rfonts)
    sz = OxmlElement('w:sz'); sz.set(qn('w:val'), str(sz_halfpt)); rpr.append(sz)
    szcs = OxmlElement('w:szCs'); szcs.set(qn('w:val'), str(sz_halfpt)); rpr.append(szcs)


def make_text_run(text, font_name, sz_halfpt):
    r = OxmlElement('w:r')
    rpr = OxmlElement('w:rPr')
    set_run_fonts(rpr, font_name, sz_halfpt)
    r.append(rpr)
    t = OxmlElement('w:t')
    t.set(qn('xml:space'), 'preserve')
    t.text = text
    r.append(t)
    return r


def make_ruby_run(base_char, ruby_text, font_name, base_half, ruby_half):
    """產生一個 <w:r><w:ruby>…</w:ruby></w:r>：base_char 上方標 ruby_text。"""
    r = OxmlElement('w:r')
    ruby = OxmlElement('w:ruby')

    # rubyPr：子元素順序固定 rubyAlign, hps, hpsRaise, hpsBaseText, lid
    rubypr = OxmlElement('w:rubyPr')
    align = OxmlElement('w:rubyAlign'); align.set(qn('w:val'), 'distributeSpace'); rubypr.append(align)
    hps = OxmlElement('w:hps'); hps.set(qn('w:val'), str(ruby_half)); rubypr.append(hps)
    raise_ = OxmlElement('w:hpsRaise'); raise_.set(qn('w:val'), str(base_half)); rubypr.append(raise_)
    basetext = OxmlElement('w:hpsBaseText'); basetext.set(qn('w:val'), str(base_half)); rubypr.append(basetext)
    lid = OxmlElement('w:lid'); lid.set(qn('w:val'), 'zh-TW'); rubypr.append(lid)
    ruby.append(rubypr)

    rt = OxmlElement('w:rt')
    rt.append(make_text_run(ruby_text, font_name, ruby_half))
    ruby.append(rt)

    base = OxmlElement('w:rubyBase')
    base.append(make_text_run(base_char, font_name, base_half))
    ruby.append(base)

    r.append(ruby)
    return r


def fill_ruby(p, line, font_name, base_half, ruby_half):
    pos = 0
    for m in TOKEN_RE.finditer(line):
        if m.start() > pos:
            p._p.append(make_text_run(line[pos:m.start()], font_name, base_half))
        p._p.append(make_ruby_run(m.group(1), m.group(2).strip(), font_name, base_half, ruby_half))
        pos = m.end()
    if pos < len(line):
        p._p.append(make_text_run(line[pos:], font_name, base_half))


def fill_font(p, line, font_name, base_half):
    """font 模式：去掉括號注音，整段設成注音字體（字體自動畫注音）。"""
    plain = TOKEN_RE.sub(lambda m: m.group(1), line)
    p._p.append(make_text_run(plain, font_name, base_half))


def add_line(doc, line, mode, ruby_font, font_font, base_half, ruby_half, center=False):
    p = doc.add_paragraph()
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if mode == 'ruby':
        fill_ruby(p, line, ruby_font, base_half, ruby_half)
    else:
        fill_font(p, line, font_font, base_half)
    return p


def main():
    ap = argparse.ArgumentParser(description="行內注音 Markdown → Word .docx（注音標註）")
    ap.add_argument('input', help='輸入的 .md / .txt（行內注音格式）')
    ap.add_argument('-o', '--output', required=True, help='輸出 .docx 路徑（建議 ~/Desktop/…）')
    ap.add_argument('--mode', choices=['ruby', 'font'], default='ruby')
    ap.add_argument('--base-font', default='標楷體', help='ruby 模式漢字字體（預設 標楷體）')
    ap.add_argument('--font', default='BpmfZihiKaiStd', help='font 模式用的注音字體')
    ap.add_argument('--size', type=float, default=16.0, help='漢字大小 pt（預設 16）')
    ap.add_argument('--ruby-size', type=float, default=9.0, help='注音大小 pt（預設 9）')
    ap.add_argument('--title', default=None, help='文件標題（置中、較大字；同樣會標 ruby）')
    args = ap.parse_args()

    text = Path(args.input).expanduser().read_text(encoding='utf-8')
    base_half = int(round(args.size * 2))
    ruby_half = int(round(args.ruby_size * 2))
    out = Path(args.output).expanduser()

    doc = Document()
    doc.styles['Normal'].paragraph_format.line_spacing = 1.9  # 拉寬讓 ruby 不擠

    if args.title:
        add_line(doc, args.title, args.mode, args.base_font, args.font,
                 int(round(args.size * 2 * 1.4)), int(round(args.ruby_size * 2 * 1.2)), center=True)

    for raw in text.splitlines():
        line = raw.rstrip('\n')
        if not line.strip():
            doc.add_paragraph()
            continue
        if line.startswith('# '):
            add_line(doc, line[2:].strip(), args.mode, args.base_font, args.font,
                     int(round(args.size * 2 * 1.3)), int(round(args.ruby_size * 2 * 1.15)))
            continue
        add_line(doc, line, args.mode, args.base_font, args.font, base_half, ruby_half)

    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out))
    print(f"已存檔: {out}")
    if args.mode == 'font':
        print(f"⚠️ font 模式：請確認系統已安裝字體「{args.font}」；破音字需用 ButTaiwan 網頁工具補 IVS。")


if __name__ == '__main__':
    main()
