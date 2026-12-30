import numpy as np, sys
from math import comb
from scipy.optimize import least_squares
n=int(sys.argv[1]); T=int(sys.argv[2]); rng=np.random.default_rng(int(sys.argv[3]))
tgt=np.array([comb(n,k)*(-1.)**(n-k) for k in range(n+1)]); sc=np.abs(tgt)
def ch(a,u):
    if len(a)==0:return np.array([1.])
    p0=np.array([1.]);p1=np.array([a[0],1.])
    for j in range(1,len(a)):
        q=np.zeros(j+2); q[1:]+=p1; q[:-1]+=a[j]*p1; q[1:1+len(p0)]-=u[j-1]*p0
        p0,p1=p1,q
    return p1
def f(z):
    a=np.exp(np.clip(z[:n],-30,30));u=np.exp(np.clip(z[n:2*n-1],-30,30));c=z[2*n-1:]
    r=((ch(a,u)-tgt)/sc)[:n]; v=np.zeros(n-1)
    for i in range(n-1): 
        w=np.convolve(ch(a[:i],u[:max(i-1,0)]),ch(a[i+2:],u[i+2:])); v+=c[i]*w/np.abs(w).max()
    return np.concatenate([r,v,[c@c-1]])
hits=[]
for t in range(T):
    s=rng.choice([.5,1,2]); z0=np.concatenate([rng.normal(size=n)*s,rng.normal(size=n-1)*1.5+.5,rng.normal(size=n-1)/np.sqrt(n-1)]); z0[:n]-=z0[:n].mean()
    try: r=least_squares(f,z0,xtol=1e-15,ftol=1e-15,gtol=1e-15,max_nfev=150)
    except Exception: continue
    if np.abs(r.fun).max()<1e-10: hits.append((r.x[n:2*n-1].min(),r.x))
print('n',n,'starts',T,'singular critical chains',len(hits))
if hits:
    print('min log u quantiles',np.round(np.quantile([h[0] for h in hits],[0,.1,.5,.9,1]),2)); b=max(hits,key=lambda h:h[0])[1]; print('best log a',np.round(b[:n],3),'log u',np.round(b[n:2*n-1],3))
