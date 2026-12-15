# Drive staging (copied from drive-upload/l0409/stage.py, paths made arguments).

import os, shutil, zipfile, re, json, hashlib, io
# Usage: python3 stage_drive.py <videos root> <output root> <lessons.json>
#   lessons.json maps lesson number to [folder slug, "NN Title"], for example
#   {"09": ["09-risk-based-testing-automate-first", "09 Risk-Based Testing What Should You Automate First"]}
# Writes <output root>/stage-NN/{Final,Raw} and <output root>/stage-log.json. Never deletes source files.
import sys
if len(sys.argv) != 4: raise SystemExit(__doc__ or "usage: stage_drive.py <videos root> <output root> <lessons.json>")
ROOT = sys.argv[1]
OUTROOT = sys.argv[2]
LIMIT = 95 * 1024 * 1024
LESSONS = {k: tuple(v) for k, v in json.load(open(sys.argv[3])).items()}
USERPATH = re.compile(rb"([A-Za-z]:(?:\\+|/)Users(?:\\+|/)(?!%USERNAME%))(?=[A-Za-z0-9._-])[^\\/\s\"\']+", re.I)
def excluded(rel):
    parts = rel.split("/")
    if "__pycache__" in parts: return "__pycache__"
    if any(p in ("venv", "node_modules", "appium-home") for p in parts): return "installed tool dependency (venv/node_modules/appium-home)"
    if rel.startswith("production/archive/"): return "production/archive old builds"
    if rel.startswith("production/editor/") : return None
    return None
def group_of(rel, slug):
    n = os.path.basename(rel)
    if rel in (f"production/{slug}-playable.mp4", f"production/{slug}.srt", f"production/{slug}.vtt") or rel.startswith("production/resources/"):
        return "Final"
    if rel.startswith("production/voice/"): return "voice"
    if rel in ("production/build/narration.wav", "production/build/narration-raw.wav"): return "narration"
    if rel.startswith(("production/build/html/", "production/build/layers/", "production/build/segs/", "production/build/shots/", "production/build/boards/")) or rel in ("production/build/video-only.mp4", "production/build/segments.json", "production/build/concat.txt", "production/build/extra-20r.html", "production/build/placement.json"):
        return "boards"
    if rel.startswith("production/editor/"): return "editor"
    if rel.startswith(("feasibility/", "emulator/", "production/pc/")): return "emulator"
    if rel.startswith("storyboard/"): return "storyboard"
    return "scripts"
