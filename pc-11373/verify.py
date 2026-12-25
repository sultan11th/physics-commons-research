#!/usr/bin/env python3
"""Checker for the counterexamples to the one-zero Neumann cell inequality.
Run from this folder:  python3 -I verify.py      (numpy and scipy, mpmath optional for the self-test of the enclosures)

CLAIM 1  inf R = 0 over smooth Jordan domains (Theorem 1)          PROVED IN proof.md. Here only a floating-point test: limit formula and finite volumes
CLAIM 2  gradient basins of polynomials have inf R = 0 (Theorem 2)   PROVED IN proof.md. Here only a floating-point test: area law along the flow
CLAIM 3  explicit gradient cell with R < 0.037 < rho_* (Theorem 3)   PROVED HERE by interval arithmetic from certificate.json, with Lemma 5 of proof.md
CLAIM 4  the disk is no local minimiser in area distance (Theorem 4) sign of g'(0) PROVED HERE by interval arithmetic, the rest PROVED IN proof.md
CLAIM 5  L(m0,m1,beta) <= 16/m1^4 + m0 + beta m1 (Proposition 2)     PROVED IN proof.md. Here only a floating-point test on random parameters
Negative controls: the same code applied to the disk, and to a tampered polygon, must not certify anything.
"""
import json, math, sys, os
from fractions import Fraction as Fr
import numpy as np

# ---------------------------------------------------------------- interval arithmetic, outward rounded after every operation
dn=lambda x:np.nextafter(x,-np.inf)
up=lambda x:np.nextafter(x,np.inf)
class I:
    __array_priority__=1000
    def __init__(s,lo,hi=None):
        s.lo=np.asarray(lo,float); s.hi=s.lo if hi is None else np.asarray(hi,float)
    def __add__(a,b): b=iv(b); return I(dn(a.lo+b.lo),up(a.hi+b.hi))
    __radd__=__add__
    def __neg__(a): return I(-a.hi,-a.lo)
    def __sub__(a,b): return a+(-iv(b))
    def __rsub__(a,b): return iv(b)+(-a)
    def __mul__(a,b):
        b=iv(b); p=[a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi]
        return I(dn(np.minimum(np.minimum(p[0],p[1]),np.minimum(p[2],p[3]))),up(np.maximum(np.maximum(p[0],p[1]),np.maximum(p[2],p[3]))))
    __rmul__=__mul__
    def inv(a):
        if not (np.all(a.lo>0) or np.all(a.hi<0)): raise ZeroDivisionError("interval contains 0")
        return I(dn(1/a.hi),up(1/a.lo))
    def __truediv__(a,b): return a*iv(b).inv()
    def __rtruediv__(a,b): return iv(b)*a.inv()
    def sq(a):
        h=np.maximum(np.abs(a.lo),np.abs(a.hi)); l=np.where((a.lo<=0)&(a.hi>=0),0.,np.minimum(np.abs(a.lo),np.abs(a.hi)))
        return I(np.maximum(0.,dn(l*l)),up(h*h))
    def abs(a):
        return I(np.where((a.lo<=0)&(a.hi>=0),0.,np.minimum(np.abs(a.lo),np.abs(a.hi))),np.maximum(np.abs(a.lo),np.abs(a.hi)))
    def __getitem__(a,k): return I(a.lo[k],a.hi[k])
def iv(x):
    if isinstance(x,I): return x
    if isinstance(x,Fr):
        f=float(x); l=f if Fr(f)<=x else math.nextafter(f,-math.inf); h=f if Fr(f)>=x else math.nextafter(f,math.inf); return I(l,h)
    if isinstance(x,str): return iv(Fr(x))
    return I(x)                                   # floats and small integers are exact
