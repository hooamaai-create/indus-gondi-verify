import csv, json, collections, re
C=json.load(open('../work/corpus.json',encoding='utf8'))
texts={int(k):v for k,v in C['texts'].items()}
K=list(csv.DictReader(open('key_sign_pairs.csv',encoding='utf8')))
S={r['m77_sign']:r for r in csv.DictReader(open('concordance_sign.csv',encoding='utf8'))}
key=collections.defaultdict(list)  # corpus id -> values
unmapped=[]
for r in K:
    m=r['mahadevan_sign'].strip()
    if r['appendix']!='C' or not m.isdigit(): continue
    s=S.get(m)
    if not s or s['confidence'] not in ('high','medium') or not s['corpus_sign_id']: unmapped.append(m); continue
    vals=[v.strip() for v in re.split(r'[/|,]',r['value']) if v.strip()]
    key[int(s['corpus_sign_id'])].append((m,r['value'],r['meaning'],vals))
T=[s for s in texts.values() if len(s)>=2]
tok=collections.Counter(g for s in T for g in s); tot=sum(tok.values())
cov=sum(tok[g] for g in key)/tot
full=sum(all(g in key for g in s) for s in T)
print('Appendix C signs mapped to corpus ids (high/medium):',len(key),' unmapped M77 numbers:',len(unmapped))
print('token coverage %.1f%%; texts fully covered %d of %d'%(100*cov,full,len(T)))
top=tok.most_common(25)
for g,n in top:
    print(g,n,'->',[(m,v,mn[:30]) for m,v,mn,_ in key.get(g,[])] or 'NOT IN KEY')
nv=[len({x for e in key[g] for x in e[3]}) for g in key]
print('values per mapped sign: mean %.2f, max %d'%(sum(nv)/len(nv),max(nv)))
json.dump({str(g):[e[:3] for e in key[g]] for g in key},open('key_corpus_map.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
