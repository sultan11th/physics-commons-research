# search code, kept as it was run. It expects the folders work/ and runs/. The checker does not need it, it only reads the certificates.
import sys,time; sys.path.insert(0,'work')
from words import *
V14='a b c d e x y z w t u r s v'.split(); COR='A B C D E'.split(); VAR=V14+COR; n=len(VAR); ix={v:i for i,v in enumerate(VAR)}
SEED=dict(zip(V14,'..n.. .n.n. n..n. n...n n.n.n .p+p. np+p. n.p+p np+pn p+-p. np+-p p+p-p p+p+p p+-+p'.split()))
CS=dict(zip(COR,'np+p. n.p+p p+-p. np+-p p+p-p'.split()))
tr=lambda w:w.translate(str.maketrans('+-','-+'))
H5=[(q,v) for v,w in SEED.items() for q in sorted({w,w[::-1],tr(w),tr(w)[::-1]})]
def core(w): s=w.strip('.'); return s,len(w)-len(w.lstrip('.'))
def pm(p,q):
    r={}
    for a,x in p.items():
        for b,y in q.items():
            m=tuple(sorted(a+b)); r[m]=r.get(m,0)+x*y
            if not r[m]: del r[m]
    return r
def pa(p,q,c=1):
    r=dict(p)
    for m,x in q.items():
        r[m]=r.get(m,0)+c*x
        if not r[m]: del r[m]
    return r
# boost: sum_{d=1..4}[h_0,h_d]
Q3={}
for w1,v1 in H5:
    c1,o1=core(w1)
    for w2,v2 in H5:
        c2,o2=core(w2)
        for d in (1,2,3,4):
            out=defaultdict(int); mul(c1,o1,c2,o2+d,out,1); mul(c2,o2+d,c1,o1,out,-1)
            for k,x in out.items():
                if x: Q3[k]=pa(Q3.get(k,{}),{tuple(sorted((ix[v1],ix[v2]))):x})
for v,w in CS.items():
    done=set()
    for q,s in ((w,1),(w[::-1],-1),(tr(w),-1),(tr(w)[::-1],1)):
        q=core(q)[0]
        if q in done: continue
        done.add(q); Q3[q]=pa(Q3.get(q,{}),{(ix[v],):s})
Q3={k:p for k,p in Q3.items() if p}
H={}
for q,v in H5: c=core(q)[0]; H[c]=pa(H.get(c,{}),{(ix[v],):1}) 
def polys(H,Q):
    out={}
    for w,p in Q.items():
        for h,c in H.items():
            pr=pm(p,c)
            for k,x in comm(h,w).items(): out[k]=pa(out.get(k,{}),pr,x)
    return {k:p for k,p in out.items() if p}
if __name__=='__main__':
    print('H',{k:[(VAR[m[0]],x) for m,x in p.items()] for k,p in list(H.items())[:8]}); t=time.time()
    P=polys(H,Q3); print('Q3 words',len(Q3),'max',max(map(len,Q3)),'eqs',len(P),'%.1fs'%(time.time()-t))
    import pickle; pickle.dump((VAR,list(P.values())),open('runs/resh.pkl','wb'))
