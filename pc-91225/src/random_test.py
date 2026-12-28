"""Independent floating-point tests (eigenvectors from scipy, no Krawtchouk formula). Not part of any proof."""
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(7)
def bases(j):
    d=int(2*j+1); m=j-np.arange(d); Jp=np.zeros((d,d))
    for k in range(1,d): Jp[k-1,k]=np.sqrt(j*(j+1)-m[k]*(m[k]+1))
    Jx=(Jp+Jp.T)/2; Jy=(Jp-Jp.T)/2j
    return d,[eigh(M)[1].conj().T for M in (Jx,Jy,np.diag(m))]
d,V=bases(4); worst=[9]*5
from scipy.optimize import minimize
def Smin(x):
    p=x[:9]+1j*x[9:]; p=p/np.linalg.norm(p); return -min((np.abs(M@p).sum())**2/9 for M in V)
for trial in range(3000):
    p=rng.normal(size=9)+1j*rng.normal(size=9)
    if trial%3==0: p=np.exp(1j*rng.uniform(0,2*np.pi,9))
    if trial%100==1: x=minimize(Smin,np.r_[p.real,p.imag],method='Powell',options=dict(maxiter=6)).x; p=x[:9]+1j*x[9:]
    p/=np.linalg.norm(p); S=[];ph=[]
    for M in V:
        a=M@p; S.append(np.abs(a).sum()**2/9); ph.append(M.conj().T@(a/np.abs(a))/3)
    G=np.array([[np.vdot(a,b) for b in ph] for a in ph]); g=np.abs(G); q=1-g**2; t=1-g
    lam=np.linalg.eigvalsh(G)[-1]; meanq=(q[0,1]+q[0,2]+q[1,2])/3
    worst[0]=min(worst[0],lam-sum(S)); worst[1]=min(worst[1],1+2*np.sqrt(1-meanq)-lam)
    for a in range(3):
        o=[b for b in range(3) if b!=a]; F=0;k2=0
        for b in o:
            w=3*np.abs(V[b]@ph[a]); F+=((w**2-1)**2).sum(); worst[2]=min(worst[2],18*t[a,b]-((w-1)**2).sum())
        k=np.sqrt(18*(t[a,o[0]]+t[a,o[1]])); worst[3]=min(worst[3],((2+k)*k)**2-F); worst[4]=min(worst[4],F)
print('slacks, all must be >= 0 up to 1e-12:',worst[:4]); print('smallest F met (bound 0.7494):',worst[4])
