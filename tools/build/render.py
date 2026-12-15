# Adapted from video 03's render.py: every step is a still (approved board or demo frame, production html) with at
# most one silent highlight found by its visible text. No hand, no pointer, no motion. Stills, then segment encode.
import json, os, sys, subprocess, hashlib
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.getcwd(), "production", "build")); sys.path.insert(0, os.getcwd())  # tools copy: lesson spec.py lives in <lesson>/production/build (run from <lesson> or <lesson>/production/build)
from timeline import build, P
from render_html import R
BD = P+"build/"; L = BD+"layers/"; S = BD+"segs/"
for d in (L,S): os.makedirs(d, exist_ok=True)
FPS = 30
T, total, steps = build()
BOARDS = {f.split("-")[0]: f for f in os.listdir(BD+"html")}
def key(x): return hashlib.md5(x.encode()).hexdigest()[:12]
segs = []
for i,s in enumerate(steps):
    t0 = s["time"]; t1 = steps[i+1]["time"] if i+1 < len(steps) else total
    f0 = round(t0*FPS) if i else 0; f1 = round(t1*FPS)
    segs.append(dict(n=f1-f0, step=s))
print("segments", len(segs), "frames", sum(x["n"] for x in segs), "total %.2f" % total)
if "--plan" in sys.argv: sys.exit()
with R() as r:
    for sg in segs:
        s = sg["step"]; b = s["board"]; hp = BD+"html/"+BOARDS[b]
        r.pg.goto("file://"+hp); r.pg.wait_for_timeout(200)
        hl = None
        if s["needle"]:
            box = r.get(s["needle"], s["row"])
            if not box: raise SystemExit("NEEDLE NOT FOUND %s %r" % (b, s["needle"]))
            hl = r.place(box, s["row"])
            if "err" in hl or hl["clear"] < 2: raise SystemExit("PLACEMENT %s %r %s" % (b, s["needle"], hl))
        out = L+"b-%s.png" % key("%s|%s|%s|%s|%s|%s" % (b, s["needle"], s["color"], s["row"], open(hp).read(), hl))
        if not os.path.exists(out): r.shot(out, hl, s["color"])
        sg["bg"] = out
json.dump([dict(i=i, turn=sg["step"]["t"], ph=sg["step"]["ph"], board=sg["step"]["board"], bg=sg["bg"]) for i,sg in enumerate(segs)], open(BD+"stills-order.json","w"), indent=0)
if "--stills" in sys.argv: sys.exit()
def enc(a):
    i, sg = a; out = S+"%03d.mp4" % i
    subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-framerate","30","-i",sg["bg"],"-frames:v",str(sg["n"]),"-r","30","-vf","format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","18","-tune","stillimage","-pix_fmt","yuv420p","-an",out], check=True); return out
with ThreadPoolExecutor(2) as ex: outs = list(ex.map(enc, enumerate(segs)))
open(BD+"concat.txt","w").write("".join("file '%s'\n" % o for o in outs))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",BD+"concat.txt","-c","copy",BD+"video-only.mp4"],check=True)
json.dump([dict(i=i, t=round(sum(x["n"] for x in segs[:i])/FPS,2), turn=sg["step"]["t"], ph=sg["step"]["ph"], board=sg["step"]["board"], bg=os.path.basename(sg["bg"])) for i,sg in enumerate(segs)], open(BD+"segments.json","w"), indent=0)
print("video done", total)
