#!/usr/bin/env python3
"""Checker for: |Omega+ in [3.57,4]| >= 1/100 (logistic family).  Run: python3 -I verify.py   (needs numpy, mpmath)
Part 1: complex ball arithmetic with inflated radii, certified roots, exponentials and logarithms, tested against mpmath.
Part 2: the table loss_table.npy is a supersolution of the loss recursion for levels >= 1 (Proposition 5 of proof.md).
Part 3: hypotheses (G1)-(G7) of proof.md for each base parameter piece (K,w), and its loss bound.
Part 4: the sum, and negative controls.
Options: --jobs N (worker processes, default 1), --inflation X (relative inflation per operation, default 4e-13), --time."""
import sys, os, itertools, time, random
import numpy as np
from math import pi,sqrt,exp,log,tanh,atanh,sin,cos,tan
np.seterr(all="ignore")

# ---------------- Part 1 and geometry ----------------
# Rounding model (proof.md, Section 9). E0 is 1000 times larger than needed for the basic operations of IEEE double arithmetic. Every complex
# root, exponential and logarithm is certified at run time from basic operations (functions cert_*). For real library functions
# a relative error below 1e-12 is assumed.
E0=float(sys.argv[sys.argv.index("--inflation")+1]) if "--inflation" in sys.argv else 4e-13
OUT=1+4e-12         # outward factor for real scalar formulas
PIL=3.1415926535897931; PIU=3.1415926535897936      # doubles with PIL < pi < PIU
def cert_sqrt(z,c):       # |c^2-z|<=1e-12|z| and Re c>0 give |c-sqrt z|<=1.01e-12 |sqrt z|
    if not (np.all(abs(c*c-z)<=1e-12*abs(z)) and np.all(c.real>0)): raise ArithmeticError("root")
def exp_basic(z):         # exp by Taylor polynomial of z/128 and seven squarings, basic operations only, relative error < 1e-12 for |z|<64
    if not np.all(abs(z)<64): raise ArithmeticError("range of exp")
    w=z/128; s=np.ones_like(w)
    for k in range(16,0,-1): s=1+s*w/k
    for _ in range(7): s=s*s
    return s
def cert_exp(z,c):
    s=exp_basic(z)
    if not np.all(abs(s-c)<=1e-12*abs(s)): raise ArithmeticError("exp")
def cert_log(z,c):        # principal branch, Re z>0
    s=exp_basic(c)
    if not (np.all(abs(s-z)<=1e-12*abs(z)) and np.all(abs(c.imag)<=1.5708)): raise ArithmeticError("log")
class CB:
    """complex balls (centre c, radius r), numpy arrays, radii inflated after every operation"""
    __slots__=("c","r")
    def __init__(s,c,r=0.): s.c=np.asarray(c,dtype=complex); s.r=np.asarray(r,dtype=float)
    def __add__(s,o):
        o=cb(o); c=s.c+o.c; return CB(c,(s.r+o.r)*(1+E0)+E0*abs(c)+1e-300)
    __radd__=__add__
    def __neg__(s): return CB(-s.c,s.r)
    def __sub__(s,o): return s+(-cb(o))
    def __rsub__(s,o): return cb(o)+(-s)
    def __mul__(s,o):
        o=cb(o); c=s.c*o.c; return CB(c,(abs(s.c)*o.r+abs(o.c)*s.r+s.r*o.r)*(1+3*E0)+3*E0*abs(c)+1e-300)
    __rmul__=__mul__
    def inv(s):
        m=abs(s.c)*(1-E0)-s.r; assert np.all(m>0),"inv"
        c=1/s.c; return CB(c,s.r/(abs(s.c)*m)*(1+6*E0)+4*E0*abs(c))
    def __truediv__(s,o): return s*cb(o).inv()
    def lo(s): return (abs(s.c)*(1-E0)-s.r)*(1-E0)      # lower bound of |z| (may be negative)
    def hi(s): return (abs(s.c)*(1+E0)+s.r)*(1+E0)
    def relo(s): return s.c.real-s.r-E0*abs(s.c)
    def rehi(s): return s.c.real+s.r+E0*abs(s.c)
    def imhi(s): return abs(s.c.imag)+s.r+E0*abs(s.c)
def cb(x): return x if isinstance(x,CB) else CB(x,E0*np.abs(x))
RADII=(1.6,1.4,1.25,1.12,1.04)
class Fail(Exception): pass
def need(x,msg):
    if not np.all(x): raise Fail(msg)
