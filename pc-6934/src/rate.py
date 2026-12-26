import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # find qsup.py under python3 -I
import numpy as np
from scipy.optimize import minimize
from qsup import *
from ex4 import L4
def rate(H,L):
    d=len(L);D=d*d;I=np.eye(d)
    S=liou(H,L); vI=I.reshape(-1)
    A=np.vstack([S,vI]); rho=np.linalg.lstsq(A,np.r_[np.zeros(D),1],rcond=None)[0]
    al=vI@np.kron(L,I)@rho
    # remove the stationary part: X=L rho - al rho is traceless; solve S y = -X ; correlations tail int |..|^2 needs two-copy
    X=np.kron(L,I)@rho-al*rho
    w,V=np.linalg.eig(S); c=np.linalg.solve(V,X)
    fL=vI@np.kron(L,I)@V; fLd=vI@np.kron(L.conj().T,I)@V
    # C^chi=al^2+sum fL c e^{wt}, C^g=conj(al)al+sum fLd c e^{wt}
    k=np.argsort(-w.real)[1:]  # drop 0 mode
    w=w[k];c=c[k];fL=fL[k];fLd=fLd[k]
    lin=lambda f,a0: 2*np.real(np.conj(a0)*np.sum(f*c/(-w)))
    qua=lambda f: np.real(np.sum(np.outer(f*c,np.conj(f*c))/(-(w[:,None]+w[None,:].conj()))))
    q=2*(lin(fLd,abs(al)**2)+qua(fLd)-lin(fL,al**2)-qua(fL))
    n=np.real(vI@np.kron(L,L.conj())@rho)
    return q,n
def H_of(x,d):
    A=x.reshape(d,d); return np.triu(A)+np.triu(A,1).T+1j*(np.tril(A,-1)-np.tril(A,-1).T)
def opt(L,starts,seed,it=400):
    d=len(L);rng=np.random.default_rng(seed);best=0
    def f(x):
        try: q,n=rate(H_of(x,d),L)
        except Exception: return 0
        return -np.log10(max(q,1e-3)) if np.isfinite(q) else 0
    out=[]
    for s in range(starts):
        r=minimize(f,rng.normal(size=d*d)*rng.choice([.3,1,3]),method='Nelder-Mead',options=dict(maxiter=it*d*d,maxfev=it*d*d,adaptive=True,xatol=1e-9,fatol=1e-6))
        out.append(-r.fun)
    return sorted(out)[::-1][:4]
if __name__=="__main__":
    from multiprocessing import Pool
    T=lambda a,b,c,d,m:np.array([[a,0,c],[0,b,d],[0,0,m]],complex)
    J={'iv 0,1,mu=.5+.5i':T(0,1,1,1,.5+.5j),'iv 1,-1,mu=i':T(1,-1,1,.7,1j),'iv mu=a=1,b=0':T(1,0,1,1,1),'ii a=1 mu=i c=1':T(1,0,1,0,1j),'ii a=mu=1':T(1,0,1,0,1),'iv small c,d':T(0,1,.3,.3,1j),
       'N control a=1,b=i':T(1,1j,1,1,0),'4-level J2+J2':L4()[0],'rank1+dark':T(0,0,1,0,0)}
    args=[(L,2,s) for L in J.values() for s in range(4)]
    with Pool(30) as p: R=p.starmap(opt,args)
    for i,k in enumerate(J): print("%-20s"%k,np.round(sorted(sum(R[4*i:4*i+4],[]))[::-1][:6],2))
