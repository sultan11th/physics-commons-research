# heteroclinic limit and radial homogeneity ingredients, explicit d=3 family, and ray lemma demo for d=4
import mpmath as mp, cmath, math
mp.mp.dps=40
K=mp.mpf(25)/6
Y0=mp.mpc(3,mp.mpf(1)/1000); lam0=(Y0-mp.mpf(1)/1000)/Y0**2-mp.mpf(1)/3
print("lam0",mp.nstr(lam0,8),"|lam0|",mp.nstr(abs(lam0),6))
e=lam0+mp.mpf(1)/3
A=lambda z:1+(1+4*z)/1000
q=lambda z,w:A(z)*w+w*w+e*w**3
b=A(0);a=A(mp.mpf(-9)/10)
print("fix",mp.nstr(q(0,-Y0)+Y0,5),"mult",mp.nstr(b-2*Y0+3*e*Y0**2,12))
def g(z): # inverse branch near -9/10: smallest root of 4x^3-3x=z/K ; x=cos((2pi+acos t)/3)... choose smallest
    t=z/K; th=mp.acos(t); return min(mp.cos((th+2*mp.pi*k)/3) for k in range(3))
N=60000
import sys
mp.mp.dps=30
zs=[mp.mpf(0)]
for i in range(60): zs.append(g(zs[-1]))
z0=mp.mpf(-9)/10
Z=lambda i: zs[i] if i<=60 else z0
C=mp.mpf(1)
for i in range(1,61): C*=Z(i) and A(Z(i))/a
print("C",mp.nstr(C,10))
def psi(x):
    n=0;w=x
    while abs(w)>1e-15: w=q(z0,w); n+=1
    return w/a**n
def fn(n,x):
    w=x
    for i in range(n,0,-1): w=q(Z(i),w)
    return w
x=mp.mpc('0.0004','0.0003')
for n in (500,1500,4000):
    print(n, mp.nstr(fn(n,x)/(C*a**n*psi(x))-1,5))
