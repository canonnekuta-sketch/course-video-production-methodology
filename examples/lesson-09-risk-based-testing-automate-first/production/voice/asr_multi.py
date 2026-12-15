# Two decoder settings per turn (beam 5, with and without previous-text conditioning); a turn passes only if BOTH match the script after normalisation.
import json, re, subprocess, sys, difflib, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="float32", cpu_threads=3)
T = {t["id"]: t for t in json.load(open("turns.json"))["turns"]}
W = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen".split()
SP = {"qelab":"qelab","judgement":"judgment","behaviors":"behaviours","color":"colour","valid login":"validlogin","username":"user name"}
def nm(s):
    s = s.replace("Q E Lab","qelab").replace("QE Lab","qelab").replace(" x "," times ").replace(" = "," equals ")
    o = []
    for w in s.split():
        w = re.sub(r"[^a-z0-9]","",w.lower())
        if not w: continue
        if w.isdigit() and int(w) < 16: w = W[int(w)]
        o.append(SP.get(w,w))
    return " ".join(o).replace("valid login","validlogin").replace("user name","username").split()
res = {}
for tid in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg","-v","error","-i","trim/%s.wav"%tid,"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout
    a = np.frombuffer(raw,np.float32); A = nm(T[tid]["display"]); outs = []
    for opts in ({"beam_size":5,"condition_on_previous_text":False},{"beam_size":5}):
        segs,_ = m.transcribe(a, **opts); txt = " ".join(s.text.strip() for s in segs); B = nm(txt)
        sm = difflib.SequenceMatcher(a=A,b=B,autojunk=False)
        d = [(" ".join(A[i1:i2])," ".join(B[j1:j2])) for op,i1,i2,j1,j2 in sm.get_opcodes() if op!="equal"]
        outs.append(d)
    print(tid, outs, flush=True)
