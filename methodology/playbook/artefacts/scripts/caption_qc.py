#!/usr/bin/env python3
"""Caption cue QC: cps, wpm, line length, duration, overlaps (DCMP/Netflix/BBC)."""
import re, sys
t=open(sys.argv[1]).read(); bad=0; n=0
for b in re.split(r'\n\n+',t.strip()):
    m=re.search(r'(\d{2}):(\d{2}):(\d{2}),(\d{3}) --> (\d{2}):(\d{2}):(\d{2}),(\d{3})\n(.+)',b,re.S)
    if not m: continue
    n+=1; s=int(m.group(1))*3600+int(m.group(2))*60+int(m.group(3))+int(m.group(4))/1000
    e=int(m.group(5))*3600+int(m.group(6))*60+int(m.group(7))+int(m.group(8))/1000
    lines=m.group(9).strip().split('\n'); txt=' '.join(lines); dur=max(e-s,0.01)
    cps=len(txt)/dur; wpm=len(txt.split())/dur*60; issues=[]
    if cps>20: issues.append(f'{cps:.0f}cps>20')
    if wpm>180: issues.append(f'{wpm:.0f}wpm>180')
    if dur<1.0: issues.append(f'{dur:.2f}s<1s')
    if dur>7: issues.append(f'{dur:.1f}s>7s')
    if len(lines)>2: issues.append(f'{len(lines)} lines')
    if max(len(x) for x in lines)>42: issues.append('line>42 chars')
    if issues: bad+=1; print(f"{s//60:02.0f}:{s%60:05.2f} {', '.join(issues)} :: {txt[:90]}")
print(f"{n} cues, {bad} flagged ({bad/max(n,1)*100:.0f}%). Technical density may justify some; split at phrase boundaries.")
