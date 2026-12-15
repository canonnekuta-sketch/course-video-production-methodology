#!/usr/bin/env python3
# Adapted from video 4: placeholder frames never say Met; boards use black plus at most two accents; bottom 200 px clear; no dashes, user paths or hand/pointer words.
import json,os,re
from PIL import Image
import os as _os, sys as _sys  # tools copy: point at <lesson>/storyboard
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "shared"))
from lesson_paths import lesson_dir as _lesson_dir
ROOT=_lesson_dir()+"/storyboard"
names=json.load(open(f"{ROOT}/src/frame-names.json"))
acc={"blue":(0x1D,0x4E,0xD8),"green":(0x04,0x78,0x57),"red":(0xB9,0x1C,0x1C),"orange":(0xB4,0x53,0x09),"purple":(0x6D,0x28,0xD9)}
out=[]
for nm in names:
    im=Image.open(f"{ROOT}/frames/{nm}.png").convert("RGB"); w,h=im.size
    band=im.crop((0,880,w,h)); bad=sum(1 for p in band.getdata() if p!=(255,255,255))
    corners=[im.getpixel(c) for c in [(0,0),(w-1,0),(0,879),(w-1,879)]]
    small=im.resize((480,270)); cnt={k:0 for k in acc}
    for p in small.getdata():
        for k,c in acc.items():
            if sum(abs(p[i]-c[i]) for i in range(3))<40: cnt[k]+=1
    used=[k for k,v in cnt.items() if v>=15]
    html=open(f"{ROOT}/html/{nm}.html").read(); text=re.sub(r"<style>.*?</style>","",html,flags=re.S)
    dashes=len(re.findall("[\u2013\u2014]",text))
    users=len(re.findall(r"Users\\\\|C:\\\\|/home/",text))
    plain=re.sub(r"<[^>]+>"," ",text)
    met=len(re.findall(r"\bMet\b",plain)) if ("TO RUN" in text or "[" in plain) else 0
    meta=len(re.findall(r"\b(hand|pointer|cursor|watermark)\b",plain,re.I))
    out.append((nm,(w,h),bad,all(c==(255,255,255) for c in corners),used,dashes,users,met,meta))
ok=True
for o in out:
    flag=o[1]!=(1920,1080) or o[2]>0 or not o[3] or o[5] or o[6] or o[7] or o[8] or ("demo" not in o[0] and len(o[4])>2)
    ok=ok and not flag
    print(("FAIL " if flag else "ok   ")+f"{o[0]:34s} size={o[1]} band_nonwhite={o[2]} corners_white={o[3]} accents={o[4]} dashes={o[5]} userpaths={o[6]} met_on_placeholder={o[7]} hand_words={o[8]}")
print("ALL PASS" if ok else "SOME FAIL")

# second pass: accent colours counted from the HTML (the pixel count above cannot see thin strokes)
m={"blue":["#1D4ED8","#EFF6FF"],"green":["#047857","#ECFDF5"],"red":["#B91C1C","#FEF2F2"],"orange":["#B45309","#FFFBEB"],"purple":["#6D28D9","#F5F3FF"]}
bad2=0
for nm in names:
    h=re.sub(r"<style>.*?</style>","",open(f"{ROOT}/html/{nm}.html").read(),flags=re.S).upper()
    used=[k for k,v in m.items() if any(x.upper() in h for x in v)]
    flag=("-demo-" not in nm) and len(used)>2
    bad2+=flag
    print(("FAIL " if flag else "ok   ")+f"accents {nm:36s} {used}")
print("ACCENT CHECK ALL PASS" if not bad2 else f"ACCENT CHECK {bad2} FAIL")
