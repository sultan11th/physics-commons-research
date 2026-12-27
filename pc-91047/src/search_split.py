# Local search for good symmetric two-block splits at finite n (best found in a search, not optimal).
# usage: search_split.py n seconds seed
import sys, time, math, random
import numpy as np
H=0.05; J=20
def signs_ok(S,n,kap):
    """S: sorted depths 0..n-1 (symmetric). True if sec(aD)Q_S shows len(S) sign changes, a=pi/(2 kap)."""
    m=len(S); R=n+20
    x=np.arange(-R*J,(n-1+R)*J+1)*H           # depth grid
    q,s=cache_logQ(tuple(S),n,x)
    # f(depth y)=int Q(y-u) sech(kap u) du : a convolution, sampled at levels and midpoints
    pts=[S[0]]+[(S[i]+S[i+1])/2 for i in range(m-1)]+[S[-1]]
    pts2=S[:]                                  # signs at levels are alternatives for the same slot
    half=m//2+1
    def val(y):
        c=int(round((y+R)/H)); lo=max(0,c-R*J); hi=min(len(x),c+R*J+1)
        u=np.abs(x[lo:hi]-y)
        e=q[lo:hi]-kap*u-np.log1p(np.exp(-2*kap*u))
        M=e.max(); return float(np.dot(s[lo:hi],np.exp(e-M)))
    for k in range(1,half+1):
        if k>m-1: break
        ok=False
        for y in ([S[k-1]+.25*j*(S[k]-S[k-1]) for j in (2,3,1)]+[S[k]]):
            y=round(y/H)*H
            if (-1)**k*val(y)>0: ok=True;break
        if not ok: return False
    return val(S[0])>0
_c={}
def cache_logQ(S,n,x):
    if S not in _c:
        if len(_c)>4:_c.clear()
        d=x[:,None]*(-1.0)+np.array(S)[None,:]  # sign convention: z-d = s-depth
        a=np.abs(d); z=(a<1e-9).any(1); a[a<1e-9]=1
        q=np.log(a).sum(1); s=np.where((d<0).sum(1)%2==0,1.0,-1.0); s[z]=0
        _c[S]=(q,s)
    return _c[S]
def kmin(S,n,hi,lo,tol=1e-4):
    if not signs_ok(S,n,hi): return None
    while hi-lo>tol:
        mid=(hi+lo)/2
        if signs_ok(S,n,mid): hi=mid
        else: lo=mid
    return hi
def sets(T,n):
    half=(n+1)//2; A2=set(T)|{n-1-t for t in T}
    return sorted(set(range(n))-A2),sorted(A2)
def cost(T,n,best):
    A,B=sets(T,n); up=(math.log(n)+best)/2+1.5
    r=[]
    for S in (B,A):
        k=kmin(S,n,up,0.8)
        if k is None: return 9.0
        r.append(k)
    return 2*max(r)-math.log(n)
if __name__=="__main__":
    n,sec,seed=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]); rnd=random.Random(seed)
    half=(n+1)//2; t0=time.time()
    alt=[t for t in range(1,half,2)]
    c0=cost(alt,n,1.0)
    T=set(alt); c=c0
    if seed%2: # sparse start
        T={1}|set(range(rnd.choice([4,5,6]),half,2))
        c=cost(sorted(T),n,1.5)
    best,bT=c,sorted(T); temp=0.05
    while time.time()-t0<sec:
        U=set(T); fr=1-(time.time()-t0)/sec
        for _ in range(rnd.choice([1,1,2,2,3])):
            i=min(half-1,int(rnd.expovariate(1/ (half/5.)))); 
            if rnd.random()<.5: U^={i}
            else:
                j=min(half-1,max(0,i+rnd.choice([-1,1,2,-2])))
                if (i in U)!=(j in U): U^={i,j}
        if not U or U==T: continue
        d=cost(sorted(U),n,best+.3)
        if d<c or rnd.random()<math.exp(-(d-c)/(temp*fr+1e-4)): T,c=U,d
        if c<best-1e-6: best,bT=c,sorted(T)
    print(n,seed,"alt %.5f"%c0,"best %.5f"%best,bT,flush=True)
