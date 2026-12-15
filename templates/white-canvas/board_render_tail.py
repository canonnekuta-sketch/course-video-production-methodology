frames.sort(key=lambda f: order.index(f[0]))
os.makedirs(f"{ROOT}/html",exist_ok=True); os.makedirs(f"{ROOT}/frames",exist_ok=True)
OVF = """<script>window.addEventListener('load',()=>{const bad=[];document.querySelectorAll('.box,.pill').forEach((el,i)=>{if(el.clientHeight>0&&(el.scrollHeight>el.clientHeight+2||el.scrollWidth>el.clientWidth+2))bad.push('BOX '+(el.innerText||'').slice(0,40))});document.querySelectorAll('.abs').forEach(el=>{const b=el.getBoundingClientRect();el.querySelectorAll('*').forEach(c=>{const r=c.getBoundingClientRect();if(r.width>0&&(r.right>b.right+3))bad.push('WIDE '+(c.innerText||'').slice(0,40))})});document.querySelectorAll('div,span').forEach(el=>{const b=el.getBoundingClientRect();if(b.height>0&&b.bottom>880.5&&el.innerText&&el.innerText.trim()&&!el.classList.contains('box'))bad.push('BAND '+el.innerText.slice(0,30))});const d=document.createElement('pre');d.id='ovf';d.style.display='none';d.textContent='RES['+bad.join(' | ')+']';document.body.appendChild(d);});""" + "<" + "/script>"
names=[]
ONLY=set(sys.argv[1:])
for fid,kind,slug,h in frames:
    if ONLY and fid not in ONLY: continue
    base=f"{fid}-{kind}-{slug}"
    open(f"{ROOT}/html/{base}.html","w").write(h)
    png=f"{ROOT}/frames/{base}.png"
    subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=1",
        "--window-size=1920,1080","--virtual-time-budget=3000",f"--screenshot={png}",f"file://{ROOT}/html/{base}.html"],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    open(f"{ROOT}/html/.{base}.ovf.html","w").write(h.replace("</body>",OVF+"</body>"))
    r=subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--window-size=1920,1080","--virtual-time-budget=3000","--dump-dom",f"file://{ROOT}/html/.{base}.ovf.html"],capture_output=True,text=True)
    import re as _re
    m=_re.search(r"<pre id=\"ovf\"[^>]*>RES\[(.*?)\]<"+"/pre>",r.stdout,_re.S)
    os.remove(f"{ROOT}/html/.{base}.ovf.html")
    print(base, "overflow:", (m.group(1) if m else "NO-RESULT") or "none")
    names.append(base)
if not ONLY: json.dump(names,open(f"{ROOT}/src/frame-names.json","w"),indent=1)
print(len(names),"frames")