def rsqrt(z,msg="sqrt: Re>0"):
    need(z.relo()>0,msg); m=abs(z.c); q=np.minimum(z.r/m*(1+4*E0),1.); c=np.sqrt(z.c); cert_sqrt(z.c,c)
    return CB(c,np.sqrt(m)*(q/(1+np.sqrt(1-q)))*(1+8*E0)+4*E0*np.sqrt(m))
def clog(z,msg="log: Re>0"):
    need(z.relo()>0,msg); q=z.r/abs(z.c)*(1+4*E0); need(q<1,msg); c=np.log(z.c); cert_log(z.c,c)
    return CB(c,-np.log1p(-q)*(1+8*E0)+4*E0*(1+abs(c)))
def cexp(z):
    c=np.exp(z.c); cert_exp(z.c,c); return CB(c,abs(c)*np.expm1(z.r)*(1+8*E0)+8*E0*abs(c)*(1+abs(z.c)))
def ctanh_abs(z):  # upper bound of |tanh z| for |Im z|<pi/4
    e=cexp(2*z); return ((e-1)/(e+1)).hi()
def circle(c,R,N):
    th=(np.arange(N)+.5)*2*pi/N
    return CB(c+R*np.exp(1j*th), R*2*sin(PIU/(2*N))*OUT+4*E0*(abs(c)+R))
class Sys:
    """all a-dependent constants for a array of balls a (shape broadcast with [:,None])"""
    def __init__(s,a,Lstar=None):
        s.a=a; q=rsqrt(1+4*a); s.al=(1-q)*.5; s.mal=(q-1)*.5
        s.sma=rsqrt(a+s.mal); s.y2=a-s.sma; s.y=rsqrt(s.y2,"y"); 
        s.lmu=2*clog(2*s.mal); s.c=None
        if Lstar is not None: s.c=s.lmu*(1/Lstar); s.i2c=(2*s.c).inv()
    def s(s,z): return rsqrt(s.a+z)
    def sig(s,z,e):
        r=rsqrt(s.a-s.s(z),"sigma"); return r if e>0 else -r
    def word(s,z,w):
        for e in reversed(w): z=s.sig(z,e)
        return z
    def chain(s,z,k):     # s^{k+1}(z)
        for _ in range(k+1): z=s.s(z)
        return z
    def x2(s,z,k): return s.a-s.chain(z,k)
    def rho(s,z,k): return rsqrt(s.x2(z,k),"rho")
    def om(s,z):          # strip coordinate of z, z/y inside unit disc
        q=z/s.y; need(q.hi()<1,"q<1"); return clog((1+q)/(1-q))*s.i2c
    def omhat(s,z):
        q=z/s.y; need(q.lo()>1,"q>1"); return clog((1+q)/(q-1))*s.i2c
    # accurate formulas near alpha: a point is alpha+eta
    def etastep(s,eta):   # sigma_-(alpha+eta)-alpha
        z=s.al+eta; sz=s.s(z); return -(eta/((sz-s.al)*(s.sig(z,-1)+s.al)))
    def lead(s,z,j):
        eta=z-s.al
        for _ in range(j): eta=s.etastep(eta)
        return eta
    def dy2(s,eta,kind):  # +-(y^2-Phi(alpha+eta)^2) and Phi
        z=s.al+eta; sz=s.s(z); d1=eta/(sz-s.al)
        if kind=="in":    # Phi=rho_1
            ssz=s.s(sz); return d1/(ssz+s.sma),rsqrt(s.a-ssz,"rho1")
        p=rsqrt(s.a-sz,"sigma"); sp=s.s(p); return d1/((p-s.al)*(sp+s.sma)),rsqrt(s.a-sp,"sigma")
    def omc(s,eta,kind):  # Log((y+z)/|y-z|)/(2c)
        h,z=s.dy2(eta,kind); yz=s.y+z; return clog(yz*yz/h)*s.i2c
# ---- float helpers (only to choose data) ----
def fsetup(a): al=(1-sqrt(1+4*a))/2; return al,sqrt(a-sqrt(a-al))
def fPsi(a,z,K,w):
    for e in reversed(w): z=e*sqrt(a-sqrt(a+z))
    for _ in range(K+1): z=sqrt(a+z)
    return z
def fsolve(K,w,t):
    lo,hi=1.88,2.0; f=lambda a:a-fPsi(a,t*fsetup(a)[1],K,w); s=f(hi)>0
    for _ in range(70):
        m=(lo+hi)/2
        if (f(m)>0)==s: hi=m
        else: lo=m
    return (lo+hi)/2
