"""Floating-point multistart search over all 3D lattices. Heuristic, not a proof. usage: explore.py n m V1 V2 ..."""
import sys, numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
R=5
g=np.arange(-R,R+1); I=np.array(np.meshgrid(g,g,g)).reshape(3,-1).T
I=I[[tuple(v)>(0,0,0) for v in I]].astype(float)
def E(p,n,m,V):
    B=np.array([[np.exp(p[0]),0,0],[p[2],np.exp(p[1]),0],[p[3],p[4],1.]]); B[2,2]=V/(B[0,0]*B[1,1])
    if np.linalg.cond(B)>12: return 1e3
    q=((I@B)**2).sum(1)
    return float(np.sum(m*q**(-n/2)-n*q**(-m/2))/(n-m))
def gram(p,V):
    B=np.array([[np.exp(p[0]),0,0],[p[2],np.exp(p[1]),0],[p[3],p[4],1.]]); B[2,2]=V/(B[0,0]*B[1,1]); return B
def norms(p,V,k=9):
    q=np.sort((((I@gram(p,V))**2).sum(1))); return np.sqrt(q[:k])
def fam(n,m,V):
    from scipy.optimize import minimize_scalar
    D=I[(I.sum(1)%2)==0]
    def bct(lx):
        X=np.exp(lx); q=(4*X)**(-1/3)*V**(2/3)*(X*D[:,0]**2+D[:,1]**2+D[:,2]**2); return np.sum(m*q**(-n/2)-n*q**(-m/2))/(n-m)
    def sh(ly):
        Y=np.exp(ly); q=(4/(3*Y))**(1/3)*V**(2/3)*(I[:,0]**2+I[:,0]*I[:,1]+I[:,1]**2+Y*I[:,2]**2); return np.sum(m*q**(-n/2)-n*q**(-m/2))/(n-m)
    gr=np.linspace(-2.2,1.5,371); o=[]
    for f in (bct,sh):
        v=[f(t) for t in gr]; i=int(np.argmin(v)); r=minimize_scalar(f,bounds=(gr[max(i-1,0)],gr[min(i+1,370)]),method='bounded',options=dict(xatol=1e-10)); o+=[r.fun,np.exp(r.x)]
    return bct(0.0),*o
def job(a):
    n,m,V=a; rng=np.random.default_rng(1); best=(9e9,None)
    for t in range(60):
        p=np.concatenate([rng.normal(0,.15,2),rng.uniform(-.6,.6,3)])
        r=minimize(E,p,args=a,method='BFGS',options=dict(gtol=1e-7))
        if r.fun<best[0]-1e-10: best=(r.fun,r.x)
    return a,best,fam(n,m,V),norms(best[1],V)
if __name__=='__main__':
    n,m=float(sys.argv[1]),float(sys.argv[2])
    with Pool(8) as P:
        for a,b,f,q in P.imap(job,[(n,m,float(v)) for v in sys.argv[3:]]):
            print("V=%.4f free %.7f fcc %.6f bct %.6f(X=%.3f) sh %.6f(Y=%.3f) gap %.2e |"%(a[2],b[0],*f,min(f[0],f[1],f[3])-b[0]),np.round(q,3),flush=True)
