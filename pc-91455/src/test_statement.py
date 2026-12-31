"""random test of the final statement with the independent code only. usage from inside out/: python3 -I src/test_statement.py SEED PAIRS"""
import sys; sys.path.insert(0,'src')
import numpy as np, reference as ind
from scipy.interpolate import CubicSpline
rng=np.random.default_rng(int(sys.argv[1]));N=1440
def delta(e,b,NT):
    x,w=np.polynomial.legendre.leggauss(NT);y=(x+1)/2;th=np.pi/2*(1-(1-y)**1.5) if b/max(e,1)>5 else np.pi/2*y;w=w/2*(np.pi/2*1.5*(1-y)**.5 if b/max(e,1)>5 else np.pi/2);s=np.sin(th)
    T=ind.ref_T(e/s**.75,N)*s**.25;R=T.max();B=T-R if b==0 else np.exp(b/R-b/T)*(-np.expm1(-b/R))/(-np.expm1(-b/T))
    I=B@(w*s*s);h=2*np.pi/N;v=np.arange(-360,361)*h;W=np.ones(721);W[1:-1:2]=4;W[2:-1:2]=2;W*=h/3*np.cos(v)
    F=I[(np.arange(N)[:,None]+np.arange(-360,361))%N]@W;F=F/np.abs(F).max();sp=CubicSpline(np.arange(N+1)*h,np.append(F,F[0]),bc_type='periodic');r=sp.derivative().roots(extrapolate=False);r=r[(r>=0)&(r<2*np.pi)];Y=sp(r)
    d=abs(r[Y.argmax()]-r[Y.argmin()]);d=min(d,2*np.pi-d);return 180-np.degrees(d)
S=0;bad=0;m=0
for _ in range(int(sys.argv[2])):
    if rng.uniform()<.6: e=float(np.exp(rng.uniform(np.log(.02),np.log(400))));b=float(max(e,.3)*np.exp(rng.uniform(-3,5)))
    else: e=float(rng.uniform(.44,1.5));b=float(rng.uniform(0.02,1.6))
    d0=delta(e,0,50);d=delta(e,b,90);inS=.44<=e<=1.5 and b<=1.4;z=(d>=d0) if inS else (d>23.0);bad+=z
    if z:print('BAD',e,b,d,d0)
    m=max(m,d);S=max(S,d0)
print('seed',sys.argv[1],'bad',bad,'max b>0',round(m,4),'max b=0',round(S,4),'delta(3/4,0)',round(delta(.75,0,80),4))