def orbit(a,n):
    x=-a; X=[None,x]
    for _ in range(n-1): x=x*x-a; X.append(x)
    return X
def geometry(K,w,U=4,Rext=1.6,Nphi=96,Na=16,NaK=48,UK=2,fB=1.06,fB2=1.95):
    """checks all hypotheses for the base piece (K,w); returns the data used by the loss recursion"""
    w=tuple(w); n=K+2+2*len(w)
    a1,a2=sorted((fsolve(K,w,-1),fsolve(K,w,1))); half=(a2-a1)/2; a0=(a1+a2)/2
    RB=half*fB; RB2=half*fB2
    # (G1) real interval inside P, and real superset
    p,q=a1+1e-6*half,a2-1e-6*half
    sy=Sys(CB(np.array([p,q]))); X=orbit(sy.a,n)[n]; need((X/sy.y).hi()<1,"G1")
    # (G2) itinerary of the critical value on dB
    ab=circle(a0,RB,64); X=orbit(ab,n); sgn=[None,-1]+[1]*(K)
    for e in w: sgn+= [e,-1]
    for j in range(2,n): need(sgn[j]*X[j].c.real-X[j].r>0,"G2 sign %d"%j)
    alst=(1-sqrt(1+4*a0))/2; Ls=2*log(-2*alst)
    S64=Sys(ab,Ls); gam=float((S64.c-1).hi().max())*OUT; need(gam<.02,"gamma"); eps=2.1*gam*OUT
    # (G3) one zero, and large values on dB and dB2
    for R,bound in ((RB,1+eps),(RB2,Rext)):
        N=256; aa=circle(a0,R,N); Sa=Sys(aa); f=orbit(aa,n)[n]/Sa.y; need(f.lo()>bound,"G3 size %.3f"%bound)
        need(f.r/abs(f.c)<.7,"G3 ball"); dg=np.angle(np.roll(f.c,-1)/f.c); need(abs(dg)<1.5,"G3 step")
        need(abs(dg.sum()/(2*pi)-1)<1e-6,"G3 winding")
    # tori
    ac=circle(a0,RB,Na); a_=CB(ac.c[:,None],np.broadcast_to(ac.r,(Na,))[:,None]); S=Sys(a_,Ls)
    un=circle(0,1,Nphi); un=CB(un.c[None,:],np.broadcast_to(un.r,(Nphi,))[None,:])
    almax=float(S.al.hi().max()); RA=(1.003+.5*RB)*almax; need(Rext*S.y.hi().max()<RA,"Rext y<RA"); need((1+eps)*S.y.hi().max()<RA,"V in A")
    Az=un*RA; Vz=un*(1+eps)*S.y; Vx=un*Rext*S.y
    sA={e:S.sig(Az,e) for e in(1,-1)}; uf=circle(0,1,1500); uf=CB(uf.c[None,:],uf.r[None,:] if uf.r.ndim else np.full((1,1500),float(uf.r))); need(S.sig(uf*RA,1).hi()<RA,"G4 sigma(A) in A")
    need(S.s(Az).relo()>(1+eps)*S.y.hi().max(),"G4 s(A) off V")
    need((S.a.relo().min()>0) and sqrt(S.a.relo().min())>RA*OUT,"G4 sqrt(Re a)>RA")   # Re s(z)>=sqrt(Re a) if Re z>0
    def theta_of(om,infl=0.):
        need((om.imhi()+infl)*OUT<PIL/4,"strip")
        mid=(om.c.real.min()+om.c.real.max())/2; z=CB(om.c-mid,(om.r+infl)*OUT+4*E0*(1+abs(om.c)+abs(mid))); m=float(ctanh_abs(z).max()); need(m<1,"th")
        return 2*m/(1+m*m)*OUT
    # corner lemma data
    d=.25; J0=U+1; ec=un*d; ec1=S.etastep(ec); qc=float((ec1.hi()/d).max()); need(qc<.6,"qc")
    def ecorner(kind):
        g0,z0=S.dy2(ec,kind); g1,z1=S.dy2(ec1,kind); rt=(S.y+z1)/(S.y+z0); mu=4*S.al*S.al
        return float((clog(g0/(g1*mu)*rt*rt,"e")*S.i2c).hi().max())
    Ein,Eout=ecorner("in"),ecorner("out")
    N1,N2=Vz,sA[1]; tails=[]
    for Z in (N1,N2,Vx):
        ej=S.lead(Z,J0); dist=float(ej.hi().max()); need(dist<d,"tail start"); tails.append((ej,dist/d/(1-qc)*OUT))
    # (G5) V disjoint from sigma_u V
    marg=(PIL/4-PIU/2*float((1-S.c.inv()).hi().max()))-1e-11
    def off(om,infl=0.): need((om.imhi()+infl)*OUT<marg,"G5")
    off(S.omhat(S.sig(Vz,1))); off(S.omhat(S.sig(sA[-1],1)))
    for Z in(N1,N2):
        for j in range(J0): off(S.omc(S.lead(Z,j),"out"))
    for ej,tl in tails[:2]: off(S.omc(ej,"out"),tl*Eout)
    # (G6) elements rho_k sigma_u, 1<=k<K
    els=[]; thmax=0.
    ar=np.linspace(a1-1e-6*half,a2+1e-6*half,17)
    sr=Sys(CB(np.array([a1-1e-6*half,a2+1e-6*half]))); need((orbit(sr.a,n)[n]/sr.y).lo()>1,"G1 outer")
    SR=Sys(CB((ar[1:]+ar[:-1])/2,(ar[1:]-ar[:-1])/2*(1+1e-6)+1e-14)); ye=SR.y
    def hull(f):   # real hull over a in P of the interval with end points f(+1), f(-1)
        e=[f(sg) for sg in(1,-1)]
        return max(0.,float(min(x.relo().min() for x in e))),float(max(x.rehi().max() for x in e))
    def rx(z,k):   # rho_k(z)/y for real a, real z (clipped at 0)
        v=SR.x2(z,k)/SR.y2; lo=np.sqrt(np.maximum(v.relo(),0))/OUT; hi=np.sqrt(np.maximum(v.rehi(),0))*OUT
        return CB((lo+hi)/2,(hi-lo)/2*OUT+1e-15*(1+hi))
    for k in range(1,K):
        if k==1:
            for Z in(Vx,N2):
                for j in range(J0): theta_of(S.omc(S.lead(Z if (j or Z is Vx) else S.sig(uf*RA,1),j),'in'))
            for (ej,tl),used in zip(tails,(1,1,0)):
                th=theta_of(S.omc(ej,'in'),tl*Ein)
                if used: thmax=max(thmax,th); els.append(hull(lambda sg:rx(SR.word(sg*SR.al,(-1,)*J0),1))+(-log(th),RADII.index(Rext)))
        else: theta_of(S.om(S.rho(uf*RA,k)))
        def omel(Z,u):
            if k>1: return S.om(S.rho(S.word(Z,u),k))
            j=0
            while j<len(u) and u[j]<0: j+=1
            return S.omc(S.lead(S.word(Z,u[j:]),j),"in")
        for l in range(U+2):
            for u in itertools.product((1,-1),repeat=l):
                if l==U+1:
                    if k==1 and all(e<0 for e in u): continue
                    th=theta_of(omel(Az,u)); els.append(hull(lambda sg:rx(SR.word(sg*SR.al,u),k))+(-log(th),RADII.index(Rext)))
                else: th=theta_of(omel(Vz,u)); els.append(hull(lambda sg:rx(SR.word(sg*ye,u),k))+(-log(th),RADII.index(Rext)))
                thmax=max(thmax,th)
    # (G7) elements of the critical branch
    ac=circle(a0,RB,NaK); aK=CB(ac.c[:,None],np.broadcast_to(ac.r,(NaK,))[:,None]); T=Sys(aK,Ls)
    Ta=un*RA; Tv=un*(1+eps)*T.y; Tx=un*Rext*T.y; omT=lambda z:T.om(T.rho(z,K))
    def supx(Z,u):   # sup |rho_K sigma_u(Z)|/|y| over a in B, as pseudo-hyperbolic diameter in the w-coordinate
        rho=sqrt(float((T.x2(T.word(Z,u),K)/T.y2).hi().max()))*OUT; need(rho<.95,"rho_K")
        rw=tan(atanh(rho)/(1-gam)*OUT)*OUT; need(rw<.97,"rho_K w"); return 2*rw/(1+rw*rw)*OUT
    def item(Z,zr,u,bad):
        th=supx(Z,u)
        try: th=min(th,theta_of(omT(T.word(Z,u))))
        except Fail: need(bad==len(RADII),"direct")
        nonlocal thmax
        thmax=max(thmax,th); els.append(hull(lambda sg:rx(SR.word(sg*zr,u),K))+(-log(th),bad))
    def grade(u):    # index of the largest radius to which rho_K sigma_u is checked to extend
        for q_,R_ in enumerate(RADII):
            if R_>Rext: continue
            try: theta_of(omT(T.word(un*R_*T.y,u))); return q_
            except Fail: pass
        return len(RADII)
    def tree(u,depth,good):
        if not good:
            try: theta_of(omT(T.word(Ta,u))); good=True
            except Fail: pass
        g0=RADII.index(Rext)
        if depth==0: item(Ta,SR.al,u,g0 if good else len(RADII)); return
        item(Tv,ye,u,g0 if good else grade(u))
        for e in(1,-1): tree(u+(e,),depth-1,good)
    for i in range(len(w)+1):
        pre=w[:i]; e=-(-1)**sum(x>0 for x in pre)      # e: the side of sigma_pre(V) with smaller Psi, so rho_K^2>0
        if i<len(w):
            if w[i]==e: continue                       # the critical value lies on the good side, nothing real here
            item(Tv,ye,pre,grade(pre)); tree(pre+(e,),UK,False)
        else: tree(pre+(e,),UK+1,False)
    for i in range(len(w)):   # the round disc |z|<=|y| does not meet sigma_v(V), v a nonempty suffix of w
        z=T.word(Tv,w[i+1:]); need((T.sig(z,1)/T.y).lo()>1,"G7 disc")
    r2=float((T.x2(T.word(Tv,w),K)/T.y2).hi().max()); need(r2<.9,"G7 size"); r=sqrt(r2)*OUT
    need(atanh(r)/(1-gam)<.77,"G7 size w"); rw=tan(atanh(r)/(1-gam)*OUT)*OUT
    # lambda-length with the smallest density d lambda/d a = 2/sqrt(1+4a) of the piece
    len_lam=2*(q-p)/sqrt(1+4*q)*(1-1e-9); out_lam=(sqrt(1+4*(a2+1e-6*half))-sqrt(1+4*(a1-1e-6*half)))*(1+1e-9)
    return dict(K=K,w=w,n=n,p=p,q=q,len=len_lam,out=out_lam,r=r,rw=rw,th=thmax,els=els,gam=gam,Rext=Rext,Ein=Ein,Eout=Eout,qc=qc)

