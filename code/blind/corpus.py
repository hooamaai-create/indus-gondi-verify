import re, collections, html, json
t=open('data/pop.sql',encoding='utf8').read()
seqs=collections.defaultdict(dict)
for m in re.finditer(r'INSERT INTO GLYPHSEQUENCE[^;]*;',t,re.S):
    for a,b,c in re.findall(r'\((\d+)\s*,\s*(\d+)\s*,\s*(\d+)\)',m.group(0)):
        seqs[int(a)][int(c)]=int(b)
glyph={}
i=t.index('INSERT INTO GLYPH ('); j=t.index('INSERT INTO',i+10)
for gid,u in re.findall(r'\((\d+),\s*"([^"]*)"\)',t[i:j]):
    glyph[int(gid)]=html.unescape(u)
direc={int(a):d for a,d in re.findall(r'\((\d+), "[YN]", "([LR]/[LR])"\)',t)}
site={}
for a,s in re.findall(r'\((\d+), "(SI\d+)",',t): site[int(a)]=s
cisi={}
for a,s,c in re.findall(r'\((\d+), "(SI\d+)", "[^"]*", (NULL|"[^"]*")',t): cisi[int(a)]=c.strip('"')
texts={sid:[d[i] for i in sorted(d) if d[i]!=0] for sid,d in seqs.items()}
json.dump({'texts':texts,'glyph':glyph,'dir':direc,'site':site,'cisi':cisi},open('work/corpus.json','w'),ensure_ascii=False)
freq=collections.Counter(g for s in texts.values() for g in s)
print(len(texts),sum(freq.values()),len(freq)); print(freq.most_common(20))
print('dir counts',collections.Counter(direc.values()))