PI=I(math.pi,math.nextafter(math.pi,4))           # the double math.pi is below pi
def exp_pt(x):
    """enclosure of exp at double points, |x|<=600: Taylor degree 12 at x/2^14, remainder bound, 14 squarings"""
    x=np.asarray(x,float); assert np.all(np.abs(x)<=600)
    y=I(x/16384.)                                 # exact (power of two, no underflow that matters: see the padding below)
    t=I(np.ones_like(x))
    for k in range(12,0,-1): t=1+t*y/float(k)
    # |y|<=0.0367, remainder <= |y|^13/13! * e^|y| < 1e-27, padded generously (also covers underflow of x/16384)
    t=t+I(-1e-25,1e-25)
    for _ in range(14): t=t.sq()
    return t
def exp(a): return I(exp_pt(a.lo).lo,exp_pt(a.hi).hi)
def log(a):
    """enclosure of log for positive intervals (doubles in [1e-250,1e250]): a guess checked with exp"""
    assert np.all(a.lo>=1e-250) and np.all(a.hi<=1e250)
    def side(x,sgn):
        g=np.log(x); d=1e-9*(1+np.abs(g)); y=g+sgn*d
        ok=(exp_pt(y).hi<=x) if sgn<0 else (exp_pt(y).lo>=x)
        assert np.all(ok); return y
    return I(side(a.lo,-1),side(a.hi,1))
def sqrt(a): return I(np.maximum(0,dn(np.sqrt(a.lo))),up(np.sqrt(a.hi)))   # IEEE sqrt is correctly rounded
def cossin(x):
    """cos and sin for intervals inside [-0.01,3.2] of tiny width: Taylor to degree 33, remainder 3.2^34/34! < 1e-21"""
    assert np.all(x.lo>=-0.01) and np.all(x.hi<=3.2)
    y=x*x; c=I(np.ones_like(x.lo)); s=I(np.ones_like(x.lo))
    for k in range(16,0,-1):
        c=1-c*y/float((2*k-1)*(2*k)); s=1-s*y/float((2*k)*(2*k+1))
    e=I(-1e-20,1e-20); return c+e,s*x+e
def rho_star():
    r3=sqrt(I(3.)); d=log(2+r3)*0.5-1/r3; return 1-144*d.sq()
