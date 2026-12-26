import sys, numpy as np
sys.path.insert(0, sys.argv[1])
from laws import sample
from multiprocessing import Pool
def tstar(r,eta):
    lo,hi=0.,1/eta
    lo=max(lo,np.sqrt(max(0,1-r*r))-eta)
    for _ in range(200):
        m=(lo+hi)/2
        if m*(r*r-1+(m+eta)**2)>eta: hi=m
        else: lo=m
    return (lo+hi)/2
def job(a):
    law,N,r,eta,n,seed=a
    rng=np.random.default_rng(seed); z=r*np.exp(0.7j); out=[]
    for _ in range(n):
        X=sample(law,N,rng); Y=X-z*np.eye(N)
        U,s,Vh=np.linalg.svd(Y)
        t=np.mean(eta/(s*s+eta*eta))
        # G21=R Y* = V s/(s^2+eta^2) U^*
        G21=(Vh.conj().T*(s/(s*s+eta*eta)))@U.conj().T
        Q=np.sum(X*G21.T)/N-t*t
        # isotropic entry deviation
        G12=(U*(s/(s*s+eta*eta)))@Vh
        M0=-z/(r*r+(t+eta)**2)
        dev=np.max(np.abs(G12-M0*np.eye(N)))
        out.append((abs(Q)**2,Q.real,Q.imag,t,t*t,s[-1]<eta,dev))
    return out
if __name__=="__main__":
    seed=0
    print("law N r-1 eta  rms|Q|N eta/(t)  EReQ*sqrtN  t/t*  rms(t-t*)N eta  sqrtN Et^2  P(smin<eta)/(N^.75eta)^2  dev*N^.25")
    with Pool(28) as P:
        for law in ["gauss","skew","skew2"]:
            for N,n in [(100,2000),(400,400),(1000,84)]:
                for dr,e in [(0,0),(1,0),(0,.125),(0,-.125)]:
                    r=1+dr*N**-.5; eta=N**(-.75-e)
                    seed+=100
                    L=[x for y in P.map(job,[(law,N,r,eta,max(1,n//28),seed+i) for i in range(28)]) for x in y]
                    L=np.array(L); ts=tstar(r,eta); t=L[:,3]
                    print(law,N,dr,e,"%.3f %.3f %.3f %.3f %.3f %.3f %.2f"%(np.sqrt(L[:,0].mean())*N*eta/t.mean(),L[:,1].mean()*N**.5,t.mean()/ts,np.sqrt(((t-ts)**2).mean())*N*eta,L[:,4].mean()*N**.5,L[:,5].mean()/(N**.75*eta)**2,L[:,6].mean()*N**.25),flush=True)
