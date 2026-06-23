#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build-srt-from-segments.py — 由「逐字稿(分段) + 各段語音時長」建出精準 SRT 字幕。

適用 HyperFrame 旁白影片：旁白由 s1..sN 段串接（中間 sil），逐字稿每段一段文字。
把每段文字切成短句、依該段時間窗按字數比例分配，產出可燒進畫面的 SRT。

用法：
  build-srt-from-segments.py --md 逐字稿.md --segdir <專案目錄> --out subs.srt
    --md     ：逐字稿 markdown（每個「### 段落」下有一行以 '>' 開頭的旁白）
    --segdir ：含 s1_norm.wav..sN_norm.wav 與 sil.wav 的目錄
    --out    ：輸出 SRT
"""
import argparse, re, subprocess, sys
from pathlib import Path

def dur(p):
    try:
        return float(subprocess.check_output(
            ["ffprobe","-hide_banner","-loglevel","error","-show_entries","format=duration",
             "-of","csv=p=0",str(p)]).decode().strip())
    except Exception:
        return 0.0

def parse_segments(md):
    """回傳每段的旁白文字（依 ### 段落 順序）。"""
    segs, cur, in_seg = [], [], False
    for line in Path(md).read_text(encoding="utf-8").splitlines():
        if re.match(r"^#{2,3}\s*段落", line):
            if cur: segs.append(" ".join(cur)); cur=[]
            in_seg = True; continue
        if in_seg and line.lstrip().startswith(">"):
            t = line.lstrip()[1:].strip()
            if t and "全片" not in t and "旁白：" not in t:
                cur.append(t)
    if cur: segs.append(" ".join(cur))
    return segs

def split_caption(text, maxlen=22):
    """切成適合單行字幕的短句：先依句末標點，過長再依逗頓號切。"""
    parts = re.split(r"(?<=[。！？])", text)
    out = []
    for p in parts:
        p = p.strip()
        if not p: continue
        if len(p) <= maxlen:
            out.append(p)
        else:
            buf = ""
            for piece in re.split(r"(?<=[，、；：])", p):
                if len(buf)+len(piece) <= maxlen:
                    buf += piece
                else:
                    if buf: out.append(buf.strip("，、；："));
                    buf = piece
            if buf: out.append(buf.strip("，、；："))
    return [c for c in out if c]

def ts(sec):
    h=int(sec//3600); m=int(sec%3600//60); s=int(sec%60); ms=int(round((sec-int(sec))*1000))
    if ms==1000: s+=1; ms=0
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--md",required=True); ap.add_argument("--segdir",required=True)
    ap.add_argument("--out",required=True); ap.add_argument("--maxlen",type=int,default=22)
    a=ap.parse_args()
    segs=parse_segments(a.md)
    if not segs: sys.exit("✗ 解析不到段落旁白")
    segdir=Path(a.segdir)
    sil=dur(segdir/"sil.wav")
    durs=[dur(segdir/f"s{i+1}_norm.wav") or dur(segdir/f"s{i+1}.wav") for i in range(len(segs))]
    print(f"段落 {len(segs)}；時長 {['%.1f'%d for d in durs]}；sil {sil:.2f}s", file=sys.stderr)

    cues=[]; offset=0.0
    for i,(text,d) in enumerate(zip(segs,durs)):
        caps=split_caption(text,a.maxlen)
        total=sum(len(c) for c in caps) or 1
        t=offset
        for c in caps:
            span=d*len(c)/total
            cues.append((t, t+span, c)); t+=span
        offset += d + (sil if i < len(segs)-1 else 0)

    with open(a.out,"w",encoding="utf-8") as f:
        for n,(st,en,tx) in enumerate(cues,1):
            f.write(f"{n}\n{ts(st)} --> {ts(en)}\n{tx}\n\n")
    print(f"已寫 {len(cues)} 句字幕 → {a.out}")

if __name__=="__main__": main()
