#!/usr/bin/env python3
import json, os, glob
from PIL import Image, ImageDraw, ImageFont
import os as _os, sys as _sys  # tools copy: point at <lesson>/storyboard
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "shared"))
from lesson_paths import lesson_dir as _lesson_dir
ROOT=_lesson_dir()+"/storyboard"
names=json.load(open(f"{ROOT}/src/frame-names.json"))
fp="/usr/share/fonts/truetype/sand-box/google/IBM Plex Sans/IBMPlexSans-VariableFont_wdth,wght.ttf"
fb=fp
def mk(sz,w):
    f=ImageFont.truetype(fp,sz)
    try: f.set_variation_by_axes([w,100])
    except Exception as e: print("var",e)
    return f
F=mk(26,400); FB=mk(28,600); FT=mk(40,600)
TW,TH=600,338; GAP=30; COLS=3; CAP=48; HEAD=130
rows=(len(names)+COLS-1)//COLS
W=COLS*TW+(COLS+1)*GAP; H=HEAD+rows*(TH+CAP+GAP)+GAP
im=Image.new("RGB",(W,H),(255,255,255)); d=ImageDraw.Draw(im)
d.text((GAP,24),"Storyboard: Risk-Based Testing: What Should You Automate First? (lesson 9)",font=FT,fill=(22,22,22))
d.text((GAP,78),"Status: approved by the owner 13 Dec 2026, render not allowed. DEMO: real PC output (05, 06, 12, 15 to 18), run on main a42b039. Script v8.",font=F,fill=(22,22,22))
titles={'01': 'Hook', '02': 'Goal', '03': 'Five terms', '04': 'Prediction 1', '05': 'Environment and code', '06': 'The run', '07': 'Interpretation 1', '08': 'Five steps', '09': 'Android layers', '10': 'Feasibility, cadence', '11': 'Prediction 2', '12': 'Lab copy run', '13': 'Severity rule', '14': 'QE Lab, prediction 3', '15': 'Build (PC run)', '16': 'Install, run (PC run)', '17': 'Copy A (PC run)', '18': 'Copy B (PC run)', '19': 'Interpretation 3', '20': 'Misconception', '21': 'Goal check', '22': 'Practice', '23a': 'Checklist, part 1', '23b': 'Checklist, part 2', '24': 'Limits'}
for i,nm in enumerate(names):
    r,c=divmod(i,COLS); x=GAP+c*(TW+GAP); y=HEAD+r*(TH+CAP+GAP)
    t=Image.open(f"{ROOT}/frames/{nm}.png").convert("RGB").resize((TW,TH),Image.LANCZOS)
    im.paste(t,(x,y)); d.rectangle([x-1,y-1,x+TW,y+TH],outline=(22,22,22),width=2)
    # bottom 200px caption band marker (thin line)
    by=y+int(TH*880/1080); d.line([x,by,x+TW,by],fill=(150,150,150),width=1)
    fid=nm.split("-")[0]; kind="BOARD" if "-board-" in nm else "DEMO CAPTURE"
    d.text((x,y+TH+8),f"{fid}  {kind}",font=FB,fill=(22,22,22))
    d.text((x+d.textlength(f"{fid}  {kind}",font=FB)+16,y+TH+10),titles[fid],font=F,fill=(22,22,22))
im.save(f"{ROOT}/contact-sheet.png"); print(im.size)
