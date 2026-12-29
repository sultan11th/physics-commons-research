#!/usr/bin/env python3
"""Test of the enclosures used in verify.py against mpmath with 50 digits. usage: python3 -I test_balls.py PATH_TO_VERIFY.PY"""
import importlib.util,sys,random
import numpy as np
from fractions import Fraction as Fr
from mpmath import mp,mpf
mp.dps=50; sp=importlib.util.spec_from_file_location('v',sys.argv[1]); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
g=np.random.default_rng(5); bad=0; B=v.Ball
def inside(name,b,f):
    "f: list of exact values, b: ball array"
    global bad
    m=np.ravel(b.m);r=np.ravel(b.r); e=[abs(mpf(float(a))-t)-mpf(float(q)) for a,q,t in zip(m,r,f)]; n=sum(x>0 for x in e); bad+=n
    print('%-34s %6d values, outside %d, largest relative radius %.1e'%(name,len(f),n,float(np.max(r/np.maximum(np.abs(m),1e-300)))))
def rad(n): return 10.0**g.uniform(-18,-3,n)
N=3000
# points inside the argument balls, also at both ends
def pts(m,r): t=g.choice([-1.,1.,0.,.37],len(m)); return [mpf(float(a))+mpf(float(b))*mpf(float(c)) for a,b,c in zip(m,r,t)]
m=np.concatenate([g.uniform(-60,60,N),g.uniform(-1e-9,1e-9,50),[0.,-300.,300.,1e-300]]); r=np.concatenate([rad(N),np.zeros(54)])
for lab,sel in (('exp, wide range',slice(None)),('exp, |x|<1e-9',slice(N,N+50))): x=pts(m[sel],r[sel]); inside(lab,v.bexp(B(m[sel],r[sel])),[mp.exp(t) for t in x])
m=np.concatenate([10.0**g.uniform(-30,30,N),1+g.uniform(-1e-12,1e-12,50),[1.]]); r=np.concatenate([10.0**g.uniform(-18,-3,N),np.zeros(51)])*m; x=pts(m,r); inside('log',v.blog(B(m,r)),[mp.log(t) for t in x])
m=np.concatenate([g.uniform(-4,4,N),[0.,4.,-4.,1.5707963267948966,1e-200]]); r=np.concatenate([rad(N),np.zeros(5)]); x=pts(m,r); c,s=v.bcossin(B(m,r)); inside('cos',c,[mp.cos(t) for t in x]); inside('sin',s,[mp.sin(t) for t in x])
a=B(g.normal(size=N)*10.0**g.uniform(-8,8,N),10.0**g.uniform(-20,-9,N)); b=B(g.normal(size=N)*10.0**g.uniform(-8,8,N),10.0**g.uniform(-20,-9,N)); b.r=np.minimum(b.r,np.abs(b.m)*.5)
xa,xb=pts(a.m,a.r),pts(b.m,b.r)
for n,z,w in (('sum',a+b,[p+q for p,q in zip(xa,xb)]),('difference',a-b,[p-q for p,q in zip(xa,xb)]),('product',a*b,[p*q for p,q in zip(xa,xb)]),('quotient',a/b,[p/q for p,q in zip(xa,xb)])): inside(n,z,w)
A=B(a.m[:900].reshape(30,30),a.r[:900].reshape(30,30)); C=B(b.m[:900].reshape(30,30),b.r[:900].reshape(30,30))
inside('matrix product',v.dot(A,C,1),[sum(xa[30*i+k]*xb[30*k+j] for k in range(30)) for i in range(30) for j in range(30)])
y=g.uniform(0,20,N); inside('integer power 12',v.ipow(y,12),[mpf(float(t))**12 for t in y])
inside('3-2 sqrt 2, 2-sqrt 3, pi/2',v.stack([v.RS,v.RT,v.PI2]),[3-2*mp.sqrt(2),2-mp.sqrt(3),mp.pi/2])
# Legendre Taylor polynomials
fc,hf,dq=.9,.25,11; co,pe,pm=v.legtaylor(44,B(np.float64(fc)),hf,dq); w=[]
for q in (-1,-.3,.55,1):
    for j in range(45):
        t=mpf(fc)+mpf(hf)*mpf(q); val=mp.legendre(j,mp.cos(t)); s=sum(mpf(float(co.m[j,b]))*mpf(q)**b for b in range(dq+1)); w.append(abs(val-s)<=mpf(float(pe[j]+co.r[j].sum())))
print('Legendre Taylor polynomials        %6d values, outside %d'%(len(w),w.count(False))); bad+=w.count(False)
# block tables: derivative-free test of B_nj(D) from an exact rational recursion in the z frame, converted to the rho frame through the block value
def block(D,l,z,N=60):
    A={l:mpf(1)}; az=abs(z); c=z.real/az; P=[mp.legendre(j,c) for j in range(l+N+2)]; ts=[P[l]]
    for n in range(1,N+1):
        E=D+n; r={}
        for j in range(max(l-n,(l+n)%2),l+n+1,2): r[j]=((E+j-2)**2*mpf(j)/(2*j-1)*A.get(j-1,0)+(E-j-3)**2*mpf(j+1)/(2*j+3)*A.get(j+1,0))/(n*(2*D+n-3)+(j-l)*(j+l+1))
        A=r; ts.append(sum(x*P[j] for j,x in r.items())*az**n)
    return sum(ts)*az**D
T=v.Tables(22,44,16); n=0; worst=0
for i in range(24):
    l=2*int(g.integers(0,11)); D0=(l+1 if l else .5)+.125+.25*int(g.integers(0,6)); t=float(g.uniform(-.125,.125)); D=mpf(D0)+mpf(t); rr=mpf(float(g.uniform(.01,.05))); ph=mpf(float(g.uniform(0,1.6)))
    tab=T.B(l,np.array([D0]),.75); s=mpf(0); err=mpf(0)
    for q,(js,b,mj) in enumerate(tab):
        for a_,j in enumerate(js):
            s+=sum(mpf(float(b.m[a_,0,k]))*mpf(t)**k for k in range(17))*rr**(2*q)*mp.legendre(int(j),mp.cos(ph)); err+=(float((b.r[a_,0]*.125**np.arange(17)).sum())+float(mj[a_,0])*6.0**-17*1.2)*rr**(2*q)
    rho=rr*mp.mpc(mp.cos(ph),mp.sin(ph)); z=4*rho/(1+rho)**2; ex=block(D,l,z)/(4*rr)**D*((D-.5) if l==0 else 1)
    d=abs(s-ex); worst=max(worst,float(d/abs(ex))); ok=d<=err+mpf(10)**-13*abs(ex)*10; n+=not ok
print('block tables against z frame       %6d values, outside %d, largest relative difference %.1e'%(24,n,worst)); bad+=n
print('all enclosures hold' if not bad else 'FAILURES %d'%bad); sys.exit(bad>0)
