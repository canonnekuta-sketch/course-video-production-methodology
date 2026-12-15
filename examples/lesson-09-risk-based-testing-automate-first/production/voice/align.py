# Copied from video 05 (from video 01) voice/align.py (faster-whisper small.en, numpy input, script words kept, gaps interpolated).
import json, re, subprocess, difflib, numpy as np
from faster_whisper import WhisperModel
from pathlib import Path
D = Path(__file__).parent
turns = json.load(open(D/"turns.json"))["turns"]
m = WhisperModel("small.en", device="cpu", compute_type="float32", cpu_threads=4)
def load(p):
    raw = subprocess.run(["ffmpeg","-v","error","-i",str(p),"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout
    return np.frombuffer(raw, np.float32)
norm = lambda w: re.sub(r"[^a-z0-9]","",w.lower())

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def n2w(n):
    if n < 20: return [ONES[n]]
    if n < 100: return [TENS[n//10]] + ([ONES[n%10]] if n%10 else [])
    if n < 1000: return [ONES[n//100], "hundred"] + (["and"] + n2w(n%100) if n%100 else [])
    if 1100 <= n < 2000 and n % 100: return n2w(n//100) + ["hundred", "and"] + n2w(n%100)
    return n2w(n//1000) + ["thousand"] + ((["and"] if n%1000 < 100 else []) + n2w(n%1000) if n%1000 else [])
def expand(tok, s, e):
    m = re.fullmatch(r"([^0-9]*?)(\d+)(?:\.(\d+))?(%|'s)?([.,?!]*)", tok)
    if not m: return [(tok, s, e)]
    ws = n2w(int(m.group(2)))
    if m.group(3): ws += ["point"] + [ONES[int(c)] for c in m.group(3)]
    if m.group(4) == "%": ws += ["percent"]
    d = (e - s) / len(ws)
    return [(w, s + i*d, s + (i+1)*d) for i, w in enumerate(ws)]
out = {}; stats = []
for t in turns:
    a = load(D/"trim"/(t["id"]+".wav")); dur = len(a)/16000
    sw = t["display"].split(); A = [{"x":"times","=":"equals"}.get(w, norm(w)) for w in sw]; best = None  # Fish reads x and = as words
    for pad, opts in ((1.0, {"beam_size":5, "condition_on_previous_text":False}), (0.5, {"beam_size":5, "condition_on_previous_text":False}), (0.0, {"beam_size":5}), (1.5, {"beam_size":5, "condition_on_previous_text":False, "vad_filter":True})):
        b_ = np.concatenate([np.zeros(int(16000*pad), np.float32), a, np.zeros(16000, np.float32)])
        segs,_ = m.transcribe(b_, word_timestamps=True, **opts)
        hw = [x for s in segs for w in s.words for x in expand(w.word.strip(), max(0.0, w.start-pad), max(0.0, w.end-pad))]
        B = [norm(w[0]) for w in hw]
        tm = [None]*len(sw)
        sm = difflib.SequenceMatcher(a=A, b=B, autojunk=False)
        for blk in sm.get_matching_blocks():
            for k in range(blk.size): tm[blk.a+k] = (hw[blk.b+k][1], hw[blk.b+k][2])
        mt = sum(1 for x in tm if x)
        if best is None or mt > best[0]: best = (mt, tm)
        if mt >= 0.9*len(sw): break
    times = best[1]
    matched = sum(1 for x in times if x)
    # interpolate
    i = 0
    while i < len(sw):
        if times[i] is None:
            j = i
            while j < len(sw) and times[j] is None: j += 1
            t0 = times[i-1][1] if i > 0 else 0.0
            t1 = times[j][0] if j < len(sw) else dur
            L = sum(len(sw[k]) for k in range(i,j)) or 1; c = t0
            for k in range(i,j):
                d = (t1-t0)*len(sw[k])/L; times[k] = (c, c+d); c += d
            i = j
        else: i += 1
    out[t["id"]] = {"duration": dur, "words": [{"w": w, "s": round(s,3), "e": round(e,3)} for w,(s,e) in zip(sw,times)]}
    stats.append((t["id"], len(sw), matched))
    print(t["id"], len(sw), matched, round(100*matched/len(sw),1), flush=True)
json.dump(out, open(D/"word-timestamps-turns.json","w"), indent=0)
tot = sum(s[1] for s in stats); mt = sum(s[2] for s in stats)
print("MATCHED", mt, tot, round(100*mt/tot,1))
