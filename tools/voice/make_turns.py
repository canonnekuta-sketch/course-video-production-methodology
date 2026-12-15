# Build voice/turns.json from teaching/SCRIPT-MASTER.txt (v9): one turn per paragraph, long paragraphs split at
# sentence ends, and a forced split after each prediction question so the pause lands before the answer.
# Display text keeps the written form "QE Lab"; only the Fish text says "Q E Lab" (owner rule). No other respelling.
import json, re
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "shared"))
from lesson_paths import lesson_dir as _lesson_dir
V = _lesson_dir() + "/"
src = open(V+"teaching/SCRIPT-MASTER.txt").read().split("=== PRONUNCIATION")[0]
paras = [p.strip() for p in src.split("\n\n") if p.strip()]
THOUGHT = ("That answers the prediction", "Saved data lost ranks fourth", "The answer to the third prediction", "Two beliefs", "Back to the goal")
FORCE = ("predict where saved data lost ranks among the five rows.",)
def spoken(s): return re.sub(r"\s+", " ", re.sub(r"\[(CMD|EDITOR|PC|TERM):[^\]]*\]", " ", s)).strip()
turns = []
for p in paras:
    d = spoken(p)
    parts = [d]
    for f in FORCE:
        if f in d and not d.endswith(f):
            a, b = d.split(f, 1); parts = [a + f, b.strip()]
    chunks = []
    for d2 in parts:
        sents = re.split(r"(?<=[.?!])\s+", d2)
        if len(d2.split()) > 260:
            n = 2 if len(d2.split()) < 420 else 3
            tgt = len(d2.split()) / n; cur = []; out = []
            for s in sents:
                cur.append(s)
                if len(out) < n-1 and sum(len(x.split()) for x in cur) >= tgt: out.append(" ".join(cur)); cur = []
            if cur: out.append(" ".join(cur))
            chunks += out
        else: chunks.append(d2)
    for c in chunks:
        tag = "[thoughtful]" if c.startswith(THOUGHT) else "[calm]"
        turns.append({"id": "t%02d" % (len(turns)+1), "display": c, "text": tag + " " + c.replace("QE Lab", "Q E Lab")})
json.dump({"ref": "0efe38923c0b445ab09382e851ae1e30", "model": "s3-pro", "speed": 0.9, "turns": turns}, open(V+"production/voice/turns.json", "w"), indent=1)
open(V+"production/voice/master-script.txt","w").write("\n\n".join(t["display"] for t in turns)+"\n")
for t in turns: print(t["id"], len(t["display"].split()), t["display"][:45], "...", t["display"][-30:])
print("words", sum(len(t["display"].split()) for t in turns), "bytes", sum(len(t["text"].encode()) for t in turns))
