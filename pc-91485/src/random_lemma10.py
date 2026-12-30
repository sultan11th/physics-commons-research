# independent numeric attack: Lemma 10(b),(c) on random functions, Lemma 8-type growth, mirror identity; plain quadrature, no shared code
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(5)
bad=0;w=9
for t in range(300):
    a=rng.normal(size=6);ph=rng.uniform(0,6.28,6);k=rng.uniform(.3,3,6)
    g0=lambda x:(a*np.cos(k*x+ph)).sum()
    g=lambda x:g0(x)**2 if t%2 else max(g0(x),0)**3
    y=rng.uniform(-3,3);h=10**rng.uniform(-3,-.5);r=1.0
    if t%3==0:                       # cut at a zero of g
        xs=np.linspace(-3,3,4001);v=[g0(x) for x in xs];i=np.where(np.diff(np.sign(v)))[0]
        if len(i):y=xs[i[0]]
    xs=np.linspace(y-r-h,y+r+h,4001);v=np.array([g(x) for x in xs]);K0=v.max();K2=np.abs(np.gradient(np.gradient(v,xs),xs))[3:-3].max()
    K=(K2+2*K0/r**2)*1.001
    pm=quad(g,y-h,y,epsabs=1e-15)[0];pp=quad(g,y,y+h,epsabs=1e-15)[0]
    m=2*np.sqrt(max(pm*pp,0))-(2*h*g(y)-K*h**3)
    w=min(w,m/(K*h**3+1e-300)); bad+=m<-1e-13
print("10b bad",bad,"min margin/Kh^3",w)
bad=0;w=9
for t in range(2000):
    b,c=rng.uniform(-3,3,2);A=lambda x:b*np.sin(x+c)
    z=10**rng.uniform(-5,-2.7);h=z*10**rng.uniform(-1.5,3)
    if h>2e-3: h=2e-3
    g=lambda x:x**6*np.exp(A(x))
    lo=max(z-h,0);x,W=np.polynomial.legendre.leggauss(10)
    I=lambda p,q:(q-p)/2*(W*g((p+q)/2+(q-p)/2*x)).sum()
    q=np.sqrt(I(lo,z)*I(z,z+h))/(h*g(z));D=max(z,h)
    m=(q-1)/(h*h/D/D)*6; w=min(w,m); bad+=m<1
print("10c bad",bad,"min (ratio-1)*6D^2/h^2",w)
