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
