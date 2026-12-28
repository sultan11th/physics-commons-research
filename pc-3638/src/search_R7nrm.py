# search code, kept as it was run. It expects the folders work/ and runs/. The checker does not need it, it only reads the certificates.
exec(open('work/R7fit.py').read().split("vals={x for d")[0])
import random
random.seed(1)
allc=[(k,m) for k,d in C.items() for m in d]; small=sorted(C,key=lambda k:len(C[k]))
print('sizes',[len(C[k]) for k in small][:5],len(C[small[-1]]))
samp=[C[k][m] for k,m in random.sample(allc,6)]
def cost(k):
    m=random.choice(list(C[k])); iv=pow(C[k][m],-1,q); return max(max(map(abs,recog(x*iv))) for x in samp),k,m
def sq_(k): 
    try: return cost(k)
    except AssertionError: return (10**13,k,None)
with ProcessPoolExecutor(12) as ex: r=sorted(ex.map(sq_,list(C)),key=lambda x:x[0])
print(r[:6])
k,m=r[0][1:]; iv=pow(C[k][m],-1,q); C={a:{b:x*iv%q for b,x in d.items()} for a,d in C.items()}
vals={x for d in C.values() for x in d.values()}
with ProcessPoolExecutor(12) as ex: rc=dict(zip(vals,ex.map(recog,vals,chunksize=8)))
print('height',max(max(map(abs,r)) for r in rc.values()),'dens',sorted({r[4] for r in rc.values()})[:20],len(vals))
print('simplest',small[0],{b:rc[x] for b,x in C[small[0]].items()})
pickle.dump({k:{m:rc[x] for m,x in d.items()} for k,d in C.items()},open('runs/R7_exact.pkl','wb'))
