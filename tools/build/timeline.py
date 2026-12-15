# Copied from video 03 (from video 02 (adapted from video 01): turn placement and trigger-word step times from word timestamps.
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.getcwd(), "production", "build")); sys.path.insert(0, os.getcwd())  # tools copy: lesson spec.py lives in <lesson>/production/build (run from <lesson> or <lesson>/production/build)
from spec import STEPS, PRED
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "shared"))
from lesson_paths import lesson_dir as _lesson_dir
P = _lesson_dir() + "/production/"
W = json.load(open(P+"voice/word-timestamps-turns.json"))
ORDER = sorted(W.keys())
norm = lambda w: re.sub(r"[^a-z0-9]","",w.lower())
def scene_of(t):
    for s in STEPS:
        if s["t"] == t: return s.get("board") or s.get("panel") or "demo"
def build():
    T = {}; cur = 0.6; prev = None
    for i,t in enumerate(ORDER):
        if i: cur += 0.45 + (0.35 if scene_of(t) != scene_of(prev) else 0) + (2.0 if prev in PRED else 0)
        T[t] = cur; cur += W[t]["duration"]; prev = t
    total = cur + 1.5
    steps = []
    for s in STEPS:
        t = s["t"]
        if s["ph"] is None: tm = max(0.0, T[t] - 0.3) if t != ORDER[0] else 0.0
        else:
            ws = [norm(x["w"]) for x in W[t]["words"]]; ph = [norm(x) for x in s["ph"].split()]
            idx = [i for i in range(len(ws)-len(ph)+1) if ws[i:i+len(ph)] == ph]
            if not idx: raise SystemExit("PHRASE NOT FOUND %s %r" % (t, s["ph"]))
            tm = T[t] + W[t]["words"][idx[0]]["s"] - 0.12
        s = dict(s); s["time"] = round(tm, 3); steps.append(s)
    for a,b in zip(steps, steps[1:]):
        if b["time"] < a["time"] + 0.25: print("WARN close/out of order", a["t"], a["ph"], a["time"], "->", b["ph"], b["time"])
    return T, total, steps
if __name__ == "__main__":
    T, total, steps = build()
    print("total %.2f s = %d:%05.2f, steps %d" % (total, total//60, total%60, len(steps)))
