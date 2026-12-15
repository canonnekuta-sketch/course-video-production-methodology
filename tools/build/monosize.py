import os
from render_html import R
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "shared"))
from lesson_paths import lesson_dir as _lesson_dir
BD=_lesson_dir()+"/production/build/html/"
JS="""()=>{const o=[];for(const el of document.body.querySelectorAll('*')){const cs=getComputedStyle(el);if(!/Mono/.test(cs.fontFamily))continue;
let own=false;for(const n of el.childNodes)if(n.nodeType===3&&n.textContent.trim())own=true;if(own)o.push([parseFloat(cs.fontSize),el.innerText.slice(0,50)])}return o}"""
with R() as r:
    for f in sorted(os.listdir(BD)):
        r.pg.goto("file://"+BD+f); r.pg.wait_for_timeout(50); m=r.pg.evaluate(JS)
        if m: print(f.split("-")[0],"min mono px",min(x[0] for x in m),"count",len(m),[x for x in m if x[0]<22][:3])
