# Independent numerical test, N=2: look for G with the same unordered fixed-point spectra as F (Gauss-Newton with re-matching).
# Every solution found is compared with F up to conjugation through its fixed points.
import sys, itertools, numpy as np, time
from scipy.optimize import linear_sum_assignment
d,seed,tmax=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); m=3; r=d-1; s=d*d+d+1
rng=np.random.default_rng(seed); E=np.array([e for e in itertools.product(range(d+1),repeat=3) if sum(e)==d]); h=len(E); I=np.eye(3)
mon=lambda x,EE=E: np.prod(x[None,:]**EE,axis=1)
def dm(x,EE=E):
    J=np.zeros((len(EE),3),complex)
    for j in range(3):
        e=EE.copy(); c=e[:,j].copy(); e[:,j]=np.maximum(c-1,0); J[:,j]=c*mon(x,e)
    return J
def d2(x):
    H=np.zeros((h,3,3),complex)
    for j in range(3):
        e=E.copy(); c=e[:,j].copy(); e[:,j]=np.maximum(c-1,0); H[:,j,:]=c[:,None]*dm(x,e)
    return H
def newton(F,x):
    for _ in range(12):
        st=np.linalg.solve(F@dm(x)-I,F@mon(x)-x); x=x-st
        if np.abs(st).max()<1e-12*np.abs(x).max(): return x
    return None
def track(F0,F1,X,g=None):
    """all fixed lifts along a path from F0 to F1, None on failure"""
    g=rng.normal()+1j*rng.normal() if g is None else g; out=[]
    path=lambda t:(1-t)*F0+t*F1+g*t*(1-t)*(F1-F0)*0.5
    for x in X:
        t=0.;dt=.1
        while t<1:
            t2=min(1,t+dt); c=path(t2)
            try: y=newton(c,x)
            except np.linalg.LinAlgError: y=None
            if y is not None and np.abs(y-x).max()<0.15*np.abs(x).max(): x=y;t=t2;dt=min(2*dt,.25)
            else:
                dt/=2
                if dt<1e-5: return None
        out.append(x)
    X=np.array(out); U=X/np.linalg.norm(X,axis=1)[:,None]; G=np.abs(U.conj()@U.T)-2*np.eye(len(X)); return X if G.max()<1-1e-7 else None
def data(F,X,jac=False):
    v=[];J=[]
    for x in X:
        M=F@dm(x); N=np.linalg.inv(M-I); tr=np.trace(M)-d; de=np.linalg.det(M)/d; v.append((tr,de))
        if jac:
            H=np.einsum('ik,kab->iab',F,d2(x)); mv=mon(x); D=dm(x); Mi=np.linalg.inv(M); ro=[]
            for Q,c in ((I,1),(Mi,de)):
                a=np.einsum('ai,ka->ik',Q,D); q=np.einsum('ai,iab->b',Q,H); ro.append((c*(a-np.outer(q@N,mv))).ravel())
            J.append(ro)
    return (np.array(v),np.array(J)) if jac else np.array(v)
P=np.zeros((3,h),complex)
for i in range(3): P[i,[k for k in range(h) if E[k,i]==d][0]]=1
mu=[np.exp(2j*np.pi*k/r) for k in range(r)]; X0=[]
for S in itertools.product(range(r+1),repeat=3):
    nz=[z for z in S if z]
    if nz and nz[0]==1: X0.append(np.array([0 if z==0 else mu[z-1] for z in S],complex))
def rand():
    while True:
        F=P+0.5*(rng.normal(size=(3,h))+1j*rng.normal(size=(3,h))); X=track(P,F,X0)
        if X is not None: return F,X
F,XF=rand(); vF=data(F,XF); t0=time.time(); stat=dict(starts=0,solved=0,same=0,other=0)
def same(G,X,perm):
    Y=X[np.argsort(perm)] if False else X
    A=[]
    for y,x in zip(Y,XF[perm]):
        for a,b in ((0,1),(0,2),(1,2)):
            row=np.zeros((3,3),complex); row[a]+=x*y[b]; row[b]-=x*y[a]; A.append(row.ravel())
    sv=np.linalg.svd(np.array(A),compute_uv=False); return sv[-1]/sv[0]
while time.time()-t0<tmax:
    stat['starts']+=1; sz=rng.choice([0.05,0.15,0.4,1.0]); R=0.5*(rng.normal(size=(3,h))+1j*rng.normal(size=(3,h)))
    G=F+sz*R; X=track(F,G,XF)
    if X is None: continue
    best=1e9
    for it in range(60):
        v,J=data(G,X,True); C=np.abs(v[:,None,:]-vF[None,:,:]).sum(2); _,pm=linear_sum_assignment(C); res=(v-vF[pm]); n=np.abs(res).max()
        if n<1e-9: break
        if time.time()-t0>tmax: break
        st=np.linalg.lstsq(J.reshape(2*s,3*h),res.ravel(),rcond=1e-9)[0].reshape(3,h); lam=1.
        while lam>1e-3:
            G2=G-lam*st; X2=track(G,G2,X,0.) if np.abs(lam*st).max()<3 else None
            if X2 is not None:
                v2=data(G2,X2); C2=np.abs(v2[:,None,:]-vF[None,:,:]).sum(2); a,b=linear_sum_assignment(C2)
                if (np.abs(v2-vF[b])**2).sum()<(np.abs(res)**2).sum(): break
            lam/=2
        else: break
        G,X=G2,X2
    if n<1e-9:
        stat['solved']+=1; e=same(G,X,pm); stat['same' if e<1e-6 else 'other']+=1
print('N=2 d',d,'seed',seed,stat)
