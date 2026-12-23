# second-best local minima of E(X)/E(U), full energy
import sys;sys.path.insert(0,sys.argv[1])
import numpy as np
from scan import weights
from scipy.optimize import minimize
from multiprocessing import Pool
def job(a):
    n,k,d=a;M=int(60*n);m,c=weights(n,k,d,M);rng=np.random.default_rng(1)
    def f(x):
        e=np.exp(-2j*np.pi*np.outer(m,x)/n);S=e.sum(1)
        return (c*abs(S)**2).sum(), 2*np.real((c*np.conj(S))[:,None]*e*(-2j*np.pi*m/n)[:,None]).sum(0)
    E0=f(np.arange(n))[0];L={}
    for t in range(60):
        x0=rng.random(n)*n
        r=minimize(lambda x:tuple(np.array(v)/E0 for v in f(x)),x0,jac=True,method='L-BFGS-B')
        key=round(r.fun,3)
        if key not in L: L[key]=np.sort((r.x-r.x[0])%n)
    return a,sorted(L.items())[:3]
if __name__=='__main__':
    J=[(n,k,d) for n in (3,4,5,6,8) for k in range(1,n) for d in (1.,.5)]
    with Pool(5) as p:
        for a,L in p.imap(job,J):
            print(a,[(v,list(np.round(x,2))) for v,x in L])
