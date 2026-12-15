# faster-whisper small.en transcript of every trimmed turn, saved for the listening check (asr-raw.json).
import json, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="float32", cpu_threads=4)
turns = json.load(open("turns.json"))["turns"]; out = {}
for t in turns:
    raw = subprocess.run(["ffmpeg","-v","error","-i","trim/%s.wav"%t["id"],"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout
    segs,_ = m.transcribe(np.frombuffer(raw,np.float32), beam_size=5, condition_on_previous_text=False)
    out[t["id"]] = " ".join(s.text.strip() for s in segs)
json.dump(out, open("asr-raw.json","w"), indent=1)
