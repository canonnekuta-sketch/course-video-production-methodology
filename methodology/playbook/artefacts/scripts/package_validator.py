#!/usr/bin/env python3
"""Validate YouTube package: title, description, chapters, SRT, thumbnail."""
import argparse, re, sys
from pathlib import Path

def ts(s):
    p=[int(x) for x in s.split(':')]
    return p[0]*3600+p[1]*60+p[2] if len(p)==3 else p[0]*60+p[1]

def main():
    a=argparse.ArgumentParser(); a.add_argument('package'); a.add_argument('--srt'); a.add_argument('--thumbnail')
    args=a.parse_args(); t=Path(args.package).read_text(); fails=[]; warns=[]
    m=re.search(r'^Title:\s*(.+)$',t,re.M)
    if not m: fails.append('no Title: line')
    else:
        print(f"title ({len(m.group(1))} chars): {m.group(1)}")
        if len(m.group(1))>100: fails.append('title >100 chars')
    desc=t.split('Description:',1)[1] if 'Description:' in t else t
    desc=re.split(r'\nUpload notes',desc)[0].strip()
    print(f"description: {len(desc)} chars (limit 5000)")
    if len(desc)>5000: fails.append('description >5000, trim preserving setup/chapters/disclosure')
    if '>' in desc: fails.append("description contains '>' which YouTube rejects")
    if 'automated' not in desc.lower(): warns.append('no automated voice/typing disclosure found')
    ch=re.findall(r'^(\d{1,2}:\d{2}(?::\d{2})?)\s+(.+)$',desc,re.M)
    if ch:
        times=[ts(c[0]) for c in ch]; print(f"chapters: {len(ch)}")
        if times[0]!=0: fails.append('chapters must start 00:00')
        if len(ch)<3: fails.append('need >=3 chapters')
        for i in range(1,len(times)):
            if times[i]<=times[i-1]: fails.append(f'chapter {i} not monotonic')
            if times[i]-times[i-1]<10: fails.append(f'chapter {i} <10s after previous')
    else: warns.append('no chapters (ok only if by design)')
    if args.srt:
        s=Path(args.srt).read_text(); cues=re.findall(r'(\d{2}):(\d{2}):(\d{2}),(\d{3}) --> (\d{2}):(\d{2}):(\d{2}),(\d{3})',s)
        iv=[(int(h)*3600+int(mi)*60+int(se)+int(ms)/1000,int(h2)*3600+int(mi2)*60+int(se2)+int(ms2)/1000) for h,mi,se,ms,h2,mi2,se2,ms2 in cues]
        print(f"srt cues: {len(iv)} last ends {iv[-1][1]:.1f}s" if iv else 'srt: no cues')
        for i in range(1,len(iv)):
            if iv[i][0]<iv[i-1][1]: fails.append(f'srt overlap at cue {i+1}'); break
    if args.thumbnail:
        from PIL import Image; im=Image.open(args.thumbnail); print(f"thumbnail: {im.size}")
        if im.size[0]<1280 or im.size[1]<720: fails.append('thumbnail below 1280x720')
        if abs(im.size[0]/im.size[1]-16/9)>0.02: warns.append('thumbnail not 16:9')
    for w in warns: print('WARN',w)
    for f in fails: print('FAIL',f)
    print('PASS' if not fails else 'FAIL'); sys.exit(1 if fails else 0)
if __name__=='__main__': main()
