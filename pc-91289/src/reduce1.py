import sys,time,numpy as np,pickle; sys.path.insert(0,'src'); from core import *
from multiprocessing import Pool
NRM=[np.sqrt(red(np.multiply.outer,[np.array([float(u@u) for u in B5[j]]) for j in t]).ravel()) for t in TYPES]
def smp(seed):
    rng=np.random.default_rng(seed); V,v,P,p=rand_proj(rng); s=symM(evalM(V,v,P,p)); c=2.**-(2*v+4*p)
    return [(a*c/np.outer(n,n)/np.prod([LC[j] for j in t])).astype(np.float64) for (a,b),n,t in zip(s,NRM,TYPES)]
def split(M,rng):
    """M: samples of a matrix *-algebra commutant structure. returns list of isometries W, one per irreducible class"""
    mean=M.mean(0); w,v=np.linalg.eigh(mean); v=v[:,w>1e-10*w[-1]]; M=np.einsum('ai,nab,bj->nij',v,M,v,optimize=True)
    H=np.tensordot(rng.normal(size=len(M)),M,1); e,z=np.linalg.eigh(H); n=len(e); i=0; cov=np.zeros((n,0)); out=[]
    def span(y):
        K=y[None]; rk=0
        while True:
            s,vt=np.linalg.eigh(K.T@K/len(K)); B=vt[:,s>1e-11*s[-1]].T
            if len(B)==rk or len(B)==n: return B.T
            rk=len(B); K=np.vstack([B]+[ (B@(np.tensordot(rng.normal(size=len(M)),M,1))) for _ in range(6)])
    while i<n:
        j=i
        while j<n and e[j]-e[i]<1e-8*np.abs(e).max(): j+=1
        if cov.shape[1] and np.linalg.norm(cov.T@z[:,i])>1e-5: i=j; continue
        W=span(z[:,i]); out.append((v@W,j-i)); Y=np.hstack([cov]+[span(z[:,q]) for q in range(i,j)]); u,s,_=np.linalg.svd(Y,full_matrices=False); cov=u[:,s>1e-6]; i=j
    assert cov.shape[1]==n,(cov.shape,n); return out
def job(k):
    rng=np.random.default_rng(k); return split(np.array([S[k] for S in SS]),rng)
if __name__=='__main__':
    t=time.time()
    with Pool(12) as p: SS=p.map(smp,range(5000,5072),chunksize=6)
    print('sampled',time.time()-t,flush=True)
    with Pool(12) as p: r=p.map(job,range(15),chunksize=1)
    for t_,x in zip(TYPES,r): print(t_,len(NRM[TYPES.index(t_)]),[(w.shape[1],m) for w,m in x])
    pickle.dump(r,open('runs/red_new.pkl','wb')); print('t',time.time()-t, 'blocks',sum(len(x) for x in r),'sum n(n+1)/2',sum(w.shape[1]*(w.shape[1]+1)//2 for x in r for w,_ in x))
