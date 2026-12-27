#!/usr/bin/env python3
"""Certificate for: R_0 < Delta R for 4 <= d <= 45 and R_0 > Delta R for every integer d >= 46.
Code shared by several claims sits in the class B (balls), the solver, the class J2 (jets) and the tail bound.
Run:  python3 -I verify.py        (numpy, scipy, sympy, mpmath, about half a minute on one core)
The statements and lemma numbers refer to proof.md. All inequalities that enter the proof are checked in
ball arithmetic: every number is a centre with a radius, and every operation adds a bound for its rounding error.
exp, log and atan come from mpmath with 30 digits and are widened."""
import sys, time
import numpy as np, mpmath as mp, math
mp.mp.dps=30
U=2.0**-53; TINY=1e-290; UP=1+2.0**-48
class B:
    """ball: the true value lies in [c-e, c+e]. All operations add a bound for the rounding error."""
    __slots__=('c','e')
    def __init__(s,c,e=0.0): s.c=np.asarray(c,float); s.e=np.broadcast_to(np.asarray(e,float),s.c.shape)
    def __add__(a,b):
        if hasattr(b,'t'): return NotImplemented      # leave jets to their own class
        b=ball(b); c=a.c+b.c; return B(c,(a.e+b.e+U*abs(c))*UP+TINY)
    __radd__=__add__
    def __neg__(a): return B(-a.c,a.e)
    def __sub__(a,b): return NotImplemented if hasattr(b,'t') else a+(-ball(b))
    def __rsub__(a,b): return ball(b)+(-a)
    def __mul__(a,b):
        if hasattr(b,'t'): return NotImplemented
        b=ball(b); c=a.c*b.c; return B(c,(abs(a.c)*b.e+a.e*(abs(b.c)+b.e)+U*abs(c))*UP+TINY)
    __rmul__=__mul__
    def inv(b):
        m=abs(b.c)*(1-4*U)-b.e
        if not np.all(m>0): raise ZeroDivisionError('ball contains zero')
        c=1/b.c; return B(c,(b.e/(abs(b.c)*m)+2*U*abs(c))*UP+TINY)
    def __truediv__(a,b): return NotImplemented if hasattr(b,'t') else a*ball(b).inv()
    def __rtruediv__(a,b): return ball(b)*a.inv()
    def __getitem__(s,i): return B(s.c[i],s.e[i])
    def lo(s): return s.c-s.e-2*U*(abs(s.c)+s.e)-TINY
    def hi(s): return s.c+s.e+2*U*(abs(s.c)+s.e)+TINY
    def mag(s): return (abs(s.c)+s.e)*UP+TINY
def ball(x):
    if isinstance(x,B): return x
    return B(np.asarray(x,float),0.0)      # floats and small integers are exact
def hull(lo,hi):
    lo=np.asarray(lo,float);hi=np.asarray(hi,float);c=(lo+hi)/2;return B(c,(np.maximum(hi-c,c-lo)+4*U*(abs(lo)+abs(hi)))*UP+TINY)
def mpfun(f,x):
    """monotone function f through mpmath with 30 digits at both ends of the ball"""
    lo=[];hi=[]
    for c,e in zip(np.ravel(x.c),np.ravel(x.e)):
        a=f(mp.mpf(float(c))-mp.mpf(float(e))); b=a if e==0 else f(mp.mpf(float(c))+mp.mpf(float(e)))
        a,b=(a,b) if a<=b else (b,a)
        lo.append(float(a));hi.append(float(b))
    lo=np.array(lo).reshape(x.c.shape);hi=np.array(hi).reshape(x.c.shape)
    return hull(lo-2*U*abs(lo),hi+2*U*abs(hi))
bexp=lambda x:mpfun(mp.exp,ball(x)); blog=lambda x:mpfun(mp.log,ball(x))
def grow(b,x):
    """add the bound x >= 0 of a series tail to the radius"""
    return B(b.c,(b.e+x)*UP+TINY)
def conv(a,b,n):
    """n-th coefficient of the product of two series, arrays (M,N)"""
    ac=a.c[...,:n+1];bc=b.c[...,n::-1] if n+1<=b.c.shape[-1] else None
    ae=a.e[...,:n+1];be=b.e[...,n::-1]
    c=np.einsum('...j,...j->...',ac,bc); A=abs(ac);Bb=abs(bc)
    s1=np.einsum('...j,...j->...',A+ae,Bb+be); s2=np.einsum('...j,...j->...',A,Bb)
    return B(c,((s1-s2)+(6*n+30)*U*s1)*UP+TINY)
class Ser:
    """growing coefficient array"""
    def __init__(s,M,N): s.c=np.zeros((M,N));s.e=np.zeros((M,N))
    def set(s,n,b): s.c[:,n]=b.c; s.e[:,n]=b.e
    def __getitem__(s,n): return B(s.c[:,n],s.e[:,n])
    def scaled(s,n,k): s.c[:,n]=k
def horner(S,N,h):
    """sum_{n<N} S_n h^n, h ball of shape (M,) or scalar"""
    r=S[N-1]
    for n in range(N-2,-1,-1): r=r*h+S[n]
    return r
def dhorner(S,N,h):
    r=S[N-1]*float(N-1)
    for n in range(N-2,0,-1): r=r*h+S[n]*float(n)
    return r
class Par:
    """quantities that depend on eps only. eps is a ball array (one entry per dimension or eps cell)"""
    def __init__(s,eps):
        s.eps=eps; s.lam=1-2.0*eps; s.n0=(1-eps)*0.5
        s.mu=2.0*eps/s.lam; s.X=2+s.mu
        s.mu=B(s.mu.c,s.mu.e); s.sX=blog(s.X)
    @staticmethod
    def dims(ds):
        return Par(ball(1.0)/ball(np.array(ds,float)))
def geom(q,N):
    """upper bounds for sum_{m>=N} q^m and sum_{m>=N} m q^(m-1)"""
    a=q**N/(1-q); return a*1.0000001,(N*q**(N-1)/(1-q)+q**N/(1-q)**2)*1.0000001
def ext_tables(P,grid,N):
    """per eps cell, for every step: q1 series, T1, T2 with T=b T1-T2"""
    M=len(P.eps.c);tab=[]
    for s0,s1 in zip(grid[:-1],grid[1:]):
        bs=ball(s0); x0=bexp(np.full(M,s0)); q=Ser(M,N);a=Ser(M,N);l=Ser(M,N);v=Ser(M,N);T1=Ser(M,N);T2=Ser(M,N)
        q.set(0,1/(1-x0)); a.set(0,x0/(P.X-x0)); l.set(0,bexp(2.0*P.eps*s0))
        for n in range(N-1):
            q.set(n+1,(conv(q,q,n)-q[n])/float(n+1)); a.set(n+1,(conv(a,a,n)+a[n])/float(n+1)); l.set(n+1,l[n]*(2.0*P.eps)/float(n+1))
        for n in range(N): v.set(n,conv(a,a,n)*(2.0*(P.X-1)))
        for n in range(N): T1.set(n,conv(q,l,n)*P.n0); T2.set(n,conv(q,v,n))
        H=s1-s0; r=min(0.8*abs(s0),2.6*H); assert H<0.7*r
        # majorants at s0+r (all Taylor coefficients of q,l,v are nonnegative)
        xr=bexp(np.full(M,s0+r)); qr=1/(1-xr); t1=qr*P.n0*bexp(2.0*P.eps*(s0+r)); ar=xr/(P.X-xr); t2=qr*2.0*(P.X-1)*ar*ar
        k0=bexp(np.full(M,-s0))-1;k1=bexp(np.full(M,-s1))-1
        tab.append((s0,s1,r,q,T1,T2,qr.hi(),t1.hi(),t2.hi(),(k0/k1)))
    return tab
