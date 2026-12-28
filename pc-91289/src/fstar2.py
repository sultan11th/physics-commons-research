"""Numerical cutoff F*: hull of p_j(X)=sum_{wt j}|Tr X W|^2/16 over normalised rank-3 X (not only projectors)."""
import sys,numpy as np
from math import comb
from scipy.optimize import minimize,linprog
sys.path.insert(0,'src'); from sos_prof import *
rng=np.random.default_rng(int(sys.argv[1]))
W=np.einsum('aij,bkl,cmn,dop->abcdikmojlnp',sg,sg,sg,sg).reshape(256,256); wt=wt4.ravel(); Wc=W.conj()
def pj(X): v=Wc@X.ravel(); return np.array([np.sum(abs(v[wt==j])**2) for j in range(5)])/16
def fg(x,c):
    G=(x[:96]+1j*x[96:]).reshape(2,16,3); X=G[0]@G[1].conj().T; n=np.sum(abs(X)**2); v=Wc@X.ravel(); q=np.sum(c[wt]*abs(v)**2)/16
    g=((c[wt]*v)@W).reshape(16,16)/16; g=2*(g-q/n*X)/n
    a=g@G[1]; b=g.conj().T@G[0]; o=np.stack([a,b]); return -q/n,-np.concatenate([o.real.ravel(),o.imag.ravel()])
def orc(c,warm,n=3):
    b=(-9,None,None)
    for x0 in warm+[rng.normal(size=192) for _ in range(n)]:
        r=minimize(fg,x0,args=(c,),jac=True,method='L-BFGS-B',options=dict(maxiter=500,ftol=1e-16,gtol=1e-11))
        if -r.fun>b[0]:
            G=(r.x[:96]+1j*r.x[96:]).reshape(2,16,3);X=G[0]@G[1].conj().T;X/=np.linalg.norm(X);b=(-r.fun,pj(X),r.x)
    return b
t=lambda F:np.array([comb(4,j)*F**(4-j)*(1-F)**j for j in range(5)])
FB=3**.25/2; V=[pj(np.diag([1.,1,1]+[0]*13)),pj(np.eye(16)[:,:1]@np.eye(16)[5:6]),pj(np.eye(16)[:,:1]@np.eye(16)[15:16])];Xs=[None]*3
for _ in range(6):
    b=orc(rng.normal(size=5),[],1);V.append(b[1]);Xs.append(b[2])
# linearise around F0: maximise distance along the target tangent inside the hull
F0=FB
import time;t0=time.time();it=0
while time.time()-t0<50:
    it+=1; dt=(t(F0+1e-6)-t(F0-1e-6))/2e-6; Vm=np.array(V).T; m=len(V)
    r=linprog(np.append(np.zeros(m),-1),A_eq=np.vstack([np.hstack([Vm,-dt[:,None]]),np.append(np.ones(m),0)]),b_eq=np.append(t(F0),1),bounds=[(0,None)]*m+[(None,None)],method='highs-ds',options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
    if r.status: b=orc(rng.normal(size=5),[],1);V.append(b[1]);Xs.append(b[2]);continue
    y=-r.eqlin.marginals[:5]; c=-y if False else y; 
    c=c/np.linalg.norm(c); best=None
    for sgn in(1,-1):
        cc=sgn*c
        if cc@dt>0: act=cc
    w=r.x[:m]; warm=[Xs[i] for i in np.argsort(-w)[:3] if Xs[i] is not None]
    b=orc(act,warm,2); gap=b[0]-(Vm@w)@act; F=F0+r.x[-1]; up=F0+(b[0]-act@t(F0))/(act@dt)
    if it%8==0 or gap<1e-10: print(it,'F inner %.10f'%F,'local outer %.10f'%up,'Bell-F %.3e'%(FB-F),flush=True)
    V.append(b[1]);Xs.append(b[2])
    if gap<1e-11: break
print('final F %.11f Bell-F %.4e'%(F,FB-F)); 
np.savez('runs/fstar2_%s.npz'%sys.argv[1],V=np.array(V),w=w,act=act,F=F,b=b[0],X=np.array([x if x is not None else np.zeros(192) for x in Xs]))
for i in np.argsort(-w)[:4]:
    if w[i]>1e-9 and Xs[i] is not None:
        G=(Xs[i][:96]+1j*Xs[i][96:]).reshape(2,16,3);sv=np.linalg.svd(G[0]@G[1].conj().T)[1][:3]; print('w %.6f sv'%w[i],np.round(sv/np.linalg.norm(sv),5),'48p',np.round(48*V[i],4))
