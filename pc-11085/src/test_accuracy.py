import sys,json,math,random; sys.path.insert(0,'..'); import numpy as np, verify as v
from mpmath import mp,mpf,ncdf,npdf,log,erfc,sqrt,exp,pi
mp.dps=50; random.seed(8)
def Ph(x): return erfc(-x/sqrt(mpf(2)))/2
a=b=c=d=0
for i in range(900):
    z=-10**random.uniform(-1,5) if i%3==0 else random.uniform(-45,20) if i%3==1 else random.uniform(-5.01,-4.99); Z=mpf(z)
    if z<-60:
        mp.dps=50; t=-Z; q=t
        for k in range(400,1,-1): q=t+k/q
        r=1/q; L=t+r; J=log(2*pi)+2*log(L)-r*(L+t)
    else:
        mp.dps=900 if z<-20 else 60; L=exp(-Z*Z/2)/sqrt(2*pi)/Ph(Z); r=Z+L; J=-2*log(Ph(Z))-L*L
    l,rr,j=[float(q) for q in v.lrj(np.array([z]))] if False else [float(q[0]) for q in v.lrj(np.array([z]))]
    a=max(a,abs(float(l/L-1))); b=max(b,abs(float(rr/r-1))); c=max(c,abs(float(l*rr-L*r))); d=max(d,abs(float(j-J)))
print('lam rel %.1e r rel %.1e K abs %.1e j abs %.1e'%(a,b,c,d)); mp.dps=50
e=0; mp.dps=160
for i in range(600):
    t=random.uniform(-20,20); e=max(e,abs(float(mpf(float(v.ndtr(t)))/Ph(mpf(t))-1)),abs(float(mpf(float(v.ph(np.array([t]))[0]))/npdf(mpf(t))-1)),abs(float(mpf(float(v.log_ndtr(t)))/log(Ph(mpf(t)))-1)))
print('ndtr, density, log_ndtr rel on [-20,20] %.1e'%e)
C=json.load(open('../certificate.json')); par=[(w['D1'],w['x2']) for w in C['walls'].values()]
for co in C['covers']: par+=[(q[1],q[2]) for q in co['tab']]
m=0; mp.dps=60
for D,X in par:
    for i in range(12):
        x=random.uniform(-14,D+5.5*math.sqrt(D)+.5); mp.dps=140; x_,D_,X_=mpf(x),mpf(D),mpf(X); g=1+X_*D_; I=Ph(x_/sqrt(D_))+exp(-X_*x_*x_/2/g)/sqrt(g)*Ph(-x_/sqrt(D_*g)); m=max(m,abs(float(mpf(float(v.f1(x,D,X)))/(log(I)/X_)-1)))
print('f1 rel at certificate parameters %.1e'%m, len(par))
