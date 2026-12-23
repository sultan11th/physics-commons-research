import numpy as np, sys
from scipy.optimize import minimize
from multiprocessing import Pool
def weights(n,k,d,M):
    m=np.arange(1,M+1);w=2*np.pi*m/n;b=np.pi/(2*d)
    # P=int_0^d b cos(bt)e^{-iwt}
    def I(a): return np.where(abs(a)<1e-9,d,(np.exp(1j*a*d)-1)/(1j*np.where(abs(a)<1e-9,1,a)))
    P=b/2*(I(b-w)+I(-b-w))
    G=(P-np.exp(-1j*w*(k+d))*np.conj(P))/(1j*w)/n
    return m,abs(G)**2/m
def job(a):
    n,k,d=a;M=40*n;m,c=weights(n,k,d,M);rng=np.random.default_rng(n*1000+k)
    def f(x):
        e=np.exp(-2j*np.pi*np.outer(m,x)/n);S=e.sum(1)
        return (c*abs(S)**2).sum(), 2*np.real((c*np.conj(S))[:,None]*e*(-2j*np.pi*m/n)[:,None]).sum(0)
    E0=f(np.arange(n))[0];best=(9e9,None)
    for t in range(60):
        x0=rng.random(n)*n if t%3 else np.round(rng.random(n)*n*2)/2+.05*rng.normal(size=n)
        r=minimize(lambda x:tuple(np.array(v)/E0 for v in f(x)),x0,jac=True,method='L-BFGS-B')
        if r.fun<best[0] : best=(r.fun,np.sort((r.x-r.x[0])%n))
    return n,k,d,E0,best[0],best[1]
if __name__=='__main__':
    J=[(n,k,d) for n in range(2,10) for k in range(1,n) for d in (1.,.7,.4)]
    with Pool(5) as p: R=p.map(job,J,chunksize=1)
    R.sort(key=lambda r:r[4])
    for r in R[:25]: print(r[:3],'E0=%.3e ratio=%.6f'%r[3:5],np.round(r[5],3))
    print(len(R),'below 1-1e-6:',sum(r[4]<1-1e-6 for r in R))