def selftest():
    try: import mpmath as mp
    except Exception: print("  (mpmath not available, enclosure self-test skipped)"); return True
    mp.mp.dps=50; rng=np.random.default_rng(1); ok=True
    x=np.r_[rng.uniform(-600,600,300),rng.uniform(-1,1,200),0.,600.,-600.,1e-300,-1e-300,5e-324,1e-17]; e=exp_pt(x)
    ok&=all(mp.mpf(float(l))<=mp.exp(mp.mpf(float(t)))<=mp.mpf(float(h)) for t,l,h in zip(x,e.lo,e.hi))
    x=np.r_[np.exp(rng.uniform(-570,570,300)),rng.uniform(.5,2,200),1.,1e-250,1e250,1+2.**-52,1-2.**-53]; e=log(I(x))
    ok&=all(mp.mpf(float(l))<=mp.log(mp.mpf(float(t)))<=mp.mpf(float(h)) for t,l,h in zip(x,e.lo,e.hi))
    x=np.r_[rng.uniform(0,3.2,400),0.,3.2,-0.01,1e-300,math.pi,math.pi/2]; c,s=cossin(I(x))
    ok&=all(mp.mpf(float(l))<=mp.cos(mp.mpf(float(t)))<=mp.mpf(float(h)) for t,l,h in zip(x,c.lo,c.hi))
    ok&=all(mp.mpf(float(l))<=mp.sin(mp.mpf(float(t)))<=mp.mpf(float(h)) for t,l,h in zip(x,s.lo,s.hi))
    ok&=bool(mp.mpf(float(PI.lo))<mp.pi<mp.mpf(float(PI.hi)))
    a=rng.uniform(-3,3,(4,400)); A=I(np.minimum(a[0],a[1]),np.maximum(a[0],a[1])); B=I(np.minimum(a[2],a[3]),np.maximum(a[2],a[3]))
    for op in (lambda x,y:x+y,lambda x,y:x-y,lambda x,y:x*y,lambda x,y:x/((y.sq() if isinstance(y,I) else y*y)+1)):
        C=op(A,B)
        for w in (0.,.3,1.):
            p=A.lo+w*(A.hi-A.lo); q=B.lo+(1-w)*(B.hi-B.lo); p=np.clip(p,A.lo,A.hi); q=np.clip(q,B.lo,B.hi)
            ok&=all(mp.mpf(float(l))<=op(mp.mpf(float(t)),mp.mpf(float(u)))<=mp.mpf(float(h)) for t,u,l,h in zip(p,q,C.lo,C.hi))
    r=1-144*(mp.atanh(1/mp.sqrt(3))-1/mp.sqrt(3))**2; R=rho_star(); ok&=bool(mp.mpf(float(R.lo))<=r<=mp.mpf(float(R.hi)))
    # the potential, its gradient and the second-derivative bound, from the formula for f(z) in Cartesian coordinates
    cell=Cell(12,"1/50","1/4","1","97/100","1"); s=np.r_[rng.uniform(-5.5,-.44,60),rng.uniform(-4.2,-3.7,30)]; q=rng.uniform(.05,1,90); U,Gr,Gi,dat=cell.at(s,q)
    def Um(s,q,part=None):
        z=mp.exp(mp.mpf(s)+1j*mp.pi*mp.mpf(q)/12)*mp.expjpi(mp.mpf(1)/12)              # the ray q=0 is z^12<0
        f=z*(1+(50*z)**12)*mp.exp(z**12); v=mp.log(abs(f)*(1-abs(z)**2))-mp.mpf(97)/100*mp.log(abs(1+(4*z)**12))
        g=z*(1/z+12*50**12*z**11/(1+(50*z)**12)+12*z**11-mp.mpf(97)/100*12*4**12*z**11/(1+(4*z)**12)); r2=abs(z)**2
        return v,g.real-2*r2/(1-r2),g.imag
    dl=1e-3; K=cell.K(s+dl,dat,np.full(90,dl))
    for i in range(90):
        v,a,b=Um(s[i],q[i])
        ok&=bool(U.lo[i]<=v<=U.hi[i] and Gr.lo[i]<=a<=Gr.hi[i] and Gi.lo[i]<=b<=Gi.hi[i])
        t=rng.uniform(0,2*math.pi); x,y=.99*dl*math.cos(t),.99*dl*math.sin(t); v2,a2,b2=Um(s[i]+x,mp.mpf(q[i])+12*mp.mpf(y)/mp.pi)
        ok&=bool(mp.hypot(a2-a,b2-b)<=K[i]*dl and abs(v2-v)<=(abs(a)+abs(b)+K[i]*dl/2)*dl)
    return bool(ok)

