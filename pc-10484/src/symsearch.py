# search inside joint eigenspaces of random finite-order symmetries (local monomial or Fourier matrices composed with a permutation of the parties)
import numpy as np, sys, time, itertools, importlib.util
seed=int(sys.argv[1]); tl=float(sys.argv[2]); argv=sys.argv; sys.argv=['x',str(seed),'0','.']
sp=importlib.util.spec_from_file_location('s',argv[3]); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
from scipy.optimize import minimize
rng=np.random.default_rng(1000+seed); w=np.exp(2j*np.pi/3); I=np.eye(3); X=np.roll(I,1,0); Z=np.diag([1,w,w*w]); Fm=np.array([[w**(i*j) for j in range(3)] for i in range(3)])/3**.5
L=[I,I,X,Z,X@Z,X@X,Z@Z,np.diag([1,-1,1]),np.diag([1,-1,-1]),np.diag([1,1j,-1j]),np.diag([1,1,w]),np.eye(3)[[1,0,2]],Fm,np.diag([1,np.exp(2j*np.pi/5),np.exp(-2j*np.pi/5)]),np.diag(np.exp(2j*np.pi*np.array([1,2,4])/7))]
P=list(itertools.permutations(range(4))); t0=time.time(); best=9
def elem():
    U=[L[i] for i in rng.integers(len(L),size=4)]
    if rng.random()<.5: U=[U[0]]*4
    K=np.kron(np.kron(U[0],U[1]),np.kron(U[2],U[3])); s=P[rng.integers(24)]
    Q=np.eye(81).reshape((3,)*4+(81,)).transpose(s+(4,)).reshape(81,81); return K@Q,(s,)
while time.time()-t0<tl:
    B=np.eye(81,dtype=complex)
    for _ in range(rng.integers(1,4)):
        g,_=elem(); ev,V=np.linalg.eig(g); lam=ev[rng.integers(81)]
        M=(g-lam*np.eye(81))@B; u,s,vh=np.linalg.svd(M); k=int((s>1e-9).sum())
        if B.shape[1]-k<2: continue
        B=B@vh[k:].conj().T
    n=B.shape[1]
    if n>45: continue
    x=rng.normal(size=2*n); x/=np.linalg.norm(x); pool=[]; V=m.rnd(300); hist=[]; cur=9
    for k in range(160):
        T=B@(x[:n]+1j*x[n:]); V,r=m.als(T,V,6 if k else 25); q=r.max(); hist.append(q)
        if q<cur: cur=q; xb=T.copy()
        if time.time()-t0>tl or (k==30 and cur>.13) or (k>70 and min(hist[-30:])>min(hist[:-30])-1e-5): break
        keep=r>q-.03; pool.append(m.kr(m.kr(V[0],V[1]),m.kr(V[2],V[3]))[keep]@B); pool=pool[-10:]
        A=np.vstack(pool)
        def fg(y):
            nn=np.sqrt(y@y); u=y/nn; o=A@(u[:n]+1j*u[n:]); f=abs(o)**2; mm=f.max(); ww=np.exp(b*(f-mm)); s=ww.sum(); ww/=s
            g=2*((ww*o)@A.conj()); g=np.r_[g.real,g.imag]; return mm+np.log(s)/b,(g-(g@u)*u)/nn
        b=min(200*1.05**k,20000); y=minimize(fg,x,jac=True,method='L-BFGS-B',options=dict(maxiter=12)).x; y/=np.linalg.norm(y)
        x=.5*x+.5*y; x/=np.linalg.norm(x); V=[np.vstack([v[:220],z]) for v,z in zip(V,m.rnd(80))]
    _,r=m.als(xb,m.rnd(1500),60); val=float(r.max()); print(seed,n,'%.6f'%val,flush=True)
    if val<best: best=val; np.save(argv[4]+f'/y{seed}.npy',xb)
