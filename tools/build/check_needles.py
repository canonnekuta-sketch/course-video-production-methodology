# Check every spec needle on its frame: found, single innermost match (or an explicit @k), highlight placement with
# at least 2 px clear on every side (target ink, neighbour ink, borders), and mono text at least 20 px.
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.getcwd(), "production", "build")); sys.path.insert(0, os.getcwd())  # tools copy: lesson spec.py lives in <lesson>/production/build (run from <lesson> or <lesson>/production/build)
from spec import STEPS
from render_html import R
BD = os.path.dirname(os.path.abspath(__file__)) + "/html/"
BOARDS = {f.split("-")[0]: f for f in os.listdir(BD)}
JS_MONO = """() => { const o=[]; for (const el of document.body.querySelectorAll('*')) { const cs=getComputedStyle(el);
  if (!/Mono/.test(cs.fontFamily)) continue; let own=false; for (const n of el.childNodes) if (n.nodeType===3 && n.textContent.trim()) own=true;
  if (own && parseFloat(cs.fontSize) < 20) o.push([el.innerText.slice(0,40), cs.fontSize]); } return o; }"""
bad = 0; log = []
with R() as r:
    for b in sorted(BOARDS):
        r.pg.goto("file://"+BD+BOARDS[b]); r.pg.wait_for_timeout(80)
        small = r.pg.evaluate(JS_MONO)
        if small: print("SMALL MONO", b, small[:3]); bad += 1
    for s in STEPS:
        if s["board"] not in BOARDS: print("NO BOARD", s["board"]); bad += 1; continue
        if not s["needle"]: continue
        r.pg.goto("file://"+BD+BOARDS[s["board"]]); r.pg.wait_for_timeout(80)
        box = r.get(s["needle"], s["row"])
        if not box: print("MISS", s["t"], s["board"], repr(s["needle"])); bad += 1; continue
        if box["n"] > 1 and "@" not in s["needle"]: print("AMBIG", s["t"], s["board"], repr(s["needle"]), box["n"])
        hl = r.place(box, s["row"])
        if "err" in hl or hl["clear"] < 2: print("PLACE", s["t"], s["board"], repr(s["needle"]), hl); bad += 1
        log.append(dict(t=s["t"], board=s["board"], needle=s["needle"], hl=hl))
json.dump(log, open(os.path.dirname(os.path.abspath(__file__))+"/placement.json","w"), indent=0)
print("steps", len(STEPS), "bad", bad, "min clear", min(x["hl"].get("clear", -9) for x in log))