def take(S,idx):
    R=Ser.__new__(Ser);R.c=S.c[idx];R.e=S.e[idx];return R
def exterior(P,tab,idx,b,N):
    """enclosure of Y=y'/y at the end of the grid for points with eps cell idx and b (ball)"""
    s0=tab[0][0]; x0=float(bexp(ball(s0)).hi()); assert x0<=0.1
    el=bexp(2.0*P.eps*s0)[idx]
    lo=np.ones(len(idx)); De=(P.n0[idx]*b*el+2*x0).hi()
    for (s0,s1,r,q,T1,T2,qr,t1,t2,kr) in tab:
        H=s1-s0; Q=take(q,idx); T=Ser(len(idx),N)
        tt1=take(T1,idx);tt2=take(T2,idx)
        X=B(tt1.c,tt1.e)*B(b.c[:,None],b.e[:,None])-B(tt2.c,tt2.e); T.c=X.c;T.e=np.array(X.e)
        y=Ser(len(idx),N+2);dy=Ser(len(idx),N+1); y.c[:,0]=1;y.c[:,1]=lo;dy.c[:,0]=lo
        for n in range(N):
            z=(conv(Q,dy,n)+conv(T,y,n))/float(n+1); dy.set(n+1,z); y.set(n+2,z/float(n+2))
        Tr=(ball(t1[idx])*b.mag()+ball(t2[idx])).hi(); rr=r*(1+1e-14)
        n=N; cond=rr*qr[idx]/(n+2)+rr*rr*Tr/((n+2)*(n+1.0))
        if not np.all(cond<0.999): raise ValueError('tail condition, s0=%g worst %g'%(s0,cond.max()))
        C=np.zeros(len(idx))
        for m in range(N+2): C=np.maximum(C,(abs(y.c[:,m])+y.e[:,m])*rr**m*(1+1e-12))
        g0,g1=geom(H/r*(1+1e-14),N+2)
        yH=horner(y,N+2,ball(H)); dH=dhorner(y,N+2,ball(H))
        yH=grow(yH,C*g0); dH=grow(dH,C*g1/r*(1+1e-14))
        Y=dH/yH; assert np.all(yH.lo()>0)
        De=(ball(De)*kr[idx]/(yH*yH)).hi()+4*Y.e; lo=Y.lo()      # Y.e >= 2U|Y|, so 4 Y.e covers Y.hi()-lo
    return hull(lo,lo+De*(1+1e-14)+1e-300)
def frob_tables(P,N):
    M=len(P.eps.c); a=Ser(M,N+1); a.set(0,P.lam)
    for n in range(N): a.set(n+1,(a[n]-conv(a,a,n))/float(n+1))
    # s/(e^s-1): Bernoulli numbers, exact rationals
    bn=[mp.bernoulli(k)/mp.factorial(k) for k in range(N)]; ber=Ser(M,N)
    for k in range(N): ber.c[:,k]=float(bn[k]);ber.e[:,k]=abs(float(bn[k]))*4*U
    l=Ser(M,N);l.set(0,ball(np.ones(M)))
    for n in range(N-1): l.set(n+1,l[n]*(2.0*P.eps)/float(n+1))
    K1=Ser(M,N);K2=Ser(M,N)
    for n in range(N): K1.set(n,conv(ber,l,n)*P.n0)
    for n in range(1,N): K2.set(n,a[n]*(2.0*n))
    return K1,K2
def frob(P,ft,idx,b,N,sm,r=2.2):
    K1,K2=ft;M=len(idx);k1=take(K1,idx);k2=take(K2,idx); lam=P.lam[idx]
    X=B(k1.c,k1.e)*B(b.c[:,None],b.e[:,None])+B(k2.c,k2.e);K=Ser(M,N);K.c=X.c;K.e=np.array(X.e)
    c=Ser(M,N+1);A=Ser(M,N+1); c.c[:,1]=1; A.c[:,0]=1; C=-(P.n0[idx]*b)
    for n in range(1,N):
        c.set(n+1,-(lam*c[n]*float(n)+conv(K,c,n))/float(n*(n+1)))
        A.set(n+1,-(lam*A[n]*float(n)+conv(K,A,n)+C*(c[n+1]*float(2*n+1)+lam*c[n]))/float(n*(n+1)))
    # majorant of |K_k| r^k: n0 b e^{2 eps r}(2+r/2-(r/2)cot(r/2)) + r*7.0/(1-r/2.6)
    Kr=(P.n0[idx]*b*bexp(2.0*P.eps*r)[idx]).hi()*(2+r/2-(r/2)/math.tan(r/2))*(1+1e-12)+r*7.0/(1-r/2.6)*(1+1e-12)
    n=N; th=lam.hi()*r/(n+1)+r*Kr/(n*(n+1.0))
    if not np.all(th<0.9): raise ValueError('frobenius tail %g'%th.max())
    C1=np.zeros(M);C2=np.zeros(M)
    for m in range(N+1):
        C1=np.maximum(C1,(abs(c.c[:,m])+c.e[:,m])*r**m*(1+1e-12)); C2=np.maximum(C2,(abs(A.c[:,m])+A.e[:,m])*r**m*(1+1e-12))
    C2=np.maximum(C2,C.mag()*C1*((2*n+1)+r)/(n*(n+1.0))/(1-th)*(1+1e-12))
    def ev(s,ls):
        h=abs(s.c)+s.e; g0,g1=geom(h/r*(1+1e-14),N+1)
        x1=horner(c,N+1,s);d1=dhorner(c,N+1,s);xa=horner(A,N+1,s);da=dhorner(A,N+1,s)
        x1=grow(x1,C1*g0);d1=grow(d1,C1*g1/r*(1+1e-14));xa=grow(xa,C2*g0);da=grow(da,C2*g1/r*(1+1e-14))
        return x1,d1,xa+C*ls*x1,da+C*(ls*d1+x1/s)
    return ev
GRID=[-26.,-17.,-11.,-7.2,-4.7,-3.1,-2.0,-1.25]                      # b <= 1
GRID2=[-14.,-11.5,-9.,-6.8,-5.,-3.6,-2.5,-1.75,-1.25]                # 1 < b <= 40
GRID3=[-5.,-4.2,-3.5,-2.9,-2.4,-2.0,-1.6,-1.25]                      # 40 < b <= 400
def Dball(P,tabs,ft,idx,b,NF,N,sm):
    Y=exterior(P,tabs,idx,b,N)
    xm=bexp(ball(sm)); km=1/xm-1; Em=bexp(-(P.lam*sm))
    L=2.0*xm*(1+P.mu)/((xm+P.mu)*(P.X-xm)); r=Y-L[idx]
    if not np.all(r.lo()>0): raise ValueError('flux ratio not positive')
    u=P.n0[idx]*b*Em[idx]/(km*r)-L[idx]
    ev=frob(P,ft,idx,b,NF,sm); M=len(idx)
    x1,d1,xl,dl=ev(ball(np.full(M,sm)),blog(ball(-sm)))
    tau=(dl-u*xl)/(u*x1-d1)
    sX=P.sX[idx]; x1,d1,xl,dl=ev(sX,blog(P.sX)[idx])
    XL=P.lam*bexp((1+P.lam)*P.sX)              # lam X^(1+lam)
    U_=XL[idx]*(xl+tau*x1)/(2.0*P.n0[idx]*b); G_=XL[idx]*x1*0.5
    pi=B(math.pi,2e-16)
    return U_*U_+pi*pi*G_*G_, U_, G_
