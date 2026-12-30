# B(L) = -(lowest eigenvalue) of the kernel cot((t-s)/2) sin(L(sin t - sin s))/(2 pi) on [-th,th], cos th = c0.
# Gauss-Legendre discretisation in multiple precision, even and odd parts separately. -log B is bracketed by the test
# "is K + sigma positive definite?" (Cholesky). Usage: python3 -I large_L.py c0 L points rounds processes. Needs gmpy2 and mpmath.
import sys,time,gmpy2,numpy as np
from gmpy2 import mpfr,sin,cos,sqrt,const_pi
from multiprocessing import Pool
def setup(L,th,n,bits):
    gmpy2.get_context().precision=bits; pi=const_pi(); X=[];W=[]
    for i in range(n//2):                                     # Gauss nodes x>0, n even
        x=cos(pi*(mpfr(i)+mpfr('0.75'))/(n+mpfr('0.5')))
        for _ in range(12):
            a,b=mpfr(1),x
            for k in range(2,n+1): a,b=b,((2*k-1)*x*b-(k-1)*a)/k
            d=n*(x*b-a)/(x*x-1); dx=b/d; x-=dx
            if abs(dx)<mpfr(2)**(-bits+30): break
        X.append(x); W.append(2/((1-x*x)*d*d))
    return X,W
def matrix(L,th,n,bits,par):
    X,W=setup(L,th,n,bits); pi=const_pi(); T=[th*x for x in X]; S=[sin(t) for t in T]; w=[sqrt(th*v) for v in W]; m=len(T); K=[]
    for i in range(m):
        r=[]
        for j in range(i+1):
            d=(T[i]-T[j])/2; g=(L*cos(T[i])*2 if i==j else cos(d)/sin(d)*sin(L*(S[i]-S[j]))); e=(T[i]+T[j])/2; h=cos(e)/sin(e)*sin(L*(S[i]+S[j]))
            r.append(w[i]*w[j]*(g+par*h)/(2*pi))
        K.append(r)
    return K
def pd(K,sig):
    m=len(K); C=[]
    for i in range(m):
        r=[]
        for j in range(i):
            c=C[j]; r.append((K[i][j]-sum(map(gmpy2.mul,r,c[:j]),mpfr(0)))*c[j])
        v=K[i][i]+sig-sum((q*q for q in r),mpfr(0))
        if v<=0: return False
        r.append(1/sqrt(v)); C.append(r)
    return True
G={}
def init(L,c,n,bits): 
    gmpy2.get_context().precision=bits; G['a']=(L,gmpy2.acos(mpfr(c)),n,bits)
def job(x):
    par,e=x
    if par not in G: G[par]=matrix(*G['a'],par)
    return par,e,pd(G[par],gmpy2.exp(-mpfr(e)))
def lam(c0):
    from mpmath import mp,quad,acos,cos as C,mpf
    mp.dps=25; a=acos(mpf(c0)); b=acos(mpf(c0)/3); return mp.re(2*quad(lambda y:2*y*(C(a+y*y)-mpf(c0)/3)**1.5/mp.sqrt((mpf(c0)-C(a+y*y))),[0,mp.sqrt(b-a)]))
def B(L,c,n,bits,lo,hi,P,pts,rounds):
    for step in range(rounds):
        g=np.linspace(lo,hi,pts); R=P.map(job,[(p,float(e)) for p in (1,-1) for e in g],chunksize=1); ok=[e for e in g if all(r[2] for r in R if r[1]==float(e))]
        if not ok: return None
        e=max(ok); d=g[1]-g[0]; lo,hi=e,e+d
    return round(float(lo+hi)/2,4),round(float(hi-lo)/2,4)
if __name__=='__main__':
    c=sys.argv[1]; L,pts,rounds,procs=map(int,sys.argv[2:6]); t0=time.time(); l=float(lam(c)); s=(1-float(c)**2)**.5
    n=int(1.15*L*s+60+.16*L)//2*2; bits=int(2*(l*L+20)*1.4427)+220
    with Pool(procs,init,(L,c,n,bits)) as P: v,e=B(L,c,n,bits,l*L*.95,l*L+18+.03*L,P,pts,rounds)
    print(f"c0={c} L={L} -log B = {v} +- {e}  minus Lambda L = {v-l*L:.3f}  (nodes {n}, bits {bits}, {time.time()-t0:.0f} s)",flush=True)
