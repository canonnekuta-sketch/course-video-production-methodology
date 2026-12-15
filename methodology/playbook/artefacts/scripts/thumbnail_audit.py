#!/usr/bin/env python3
"""Thumbnail audit: size + small-size contact sheet for human legibility verdict."""
import sys
from pathlib import Path
from PIL import Image
outs=[]
for p in sys.argv[1:]:
    im=Image.open(p).convert('RGB'); print(p, im.size, 'PASS size' if im.size[0]>=1280 and im.size[1]>=720 else 'FAIL below 1280x720')
    sheet=Image.new('RGB',(640,360),'white')
    sheet.paste(im.resize((320,180)),(0,0)); sheet.paste(im.resize((168,94)),(340,0)); sheet.paste(im.resize((120,68)),(340,120))
    out=Path(p).with_suffix('.audit.png'); sheet.save(out); outs.append(str(out)); print(' contact sheet',out,'(320/168/120px wide: text must read at 168)')