report = {}
for num, (slug, title) in LESSONS.items():
    SRC = os.path.join(ROOT, slug)
    OUT = os.path.join(OUTROOT, f"stage-{num}")
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT + "/Final"); os.makedirs(OUT + "/Raw")
    log = {"redactions": {}, "excluded": {}, "groups": {}}
    groups = {}
    for dp, dn, fn in os.walk(SRC):
        for f in fn:
            p = os.path.join(dp, f); rel = os.path.relpath(p, SRC)
            ex = excluded(rel)
            if ex:
                log["excluded"].setdefault(ex, []).append(rel); continue
            g = group_of(rel, slug)
            groups.setdefault(g, []).append(rel)
    def data_for(rel):
        d = open(os.path.join(SRC, rel), "rb").read()
        new, k = USERPATH.subn(rb"\1%USERNAME%", d)
        if k: log["redactions"][rel] = k
        return new
    for g, rels in groups.items():
        log["groups"][g] = len(rels)
        if g == "Final":
            for rel in rels: open(os.path.join(OUT, "Final", os.path.basename(rel)), "wb").write(data_for(rel))
        elif g == "narration":
            pass
        elif g == "voice":
            continue
        else:
            zn = {"boards": "raw-boards-and-frames.zip", "editor": "raw-editor-captures.zip", "emulator": "raw-emulator-evidence.zip", "storyboard": "raw-storyboard.zip", "scripts": "raw-scripts-and-qc.zip"}[g]
            with zipfile.ZipFile(os.path.join(OUT, "Raw", zn), "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
                for rel in sorted(rels): z.writestr(rel, data_for(rel))
    # voice parts
    vparts = {}
    vdesc = {}
    order = [("main", "main"), ("fixed", "fixed"), ("trim", "trim")]
    idx = 0
    vrels = sorted(groups.get("voice", []))
    used = set()
    def zip_set(zn, rels):
        with zipfile.ZipFile(os.path.join(OUT, "Raw", zn), "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
            for rel in sorted(rels): z.writestr(rel, data_for(rel))
        return os.path.getsize(os.path.join(OUT, "Raw", zn))
    for sub, label in order:
        rels = [r for r in vrels if r.startswith(f"production/voice/{sub}/")]
        if not rels: continue
        used.update(rels)
        idx += 1
        # try one zip; if too big split takes alphabetically into two
        zn = f"raw-voice-part{idx}-{label}.zip"
        size = zip_set(zn, rels)
        if size > LIMIT:
            os.remove(os.path.join(OUT, "Raw", zn))
            # split files into k chunks by cumulative size
            sizes = [(r, os.path.getsize(os.path.join(SRC, r))) for r in sorted(rels)]
            total = sum(s for _, s in sizes); k = -(-total // (LIMIT - 2*1024*1024))
            chunks = [[] for _ in range(k)]; ci = 0; acc = 0
            for r, s in sizes:
                if acc + s > (ci + 1) * total / k and ci < k - 1 and chunks[ci]: ci += 1
                chunks[ci].append(r); acc += s
            for j, ch in enumerate(chunks):
                zn2 = f"raw-voice-part{idx}-{label}-{chr(97+j)}.zip"
                zip_set(zn2, ch)
                vdesc[zn2] = f"production/voice/{sub}: the per-paragraph takes, part {chr(97+j)} ({os.path.basename(sorted(ch)[0])} to {os.path.basename(sorted(ch)[-1])})"
        else:
            vdesc[zn] = f"production/voice/{sub}: the per-paragraph takes" + {"main": " as generated", "fixed": " after fixes", "trim": " after trimming"}[sub]
    rest = [r for r in vrels if r not in used]
    idx += 1
    zn = f"raw-voice-part{idx}-logs-and-scripts.zip"
    zip_set(zn, rest)
    subs = sorted(set(r.split("/")[2] for r in rest if r.count("/") >= 3))
    vdesc[zn] = "production/voice: turn text, word timestamps, the master script, voice scripts and logs" + ("".join(f", plus production/voice/{s}" for s in subs))
    # narration pieces
    man = []
    for f in ["narration.wav", "narration-raw.wav"]:
        p = os.path.join(SRC, "production/build", f)
        if not os.path.exists(p): continue
        data = open(p, "rb").read(); h = hashlib.sha256(data).hexdigest()
        if len(data) <= LIMIT:
            shutil.copy2(p, os.path.join(OUT, "Raw", f)); man.append((f, len(data), h, [f])); continue
        k = -(-len(data) // LIMIT); parts = []
        for i in range(k):
            pn = f"{f}.part{i+1:02d}-of-{k:02d}"
            open(os.path.join(OUT, "Raw", pn), "wb").write(data[i*LIMIT:(i+1)*LIMIT]); parts.append(pn)
        man.append((f, len(data), h, parts))
    with open(OUT + "/Raw/raw-voice-README.txt", "w") as w:
        w.write(f"Voice raw files for {title}\n\n")
        w.write(f"The upload tool accepts files up to 100 MB, so the voice raw files are split into {len(vdesc)} plain zip files" + (" plus the narration files" if man else "") + ":\n\n")
        for zn2, desc in vdesc.items(): w.write(f"  {zn2:<40} {desc}\n")
        for f, size, h, parts in man:
            if parts == [f]: w.write(f"  {f:<40} production/build/{f}\n")
            else: w.write("  " + ", ".join(parts) + ("   pieces of production/build/narration.wav (the finished narration)\n" if f == "narration.wav" else "   pieces of production/build/narration-raw.wav (the narration before processing)\n"))
        split_parts = [m for m in man if m[3] != [m[0]]]
        if split_parts:
            w.write("\nThe narration files are stored as byte pieces because each one is over 100 MB. To rebuild them, join the pieces in order.\n\nLinux or macOS:\n\n")
            for f, size, h, parts in split_parts: w.write(f"  cat {' '.join(parts)} > {f}\n")
            w.write("\nWindows (Command Prompt):\n\n")
            for f, size, h, parts in split_parts: w.write(f"  copy /b {'+'.join(parts)} {f}\n")
        if man:
            w.write("\nCheck the narration files (sha256):\n\n")
            for f, size, h, parts in man: w.write(f"  {f}  {size} bytes  sha256 {h}\n")
            w.write("\n  sha256sum " + " ".join(m[0] for m in man) + "      (Linux)\n")
    log["excluded"] = {k: (len(v) if len(v) > 12 else v) for k, v in log["excluded"].items()}
    log["files"] = {sub: sorted(os.listdir(os.path.join(OUT, sub))) for sub in ("Final", "Raw")}
    log["sizes"] = {sub + "/" + f: os.path.getsize(os.path.join(OUT, sub, f)) for sub in ("Final", "Raw") for f in os.listdir(os.path.join(OUT, sub))}
    log["over_limit"] = [k for k, v in log["sizes"].items() if v > 100*1024*1024]
    report[num] = log
json.dump(report, open(OUTROOT + "/stage-log.json", "w"), indent=1)
for num, log in report.items():
    print("##", num, "redactions", log["redactions"], "excluded", log["excluded"], "groups", log["groups"], "over", log["over_limit"])
    for k, v in sorted(log["sizes"].items()): print(f"   {v:>10} {k}")
