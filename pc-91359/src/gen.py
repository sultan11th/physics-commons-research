import sys;sys.path.insert(0,'work');from lp3 import *;import core
from fractions import Fraction as Fr
KC={'Z':0,'Y':1,'A':2,'B':3};KN='ZYAB'
def base_maker(nb,eta,store=None):
    def base(M,gr,nr,rng):
        if store: return store[0],np.concatenate([eta/nr[q][ix] for q,ix in enumerate(store[0]) if len(ix)])
        sing=[q for q,g in enumerate(gr) if len(g[1])==0];sel=[np.zeros(0,int) for _ in gr];w=[]
        for q,g in enumerate(gr):
            if q in sing:
                n=len(g[2]);m=nb if g[0]=='A' else nb//4;p=nr[q]**-2.;ix_=np.sort(rng.choice(n,min(m,n),replace=False,p=p/p.sum()));sel[q]=ix_;w.append(eta/nr[q][ix_])
        if store is not None: store.append(sel)
        return sel,np.concatenate(w)
    return base
def mirror(kind,cell,typ,N):
    # t cell i -> -1-i ; s cell j -> N-1-j ; reversed time order. returns kind code, cells, types in time order
    # reversed order of A (t s s t s t) is t s t s s t -> as time reversal. handled by generic matching below
    raise NotImplementedError
