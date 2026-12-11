import csv,json,sys,os,collections
F=sys.argv[1];S2=os.path.join(F,'stage2')
cj=json.load(open(os.path.join(F,'work','corpus.json'),encoding='utf-8'))
ct={int(k):tuple(v) for k,v in cj['texts'].items()}; cs={int(k):v for k,v in cj['site'].items()}
rows=list(csv.DictReader(open(os.path.join(S2,'concordance_dl','paragorth','im77_corpus_lines.csv'),encoding='utf-8')))
mt=collections.defaultdict(list); ms={}
for r in sorted(rows,key=lambda r:(int(r['text_no']),int(r['side']),int(r['line']))):
    if r['line']!='9': mt[int(r['text_no'])]+= [s for s in r['signs_clean'].split() if s!='0']
    ms[int(r['text_no'])]=r['site']
cdup=collections.Counter((cs.get(k),v) for k,v in ct.items()); mdup=collections.Counter((ms[k],tuple(v)) for k,v in mt.items())
P=os.path.join(S2,'concordance_text.csv'); out=list(csv.DictReader(open(P,encoding='utf-8')))
c=collections.Counter()
for r in out:
    s=int(r['corpus_sealid']); m=int(r['m77_text'])
    nd=cdup[(cs.get(s),ct[s])]; md=mdup[(ms[m],tuple(mt[m]))]
    r['dup_corpus']=nd; r['dup_m77']=md
    if (nd>1 or md>1) and r['confidence']=='high': r['confidence']='medium'; r['notes']+='; identical sequence occurs on other objects (dup) - match picked by field symbol/greedy order'
    c[r['confidence']]+=1
w=csv.DictWriter(open(P,'w',newline='',encoding='utf-8'),fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
print(c, 'unique-sequence high:',c['high'])
