#!/usr/bin/env python3
import os, math, random, subprocess, json
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.expanduser('~/workspace/your_files/whiteboard-sample-qr')
W,H=6400,3600; FPS=30; DUR=162.0
INK=(22,22,22); PAPER=(255,255,255); BLUE=(29,78,216); GREEN=(4,120,87); RED=(185,28,28); ORANGE=(180,83,9); PURPLE=(109,40,217); GREY=(100,100,100); TINT_BLUE=(219,234,254); TINT_GREEN=(209,250,229); TINT_RED=(254,226,226); TINT_ORANGE=(255,237,213); TINT_GREY=(243,244,246)
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; FM="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def font(p,s): return ImageFont.truetype(p,s)
random.seed(11); JIT=[(random.uniform(-2.5,2.5),random.uniform(-2.5,2.5)) for _ in range(500)]
def ease(k): k=max(0,min(1,k)); return k*k*(3-2*k)
def prog(t,s,d): return ease((t-s)/d)
# v3 stable geometry (Canon 2026-12-12 23:42): full path points are
# precomputed once per shape from a fixed seed and never re-sampled as the
# reveal grows. v2 recomputed subdivision from the current partial length,
# so jitter points moved every frame and lines flickered / crawled.
# Reveal clips the fixed polyline by arc length; round caps and joints.
_PATH_CACHE={}
def _stable_points(p1,p2,seed):
    key=(p1,p2,seed)
    if key in _PATH_CACHE: return _PATH_CACHE[key]
    x1,y1=p1; x2,y2=p2; length=math.hypot(x2-x1,y2-y1)
    n=max(2,int(length/140))
    rng=random.Random(seed*7919+int(x1)*31+int(y1)*17+int(x2)*13+int(y2)*7)
    # gentle single bow, fixed for the life of the shape, max 3 units
    bow=rng.uniform(-3,3); nx,ny=(-(y2-y1)/length,(x2-x1)/length) if length else (0,0)
    pts=[]
    for i in range(n+1):
        tt=i/n; off=bow*math.sin(math.pi*tt)
        pts.append((x1+(x2-x1)*tt+nx*off, y1+(y2-y1)*tt+ny*off))
    pts[0]=(x1,y1); pts[-1]=(x2,y2)
    _PATH_CACHE[key]=pts; return pts
def rough_line(d,p1,p2,width=9,seed=0,frac=1.0,color=INK):
    if frac<=0: return None
    pts=_stable_points(p1,p2,seed)
    total=sum(math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(pts,pts[1:]))
    budget=total*min(1,frac); out=[pts[0]]
    for a,b in zip(pts,pts[1:]):
        seg=math.hypot(b[0]-a[0],b[1]-a[1])
        if budget>=seg: out.append(b); budget-=seg
        else:
            k=budget/seg if seg else 0
            out.append((a[0]+(b[0]-a[0])*k, a[1]+(b[1]-a[1])*k)); break
    if len(out)>=2: d.line(out,fill=color,width=width,joint="curve")
    r=width/2
    for (x,y) in (out[0],out[-1]):
        d.ellipse([x-r,y-r,x+r,y+r],fill=color)
    return (out[-1][0],out[-1][1],color)
def rough_rect(d,box,width=9,seed=0,frac=1.0,color=INK,fill=None,radius=26):
    # Solid cartoon shape: fill first (revealed left to right), then a
    # stable rounded outline drawn on. Fill colour is a pale tint so black
    # text on top stays legible.
    x1,y1,x2,y2=box
    if fill is not None and frac>0:
        fx=x1+(x2-x1)*min(1,frac)
        if fx>x1+4:
            d.rounded_rectangle([x1,y1,fx,y2],radius=min(radius,(fx-x1)/2,(y2-y1)/2),fill=fill)
    per=2*((x2-x1)+(y2-y1)); budget=per*frac; tip=None
    corners=[((x1+radius,y1),(x2-radius,y1)),((x2,y1+radius),(x2,y2-radius)),
             ((x2-radius,y2),(x1+radius,y2)),((x1,y2-radius),(x1,y1+radius))]
    # straight runs with stable paths; corner arcs appear with their run
    for i,(a,b) in enumerate(corners):
        seg=math.hypot(b[0]-a[0],b[1]-a[1])
        if budget<=0: break
        tip=rough_line(d,a,b,width,seed+i*13,min(1,budget/seg),color); budget-=seg
        if budget>0:
            cx,cy=[(x2-radius,y1+radius),(x2-radius,y2-radius),(x1+radius,y2-radius),(x1+radius,y1+radius)][i]
            a0=[-90,0,90,180][i]
            arc_frac=min(1,budget/(math.pi*radius/2))
            if arc_frac>0:
                d.arc([cx-radius,cy-radius,cx+radius,cy+radius],a0,a0+90*arc_frac,fill=color,width=width)
            budget-=math.pi*radius/2
    return tip
