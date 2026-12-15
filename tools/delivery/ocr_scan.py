# OCR text privacy scan (copied from drive-upload/l0409/ocrscan.py). Usage: python3 ocr_scan.py <ocr jsonl> [...]
# Set PRIVACY_NAMES="name1,name2" to the private user names and machine names to flag; without it the user check matches nothing.
import os
import json,re,sys
pats={'user':re.compile('|'.join(re.escape(x.strip()) for x in os.environ['PRIVACY_NAMES'].split(',') if x.strip()),re.I) if os.environ.get('PRIVACY_NAMES') else re.compile(r'(?!)'),'winpath':re.compile(r'[A-Za-z]:[\\/]+Users',re.I),'desktop':re.compile(r'DESKTOP-[A-Z0-9]+',re.I),'homebox':re.compile(r'/home/box'),'workspace':re.compile(r'/workspace'),'token':re.compile(r'ghp_|github_pat_|sk-[A-Za-z0-9]{10}|AKIA|Bearer '),'apikey':re.compile(r'api[_ -]?key|secret|token|password',re.I),'email':re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')}
for n in sys.argv[1:]:
    hits=0; tot=0
    for l in open(n if n.endswith('.jsonl') else f'ocr-{n}.jsonl'):
        d=json.loads(l); tot+=1; t=d['text']
        f={k:sorted(set(m.group(0) for m in p.finditer(t))) for k,p in pats.items() if p.search(t)}
        if f:
            hits+=1; print(n,d['name'][-90:],f, '|', t[:0])
            for k in f:
                for v in f[k]:
                    i=t.lower().find(v.lower()); print('     ',k,repr(t[max(0,i-50):i+60]))
    print('##',n,'frames',tot,'frames with hits',hits)
