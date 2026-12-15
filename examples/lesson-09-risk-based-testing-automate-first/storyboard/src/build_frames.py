#!/usr/bin/env python3
"""Storyboard frame generator for video 9, Risk-Based Testing: What Should You Automate First? (helpers copied from video 7) (white board, #FFFFFF). Writes html/, frames/ PNG, contact sheet, board JSON.
Frames are storyboard stills for approval, not final renders. Values in [BRACKETS] are placeholders for the real run."""
import json, os, subprocess, sys, html as H
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK="#161616"; BL="#1D4ED8"; GR="#047857"; RD="#B91C1C"; OR="#B45309"; PU="#6D28D9"
BLt="#EFF6FF"; GRt="#ECFDF5"; RDt="#FEF2F2"; ORt="#FFFBEB"; PUt="#F5F3FF"
e = H.escape

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1920px;height:1080px;background:#FFFFFF;overflow:hidden}
body{font-family:'IBM Plex Sans',sans-serif;color:#161616;position:relative}
.abs{position:absolute}
.box{position:absolute;display:flex;flex-direction:column;justify-content:center;border-style:solid}
.t{font-size:38px;line-height:1.25}.tb{font-weight:600}.h1{font-size:58px;font-weight:600;line-height:1.15}
.h2{font-size:48px;font-weight:600;line-height:1.15}.s{font-size:32px;line-height:1.25}.xs{font-size:26px;line-height:1.25}
.m{font-family:'IBM Plex Mono',monospace;font-size:32px;line-height:1.3}.ms{font-family:'IBM Plex Mono',monospace;font-size:28px;line-height:1.3}
.c{text-align:center;align-items:center}
.chip{position:absolute;display:flex;align-items:center;font-size:26px;gap:12px;white-space:nowrap}
.sw{width:24px;height:24px;border-radius:6px;display:inline-block}
.pill{position:absolute;border-style:solid;border-radius:999px;display:flex;align-items:center;justify-content:center;white-space:nowrap}
svg{position:absolute;left:0;top:0}
"""

def box(x,y,w,h,stroke=INK,fill="#FFFFFF",inner="",dash=False,sw=4,rad=18,pad=22,cls="",just="center",align="flex-start"):
    st = "dashed" if dash else "solid"
    return (f'<div class="box {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-color:{stroke};border-width:{sw}px;'
            f'border-style:{st};background:{fill};border-radius:{rad}px;padding:{pad}px;justify-content:{just};align-items:{align};{"text-align:center;" if align=="center" else ""}">{inner}</div>')
def txt(x,y,w,inner,cls="t",color=INK,align="left",h=None):
    hh = f"height:{h}px;" if h else ""
    return f'<div class="abs {cls}" style="left:{x}px;top:{y}px;width:{w}px;{hh}color:{color};text-align:{align}">{inner}</div>'
def chip(x,y,color,text):
    return f'<div class="chip" style="left:{x}px;top:{y}px"><span class="sw" style="background:{color}"></span><span>{e(text)}</span></div>'
def pill(x,y,w,h,stroke,fill,text,cls="s",color=INK,dash=False,sw=4):
    return (f'<div class="pill {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-color:{stroke};border-width:{sw}px;'
            f'background:{fill};color:{color};border-style:{"dashed" if dash else "solid"}">{e(text)}</div>')
def arrow(x1,y1,x2,y2,color=INK,sw=5):
    import math
    a=math.atan2(y2-y1,x2-x1); L=22; W=12
    bx=x2-L*math.cos(a); by=y2-L*math.sin(a)
    p1=(bx+W*math.sin(a),by-W*math.cos(a)); p2=(bx-W*math.sin(a),by+W*math.cos(a))
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>')
def tick(x,y,s=44,color=GR):
    return f'<polyline points="{x},{y+s*0.55} {x+s*0.38},{y+s*0.95} {x+s},{y+s*0.05}" fill="none" stroke="{color}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(x,y,s=44,color=RD):
    return (f'<line x1="{x}" y1="{y}" x2="{x+s}" y2="{y+s}" stroke="{color}" stroke-width="9" stroke-linecap="round"/>'
            f'<line x1="{x+s}" y1="{y}" x2="{x}" y2="{y+s}" stroke="{color}" stroke-width="9" stroke-linecap="round"/>')
def phone(x,y,w,h,sw=6):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="none" stroke="{INK}" stroke-width="{sw}"/>'
            f'<rect x="{x+16}" y="{y+16}" width="{w-32}" height="{h-32}" rx="20" fill="none" stroke="{INK}" stroke-width="2"/>')
def curve(x1,y1,cx,cy,x2,y2,color=INK,sw=5):
    import math
    a=math.atan2(y2-cy,x2-cx); L=22; W=12
    bx=x2-L*math.cos(a); by=y2-L*math.sin(a)
    p1=(bx+W*math.sin(a),by-W*math.cos(a)); p2=(bx-W*math.sin(a),by+W*math.cos(a))
    return (f'<path d="M{x1},{y1} Q{cx},{cy} {bx:.1f},{by:.1f}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>')

def page(body, svg=""):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}<svg width="1920" height="1080" viewBox="0 0 1920 1080">{svg}</svg></body></html>'

def n(label, color=INK):  # number badge
    return f'<span style="display:inline-flex;width:54px;height:54px;border-radius:50%;border:4px solid {color};align-items:center;justify-content:center;font-weight:600;font-size:30px;margin-right:16px;flex:none">{label}</span>'


TORUN_STYLE = "dashed"
def torun(x,y,w,h,label,sub=""):
    inner=f'<div class="s tb" style="color:#B45309">TO RUN</div><div class="s" style="margin-top:6px">{e(label)}</div>'+(f'<div class="xs" style="margin-top:6px">{e(sub)}</div>' if sub else "")
    return box(x,y,w,h,OR,"#FFFFFF",inner,dash=True,sw=4,pad=20,just="center",align="flex-start")
def mono_lines(lines, fs=26, color=INK):
    return "".join(f'<div class="ms" style="font-size:{fs}px;white-space:pre;color:{color}">{e(l)}</div>' for l in lines)
def srow(y,h,k,action,expect,dash=False):
    acts="".join(f'<div class="ms" style="font-size:24px">{e(a)}</div>' if m else f'<div class="s">{e(a)}</div>' for a,m in action)
    col=OR if dash else INK
    return box(210,y,1500,h,col,"#FFFFFF",f'<div style="display:flex;align-items:center;width:100%">{n(k,col)}<div style="flex:1">{acts}</div><div class="s" style="width:430px;flex:none;color:{col}">{e(expect)}</div></div>',sw=3,pad=16,dash=dash)
def demo(num, title, wire, items, sv="", lfs=30, lmb=10):
    b=box(30,30,1860,850,INK,"#FFFFFF","",dash=True,sw=3,rad=10,pad=0)
    b+=f'<div class="abs s tb" style="left:60px;top:56px;background:#161616;color:#FFFFFF;padding:8px 22px;border-radius:999px;font-size:28px">PLACEHOLDER {num}: real capture goes here. Not a recording.</div>'
    b+=txt(60,126,940,f'<div class="h2" style="font-size:42px">{e(title)}</div>')
    b+=wire
    lis="".join(f'<div class="s" style="font-size:{lfs}px;margin-bottom:{lmb}px;padding-left:34px;text-indent:-34px">&#9632;&nbsp; {e(i)}</div>' for i in items)
    b+=txt(1030,126,820,'<div class="xs tb" style="margin-bottom:14px">The real capture must show</div>'+lis,"s")
    return page(b,sv)
def wf(x,y,w,h,label,lines=None,fs=24,stroke=INK):
    inner=f'<div class="xs tb" style="margin-bottom:8px">{e(label)}</div>'
    for l in (lines or []): inner+=f'<div class="ms" style="font-size:{fs}px;white-space:pre">{e(l)}</div>'
    return box(x,y,w,h,stroke,"#FFFFFF",inner,dash=True,sw=3,rad=12,pad=18,just="flex-start",align="flex-start")

import textwrap
def tw(x,y,w,h,label,lines,fs=22,stroke=INK,pad=18):
    maxc=int((w-2*pad-8)/(fs*0.6))
    out=""
    for l in lines:
        col=INK
        if isinstance(l,tuple): l,col=l
        lead=len(l)-len(l.lstrip(" "))
        parts=textwrap.wrap(l.strip(),width=maxc,initial_indent=" "*lead,subsequent_indent=" "*(lead+4),break_long_words=True,break_on_hyphens=False) or [""]
        for p in parts: out+=f'<div class="ms" style="font-size:{fs}px;white-space:pre;color:{col};line-height:1.28">{e(p)}</div>'
    inner=f'<div class="xs tb" style="margin-bottom:8px;font-size:22px">{e(label)}</div>'+out
    return box(x,y,w,h,stroke,"#FFFFFF",inner,sw=3,rad=12,pad=pad,just="flex-start",align="flex-start")
def cap(num,title,wins,extra="",label="Real capture, stored output, 13 Dec 2026"):
    b=txt(60,40,1300,f'<div class="h2" style="font-size:42px">{e(title)}</div>')
    b+=f'<div class="abs xs" style="right:60px;top:52px;border:3px solid #161616;border-radius:999px;padding:6px 20px;font-size:22px">{e(label)}</div>'
    return page(b+wins+extra)

REPO="/workspace/studio/mobile-qe/repo"
RUNS="/workspace/studio/mobile-qe/videos/09-risk-based-testing-automate-first/feasibility"
DEMO=open(f"{REPO}/lessons/09/demo.py").read().splitlines()
OUT=[l for l in open(f"{RUNS}/python-runs/run1.out").read().splitlines() if not l.startswith("exit")]
SEV=[l for l in open(f"{RUNS}/python-runs/severity.out").read().splitlines() if not l.startswith("exit")]
EX1=[l for l in open(f"{RUNS}/python-runs/ex1_login_likelihood5.out").read().splitlines() if not l.startswith("exit")]
EX2=[l for l in open(f"{RUNS}/python-runs/ex2_playback_likelihood3.out").read().splitlines() if not l.startswith("exit")]
def H2t(t): return txt(210,40,1500,t,"h2")
def claim(y,h,col,tint,html_,sw=4): return box(210,y,1500,h,col,tint,f'<div class="s">{html_}</div>',sw=sw,pad=24,align="flex-start")
def nd(x,y,w,h,label,col=BL,tint=BLt,dash=False,cls="s tb"):
    return box(x,y,w,h,col,tint,f'<div class="{cls}" style="text-align:center;width:100%">{label}</div>',sw=4,pad=10,align="center",dash=dash)
def B(t,col=BL): return f'<span class="tb" style="color:{col}">{e(t)}</span>'
frames=[]

# ---- 01 Hook
b="";sv=""
b+=H2t("Which behaviour gets a test first?")
b+=txt(210,130,1500,'<div class="s">An imaginary media app, and a team with little time before its next release.</div>',"s")
for i,(t,sub) in enumerate([("Playback","plays a media file"),("Sign-in","checks a user name and password"),("Colour preference","stores a theme choice")]):
    b+=box(210+i*520,210,460,230,BL,BLt,f'<div class="t tb" style="color:#1D4ED8">{e(t)}</div><div class="s" style="margin-top:12px">{e(sub)}</div>',sw=4,pad=26,just="flex-start")
b+=box(210,480,1500,110,INK,"#FFFFFF",'<div class="s">Lesson 3 chose which <span class="tb">devices</span> to test on. The next question is which <span class="tb">behaviours</span> to test first.</div>',sw=3,pad=22,align="flex-start")
b+=claim(630,170,PU,PUt,'Any of the three can break. The order in which the team writes its tests decides which failures it catches before users meet them.')
frames.append(("01","board","hook",page(b,sv)))

# ---- 02 Goal
b="";sv=""
b+=pill(210,60,170,62,PU,PUt,"Goal","t",PU)
b+=txt(210,150,1500,"Risk-Based Testing: What Should You Automate First?","h1")
G=[("1","Say","what a risk score is made of, and what it can and cannot tell a team"),("2","Run","the Python model that ranks three behaviours, and account for every line it prints"),("3","Choose","the first automated check for QE Lab, run it on an emulator, and say what it proves")]
for i,(k,a,c) in enumerate(G):
    x=210+i*520
    b+=box(x,330,460,340,INK,"#FFFFFF",f'<div class="t tb" style="display:flex;align-items:center">{n(k)}{e(a)}</div><div class="s" style="margin-top:18px">{e(c)}</div>',pad=28,just="flex-start")
sv+=arrow(674,500,726,500)+arrow(1194,500,1246,500)
b+=txt(210,710,1500,"Every rating in this lesson is invented for teaching. None is measured.","t",PU)
frames.append(("02","board","goal",page(b,sv)))

# ---- 03 Terms
b="";sv=""
b+=H2t("Five terms")
D=[("Risk","a failure that might happen, such as sign-in rejecting a correct password"),("Impact","how bad the failure would be, rated 1 (minor) to 5 (severe)"),("Likelihood","how probable the failure is, rated 1 (unlikely) to 5 (very likely), on a scale the team chooses"),("Ordinal score","a rating whose order means something and whose gaps do not: 4 is higher than 3, not a measured third more likely"),("Risk-based testing","test choice and priority follow risk types and risk levels (ISTQB wording, paraphrased)")]
for i,(t,d) in enumerate(D):
    b+=box(210,130+i*140,1500,124,INK,"#FFFFFF",f'<div class="s">{B(t)}: {e(d)}</div>',sw=3,pad=18)
frames.append(("03","board","terms",page(b,sv)))

# ---- 04 Prediction 1
b="";sv=""
b+=H2t("Prediction 1: which ranks highest?")
for j,(hd,x,w) in enumerate([("Behaviour",210,500),("Impact",730,220),("Likelihood",970,260),("Score",1250,220)]):
    b+=txt(x,140,w,f'<div class="s tb">{hd}</div>',"s")
rows=[("playback","5","4"),("login","5","3"),("colour preference","1","2")]
for i,(nm,im,li) in enumerate(rows):
    y=190+i*100
    b+=box(210,y,500,84,INK,"#FFFFFF",f'<div class="ms">{nm}</div>',sw=3,pad=16)
    b+=box(730,y,220,84,BL,BLt,f'<div class="t tb c" style="text-align:center">{im}</div>',sw=3,pad=10,align="center")
    b+=box(970,y,260,84,BL,BLt,f'<div class="t tb" style="text-align:center">{li}</div>',sw=3,pad=10,align="center")
    b+=box(1250,y,220,84,BL,"#FFFFFF",'<div class="t tb" style="text-align:center">?</div>',sw=3,pad=10,align="center",dash=True)
b+=txt(210,500,1500,'<div class="s">Rule: multiply impact by likelihood, then sort from the largest product to the smallest.</div>',"s")
b+=box(210,590,1500,200,BL,BLt,'<div class="s tb" style="color:#1D4ED8">Prediction 1</div><div class="t" style="margin-top:10px">Which behaviour ranks highest, and what is its score?</div>',sw=4,pad=24,just="flex-start")
frames.append(("04","board","prediction-1",page(b,sv)))

# ---- 05 Demo: environment and code walk
w1=tw(60,140,1100,300,"Editor: lessons/09/demo.py (lines 1 to 4)",[f"{i+1:>2} {l}" for i,l in enumerate(DEMO)],fs=21)
w2=tw(60,470,1100,170,"PowerShell, C:\\qe-l9",["PS C:\\qe-l9> py -3 --version","Python 3.13.14"],fs=24)
side=box(1200,140,660,500,INK,"#FFFFFF",'<div class="xs tb">Read on</div><div class="s" style="margin-top:8px">line 2: <span class="tb" style="color:#1D4ED8">risks</span>, a list of three tuples: name, impact, likelihood</div><div class="s" style="margin-top:10px">line 3: loop over <span class="ms" style="font-size:26px">sorted(...)</span>, key = <span class="ms" style="font-size:26px">r[1]*r[2]</span>, largest first</div><div class="s" style="margin-top:10px">line 4: print name, impact, x, likelihood, =, product</div>',sw=3,pad=22,just="flex-start")
frames.append(("05","demo","environment-code",cap("05","Environment and code walk",w1+w2+side,label="Real output, PC, 13 Dec 2026")))

# ---- 06 Demo: the run
w1=tw(60,140,1100,330,"PowerShell, C:\\qe-l9: 3 PC runs, identical output",["PS C:\\qe-l9> py -3 demo.py"]+[(l,GR) for l in OUT]+["PS C:\\qe-l9> $LASTEXITCODE",("0",GR)],fs=26)
side=box(1200,140,660,330,INK,"#FFFFFF",'<div class="s">Three lines, one per behaviour, largest product first.</div><div class="s" style="margin-top:14px">Exit status 0. PowerShell keeps it in <span class="ms" style="font-size:28px">$LASTEXITCODE</span>.</div><div class="xs" style="margin-top:16px">Three PC runs printed the same three lines, equal to the three box runs and to the reference run.</div>',sw=3,pad=22,just="flex-start")
frames.append(("06","demo","run",cap("06","The run",w1+side,label="Real output, PC, 13 Dec 2026")))

# ---- 07 Interpretation 1
b="";sv=""
b+=H2t("Playback ranks first with 20")
sc=[("playback","5 x 4 = 20",20),("login","5 x 3 = 15",15),("colour preference","1 x 2 = 2",2)]
for i,(nm,ex,v) in enumerate(sc):
    y=140+i*110
    b+=txt(210,y+14,340,f'<div class="ms">{nm}</div>',"ms")
    b+=box(560,y,int(v/20*700)+8,84,BL,BLt,'',sw=4,pad=0)
    b+=txt(560+int(v/20*700)+30,y+14,420,f'<div class="ms">{ex}</div>',"ms")
b+=box(210,480,1500,110,INK,"#FFFFFF",'<div class="s">A person typed the ratings into line 2. The model did the multiplication and the sort, nothing else.</div>',sw=3,pad=22,align="flex-start")
b+=claim(620,200,PU,PUt,'The score is <span class="tb">ordinal</span>: 20 against 15 says playback ranks higher. It does not say playback fails a third more often. The model orders work. It forecasts nothing.')
frames.append(("07","board","interpretation-1",page(b,sv)))

# ---- 08 Mechanism A: the steps
b="";sv=""
b+=H2t("Risk-based testing in five steps")
b+=nd(660,130,520,84,"Identify journeys",INK,"#FFFFFF")
b+=nd(310,270,520,84,"Assess likelihood",INK,"#FFFFFF")
b+=nd(1010,270,520,84,"Assess impact",INK,"#FFFFFF")
b+=nd(660,410,520,84,"Rank risks",OR,ORt)
b+=nd(560,550,720,84,"Choose test level and cadence",INK,"#FFFFFF")
sv+=arrow(800,216,600,266,INK,4)+arrow(1040,216,1240,266,INK,4)+arrow(600,356,800,406,INK,4)+arrow(1240,356,1040,406,INK,4)+arrow(920,496,920,546,INK,4)
b+=txt(1290,410,500,'<div class="s tb" style="color:#B45309">The model covers this step only.</div>',"s")
b+=txt(210,440,400,'<div class="xs">Journey: a path a user takes through the app.<br>Level: where a test sits.<br>Cadence: how often it runs.</div>',"xs")
b+=claim(690,170,PU,PUt,'The course source chapter names three places where mobile risk shows up: critical journeys, behaviour that differs by platform, and interruptions such as an incoming call.')
frames.append(("08","board","steps",page(b,sv)))

# ---- 09 Mechanism B: Android pyramid
b="";sv=""
b+=H2t("Choose the lowest layer that gives the right feedback")
sv+=f'<polygon points="400,150 220,520 580,520" fill="none" stroke="{BL}" stroke-width="5" stroke-linejoin="round"/>'+f'<line x1="310" y1="335" x2="490" y2="335" stroke="{BL}" stroke-width="4"/>'
b+=txt(330,420,140,'<div class="s tb" style="text-align:center;color:#1D4ED8">small</div>',"s")
b+=txt(330,235,140,'<div class="s tb" style="text-align:center;color:#1D4ED8">big</div>',"s")
b+=txt(610,160,500,'<div class="s">Small tests: a small portion of code, fast and reliable. Many.</div><div class="s" style="margin-top:20px">Big tests: broad scope, complex setups, many more issues in one go. Few.</div>',"s")
for i,(sub,cat,kind) in enumerate([("Form validator logic: checks the email address","Unit test","runs on the developer's computer"),("Critical user journey: signing in with a test account against a staging server","Release candidate test","runs on a device")]):
    y=130+i*200
    b+=box(1130,y,580,185,INK,"#FFFFFF",f'<div class="xs">{e(sub)}</div><div class="s tb" style="margin-top:8px;color:#1D4ED8">{e(cat)}</div><div class="xs">{e(kind)}</div>',sw=3,pad=18,just="flex-start")
b+=txt(210,560,1500,'<div class="xs">Source: Android Developers, Testing strategies, page last updated 8 Oct 2026. The guide calls these baselines that need not be followed strictly.</div>',"xs")
b+=claim(660,150,PU,PUt,'The ranking says which behaviours need a check. The guide'+"'"+'s layers say which kind of check fits.')
frames.append(("09","board","android-layers",page(b,sv)))

# ---- 10 Mechanism C: feasibility and cadence
b="";sv=""
b+=H2t("Feasibility and cadence")
b+=box(210,130,730,400,INK,"#FFFFFF",'<div class="s tb" style="color:#1D4ED8">Reasons to move a test up or down a layer</div><div class="s" style="margin-top:12px">infrastructure cost</div><div class="s" style="margin-top:8px">flakiness: different results on the same code</div><div class="s" style="margin-top:8px">long test times</div><div class="xs" style="margin-top:16px">A high risk that is cheap to check goes first.</div>',sw=3,pad=22,just="flex-start")
b+=box(980,130,730,400,INK,"#FFFFFF",'<div class="s tb" style="color:#1D4ED8">The guide'+"'"+'s example triggers</div><div class="s" style="margin-top:12px">unit: every commit</div><div class="s" style="margin-top:8px">application: after a change is merged</div><div class="s" style="margin-top:8px">release candidate: nightly on a phone, a foldable and a tablet; before a release, on many more devices</div>',sw=3,pad=22,just="flex-start")
b+=box(210,560,1500,100,INK,"#FFFFFF",'<div class="xs">Media players may depend on specific hardware features, which can change the shape of the pyramid. Lesson 7: when a real device adds value.</div>',sw=3,pad=18,align="flex-start")
b+=claim(690,150,PU,PUt,'Cadence is how often a check runs. Feasibility decides whether the check can be built and run at a sensible cost.')
frames.append(("10","board","feasibility-cadence",page(b,sv)))

# ---- 11 Prediction 2 with the lab copy
b="";sv=""
b+=H2t("Prediction 2: the lab copy with two more rows")
w=tw(210,130,1500,260,"lab-copies/severity/change.diff (line 2 of demo.py)",["- risks=[(\"playback\",5,4),(\"login\",5,3),(\"colour preference\",1,2)]","+ risks=[(\"playback\",5,4),(\"login\",5,3),(\"colour preference\",1,2),","+        (\"button flicker\",2,4),(\"saved data lost\",5,1)]"],fs=24)
b+=w
b+=box(210,420,730,150,BL,BLt,'<div class="s"><span class="tb" style="color:#1D4ED8">button flicker</span><br>impact 2, likelihood 4</div>',sw=3,pad=20,just="center")
b+=box(980,420,730,150,BL,BLt,'<div class="s"><span class="tb" style="color:#1D4ED8">saved data lost</span>: destroys what a user saved<br>impact 5, likelihood 1</div>',sw=3,pad=20,just="center")
b+=box(210,610,1500,190,BL,"#FFFFFF",'<div class="s tb" style="color:#1D4ED8">Prediction 2</div><div class="t" style="margin-top:10px">Where does saved data lost rank among the five rows?</div>',sw=4,pad=24,just="flex-start")
frames.append(("11","board","prediction-2",page(b,sv)))

# ---- 12 Demo severity run
w1=tw(60,140,1100,380,"PowerShell, C:\\qe-l9\\runs\\lab-copies\\severity",["PS> py -3 lab-copies\\severity\\demo.py"]+[(l,GR) for l in SEV]+["PS> $LASTEXITCODE",("0",GR)],fs=26)
side=box(1200,140,660,380,INK,"#FFFFFF",'<div class="s">Five lines, largest product first.</div><div class="s" style="margin-top:14px"><span class="ms" style="font-size:26px">saved data lost 5 x 1 = 5</span> is the fourth line.</div><div class="xs" style="margin-top:16px">PC run, exit status 0. Equal to the box run.</div>',sw=3,pad=22,just="flex-start")
frames.append(("12","demo","severity-run",cap("12","The lab copy run",w1+side,label="Real output, PC, 13 Dec 2026")))

# ---- 13 Interpretation 2
b="";sv=""
b+=H2t("Saved data lost ranks fourth")
RK=[("1","playback","20",INK),("2","login","15",INK),("3","button flicker","8",INK),("4","saved data lost","5",RD),("5","colour preference","2",INK)]
for i,(r,nm,s,c) in enumerate(RK):
    y=130+i*86
    b+=box(210,y,860,72,c,RDt if c==RD else "#FFFFFF",f'<div class="s" style="display:flex;justify-content:space-between;width:100%"><span>{r}&nbsp;&nbsp;{nm}</span><span class="tb">{s}</span></div>',sw=4 if c==RD else 3,pad=14)
b+=box(1110,130,600,300,RD,RDt,'<div class="s tb" style="color:#B91C1C">Same score, different failures</div><div class="s" style="margin-top:12px">5 x 1 = 5 and 1 x 5 = 5.</div><div class="s" style="margin-top:8px">A rare, severe failure and a frequent, trivial one both score 5.</div>',sw=4,pad=22,just="flex-start")
b+=claim(590,230,PU,PUt,'A team can add a rule that the model does not compute: <span class="tb">any behaviour with impact 5 gets a check</span>, whatever its product. The check does not have to be an automated UI test. It could be a unit test or a manual test before each release.')
frames.append(("13","board","interpretation-2",page(b,sv)))

# ---- 14 QE Lab first check, prediction 3
b="";sv=""
b+=H2t("QE Lab: the first check, and prediction 3")
b+=box(210,130,470,300,INK,"#FFFFFF",'<div class="xs tb">QE Lab journeys</div><div class="s" style="margin-top:8px">sign in</div><div class="s">offline load</div><div class="s">save</div><div class="xs" style="margin-top:12px">No media: playback has no counterpart.</div>',sw=3,pad=20,just="flex-start")
b+=box(710,130,520,300,INK,"#FFFFFF",'<div class="xs tb">Espresso test validLogin</div><div class="s" style="margin-top:8px">types <span class="ms" style="font-size:26px">student</span> and <span class="ms" style="font-size:26px">demo</span></div><div class="s">presses Sign in</div><div class="s">expects the status <span class="ms" style="font-size:26px">Home</span></div><div class="xs" style="margin-top:12px">Passes today.</div>',sw=3,pad=20,just="flex-start")
b+=box(1260,130,450,155,RD,RDt,'<div class="xs tb" style="color:#B91C1C">Copy A</div><div class="s">rejects the correct password</div>',sw=4,pad=18,just="flex-start")
b+=box(1260,305,450,125,RD,RDt,'<div class="xs tb" style="color:#B91C1C">Copy B</div><div class="s">accepts any password</div>',sw=4,pad=18,just="flex-start")
b+=box(210,480,1500,200,BL,BLt,'<div class="s tb" style="color:#1D4ED8">Prediction 3</div><div class="t" style="margin-top:10px">On which copies does validLogin fail: A, B, both or neither?</div>',sw=4,pad=24,just="flex-start")
frames.append(("14","board","qelab-prediction-3",page(b,sv)))

# ---- E demo captures (real PC output, 13 Dec 2026)
LBL="Real output, PC, 13 Dec 2026"
# 15 build
w1=tw(60,120,1800,420,"PowerShell, C:\\qe-l9\\repo\\native\\android",["PS> gradle :app:assembleDebug :app:assembleDebugAndroidTest --console=plain","> Task :app:assembleDebug","> Task :app:compileDebugAndroidTestKotlin","> Task :app:packageDebugAndroidTest","> Task :app:assembleDebugAndroidTest","",("BUILD SUCCESSFUL in 14s",GR),"60 actionable tasks: 60 executed","PS> $LASTEXITCODE",("0",GR)],fs=24)
w2=tw(60,560,1800,300,"Build output folder (app\\build\\outputs\\apk)",["androidTest\\debug\\app-debug-androidTest.apk   1708741 bytes","debug\\app-debug.apk                              836148 bytes",("two files: the test app and the app",GR)],fs=24)
frames.append(("15","demo","build",cap("15","Build the two files",w1+w2,label=LBL)))
# 16 install and run
w1=tw(60,120,1800,330,"PowerShell, C:\\qe-l9\\apk",["PS> adb devices","emulator-5554   device","PS> adb install -r -t app-debug.apk","Performing Streamed Install",("Success",GR),"PS> adb install -r -t app-debug-androidTest.apk","Performing Streamed Install",("Success",GR)],fs=24)
w2=tw(60,470,1800,390,"adb shell am instrument -w -e class org.example.qelab.LabTest#validLogin ...",["PS> adb shell am instrument -w -e class org.example.qelab.LabTest#validLogin",  "      org.example.qelab.test/androidx.test.runner.AndroidJUnitRunner","","org.example.qelab.LabTest:.","","Time: 9.714","",("OK (1 test)",GR)],fs=24)
frames.append(("16","demo","install-run",cap("16","Install both, run the one test",w1+w2,label=LBL)))
# 17 copy A
w1=tw(60,120,1800,260,"lab-copies\\defect-a\\change.diff (MainActivity.kt, the sign-in line)",[("- ... if(u.text.toString()==\"student\" && pw.text.toString()==\"demo\") showHome() else ...",RD),("+ ... if(u.text.toString()==\"student\" && pw.text.toString()==\"demo2\") showHome() else ...",GR)],fs=22)
w2=tw(60,400,1800,460,"Build, install, run (long Espresso lines shortened with ...)",["BUILD SUCCESSFUL in 6s","PS> adb install -r -t app-debug.apk",("Success",GR),"Error in validLogin(org.example.qelab.LabTest):","androidx.test.espresso.base.AssertionErrorHandler$AssertionFailedWithCauseError: ... doesn't match the selected view.",("Expected: ... view.getText() with or without transformation to match: is \"Home\"",INK),("     Got: view.getText() was \"Invalid credentials\"",RD),"Time: 8.363","There was 1 failure:",("FAILURES!!!",RD),("Tests run: 1,  Failures: 1",RD),"PS> $LASTEXITCODE  (adb prints 0 even though the test failed)"],fs=22)
frames.append(("17","demo","defect-a",cap("17","Copy A: the correct password is rejected",w1+w2,label=LBL)))
# 18 copy B
w1=tw(60,120,1800,230,"lab-copies\\defect-b\\change.diff (MainActivity.kt, the sign-in line)",[("- ... if(u.text.toString()==\"student\" && pw.text.toString()==\"demo\") showHome() else ...",RD),("+ ... if(u.text.toString()==\"student\") showHome() else ...",GR)],fs=22)
w2=tw(60,370,1800,260,"Build, install, run",["BUILD SUCCESSFUL in 6s","PS> adb install -r -t app-debug.apk",("Success",GR),"org.example.qelab.LabTest:.","Time: 8.068",("OK (1 test)",GR)],fs=24)
w3=tw(60,650,1800,220,"Cross-check with adb input: user name student, password wrongpass",["copy B installed:      status after Sign in:  Home","original app restored: status after Sign in:  Invalid credentials"],fs=24)
frames.append(("18","demo","defect-b",cap("18","Copy B: any password signs in",w1+w2+w3,label=LBL)))
# 19 interpretation 3
b="";sv=""
b+=H2t("What one passing test proves")
for i,(l,res,col,tint) in enumerate([("original app","OK (1 test)",GR,GRt),("copy A","FAILURES\nTests run: 1, Failures: 1",RD,RDt),("copy B","OK (1 test)",GR,GRt)]):
    b+=txt(210+i*520,130,460,f'<div class="s tb">{l}</div>',"s")
    inner="".join(f'<div class="s tb" style="color:{col}">{e(x)}</div>' for x in res.split("\n"))
    b+=box(210+i*520,190,460,170,col,tint,inner,sw=4,pad=20,just="center")
b+=box(210,400,1500,200,INK,"#FFFFFF",'<div class="s">The test fails when sign-in stops accepting the right password. It passes on copy B because it only ever types the right one. With adb input, copy B gives <span class="ms" style="font-size:26px">Home</span> for the password <span class="ms" style="font-size:26px">wrongpass</span>; the original app gives <span class="ms" style="font-size:26px">Invalid credentials</span>.</div>',sw=3,pad=24,just="flex-start")
b+=box(210,640,1500,170,INK,"#FFFFFF",'<div class="s tb">A passing test proves only the behaviour it asks about.</div><div class="xs" style="margin-top:8px">The adb exit status was 0 on every run, even the failing one. Read the printed result.</div>',sw=3,pad=24,just="flex-start")
frames.append(("19","board","interpretation-3",page(b,sv)))

# ---- 20 Misconception
b="";sv=""
b+=H2t("Two common beliefs")
b+=box(210,130,730,250,RD,RDt,'<div class="xs tb" style="color:#B91C1C">Belief 1</div><div class="s" style="margin-top:8px">A score of 20 means the failure is likely.</div>',sw=4,pad=22,just="flex-start")
b+=box(980,130,730,250,RD,RDt,'<div class="xs tb" style="color:#B91C1C">Belief 2</div><div class="s" style="margin-top:8px">Every high-risk behaviour needs a UI test.</div>',sw=4,pad=22,just="flex-start")
b+=box(210,410,730,330,INK,"#FFFFFF",'<div class="xs tb">Correction</div><div class="s" style="margin-top:8px">The ratings are ordinal judgments. The product only orders them. It is not a probability.</div>',sw=3,pad=22,just="flex-start")
b+=box(980,410,730,330,INK,"#FFFFFF",'<div class="xs tb">Correction</div><div class="s" style="margin-top:8px">Android'+"'"+'s guide: use the lowest layer that gives the right feedback. A bug caught by a unit test is typically fixed in minutes; an end-to-end test could take days to find it. You cannot test everything with unit tests.</div>',sw=3,pad=22,just="flex-start")
frames.append(("20","board","misconception",page(b,sv)))

# ---- 21 Goal check
b="";sv=""
b+=H2t("Goal check")
rows=[("1","Say","A risk score here is impact times likelihood, both chosen by judgment. It orders work without measuring anything."),("2","Run","Playback 20, login 15, colour preference 2, exit status 0. The lab copy ranked saved data lost fourth with 5."),("3","Choose","The two APKs built. validLogin ran alone: it passed on the original app, failed on copy A and passed on copy B, which still lets in a wrong password.")]
for i,(k,a,c) in enumerate(rows):
    y=140+i*200
    b+=box(210,y,1500,180,GR,GRt,f'<div class="t tb" style="display:flex;align-items:center">{n(k,GR)}{e(a)}<span class="s" style="margin-left:auto;color:{GR}">shown</span></div><div class="s" style="margin-top:10px">{e(c)}</div>',sw=4,pad=22,just="flex-start")
frames.append(("21","board","goal-check",page(b,sv)))

# ---- 22 Practice
b="";sv=""
b+=H2t("Practice: change one input, predict, run")
b+=box(210,130,730,110,BL,BLt,'<div class="s"><span class="tb" style="color:#1D4ED8">1</span> login likelihood 3 to 5</div>',sw=3,pad=18)
b+=box(210,250,730,250,GR,GRt,"".join(f'<div class="ms" style="font-size:26px;white-space:pre">{e(l)}</div>' for l in EX1)+'<div class="xs" style="margin-top:12px">verified on the PC and the box</div>',sw=3,pad=22,just="center")
b+=box(980,130,730,110,BL,BLt,'<div class="s"><span class="tb" style="color:#1D4ED8">2</span> playback likelihood 4 to 3</div>',sw=3,pad=18)
b+=box(980,250,730,250,GR,GRt,"".join(f'<div class="ms" style="font-size:26px;white-space:pre">{e(l)}</div>' for l in EX2)+'<div class="xs" style="margin-top:12px">verified on the PC and the box: tie, list order decides</div>',sw=3,pad=22,just="center")
b+=box(210,540,1500,190,INK,"#FFFFFF",'<div class="s">Then restore the original value, rerun, and expect the first output exactly. A person must break a tie by risk, because the model cannot.</div>',sw=3,pad=22,align="flex-start")
frames.append(("22","board","practice",page(b,sv)))

# ---- 23a/b Checklist
CL=["Check the Python version.","Open a clean folder with the lesson files.","Read the inputs and the rule in demo.py.","Write down a prediction.","Run py -3 demo.py. Record the output and the exit status.","Explain every line from the code.","Compare the result with the goal and the prediction.","Choose a level and a cadence for each behaviour. Give every impact 5 behaviour a check.","State the limits."]
def chk(fid,title,items,start):
    b="";sv=""
    b+=pill(210,50,420,62,PU,PUt,title,"s",PU)
    for i,t in enumerate(items):
        y=150+i*120
        b+=box(210,y,1500,100,INK,"#FFFFFF",f'<div class="s" style="display:flex;align-items:center">{n(str(start+i))}{e(t)}</div>',sw=3,pad=14)
    return page(b,sv)
frames.append(("23a","board","checklist-1",chk("23a","Checklist, part 1",CL[:5],1)))
frames.append(("23b","board","checklist-2",chk("23b","Checklist, part 2",CL[5:],6)))

# ---- 24 Limits
b="";sv=""
b+=pill(210,50,200,62,PU,PUt,"Limits","s",PU)
L=["The ratings are invented ordinal judgments, not measured probabilities. The product only orders them.","The Python model is arithmetic. It runs no test.","The QE Lab runs use one emulator, one test and two copies with one edited line each. They show what that test catches, not how risky QE Lab is.","Playback, the top row of the model, has no counterpart in QE Lab and was not tested. Android's guide, read on 13 Dec 2026, is a baseline."]
for i,t in enumerate(L):
    b+=box(210,140+i*160,1500,140,INK,"#FFFFFF",f'<div class="s" style="display:flex;align-items:center">{n(str(i+1))}{e(t)}</div>',sw=3,pad=16)
frames.append(("24","board","limits",page(b,sv)))

order=[f[0] for f in frames]
frames.sort(key=lambda f: order.index(f[0]))
os.makedirs(f"{ROOT}/html",exist_ok=True); os.makedirs(f"{ROOT}/frames",exist_ok=True)
OVF = """<script>window.addEventListener('load',()=>{const bad=[];document.querySelectorAll('.box,.pill').forEach((el,i)=>{if(el.clientHeight>0&&(el.scrollHeight>el.clientHeight+2||el.scrollWidth>el.clientWidth+2))bad.push('BOX '+(el.innerText||'').slice(0,40))});document.querySelectorAll('.abs').forEach(el=>{const b=el.getBoundingClientRect();el.querySelectorAll('*').forEach(c=>{const r=c.getBoundingClientRect();if(r.width>0&&(r.right>b.right+3))bad.push('WIDE '+(c.innerText||'').slice(0,40))})});document.querySelectorAll('div,span').forEach(el=>{const b=el.getBoundingClientRect();if(b.height>0&&b.bottom>880.5&&el.innerText&&el.innerText.trim()&&!el.classList.contains('box'))bad.push('BAND '+el.innerText.slice(0,30))});const d=document.createElement('pre');d.id='ovf';d.style.display='none';d.textContent='RES['+bad.join(' | ')+']';document.body.appendChild(d);});""" + "<" + "/script>"
names=[]
ONLY=set(sys.argv[1:])
for fid,kind,slug,h in frames:
    if ONLY and fid not in ONLY: continue
    base=f"{fid}-{kind}-{slug}"
    open(f"{ROOT}/html/{base}.html","w").write(h)
    png=f"{ROOT}/frames/{base}.png"
    subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=1",
        "--window-size=1920,1080","--virtual-time-budget=3000",f"--screenshot={png}",f"file://{ROOT}/html/{base}.html"],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    open(f"{ROOT}/html/.{base}.ovf.html","w").write(h.replace("</body>",OVF+"</body>"))
    r=subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--window-size=1920,1080","--virtual-time-budget=3000","--dump-dom",f"file://{ROOT}/html/.{base}.ovf.html"],capture_output=True,text=True)
    import re as _re
    m=_re.search(r"<pre id=\"ovf\"[^>]*>RES\[(.*?)\]<"+"/pre>",r.stdout,_re.S)
    os.remove(f"{ROOT}/html/.{base}.ovf.html")
    print(base, "overflow:", (m.group(1) if m else "NO-RESULT") or "none")
    names.append(base)
if not ONLY: json.dump(names,open(f"{ROOT}/src/frame-names.json","w"),indent=1)
print(len(names),"frames")