# ---------------------------------------------------------------- the explicit potential
class Cell:
    """U(s,q) = s + log(1-e^{2s}) + a log|1-Z/P| - b log|1-Z/Q| - c Re Z,  Z = exp(n s) exp(i pi q),  P=rP^n, Q=rQ^n"""
    def __init__(S,n,rP,rQ,a,b,c):
        S.n=n; S.a,S.b,S.c=iv(Fr(a)),iv(Fr(b)),iv(Fr(c)); S.lP=log(iv(Fr(rP))); S.lQ=log(iv(Fr(rQ)))
        S.terms=[(co,lp) for co,lp,x in ((S.a,S.lP,Fr(a)),(-S.b,S.lQ,Fr(b))) if x!=0]
    def at(S,s,q):
        """U and G = U_s - i U_phi at points (s,q doubles), plus data for the second-derivative bound"""
        n=float(S.n); s=I(s); r2=exp(2*s); c,sn=cossin(PI*I(q)); m=2*r2/(1-r2)
        U=s+log(1-r2); Gr=1-m; Gi=I(np.zeros_like(r2.lo)); D=[]
        rho=exp(n*s); U=U-S.c*rho*c; Gr=Gr-S.c*n*rho*c; Gi=Gi-S.c*n*rho*sn
        for co,lp in S.terms:
            z=exp(n*(s-lp)); d=(z*c-1).sq()+(z*sn).sq()     # |Z/P-1|^2
            U=U+co*log(d)*0.5; Gr=Gr+co*n*(z.sq()-z*c)/d; Gi=Gi-co*n*z*sn/d
            D.append((co,z,d))
        return U,Gr,Gi,(rho,D)
    def K(S,s_hi,dat,delta):
        """upper bound for the norm of the Hessian of U (coordinates s, phi) at distance <= delta from the points.  +inf where it fails"""
        n=float(S.n); rho,D=dat; delta=I(delta); g=exp(n*delta); r2=exp(2*I(s_hi)); k=4*r2/(1-r2).sq()+S.c.abs()*n*n*rho*g
        bad=np.zeros(np.shape(rho.lo),bool)
        for co,z,d in D:
            low=sqrt(d)-z*(g-1); b=low.lo<=0; bad|=b
            low=I(np.where(b,1.,low.lo),np.where(b,1.,low.hi)); k=k+co.abs()*n*n*z*g/low.sq()
        return np.where(bad,np.inf,k.hi)

def trapping(cell,V,maxlevel=16):
    """strict inflow dU/dn < 0 on every edge of the polygon V (vertices (s,q) as Fractions), region on the left"""
    s=[v[0] for v in V]; q=[v[1] for v in V]; n=cell.n
    ds=np.array([float(b-a) for a,b in zip(s,s[1:])]); dq=np.array([float(b-a) for a,b in zip(q,q[1:])])   # rounded, padded below
    S0=np.array([float(x) for x in s[:-1]]); Q0=np.array([float(x) for x in q[:-1]])
    e=np.arange(len(ds)); t=np.full(len(e),.5); h=np.full(len(e),.5); total=0
    for level in range(maxlevel+1):
        total+=len(e); cs=S0[e]+t*ds[e]; cq=np.clip(Q0[e]+t*dq[e],0,1)
        DS=I(dn(ds[e]),up(ds[e])); DP=PI*I(dn(dq[e]),up(dq[e]))/float(n)
        ln=sqrt(DS.sq()+DP.sq()); delta=(ln*h).hi+1e-13                      # 1e-13 covers the rounding of the centres
        U,Gr,Gi,dat=cell.at(cs,cq); K=cell.K(cs+delta,dat,delta)
        val=(Gr*DP+Gi*DS).hi                                                  # U_s dphi - U_phi ds, U_phi=-Im G
        with np.errstate(invalid='ignore'): bound=up(val+up(up(K*delta)*ln.hi))
        ok=bound<0
        if ok.all(): return True,total
        e,t,h=e[~ok],t[~ok],h[~ok]/2; e,t,h=np.r_[e,e],np.r_[t-h,t+h],np.r_[h,h]
        if len(e)>2_000_000: break
    return False,total