# ---- second order jets in two variables, coefficients are balls -------------------------------
class J2:
    """value and first and second partial derivatives (v,x,y,xx,xy,yy)"""
    def __init__(s,v,x=0.0,y=0.0,xx=0.0,xy=0.0,yy=0.0): s.t=tuple(ball(a) for a in (v,x,y,xx,xy,yy))
    def __add__(a,b): b=j2(b); return J2(*[p+q for p,q in zip(a.t,b.t)])
    __radd__=__add__
    def __neg__(a): return J2(*[-p for p in a.t])
    def __sub__(a,b): return a+(-j2(b))
    def __rsub__(a,b): return j2(b)+(-a)
    def __mul__(a,b):
        if not isinstance(b,J2): return J2(*[p*b for p in a.t])
        a0,ax,ay,axx,axy,ayy=a.t;b0,bx,by,bxx,bxy,byy=b.t
        return J2(a0*b0,a0*bx+ax*b0,a0*by+ay*b0,a0*bxx+2.0*(ax*bx)+axx*b0,a0*bxy+ax*by+ay*bx+axy*b0,a0*byy+2.0*(ay*by)+ayy*b0)
    __rmul__=__mul__
    def comp(a,f0,f1,f2):
        v,x,y,xx,xy,yy=a.t; return J2(f0,f1*x,f1*y,f2*x*x+f1*xx,f2*x*y+f1*xy,f2*y*y+f1*yy)
    def inv(a): i=a.t[0].inv(); return a.comp(i,-(i*i),2.0*(i*i*i))
    def log(a): i=a.t[0].inv(); return a.comp(blog(a.t[0]),i,-(i*i))
    def exp(a): e=bexp(a.t[0]); return a.comp(e,e,e)
    def __truediv__(a,b): return a*j2(b).inv()
    def __rtruediv__(a,b): return j2(b)*a.inv()
def j2(x): return x if isinstance(x,J2) else J2(x)
def mpball(v): v=mp.mpf(v);return B(float(v),abs(float(v))*4*U)
LN2=mpball(mp.log(2));PI2=mpball(mp.pi**2);LI=mpball(mp.pi**2/12-mp.log(2)**2/2);Z3=mpball(mp.zeta(3))
def Dlow_scaled(s,om):
    """s^2 D_low and s^2 D_app as functions of s=mu+b and om=mu/s (mu=s om, b=s(1-om))"""
    th=1-om; mu=s*om; b=s*th; be=b*0.5; m=1+mu; X=2+mu; eps=mu/(2*m) if isinstance(mu,J2) else mu/(2.0*m); n0=(1-eps)*0.5
    im=1/m; iX=1/X
    LX=(X*im).log() if isinstance(s,J2) else blog(X*im)
    M=0.5823; L2=LX*iX; L3=(im-LX)*iX*0.5; L1=LI-1.3863*mu*iX*0.5-m*L2; c=2.0*eps+2.0*be
    Sh=m*m*( be*(th*0.5)*(LX-iX-2.0*be*L1+2.0*M*be*be) + om*(im*im*iX*0.5-2.0*be*L3+2.0*0.0555*be*be) + th*n0*(im*iX-c*L2+c*c*(0.5*M)) )
    N=1-be*(1-m*LX)+m*be*be*(LX-LI)-m*be*be*be*(0.5*0.0901)-mu*(1+be)*iX+m*mu*(1+be)*(be*L2-be*be*(0.5*M))-b*n0*m*(LX*im+mu*0.9635)
    Qll=n0*(PI2/6.0+4.0*Z3*mu+mu*mu*(PI2/3.0))
    T=s*(4.0*iX-b*Qll)+N*N/Sh
    pw=(2.0*eps*(X.log() if isinstance(s,J2) else blog(X))); pw=pw.exp() if isinstance(s,J2) else bexp(pw)
    G=1-b*n0*m*pw*(1-LN2); K=2-(m.log() if isinstance(s,J2) else blog(m))-b*n0*m*pw*(4-2*LN2-PI2/6.0)
    dl=(s*K+T*G); dl=dl*dl+PI2*(s*G)*(s*G)
    hh=om*im*0.25+th*0.25; ih=1/hh
    da=(1+2.0*eps+b*LN2-2.0*eps*(om*im*0.5)*ih)*ih*ih
    return dl,da,N,G,K,T
def corner_check(eps0=1.0/401,C=17.0,smax=1.01):
    """D_low - D_app >= -C for 0<b<=1, 0<eps<=eps0. Returns (ok, worst lower bound, number of boxes)"""
    mu0=2*eps0/(1-2*eps0)*(1+1e-12)
    # box A: s in [0,s0], F=s^2(D_low-D_app) vanishes to second order at s=0 (symbolic check), so F/s^2 = F_ss/2 at an intermediate point
    s0=0.0004;n=700;e=np.linspace(0,1,n+1);om=hull(e[:-1],e[1:]);S=hull(np.zeros(n),np.full(n,s0));one=ball(np.ones(n))
    dl,da,N,G,K,T=Dlow_scaled(J2(S,one),J2(om,0.0,one)); F=dl-da
    w=[(F.t[3]*0.5).lo().min()]; pos=min(N.t[0].lo().min(),G.t[0].lo().min(),K.t[0].lo().min(),T.t[0].lo().min()); cnt=n
    a=[];b=[];c=[];d=[]; s=s0
    while s<smax:
        s1=s*1.02; top=min(1.0,mu0/s); k=80
        g=np.linspace(0,top,k+1); a+=[s]*k;b+=[s1]*k;c+=list(g[:-1]);d+=list(g[1:]); s=s1
    a,b,c,d=map(np.array,(a,b,c,d)); cs=(a+b)/2;co=(c+d)/2; one=ball(np.ones(len(a)))
    Fc=Dlow_scaled(J2(ball(cs),one),J2(ball(co),0.0,one)); Fc=(Fc[0]-Fc[1]).t
    bx=Dlow_scaled(J2(hull(a,b),one),J2(hull(c,d),0.0,one)); Fb=(bx[0]-bx[1]).t
    rs=(b-a)/2*(1+1e-10);ro=(d-c)/2*(1+1e-10)
    low=Fc[0].lo()-(Fc[1].mag()*rs+Fc[2].mag()*ro+0.5*(Fb[3].mag()*rs*rs+2*Fb[4].mag()*rs*ro+Fb[5].mag()*ro*ro))*(1+1e-10)
    low=np.where(low<0,low/a**2*(1+1e-10),low/b**2*(1-1e-10))      # both signs are moved down
    w.append(low.min()); pos=min(pos,min(q.t[0].lo().min() for q in bx[2:])); cnt+=len(a)
    return (min(w)>=-C and pos>0),min(w),pos,cnt,w
def sqrtb(a):
    lo=np.sqrt(np.maximum(a.lo(),0))*(1-4*U);hi=np.sqrt(a.hi())*(1+4*U);return hull(lo,hi)