# ---------------- Part 2: table for levels >= 1 ----------------
NR=20; IR=14*NR; rg=np.exp(np.arange(-IR,-NR+1)/NR); NG=20; IG=12*NG; gg=np.exp(np.arange(-IG,-int(.8*NG)+1)/NG)
h=.05; NL=600; jm=160      # l up to 30, L up to 8
UPR=1+1e-12
def theta(g):
    v=2*np.sqrt(g)/(1+g)*UPR; assert np.all(v<.99); return v
def nxt(r,th,l):
    """level change: bounds (r',g') after product exp(-l); ok=False means the lemma is not applied"""
    r,th,P=np.broadcast_arrays(r,th,np.exp(-np.asarray(l,float))*UPR)
    ok=P<=.3; P=np.where(ok,P,.1)
    D0=2*r/(1+r*r); G=(D0+th*P/(1-th))*UPR; ok&=G<.45; G=np.where(ok,G,.1)
    io=np.arctanh(P); ep=4*io/pi; Y=(np.arctanh(G)+io)/(1-ep)*UPR; ok&=Y<.6; Y=np.where(ok,Y,.1)
    gp=np.tanh(Y/np.cos(2*Y))*UPR; Y1=np.arctanh(D0*P)/(1-ep)*UPR; ok&=Y1<.3; Y1=np.where(ok,Y1,.1)
    return ok,np.sqrt(Y1/np.cos(2*Y1))*UPR,gp
