# Render HTML to 1920x1080 PNG with optional highlight boxes found by text (adapted from video 07).
# Lesson 9 change (lesson 7 defects): the highlight is placed from the rendered ink, not the element box. Its 3 px
# border sits in the middle of the empty gap between the target's ink and the nearest ink around it (neighbour
# lines, panel borders), so it never touches the target, a neighbouring line or a border. Gap too small -> error.
import base64
from playwright.sync_api import sync_playwright
COL = {"blue":("#1D4ED8","#EFF6FF"),"green":("#047857","#ECFDF5"),"red":("#B91C1C","#FEF2F2"),"orange":("#B45309","#FFFBEB"),"purple":("#6D28D9","#F5F3FF")}
JS_FIND = """([needle, k]) => {
  let best=null, area=1e12, n=0; const leaves=[];
  for (const el of document.body.querySelectorAll('*')) {
    if (el.closest('svg')) continue;
    const t=(el.innerText||'').replace(/\\s+/g,' ');
    if (!t.includes(needle)) continue;
    let leaf=true; for (const c of el.children) if ((c.innerText||'').replace(/\\s+/g,' ').includes(needle)) leaf=false;
    if (leaf) {n++; leaves.push(el.getBoundingClientRect());}
    const r=el.getBoundingClientRect(); const a=r.width*r.height;
    if (a>0 && a<area) {area=a; best=r;}
  }
  if (k !== null) best = leaves[k] || null;
  return best ? {x:best.x,y:best.y,w:best.width,h:best.height,n:n} : null;
}"""
JS_ROW = """(needle) => {
  const r0 = (() => { let best=null, area=1e12;
    for (const el of document.body.querySelectorAll('*')) { if (el.closest('svg')) continue;
      const t=(el.innerText||'').replace(/\\s+/g,' '); if (!t.includes(needle)) continue;
      const r=el.getBoundingClientRect(); const a=r.width*r.height; if (a>0 && a<area) {area=a; best=r;} }
    return best; })();
  if (!r0) return null; const cx=r0.x+r0.width/2, cy=r0.y+r0.height/2; let best=null, area=1e12;
  for (const el of document.querySelectorAll('.box')) { const r=el.getBoundingClientRect();
    if (r.width<700) continue; if (cx<r.x||cx>r.x+r.width||cy<r.y||cy>r.y+r.height) continue;
    const a=r.width*r.height; if (a<area) {area=a; best=r;} }
  return best ? {x:best.x,y:best.y,w:best.width,h:best.height,n:1} : null;
}"""
JS_PLACE = """async ([png, bx, PADV, PADH, B, row]) => {
  const img = new Image(); img.src = 'data:image/png;base64,' + png; await img.decode();
  const c = document.createElement('canvas'); c.width = 1920; c.height = 1080; const g = c.getContext('2d');
  g.drawImage(img, 0, 0); const d = g.getImageData(0, 0, 1920, 1080).data;
  const ink = (x, y) => { if (x<0||y<0||x>=1920||y>=1080) return true; const i=(y*1920+x)*4; return (d[i]+d[i+1]+d[i+2])/3 < 215; };
  let x0=Math.floor(bx.x), y0=Math.floor(bx.y), x1=Math.ceil(bx.x+bx.w)-1, y1=Math.ceil(bx.y+bx.h)-1;
  let ix0=1e9, iy0=1e9, ix1=-1, iy1=-1;
  if (row) { ix0=x0; iy0=y0; ix1=x1; iy1=y1; } else {
    for (let y=y0; y<=y1; y++) for (let x=x0; x<=x1; x++) if (ink(x,y)) { if(x<ix0)ix0=x; if(x>ix1)ix1=x; if(y<iy0)iy0=y; if(y>iy1)iy1=y; }
    if (ix1 < 0) return {err:'no ink'};
  }
  const rowsHave = (y, a, b) => { for (let x=a; x<=b; x++) if (ink(x,y)) return true; return false; };
  const colsHave = (x, a, b) => { for (let y=a; y<=b; y++) if (ink(x,y)) return true; return false; };
  const need = (pad) => B + 2 + 2;   // border plus 2 px clear on each side
  // free space above/below within the horizontal span the box will cover
  const hx0 = ix0 - PADH - B, hx1 = ix1 + PADH + B;
  let up = 0; while (up < 60 && !rowsHave(iy0-1-up, hx0, hx1)) up++;
  let dn = 0; while (dn < 60 && !rowsHave(iy1+1+dn, hx0, hx1)) dn++;
  const pv = (gap) => Math.min(PADV, Math.floor((gap - B) / 2));
  const pt = pv(up), pb = pv(dn);
  const T = iy0 - pt - B, Bo = iy1 + pb + B;
  let lf = 0; while (lf < 60 && !colsHave(ix0-1-lf, T, Bo)) lf++;
  let rt = 0; while (rt < 60 && !colsHave(ix1+1+rt, T, Bo)) rt++;
  const pl = pv(lf), pr = pv(rt);
  const L = ix0 - pl - B, R = ix1 + pr + B;
  const clear = Math.min(pt, pb, pl, pr, up - pt - B, dn - pb - B, lf - pl - B, rt - pr - B);
  return {x:L, y:T, w:R-L+1, h:Bo-T+1, clear, gaps:[up,dn,lf,rt], ink:[ix0,iy0,ix1,iy1]};
}"""
JS_HL = """(css) => {const o=document.getElementById('__hl'); if(o) o.remove();
  if(!css) return; const d=document.createElement('div'); d.id='__hl'; d.style.cssText=css; document.body.appendChild(d);}"""
class R:
    def __enter__(self):
        self.p = sync_playwright().start()
        self.b = self.p.chromium.launch(channel="chrome", args=["--force-color-profile=srgb"])
        self.pg = self.b.new_page(viewport={"width":1920,"height":1080}, device_scale_factor=1)
        return self
    def __exit__(self,*a): self.b.close(); self.p.stop()
    def find(self, needle):
        k = None
        if "@" in needle and needle.rsplit("@",1)[1].isdigit(): needle, k = needle.rsplit("@",1)[0], int(needle.rsplit("@",1)[1])
        return self.pg.evaluate(JS_FIND, [needle, k])
    def get(self, needle, row): return self.find_row(needle) if row else self.find(needle)
    def find_row(self, needle): return self.pg.evaluate(JS_ROW, needle)
    def place(self, box, row=False, padv=12, padh=16, b=3):
        self.pg.evaluate(JS_HL, None)
        png = base64.b64encode(self.pg.screenshot()).decode()
        hl = self.pg.evaluate(JS_PLACE, [png, box, padv, padh, b, row])
        if "err" not in hl and hl["clear"] < 2:   # tight mono lines: a 2 px border fits the 6 px gap with 2 px clear
            hl2 = self.pg.evaluate(JS_PLACE, [png, box, padv, padh, 2, row])
            if "err" not in hl2 and hl2["clear"] >= 2: hl2["b"] = 2; return hl2
        hl["b"] = b; return hl
    def shot(self, path, hl=None, color="blue"):
        css = None
        if hl:
            s,t = COL[color]
            css = ("position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;border:%dpx solid %s;border-radius:10px;background:%s;"
                   "mix-blend-mode:multiply;z-index:9999;box-sizing:border-box;pointer-events:none") % (hl["x"], hl["y"], hl["w"], hl["h"], hl["b"], s, t)
        self.pg.evaluate(JS_HL, css)
        self.pg.screenshot(path=path)
