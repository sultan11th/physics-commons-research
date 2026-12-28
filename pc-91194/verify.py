"""Checker for: exactly one marginal launch parameter of the high-spin tippe top.
Run: python3 -I verify.py   (numpy only, one core, about one minute)
Intervals are pairs of doubles, every operation is rounded outward (nextafter). Exact parts use Fractions.
The validated integrator works on the planar system
   da/dq = 0.4 q/p,  dx/dq = a - x - q/p,  p = (x + 0.2 (x^2+q^2)/a)/(1+q),
with Taylor steps, a mean value form and a rotating frame for the error (Lohner method)."""
import math,os,random,sys,time
from fractions import Fraction as Fr
import numpy as np
INF=np.inf
def dn(x): return np.nextafter(x,-INF)
def up(x): return np.nextafter(x,INF)
class I:
    """interval array [lo,hi], every operation rounded outward by one ulp"""
    __slots__=("lo","hi")
    __array_priority__=1000
    def __init__(s,lo,hi=None):
        s.lo=np.asarray(lo,dtype=float); s.hi=s.lo if hi is None else np.asarray(hi,dtype=float)
    def __neg__(s): return I(-s.hi,-s.lo)
    def __add__(s,o):
        o=toI(o); return I(dn(s.lo+o.lo),up(s.hi+o.hi))
    __radd__=__add__
    def __sub__(s,o):
        o=toI(o); return I(dn(s.lo-o.hi),up(s.hi-o.lo))
    def __rsub__(s,o): return toI(o)-s
    def __mul__(s,o):
        o=toI(o)
        a=s.lo*o.lo; b=s.lo*o.hi; c=s.hi*o.lo; d=s.hi*o.hi
        return I(dn(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def inv(s):
        ok=(s.lo>0)|(s.hi<0)
        with np.errstate(all="ignore"):
            return I(np.where(ok,dn(1/s.hi),-INF),np.where(ok,up(1/s.lo),INF))
    def __truediv__(s,o):
        o=toI(o)
        ok=(o.lo>0)|(o.hi<0)
        with np.errstate(all="ignore"):
            a=s.lo/o.lo; b=s.lo/o.hi; c=s.hi/o.lo; d=s.hi/o.hi
            lo=dn(np.minimum(np.minimum(a,b),np.minimum(c,d))); hi=up(np.maximum(np.maximum(a,b),np.maximum(c,d)))
        return I(np.where(ok,lo,-INF),np.where(ok,hi,INF))
    def __rtruediv__(s,o): return toI(o)/s
    def sqr(s):
        a=s.lo*s.lo; b=s.hi*s.hi
        lo=np.where((s.lo<=0)&(s.hi>=0),0.0,dn(np.minimum(a,b)))
        return I(np.maximum(lo,0.0),up(np.maximum(a,b)))
    def mag(s): return np.maximum(np.abs(s.lo),np.abs(s.hi))
    def mid(s): return 0.5*(s.lo+s.hi)
    def __getitem__(s,k): return I(s.lo[k],s.hi[k])
def toI(o): return o if isinstance(o,I) else I(o)
def hull(a,b): return I(np.minimum(a.lo,b.lo),np.maximum(a.hi,b.hi))
def sym(r): return I(-r,r)
def rat(p,q): return I(float(p))/I(float(q))
C02=rat(1,5); C04=rat(2,5)
U=2.0**-52
def conv(F,G,k,j0,j1):
    """enclosure of sum_{j=j0}^{j1} F_j G_{k-j}. F, G are pairs of arrays (order, box)"""
    if j1<j0:
        z=np.zeros(F[0].shape[1:]); return I(z,z)
    fl=F[0][j0:j1+1]; fh=F[1][j0:j1+1]
    e=k-j1-1; sl=slice(k-j0,None if e<0 else e,-1)
    gl=G[0][sl]; gh=G[1][sl]
    a=fl*gl; b=fl*gh; c=fh*gl; d=fh*gh
    lo=np.minimum(np.minimum(a,b),np.minimum(c,d)); hi=np.maximum(np.maximum(a,b),np.maximum(c,d))
    n=j1-j0+1
    err=(2*n+4)*U*np.maximum(np.abs(lo),np.abs(hi)).sum(axis=0)+1e-300
    return I(dn(lo.sum(axis=0)-err),up(hi.sum(axis=0)+err))
def put(F,k,v): F[0][k]=v.lo; F[1][k]=v.hi
def new(N,n): return (np.zeros((N,n)),np.zeros((N,n)))
def series(a0,x0,q,N,var):
    """Taylor coefficients 0..N of a,x (and of the fundamental matrix) at base point q"""
    n=a0.lo.shape[0]
    A,X,S,C,P,G=[new(N+1,n) for _ in range(6)]
    put(A,0,a0); put(X,0,x0); q1=1.0+q; one=I(np.ones(n))
    for k in range(N):
        s=conv(X,X,k,0,k) if k else x0.sqr()
        if k==0: s=s+q.sqr()
        elif k==1: s=s+2.0*q
        elif k==2: s=s+1.0
        put(S,k,s)
        c=(C02*s-conv(C,A,k,0,k-1))/a0; put(C,k,c)
        p=I(X[0][k],X[1][k])+c
        if k: p=p-I(P[0][k-1],P[1][k-1])
        p=p/q1; put(P,k,p)
        if k==0: p0=p
        num=q if k==0 else (one if k==1 else I(np.zeros(n)))
        g=(num-conv(G,P,k,0,k-1))/p0; put(G,k,g)
        put(A,k+1,C04*g/(k+1.0))
        put(X,k+1,(I(A[0][k],A[1][k])-I(X[0][k],X[1][k])-g)/(k+1.0))
    if not var: return A,X,None
    cols=[]
    for col in range(2):
        dA,dX,dC,dP,dG=[new(N+1,n) for _ in range(5)]
        dA[0][0]=dA[1][0]=1.0-col; dX[0][0]=dX[1][0]=col
        for k in range(N):
            s=2.0*conv(X,dX,k,0,k)
            c=(C02*s-conv(C,dA,k,0,k)-conv(dC,A,k,0,k-1))/a0; put(dC,k,c)
            p=I(dX[0][k],dX[1][k])+c
            if k: p=p-I(dP[0][k-1],dP[1][k-1])
            p=p/q1; put(dP,k,p)
            g=-(conv(G,dP,k,0,k)+conv(dG,P,k,0,k-1))/p0; put(dG,k,g)
            put(dA,k+1,C04*g/(k+1.0))
            put(dX,k+1,(I(dA[0][k],dA[1][k])-I(dX[0][k],dX[1][k])-g)/(k+1.0))
        cols.append((dA,dX))
    return A,X,cols
def horner(F,h,N):
    r=I(F[0][N],F[1][N])
    for k in range(N-1,-1,-1): r=r*h+I(F[0][k],F[1][k])
    return r
def pfun(a,x,q): return (x+C02*(x.sqr()+q.sqr())/a)/(1.0+q)
def field(a,x,q):
    g=q/pfun(a,x,q); return C04*g,a-x-g
def mn(a,x,q):
    p=pfun(a,x,q); d=(p.sqr()*(1.0+q))
    n=q*(1.0+C04*x/a)/d; m=C02*q*(x.sqr()+q.sqr())/(a.sqr()*d)
    return m,n
def where(c,a,b): return I(np.where(c,a.lo,b.lo),np.where(c,a.hi,b.hi))
def rough(a,x,q,h):
    """box containing all solutions over [q,q+h] that start in (a,x). returns (W, ok)"""
    H=I(np.zeros_like(h),h); Q=I(q,up(q+h))
    fa,fx=field(a,x,I(q)); wa=a+H*fa; wx=x+H*fx
    ok=np.zeros(h.shape,bool); Ra,Rx=wa,wx
    for it in range(4):
        ra=0.1*(wa.hi-wa.lo)+1e-13*wa.mag(); rx=0.1*(wx.hi-wx.lo)+1e-13*wa.mag()
        ta=where(ok,Ra,I(wa.lo-ra,wa.hi+ra)); tx=where(ok,Rx,I(wx.lo-rx,wx.hi+rx))
        fa,fx=field(ta,tx,Q); na=a+H*fa; nx=x+H*fx
        good=(pfun(ta,tx,Q).lo>0)&(ta.lo>0)&(na.lo>ta.lo)&(na.hi<ta.hi)&(nx.lo>tx.lo)&(nx.hi<tx.hi)
        good&=np.isfinite(na.lo+na.hi+nx.lo+nx.hi)
        # keep the image, it is a tighter enclosure
        Ra=where(good&~ok,na,Ra); Rx=where(good&~ok,nx,Rx)
        ok=ok|good; wa=where(ok,Ra,na); wx=where(ok,Rx,nx)
        if ok.all(): break
    return Ra,Rx,Q,ok
class Tube:
    """sets c + J rho + Q e, |rho|<=rad"""
    def __init__(s,q,c,J,rad,Qm,e): s.q,s.c,s.J,s.rad,s.Qm,s.e=q,c,J,rad,Qm,e
    def take(s,k):
        return Tube(s.q[k],s.c[:,k],s.J[:,k],s.rad[k],s.Qm[:,:,k],[s.e[0][k],s.e[1][k]])
    def box(s):
        R=sym(s.rad); out=[]
        for i in range(2):
            out.append(I(s.c[i])+I(s.J[i])*R+I(s.Qm[i,0])*s.e[0]+I(s.Qm[i,1])*s.e[1])
        return out
def step(T,h,N):
    """one validated step. returns (new tube, box, rough box, ok)"""
    a,x=T.box(); q=T.q
    Wa,Wx,WQ,ok=rough(a,x,q,h)
    if not ok.all(): return None,(a,x),(Wa,Wx),ok
    HI=I(np.zeros_like(h),h); hh=I(h); qq=I(q)
    m,n=mn(Wa,Wx,WQ)
    L=np.maximum(up(up(0.41*m.mag())+up(0.41*n.mag())),up((1.0-m).mag()+(n-1.0).mag()))
    t=up(h*L); ok=ok&(t<0.9)
    if not ok.all(): return None,(a,x),(Wa,Wx),ok
    dl=up(t/dn(1-t))
    RA,RX,Rv=series(Wa,Wx,WQ,N+1,True)
    hp=hh
    for _ in range(N): hp=hp*hh
    # point flow of the centre
    A,X,_=series(I(T.c[0]),I(T.c[1]),qq,N,False)
    ph=[horner(A,hh,N)+hp*I(RA[0][N+1],RA[1][N+1]),horner(X,hh,N)+hp*I(RX[0][N+1],RX[1][N+1])]
    # derivative of the flow on the whole box
    _,_,v=series(a,x,qq,N,True)
    V=[[1.0+sym(dl),sym(dl)],[sym(dl),1.0+sym(dl)]]
    M=[[None,None],[None,None]]
    for i in range(2):
        for j in range(2):
            rem=I(Rv[0][i][0][N+1],Rv[0][i][1][N+1])*V[0][j]+I(Rv[1][i][0][N+1],Rv[1][i][1][N+1])*V[1][j]
            M[i][j]=horner(v[j][i],hh,N)+hp*rem
    Mm=np.array([[M[i][j].mid() for j in range(2)] for i in range(2)])
    c=np.array([ph[0].mid(),ph[1].mid()])
    J=np.array([Mm[i,0]*T.J[0]+Mm[i,1]*T.J[1] for i in range(2)])
    MQ=[[M[i][0]*I(T.Qm[0,j])+M[i][1]*I(T.Qm[1,j]) for j in range(2)] for i in range(2)]
    B=np.array([[MQ[i][j].mid() for j in range(2)] for i in range(2)])
    w0=T.e[0].mag()*np.hypot(B[0,0],B[1,0]); w1=T.e[1].mag()*np.hypot(B[0,1],B[1,1])
    d=np.where(w0>=w1,B[:,0],B[:,1]); nr=np.hypot(d[0],d[1]); cs=d[0]/nr; sn=d[1]/nr
    Qm=np.array([[cs,-sn],[sn,cs]]); det=I(cs).sqr()+I(sn).sqr()
    R=sym(T.rad)
    dd=[(ph[i]-I(c[i]))+(M[i][0]*I(T.J[0])+M[i][1]*I(T.J[1])-I(J[i]))*R for i in range(2)]
    csI,snI=I(cs),I(sn)
    e0=((csI*MQ[0][0]+snI*MQ[1][0])*T.e[0]+(csI*MQ[0][1]+snI*MQ[1][1])*T.e[1]+csI*dd[0]+snI*dd[1])/det
    e1=((csI*MQ[1][0]-snI*MQ[0][0])*T.e[0]+(csI*MQ[1][1]-snI*MQ[0][1])*T.e[1]+csI*dd[1]-snI*dd[0])/det
    z0=I(np.zeros_like(h)); e0=hull(e0,z0); e1=hull(e1,z0)   # keep the centre inside the box
    return Tube(q+h,c,J,T.rad,Qm,[e0,e1]),(a,x),(Wa,Wx,WQ,m,n),ok
class D:
    """first-order jet in r with interval entries"""
    def __init__(s,v,d): s.v,s.d=v,d
    def __add__(s,o): o=toD(o); return D(s.v+o.v,s.d+o.d)
    __radd__=__add__
    def __sub__(s,o): o=toD(o); return D(s.v-o.v,s.d-o.d)
    def __mul__(s,o): o=toD(o); return D(s.v*o.v,s.v*o.d+s.d*o.v)
    __rmul__=__mul__
    def __truediv__(s,o): o=toD(o); w=s.v/o.v; return D(w,(s.d-w*o.d)/o.v)
def toD(o):
    if isinstance(o,D): return o
    o=toI(o); return D(o,I(np.zeros_like(o.lo)))
def dsum(l):
    r=l[0]
    for t in l[1:]: r=r+t
    return r
def start_coeffs(r,N):
    """a=sum a_k q^k (k<=N), x=q sum y_k q^k (k<N), coefficients as jets in r"""
    ir=toD(1.0)/r; ir2=ir*ir
    a=[r+ir]; y=[r]; v=[r]; g=[ir]; E=[(y[0]*y[0]+1.0)*toD(C02)/a[0]]
    for k in range(1,N):
        a.append(g[k-1]*toD(C04/float(k)))
        w=E[k-1]-v[k-1]
        num=a[k]-y[k-1]+w*ir2
        if k>1: num=num+dsum([v[j]*g[k-j] for j in range(1,k)])*ir
        y.append(num/(toD(k+1.0)-ir2)); v.append(y[k]+w)
        g.append((dsum([v[j]*g[k-j] for j in range(1,k+1)])*ir)*toD(-1.0))
        T=dsum([y[j]*y[k-j] for j in range(k+1)])
        E.append((T*toD(C02)-dsum([E[j]*a[k-j] for j in range(k)]))/a[0])
    a.append(g[N-1]*toD(C04/float(N)))
    return a,y
def pmul(f,g):
    r=[None]*(len(f)+len(g)-1)
    for i,s in enumerate(f):
        for j,t in enumerate(g):
            u=s*t; r[i+j]=u if r[i+j] is None else r[i+j]+u
    return r
def padd(f,g,sg=1.0):
    n=max(len(f),len(g)); r=[]
    for i in range(n):
        if i<len(f) and i<len(g): r.append(f[i]+sg*g[i])
        elif i<len(f): r.append(f[i])
        else: r.append(sg*g[i])
    return r
def peval(f,q):
    r=f[-1]
    for c in f[-2::-1]: r=r*q+c
    return r
def start(rlo,rhi,q0,N):
    """validated tube at q0 for all r in [rlo,rhi]. returns (Tube, ok, eps, (A,Y,nu,m) on (0,q0])"""
    n=len(rlo); rc=0.5*(rlo+rhi); rad=np.maximum(up(rhi-rc),up(rc-rlo)); one=I(np.ones(n))
    a,y=start_coeffs(D(I(rlo,rhi),one),N); ac,yc=start_coeffs(D(I(rc),one),N)
    A=[t.v for t in a]; Y=[t.v for t in y]; z=I(np.zeros(n))
    q=I(np.full(n,q0)); QQ=I(np.zeros(n),np.full(n,q0))
    Den=padd(pmul(Y,A),[z]+[C02*t for t in padd(pmul(Y,Y),[one])])
    A1=pmul(A,[one,one])
    Aq=[float(k)*A[k] for k in range(1,N+1)]
    lin=padd(padd([float(k+1)*Y[k] for k in range(N)],A,-1.0),[z]+Y)
    ra=padd(pmul(Aq,Den),[C04*t for t in A1],-1.0); ry=padd(pmul(lin,Den),A1)
    qpow=[I(np.ones(n))]
    for _ in range(4*N): qpow.append(qpow[-1]*q)
    dmin=peval(Den,QQ).lo; ok=dmin>0
    ba=np.zeros(n); by=np.zeros(n)
    for k in range(N,len(ra)): ba=up(ba+(I(ra[k].mag())*qpow[k]).hi)
    for k in range(N,len(ry)): by=up(by+(I(ry[k].mag())*qpow[k]).hi)
    with np.errstate(all="ignore"): ba=up(ba/dmin); by=up(by/dmin)
    eps=2.0*by+4.0*ba*q0/N+1e-18; ea=q0*eps
    AA=peval(A,QQ)+sym(ea); YY=peval(Y,QQ)+sym(eps)
    V=(YY+C02*QQ*(YY.sqr()+1.0)/AA)/(1.0+QQ); d=(1.0+QQ)*V.sqr()
    nu=(1.0+C04*QQ*YY/AA)/d; m=C02*QQ*(YY.sqr()+1.0)/(AA.sqr()*d)
    # strict inward conditions of the start lemma
    ok&=(V.lo>0)&(AA.lo>0)
    ok&=((I(float(N))+1.0+QQ-nu)*eps-(1.0-m).mag()*I(ea)-by).lo>0
    ok&=((I(N+1.0)/q)*ea-C04*(m*ea+nu*eps)-ba).lo>0
    ok&=np.isfinite(eps)
    fa=peval([t.v for t in ac],q); fx=q*peval([t.v for t in yc],q)
    Ja=peval([t.d for t in a],q); Jx=q*peval([t.d for t in y],q)
    c=np.array([fa.mid(),fx.mid()]); J=np.array([Ja.mid(),Jx.mid()]); R=sym(rad)
    e=[fa-I(c[0])+(Ja-I(J[0]))*R+sym(ea),fx-I(c[1])+(Jx-I(J[1]))*R+q*sym(eps)]
    Qm=np.array([[np.ones(n),np.zeros(n)],[np.zeros(n),np.ones(n)]])
    e=[hull(t,z) for t in e]
    for k in range(N): ok&=(ra[k].lo<=0)&(ra[k].hi>=0)&(ry[k].lo<=0)&(ry[k].hi>=0)   # sanity, zero by construction
    return Tube(np.full(n,q0),c,J,rad,Qm,e),ok,eps,(AA,YY,nu,m)
def expup(t):
    """upper bound of exp(t) for 0<=t<=1"""
    t=I(t); s=I(np.ones_like(t.lo)); 
    for k in range(14,0,-1): s=1.0+s*t/float(k)
    # remainder t^15/15! e^t <= 3/15! < 3e-12
    return up(s.hi+3e-12)
def trapZ(a,x,q):
    """hypotheses of Lemma 9 on the whole box. p>0 at q on the true orbits was certified by the step before"""
    K=(a+C04*x).hi; p=pfun(a,x,I(q)).hi; res=np.zeros(q.shape,bool)
    for dq in (0.0625,0.125,0.25,0.5,1.0):
        q1=I(q)+dq
        M=(I(K)+rat(7,20)*q1.sqr()/I(a.lo))*I(expup(np.full(q.shape,up(0.4*dq))))
        gap=I(q)-M*I(p)
        res|=(a.lo>0)&(gap.lo>0)&((2.0*dq*gap/(1.0+q1)-I(p).sqr()).lo>=0)&(p>0)
    return res
def trapG(a,x,q):
    qq=I(q); lim=340.0+rat(2,9)*qq.sqr()*qq+qq.sqr()/3.0
    return ((x-0.5*a).lo>=0)&((a.sqr()-lim).lo>0)
GRID=2.0**20
def choose_h(a,x,q,th,hmax):
    p=np.maximum(pfun(a,x,I(q)).lo,1e-9); n=q/(p*p*(1+q))
    h=np.minimum(np.minimum(th/np.maximum(n,1e-3),0.25*q),hmax)
    return np.maximum(np.floor(h*GRID),1.0)/GRID
def run(rlo,rhi,q0=0.125,N=12,th=0.15,hmax=0.0625,qend=13.0,wmax=3.0,trace=None,maxstep=3000):
    """classify boxes. returns array of 'Z','G','?' and final q"""
    n=len(rlo); res=np.array(["?"]*n); qf=np.zeros(n)
    T,ok,eps,_=start(rlo,rhi,q0,N); idx=np.arange(n)[ok]; T=T.take(ok); cut=np.ones(len(idx))
    for it in range(maxstep):
        if len(idx)==0: break
        a,x=T.box(); z=trapZ(a,x,T.q); g=trapG(a,x,T.q)
        res[idx[z]]="Z"; res[idx[g]]="G"; qf[idx]=T.q
        with np.errstate(all="ignore"):
            bad=~((x.hi-x.lo<wmax)&(a.hi-a.lo<2*wmax)&(pfun(a,x,I(T.q)).lo>0)&(T.q<qend)&(cut>1e-4))
        keep=~(z|g|bad); T=T.take(keep); idx=idx[keep]; cut=cut[keep]
        if len(idx)==0: break
        a,x=a[keep],x[keep]
        h=choose_h(a,x,T.q,th,hmax)*1.0; h=np.maximum(np.floor(h*cut*GRID),1.0)/GRID
        while True:
            T2,b,w,ok=step(T,h,N)
            if T2 is not None: break
            cut=np.where(ok,cut,cut*0.5); alive=cut>1e-4
            h=np.maximum(np.floor(np.where(ok,h,0.5*h)*GRID),1.0)/GRID
            if not alive.all():
                T=T.take(alive); idx=idx[alive]; h=h[alive]; cut=cut[alive]
                if len(idx)==0: break
        if len(idx)==0: break
        cut=np.minimum(1.0,cut*1.5); T=T2
        if trace is not None: trace.append((T,b,w))
    return res,qf,eps
# ---------------------------------------------------------------- window
def end_bound(F,u,h,side):
    """bound at q+h for y'=F(y), y(q)=u, F an interval function. side=+1 upper, -1 lower"""
    r=1e-9+2*h*float(F(I(u)).mag())
    for _ in range(40):
        f=F(I(dn(u-r),up(u+r))); inc=I(0.0,h)*f
        if inc.lo>-r and inc.hi<r:
            z=I(u)+I(h)*f; return float(z.hi) if side>0 else float(z.lo)
        r*=1.5
    raise ValueError("no enclosure")
def window(rlo,rhi,Q,q0=0.0625,N=20,NT=12,th=0.08,hmax=2.0**-7):
    """two orbits r1<r2 in [rlo,rhi]. encloses a,x at Q and the ratio (a2-a1)/(x2-x1) at Q"""
    T,ok,_,(AA,YY,nu,m)=start(np.array([rlo]),np.array([rhi]),q0,N)
    if not ok.all(): return None
    QQ=I(0.0,q0); r=I(rlo,rhi); eta0=1.0/(1.0-1.0/r.sqr()); e1,e2=0.9,1.1
    rhs=lambda e:(1.0-m)-e*(1.0+QQ+C04*m*QQ-nu)+C04*nu*QQ*e*e
    if not (eta0.lo>e1 and eta0.hi<e2 and rhs(I(e1)).lo.min()>0 and rhs(I(e2)).hi.max()<0): return None
    lo=float((I(q0)*e1).lo); hi=float((I(q0)*e2).hi); chart="tau"; steps=0; xmin=np.inf
    while T.q[0]<Q:
        a,x=T.box(); h=np.minimum(choose_h(a,x,T.q,th,hmax),Q-T.q)
        T2,_,w,ok=step(T,h,NT)
        if T2 is None: return None
        mm,nn=w[3][0],w[4][0]; hf=float(h[0])
        if chart=="tau" and lo>1.0:                 # tau>0, so both differences are positive here
            lo,hi=float((1.0/I(hi)).lo),float((1.0/I(lo)).hi); chart="sigma"
        if chart=="tau": F=lambda t:(1.0-mm)+(nn-1.0-C04*mm)*t+C04*nn*t.sqr()
        else: F=lambda t:-(C04*nn)-(1.0-mm)*t.sqr()+(1.0+C04*mm-nn)*t
        lo,hi=end_bound(F,lo,hf,-1),end_bound(F,hi,hf,1)
        if chart=="tau" and lo<=0: return None
        T=T2; steps+=1
    a,x=T.box()
    return dict(a=a[0],x=x[0],p=pfun(a,x,I(T.q))[0],lo=lo,hi=hi,chart=chart,steps=steps)
# ---------------------------------------------------------------- exact algebra (Fractions)
def rnd(R,a=-9,b=9): return Fr(R.randint(a*7,b*7),R.randint(3,11))
def algebra(R,bad=False):
    """identities of Section 1 of proof.md at one random rational state, with zero tolerance"""
    l,In=Fr(1,5),Fr(4,25)
    cr=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
    dot=lambda a,b:sum(s*t for s,t in zip(a,b))
    J=lambda a:(-a[1],a[0]); br=lambda a,b:a[0]*b[1]-a[1]*b[0]
    e=Fr(1,R.randint(20,90)); de=e*e                       # e = sqrt(delta)
    s,t=Fr(R.randint(1,9),60),Fr(R.randint(1,9),60); k=1+s*s+t*t
    u=(2*s/k,2*t/k,(2-k)/k); X=(u[0]/e,u[1]/e); Uz=u[2]
    W=(rnd(R),rnd(R)); V=(rnd(R),rnd(R)); w=rnd(R)
    om=(W[0]/e,W[1]/e,w/de); v=(V[0]/e,V[1]/e,Fr(0))
    b=(l*u[0],l*u[1],l*u[2]-1); wb=cr(om,b); vA=(v[0]+wb[0],v[1]+wb[1],Fr(0))
    G=tuple(Fr(25,4)*g for g in cr(b,(-vA[0],-vA[1],Fr(1))))
    D_=1+l*cr(G,u)[2]; N=(1-l*cr(om,cr(om,u))[2])/D_
    ud=cr(om,u); vd=(-N*vA[0],-N*vA[1]); omd=tuple(N*g for g in G)
    d=1-l*Uz; S=tuple(V[i]+J((d*W[0]+l*w*X[0],d*W[1]+l*w*X[1]))[i] for i in range(2))
    Rv=tuple(l/In*(d*J(S)[i]-de*l*J(X)[i]) for i in range(2)); p=de*N/l
    if bad: Rv=tuple(l/In*(d*J(S)[i]) for i in range(2))   # negative control: torque of the normal force dropped
    Xd=J((w*X[0]-Uz*W[0],w*X[1]-Uz*W[1])); Wd=tuple(p*c for c in Rv)
    ok=all(de*ud[i]/e==Xd[i] and de*omd[i]*e==Wd[i] and de*vd[i]*e==-l*p*S[i] for i in range(2))
    ok&=de*omd[2]*de==-de*l*l/In*p*br(X,S)
    a=l*dot(X,X); x=-dot(X,W); q=br(X,W); C=dot(W,W)
    ok&=C==l*(x*x+q*q)/a and de*ud[2]==-de*q
    ok&=2*l*dot(X,Xd)==2*l*Uz*q and -dot(Xd,W)-dot(X,Wd)==-w*q-p*dot(X,Rv)
    qd=br(Xd,W)+br(X,Wd); ok&=qd==Uz*C+w*x+p*br(X,Rv) and p==5*de+qd
    ok&=D_==1-br(X,Rv) and p*D_==5*de+Uz*C+w*x
    E=tuple(V[i]-l*J(W)[i] for i in range(2)); Ed=tuple(-l*p*S[i]-l*J(Wd)[i] for i in range(2))
    ok&=all(Ed[i]==l*p*(Fr(1,4)*(1-Uz)*S[i]-Fr(1,4)*de*X[i]) for i in range(2))
    ok&=all(Rv[i]==Fr(5,4)*(d*(J(E)[i]-(d+l)*W[i]-l*w*X[i])-de*l*J(X)[i]) for i in range(2))
    return ok
class Ju:
    """exact first-order jets in several variables"""
    def __init__(s,v,d): s.v,s.d=Fr(v),d
    def _c(s,o): return o if isinstance(o,Ju) else Ju(o,[Fr(0)]*len(s.d))
    def __add__(s,o): o=s._c(o); return Ju(s.v+o.v,[a+b for a,b in zip(s.d,o.d)])
    __radd__=__add__
    def __mul__(s,o): o=s._c(o); return Ju(s.v*o.v,[s.v*b+a*o.v for a,b in zip(s.d,o.d)])
    __rmul__=__mul__
    def __sub__(s,o): return s+s._c(o)*Fr(-1)
    def __truediv__(s,o): o=s._c(o); w=s.v/o.v; return Ju(w,[(a-w*b)/o.v for a,b in zip(s.d,o.d)])
def reduced_algebra(R):
    """identities (R1) to (R4) of proof.md at one random rational point (a,x,q)"""
    a,q=abs(rnd(R))+1,abs(rnd(R))+Fr(1,3); x=rnd(R)
    A,X,Q=[Ju(z,[Fr(int(i==j)) for j in range(3)]) for i,z in enumerate((a,x,q))]
    C=(X*X+Q*Q)*Fr(1,5)/A; P=(X+C)/(Q+1)
    if P.v==0: return True
    G=Q/P; p,g=P.v,G.v; f=(Fr(2,5)*q,p*(a-x)-q,p)          # the reduced field in time s
    Ds=lambda Y:sum(s*t for s,t in zip(Y.d,f))
    ok=Ds(C)==2*p*(x/5-C.v)
    ok&=(1+q)*Ds(P)/p==a+Fr(7,5)*x-g-(2*q+3)*p
    n=q*(1+Fr(2,5)*x/a)/(p*p*(1+q)); m=Fr(1,5)*q*(x*x+q*q)/(a*a*p*p*(1+q))
    ok&=G.d[0]==m and G.d[1]==-n
    al,xi=rnd(R),rnd(R); ald=Fr(2,5)*(m*al-n*xi); xid=al-xi-m*al+n*xi; DD=al+xi
    ok&=ald+xid==(Fr(3,5)*n-1)*DD+al*(2-Fr(3,5)*(m+n))
    return ok
def poly_pos(c,q0,L,den=16):
    """proves c0+c1 q+c2 q^2+c3 q^3 > 0 for all q >= q0 > 0 (c3>0). exact"""
    c=[Fr(z) for z in c]; q=Fr(q0); st=Fr(1,den)
    while q<L:
        lo=sum(z*(q if z>0 else q+st)**k for k,z in enumerate(c))
        if lo<=0: return False
        q+=st
    return c[3]>0 and c[3]*Fr(L)**3>sum(-z*Fr(L)**k for k,z in enumerate(c[:3]) if z<0)
# ---------------------------------------------------------------- box list
def load(fn):
    out=[]
    for line in open(fn):
        l,h,s=line.split(); out.append((float.fromhex(l),float.fromhex(h),s))
    return out
def kap(r): return Fr(r)+1/Fr(r)
def chain(bx,first,last):
    return bx[0][0]<=first and bx[-1][1]>=last and all(b[0]<b[1] for b in bx) and all(bx[i][1]==bx[i+1][0] for i in range(len(bx)-1))
def labels(bx,**kw):
    r,_,_=run(np.array([b[0] for b in bx]),np.array([b[1] for b in bx]),q0=0.0625,**kw); return "".join(r)
def rbox(k):
    """float interval containing r(k), k an exact fraction"""
    r=(float(k)+math.sqrt(float(k*k-4)))/2; lo,hi=r*(1-4e-16),r*(1+4e-16)
    assert kap(lo)<k<kap(hi); return lo,hi
def say(n,ok,txt):
    print("CLAIM %s: %s  %s"%(n,"PASS" if ok else "FAIL",txt),flush=True); return ok
def main():
    np.seterr(all="ignore"); t0=time.time(); R=random.Random(20261227); good=True
    here=os.path.dirname(os.path.abspath(__file__)); bx=load(os.path.join(here,"certificate_boxes.txt"))
    Q=Fr(17,2); aQ=Fr(317,10)
    # claim 1
    c1=all(algebra(R) for _ in range(60)) and all(reduced_algebra(R) for _ in range(200))
    good&=say(1,c1,"the exact identities behind the reduction to the planar system hold at 260 random rational states (the limit argument itself is proved in proof.md, Sections 1 to 3)")
    # claims 2 and 3
    Z=[b for b in bx if b[2]=="Z"]; G=[b for b in bx if b[2]=="G"]
    lab=labels(bx,N=12,th=0.2); want="".join(b[2] for b in bx); t1=time.time()
    r1,r2=Z[-1][1],G[0][0]
    z=chain(Z,1.0,r1) and all(s=="Z" for s,b in zip(lab,bx) if b[2]=="Z") and kap(r1)>Fr("5.45663658")
    good&=say(2,z,"%d parameter boxes cover 2 < kappa <= 5.45663658 and each one is certified to reach p = 0"%len(Z))
    g=chain(G,r2,G[-1][1]) and kap(G[-1][1])>64 and kap(r2)<Fr("5.45663678") and all(s=="G" for s,b in zip(lab,bx) if b[2]=="G")
    # analytic part, kappa >= 64: numbers used in Lemma 8
    g&=Fr(9,10)*(1-Fr(3,8))>Fr(1,2) and Fr(1,10)*64**2*Fr(1,2)*Fr(1,2)>Fr(7,5) and 64**2>341
    good&=say(3,g,"%d parameter boxes cover 5.45663678 <= kappa <= 64 and each one is certified to enter the growth region (kappa >= 64 is Lemma 8 of proof.md)"%len(G))
    # claim 4: window
    rK=0.5*(r1+r2); w1,w2=rK-1e-7,rK+1e-7; d=window(w1,w2,8.5)
    c4=d is not None and w1<r1<r2<w2 and d["chart"]=="sigma" and d["lo"]>-0.49 and d["hi"]<-0.44 and d["a"].lo>float(aQ)
    if d:
        fl=lambda t:math.floor(t*1e3-1e-6)/1e3; ce=lambda t:math.ceil(t*1e3+1e-6)/1e3
        print("   window at q = 17/2, rounded outward: a in [%.3f, %.3f], x in [%.3f, %.3f], ratio in [%.3f, %.3f], %d steps"%(fl(d["a"].lo),ce(d["a"].hi),fl(d["x"].lo),ce(d["x"].hi),fl(d["lo"]),ce(d["hi"]),d["steps"]))
    good&=say(4,c4,"for any two parameters in the window the ratio (a2-a1)/(x2-x1) at q = 17/2 lies in (-0.49, -0.44), x2 > x1, and a > 31.7")
    # claim 5: tail inequalities for q >= 17/2
    s0=aQ**2-Fr(2,9)*Q**3-Q**2/3; S=[s0,0,Fr(1,3),Fr(2,9)]; L=(Fr(9,10),Fr(123,50))
    c5=poly_pos([S[0],0,S[2]-Fr(25,4),S[3]],Q,60)
    c5&=poly_pos([S[0]-L[0]**2,-2*L[0]*L[1],S[2]-L[1]**2,S[3]],Q,60)
    # L^2-(2.3q+0.8)L-(0.35q^2+0.14q+0.07) has positive coefficients
    c5&=min(L[0]**2-Fr(4,5)*L[0]-Fr(7,100),2*L[0]*L[1]-Fr(23,10)*L[0]-Fr(4,5)*L[1]-Fr(7,50),L[1]**2-Fr(23,10)*L[1]-Fr(7,20))>0 and 2*L[1]>Fr(23,10) and 2*L[0]>Fr(4,5)
    c5&=4*Q/(1+Q)>Fr(10,3) and Fr(3,5)*4*Q/(1+Q)-1>Fr(11,10)
    # growth region: 4.8q(1+q) < (2/9)q^3+q^2/3+340, and with 4 in place of 340 for q>=22
    c5&=poly_pos([340,-Fr(24,5),Fr(1,3)-Fr(24,5),Fr(2,9)],Fr(1,1000),60,64) and poly_pos([4,-Fr(24,5),Fr(1,3)-Fr(24,5),Fr(2,9)],22,60)
    good&=say(5,c5,"the polynomial inequalities of the tail and growth lemmas hold for every q in their ranges (exact arithmetic)")
    # claim 6: value
    ka,kb=Fr("5.45663667718"),Fr("5.45663667720"); A,B=rbox(ka),rbox(kb)
    l6="".join(run(np.array([A[0],B[0]]),np.array([A[1],B[1]]),q0=0.0625,N=20,th=0.1,hmax=2.0**-6)[0])
    c6=l6=="ZG" and kap(w1)<ka<kb<kap(w2)
    good&=say(6,c6,"kappa = 5.45663667718 is certified to lose contact and kappa = 5.45663667720 to grow, both inside the window of claim 4")
    # negative controls
    n1=not all(algebra(R,True) for _ in range(5))
    rr=lambda k:(k+math.sqrt(k*k-4))/2
    ctl=labels([(rr(5.0),rr(5.0)+1e-6,"G"),(rr(6.0),rr(6.0)+1e-6,"Z"),(rK-1e-3,rK+1e-3,"Z")],N=12,th=0.2)
    n2=ctl[0]!="G" and ctl[1]!="Z" and ctl[2]=="?"
    n3=not chain(Z[:50]+Z[51:],1.0,r1)
    e=window(w1,w2,4.0); n4=e is not None and not (e["chart"]=="sigma" and e["hi"]<0)
    n5=not poly_pos([4,-Fr(24,5),Fr(1,3)-Fr(24,5),Fr(2,9)],15,60)
    one=np.ones(1); n6=not trapZ(I(-2*one,-one),I(one),one)[0]   # a<0 is outside Lemma 9
    ctlok=n1 and n2 and n3 and n4 and n5 and n6
    print("NEGATIVE CONTROLS: %s  dropped torque term %s, wrong labels and a box across the threshold %s (%s), list with a gap %s, window stopped at q = 4 %s, growth inequality from q = 15 %s, zero trap with negative a %s (True = rejected)"%("PASS" if ctlok else "FAIL",n1,n2,ctl,n3,n4,n5,n6))
    good&=ctlok
    print("ALL CHECKS PASS" if good else "SOME CHECK FAILED"); print("time %.0f s"%(time.time()-t0),file=sys.stderr)
    return 0 if good else 1
if __name__=="__main__": sys.exit(main())
