import csv, collections, json
F=list(csv.DictReader(open('data/dravlex_forms.csv',encoding='utf8')))
P={r['ID']:r['Name'] for r in csv.DictReader(open('data/dravlex_parameters.csv',encoding='utf8'))}
langs=sorted({r['Language_ID'] for r in F}); g=[l for l in langs if 'Gondi' in l][0]
concepts=['tree','dog','star','horn','sun','foot','fish','two','one','man','person','moon','water','stone','name','eye','hand','mouth','hair','bird']
by=collections.defaultdict(lambda: collections.defaultdict(list))
for r in F: by[P[r['Parameter_ID']]][r['Language_ID']].append((r['Form'],r['Cognacy']))
res={}
for c in concepts:
    if c not in by: print('missing',c); continue
    gf=by[c].get(g)
    if not gf: print(c,'no Gondi'); continue
    gcls={x for _,cc in gf for x in cc.split(',')}
    share=sorted(l for l in langs if l!=g and any(set(cc.split(','))&gcls for _,cc in by[c].get(l,[])))
    tam=by[c].get('Tamil',[('-','')])[0][0]
    res[c]=dict(gondi=[f for f,_ in gf],shared_with=len(share),of=len(langs)-1,tamil=tam,langs=share)
    print(f"{c:7s} Gondi {'/'.join(f for f,_ in gf):18s} Tamil {tam:12s} shared by {len(share):2d}/{len(langs)-1}: {','.join(share)[:110]}")
json.dump(res,open('out/s2_key_specificity.json','w'),ensure_ascii=False,indent=1)
