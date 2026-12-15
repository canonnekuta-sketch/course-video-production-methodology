# Build the PDF of the lesson resource from the markdown (renderer copied from video 02's make_resources.py).
import re, html
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "shared"))
from lesson_paths import lesson_dir as _lesson_dir
P = _lesson_dir() + "/production/"
import glob, os, sys
_mds = [sys.argv[1]] if len(sys.argv) > 1 else sorted(glob.glob(P+"resources/*.md"))
if len(_mds) != 1: raise SystemExit("expected exactly one resources/*.md (or pass its path): %r" % _mds)
MD = _mds[0]
md = open(MD).read()
def esc(x): return html.escape(x)
out=[]; code=None; buf=[]; inlist=False
def inline(t):
    t=esc(t); t=re.sub(r"[*][*](.+?)[*][*]", r"<b>\1</b>", t); return t
for line in md.split("\n"):
    if line.startswith("~~~"):
        if code is None: code=line[3:]; buf=[]
        else:
            cls = "diff" if code=="diff" else "cmd"; out.append('<pre class="%s">%s</pre>' % (cls, esc("\n".join(buf)))); code=None
        continue
    if code is not None: buf.append(line); continue
    if inlist and not line.startswith("- ") and not re.match(r"\d+\. ", line): out.append("</ul>"); inlist=False
    if line.startswith("# "): out.append("<h1>%s</h1>" % inline(line[2:]))
    elif line.startswith("## "): out.append("<h2>%s</h2>" % inline(line[3:]))
    elif line.startswith("### "): out.append("<h3>%s</h3>" % inline(line[4:]))
    elif line.startswith("- ") or re.match(r"\d+\. ", line):
        if not inlist: out.append("<ul>"); inlist=True
        out.append("<li>%s</li>" % inline(re.sub(r"^(- |\d+\. )","",line)))
    elif line.strip(): out.append("<p>%s</p>" % inline(line))
if inlist: out.append("</ul>")
css = """@page{size:A4;margin:18mm 16mm}body{font-family:'IBM Plex Sans',sans-serif;color:#161616;font-size:10.5pt;line-height:1.45}
h1{font-size:20pt;margin:0 0 6pt}h2{font-size:14pt;margin:16pt 0 4pt;border-bottom:1.5px solid #161616;padding-bottom:2pt}h3{font-size:11.5pt;margin:12pt 0 3pt;color:#1D4ED8}
pre{font-family:'IBM Plex Mono',monospace;font-size:8.2pt;background:#F6F6F6;border:1px solid #CFCFCF;border-radius:4px;padding:6pt;white-space:pre-wrap;word-break:break-all;margin:4pt 0}
pre.diff{font-size:7.2pt}ul{margin:3pt 0 3pt 16pt;padding:0}p{margin:4pt 0}"""
open(P+"build/resource.html","w").write("<html><head><meta charset='utf-8'><style>%s</style></head><body>%s</body></html>" % (css, "\n".join(out)))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome"); pg=b.new_page(); pg.goto("file://"+P+"build/resource.html"); pg.wait_for_timeout(300)
    pg.pdf(path=os.path.splitext(MD)[0]+".pdf", format="A4", print_background=True, margin={"top":"18mm","bottom":"18mm","left":"16mm","right":"16mm"}); b.close()
print("ok")
