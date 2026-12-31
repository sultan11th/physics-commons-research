"""Independent test of the final statement (Theorem B) for O(3) on 2 x 14 strips, with transfer matrices on a product grid.
It shares no code with verify.py. It is a numerical illustration and no part of the proof. Usage: python3 -I strip_independent.py SEED"""
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]))
def grid(nt,nph):
    x,w=np.polynomial.legendre.leggauss(nt); ph=2*np.pi*(np.arange(nph)+.5)/nph
    X=np.repeat(x,nph); P=np.tile(ph,nt); W=np.repeat(w,nph)/(2*nph); r=np.sqrt(1-X*X)
    return np.c_[r*np.cos(P),r*np.sin(P),X],W
S,W=grid(7,12); n=len(W); D=S@S.T
def u():
    v=rng.normal(size=3); return v/np.linalg.norm(v)
def strip(be,L,z):   # 2 x L; z: dict of outside spins; returns weights per column, columns joint state (a,b)
    f=[]
    for c in range(L):
        h=be*(z['t',c]); g=be*(z['b',c]); A=S@h; B=S@g
        if c==0: A=A+be*S@z['l',0]; B=B+be*S@z['l',1]
        if c==L-1: A=A+be*S@z['r',0]; B=B+be*S@z['r',1]
        f.append(np.exp(A[:,None]+B[None,:]+be*D)*W[:,None]*W[None,:])
    return f
def margs(be,L,z,pert=0):
    f=strip(be,L,z); K=np.exp(be*D)
    step=lambda v:K@v@K.T
    lft=[np.ones((n,n),complex if pert else float)]
    for c in range(L-1):
        v=step(lft[-1]*f[c]); lft.append(v/abs(v).max())
    rgt=[np.ones((n,n))]
    for c in range(L-1,0,-1):
        v=step(rgt[-1]*f[c]); rgt.append(v/abs(v).max())
    rgt=rgt[::-1]; out=[]
    for c in range(L):
        m=lft[c]*f[c]*rgt[c]; out.append(m/m.sum())
    return out
def out(L):
    z={}
    for c in range(L): z['t',c]=u(); z['b',c]=u()
    for i in (0,1): z['l',i]=u(); z['r',i]=u()
    return z
for be in (.7,1.5,2.5):
    L=14; worst=np.zeros(L)
    for _ in range(3):
        z=out(L); z2=dict(z); z2['t',0]=-z['t',0]     # one spin at the top left corner changed
        a=margs(be,L,z); b=margs(be,L,z2); worst=np.maximum(worst,[abs(p-q).sum()/2 for p,q in zip(a,b)])
    print(f"beta {be}: TV of column law, one outside spin changed:",' '.join('%.1e'%x for x in worst[::2]))
