# Fish main pass for video 09. s3-pro, Sophia reference, speed 0.9, explicit on every turn. Key loaded in-process by fishlib (never printed).
import json, sys, time
sys.path.insert(0, "/workspace/studio/mobile-qe/videos/01-why-mobile-testing-differs/production/voice")
import fishlib as F
from pathlib import Path
H = Path(__file__).parent; D = H / "main"; D.mkdir(exist_ok=True)
cfg = json.load(open(H / "turns.json"))
assert cfg["ref"] == F.REF == "0efe38923c0b445ab09382e851ae1e30" and cfg["model"] == F.MODEL == "s3-pro" and cfg["speed"] == F.SPEED == 0.9
only = set(sys.argv[1:])
log = open(H / "spend-log.jsonl", "a")
log.write(json.dumps({"event":"credit_before","credit":F.credit().get("credit"),"wall":time.strftime("%Y-%m-%dT%H:%M:%S%z")})+"\n"); log.flush()
for t in cfg["turns"]:
    if only and t["id"] not in only: continue
    dest = D / (t["id"] + ".wav")
    if not only and dest.exists() and dest.stat().st_size > 2000: continue
    ok = False
    for attempt in range(3):
        try:
            dur, el = F.tts(t["text"], dest); ok = True; break
        except Exception as e:
            log.write(json.dumps({"event":"error","id":t["id"],"err":str(e)[:200]})+"\n"); log.flush(); time.sleep(5)
    nb = len(t["text"].encode())
    log.write(json.dumps({"event":"tts","pass":"fix" if only else "main","id":t["id"],"ok":ok,"model":F.MODEL,"reference_id":F.REF,"speed":F.SPEED,"utf8_bytes":nb,"est_cost_usd":round(nb*F.PRICE_PER_BYTE,5)})+"\n"); log.flush()
    print(t["id"], nb, ok, flush=True)
log.write(json.dumps({"event":"credit_after","credit":F.credit().get("credit")})+"\n")
print("DONE")