_SPR={}
def text_reveal(img,xy,s,f,start,t,dur=1.0,fill=INK):
    if t<start: return None
    k=min(1,(t-start)/dur); key=(s,f.size,f.path,fill)
    if key not in _SPR:
        probe=ImageDraw.Draw(Image.new("RGB",(10,10))); bbox=probe.textbbox((0,0),s,font=f)
        spr=Image.new("RGBA",(bbox[2]-bbox[0]+8,bbox[3]-bbox[1]+8),(0,0,0,0))
        ImageDraw.Draw(spr).text((-bbox[0]+4,-bbox[1]+4),s,font=f,fill=fill+(255,)); _SPR[key]=(spr,bbox)
    spr,bbox=_SPR[key][:2]
    # v4: reveal whole words, never partial-word slices that read as glitches
    if len(_SPR[key])<3:
        words=s.split(' '); ends=[]; probe=ImageDraw.Draw(Image.new("RGB",(10,10)))
        for i in range(len(words)):
            bb=probe.textbbox((0,0),' '.join(words[:i+1]),font=f); ends.append(bb[2]-bbox[0]+4)
        _SPR[key]=(spr,bbox,ends)
    ends=_SPR[key][2]
    target=spr.size[0]*k; cut=ends[0]
    for e in ends:
        if e<=target: cut=e
    if k>=1: cut=spr.size[0]
    part=spr.crop((0,0,cut,spr.size[1]))
    img.paste(part,(xy[0]+bbox[0]-4,xy[1]+bbox[1]-4),part)
    return (xy[0]+bbox[0]+cut,(xy[1]+bbox[1]+xy[1]+bbox[3])//2,fill) if k<1 else None
def text_w(s,f):
    d=ImageDraw.Draw(Image.new("RGB",(10,10))); b=d.textbbox((0,0),s,font=f); return b[2]-b[0]
# panels 2133x1200
P={1:(0,0),2:(2133,0),3:(4266,0),4:(0,1200),5:(2133,1200),6:(4266,1200),7:(0,2400),8:(2133,2400),9:(4266,2400)}
_QRC={}
QR={n:Image.open(f'{ROOT}/demo/qr-{n}.png').convert('RGB') for n in ['clean','damage-15','damage-20']}
def qr_reveal(img,xy,size,name,start,t,dur=1.6,border=INK):
    if t<start: return None
    k=prog(t,start,dur); im=_QRC.setdefault((name,size),QR[name].resize((size,size),Image.NEAREST)).convert('RGBA')
    im.putalpha(int(255*k)); img.paste(im,xy,im); cut=size
    d=ImageDraw.Draw(img); rough_rect(d,[xy[0]-8,xy[1]-8,xy[0]+size+8,xy[1]+size+8],6,5,min(1,k*2.5),border)
    return (xy[0]+cut,xy[1]+size//2,border) if k<1 else None
def check(d,cx,cy,s,frac,color=GREEN):
    rough_line(d,(cx-s,cy),(cx-s*0.25,cy+s*0.75),11,3,frac,color)
    return rough_line(d,(cx-s*0.25,cy+s*0.75),(cx+s,cy-s*0.8),11,9,max(0,frac*1.6-0.6),color)
def cross(d,box,frac,color=RED):
    x1,y1,x2,y2=box; rough_line(d,(x1,y1),(x2,y2),12,4,frac,color); return rough_line(d,(x2,y1),(x1,y2),12,8,frac,color)

# highlights: (start,end,panel,box rel,color)
HL_STATIC=[
 (7.44,12.8,1,(80,425,1200,805),BLUE),(12.84,18.4,1,(80,810,1330,1095),BLUE),
 (22.9,25.6,2,(70,50,2080,775),RED),(27.42,34.6,2,(70,760,1780,1170),BLUE),
 (38.9,41.8,3,(935,285,1780,655),BLUE),(42.06,50.2,3,(935,675,1930,1070),ORANGE),
 (68.1,74.7,4,(70,50,1420,515),BLUE),(75.62,84.2,4,(70,560,2090,1150),BLUE),
 (85.16,90.3,5,(70,50,1620,545),GREEN),(95.38,101.8,5,(70,785,1920,1125),GREEN),
 (122.82,128.8,8,(70,50,1580,1010),RED),(129.56,133.6,6,(70,50,1680,385),ORANGE),
 (133.98,142.6,6,(870,395,2000,1030),RED),(143.04,150.3,9,(70,50,1480,580),GREEN),
 (150.38,154.5,9,(70,575,1480,875),GREEN),(154.54,162,9,(70,870,1830,1140),RED)]
HL=[]
def hl(s,e,p,box,c): pass  # geometry in HL_STATIC, drawn wash-first

_BG=None
ACTIVE=None  # panels to draw; None = all (zoom-out recap)
def draw_board(t):
    global _BG
    if _BG is None:
        _BG=Image.new('RGB',(W,H),PAPER); dd=ImageDraw.Draw(_BG)
        pass  # v4: clean board, dot grid read as dirt at video scale
    img=_BG.copy(); d=ImageDraw.Draw(img)
    # highlight tint wash BEHIND all content (v3 fix: wash over text washed it out)
    _TINTS={BLUE:TINT_BLUE,GREEN:TINT_GREEN,RED:TINT_RED,ORANGE:TINT_ORANGE}
    for s,e,p,box,c in HL_STATIC:
        if s<=t<e and (ACTIVE is None or p in ACTIVE):
            ox,oy=P[p]
            wash=Image.new('RGBA',(box[2]-box[0],box[3]-box[1]),(0,0,0,0))
            ImageDraw.Draw(wash).rounded_rectangle([0,0,wash.size[0]-1,wash.size[1]-1],radius=30,fill=_TINTS.get(c,TINT_GREY)+(110,))
            img.paste(wash,(ox+box[0],oy+box[1]),wash)
    d=ImageDraw.Draw(img)
    tip=None
    def T(p,xy,s,f,start,dur=1.0,fill=INK):
        if ACTIVE is not None and p not in ACTIVE: return
        nonlocal tip; ox,oy=P[p]; tip=text_reveal(img,(ox+xy[0],oy+xy[1]),s,f,start,t,dur,fill) or tip
    def L(p,a,b,start,dur=.7,color=INK,width=9,seed=1):
        if ACTIVE is not None and p not in ACTIVE: return
        nonlocal tip; ox,oy=P[p]; dd=ImageDraw.Draw(img); tip=rough_line(dd,(ox+a[0],oy+a[1]),(ox+b[0],oy+b[1]),width,seed,prog(t,start,dur),color) or tip
    def R(p,box,start,dur=.8,color=INK,width=9,seed=2,fill=None):
        if ACTIVE is not None and p not in ACTIVE: return
        nonlocal tip; ox,oy=P[p]; dd=ImageDraw.Draw(img); tip=rough_rect(dd,[ox+box[0],oy+box[1],ox+box[2],oy+box[3]],width,seed,prog(t,start,dur),color,fill=fill) or tip
    def Q(p,xy,size,name,start,dur=1.6,border=INK):
        if ACTIVE is not None and p not in ACTIVE: return
        nonlocal tip; ox,oy=P[p]; tip=qr_reveal(img,(ox+xy[0],oy+xy[1]),size,name,start,t,dur,border) or tip

    # Panel 1 goal
    T(1,(120,90),"How a QR code",font(FB,104),0.26,1.2); T(1,(120,215),"survives damage",font(FB,104),2.6,1.4,BLUE)
    L(1,(125,360),(1180,360),4.0,.8,BLUE,9)
    Q(1,(1350,120),620,'damage-15',1.64,2.2,RED)
    T(1,(1400,780),"chunk missing",font(FB,58),2.6,1.0,RED); T(1,(1400,855),"message intact",font(FB,58),4.9,1.0,BLUE)
    T(1,(120,470),"GOAL",font(FB,64),7.54,.6,BLUE)
    T(1,(120,565),"explain why",font(FR,84),8.3,1.0); T(1,(120,675),"test the limit",font(FR,84),10.06,1.0)
    T(1,(120,850),"SUCCESS",font(FB,64),12.84,.7,BLUE)
    T(1,(120,945),"predict: survivable, or not?",font(FR,76),13.44,1.8)
    hl(7.2,12.8,1,(80,425,1200,805),BLUE); hl(12.84,18.4,1,(80,810,1330,1095),BLUE)
    # Panel 2 misconception + prediction
    T(2,(120,90),"A common guess",font(FB,96),18.74,1.2)
    T(2,(120,300),"message",font(FR,92),20.26,.9); T(2,(120,425),"stored twice",font(FR,92),21.14,1.1,BLUE)
    Q(2,(950,230),430,'clean',20.26,1.4); Q(2,(1500,230),430,'clean',21.58,1.4,BLUE)
    if t>23.62 and (ACTIVE is None or 2 in ACTIVE):
        dd=ImageDraw.Draw(img); ox,oy=P[2]; tip=cross(dd,[ox+930,oy+260,ox+1960,oy+670],prog(t,23.94,.8)) or tip
    T(2,(120,620),"WRONG",font(FB,110),24.6,.7,RED)
    T(2,(120,800),"PREDICTION",font(FB,64),27.72,.9,BLUE)
    T(2,(120,900),"cover 15% of the centre",font(FR,82),29.1,1.6,RED)
    T(2,(120,1020),"does it survive?",font(FB,84),31.68,1.0,BLUE)
    hl(18.5,25.6,2,(70,50,2080,775),RED); hl(27.42,34.6,2,(70,760,1780,1170),BLUE)
    # Panel 3 building blocks
    T(3,(120,90),"Building blocks",font(FB,96),35.44,1.2)
    Q(3,(120,300),760,'clean',37.34,2.0)
    T(3,(980,330),"module",font(FB,88),39.0,.8,BLUE); T(3,(980,445),"one cell",font(FR,72),39.96,.8); T(3,(980,535),"in the grid",font(FR,72),40.6,.8)
    L(3,(960,390),(890,390),39.0,.5,BLUE,8)
    # finder boxes on QR (approx positions in 760 image, version5 37 modules + border)
    ox,oy=P[3]; dd=ImageDraw.Draw(img)
    for i,(fx,fy) in enumerate([(180,360),(695,360),(180,875)]) if (ACTIVE is None or 3 in ACTIVE) else []:
        pass
    for i,(fx,fy) in enumerate([(185,365),(720,365),(185,900)]):
        tip=rough_rect(dd,[ox+fx,oy+fy,ox+fx+130,oy+fy+130],9,20+i,prog(t,42.16+i*.35,.6),ORANGE) or tip
    T(3,(980,720),"finder patterns",font(FB,80),42.94,1.2,ORANGE)
    T(3,(980,840),"where it is",font(FR,72),45.9,.9); T(3,(980,940),"which way up",font(FR,72),48.32,.9)
    hl(37.34,41.8,3,(935,285,1780,655),BLUE); hl(41.88,50.2,3,(935,675,1930,1070),ORANGE)
    # Panel 4 check data
    T(4,(120,90),"Check data",font(FB,104),68.2,.8)
    T(4,(120,260),"Reed Solomon",font(FB,84),72.86,1.1); T(4,(120,365),"error correction",font(FB,84),73.72,1.1,BLUE)
    # puzzle rows: data squares + checksum
    for r in range(3):
        y=620+r*150
        for c in range(6):
            col=INK if (r,c)!=(1,3) else RED
            R(4,(140+c*130,y,240+c*130,y+100),75.72+r*.5+c*.12,.35,col,8,30+r*7+c,fill=(TINT_RED if col==RED else TINT_GREY))
        if r==1 and t>79.56 and (ACTIVE is None or 4 in ACTIVE):
            dd=ImageDraw.Draw(img); tip=cross(dd,[P[4][0]+545,P[4][1]+790,P[4][0]+625,P[4][1]+850],prog(t,79.72,.5)) or tip
        T(4,(980,y+8),"checksum",font(FB,64),77.76+r*.4,.8,BLUE)
        L(4,(920,y+50),(965,y+50),77.26+r*.4,.4,BLUE,9)
    T(4,(1360,620),"missing pieces",font(FR,64),79.56,1.0,RED)
    T(4,(1360,730),"rebuilt when",font(FR,64),80.72,.9,BLUE)
    T(4,(1360,840),"equations survive",font(FR,64),81.96,1.1,BLUE)
    hl(68.04,74.7,4,(70,50,1420,515),BLUE); hl(74.76,84.2,4,(70,560,2090,1150),BLUE)
    # Panel 5 level H
    T(5,(120,90),"Level H",font(FB,116),85.26,.8)
    T(5,(120,260),"rebuild roughly",font(FR,80),86.14,1.0)
    T(5,(120,375),"30% of codewords",font(FB,96),87.28,1.3,GREEN)
    T(5,(120,560),"codeword =",font(FB,76),90.48,.9)
    T(5,(120,665),"small group of modules",font(FR,72),91.7,1.3)
    # bars: codewords vs area
    R(5,(120,830,1120,920),95.38,.8,GREEN,9,41,fill=TINT_GREY)
    if t>95.38 and (ACTIVE is None or 5 in ACTIVE):
        dd=ImageDraw.Draw(img); ox,oy=P[5]; k=prog(t,96.14,1.0)
        dd.rectangle([ox+128,oy+838,ox+128+int(292*k),oy+912],fill=GREEN)
    T(5,(1160,838),"of codewords",font(FB,58),96.36,.8,GREEN)
    R(5,(120,970,1120,1060),98.72,.8,INK,9,43,fill=TINT_GREY)
    if t>98.72 and (ACTIVE is None or 5 in ACTIVE):
        dd=ImageDraw.Draw(img); ox,oy=P[5]; k=prog(t,99.2,1.0)
        dd.rectangle([ox+128,oy+978,ox+128+int(292*k),oy+1052],fill=INK)
    T(5,(1160,978),"of printed area",font(FB,58),100.06,.8)
    T(5,(1450,300),"not the",font(FB,84),97.48,.7,RED); T(5,(1450,410),"same 30%",font(FB,84),98.72,.9,RED)
    hl(84.94,90.3,5,(70,50,1620,545),GREEN); hl(95.38,101.8,5,(70,785,1920,1125),GREEN)
    T(5,(155,845),"30%",font(FB,52),96.8,.6,(255,255,255))
    T(5,(155,985),"30%",font(FB,52),99.8,.6,(255,255,255))
    # Panel 8 budget (drawn after demo20)
    T(8,(120,90),"A budget",font(FB,104),122.9,.9)
    T(8,(120,300),"extra data",font(FR,88),123.28,1.0,BLUE)
    T(8,(120,430),"spent by damage",font(FR,88),125.4,1.1,RED)
    R(8,(120,650,1500,790),124.5,.8,BLUE,9,51,fill=TINT_BLUE)
    if t>124.5 and (ACTIVE is None or 8 in ACTIVE):
        dd=ImageDraw.Draw(img); ox,oy=P[8]; k=prog(t,125.88,1.2)
        dd.rectangle([ox+130,oy+660,ox+130+int(1360*k),oy+780],fill=RED)
    T(8,(120,565),"budget",font(FB,60),124.5,.7,BLUE)
    T(8,(880,685),"spent",font(FB,64),126.0,.7,(255,255,255))
    T(8,(120,850),"20% patch: over budget",font(FB,80),126.3,1.2,RED)
    Q(8,(1650,250),380,'damage-20',122.72,1.2,RED)
    hl(122.72,128.8,8,(70,50,1620,1010),RED)
    # Panel 6 finder location
    T(6,(120,90),"Location matters",font(FB,96),129.66,1.2,ORANGE)
    T(6,(120,230),"as much as size",font(FR,80),131.16,1.0)
    Q(6,(120,400),680,'clean',133.72,1.4)
    if t>133.8 and (ACTIVE is None or 6 in ACTIVE):
        dd=ImageDraw.Draw(img); ox,oy=P[6]; k=prog(t,134.08,.8)
        dd.rectangle([ox+150,oy+430,ox+150+int(170*k),oy+600],fill=(255,255,255))
        rough_rect(dd,[ox+150,oy+430,ox+320,oy+600],9,61,k,RED)
    T(6,(920,450),"finder covered",font(FB,80),134.08,1.0,RED)
    T(6,(920,620),"scanner may never",font(FR,76),136.18,1.1)
    T(6,(920,725),"locate the grid",font(FR,76),137.32,1.0,RED)
    T(6,(920,880),"data mostly present",font(FR,72),139.78,1.1)
    hl(128.94,133.6,6,(70,50,1680,385),ORANGE); hl(133.72,142.6,6,(870,395,2000,1030),RED)
    # Panel 7 result summary (visible in zoom-out)
    T(7,(120,90),"Test result",font(FB,96),111.66,1.0)
    Q(7,(120,300),560,'damage-15',111.66,1.2,GREEN)
    T(7,(760,420),"15% survived",font(FB,88),145.46,1.0,GREEN)
    Q(7,(120,650),0,'clean',999,1)  # no-op guard
    T(7,(760,620),"20% failed",font(FB,88),147.6,.9,RED)
    # Panel 9 recap
    T(9,(120,90),"Goal check",font(FB,104),143.04,.9)
    T(9,(120,300),"15% survived",font(FB,92),145.46,1.0,GREEN)
    T(9,(120,430),"20% failed",font(FB,92),147.6,.9,RED)
    T(9,(120,620),"check data,",font(FR,84),151.48,.9,GREEN)
    T(9,(120,730),"not a second copy",font(FR,84),152.82,1.1)
    T(9,(120,900),"TRY IT: level L",font(FB,84),154.64,1.0)
    T(9,(120,1010),"predict before decoding",font(FR,68),157.26,1.2,GREEN)
    hl(143.04,150.3,9,(70,50,1480,580),GREEN); hl(150.4,154.5,9,(70,575,1630,875),GREEN); hl(154.64,162,9,(70,885,1830,1175),RED)
    # highlights on top
    dd=ImageDraw.Draw(img)
    for s,e,p,box,c in HL_STATIC:
        if s<=t<e and (ACTIVE is None or p in ACTIVE):
            ox,oy=P[p]
            rough_rect(dd,[ox+box[0],oy+box[1],ox+box[2],oy+box[3]],9,99,prog(t,s,.7),c)
    # Canon 2026-12-12: no hand, pen or pointer. Writing and drawing appear in free flow.
    return img

# camera: (t, cx, cy, view_w)
def centre(p): ox,oy=P[p]; return ox+1066,oy+600
CAM=[]
def cam(t,p,vw=3050):
    cx,cy=centre(p); CAM.append((t,cx,cy,vw))
cam(0,1); cam(17.9,1); cam(18.6,2); cam(34.2,2); cam(34.9,3); cam(50.2,3)
cam(67.9,4); cam(68.6,4); cam(83.6,4); cam(84.3,5); cam(102.0,5)
cam(122.6,8); cam(123.3,8); cam(128.4,8); cam(129.1,6); cam(142.1,6); cam(142.8,9); cam(156.6,9)
CAM.append((158.8,W//2,H//2,W)); CAM.append((DUR,W//2,H//2,W))
def camera(t):
    for a,b in zip(CAM,CAM[1:]):
        if a[0]<=t<=b[0]:
            k=ease((t-a[0])/(b[0]-a[0])) if b[0]>a[0] else 0
            return tuple(a[i]+(b[i]-a[i])*k for i in range(1,4))
    return CAM[-1][1:]

# demo segments: (narration_start, narration_end, capture_start, speed, qr_overlay, qr_start, highlights[(s,e,box,color)])
DEMO=[
 (50.2,67.9,0.4,1.0,'clean',55.6,[(54.46,56.28,(195,510,1340,560),BLUE),(56.28,59.56,(125,175,1060,225),GREEN),(59.56,67.9,(15,825,835,875),GREEN)]),
 (102.0,116.35,8.9,1.15,'damage-15',108.6,[(105.56,107.68,(15,865,760,915),ORANGE),(108.3,116.35,(15,905,835,955),GREEN)]),
 (116.35,122.7,17.2,1.3,'damage-20',121.0,[(116.42,120.26,(15,945,760,995),ORANGE),(120.26,122.7,(15,975,420,1025),RED)]),
]
_demo_cache={}
def demo_frame(t):
    for ns,ne,cs,speed,qrname,qrs,hls in DEMO:
        if ns<=t<ne:
            ct=cs+(t-ns)*speed; idx=max(1,min(817,int(ct*FPS)+1))
            if idx not in _demo_cache:
                _demo_cache.clear(); _demo_cache[idx]=Image.open(f'/tmp/qrblind/demo-frames/f{idx:04d}.jpg').convert('RGB')
            # v4 caption-safe: demo occupies top 960px, bottom band stays
            # clear for captions instead of covering terminal output
            demo=_demo_cache[idx].crop((240,90,1680,990)).resize((1536,960),Image.LANCZOS)
            img=Image.new('RGB',(1920,1080),PAPER); img.paste(demo,(192,0)); d=ImageDraw.Draw(img)
            for s,e,box,c in hls:
                if s<=t<e:
                    tb=[192+int(box[0]*0.8),int(box[1]*960/1080),192+int(box[2]*0.8),int(box[3]*960/1080)]
                    rough_rect(d,tb,7,77,prog(t,s,.6),c)
            if t>=qrs:
                k=prog(t,qrs,.45); size=230; im=QR[qrname].resize((size,size),Image.NEAREST).convert('RGBA')
                im.putalpha(int(255*k)); x,y=1460,640; img.paste(im,(x,y),im)
                d=ImageDraw.Draw(img); col=GREEN if qrname!='damage-20' else RED
                rough_rect(d,[x-8,y-8,x+size+8,y+size+8],6,5,min(1,k*2.5),col)
                label={'clean':'clean code','damage-15':'15% patch','damage-20':'20% patch'}[qrname]
                d.rounded_rectangle([x-8,y-58,x+size+8,y-14],radius=12,fill=(255,255,255),outline=col,width=4)
                d.text((x+18,y-52),label,font=font(FB,34),fill=col)
            return img
    return None

def panel_frame(board,p):
    ox,oy=P[p]; panel=board.crop((ox,oy,ox+2133,oy+1200)).resize((1500,844),Image.LANCZOS)
    canvas=Image.new('RGB',(1920,1080),PAPER); canvas.paste(panel,(210,118)); return canvas
def frame(t):
    global ACTIVE
    df=demo_frame(t)
    if df is not None: return df
    if t>=156.6:
        ACTIVE=None
    else:
        cx,cy,vw=camera(t)
        near=sorted(P,key=lambda q:abs(centre(q)[0]-cx)+abs(centre(q)[1]-cy))[:2]
        ACTIVE=set(near)
    board=draw_board(t)
    # zoom-out recap: interpolate crop from panel 9 to whole board
    if t>=156.6:
        k=ease((t-156.6)/2.2); ox,oy=P[9]
        x1,y1=int(ox+(0-ox)*k),int(oy+(0-oy)*k); x2,y2=int(ox+2133+(W-ox-2133)*k),int(oy+1200+(H-oy-1200)*k)
        return board.crop((x1,y1,x2,y2)).resize((1920,1080),Image.LANCZOS)
    # nearest panel by camera centre; slide during pan transitions
    for a,b in zip(CAM,CAM[1:]):
        if a[0]<=t<=b[0] and (a[1],a[2])!=(b[1],b[2]) and b[3]==3050:
            pa=min(P,key=lambda q:abs(centre(q)[0]-a[1])+abs(centre(q)[1]-a[2]))
            pb=min(P,key=lambda q:abs(centre(q)[0]-b[1])+abs(centre(q)[1]-b[2]))
            if pa!=pb:
                k=ease((t-a[0])/(b[0]-a[0])); fa,fb=panel_frame(board,pa),panel_frame(board,pb)
                dx=int((1 if b[1]>a[1] else -1 if b[1]<a[1] else 0)*1920*k)
                dy=int((1 if b[2]>a[2] else -1 if b[2]<a[2] else 0)*1080*k)
                canvas=Image.new('RGB',(1920,1080),PAPER)
                canvas.paste(fa,(-dx,-dy)); canvas.paste(fb,(1920*(1 if dx>0 else -1 if dx<0 else 0)-dx,1080*(1 if dy>0 else -1 if dy<0 else 0)-dy))
                return canvas
    cx,cy,vw=camera(t)
    p=min(P,key=lambda q:abs(centre(q)[0]-cx)+abs(centre(q)[1]-cy))
    return panel_frame(board,p)

def main():
    out=f'{ROOT}/frames'; os.makedirs(out,exist_ok=True)
    n=int(DUR*FPS)
    for i in range(n):
        frame(i/FPS).save(f'{out}/f{i:05d}.png')
        if i%300==0: print(i,'/',n,flush=True)
    print('frames done')
if __name__=='__main__': main()
