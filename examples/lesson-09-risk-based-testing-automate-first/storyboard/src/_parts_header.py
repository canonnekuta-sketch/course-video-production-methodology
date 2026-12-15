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


