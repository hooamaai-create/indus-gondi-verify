import json, random, collections
C=json.load(open('work/corpus.json',encoding='utf8'))
T=[v for v in C['texts'].values() if len(v)>=2]
groups={'fish':[220,240,233,235,231],'man':[90],'person':[100],'one-stroke':[31],'two-stroke':[32],'jar':[740],'moon':[900,923],'tree':[405,407,413]}
random.seed(1)
def stats(texts,gs):
    first=last=n=0
    for s in texts:
        for i,g in enumerate(s):
            if g in gs:
                n+=1; first+= i==0; last+= i==len(s)-1
    return n,first,last
out={}
for name,gs in groups.items():
    n,f,l=stats(T,gs)
    if n==0: continue
    sims=[]
    for r in range(200):
        sh=[random.sample(s,len(s)) for s in T]
        _,f2,l2=stats(sh,gs); sims.append((f2,l2))
    fm=sum(a for a,_ in sims)/200; lm=sum(b for _,b in sims)/200
    out[name]=dict(n=n,idx0_end=f/n,shuffle_idx0=fm/n,last_end=l/n,shuffle_last=lm/n)
    print(f'{name:11s} n={n:5d}  at idx0-end {f/n:5.1%} (shuffle {fm/n:5.1%})   at far end {l/n:5.1%} (shuffle {lm/n:5.1%})')
# top bigrams of fish-family: what precedes/follows
fish=set(groups['fish']); nb=collections.Counter()
for s in T:
    for i,g in enumerate(s):
        if g in fish and i+1<len(s): nb[s[i+1]]+=1
print('signs on the far side of fish (top 8):',nb.most_common(8))
json.dump(out,open('out/b4_position.json','w'),indent=1)