def look(T,ok,r1,g1):
    i=np.ceil(np.log(np.maximum(r1,1e-300))*NR-1e-9).astype(int)+IR
    j=np.ceil(np.log(np.maximum(g1,1e-300))*NG-1e-9).astype(int)+IG
    i=np.where(rg[np.clip(i,0,len(rg)-1)]<r1,i+1,i); j=np.where(gg[np.clip(j,0,len(gg)-1)]<g1,j+1,j)  # safe rounding up
    good=ok&(i<len(rg))&(j<len(gg)); v=T[np.clip(i,0,len(rg)-1),np.clip(j,0,len(gg)-1)]
    return np.where(good,v*np.minimum(1,r1/rg[0]*UPR),1.)
def Lpos(g,u):
    D=2*u/(1+u*u); b=D*(1+g); disc=b*b-4*g; pos=(disc>0)&(D>2*np.sqrt(g)/(1+g))
    rho=np.where(pos,2*g/np.maximum(1e-300,b+np.sqrt(np.maximum(disc,0))),1.); d=np.where(pos,2*rho/(1+rho**2),1.)
    return -np.log(np.minimum(d*UPR,theta(g)))
def pmass(nu=4000):
    e=np.linspace(0,1,nu+1); cdf=2*e/(1+e*e); w=np.diff(cdf)*UPR; pm=np.zeros((len(gg),jm))
    for q,g in enumerate(gg):
        j=np.minimum((Lpos(g,e[:-1])/h*(1-1e-12)).astype(int),jm-1); np.add.at(pm[q],j,w)
    return pm
