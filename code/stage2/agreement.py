import csv, collections, json
A={r['unit_id']:r for r in csv.DictReader(open('coding_A.csv',encoding='utf8'))}
B={r['unit_id']:r for r in csv.DictReader(open('coding_B.csv',encoding='utf8'))}
ids=[i for i in A if i in B]
def kappa(f):
    a=[A[i][f].strip() for i in ids]; b=[B[i][f].strip() for i in ids]
    po=sum(x==y for x,y in zip(a,b))/len(ids)
    ca,cb=collections.Counter(a),collections.Counter(b)
    pe=sum(ca[k]*cb[k] for k in ca)/len(ids)**2
    return po,(po-pe)/(1-pe)
res={}
for f in ['primary_type','pic_link']:
    po,k=kappa(f); res[f]=dict(agree=po,kappa=k); print(f,'agree %.1f%% kappa %.2f'%(100*po,k))
# conservative + liberal counts
def cnt(f,src): return collections.Counter(src[i][f].strip() for i in ids)
both_Y=sum(A[i]['pic_link']=='Y' and B[i]['pic_link']=='Y' for i in ids)
either_Y=sum(A[i]['pic_link']=='Y' or B[i]['pic_link']=='Y' for i in ids)
both_N=sum(A[i]['pic_link']=='N' and B[i]['pic_link']=='N' for i in ids)
nonpic={'TITLE','CLAN','NAME','PLACE'}
both_np=sum(A[i]['primary_type'] in nonpic and B[i]['primary_type'] in nonpic for i in ids)
print('n',len(ids),'| picture link Y by both',both_Y,'by either',either_Y,'| N by both',both_N)
print('title/clan/name/place by both coders',both_np)
cm=collections.Counter((A[i]['primary_type'],B[i]['primary_type']) for i in ids if A[i]['primary_type']!=B[i]['primary_type'])
print('top disagreements',cm.most_common(6))
res.update(n=len(ids),pic_Y_both=both_Y,pic_Y_either=either_Y,pic_N_both=both_N,nonpic_both=both_np,A=dict(cnt('primary_type',A)),B=dict(cnt('primary_type',B)))
json.dump(res,open('coding_agreement.json','w'),indent=1)
