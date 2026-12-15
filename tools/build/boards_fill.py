# Copy the approved board and demo HTML into build/html with production fixes only (no new claims):
# the demo window label says "File:" instead of "Editor:" (the panel is a typeset copy of demo.py, not an editor capture).
import os, re
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "shared"))
from lesson_paths import lesson_dir as _lesson_dir
SB = _lesson_dir() + "/storyboard/"; OUT = os.path.dirname(os.path.abspath(__file__)) + "/html/"
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(OUT+f)
for f in sorted(os.listdir(SB+"html")):
    if not f.endswith(".html") or f.startswith("."): continue
    h = open(SB+"html/"+f).read()
    h = h.replace("Editor: lessons/09/demo.py", "File: lessons/09/demo.py")
    if f.startswith("05-"):   # production fix: code text at least 22 px; wider code panels, narrower read-on panel
        h = h.replace("font-size:21px", "font-size:22px").replace("left:60px;top:140px;width:1100px", "left:60px;top:140px;width:1180px").replace("left:60px;top:470px;width:1100px", "left:60px;top:470px;width:1180px").replace("left:1200px;top:140px;width:660px", "left:1260px;top:140px;width:600px")
    left = re.findall(r"\[[A-Z_0-9]{2,}\]|PLACEHOLDER|VS Code", h)
    if left: print("LEFT", f, left)
    open(OUT+f, "w").write(h)
print(len(os.listdir(OUT)), "files")