def simple_polygon(V):
    """exact integer test: the open polygon meets itself only at consecutive vertices, interior vertices have 0<q<=1"""
    X=np.array([int(v[0]*10**9) for v in V],dtype=np.int64); Y=np.array([int(v[1]*10**9) for v in V],dtype=np.int64)
    assert all(Fr(int(x),10**9)==v[0] and Fr(int(y),10**9)==v[1] for x,y,v in zip(X,Y,V))
    assert X.max()-X.min()<4*10**9 and Y.min()>=0 and Y.max()<=10**9           # products stay below 2^63
    if not (Y[0]==0 and Y[-1]==10**9 and (Y[1:-1]>0).all() and (Y[1:-1]<10**9).all()): return False
    m=len(X)-1
    def orient(i,j,k): return np.sign((X[j]-X[i])*(Y[k]-Y[i])-(Y[j]-Y[i])*(X[k]-X[i]))
    if (np.abs(X[1:]-X[:-1])+np.abs(Y[1:]-Y[:-1])==0).any(): return False
    for i in range(m-1):
        if orient(i,i+1,i+2)==0 and ((X[i+1]-X[i])*(X[i+2]-X[i+1])<0 or (Y[i+1]-Y[i])*(Y[i+2]-Y[i+1])<0): return False
        j=np.arange(i+2,m)
        if len(j)==0: continue
        box=(np.maximum(X[j],X[j+1])>=min(X[i],X[i+1]))&(np.minimum(X[j],X[j+1])<=max(X[i],X[i+1]))&(np.maximum(Y[j],Y[j+1])>=min(Y[i],Y[i+1]))&(np.minimum(Y[j],Y[j+1])<=max(Y[i],Y[i+1]))
        j=j[box]
        for k in j:
            if orient(i,i+1,k)*orient(i,i+1,k+1)<=0 and orient(k,k+1,i)*orient(k,k+1,i+1)<=0: return False
    return True

def column_qmin(V,se):
    """lower bound for q on the part of the polygon above each closed column [se_i,se_{i+1}]  (2 = not met)"""
    s=np.array([float(v[0]) for v in V]); q=np.array([float(v[1]) for v in V]); e=1e-12
    out=np.full(len(se)-1,2.)
    for a,b,qa,qb in zip(s,s[1:],q,q[1:]):
        lo,hi=min(a,b),max(a,b); i=max(np.searchsorted(se,lo-e)-1,0); j=min(np.searchsorted(se,hi+e),len(se)-1)
        out[i:j]=np.minimum(out[i:j],min(qa,qb))                               # edges are short, the smaller end is enough
    return np.where(out>1,2.,np.maximum(out-e,0.))

def integral_bound(cell,V,logC,ds=.004,nq=60,s_low=-5.6):
    """upper bound for (1/2pi) int_{Omega+} (C e^U - 1)^2 dA. In the coordinates (m,q), dA/(2 pi) summed over the 2n half sectors is dm dq"""
    st,sc=float(V[0][0]),max(float(v[0]) for v in V)
    ncol=int(math.ceil((sc+1e-9-s_low)/ds)); se=np.linspace(s_low,sc+1e-9,ncol+1)
    qmin=column_qmin(V,se); qmin=np.where(se[:-1]<=st+1e-9,0.,qmin)          # left of the first vertex: the whole angular range
    assert (qmin<=1).all()
    lc=iv(Fr(logC)); total=I(0.)
    # tail s<s_low: 0 < C e^U <= 2 there, so the integrand is at most 1
    r2=exp(2*I(s_low)); eps=(exp(cell.n*(I(s_low)-cell.lP)).hi,exp(cell.n*(I(s_low)-cell.lQ)).hi,exp(I(cell.n*s_low)).hi)
    Uup=I(s_low)+cell.a.abs()*log(1+I(eps[0]))-cell.b.abs()*log(1-I(eps[1]))+cell.c.abs()*I(eps[2])
    assert exp(Uup+lc).hi<=2
    total=total+2*r2/(1-r2)
    k=(np.arange(nq)+.5)/nq
    sm=(se[1:]+se[:-1])/2; w=1-qmin
    S=np.repeat(sm[:,None],nq,1); Q=qmin[:,None]+w[:,None]*k[None,:]
    hs=np.repeat((up(se[1:]-se[:-1])/2+1e-13)[:,None],nq,1); hp=(PI*I(np.repeat((w/(2*nq)+1e-13)[:,None],nq,1))/float(cell.n)).hi
    delta=sqrt(I(hs).sq()+I(hp).sq()).hi
    U,Gr,Gi,dat=cell.at(S,Q); K=cell.K(S+hs,dat,delta); assert np.isfinite(K).all()
    var=Gr.abs()*I(hs)+Gi.abs()*I(hp)+I(K)*I(delta).sq()*0.5
    X=exp(I((U+lc-var).lo,(U+lc+var).hi)); f=(X-1).sq().hi                  # upper bound on each cell
    r2=exp(2*I(se)); m=2*r2/(1-r2); dm=up(m.hi[1:]-m.lo[:-1])
    cellw=up(up(w+1e-15)/nq)
    row=up(f.sum(1)*(1+1e-13)); tot=up((up(up(row*cellw)*dm)).sum()*(1+1e-12))   # sums of positive terms, relative error < 1e-12
    return float(up(total.hi+tot))

