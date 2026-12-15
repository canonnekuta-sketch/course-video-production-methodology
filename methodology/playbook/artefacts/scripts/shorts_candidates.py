#!/usr/bin/env python3
"""Find Shorts candidate windows around prediction/result sentences in SRT."""
import re, sys
t=open(sys.argv[1]).read()
cues=[]
for b in re.split(r'\n\n+',t.strip()):
    m=re.search(r'(\d{2}):(\d{2}):(\d{2}),\d+ --> (\d{2}):(\d{2}):(\d{2}),\d+\n(.+)',b,re.S)
    if m: cues.append((int(m.group(1))*3600+int(m.group(2))*60+int(m.group(3)),int(m.group(4))*3600+int(m.group(5))*60+int(m.group(6)),' '.join(m.group(7).split())))
keys=('predict','what happens','result','executed','up-to-date','from-cache','baseline','tuned','majority','exactly','rule')
seen=[]
for i,(s,e,txt) in enumerate(cues):
    if any(k in txt.lower() for k in keys) and all(abs(s-x)>60 for x in seen):
        seen.append(s); print(f"{s//60:02d}:{s%60:02d} candidate ~{s}-{min(s+45,cues[-1][1])}s: {txt[:140]}")
print(f"{len(seen)} candidates. Each Short needs own hook, vertical reframe, burned captions, Canon approval.")
