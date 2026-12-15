
from PIL import Image, ImageDraw, ImageFont
import os
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "shared"))
from lesson_paths import lesson_dir as _lesson_dir
R = _lesson_dir() + "/storyboard"
ids=[("05","05-demo-environment-code","Environment and code walk"),("06","06-demo-run","The run"),("12","12-demo-severity-run","The lab copy run"),("15","15-demo-build","Build the two files"),("16","16-demo-install-run","Install both, run the one test"),("17","17-demo-defect-a","Copy A: the correct password is rejected"),("18","18-demo-defect-b","Copy B: any password signs in"),("19","19-board-interpretation-3","What one passing test proves"),("21","21-board-goal-check","Goal check"),("22","22-board-practice","Practice")]
fp="/usr/share/fonts/truetype/sand-box/google/IBM Plex Sans/IBMPlexSans-VariableFont_wdth,wght.ttf"
def mk(sz,w):
    f=ImageFont.truetype(fp,sz)
    try: f.set_variation_by_axes([w,100])
    except Exception: pass
    return f
F=mk(28,400); FB=mk(30,600); FT=mk(44,600)
TW,TH=760,428; G=30; HEAD=170; ROW=TH+70
W=2*TW+3*G; H=HEAD+len(ids)*(ROW)+G
im=Image.new("RGB",(W,H),(255,255,255)); d=ImageDraw.Draw(im)
d.text((G,24),"Lesson 9: changed panels after the PC checks, old next to new",font=FT,fill=(22,22,22))
d.text((G,84),"Left: approved board (placeholders, studio box output). Right: after E0 to E6 on the PC.",font=F,fill=(22,22,22))
d.text((G,116),"Run on 13 Dec 2026. Unchanged panels are not shown.",font=F,fill=(22,22,22))
for i,(pid,nm,t) in enumerate(ids):
    y=HEAD+i*ROW
    d.text((G,y),f"{pid}  {t}",font=FB,fill=(22,22,22))
    for j,(dirn,lab) in enumerate((("frames-prev-approved","OLD (approved)"),("frames","NEW"))):
        x=G+j*(TW+G)
        t_=Image.open(f"{R}/{dirn}/{nm}.png").convert("RGB").resize((TW,TH),Image.LANCZOS)
        im.paste(t_,(x,y+40)); d.rectangle([x-1,y+39,x+TW,y+40+TH],outline=(22,22,22),width=2)
        d.text((x+TW-d.textlength(lab,font=F)-6,y+4),lab,font=F,fill=(22,22,22))
im.save(f"{R}/changed-panels-old-new.png"); print(im.size)
