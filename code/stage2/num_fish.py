import json, collections
C=json.load(open('../work/corpus.json',encoding='utf8'))
T=[s for s in C['texts'].values() if len(s)>=2]
NUM={1:1,2:2,3:3,4:4,5:5,6:6,7:7,13:3,14:4,15:5,16:6,17:7,18:8,19:9,31:1,32:2,33:3,34:4,35:5}
FISH={220:'plain',231:'inner stroke',233:'crossbar',235:'roofed',240:'horned',243:'capped',226:'bracketed',236:'roofed+brackets',241:'horned+brackets',228:'chevron fins'}
before_fish=collections.Counter(); before_other=collections.Counter(); byfish=collections.defaultdict(collections.Counter)
for s in T:
    for i in range(len(s)-1):
        a,b=s[i+1],s[i]          # a is read immediately before b (reading order = high index -> 0)
        if a in NUM:
            if b in FISH: before_fish[NUM[a]]+=1; byfish[FISH[b]][NUM[a]]+=1
            else: before_other[NUM[a]]+=1
tf,to=sum(before_fish.values()),sum(before_other.values())
print('numeral read just before a FISH sign: n=%d | before any other sign: n=%d'%(tf,to))
print('num  fish%%   other%%   ratio')
for n in range(1,10):
    f=before_fish[n]/tf if tf else 0; o=before_other[n]/to
    print(f'{n:3d}  {100*f:5.1f}  {100*o:6.1f}   {f/o if o else 0:5.2f}   (count {before_fish[n]})')
for k,c in byfish.items(): print(k,dict(sorted(c.items())))
json.dump({'before_fish':before_fish,'before_other':before_other,'by_fish':byfish},open('num_fish.json','w'),indent=1)
