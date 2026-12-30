# positive critical n-chains with prefix product P_{2i}=1: LM in log variables from random starts
import numpy as np, sys
from math import comb
from scipy.optimize import least_squares
n=int(sys.argv[1]); i=int(sys.argv[2]); T=int(sys.argv[3]); rng=np.random.default_rng(int(sys.argv[4]))
tgt=np.array([comb(n,k)*(-1.)**(n-k) for k in range(n+1)]); sc=np.abs(tgt)
def poly(a,u):
    p0=np.array([1.]);p1=np.array([a[0],1.])
    for j in range(1,n):
        q=np.zeros(j+2); q[1:]+=p1; q[:-1]+=a[j]*p1; q[1:1+len(p0)]-=u[j-1]*p0
        p0,p1=p1,q
    return p1
def f(z):
    z=np.clip(z,-40,40); a=np.exp(z[:n]);u=np.exp(z[n:]); r=((poly(a,u)-tgt)/sc)[:n]
    return np.append(r,z[:2*i].sum())
hits=[]
for t in range(T):
    s=rng.choice([.5,1,2]); z0=np.append(rng.normal(size=n)*s,rng.normal(size=n-1)*1.5+.5); z0[:n]-=z0[:n].mean()
    try: r=least_squares(f,z0,method='trf',xtol=1e-15,ftol=1e-15,gtol=1e-15,max_nfev=200)
    except Exception: continue
    if np.abs(r.fun).max()<1e-10: hits.append((r.x[n:].min(),r.x))
print('n',n,'i',i,'starts',T,'solutions',len(hits)); 
if hits:
    m=np.array([h[0] for h in hits]); print('min log u quantiles',np.round(np.quantile(m,[0,.1,.25,.5,.75,.9,1]),2))
    b=max(hits,key=lambda h:h[0])[1]; print('best log a',np.round(b[:n],3),'log u',np.round(b[n:],3))
