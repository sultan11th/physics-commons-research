import numpy as np, sys, time
from scipy.linalg import expm
from scipy.optimize import brentq, minimize_scalar
PAIRS=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def comp2(A):
    """second additive compound of batch of 4x4"""
    M=np.zeros(A.shape[:-2]+(6,6),complex)
    for r,(i,j) in enumerate(PAIRS):
        for c,(k,l) in enumerate(PAIRS):
            v=0
            if j==l: v=v+A[...,i,k]
            if i==k: v=v+A[...,j,l]
            if j==k: v=v-A[...,i,l]
            if i==l: v=v-A[...,j,k]
            M[...,r,c]=v
    return M
def step(q,chi,kap,length):
    A=np.zeros(q.shape+(4,4),complex)
    A[...,0,1]=A[...,1,2]=A[...,2,3]=kap
    A[...,3,0]=-q/kap**3; A[...,3,2]=-chi/kap
    d=np.sqrt(chi*chi/4-q+0j); r1=np.sqrt(-chi/2+d); r2=np.sqrt(-chi/2-d)
    sh=np.abs(r1.real)+np.abs(r2.real)
    M=comp2(A)-sh[...,None,None]*np.eye(6)
    return expm(M*np.asarray(length)[...,None,None]) if np.ndim(length) else expm(M*length)
def scale(v,r):
    # Pluecker vector in the variables (u, u'/k, u''/k^2, u'''/k^3), changed to k/r
    w=np.array([1,2,3,3,4,5]); return v*((r[...,None]**w)/(r**5)[...,None])[...,None]
def F(z,chi,s,h,gam):
    # each piece uses its own wave number scale, so that every step matrix is well scaled
    z=np.atleast_1d(np.asarray(z,complex)); q0=z*z; q1=q0+z*gam/(2*h)
    k0=np.maximum(1.0,np.abs(q0)**.25); k1=np.maximum(1.0,np.abs(q1)**.25)
    v=np.zeros(z.shape+(6,1),complex); v[...,5,0]=1
    v=scale(step(q0,chi,k0,1-s-h)@v,k0/k1)
    v=scale(step(q1,chi,k1,2*h)@v,k1/k0)
    v=step(q0,chi,k0,s-h)@v
    return v[...,5,0]
def winding(f,ts,maxd=0.4,maxn=60000):
    # total phase change; the grid is refined until all steps are small AND stay small after one full doubling
    v=f(ts); final=False
    while True:
        d=np.abs(np.angle(v[1:]/v[:-1])); bad=np.where(d>maxd)[0]
        if len(bad)==0:
            if final: break
            final=True; bad=np.arange(len(ts)-1); old=np.angle(v[1:]/v[:-1]).sum()
        if len(ts)>maxn: raise RuntimeError('too fine')
        m=(ts[bad]+ts[bad+1])/2
        w=f(m); ts=np.insert(ts,bad+1,m); v=np.insert(v,bad+1,w)
    tot=np.angle(v[1:]/v[:-1]).sum()
    if abs(tot-old)>1e-3: raise RuntimeError('aliasing')
    return tot, np.abs(v).min()
def paths(J,gam,h):
    th=np.pi*(np.arange(1,J+2)-.5); R=(th[J-1]**2+th[J]**2)/2
    n=int(6*2*h*(R*gam/(2*h)+R*R)**.25)      # phase carried by the patch is at most about n/6
    arc=np.linspace(0,np.pi/2,200+n); ax=np.linspace(0,1,40*J)
    ax=np.union1d(ax,1-np.linspace(0,1,60*int(np.sqrt(J))+n)**2)   # second part is uniform in omega^(1/4)
    return R,arc,ax
def count(chi,s,h,gam,J):
    R,arc,ax=paths(J,gam,h)
    a,_=winding(lambda t:F(R*np.exp(1j*t),chi,s,h,gam),arc)
    b,_=winding(lambda t:F(1j*(np.sqrt(R)*(1-t))**2,chi,s,h,gam),ax)
    return 2*(a+b)/(2*np.pi),R
if __name__=='__main__':
    t=time.time()
    print('control',count(1.,.132934,.0004,1.,6),time.time()-t)
    print('control2',count(1.,.07356661,.000063,1.,8),time.time()-t)
    rng=np.random.default_rng(1)
    for lam in (.35,1.,5.):
        for eps in (.1,.05):
            for g in 10.**np.arange(-2,11,2):
                s=eps*rng.uniform(.5,1); chi=rng.uniform(0,1)
                c,R=count(1.,s,lam*eps**3,g,12); c2,_=count(chi,s,lam*eps**3,g,12)
                print(lam,eps,'%.0e'%g,'%.4f %.4f'%(c,c2),'R=%.0f'%R,'%.0fs'%(time.time()-t),flush=True)
