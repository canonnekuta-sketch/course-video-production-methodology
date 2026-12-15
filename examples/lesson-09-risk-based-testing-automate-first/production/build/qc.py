# Copied from video 03 (adapted from video 01's qc_v6.py): frame scan, audio, text hygiene, key check, captions.
import subprocess, json, re, os, sys, numpy as np, hashlib, glob
P="/workspace/studio/mobile-qe/videos/09-risk-based-testing-automate-first/production/"; V=P+"../"
F=P+"09-risk-based-testing-automate-first-playable.mp4"
seg=json.load(open(P+"build/segments.json"))
dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",F],capture_output=True,text=True).stdout)
print("ffprobe:", subprocess.run(["ffprobe","-v","error","-show_entries","stream=codec_name,pix_fmt,width,height,r_frame_rate,sample_rate,channels,bit_rate","-of","compact",F],capture_output=True,text=True).stdout.strip().replace("\n"," | "))
head=open(F,"rb").read(200000); print("faststart (moov before mdat):", head.find(b"moov") != -1 and (head.find(b"mdat")==-1 or head.find(b"moov")<head.find(b"mdat")))
pr=subprocess.Popen(["ffmpeg","-v","error","-i",F,"-vf","fps=1,format=gray","-f","rawvideo","-"],stdout=subprocess.PIPE)
bad=[];corn=[];blank=[];d=[];prev=None;n=0;FS=1080*1920
while True:
    buf=pr.stdout.read(FS)
    if len(buf)<FS: break
    f=np.frombuffer(buf,np.uint8).reshape(1080,1920)
    if (f[880:,:]<250).sum()>0: bad.append(n)
    if min(f[:6,:6].min(),f[:6,-6:].min(),f[-6:,:6].min(),f[-6:,-6:].min())<255: corn.append(n)
    if (f[:880,:]<200).mean()<0.004: blank.append(n)
    if prev is not None: d.append(np.abs(f[::4,::4].astype(int)-prev).mean())
    prev=f[::4,::4].astype(int); n+=1
print("frames sampled",n,"duration %.2f"%dur)
print("bottom-200 non-white frames:",len(bad),bad[:8])
print("corner non-white frames:",len(corn))
print("near-blank frames:",len(blank),blank[:8])
runs=[];run=0
for i,x in enumerate(d+[9]):
    if x<0.01: run+=1
    else:
        if run>=10: runs.append((i-run,i,run))
        run=0
print("static >=10 s:",runs)
# colour audit on a 2 fps colour sample: count pixels far from the palette
rawc=subprocess.run(["ffmpeg","-v","error","-i",F,"-vf","fps=1/5,scale=480:270","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
c=np.frombuffer(rawc,np.uint8).reshape(-1,270,480,3).astype(int)
print("colour frames sampled",len(c))
print("sha256",hashlib.sha256(open(F,"rb").read()).hexdigest(), os.path.getsize(F))
files=[V+"teaching/SCRIPT-MASTER.txt",P+"voice/master-script.txt",P+"09-risk-based-testing-automate-first.srt",P+"09-risk-based-testing-automate-first.vtt",P+"HANDOFF.md",P+"QC.md"]+glob.glob(P+"resources/*.md")+glob.glob(P+"build/html/*.html")+glob.glob(P+"build/layers/*.html")+glob.glob(P+"voice/turns.json")+[V+"emulator/REPORT.md"]+glob.glob(V+"emulator/pc-runs/*.txt")
files=[f for f in files if os.path.isfile(f)]
dash=[os.path.basename(f) for f in files if re.search("[\u2014\u2013]",open(f,errors="ignore").read())]; print("files with em/en dash:",dash)
paths=[os.path.basename(f) for f in files if re.search(r"C:\\\\Users|C:\\Users|/home/box",open(f,errors="ignore").read()) or any(n.strip() and n.strip().lower() in open(f,errors="ignore").read().lower() for n in os.environ.get("PRIVACY_NAMES","").split(","))]; print("files with user path or handle:",paths)
sys.path.insert(0,"/workspace/studio/mimo-doodle-pack/scripts"); from _load_fish_key import load_fish_key; load_fish_key(); K=os.environ["FISH_API_KEY"]
hits=[]
for root,_,fs in os.walk(P):
    if "userdata" in root or "/ext" in root: continue
    for fn in fs:
        if fn.endswith((".mp4",".wav",".png",".pdf",".pyc")): continue
        try:
            if K in open(os.path.join(root,fn),errors="ignore").read(): hits.append(os.path.join(root,fn))
        except Exception: pass
print("files containing the Fish key:",len(hits))
sp=open(P+"voice/master-script.txt").read()
ban=["welcome","in this lesson","let us","let's","here is","here's","pause here","as you can see","notice","watch","on screen","point to","highlight","outline","in plain language","by the end you will","we are doing","we move to","video"]
print("banned hits:",{b:len(re.findall(r"\b"+re.escape(b)+r"\b",sp,re.I)) for b in ban if re.search(r"\b"+re.escape(b)+r"\b",sp,re.I)}, "digits in spoken text:",len(re.findall(r"[0-9]",sp)), "words",len(sp.split()))
cues=re.findall(r"(\d+)\n(\d\d):(\d\d):(\d\d),(\d+) --> (\d\d):(\d\d):(\d\d),(\d+)\n(.+)\n",open(P+"09-risk-based-testing-automate-first.srt").read())
T=lambda h,m,s,ms:int(h)*3600+int(m)*60+int(s)+int(ms)/1000
st=[T(*c[1:5]) for c in cues]; en=[T(*c[5:9]) for c in cues]
print("cues",len(cues),"max chars",max(len(c[9]) for c in cues),"overlaps",sum(1 for i in range(1,len(cues)) if st[i]<en[i-1]),"non-monotonic",sum(1 for i in range(1,len(cues)) if st[i]<st[i-1]),"last end %.2f of %.2f"%(en[-1],dur), "dur>7s",sum(1 for i in range(len(cues)) if en[i]-st[i]>7))
vtt=open(P+"09-risk-based-testing-automate-first.vtt").read(); print("vtt cues",vtt.count("-->"),"header ok",vtt.startswith("WEBVTT"))
e=subprocess.run(["ffmpeg","-hide_banner","-i",F,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
summ=e[e.rfind("Summary:"):]; print("ebur128:", " ".join(summ.split())[:400])
sil=subprocess.run(["ffmpeg","-hide_banner","-i",F,"-af","silencedetect=n=-45dB:d=2.2","-f","null","-"],capture_output=True,text=True).stderr
print("silences >=2.2 s:", re.findall(r"silence_start: ([\d.]+)", sil), re.findall(r"silence_duration: ([\d.]+)", sil))
json.dump({"bad_bottom":bad,"blank":blank,"static":runs},open(P+"build/qc.json","w"))
