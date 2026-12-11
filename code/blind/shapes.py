import json, collections, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
S=64
def cmap(path):
    return set(TTFont(path)['cmap'].getBestCmap().keys())
def render(ch, fontpath, size=120):
    f=ImageFont.truetype(fontpath,size)
    im=Image.new('L',(260,260),0); d=ImageDraw.Draw(im); d.text((130,130),ch,font=f,fill=255,anchor='mm')
    a=np.array(im)>100
    ys,xs=np.nonzero(a)
    if len(xs)<20: return None
    a=a[ys.min():ys.max()+1, xs.min():xs.max()+1]
    h,w=a.shape; m=max(h,w); pad=np.zeros((m,m),bool); pad[(m-h)//2:(m-h)//2+h,(m-w)//2:(m-w)//2+w]=a
    img=Image.fromarray((pad*255).astype('uint8')).resize((S,S))
    b=np.array(img)>60
    return b
from scipy.ndimage import distance_transform_edt as dte, binary_erosion
def edge(b): return b & ~binary_erosion(b)
def prep(b):
    e=edge(b); return e, dte(~e)
def sim(p,q):
    (e1,d1),(e2,d2)=p,q
    if e1.sum()==0 or e2.sum()==0: return 0
    c=(d2[e1].mean()+d1[e2].mean())/2   # symmetric chamfer distance in pixels
    return -c
C=json.load(open('work/corpus.json',encoding='utf8'))
texts=C['texts']; glyph={int(k):v for k,v in C['glyph'].items()}
freq=collections.Counter(g for s in texts.values() for g in s)
indus=[]
for g,_ in freq.most_common(100):
    b=render(glyph[g],'fonts/indus.ttf')
    if b is not None: indus.append((g,prep(b),b))
def script(path, lo, hi):
    cm=cmap(path); out=[]
    for cp in range(lo,hi):
        if cp in cm:
            b=render(chr(cp),path)
            if b is not None and b.sum()>40: out.append((cp,prep(b),b))
    return out
scripts={
 'Masaram Gondi':script('fonts/masaram.ttf',0x11D00,0x11D30),
 'Gunjala Gondi':script('fonts/gunjala.ttf',0x11D60,0x11D90),
 'Brahmi':script('fonts/brahmi.ttf',0x11005,0x11038),
 'Latin caps':[(cp,prep(b),b) for cp in range(65,91) for b in [render(chr(cp),'arial.ttf')] if b is not None],
}
# random stroke control: 40 random line drawings with 2-4 strokes
rng=random.Random(7)
rand=[]
for k in range(45):
    im=Image.new('L',(200,200),0); d=ImageDraw.Draw(im)
    for _ in range(rng.randint(2,4)):
        if rng.random()<0.3: x,y=rng.randint(20,120),rng.randint(20,120); d.ellipse([x,y,x+rng.randint(30,80),y+rng.randint(30,80)],outline=255,width=9)
        else: d.line([rng.randint(10,190),rng.randint(10,190),rng.randint(10,190),rng.randint(10,190)],fill=255,width=9)
    a=np.array(im)>100; ys,xs=np.nonzero(a); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
    h,w=a.shape;m=max(h,w);pad=np.zeros((m,m),bool);pad[(m-h)//2:(m-h)//2+h,(m-w)//2:(m-w)//2+w]=a
    b=np.array(Image.fromarray((pad*255).astype('uint8')).resize((S,S)))>60
    rand.append((k,prep(b),b))
scripts['Random strokes']=rand
N=min(len(v) for v in scripts.values()); print('letters per script',{k:len(v) for k,v in scripts.items()},'subsample to',N)
res={}; best={}
for name,inv in scripts.items():
    vals=[]
    for rep in range(30):
        sub=random.Random(rep).sample(inv,N)
        vals.append(np.mean([max(sim(p,q[1]) for q in sub) for _,p,_ in indus]))
    res[name]=(round(float(np.mean(vals)),3),round(float(np.std(vals)),3))
    best[name]=[(g,max(inv,key=lambda q:sim(p,q[1]))[0]) for g,p,_ in indus]
print('mean best-match chamfer distance (lower = more alike), equal inventory size:')
for k,v in sorted(res.items(),key=lambda x:-x[1][0]): print(f'  {k:16s} {-v[0]:.2f} px  (sd {v[1]:.2f})')
json.dump({'result':res,'N':N},open('out/b1_shapes.json','w'),indent=1)
# sheet of Indus vs best Masaram/Gunjala match for the 30 commonest
def tile(b): return Image.fromarray(((~b)*255).astype('uint8')).resize((80,80))
inv={n:{cp:b for cp,_,b in v} for n,v in scripts.items()}
sheet=Image.new('L',(3*90+20,30*90),255)
for i,(g,p,b) in enumerate(indus[:30]):
    sheet.paste(tile(b),(5,i*90+5))
    for j,n in enumerate(['Masaram Gondi','Gunjala Gondi']):
        cp=dict(best[n])[g]; sheet.paste(tile(inv[n][cp]),(95+j*90,i*90+5))
sheet.save('out/b1_best_matches.png')
