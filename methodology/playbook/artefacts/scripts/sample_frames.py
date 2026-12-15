#!/usr/bin/env python3
"""Sample frames for alignment review and build labelled contact sheets.

For every manifest sentence: frames at start+0.3s, midpoint, end-0.3s.
Also frames either side of scene cuts (ffmpeg scene detection) so highlight
moves / transitions are covered. Contact sheets group sentences in pages,
each row labelled with sentence id, time range and first words, so a vision
reviewer can verdict each row against the manifest.
"""
import argparse, json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

def grab(video, t, path, width=640):
    subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", video,
                    "-frames:v", "1", "-vf", f"scale={width}:-2", "-y", path],
                   check=True)

def scene_cuts(video, thresh=0.35):
    p = subprocess.run(["ffmpeg", "-i", video, "-vf",
                        f"select='gt(scene,{thresh})',showinfo", "-f", "null", "-"],
                       capture_output=True, text=True)
    return sorted({round(float(m), 2) for m in re.findall(r"pts_time:([\d.]+)", p.stderr)})

def font(size=15):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def sheet(rows, frames_dir, out, per_page=6):
    """rows: list of (label, [frame paths]). One sheet per page."""
    paths = []
    for page in range(0, len(rows), per_page):
        chunk = rows[page:page+per_page]
        imgs = [[Image.open(p) for p in fs] for _, fs in chunk]
        w = max(i.width for r in imgs for i in r)
        h = max(i.height for r in imgs for i in r)
        label_h = 34
        sheet_img = Image.new("RGB", (w*3 + 16, (h+label_h)*len(chunk) + 8), "white")
        d = ImageDraw.Draw(sheet_img)
        for ri, ((label, _), r) in enumerate(zip(chunk, imgs)):
            y = 4 + ri*(h+label_h)
            d.text((6, y+4), label[:150], fill="black", font=font())
            for ci, im in enumerate(r):
                sheet_img.paste(im, (4 + ci*(w+4), y+label_h))
        p = f"{out}-p{page//per_page+1:02d}.png"
        sheet_img.save(p); paths.append(p)
    return paths

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--cuts", action="store_true", help="also sample either side of scene cuts")
    a = ap.parse_args()
    man = json.load(open(a.manifest))
    os.makedirs(a.outdir, exist_ok=True)
    rows = []
    for s in man["sentences"]:
        times = [s["start"]+0.3, (s["start"]+s["end"])/2, max(s["start"]+0.31, s["end"]-0.3)]
        fs = []
        for j, t in enumerate(times):
            p = os.path.join(a.outdir, f"s{s['id']:03d}-{['start','mid','end'][j]}.jpg")
            grab(a.video, t, p); fs.append(p)
        label = f"S{s['id']} {s['start']:.1f}-{s['end']:.1f}s  {s['text']}"
        rows.append((label, fs))
    sheets = sheet(rows, a.outdir, os.path.join(a.outdir, "contact"))
    print(f"{len(rows)} sentences, {len(sheets)} contact sheets")
    for p in sheets: print(p)
    if a.cuts:
        cuts = scene_cuts(a.video)
        crows = []
        for i, t in enumerate(cuts):
            fs = []
            for j, tt in enumerate([max(0, t-0.4), t+0.1, t+0.8]):
                p = os.path.join(a.outdir, f"cut{i:03d}-{j}.jpg")
                grab(a.video, tt, p); fs.append(p)
            crows.append((f"CUT {i} at {t:.1f}s (before/at/after)", fs))
        cs = sheet(crows, a.outdir, os.path.join(a.outdir, "cuts"))
        print(f"{len(cuts)} scene cuts, {len(cs)} cut sheets")
        for p in cs: print(p)

if __name__ == "__main__":
    main()
