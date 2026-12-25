# global search: minimise the largest squared product overlap over unit tensors in (C^3)^{x4} (cutting pool + soft maximum)
import numpy as np, sys, time
from scipy.optimize import minimize
seed=int(sys.argv[1]); tl=float(sys.argv[2]); rng=np.random.default_rng(seed); d=3; t0=time.time()
def rnd(N): 
    V=[rng.normal(size=(N,d))+1j*rng.normal(size=(N,d)) for _ in range(4)]; return [v/np.linalg.norm(v,axis=1,keepdims=True) for v in V]
def kr(a,b): return (a[:,:,None]*b[:,None,:]).reshape(len(a),-1)
def als(T,V,it):
    M=T.reshape(9,9); Mt=M.T
    for _ in range(it):
        for (i,j,k,l,A) in ((0,1,2,3,Mt),(2,3,0,1,M)):
            Z=(kr(V[k],V[l])@A).reshape(-1,3,3)
            for _ in range(2):
                x=np.einsum('nij,nj->ni',Z,V[j]).conj(); V[i]=x/np.linalg.norm(x,axis=1,keepdims=True)
                x=np.einsum('nij,ni->nj',Z,V[i]).conj(); r=np.linalg.norm(x,axis=1); V[j]=x/r[:,None]
    return V,r**2
def fg(x,A,b):
    n=np.sqrt(x@x); u=x/n; T=u[:81]+1j*u[81:]; o=A@T; f=np.abs(o)**2; m=f.max(); w=np.exp(b*(f-m)); s=w.sum(); w/=s
    g=2*((w*o)@A.conj()); g=np.r_[g.real,g.imag]; g=(g-(g@u)*u)/n
    return m+np.log(s)/b,g
best=9; res=[]
while time.time()-t0<tl:
    x=rng.normal(size=162); x/=np.linalg.norm(x); pool=[]; V=rnd(400); cur=9; hist=[]
    for k in range(400):
        T=x[:81]+1j*x[81:]; V,r=als(T,V,6 if k else 30); m=r.max()
        if m<cur: cur=m; xb=x.copy()
        hist.append(m)
        if time.time()-t0>tl or (k>120 and min(hist[-60:])>min(hist[:-60])-2e-6): break
        keep=r>m-0.03; pool.append(kr(kr(V[0],V[1]),kr(V[2],V[3]))[keep]); pool=pool[-12:]
        b=min(200*1.03**k,20000); y=minimize(fg,x,args=(np.vstack(pool),b),jac=True,method='L-BFGS-B',options=dict(maxiter=12)).x; y/=np.linalg.norm(y)
        st=0.5 if k<150 else 0.25; x=(1-st)*x+st*y; x/=np.linalg.norm(x)
        V=[np.vstack([v[:300],w]) for v,w in zip(V,rnd(100))]
    T=xb[:81]+1j*xb[81:]; _,r=als(T,rnd(1500),80); res.append(float(r.max()))
    print(seed,k,'%.6f'%r.max(),'t=%.0f'%(time.time()-t0),flush=True)
    if r.max()<best: best=r.max(); np.save(sys.argv[3]+f'/s{seed}.npy',xb)
