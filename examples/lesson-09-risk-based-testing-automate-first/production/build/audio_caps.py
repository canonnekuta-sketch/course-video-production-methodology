# Copied from video 03 (adapted from video 01 audio_caps.py): place trimmed turns, loudnorm, archive old playable, mux, word-aligned captions.
import json, subprocess, re, sys, os, numpy as np, datetime, shutil, glob
sys.path.insert(0, os.path.dirname(__file__))
from timeline import build, W, ORDER, P
T, total, steps = build()
SR = 48000
buf = np.zeros(int(total*SR)+SR, np.float32)
for t in ORDER:
    a = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",P+"voice/trim/%s.wav"%t,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout, np.float32)
    i = int(round(T[t]*SR)); buf[i:i+len(a)] += a
buf = buf[:int(round(total*SR))]
B = P+"build/"
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-",B+"narration-raw.wav"],input=buf.tobytes(),check=True)
m = subprocess.run(["ffmpeg","-hide_banner","-i",B+"narration-raw.wav","-af","loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
j = json.loads(m[m.rfind("{"):m.rfind("}")+1])
af = "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true" % (j["input_i"],j["input_tp"],j["input_lra"],j["input_thresh"],j["target_offset"])
subprocess.run(["ffmpeg","-v","error","-y","-i",B+"narration-raw.wav","-af",af+",aresample=48000","-ar","48000","-ac","2",B+"narration.wav"],check=True)
# mux
OUT = P+"09-risk-based-testing-automate-first-playable.mp4"
if os.path.exists(OUT):
    os.makedirs(P+"archive", exist_ok=True)
    shutil.move(OUT, P+"archive/09-risk-based-testing-automate-first-playable-%s.mp4" % datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
subprocess.run(["ffmpeg","-v","error","-y","-i",B+"video-only.mp4","-i",B+"narration.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000","-shortest","-movflags","+faststart",OUT],check=True)
# captions from aligned display words
MAP = []   # lesson 7 script already uses written forms (digits, identifiers); align keeps script words
nz = lambda w: re.sub(r"[^a-z0-9]","",w.lower())
words = []
for t in ORDER:
    ws = W[t]["words"]; i = 0
    while i < len(ws):
        hit = None
        for src, dst in MAP:
            p = src.split()
            if [nz(x["w"]) for x in ws[i:i+len(p)]] == p: hit = (len(p), dst); break
        if hit:
            n, dst = hit; last = ws[i+n-1]["w"]; tail = re.sub(r"^.*?([.,;:?!]*)$", r"\1", last)
            words.append((dst+tail, T[t]+ws[i]["s"], T[t]+ws[i+n-1]["e"])); i += n
        else:
            words.append((ws[i]["w"], T[t]+ws[i]["s"], T[t]+ws[i]["e"])); i += 1
    words.append(None)  # turn break
cues = []; cur = []
def flush():
    global cur
    if cur: cues.append([" ".join(w[0] for w in cur), cur[0][1], cur[-1][2]]); cur = []
for w in words:
    if w is None: flush(); continue
    line = " ".join(x[0] for x in cur+[w])
    if cur and (len(line) > 42 or w[2]-cur[0][1] > 4.5): flush()
    cur.append(w)
    txt = " ".join(x[0] for x in cur)
    if re.search(r"[.?!]$", w[0]) or (re.search(r"[,;:]$", w[0]) and len(txt) >= 24): flush()
flush()
for a,b in zip(cues, cues[1:]):
    a[2] = min(a[2]+0.25, b[1]-0.04)
def ts(x, sep): h=int(x//3600); m=int(x%3600//60); s=x%60; return "%02d:%02d:%06.3f" % (h,m,s) if sep=="." else ("%02d:%02d:%06.3f" % (h,m,s)).replace(".",",")
srt = "".join("%d\n%s --> %s\n%s\n\n" % (i+1, ts(c[1],","), ts(c[2],","), c[0]) for i,c in enumerate(cues))
vtt = "WEBVTT\n\n" + "".join("%s --> %s\n%s\n\n" % (ts(c[1],"."), ts(c[2],"."), c[0]) for c in cues)
open(P+"09-risk-based-testing-automate-first.srt","w").write(srt); open(P+"09-risk-based-testing-automate-first.vtt","w").write(vtt)
print("cues", len(cues), "max len", max(len(c[0]) for c in cues), "loudnorm in", j["input_i"], j["input_tp"])
