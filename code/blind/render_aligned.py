import json
from PIL import Image, ImageDraw, ImageFont
C=json.load(open('work/corpus.json',encoding='utf8'))
glyph={int(k):v for k,v in C['glyph'].items()}
# Kangali (Kosmos 2026, pp.14-15) words in his reading order; aligned to signs read right-to-left (last index first)
R={'M-304':['Aal','Koya','Pari','Pahandi','Muthawapoy','Aand','(not read)'],
   'M-306':['Kot','Aal','Aandi','Pollina','Potukoya','Aana','Aaya'],
   'M-308':['Hatum','Payar','Ta','Muthawapoy','Aar'],
   'M-260':['Gondola','Ta','Naal-Saga','Muthawapoy','Aana','Aal']}
f=ImageFont.truetype('fonts/indus.ttf',76); lab=ImageFont.truetype('arial.ttf',17); big=ImageFont.truetype('arialbd.ttf',20)
W=140; img=Image.new('RGB',(170+W*7,40+170*len(R)),'white'); d=ImageDraw.Draw(img)
d.text((10,8),'Seal impressions, drawn left to right as seen; the script is read right to left (arrow). Words under signs = Kangali 2026 reading.',font=lab,fill='black')
for r,(n,words) in enumerate(R.items()):
    s=[C['texts'][k] for k,v in C['cisi'].items() if v==n][0]; y=40+r*170
    d.text((10,y+50),n,font=big,fill='black'); d.text((10,y+80),'<-- read',font=lab,fill='#555')
    order=list(reversed(range(len(s))))  # reading order: highest index first
    for j,i in enumerate(order):
        x=170+W*i
        d.text((x+W//2,y+55),glyph.get(int(s[i]),'?'),font=f,fill='black',anchor='mm')
        d.text((x+W//2,y+108),str(s[i]),font=lab,fill='#1f4e79',anchor='mm')
        w=words[j] if j<len(words) else '?'
        d.text((x+W//2,y+135),w,font=big,fill='#8b1a1a' if s[i] in (740,741,742,90) else '#333',anchor='mm')
img.save('out/s2_kangali_aligned.png'); print('ok')