def step(T,PM):        # the operator F
    nr,ng=len(rg),len(gg); H=np.zeros((ng,nr,NL+jm)); th=theta(gg)[:,None]; R=rg[None,:]; c=2*rg[None,:]*UPR
    o,r1,g1=nxt(R,th,NL*h); assert (r1[o]<=rg[0]).all()
    tail=np.where(o,np.minimum(1,c*look(T,o,r1,g1)/(1-np.sqrt(th))*UPR),1.); H[:,:,NL:]=tail[:,:,None]
    assert (PM[:,0]<.999).all(); d=1/(1-PM[:,0])[:,None]*UPR; Q=PM[:,1:,None]
    for l in range(NL-1,-1,-1):
        H[:,:,l]=np.minimum(1,(c*look(T,*nxt(R,th,l*h))+np.matmul(H[:,:,l+1:l+jm],Q)[:,:,0])*d*UPR)
        H[:,:,l]=np.maximum(H[:,:,l],H[:,:,l+1])     # nonincreasing in l by construction
    return H[:,:,0].T,float(H[:,0,:].max())

# ---------------- Part 3: loss of a base piece ----------------
ts=1-np.linspace(1,0,301)**2
def F(t,x): return x/(1-2*t*x+x*x)
def loss(g,T):
    r=g['r']; els=g['els']; NR_=len(RADII); q0=RADII.index(g['Rext'])
    X=np.array(sorted(set([0.,1.]+[min(1,x) for e in els for x in e[:2]]))); mid=(X[1:]+X[:-1])/2
    Lz=np.full(len(mid),9.); ty=np.zeros(len(mid),int)+q0
    for l0,l1,L,b in els:
        m=(mid>l0)&(mid<l1); Lz[m]=np.minimum(Lz[m],L); ty[m]=np.maximum(ty[m],b)
    j=np.minimum((Lz/h*(1-1e-11)).astype(int),jm-1); nt=len(ts)-1; PM=[];CC=[]
    for R in RADII:
        tot=(F(ts,1/R)-F(ts,-1/R))[:-1]
        pos=np.array([F(t,X[1:]/R)-F(t,X[:-1]/R) for t in ts[1:]]); neg=np.array([F(t,-X[:-1]/R)-F(t,-X[1:]/R) for t in ts[:-1]])
        ms=(pos+neg)/tot[:,None]; pm=np.zeros((nt,NR_+1,jm))
        for i in range(len(mid)): pm[:,ty[i],j[i]]+=ms[:,i]
        PM.append(pm*UPR); CC.append((F(ts[1:],r/R)-F(ts[:-1],-r/R))/tot*UPR)
    PM=np.array(PM); CC=np.array(CC)            # radius,t,type,step
    th=g['th']; ph=look(T,*nxt(np.array(g['rw']),np.array(th),np.arange(NL+1)*h))
    if not nxt(np.array(g['rw']),np.array(th),NL*h)[0] or nxt(np.array(g['rw']),np.array(th),NL*h)[1]>rg[0]: return 1.
    jmin=int(-log(th)/h*(1-1e-11)); H=np.zeros((NR_+1,NL+jm)); H[:,NL:]=2*r*ph[NL]/(1-sqrt(th))*UPR
    if jmin==0: return 1.
    for l in range(NL-1,-1,-1):
        H[NR_,l]=min(1,(2*r*ph[l]+H[:,l+jmin].max())*UPR)
        S=(CC*ph[l]+np.einsum('rtyj,yj->rt',PM[:,:,:,1:],H[:,l+1:l+jm]))*UPR
        # items with less than one grid step do not occur (jmin>=1)
        H[:NR_,l]=np.minimum(H[NR_,l],S.max(1)); H[:,l]=np.maximum(np.maximum.accumulate(H[:,l]),H[:,l+1])
    return min(1.,H[q0,0]*(1+1e-9))
