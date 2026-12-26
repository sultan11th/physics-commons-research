import sys, math, numpy as np
sys.path.insert(0, sys.argv[1])
from laws import sample
from multiprocessing import Pool
RS=lambda N:(1-N**-.5,1,1+N**-.5,1.3,2,5,10)
def job(a):
    law,N,n,seed=a; rng=np.random.default_rng(seed); o=[]
    for _ in range(n):
        X=sample(law,N,rng); ph=np.exp(2j*np.pi*rng.random()); e1=N**-.75
        H=[np.log(np.linalg.svd(X-r*ph*np.eye(N),compute_uv=False)**2+e1**2).sum()-2*N*math.log(r) for r in RS(N)]
        o.append(np.array(H)-H[-1])
    return o
if __name__=="__main__":
    with Pool(28) as P:
        for law in ["gauss","skew"]:
            for N,n in [(50,4000),(100,2000),(200,1000),(400,400),(800,112),(1600,28)]:
                L=np.array(sum(P.map(job,[(law,N,max(1,n//28),7*N+i) for i in range(28)]),[]))
                sp=np.ptp(L,axis=1)
                print(law,N,len(L),"spread mean %.2f rms %.2f q99 %.2f max %.2f"%(sp.mean(),(sp**2).mean()**.5,np.quantile(sp,.99),sp.max()),"mean at r=1: %.2f sd %.2f"%(L[:,1].mean(),L[:,1].std()),flush=True)
