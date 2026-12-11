import json, sys
from PIL import Image, ImageDraw, ImageFont
C=json.load(open('work/corpus.json',encoding='utf8'))
glyph={int(k):v for k,v in C['glyph'].items()}
names=sys.argv[2:]; out=sys.argv[1]
rows=[(n,[C['texts'][k] for k,v in C['cisi'].items() if v==n][0]) for n in names]
f=ImageFont.truetype('fonts/indus.ttf',80); lab=ImageFont.truetype('arial.ttf',20)
W=130; img=Image.new('RGB',(200+W*9,150*len(rows)),'white'); d=ImageDraw.Draw(img)
for r,(n,s) in enumerate(rows):
    y=r*150; d.text((10,y+60),n+'\n(index 0 = right)',font=lab,fill='black')
    # draw so index0 is rightmost: as written right-to-left
    for i,g in enumerate(s):
        x=200+W*(len(s)-1-i)
        d.text((x+W//2,y+60),glyph.get(g,'?'),font=f,fill='black',anchor='mm')
        d.text((x+W//2,y+130),str(g),font=lab,fill='#1f4e79',anchor='mm')
img.save(out); print(out)