def load(p):
    d=json.load(open(p)); V=[(Fr(a),Fr(b)) for a,b in d["polygon"]]
    return Cell(d["n"],d["rP"],d["rQ"],d["a"],d["b"],d["c"]),V,d
def claim_explicit():
    here=os.path.dirname(os.path.abspath(__file__)); cell,V,d=load(os.path.join(here,"certificate.json")); rs=rho_star(); ok=True
    sP=cell.lP
    a=simple_polygon(V); b=float(V[0][0])<sP.lo-1e-6 and max(v[0] for v in V)<0; print("  polygon: %d vertices, simple %s, singular points outside %s"%(len(V),a,b))
    e=V[0][0]==V[1][0] and V[-1][0]==V[-2][0]; print("  first and last edge perpendicular to the axes q=0 and q=1: %s"%e)
    t,cnt=trapping(cell,V); print("  strict inflow dU/dn<0 on all edges: %s (%d pieces)"%(t,cnt))
    R=integral_bound(cell,V,d["logC"]); print("  certified R <= %.6f, rho_* in [%.12f, %.12f]"%(R+5e-7,rs.lo,rs.hi))
    ok=a and b and e and t and R<float(d["claimed_bound"]) and iv(Fr(d["claimed_bound"])).hi<rs.lo
    # negative controls
    disk=Cell(1,"1/50","1/4","0","0","0"); sR=Fr(-5463,10000)                     # slightly beyond log(1/sqrt 3) = -0.549306
    W=[(sR,Fr(k,20)) for k in range(21)]; t0,_=trapping(disk,W)
    old=integral_bound_disk(disk,W); print("  control 1 (disk): inflow %s, bound %.6f, certified below rho_*: %s"%(t0,old,old<rs.lo))
    k=len(V)//2; T=list(V); T[k]=(T[k][0],T[k][1]*Fr(98,100)); t1,_=trapping(cell,T,8); print("  control 2 (one vertex moved): inflow %s"%t1)
    return ok and t0 and not old<rs.lo and not t1
def integral_bound_disk(disk,W):
    c=36*(math.atanh(3**-.5)-3**-.5); return integral_bound(disk,W,"%.12f"%math.log(c))

def flowline_check(d):
    """floating point, independent of the certificate: integrate the separatrix, compute area and R of the cell itself"""
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq
    n=d["n"]; P=float(Fr(d["rP"]))**n; Q=float(Fr(d["rQ"]))**n; a,b,c=(float(Fr(d[k])) for k in "abc"); L=math.pi/n
    def G(s,p):
        z=np.exp(n*(s+1j*p)); r2=np.exp(2*s); return 1-2*r2/(1-r2)-c*n*z+a*n*z/(z-P)-b*n*z/(z-Q)
    def U(s,p):
        z=np.exp(n*(s+1j*p)); return s+np.log1p(-np.exp(2*s))-c*z.real+a*np.log(np.abs(1-z/P))-b*np.log(np.abs(1-z/Q))
    sP=math.log(P)/n; s0=brentq(lambda s:G(s,0.).real,sP-1.5,sP-1e-6); gx,gw=np.polynomial.legendre.leggauss(24)
    def inner(s,p):
        w=(L-p)/2; x=p+w*(gx+1); e=np.exp(U(s,x)); r2=math.exp(2*s); r=4*r2/(1-r2)**2*w; return r*np.array([gw.sum(),gw@e,gw@(e*e)])
    f=lambda t,y:[(g:=G(y[0],y[1])).real,-g.imag,*(inner(y[0],y[1])*g.real)]
    x=s0-8+8*(np.arange(800)+.5)/800; I0=sum(inner(t,0.) for t in x)*.01
    sol=solve_ivp(f,[0,400],[s0,1e-7,*I0],method="LSODA",rtol=1e-9,atol=1e-12)
    T=sol.y[2:,-1]*2*n/(2*math.pi); return T[0],1-T[1]**2/T[2],sol.y[1,-1]/L