def atanb(a): return mpfun(mp.atan,a)
def tail_D(P,idx,delta,sig0,N=80,dcell=False):
    """two-sided bound for D at b=1/(n0 delta) from the horizon series in sigma=n0 b s and the WKB energy.
       delta: ball array. sig0: array. returns (lo,hi) of D"""
    M=len(idx); K1,K2=P.tt; k1=take(K1,idx);k2=take(K2,idx); lam=P.lam[idx]
    K=Ser(M,N); dp=ball(np.ones(M)); 
    for k in range(N):
        t=k1[k]*dp
        if k>=1: t=t+k2[k]*dp*delta          # K2_k = V_{k-1}
        K.set(k,t); dp=dp*delta
    c=Ser(M,N+1);A=Ser(M,N+1);c.c[:,1]=1;A.c[:,0]=1; ld=lam*delta
    for n in range(1,N):
        c.set(n+1,-(ld*c[n]*float(n)+conv(K,c,n))/float(n*(n+1)))
        A.set(n+1,-(ld*A[n]*float(n)+conv(K,A,n)-(c[n+1]*float(2*n+1)+ld*c[n]))/float(n*(n+1)))
    r=2.2*np.maximum(sig0,9.0); dr=delta.mag()*r*(1+1e-12)
    if not np.all(dr<2.2): raise ValueError('delta r')
    Kr=(bexp(2.0*P.eps[idx]*ball(dr))).hi()*(2+dr/2-np.where(dr>1e-3,(dr/2)/np.tan(np.maximum(dr,1e-3)/2),1-dr*dr/12*1.01))*(1+1e-10)+dr*delta.mag()*7.0/(1-dr/2.6)*(1+1e-10)
    th=ld.hi()*r/(N+1)+r*Kr/(N*(N+1.0))
    if not np.all(th<0.9): raise ValueError('tail series %g'%th.max())
    C1=np.zeros(M);C2=np.zeros(M)
    for m in range(N+1):
        C1=np.maximum(C1,(abs(c.c[:,m])+c.e[:,m])*r**m*(1+1e-12));C2=np.maximum(C2,(abs(A.c[:,m])+A.e[:,m])*r**m*(1+1e-12))
    C2=np.maximum(C2,C1*((2*N+1)+r)/(N*(N+1.0))/(1-th)*(1+1e-12))
    def ev(s):
        h=abs(s);g0,g1=geom(h/r*(1+1e-14),N+1);sb=ball(s)
        x1=horner(c,N+1,sb);d1=dhorner(c,N+1,sb);xa=horner(A,N+1,sb);da=dhorner(A,N+1,sb)
        x1=grow(x1,C1*g0);d1=grow(d1,C1*g1/r*(1+1e-14));xa=grow(xa,C2*g0);da=grow(da,C2*g1/r*(1+1e-14))
        ls=blog(ball(h)); return x1,d1,xa-ls*x1,da-(ls*d1+x1/sb)
    def quo(y):    # (e^y-1)/y on a ball of nonnegative y, increasing
        f=lambda v:mp.mpf(1) if v<=0 else mp.expm1(v)/v
        lo=[float(f(mp.mpf(float(v)))) for v in np.maximum(y.lo(),0)];hi=[float(f(mp.mpf(float(v)))) for v in y.hi()]
        return hull(np.array(lo)*(1-4*U),np.array(hi)*(1+4*U))
    # exterior log derivative at sigma=-9: S-m <= v <= S
    y=delta*9.0; q=quo(y); S=sqrtb(bexp(lam*y)/(9.0*q)); mm=delta*(lam*0.25+0.05)+(bexp(y)/q)/36.0
    v=hull((S-mm).lo(),S.hi())
    x1,d1,xl,dl=ev(np.full(M,-9.0)); tau=(dl-v*xl)/(v*x1-d1)
    x1,d1,xl,dl=ev(sig0); xu=xl+tau*x1; du=dl+tau*d1
    y=delta*ball(sig0); q=quo(y); s0b=ball(sig0)
    if not np.all(y.hi()<P.sX[idx].lo()): raise ValueError('sigma0 beyond X')
    # Q = delta E/khat, khat=1-e^{-y}: delta/khat = e^y/(sig0*q)
    Q=bexp((1-lam)*y)/(s0b*q); Mh=bexp(lam*y)*sqrtb(Q); m1=ld*0.25-1/(4.0*s0b*q); iq=1/Q
    fu=du+m1*xu; f1=d1+m1*x1
    En=Mh*(xu*xu+fu*fu*iq+PI2*(x1*x1+f1*f1*iq))
    # integral of |M_zz/M|+V/Q along the way to X
    t0=y*q; tX=P.X[idx]-1; rt0=sqrtb(t0+(1e-300)); rtX=sqrtb(tX); sd=sqrtb(delta)
    pA=0.375*(1/sqrtb(s0b*q))                        # sqrt(delta)*(3/8)/sqrt(t0)
    if not dcell: pA=pA-0.375*sd/rtX
    at0=atanb(rt0) if not dcell else ball(np.zeros(M)); V=np.minimum(0.5,(2.0*P.mu[idx]).hi())
    pB=sd*(2-lam)*0.25*(atanb(rtX)-at0); pC=sd*(0.1875*lam*lam+V)*2.0*((rtX-atanb(rtX))-((rt0-at0) if not dcell else 0.0))
    w=np.maximum((pA+pB+pC).hi(),0); Eh=(ball(En.hi())*bexp(ball(w))).hi()
    pi2=(4*PI2).lo(); disc=sqrtb(ball(Eh)*ball(Eh)-pi2); hi=((ball(Eh)+disc)*0.5).hi(); lo=np.maximum((4*PI2/ (2.0*(ball(Eh)+disc))).lo(),0)
    X=P.X[idx];sX=P.sX[idx]; MX=bexp(lam*sX)*sqrtb(bexp(-(lam*sX))/(1-1/X))   # M(X)^2/sqrt(delta)
    pre=P.lam[idx]*bexp((1+lam)*sX)*0.5; pre=pre*pre/MX                       # D = pre*delta^(3/2)*|psi|^2
    return pre*ball(lo),pre*ball(hi),En
def tail_tables(P,N=80):
    K1,K2=frob_tables(P,N); T=Ser(len(P.eps.c),N); i=1/P.n0
    for k in range(N): T.set(k,K1[k]*i)
    P.tt=(T,K2)
