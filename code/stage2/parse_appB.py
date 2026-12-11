import re, json
L=open('recheck/kosmos.txt',encoding='utf8').read().split('\n')[1886:2327]
out=[]; cur=None
for ln in L:
    s=ln.strip()
    m=re.match(r'^\(([ivxlc]+)\)\s*(\d{4})\s+(\d{6})?(.*)$',s)
    if m:
        cur=dict(roman=m.group(1),m77=m.group(2),field=m.group(3),place=m.group(4).strip(),rl=None,lr=None,eng=None); out.append(cur); continue
    if not cur: continue
    if re.search(r'\(R\s*to\s*L',s) and cur['rl'] is None: cur['rl']=re.sub(r'\s*\(R\s*to\s*L.*$','',s)
    elif re.search(r'\(L\s*to\s*R',s) and cur['lr'] is None: cur['lr']=re.sub(r'\s*\(L\s*to\s*R.*$','',s)
    elif '(Eng)' in s and cur['eng'] is None: cur['eng']=s.replace('(Eng)','').strip(' -.')
json.dump(out,open('forensic/stage2/appB_readings.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(len(out),'readings;',sum(1 for o in out if o['rl']),'with R-to-L line')
import collections
print(collections.Counter(o['m77'][0] for o in out))
for o in out[:3]+out[-3:]: print(o['m77'],o['place'][:40],'|',o['rl'])
w=collections.Counter(x for o in out for x in (o['rl'] or '').replace('/',' ').split())
print(w.most_common(30))
