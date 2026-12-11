import json, collections, random
C=json.load(open('work/corpus.json',encoding='utf8'))
texts={int(k):v for k,v in C['texts'].items()}; cisi={int(k):v for k,v in C['cisi'].items()}
key={'fish':[220,240,233,235,231],'man':[90],'person':[100],'one':[31],'two':[32],'moon':[900,923],'sun':[820],'leaf':[803,806,388,384],'tree':[405,407,413],'mountain':[503]}
sign2c={g:c for c,gs in key.items() for g in gs}
lex={'Gondi':{'fish':'mi:n','man':'mankal','person':'lokur','one':'ondi','two':'reɳɖu','moon':'dʒango','sun':'pora','leaf':'a:ki','tree':'mara','mountain':'meʈʈa'},
     'Tamil':{'fish':'mi:n','man':'a:ɳ','person':'maṉitaṉ','one':'onnu','two':'reɳɖu','moon':'nila','sun':'su:rjan','leaf':'ele','tree':'maram','mountain':'malai'},
     'Telugu':{'fish':'tʃe:pa','man':'magava:ɖu','person':'maniʂi','one':'okaʈi','two':'reɳɖu','moon':'tʃendruɖu','sun':'poddu','leaf':'a:ku','tree':'tʃeʈʈu','mountain':'konɖa'}}
T=[(k,s) for k,s in texts.items() if len(s)>=2]
tok=collections.Counter(g for _,s in T for g in s); tot=sum(tok.values())
cov_tok=sum(tok[g] for g in sign2c)/tot
full=[(k,s) for k,s in T if all(g in sign2c for g in s)]
full_j=[(k,s) for k,s in T if all(g in sign2c or g==740 for g in s) and any(g in sign2c for g in s)]
print('blind key covers %.1f%% of sign tokens'%(100*cov_tok))
print('texts (>=2 signs) fully readable:',len(full),'of',len(T),'| with jar left unread:',len(full_j))
# reading order: jar clusters at IDX 0 end, so read from last index to first
def read(s,lang): return ' '.join(lex[lang][sign2c[g]] if g in sign2c else '[JAR]' for g in reversed(s))
ex=sorted(full_j,key=lambda x:-len(x[1]))[:12]
for k,s in ex:
    print(cisi.get(k),'|',' / '.join(read(s,l) for l in lex))
# how many full readings are 'just a list of nouns/numbers' : all of them by construction
json.dump({'token_coverage':cov_tok,'full':len(full),'full_with_jar':len(full_j),'n_texts':len(T)},open('out/b3_blind_coverage.json','w'))
