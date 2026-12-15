import os
from render_html import R
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "shared"))
from lesson_paths import lesson_dir as _lesson_dir
BD=_lesson_dir()+"/production/build/html/"
JS="""()=>{const o=[];for(const b of document.querySelectorAll('.box')){const r=b.getBoundingClientRect();
for(const el of b.querySelectorAll('*')){const e=el.getBoundingClientRect();if(e.width==0)continue;
if(e.right>r.right-6||e.bottom>r.bottom-6||e.left<r.left+6||e.top<r.top+6||el.scrollWidth>el.clientWidth+2&&el.clientWidth>0)o.push([el.innerText.slice(0,40),Math.round(e.right-r.right),Math.round(e.bottom-r.bottom)])}}
for(const el of document.body.querySelectorAll('*')){const e=el.getBoundingClientRect();if(e.width>0&&(e.right>1921||e.bottom>881&&el.innerText&&el.children.length==0))o.push(['OUT',el.innerText.slice(0,30),Math.round(e.right),Math.round(e.bottom)])}return o}"""
with R() as r:
    for f in sorted(os.listdir(BD)):
        r.pg.goto("file://"+BD+f); r.pg.wait_for_timeout(50); m=r.pg.evaluate(JS)
        if m: print(f.split("-")[0],m[:4])
print("overflow scan done")
