# adversarial local search. Usage: python3 -I adversarial.py DIR_OF_VERIFY (12 processes)
import sys, numpy as np
sys.path.insert(0,sys.argv[1]); import verify as V
from scipy.optimize import minimize
from concurrent.futures import ProcessPoolExecutor
def Iw(de,H,h):
    gx,gw=np.polynomial.legendre.leggauss(16); q=V.Raw(np,de,2.0); p=0j;T=0;m1=0j;m2=0;mc=0
    for i in range(len(H)):
        v=np.exp(1j*H[i]);l=h[i];z=p+v*l*(gx+1)/2;W=gw*l/2;m1+=(W*z).sum();m2+=(W*abs(z)**2).sum();mc+=l*v.real;T+=l;p+=l*v
        if i+1<len(H):
            g=1 if H[i+1]>H[i] else -1;l=abs(H[i+1]-H[i]);ph=H[i]+g*l*(gx+1)/2;W=gw*l/2
            z=p-1j*g*(np.exp(1j*ph)-v);m1+=(W*z).sum();m2+=(W*abs(z)**2).sum();mc+=(W*np.cos(ph)).sum();T+=l;p+=-1j*g*(np.exp(1j*H[i+1])-v)
    return m2-abs(m1)**2/max(T,1e-9)-q.M*T+q.lam*mc
def job(seed):
    rng=np.random.default_rng(seed); de=[1e-4,.01,.05,.2,.4,.6][seed%6]; a=np.pi-de; k=int(rng.integers(2,6)); 
    def f(x):
        H=np.r_[0,a*np.sin(x[:k])**2,0]; h=np.r_[0,x[k:]**2,0]; return Iw(de,H,h)
    o=minimize(f,rng.normal(size=2*k)*.9,method='L-BFGS-B',options=dict(maxiter=150)); I=o.fun
    # pointwise conditions, local search of the active-condition minimum
    w=9e9
    for _ in range(12):
        th1=rng.uniform(.3,a); q=V.Raw(np,de,th1)
        def g(z):
            th=th1*np.sin(z[0])**2; x,y=z[1],z[2]; A=q.A(*q.e(x,y,th)); L=q.L2(x,y,th)+q.G(y,th) if th1>=1.8 else np.inf
            return q.K1(x,y,th) if A<=L else q.Smg(x,y,th)
        w=min(w,minimize(g,rng.normal(size=3)*1.5,method='Nelder-Mead',options=dict(maxiter=250)).fun)
    return de,I,w
if __name__=="__main__":
    with ProcessPoolExecutor(12) as ex: R=list(ex.map(job,range(1440),chunksize=10))
    for de in sorted({r[0] for r in R}): S=[r for r in R if r[0]==de]; print('delta',de,'min I %.2e'%min(r[1] for r in S),'min active condition %.2e'%min(r[2] for r in S))
