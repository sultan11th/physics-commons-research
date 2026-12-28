"""exact tensors of the five blocks in quotient coordinates; exact facial kernels"""
import sys;sys.path.insert(0,sys.argv[1]);from ex1 import *
from gsdp import indep
import scipy.linalg as sl
BL=[('F',1,(1,1,0,-1),(1,0,2,3),1),('F',1,(1,1,0,-1),(1,0,2,3),-1),('F',2,(1,0,-1,-1),(0,1,3,2),-1),('P',1,(0,1,1,-1),(0,2,1,3),1),('P',2,(0,1,-1,-1),(0,1,3,2),1)]
def combos(typ,c,s,sg):
    gs=amps(1,c,(3,)*4,99) if typ==1 else amps3(c,(3,)*4,99);seen=set();out=[]
    for g in sorted(gs,key=lambda g:(sum(g[1])+(0 if typ==1 else len(g[0][2])),sum(1 for e in g[1] if e),str(g))):
        if g in seen: continue
        e,h=(1,aperm(g,s)) if typ==1 else aperm3(g,s);seen|={g,h};e*=sg
        if h==g:
            if e==1: out.append(((1,g),))
        else: out.append(((1,g),(e,h)))
    return out
def evc(typ,cb,V):
    gs=sorted({g for co in cb for _,g in co},key=str);ix={g:i for i,g in enumerate(gs)};X=aeval(1,gs,V) if typ==1 else aeval3(gs,V)
    return np.array([sum(e*X[ix[g]] for e,g in co) for co in cb])
def r5(x,mx=60):
    """recognise a+b sqrt5 with small rationals"""
    best=None
    for den in range(1,mx):
        for b in range(-3*den,3*den+1):
            a=x-b/den*5**.5
            for d2 in (1,2,3,4,6,8,9,12,16,18,24,27,32,36,48,54,64,72,81,96,108):
                n=round(a*d2)
                if abs(a-n/d2)<1e-10:
                    q=(Fr(n,d2),Fr(b,den));h=abs(q[0].numerator)+q[0].denominator+abs(q[1].numerator)+q[1].denominator
                    if best is None or h<best[0]: best=(h,q)
        if best and best[0]<=den*3: break
    return best[1] if best else None
def blockdata(i):
    kind,typ,c,s,sg=BL[i];cb=KK['cbs'][i];n=len(cb);N=KK['N'][i];Nf=np.array([[float(a)+float(b)*5**.5 for a,b in x] for x in N])
    # tensor in quotient coords
    Q1=pickle.load(open('L1.pkl','rb'));Q0=pickle.load(open('L0.pkl','rb'));ix1={k:j for j,k in enumerate(Q1['cm'])};ix0={k:j for j,k in enumerate(Q0['cm'])}
    f1={j:a for a,j in enumerate(Q1['free'])};f0={j:a+len(f1) for a,j in enumerate(Q0['free'])}
    coset=[tuple([z]+[x for x in range(4) if x!=z]) for z in range(4)];coset=[tuple(c.index(i) for i in range(4)) for c in coset]
    cr1=functools.lru_cache(None)(lambda k:canonred(k,1));cr0=functools.lru_cache(None)(lambda k:canonred(k,0));T={}
    @functools.lru_cache(None)
    def coord(key):
        v={}
        if kind=='F':
            for z in coset:
                p,k=cr1(kperm(key,z))
                for f,x in Q1['L'][ix1[k]].items(): v[f1[f]]=v.get(f1[f],0)+x/(4*3**p)
            p,k=cr0(key)
            for f,x in Q0['L'][ix0[k]].items(): v[f0[f]]=v.get(f0[f],0)+x/3**p
        else:
            p,k=cr1(key)
            for f,x in Q1['L'][ix1[k]].items(): v[f1[f]]=v.get(f1[f],0)-x/3**p
        return v
    for a in range(n):
        for b in range(a+1):
            v={}
            for e,g in cb[a]:
                for e2,h in cb[b]:
                    for co,key in (prod(1,g,h) if typ==1 else prod3(g,h)):
                        for f,x in coord(key).items(): v[f]=v.get(f,0)+e*e2*co*x
            T[a,b]={f:x for f,x in v.items() if x}
    return dict(spec=BL[i],cb=cb,N=N,Nf=Nf,T=T,nc=len(f1)+len(f0))
if __name__=='__main__':
    t=time.time();KK=pickle.load(open('kern.pkl','rb'))
    with mp.get_context('fork').Pool(5) as p: R=p.map(blockdata,range(5),chunksize=1)
    for r in R: print(r['spec'],'n',len(r['cb']),'kernel dim',r['Nf'].shape[1],'nnzN',int((r['Nf']!=0).sum()),'tensor nnz',sum(len(v) for v in r['T'].values()))
    Q1=pickle.load(open('L1.pkl','rb'));Q0=pickle.load(open('L0.pkl','rb'));f1={j:a for a,j in enumerate(Q1['free'])};f0={j:a+len(f1) for a,j in enumerate(Q0['free'])}
    eI=(-1,-1,(0,)*16);eQ=(0,0,(0,)*16);b={};a={}
    for f,x in Q0['L'][Q0['cm'].index(eI)].items(): b[f0[f]]=x/81
    for f,x in Q1['L'][Q1['cm'].index(eQ)].items(): a[f1[f]]=x/27
    den=math.lcm(*[x.denominator for r in R for v in r['T'].values() for x in v.values()]);print('common denominator',den,'max num',max(abs(x*den) for r in R for v in r['T'].values() for x in v.values()),'%.0fs'%(time.time()-t));pickle.dump(dict(R=R,b=b,a=a,nc=len(f1)+len(f0)),open('ex3.pkl','wb'))
