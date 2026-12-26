import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # find qsup.py under python3 -I
import numpy as np
from qsup import *
def L4(a=1.,b=1.):
    e=np.eye(4,dtype=complex)
    B=np.array([e[0],e[2]+a*e[1],e[1],e[3]+b*e[0]]).T   # |0>, w, u, x
    J=np.zeros((4,4),complex); J[0,1]=1; J[2,2]=1;J[3,3]=1;J[2,3]=1
    return B@J@np.linalg.inv(B),B
def ham(L,v,u):
    """H with (-iH - L^dag L/2) v = -conj(al) r (component outside v), same for u, symmetrised on the <u|H|v> entry"""
    d=len(L); G=.5*L.conj().T@L
    # orthonormal basis starting with v,u
    Q,_=np.linalg.qr(np.c_[v,u,np.random.default_rng(1).normal(size=(d,d))])
    Q=Q[:,:d]; Q[:,0]=v;Q[:,1]=u
    H=np.zeros((d,d),complex)
    want=np.zeros((d,2),complex)
    for j,p in enumerate((v,u)):
        al=p.conj()@L@p; r=L@p-al*p
        want[:,j]=Q.conj().T@(1j*(G@p-np.conj(al)*r))
    for j in (0,1):
        H[2:,j]=want[2:,j]; H[j,2:]=want[2:,j].conj()
    m=.5*(want[1,0]+np.conj(want[0,1])); H[1,0]=m;H[0,1]=np.conj(m)
    return Q@H@Q.conj().T, abs(want[1,0]-np.conj(want[0,1]))
if __name__=="__main__":
    L,B=L4()
    for eps in (.2,.1,.05,.025):
        lam=1j*eps; mu=-np.conj(lam)
        v=B[:,0]+lam*B[:,1]; u=B[:,2]+mu*B[:,3]
        assert abs(v.conj()@u)<1e-14
        v/=np.linalg.norm(v);u/=np.linalg.norm(u)
        H,mis=ham(L,v,u)
        psi=(v+u)/np.sqrt(2); rho=np.outer(psi,psi.conj())
        M,S=gen(H,L); N=16*16
        r2=np.kron(rho.reshape(-1),rho.reshape(-1))
        x0=np.r_[r2,np.zeros(N+1)]
        ev=np.linalg.eigvals(S); ev=ev[np.argsort(-ev.real)][:3]
        res=[]
        for c in (.25,1,4):
            T=c*eps**-4*.1
            q=(expm(M*T)@x0)[-1].real; n=nphot(S,L,rho,[T])[0]
            res.append("T=%.3g Q2/n=%.4g Q2/T^1.5=%.3g"%(T,q/n,q/T**1.5))
        print(eps,"mis/eps2 %.2g"%(mis/eps**2),"slow eig/eps^4",np.round(ev[1].real/eps**4,3),np.round(ev[2].real,3),"|",res)