# ================= claim 1: exact reformulation ====================================================
def claim1():
    import sympy as sp
    x,mu,Be,b=sp.symbols('x mu beta b',positive=True)
    lam=1/(1+mu);X=2+mu;eps=(1-lam)/2;c=(1-eps)/(2*lam);n0=(1-eps)/2;m=1+mu
    d=lambda F:x*sp.diff(F,x)-lam*Be*sp.diff(F,Be)              # d/ds with s=log x and beta=b x^(-lam)
    z=lambda e:sp.simplify(sp.together(e))==0
    ok=[z(X-1-1/lam)]
    w=1/(1+Be);g=1-w;kap=1/x-1
    # the original equation in s: Z''=a1 Z'+a0 Z
    F=c*w-w**2/2;p=w**2*kap
    a1=1/(1-x)-2*lam*g;a0=lam*Be*(c-w)/kap
    ok+=[z(d(p)+p*a1),z(d(F)-p*a0)]
    P=kap*(x+mu)**2/(X-x)**2;bW=n0*Be*(x+mu)**2/(X-x)**2
    A=w**2*(1+Be*(X-x)/(x+mu));Q=-4*w**2*kap*(1-x)/(x+mu)       # f=(1+b)(A Z+Q Z')
    C=P*(d(A)+Q*a0);D=P*(A+d(Q)+Q*a1)                           # P f'=(1+b)(C Z+D Z')
    ok+=[z(d(C)+D*a0-bW*A),z(C+d(D)+D*a1-bW*Q)]                 # (P f')'=b W f
    ok+=[z(A.subs(x,X)-w**2),z(Q.subs(x,X)+w**2/(1-eps)),z(A.subs(x,1)*(1+Be)-1),z(Q.subs(x,1))]
    ok+=[z(1/(x*P)-1/(1-x)-4*m/(x+mu)**2)]
    y0=(x+mu)/(X-x);L=2*x*m/((x+mu)*(X-x));V=2*mu*x/(x+mu)**2
    f,ph=sp.symbols('f phi')                                    # chi=phi/y0, phi=P f'
    chi=ph/y0;c1=bW*f/y0-L*chi;c2=d(bW/y0)*f+bW/y0*ph/P-d(L)*chi-L*c1
    ok+=[z(d(y0)/y0-L),z(c2+lam*c1+(V-n0*Be/kap)*chi)]
    # y=y0 f: kap y''=... with v=2(X-1)/X^2
    v=2*(X-1)*x/(X-x)**2; ok+=[z(d(kap*d(y0))+v*y0)]
    r=sp.symbols('r',positive=True);sb={x:r**-6,mu:sp.Rational(1,2)}   # d=6: the known glueball equation S_4 (hep-th/0003115, eq. (14))
    ok+=[z((36/r*v).subs(sb)-432*r**5/(5*r**6-2)**2)]
    d_,t=sp.symbols('d t',positive=True);p_=d_-1          # every d: last term of the potential (43) in hep-th/9908175, r^d=t, times -(r^(d+1)-r)/e^(2y)
    ok+=[z((d_**2/r*v).subs({x:1/t,mu:2/(d_-2)})-r*(t-1)*2*(p_-1)*(p_+1)**3*(t/r**2)/((t-1)*(2*p_*t-p_+1)**2))]
    # integration by parts used for the trial function (Lemma 6), and F=O(s^2) in the corner box
    be=sp.symbols('be',positive=True)
    ok+=[z((sp.diff(x**(2*be)*mu*x/(x+mu),x)-x**(2*be)*(2*be*mu/(x+mu)+mu**2/(x+mu)**2))/x**(2*be)),
         z(sp.diff((1-x)/(X-x)**2,x)+(mu+x)/(X-x)**3)]
    s,om=sp.symbols('s om',positive=True);M,LI_,z3,k1,k2,k3=sp.symbols('M LI z3 k1 k2 k3')
    mu_=s*om;b_=s*(1-om);b2=b_/2;m=1+mu_;X=2+mu_;ep=mu_/(2*m);n0=(1-ep)/2;LX=sp.log(X/m);L2=LX/X;L3=(1/m-LX)/(2*X);L1=LI_-k1*mu_/X-m*L2;cc=2*ep+2*b2
    Sh=m**2*(b2*(1-om)/2*(LX-1/X-2*b2*L1+2*M*b2**2)+om*(1/(2*m**2*X)-2*b2*L3+k2*b2**2)+(1-om)*n0*(1/(m*X)-cc*L2+cc**2*M/2))
    N=1-b2*(1-m*LX)+m*b2**2*(LX-LI_)-m*b2**3*k3-mu_*(1+b2)/X+m*mu_*(1+b2)*(b2*L2-b2**2*M/2)-b_*n0*m*(LX/m+mu_*sp.Symbol('k4'))
    T=s*(4/X-b_*n0*(sp.pi**2/6+4*z3*mu_+mu_**2*sp.pi**2/3))+N**2/Sh
    G=1-b_*n0*m*X**(2*ep)*(1-sp.log(2));K=2-sp.log(m)-b_*n0*m*X**(2*ep)*(4-2*sp.log(2)-sp.pi**2/6)
    hh=om/(4*m)+(1-om)/4;F=(s*K+T*G)**2+sp.pi**2*s**2*G**2-(1+2*ep+b_*sp.log(2)-2*ep*om/(2*m)/hh)/hh**2
    ok+=[z(F.subs(s,0)),z(sp.expand_log(sp.diff(F,s).subs(s,0),force=True))]
    return all(ok),len(ok)
def original_D(d,u):
    """independent floating point value: the original equation for Z, integrated along a path that passes the horizon
    in the upper half plane, normalised with the conserved Wronskian"""
    from scipy.integrate import solve_ivp
    e=1/d;lam=1-2*e;c=(1-e)/(2*lam);b=u*u;X=1+1/lam
    w=lambda x:x**lam/(x**lam+b)
    def rhs(x,Y): W=w(x);return np.array([Y[1]/((1-x)*W*W),lam*W*(1-W)*(c-W)/x*Y[0]])
    s0=-34.0;x0=math.exp(s0);Y=np.array([1.0+0j,c*w(x0)-w(x0)**2/2])
    kw=dict(method='DOP853',rtol=1e-12,atol=1e-200)
    r=solve_ivp(lambda s,Y:rhs(np.exp(s),Y)*np.exp(s),(s0,math.log(0.5)),Y,**kw);Y=r.y[:,-1]
    Y=Y/abs(Y[0]);kw['atol']=1e-14
    pth=lambda a:1+0.5*np.exp(1j*(math.pi-a)); r=solve_ivp(lambda a,Y:rhs(pth(a),Y)*(-0.5j*np.exp(1j*(math.pi-a))),(0,math.pi),Y,**kw);Y=r.y[:,-1]
    r=solve_ivp(lambda x,Y:rhs(x+0j,Y),(1.5,X),Y,**kw);Z,q=r.y[:,-1];W=w(X);dZ=q/((1-X)*W*W)
    return (1+b)**2*W**4*abs(Z-X*dZ/(1-e))**2*math.pi/(1+b)**2/abs((np.conj(Z)*q).imag)
def exact_D4(u):
    '''D for d=4 with 130 digits: power series in sqrt(x) at x=0, Frobenius series at x=1. No code shared with the solver'''
    with mp.workdps(130):
        b=mp.mpf(u)**2;lam=mp.mpf(1)/2;n0=mp.mpf(3)/8;X=mp.mpf(3);sm=mp.mpf(-1);N=560;M=300;z=mp.exp(sm/2)
        R=(9,-6,1);Pq=(9,-15,7,-1);a=[mp.mpf(0)]*(N+1);a[2]=mp.mpf(1)
        for n in range(3,N+1):
            t=mp.mpf(0)
            for j in range(1,4):
                k=n-2*j
                if k>=2: t+=Pq[j]*mp.mpf(k*k)/4*a[k]-(R[j]*mp.mpf(k)/2*a[k] if j<3 else 0)
            for j in range(3):
                k=n-1-2*j
                if k>=2: t-=n0*b*R[j]*a[k]
            if n>=6: t+=4*a[n-4]
            a[n]=-t/(9*mp.mpf(n*n)/4-9*mp.mpf(n)/2)
        y=mp.fsum(a[n]*z**n for n in range(N+1));dy=mp.fsum(a[n]*z**n*n/2 for n in range(N+1));x=mp.exp(sm)
        L=4*x/((x+1)*(3-x));v=n0*b*mp.exp(-lam*sm)/((1/x-1)*(dy/y-L))-L
        # s*(1/2)/cosh^2(s/2) = s*V and s e^{s/2}/(e^s-1) = (s/2)/sinh(s/2)
        co=[mp.mpf(0)]*(M+1);sh=[mp.mpf(0)]*(M+1)
        for k in range(0,M+1,2): co[k]=mp.mpf(1)/(mp.factorial(k)*2**k);sh[k]=mp.mpf(1)/(mp.factorial(k+1)*2**k)
        def inv(p):
            r=[1/p[0]]
            for n in range(1,M+1): r.append(-mp.fsum(p[k]*r[n-k] for k in range(2,n+1,2))/p[0])
            return r
        ic=inv(co);V=[mp.fsum(ic[k]*ic[n-k] for k in range(0,n+1,2))/2 for n in range(M)];i_s=inv(sh)
        K=[n0*b*i_s[k]+(V[k-1] if k else 0) for k in range(M)]
        c=[mp.mpf(0),mp.mpf(1)];A=[mp.mpf(1),mp.mpf(0)]
        for n in range(1,M):
            c.append(-(lam*n*c[n]+mp.fsum(K[k]*c[n-k] for k in range(n+1)))/(n*(n+1)))
            A.append(-(lam*n*A[n]+mp.fsum(K[k]*A[n-k] for k in range(n+1))-n0*b*((2*n+1)*c[n+1]+lam*c[n]))/(n*(n+1)))
        def ev(s):
            f=mp.fsum(c[n]*s**n for n in range(M));df=mp.fsum(n*c[n]*s**(n-1) for n in range(1,M));ls=mp.log(abs(s))
            g=mp.fsum(A[n]*s**n for n in range(M));dg=mp.fsum(n*A[n]*s**(n-1) for n in range(1,M));return f,df,g-n0*b*ls*f,dg-n0*b*(ls*df+f/s)
        f,df,g,dg=ev(sm);t=(dg-v*g)/(v*f-df);f,df,g,dg=ev(mp.log(3));q=lam*X**(1+lam)/(2*n0*b)
        return q*q*((g+t*f)**2+(mp.pi*n0*b*f)**2)
