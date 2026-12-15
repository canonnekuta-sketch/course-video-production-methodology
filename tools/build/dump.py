import os,json
from render_html import R
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "shared"))
from lesson_paths import lesson_dir as _lesson_dir
BD=_lesson_dir()+"/storyboard/html/"
JS="""()=>{const o=[];for(const el of document.body.querySelectorAll('*')){if(el.closest('svg'))continue;
let own=false;for(const n of el.childNodes){if(n.nodeType===3&&n.textContent.trim())own=true}
if(own)o.push(el.innerText.replace(/\s+/g,' ').trim())}return o}"""
with R() as r:
    for f in sorted(os.listdir(BD)):
        r.pg.goto("file://"+BD+f); r.pg.wait_for_timeout(50)
        print("##",f.split("-")[0],"|"," || ".join(r.pg.evaluate(JS)))
