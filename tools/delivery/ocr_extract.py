# OCR every image, PDF page and sampled video frame in a staged folder (copied from drive-upload/l0409/ocr2.py).
# Usage: python3 ocr_extract.py <stage folder> [tmp folder] [output jsonl]
# Needs rapidocr_onnxruntime, pdftoppm (poppler-utils) and ffmpeg. ffmpeg runs with -nostdin and samples frames on scene change or every 3 s.
import zipfile,os,io,re,json,subprocess,sys,glob
from rapidocr_onnxruntime import RapidOCR
ocr=RapidOCR()
S=sys.argv[1]  # a staged lesson folder holding Final/ and Raw/, or any folder of images, zips, PDFs and videos
T=sys.argv[2] if len(sys.argv)>2 else S.rstrip('/')+'-ocr-tmp'
OUTF=sys.argv[3] if len(sys.argv)>3 else S.rstrip('/')+'-ocr.jsonl'
os.makedirs(T,exist_ok=True)
items=[]
def collect(name,data):
    z=zipfile.ZipFile(io.BytesIO(data))
    for i in z.infolist():
        if i.is_dir(): continue
        low=i.filename.lower(); nm=name+'!'+i.filename
        if low.endswith(('.png','.jpg','.jpeg')):
            p=os.path.join(T,re.sub(r'[^A-Za-z0-9._-]','_',nm)); open(p,'wb').write(z.read(i)); items.append((nm,p,'img'))
        elif low.endswith(('.mp4','.webm','.mkv')):
            p=os.path.join(T,re.sub(r'[^A-Za-z0-9._-]','_',nm)); open(p,'wb').write(z.read(i)); items.append((nm,p,'vid'))
def listing():
    if any(os.path.isdir(os.path.join(S,sub)) for sub in ['Final','Raw']):
        for sub in ['Final','Raw']:
            d=os.path.join(S,sub)
            if not os.path.isdir(d): continue
            for f in sorted(os.listdir(d)): yield os.path.join(d,f), sub+'/'+f
    else:  # any folder: walk it, including nested images
        for dp,dn,fn in os.walk(S):
            if os.path.abspath(dp).startswith(os.path.abspath(T)): continue
            for f in sorted(fn): yield os.path.join(dp,f), os.path.relpath(os.path.join(dp,f),S)
for p,rel in listing():
    f=os.path.basename(p)
    if f.endswith('.zip'): collect(rel,open(p,'rb').read())
    elif f.endswith(('.png','.jpg','.jpeg')): items.append((rel,p,'img'))
    elif f.endswith('.mp4'): items.append((rel,p,'vid'))
    elif f.endswith('.pdf'):
        subprocess.run(['pdftoppm','-r','80','-png',p,T+'/pdf'],check=True)
        for x in sorted(glob.glob(T+'/pdf*.png')): items.append((rel+'#'+os.path.basename(x),x,'img'))
out=open(OUTF,'w'); count=0
for nm,p,kind in items:
    frames=[p]
    if kind=='vid':
        fd=T+'/frames'; os.makedirs(fd,exist_ok=True)
        for x in glob.glob(fd+'/*'): os.remove(x)
        step='1' if nm.startswith('Final/') else '3'
        subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-i',p,'-vf',"select='eq(n,0)+gt(scene,0.02)+gte(t-prev_selected_t,3)',setpts=N/FRAME_RATE/TB",'-fps_mode','vfr','-q:v','3',fd+'/f_%05d.jpg'],check=True)
        frames=sorted(glob.glob(fd+'/*'))
    for fr in frames:
        res,_=ocr(fr)
        text=' '.join(r[1] for r in (res or []))
        out.write(json.dumps({'name':nm+('#'+os.path.basename(fr) if kind=='vid' else ''),'text':text})+'\n'); count+=1
    if kind=='vid' and p.startswith(T): os.remove(p)
print('items',len(items),'frames',count)