def m2_of(m0,m1,b): return m1+(1-m0-b*(m1-m0))/(1-b)
def claim_infimum():
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"src")); import wheel_fv as w
    ok=True; lim,A=w.limit(.001,10,.0005); prev=1
    for N in (32,128,512):
        R,ar,res,M=w.solve(N,.001,10,.0005,2); ok&=abs(ar-1)<1e-6 and R<prev; prev=R; print("  N=%d finite volumes R=%.6f, limit formula %.6f"%(N,R,lim))
    ok&=abs(prev-lim)<1e-4 and lim<.006
    for eps in (Fr(1,100),Fr(1,1000),Fr(1,10**6)):       # exact choice of parameters used at the end of the proof
        m1=Fr(2)
        while 16/m1**4>eps/3: m1*=2
        m0=eps/3; b=min(eps/3/m1,Fr(1,4)); ok&=16/m1**4+m0+b*m1<=eps and m0<m1 and m2_of(m0,m1,b)>m1; 
    l2,_=w.limit(1e-4,30,1e-5); print("  limit formula at m0=1e-4, m1=30, beta=1e-5: %.6f"%l2); return bool(ok and l2<.00042)
def claim_basins():
    d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"certificate.json")))
    A,R,q=flowline_check(d); print("  explicit cell by its own separatrix: area/(2 pi) = %.7f, R = %.6f, end angle q = %.6f"%(A,R,q)); ok=abs(A-1)<1e-5 and R<float(d["claimed_bound"])
    # area law A(T) = 2pi-(2pi-A0) e^{-T} for a polynomial without symmetry, flow of the hyperbolic gradient
    from scipy.integrate import solve_ivp
    pol=np.array([.3-.2j,.5+.1j,-.4j,1.,0.]); dp=np.polyder(pol); K=1024; r=.05
    z0=r*np.exp(2j*np.pi*np.arange(K)/K)
    def Y(t,y):
        z=y[:K]+1j*y[K:]; g=np.conj(np.polyval(dp,z)/np.polyval(pol,z))-2*z/(1-abs(z)**2); g=g*(1-abs(z)**2)**2/4; return np.r_[g.real,g.imag]
    sol=solve_ivp(Y,[0,1.5],np.r_[z0.real,z0.imag],rtol=1e-10,atol=1e-12,t_eval=[0,.5,1.,1.5]); k=np.fft.fftfreq(K,1/K); ar=[]
    for y in sol.y.T:
        z=y[:K]+1j*y[K:]; dz=np.fft.ifft(1j*k*np.fft.fft(z))*2*np.pi/K; ar.append(np.sum((2/(1-abs(z)**2)*np.conj(z)*dz).imag))    # area form = d(2 Im(conj z dz)/(1-|z|^2))
    pr=[2*np.pi-(2*np.pi-ar[0])*math.exp(-t) for t in sol.t]; err=max(abs(a-b) for a,b in zip(ar,pr)); print("  area law along the flow, polynomial without symmetry: max error %.1e"%err)
    return bool(ok and err<1e-6)
