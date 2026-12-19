"""Optional visual flow helpers for white canvas boards (additive).

Nothing imports this file by default, and the existing helpers in this folder are unchanged.
Import it from a board generator only when a board uses one of the optional patterns in
methodology/visual-flow-patterns.md. It expects the names defined by board_header_css_helpers.py
(INK, GR, RD, OR, box, txt, e, arrow, curve) to be available, for example by importing that module first.

Owner rule: real demos (emulator captures, terminal or IDE runs, live app proofs) run full screen on their own.
Split screen, zones and side-by-side layouts are situational and opt-in, used only when side by side directly
teaches causality or contrast and everything stays readable. After a full-screen demo, return to the board.
All helpers keep content above y = 880 (bottom 200 px clear) and mono text at 22 px or larger.
"""
import html as _H

_e = globals().get("e", _H.escape)
INK_ = globals().get("INK", "#161616")
GR_ = globals().get("GR", "#047857")
RD_ = globals().get("RD", "#B91C1C")

SAFE_BOTTOM = 880  # content must stay above this line


def dim(fragment, opacity=0.30):
    """Wrap a zone fragment so an inactive zone is dimmed (about 30 percent) but still recognisable."""
    return f'<div class="abs" style="left:0;top:0;width:1920px;height:1080px;opacity:{opacity}">{fragment}</div>'


def zone_rects(margin=60, gap=30, top=140, bottom=SAFE_BOTTOM - 20):
    """Geometry for the optional 3-zone canvas: code or config left, system diagram center, result right.
    Returns dict(left=..., center=..., right=...) with (x, y, w, h). Use only when side by side teaches."""
    w = (1920 - 2 * margin - 2 * gap) / 3
    h = bottom - top
    return {
        "left": (margin, top, w, h),
        "center": (margin + w + gap, top, w, h),
        "right": (margin + 2 * (w + gap), top, w, h),
    }


def split_rects(margin=60, gap=40, top=140, bottom=SAFE_BOTTOM - 20):
    """Geometry for an optional same-input, two-outcomes split: dict(left=..., right=...) with (x, y, w, h).
    Do not place a real demo here if splitting makes its UI detail too small; run it full screen instead."""
    w = (1920 - 2 * margin - gap) / 2
    h = bottom - top
    return {"left": (margin, top, w, h), "right": (margin + w + gap, top, w, h)}


def proof_callout(x, y, w, h, label, lines, color=INK_, fs=24):
    """Pop-out card for the 1 or 2 proof lines lifted from real saved output. Mono, never below 22 px."""
    fs = max(fs, 22)
    if y + h > SAFE_BOTTOM:
        raise ValueError("callout enters the bottom 200 px clear band")
    body = f'<div class="xs tb" style="margin-bottom:8px;font-size:22px;color:{color}">{_e(label)}</div>'
    body += "".join(
        f'<div class="ms" style="font-size:{fs}px;white-space:pre;color:{INK_};line-height:1.28">{_e(l)}</div>'
        for l in lines
    )
    return (f'<div class="box" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-color:{color};'
            f'border-width:3px;border-style:solid;background:#FFFFFF;border-radius:12px;padding:18px;'
            f'justify-content:flex-start;align-items:flex-start;">{body}</div>')


def state_badge(x, y, state, label=None, w=170, h=44):
    """Small labelled badge for a system state: passing, blocked, skipped, ephemeral, reverted.
    Meaning is carried by the label and border style, not colour alone. Direct technical labels only."""
    styles = {
        "passing": (GR_, "solid"),
        "blocked": (RD_, "solid"),
        "skipped": ("#6B6B6B", "dashed"),
        "ephemeral": ("#6B6B6B", "dashed"),
        "reverted": (INK_, "solid"),
    }
    if state not in styles:
        raise ValueError(f"unknown state {state}")
    color, st = styles[state]
    text = label or state
    return (f'<div class="pill xs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-color:{color};'
            f'border-width:3px;border-style:{st};background:#FFFFFF;color:{color};font-size:24px">{_e(text)}</div>')


def state_token(cx, cy, label="", r=22, state="passing"):
    """A token (commit dot, request, artifact) that travels along a drawn path. Label sits beside it."""
    color = {"passing": GR_, "blocked": RD_}.get(state, INK_)
    op = ' opacity="0.45"' if state == "ephemeral" else ""
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" stroke="{color}" stroke-width="4"{op}/>'
    if label:
        out += (f'<text x="{cx + r + 12}" y="{cy + 8}" font-family="IBM Plex Sans, sans-serif" font-size="24" '
                f'fill="{INK_}">{_e(label)}</text>')
    return out


def skipped_link(x1, y1, x2, y2, sw=5):
    """Dashed grey connector for a skipped downstream step."""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#6B6B6B" stroke-width="{sw}" '
            f'stroke-dasharray="14 12" stroke-linecap="round"/>')


def causality_link(x1, y1, x2, y2, color=INK_, sw=4):
    """Direct connector from a code or config line to the diagram element it controls (a drawn link, not a pointer)."""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round"/>'
            f'<circle cx="{x1}" cy="{y1}" r="6" fill="{color}"/>')