def piece(arg):
    K,w,T=arg; msg=""
    for Rx,Na in ((1.6,16),(1.6,48),(1.4,48),(1.25,48)):
        try: g=geometry(K,w,Rext=Rx,Na=Na); break
        except (Fail,AssertionError) as e: g=None; msg=str(e)
    if g is None: return K,w,None,msg
    return K,w,dict(len=g['len'],out=g['out'],r=g['r'],th=g['th'],p=g['p'],q=g['q'],loss=loss(g,T)),""
def ball_tests(n=1500):
    """random points of random balls, exact image from mpmath (50 digits) must lie in the image ball"""
    import mpmath as mp; mp.mp.dps=50; rnd=random.Random(7); bad=0; cnt=0
    def pt(c,r): t=rnd.choice([1,1,rnd.random()]); a=rnd.uniform(0,6.2831853); return mp.mpc(c)+mp.mpf(r)*t*mp.mpf(1-1e-12)*mp.expj(a)
    def inside(z,b): return abs(z-mp.mpc(complex(b.c)))<=mp.mpf(float(b.r))
    for _ in range(n):
        c=complex(rnd.uniform(.01,4),rnd.uniform(-3,3))*10**rnd.choice([0,0,-3,-7,3]); r=c.real*10**rnd.uniform(-17,0)*.999
        c2=complex(rnd.gauss(0,2),rnd.gauss(0,2))*10**rnd.choice([0,0,-6,4]); r2=abs(c2)*10**rnd.uniform(-17,-.01)
        A,B=CB(c,r),CB(c2,r2); x,y=pt(c,r),pt(c2,r2); t=[(x+y,A+B),(x-y,A-B),(x*y,A*B),(1/y,B.inv()),(x/y,A/B)]
        if A.relo()>0: t+=[(mp.sqrt(x),rsqrt(A)),(mp.log(x),clog(A))]
        c3=complex(rnd.uniform(-20,3),rnd.uniform(-3,3)); r3=10**rnd.uniform(-17,-.5); z=pt(c3,r3); t.append((mp.exp(z),cexp(CB(c3,r3))))
        for v,b in t: cnt+=1; bad+=not inside(v,b)
        c4=complex(rnd.uniform(-3,3),rnd.uniform(-.7,.7)); r4=10**rnd.uniform(-17,-1.5)
        cnt+=1; bad+=not abs(mp.tanh(pt(c4,r4)))<=mp.mpf(float(ctanh_abs(CB(c4,r4))))
    return cnt,bad
def words():
    for K in range(2,7):
        for L in range(0,7):
            if K+L<=8 and (K,L) not in SKIP:
                for w in itertools.product((1,-1),repeat=L): yield K,w
