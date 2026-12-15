import re,sys
t=open(sys.argv[1]).read()
t=t.split('=== PRONUNCIATION')[0]
s=re.sub(r'\[(CMD|EDITOR|PC|TERM)[^\]]*\]','',t)
ph=re.findall(r'\[[A-Z0-9_]+\]',s)
print('words',len(s.split()),'paragraphs',len([p for p in t.split('\n\n') if p.strip()]),'placeholders',ph)
bans=['welcome','in this lesson','let us',"let's",'here is','as you can see','notice','noticed','watch','on screen are','pause here','highlight','highlighting','in plain language','by the end you will','we are doing','we move to','outline','layout','video','slide','screen shows','board','we will','this lesson','recording','camera','pointer','click on the screen']
for b in bans:
    for m in re.finditer(r'\b'+re.escape(b)+r'\b',s,re.I): print('BAN',b,'|',s[max(0,m.start()-50):m.end()+30].replace('\n',' '))
print('dashes',len(re.findall('[\u2014\u2013]',t)),'spaced hyphens',len(re.findall(r' - ',s)))
print('so-links',len(re.findall(r', so ',s)))
