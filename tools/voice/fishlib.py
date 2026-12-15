# Copied from lesson 01 production/voice/fishlib.py; key loader changed to the env-var template tools/shared/fish_key.py.
import json, os, sys, time, urllib.request, urllib.error, wave
from pathlib import Path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from fish_key import load_fish_key  # env-var template
REF, SPEED, MODEL = "0efe38923c0b445ab09382e851ae1e30", 0.9, "s3-pro"
PRICE_PER_BYTE = 15.0 / 1_000_000
load_fish_key()
KEY = os.environ["FISH_API_KEY"]
def credit():
    req = urllib.request.Request("https://api.fish.audio/wallet/self/api-credit", headers={"Authorization": "Bearer " + KEY})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())
def tts(text, dest):
    body = {"text": text, "reference_id": REF, "format": "wav", "sample_rate": 44100, "normalize": True, "latency": "normal", "prosody": {"speed": SPEED}}
    req = urllib.request.Request("https://api.fish.audio/v1/tts", data=json.dumps(body).encode(), method="POST",
        headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json", "model": MODEL})
    t0 = time.monotonic()
    with urllib.request.urlopen(req, timeout=600) as r:
        raw = r.read()
    Path(dest).write_bytes(raw)
    with wave.open(str(dest)) as w: dur = w.getnframes() / w.getframerate()
    return dur, time.monotonic() - t0