def claim_disk():
    """g(mu)=1-J1^2/J2, g'(0) = -2 J1 J1'/J2 + J1^2 J2'/J2^2 with closed forms"""
    r3=sqrt(I(3.)); x=1/r3; lx=-0.5*log(I(3.)); J1=4*(log(2+r3)*0.5-x); J2=iv(Fr(1,9)); X1=2/(3*r3)
    L2=-log(I(3.))/18-iv(Fr(1,36)); L1=I(0.); p=x                                    # L1 = 4 sum_{k>=1} x^{2k+1}(log x/(2k+1) - 1/(2k+1)^2)
    for k in range(1,61): p=p*x*x; L1=L1+4*p*(lx/float(2*k+1)-1/I(float((2*k+1)**2)))
    L1=L1+I(-1e-25,0.)                                                                # tail: 4 (2/123) x^123/(1-1/3) < 1e-25
    d1=X1+L1; d2=X1.sq()+2*L2; g=-2*J1*d1/J2+J1.sq()*d2/J2.sq(); print("  g'(0) in [%.10f, %.10f]"%(g.lo,g.hi))
    from scipy.integrate import quad
    def gg(mu):
        X=lambda m:(m/(m+2))**((1+mu)/2)*2/(m+2); return 1-quad(X,mu,1+mu,epsabs=1e-13)[0]**2/quad(lambda m:X(m)**2,mu,1+mu,epsabs=1e-13)[0]
    mu=1e-6; num=(gg(mu)-gg(0))/mu; print("  difference quotient at mu=1e-6: %.5f (the error is O(sqrt mu)), g(0)=%.10f"%(num,gg(0))); 
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"src")); import wheel_fv as w
    p=(.0005,.02,.01); R=w.solve(256,*p,2)[0]; print("  near-disk wheel (m0,m1,beta)=%s, N=256, finite volumes: R-rho_*=%.5f, area distance to the disk <= %.4f of the cell area"%(p,R-w.RHO,2*(m2_of(*p)-1)))
    return bool(R<w.RHO-.009 and g.hi<-.88 and abs(num-g.lo)<4*math.sqrt(mu) and abs(gg(0)-rho_star().lo)<1e-7)
def claim_bound():
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"src")); import wheel_fv as w
    rng=np.random.default_rng(5); worst=-9
    for _ in range(300):
        m1=math.exp(rng.uniform(-1,4)); m0=min(m1,1)*math.exp(rng.uniform(-7,-.1)); b=min(.49,.9*(1-m0)/m1)*math.exp(rng.uniform(-6,0)); l,A=w.limit(m0,m1,b)
        assert abs(A-1)<1e-9; worst=max(worst,l-(16/m1**4+m0+b*m1))
    print("  300 random parameters, max of L(m0,m1,beta) - bound = %.2e"%worst); return worst<=0
if __name__=="__main__":
    st=selftest(); print("enclosure self-test against 50 digits:",st); res=[]
    FP="[proved in proof.md, floating-point test here]"
    for i,(f,t) in enumerate((
        (claim_infimum,"inf R = 0 over smooth Jordan domains of area 1/2  "+FP),
        (claim_basins,"gradient basins of polynomials: area 1/2 and inf R = 0  "+FP),
        (claim_explicit,"explicit gradient cell of area 1/2 with R < 0.037 < rho_* = 0.05221...  [proved here by interval arithmetic, with Lemma 5]"),
        (claim_disk,"the disk is no local minimiser in area distance  [g'(0) < 0 proved here by interval arithmetic, the rest proved in proof.md]"),
        (claim_bound,"L(m0,m1,beta) <= 16/m1^4 + m0 + beta m1  "+FP)),1):
        ok=bool(f()) and st; res.append(ok); print("CLAIM %d: %s  %s"%(i,"PASS" if ok else "FAIL",t),flush=True)
    sys.exit(0 if all(res) else 1)
