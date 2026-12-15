#!/usr/bin/env python3
"""Audio QC: loudnorm measurement + long silences via ffmpeg. Report only."""
import json, re, subprocess, sys
f=sys.argv[1]
r=subprocess.run(['ffmpeg','-i',f,'-vn','-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True)
m=re.search(r'\{\s*"input_i".*?\}',r.stderr,re.S)
if m:
    d=json.loads(m.group(0)); print(f"integrated {d['input_i']} LUFS, true peak {d['input_tp']} dBTP, LRA {d['input_lra']} LU, threshold {d['input_thresh']}")
    if abs(float(d['input_i'])+16)>1.5: print('WARN loudness off -16 LUFS target')
    if float(d['input_tp'])>-1: print('WARN true peak above -1 dBTP')
else: print('loudnorm parse failed')
r=subprocess.run(['ffmpeg','-i',f,'-vn','-af','silencedetect=noise=-45dB:d=2.5','-f','null','-'],capture_output=True,text=True)
sils=re.findall(r'silence_start: ([\d.]+).*?silence_duration: ([\d.]+)',r.stderr,re.S)
print(f"silences >2.5s: {len(sils)}")
for s,d in sils[:20]: print(f"  {float(s):.1f}s for {float(d):.1f}s (check intentional pause/pre-roll)")
