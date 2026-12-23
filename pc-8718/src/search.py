import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from verify import *
def search(C,v,init=None,iters=90,seed=0):
    n=len(C.I); rng=np.random.default_rng(seed); best=np.full(n,1e9); W=np.zeros((4,n),dtype=np.int64)
    LAM=30.
    def tryit(w):
        nonlocal best
        c=C.corners(v,*w); o=c.sum(0)+LAM*np.maximum(0,c-cap-1e-14).sum(0); k=o<best; best=np.where(k,o,best); W[:,k]=w[:,k]
    cap=np.minimum(C.corners(v,*np.repeat([[2],[0],[0],[0]],n,1)),C.corners(v,*np.repeat([[3],[0],[0],[0]],n,1)))
    full=lambda a:np.repeat(np.array(a)[:,None],n,1)
    tryit(full([2,0,0,0])); tryit(full([3,0,0,0]))
    pos=W.copy(); pb=best.copy(); best=np.full(n,1e9)
    if init is not None: tryit(init)
    else:
        for ty in(0,1):
            for kz in range(8,256,20):
                for ks in(20,60,90,110,127,148,188,218,238,255):
                    for kt in(20,60,90,110,127): tryit(full([ty,kz,ks,kt]))
    mp=np.full((C.N+1,C.N+1),-1); mp[C.I,C.J]=np.arange(n)
    step=24
    for it in range(iters):
        if it%6==5:
            for di,dj in((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)):
                nb=mp[C.I+di,C.J+dj]; nb=np.where(nb<0,np.arange(n),nb); tryit(W[:,nb].copy())
        sc=max(1,int(step*0.92**it))
        for r in range(4):
            w=W.copy()
            for q in range(1,4):
                if r<3 and q-1!=r: continue
                w[q]+=rng.integers(-sc,sc+1,n)
            w[1]=np.clip(w[1],0,255); w[3]=np.clip(w[3],0,127); side=W[2]>=128; w[2]=np.where(side,np.clip(w[2],128,255),np.clip(w[2],0,127)); tryit(w)
    k=pb<best; out=np.where(k,pos,W); return out,W
if __name__=='__main__':
    kind,v2,v1=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
    C=Cells(kind); cy=Cycle(C,kind); t=time.time(); W,_=search(C,v2); t1=time.time()
    c=C.corners(v2,*W); U=C.assemble(c); b,w=cy.run(U,True)
    a=np.minimum(C.lo,C.hi)[list(w)]; print(kind,v2,'cells',len(C.I),'N',C.N,'S-4v2 %.3e  S-2 %.3e'%(b-4*v2,b-2),'m',np.round(C.m[list(w)],4),'a',a,'t',round(t1-t,1),round(time.time()-t1,2))