SKIP={(2,0),(2,1),(3,0),(5,3),(6,2)}     # pieces without a useful bound, or too short to matter
def main():
    jobs=int(sys.argv[sys.argv.index("--jobs")+1]) if "--jobs" in sys.argv else 1
    t0=time.time(); ok={}
    global E0
    save=E0; E0=4e-16; cnt,bad=ball_tests(); E0=save; cnt2,bad2=ball_tests(300); ok[1]=bad+bad2==0
    print("CLAIM 1: %s  test (not a proof) of the ball arithmetic: %d random enclosures with inflation 4e-16 and %d with the inflation %.0e in use, against 50-digit mpmath: %d violations"%("PASS" if ok[1] else "FAIL",cnt,cnt2,E0,bad+bad2),flush=True)
    T=np.load("loss_table.npy"); PM=pmass()
    mono=(np.diff(T,axis=0)>=0).all() and (np.diff(T,axis=1)>=0).all() and (T>0).all() and (T<=1).all()
    F1,row0=step(T,PM); sup=(F1*(1+1e-9)<=T)|(T==1.); ok[2]=bool(mono and sup.all() and row0<1)
    val=lambda r,g:float(look(T,np.array(True),np.array(r),np.array(g)))
    print("CLAIM 2: %s  loss table is monotone and F(T)<=T in all %d cells. Example: loss<=%.4f for r=0.01, g=0.05"%("PASS" if ok[2] else "FAIL",T.size,val(.01,.05)),flush=True)
    args=[(K,w,T) for K,w in words()]
    if jobs>1:
        import multiprocessing as mp_; pool=mp_.get_context("fork").Pool(jobs); res=pool.imap(piece,args,chunksize=1)
    else: res=map(piece,args)
    A={}; good=[]; failed=[]
    for K,w,d,msg in res:
        a=A.setdefault((K,len(w)),[0,0,0.,0.])
        if d is None: a[1]+=1; failed.append((K,w,msg)); continue
        a[0]+=1; a[2]+=d['len']; a[3]+=d['len']*(1-d['loss']); good.append((K,w,d))
    print("   K |w| pieces unused  length(lambda)  kept(lambda)")
    for k in sorted(A): print("   %d  %d   %4d   %3d     %.6f       %.6f"%(k+tuple(A[k])))
    with open("runs/pieces.csv","w") as f:
        f.write("K,w,a_left,a_right,length_lambda,r,theta,loss_bound\n")
        for K,w,d in good: f.write("%d,%s,%.15f,%.15f,%.6e,%.5f,%.4f,%.5f\n"%(K,''.join('-+'[e>0] for e in w) or '0',d['p'],d['q'],d['len'],d['r'],d['th'],d['loss']))
    iv=sorted((d['p'],d['q']) for _,_,d in good); disj=all(x[1]<y[0] for x,y in zip(iv,iv[1:]))
    ok[3]=len(good)>=150 and disj and all(d['th']<1 for _,_,d in good)
    print("CLAIM 3: %s  hypotheses (G1)-(G7) hold for %d base pieces, pairwise disjoint in a (%d further pieces not used)"%("PASS" if ok[3] else "FAIL",len(good),len(failed)))
    tot=sum(d['len']*(1-d['loss']) for _,_,d in good)*(1-1e-9); lo=1+sqrt(1+4*iv[0][0]); hi=max(1+sqrt(1+4*(d['q']+1e-5*(d['q']-d['p']))) for _,_,d in good)
    ok[4]=tot>=.01 and lo-1e-6>3.92 and hi+1e-9<4
    print("CLAIM 4: %s  measure of stochastic lambda in [3.92,4] >= %.5f >= 1/100 (all pieces lie in %.5f < lambda < %.5f)"%("PASS" if ok[4] else "FAIL",np.floor(tot*1e5)/1e5,np.floor(lo*1e5-.1)/1e5,np.ceil(hi*1e5)/1e5))
    dens=lambda d:np.floor(((1-d['loss'])*d['len']-(d['out']-d['len']))/d['out']*1e4)/1e4   # inside [p,q], in lambda
    b=min(good,key=lambda x:x[2]['loss']); d=b[2]; big=[x for x in good if x[2]['loss']<=.25]; B=max(big,key=lambda x:x[2]['len']); D=B[2]
    ok[5]=dens(d)>=.989 and dens(D)>=.76 and D['len']>2.5e-4
    lam=lambda a:1+sqrt(1+4*a)
    print("CLAIM 5: %s  density: at least %.4f of [%.9f,%.9f] and at least %.4f of [%.9f,%.9f] is stochastic"%("PASS" if ok[5] else "FAIL",dens(d),lam(d['p']),lam(d['q']),dens(D),lam(D['p']),lam(D['q'])))
    # negative controls: each wrong input must be rejected
    nc=[]
    nc.append(("a table 20 percent too small",not bool(((step(T*.8,PM)[0]*(1+1e-9)<=T*.8)|(T==1.)).all())))
    def rejects(**k):
        try: geometry(4,(1,),**k); return False
        except (Fail,AssertionError): return True
    nc.append(("a parameter disc that is too small",rejects(fB=.9)))
    nc.append(("an extension radius beyond the critical value",rejects(Rext=2.2)))
    c=CB(2.,.1); s=rsqrt(c); nc.append(("a ball shrunk by 5 percent",abs(sqrt(1.9)-s.c)>.95*s.r))
    nc.append(("piece next to the period-4 window, K=2 and empty w",piece((2,(),T))[2]['loss']==1.))
    def refuses(f,z,c):
        try: f(np.array([z]),np.array([c])); return False
        except ArithmeticError: return True
    q=1.3+.4j; nc.append(("a root, an exponential and a logarithm with relative error 1e-11",all(refuses(f,q,g(q)*(1+1e-11)) for f,g in((cert_sqrt,np.sqrt),(cert_exp,np.exp),(cert_log,np.log)))))
    neg=all(x for _,x in nc)
    print("NEGATIVE CONTROLS: %s  %s"%("PASS" if neg else "FAIL",", ".join("%s: %s"%(n,"rejected" if x else "ACCEPTED") for n,x in nc)))
    if '--time' in sys.argv: print("time %.0f s"%(time.time()-t0))
    sys.exit(0 if all(ok.values()) and neg else 1)
if __name__=="__main__": main()