def D_complex(d,u):
    """D at complex u from the original equation of the problem. The bounded solution is continued above and below x=1.
    This gives multiples of U+i pi G and U-i pi G. The Wronskian of the two fixes the factor. Lemma 1 is not used"""
    from scipy.integrate import solve_ivp
    e=1/d;lam=1-2*e;c=(1-e)/(2*lam);b=u*u;X=1+1/lam;kw=dict(method='DOP853',rtol=1e-11)
    def rhs(x,Y): W=1/(1+b*x**(-lam));return np.array([Y[1]/((1-x)*W*W),lam*W*(1-W)*(c-W)/x*Y[0]])
    w0=1/(1+b*np.exp(34.0*lam));Y=solve_ivp(lambda s,Y:rhs(np.exp(s),Y)*np.exp(s),(-34.0,math.log(0.5)),np.array([1.0+0j,c*w0-w0**2/2]),atol=1e-200,**kw).y[:,-1];Y=Y/abs(Y[0]);r=[]
    for sg in (1,-1):
        p=lambda a:1+0.5*np.exp(1j*sg*(math.pi-a));V=solve_ivp(lambda a,Y:rhs(p(a),Y)*(-1j*sg)*(p(a)-1),(0,math.pi),Y,atol=1e-14,**kw).y[:,-1]
        Z,q=solve_ivp(lambda x,Y:rhs(x+0j,Y),(1.5,X),V,atol=1e-14,**kw).y[:,-1];W=1/(1+b*X**(-lam));r.append((Z,q,Z-X*q/((1-X)*W*W)/(1-e)))
    (Z1,q1,L1),(Z2,q2,L2)=r;return W**4*L1*L2*math.pi*2j/(Z1*q2-Z2*q1)
def lemma4_test():
    """floating point test of Lemma 4 at complex b on lines Im v=1/2 and 1. Returns the largest |D|/bound for B>=1 and B<=1 and the error at real b"""
    m1=m2=0.0;P=Par.dims([4,46]);dv=0.0
    for d in (4,10,46,400):
        for eta in (0.5,1.0):
            for xi in (-4.0,-2.0,-0.7,0.3,1.0,2.5,4.0):
                u=np.log1p(np.exp(xi+1j*eta));Bb=abs(u)**2;D=abs(D_complex(d,u));t=min(2.0*(d-2),14.63/Bb)
                if Bb>=1: m1=max(m1,D*Bb/5.9e8)
                else: m2=max(m2,D/(2*124.8**2+2*11.37**2*t*t))
    D,_,_=Dball(P,ext_tables(P,GRID,34),frob_tables(P,60),np.array([0,1]),ball(np.array([0.49,0.49])),60,34,GRID[-1])
    for i,d in enumerate((4,46)): dv=max(dv,abs(D_complex(d,0.7+0j)/D.c[i]-1))
    return m1,m2,dv
def selftest():
    '''enclosures against 50 digits: elementary functions at random and extreme arguments, the solver and the tail bound at d=4'''
    rng=np.random.default_rng(1);ok=True;cnt=0
    with mp.workdps(50):
        for fb,fm,ar in ((bexp,mp.exp,np.concatenate([rng.uniform(-30,30,60),[-600.,600.,1e-300,-1e-17,0.0]])),(blog,mp.log,np.concatenate([10**rng.uniform(-12,12,60),[1+2**-52,1-2**-53,1e-280,1e280,2.0]])),
                         (atanb,mp.atan,np.concatenate([10**rng.uniform(-8,8,60),[0.0,1e-300,1e300,1.0]])),(sqrtb,mp.sqrt,np.concatenate([10**rng.uniform(-12,12,60),[1e-280,1e280,1.0]]))):
            er=np.where(rng.random(len(ar))<0.5,0.0,abs(ar)*1e-9);r=fb(B(ar,er))
            for i in range(len(ar)):
                for sg in (-1,0,1):
                    t=fm(mp.mpf(float(ar[i]))+sg*mp.mpf(float(er[i])));cnt+=1
                    ok&=bool(mp.mpf(float(r.c[i]))-mp.mpf(float(r.e[i]))<=t<=mp.mpf(float(r.c[i]))+mp.mpf(float(r.e[i])))
    P=Par.dims([4]);wid=0
    for gr,N,NF,us in ((GRID,34,60,(1e-4,0.011,0.27,0.93)),(GRID2,34,64,(1.7,5.9)),(GRID3,42,92,(7.1,15.6))):
        D,_,_=Dball(P,ext_tables(P,gr,N),frob_tables(P,NF),np.zeros(len(us),int),ball(np.array(us))*ball(np.array(us)),NF,N,gr[-1])
        for i,u in enumerate(us): t=exact_D4(u);cnt+=1;ok&=bool(D.lo()[i]<=t<=D.hi()[i]);wid=max(wid,D.e[i]/D.c[i])
    tail_tables(P)
    for u in (16.3,31.0):
        de=1/(P.n0*(ball(np.array([u]))*ball(np.array([u]))));l,h,_=tail_D(P,np.zeros(1,int),de,np.minimum(36.0,0.5/de.hi()));sc=de*sqrtb(de)
        t=exact_D4(u);cnt+=1;ok&=bool((l*sc).lo()[0]<=t<=(h*sc).hi()[0])
    return ok,cnt
# ================= claim 2: quadrature error =======================================================
H=mp.mpf(1)/5
from fractions import Fraction
def dec(x,k,up):
    """decimal string with k digits after the point, rounded up or down exactly"""
    n=Fraction(float(x))*10**k;n=math.ceil(n) if up else math.floor(n);s='-' if n<0 else '';n=abs(n)
    return '%s%d.%0*d'%(s,n//10**k,k,n%10**k)
def sci(x,k,up):
    """the same for positive x in the form a.bcde-n"""
    e=math.floor(math.log10(x));n=Fraction(float(x))/Fraction(10)**e*10**k;n=math.ceil(n) if up else math.floor(n);return '%d.%0*de%+03d'%(n//10**k,k,n%10**k,e)
le=lambda x,s: Fraction(float(np.max(x.hi() if isinstance(x,B) else x)))<=Fraction(s)      # x <= the decimal s, exact comparison
ge=lambda x,s: Fraction(float(np.min(x.lo() if isinstance(x,B) else x)))>=Fraction(s)
def claim2():
    """constants of Sections 2 to 5 in ball arithmetic. Every number that the text states is tested, and later steps use the stated number"""
    ok=[];b=lambda s:mpball(mp.mpf(s));pi=mpball(mp.pi);l2=LN2;l4=2*LN2;l8=3*LN2;sq=sqrtb
    g=np.linspace(0,0.25,2001);e=hull(g[:-1],g[1:]);X=2+2.0*e/(1-2.0*e)
    ok.append(le(sq((1-e)*0.5)*bexp(e*blog(X))*2.0*atanb(sq(X-1)),'1.55'));J=b('1.55')
    qm=ball(81.0)/98.0;kG=qm/(1-qm/8.0);gp=1+kG/8.0;gm=1-kG/8.0;k1=(0.5+kG/8.0*(1+gp))/(gm*gm);Kh=gp*k1;fl=1+qm*gp/8.0*(k1+1);pq=ball(3.0)/8.0*64.0/81.0/8.0
    eK=sq(Kh*Kh+fl*fl/pq);ok+=[le(kG,'0.922'),le(k1,'0.951'),le(Kh,'1.06'),le(fl,'1.225'),ge(pq,'0.0370'),le(eK,'6.46')];eK=b('6.46')
    h=sq(ball(0.5));I=8.0*(1-h)-ball(8.0)/3.0*(1-h*0.5)+b('0.4')*(1-h*0.25)
    cp=ball(32.0)/3.0*I-l2-1.5+ball(8.0)/3.0;cm=l4+ball(8.0)/9.0*0.25*58.0/9.0;cs1=1/(ball(3.0)/8.0*h/3.0);cs=cs1+4-l2
    ok+=[le(I,'0.9486'),le(cp,'10.592'),le(cm,'2.819'),le(cs1,'11.32'),le(4-l2,'3.31'),le(cs,'14.63')];cp=b('10.592');cm=b('2.819');cs=b('14.63')
    S=1/mpball(mp.cos(1));s1=mpball(mp.sin(1));f=S*5.0/3.0
    M=eK+pi+f*(cp+cm+l4)+cp+l2;Ex=sq(b('2.25')+b('56.25')*8.0/3.0);v=0.25/sq(ball(3.0)/16.0)*blog(ball(1.5))
    ok+=[le(M,'66.6'),le(Ex,'12.34'),le(v,'0.24')];M=b('66.6');y=b('12.34')*sq(ball(1.5))*bexp(b('0.24'));D2=16.0*y*y*M*M*bexp(2.0*J)
    gr=bexp(J*s1);t4=np.maximum((cp-l4).hi(),(cm+l4).hi());A0=gr*(eK+f*(l4+cm)+ball(t4)+l8+pi);kt=f*gr
    ok+=[le(D2,'590000000'),le(A0,'124.8'),le(kt,'11.37')];A0=b('124.8');kt=b('11.37')
    q=398.0*ball(2.0);N=S*(2.0*A0*A0+ball(8.0)/3.0*kt*kt*q*sq(q)*sq(cs)+D2)          # 4/mu=2(d-2), largest at d=400
    ok+=[le(N,'1200000000')];er=(2.0*b('1.2e9')/(bexp(ball(10.0)*pi)-1)).hi();ok.append(le(er,'0.0000546'))
    return all(ok),float(ball(5.46e-5).hi()),float(N.hi()),float(er),len(ok)
# ================= claims 3 and 4: sums ============================================================
def nodes(n0,n1):
    n=np.arange(n0,n1+1);u=[mp.log1p(mp.exp(H*int(k))) for k in n];w=[H/(1+mp.exp(-H*int(k))) for k in n]
    f=lambda L:B(np.array([float(v) for v in L]),np.array([abs(float(v))*4*U for v in L]))
    return n,f(u),f(w)
def bsum(x,idx,M,lower):
    """directed sum of the ball array x over the points of each dimension"""
    v=x.lo() if lower else x.hi(); out=np.zeros(M);a=np.zeros(M);k=np.bincount(idx,minlength=M).max()
    np.add.at(out,idx,v);np.add.at(a,idx,abs(v)); s=(k+2)*2*U*a+1e-280
    return out-s if lower else out+s
def certify(ds,upper,pi_factor=1.0,umax=16.0):
    """enclosure (lower, upper) of R_0/Delta R for the dimensions ds. upper=False: only lower bounds, tails dropped"""
    P=Par.dims(ds);M=len(ds);vlo=-12 if upper else -13;n0=5*vlo                     # v>=-12 or v>=-13
    n,u,w=nodes(n0,90);k=u.c<=umax;n,u,w=n[k],u[k],w[k];b=u*u
    lo=np.zeros(M);hi=np.zeros(M)
    groups=[(GRID,34,60,(b.c<=1)),(GRID2,34,64,(b.c>1)&(b.c<=40)),(GRID3,42,92,(b.c>40))]
    for gr,N,NF,sel in groups:
        j=np.nonzero(sel)[0]
        if len(j)==0: continue
        tab=ext_tables(P,gr,N);ft=frob_tables(P,NF)
        I=np.repeat(np.arange(M),len(j));Jn=np.tile(j,M)
        for a in range(0,len(I),4000):
            i=I[a:a+4000];q=Jn[a:a+4000];D,U_,G_=Dball(P,tab,ft,i,b[q],NF,N,gr[-1])
            if pi_factor!=1.0: D=U_*U_+(PI2*pi_factor)*G_*G_        # only for the negative control
            t=D*w[q];lo+=bsum(t,i,M,True);hi+=bsum(t,i,M,False)
    if upper:
        # small u: D(b)<=D(0) for b<=1 (needs the two positivity conditions), and D>=D_low at fifty more nodes
        pw=P.n0*(1+P.mu)*bexp(2.0*P.eps*P.sX);assert np.all((1-pw*(1-LN2)).lo()>0) and np.all((2-blog(1+P.mu)-pw*(4-2*LN2-PI2/6.0)).lo()>0)
        D0=4.0/P.mu+2-blog(1+P.mu);D0=D0*D0+PI2
        hi+=(D0*float(H*mp.exp(H*(n0-1))/(1-mp.exp(-H))*(1+mp.mpf('1e-12')))).hi()
        ns,us,ws=nodes(n0-50,n0-1);I=np.repeat(np.arange(M),50);q=np.tile(np.arange(50),M);bb=us[q]*us[q];mu=P.mu[I]
        r=Dlow_scaled(mu+bb,mu/(mu+bb));ok=(r[2].lo()>0)&(r[3].lo()>0)&(r[4].lo()>0)&(r[5].lo()>0)
        t=r[0]/((mu+bb)*(mu+bb))*ws[q];lo+=bsum(B(np.where(ok,t.lo(),0.0)),I,M,True)
        # large u: 16<u<=100 at the nodes, all later nodes with one enclosure for b >= u_last^2
        n2,u2,w2=nodes(n[-1]+1,500);tail_tables(P);I=np.repeat(np.arange(M),len(n2));q=np.tile(np.arange(len(n2)),M)
        for a in range(0,len(I),4000):
            i=I[a:a+4000];j=q[a:a+4000];de=1/(P.n0[i]*u2[j]*u2[j]);l,h,_=tail_D(P,i,de,np.minimum(36.0,0.5/de.hi()))
            sc=de*sqrtb(de)*w2[j];lo+=bsum(l*sc,i,M,True);hi+=bsum(h*sc,i,M,False)
        ul=u2.lo()[-1];vl=0.2*(1-1e-15)*n2[-1];dm=(1/(P.n0*ball(ul*ul*(1-1e-12)))).hi()
        l,h,_=tail_D(P,np.arange(M),hull(np.zeros(M),dm),np.full(M,4.0),dcell=True)
        hi+=(h/(P.n0*sqrtb(P.n0))).hi()/(2*vl*vl)*(1+1e-9)          # u>=v and sum_{n>n1} h v_n^-3 <= 1/(2 v_n1^2)
    e=P.eps;pre=e*sqrtb(e)*P.lam/((1-e)*(1-e))/(sqrtb(ball(2.0))*mpball(mp.pi))
    return (pre*(ball(lo)-QERR)).lo(),(pre*(ball(hi)+QERR)).hi() if upper else None,P
# the numbers stated in the text. The claims test exactly these
LOW46,LOW47,UP45,UP44='0.00000764','0.000073','0.0000766','0.000186'
GAP45=('-0.01407','-0.01138');GAP46=('0.00117','0.00386')
# R_0-Delta R for d=4..48 from the table of Zhang and Cui (results.csv, commit bea5a616), rounded to 7 digits. Used only for the cross check
PUBLISHED=[-0.8353598,-0.8217515,-0.8024877,-0.7800123,-0.7558179,-0.7307761,-0.7054027,-0.6800086,-0.6547833,
  -0.6298419,-0.6052536,-0.5810578,-0.5572752,-0.5339139,-0.5109741,-0.4884505,-0.4663346,-0.4446157,
  -0.4232821,-0.4023210,-0.3817197,-0.3614654,-0.3415456,-0.3219479,-0.3026605,-0.2836719,-0.2649713,
  -0.2465480,-0.2283922,-0.2104942,-0.1928449,-0.1754356,-0.1582582,-0.1413047,-0.1245677,-0.1080400,
  -0.0917148,-0.0755858,-0.0596467,-0.0438917,-0.0283151,-0.0129117,0.0023238,0.0173961,0.0323100]
def main():
    global QERR
    t0=time.time();res={}
    def out(n,ok,txt): res[n]=bool(ok);print('CLAIM %s: %s  %s  [%.0fs]'%(n,'PASS' if ok else 'FAIL',txt,time.time()-t0),flush=True)
    ok,k=claim1()
    ds=[4,7,20,45,46,300];us=[0.03,0.3,1.0,2.5];P=Par.dims(ds);wr=0;ins=True
    for gr,N,NF,uu in ((GRID,34,60,us[:3]),(GRID2,34,64,us[3:])):
        i=np.repeat(np.arange(len(ds)),len(uu));uv=np.tile(uu,len(ds));D,_,_=Dball(P,ext_tables(P,gr,N),frob_tables(P,NF),i,ball(uv)*ball(uv),NF,N,gr[-1])
        for a in range(len(i)): wr=max(wr,abs(original_D(ds[i[a]],uv[a])/D.c[a]-1))
    out(1,ok and wr<1e-7,'exact map to an equation linear in b: %d symbolic identities, original equation agrees at 24 points to %s'%(k,sci(wr,1,True)))
    st,cnt=selftest();m1,m2,dv=lemma4_test();ok4=m1<1 and m2<1 and dv<1e-7;res['lemma4']=ok4
    print('LEMMA 4 TEST: %s  original equation at 56 complex b: |D|/bound <= %s for |b|>=1 and <= %s for |b|<=1  [%.0fs]'%('PASS' if ok4 else 'FAIL',sci(m1,1,True),sci(m2,1,True),time.time()-t0),flush=True)
    print('SELF TEST: %s  %d enclosures contain the 50 digit value  [%.0fs]'%('PASS' if st else 'FAIL',cnt,time.time()-t0),flush=True);res['self']=st
    ok,QERR,Nm,er,nc=claim2();out(2,ok,'trapezoid error of the momentum integral <= %s for 4<=d<=400 (step 0.2, line integral <= %s). %d stated constants tested in ball arithmetic'%(sci(er,2,True),sci(Nm,2,True),nc))
    lo3=np.concatenate([certify(list(range(46,91)),False)[0],certify(list(range(91,401)),False,umax=6.3)[0]])
    lo48,hi48,P=certify(list(range(4,49)),True);loA=lo48[:43];hiA=hi48[:43]
    l46=np.concatenate([[max(lo3[0],loA[-1])],lo3[1:]])
    k=np.argmin(l46[1:])
    out(3,ge(l46[0],1+Fraction(LOW46)) and ge(l46[1:],1+Fraction(LOW47)),'R_0/Delta R > 1 for 46<=d<=400. d=46: >= 1+%s. 47<=d<=400: >= 1+%s, smallest at d=%d'%(sci(l46[0]-1,2,False),sci(l46[1+k]-1,2,False),47+k))
    out(4,le(hiA[:-2],1-Fraction(UP44)) and le(hiA[-2],1-Fraction(UP45)),'R_0/Delta R < 1 for 4<=d<=45. d=45: <= 1-%s, 4<=d<=44: <= 1-%s'%(sci(1-hiA[-2],2,False),sci(1-hiA[:-2].max(),2,False)))
    okc,wm,pos,cnt,_=corner_check();e=ball(1.0)/401.0;pi=mpball(mp.pi);r2=sqrtb(ball(2.0));se=sqrtb(e)
    need=pi*r2*(2.0*LN2-1-e/(1-2.0*e))/se;loss=17+16.0*((1+2.0*e)/3.0+LN2);eff=loss/(pi*r2)+se/((1-e)*(1-e))*(1+ball(0.3863)*e)
    okc=okc and le(-wm,'15.83') and le(loss,'33.46') and ge(need,'34.14') and le(eff,'7.6') and le(ball(7.6000001)*se-2.0*LN2+1,'0')
    out(5,okc,'R_0/Delta R > 1 for all d>=401: D-D_app >= %s on 0<b<=1 (%d boxes, bound -17 used), loss <= %s < %s. ratio >= 1+(2log2-1)/d-%s d^(-3/2)'%(dec(wm,2,False),cnt,dec(loss.hi(),2,True),dec(need.lo(),2,False),dec(eff.hi(),1,True)))
    X=P.X;vE=bexp((P.eps-1)*P.sX)/sqrtb(P.lam);dv=ball(np.arange(4,49)-1.0);DR=vE*dv*sqrtb(dv);gl=(DR*(ball(lo48)-1)).lo();gh=(DR*(ball(hi48)-1)).hi()
    nin=int(np.sum((gl<=np.array(PUBLISHED))&(np.array(PUBLISHED)<=gh)));gl=gl[:43];gh=gh[:43]
    inside=lambda s45,s46: ge(gl[-2],s45[0]) and le(gh[-2],s45[1]) and ge(gl[-1],s46[0]) and le(gh[-1],s46[1])
    out(6,inside(GAP45,GAP46),'R_0-Delta R in [%s, %s] at d=45 and in [%s, %s] at d=46. Tested: inside [%s, %s] and [%s, %s]'%(dec(gl[-2],7,False),dec(gh[-2],7,True),dec(gl[-1],7,False),dec(gh[-1],7,True),*GAP45,*GAP46))
    print('CROSS CHECK: %s  %d of 45 published uncertified values of R_0-Delta R (d=4..48) lie inside the certified enclosures'%('PASS' if nin==45 else 'FAIL',nin));res['published']=nin==45
    # negative controls: false statements must not be certified
    bad1=certify([45],False)[0][0]>1; bad2=certify([47],False,pi_factor=0.9)[0][0]>1; bad3=corner_check(C=5.0)[0]; bad4=np.any(hiA[-1]<1); bad5=inside(GAP45,('0.0022','0.0024'))
    print('NEGATIVE CONTROL: %s  (R_0>Delta R at d=45, d=47 with a damaged second square, a corner bound that is too strong, R_0<Delta R at d=46, a gap interval at d=46 that is too narrow: all refused)'%('PASS' if not(bad1 or bad2 or bad3 or bad4 or bad5) else 'FAIL'))
    good=all(res.values()) and not(bad1 or bad2 or bad3 or bad4 or bad5)
    for i in (0,6,41,42): print('   d=%d ratio in [%s, %s]'%(i+4,dec(loA[i],8,False),dec(hiA[i],8,True)))
    print('ALL CLAIMS PASS' if good else 'NOT ALL CLAIMS PASS','%.0fs'%(time.time()-t0));sys.exit(0 if good else 1)
if __name__=='__main__': main()
