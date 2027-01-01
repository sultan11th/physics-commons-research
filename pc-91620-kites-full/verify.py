"""Checker for: every strictly concave axisymmetric four-body kite is spectrally unstable for every eccentricity 7/8<e<1.
Run: python3 -I verify.py            (inside this folder, needs numpy, scipy, mpmath, the certificates and the log in runs/)
     python3 -I verify.py full       claims 1 to 3 without sampling (about nine minutes)
     python3 -I verify.py 3 4        only the named claims
     python3 -I verify.py lines A B  the numpy test of the lines A..B-1 of exceptional_boxes.txt
Claims 1 to 4 are finite checks used by the proof in proof.md. Claims 5 and 6 are tests of the programs.
The default run repeats claim 2 and the numerical part of claim 4 on a sample. The complete checks are described in README.md.
Interval arithmetic: class IV rounds every operation outward. Taylor models: class TM keeps a remainder radius.
The matrix check (function items2) uses floating point with the explicit allowance derived in proof.md, section 4."""
import os
for v_ in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ.setdefault(v_,'1')
import sys,time,json,zlib,base64,math,re
from math import comb
from fractions import Fraction
import numpy as np,mpmath
from scipy.integrate import solve_ivp

# =====================================================================================================================
# PART 1. The stiffness matrix R=diag(A,B) of the kite with parameters (x,t)
# =====================================================================================================================

"""R in quotient coordinates; generic arithmetic (works for floats/arrays/jets). returns nested lists R[s][i][j], s=0 even, 1 odd"""
def geom(x,t,sqrt=np.sqrt,K=np.sqrt(3.)):
    r=sqrt(1+x*x);b=K+t*(x+r-K);h=sqrt(1+b*b);d=b-x
    mt=2*b*d*d*(b+K)*(h*h+2*h+4)/((h+2)*8*h*h*h)*(r*r*r)/(r*r+r*d+d*d)*t   # m*(1-t)
    n=2*x*d*d*(1/(r*r*r)-.125)/(1-d*d*d/(h*h*h))
    return r,b,h,d,mt,n
def Rq(x,t,sqrt=np.sqrt,K=np.sqrt(3.)):
    r,b,h,d,mt,n=geom(x,t,sqrt,K);l=1-t   # multiply numerator and denominator by (1-t)
    r2=r*r;h2=h*h;r3=1/(r2*r);h3=1/(h2*h);d3=1/(d*d*d);nl=n*l
    inv=1/(mt*r3+nl*h3+l*.25);out=[]
    for s in (1,-1):
        c=.5+1.5*s;px=(x*x-1)/r2;pb=(b*b-1)/h2
        R00=1+inv*(nl*d3*c+l*(1+3*s*px)*r3+mt*r3*(.5+1.5*s*px-3*s*x*x/r2))
        R01=inv*nl*(h3*(.5+1.5*s*pb-3*s*b*x/h2)-d3*c)
        R10=inv*mt*(r3*(.5+1.5*s*px-3*s*x*b/r2)-d3*c)
        R11=1+inv*(mt*d3*c+l*(1+3*s*pb)*h3+nl*h3*(.5+1.5*s*pb-3*s*b*b/h2))
        out.append([[R00,R01],[R10,R11]])
    return out
def Rmat(x,t):
    x=np.asarray(x,float);t=np.asarray(t,float);o=Rq(x,t);R=np.zeros(np.broadcast(x,t).shape+(4,4))
    for s in (0,1):
        for i in (0,1):
            for j in (0,1):R[...,2*s+i,2*s+j]=o[s][i][j]
    return R

# =====================================================================================================================
# PART 2. Floating point generator of the quadratic forms (candidates only, nothing here is trusted)
# =====================================================================================================================

"""3D patch generator: Q(phi; x,t,u), u = level coordinate. same phi nodes for all levels, no substeps"""
CEN=.7;S2=np.sqrt(2.);J2=np.kron(np.array([[0.,-1.],[1,0]]),np.eye(2))
tr=lambda a:np.swapaxes(a,-1,-2)
def sym(a):return a+tr(a)
def absm(E):
    w,V=np.linalg.eigh(E);return (V*abs(w)[...,None,:])@tr(V)
def phidot(phi,rho):
    c,s=np.cos(phi),np.sin(phi);r=CEN+rho*c;h=-rho*s;return (-(1-r*r-h*h/2)*c-(r*h/2)*s)/rho
def rho_level(F,phi):
    """F=r^2(2-r^2-h^2) decreasing outward on the ray; bisection. F may be array (lev,1)"""
    F=np.asarray(F,float)[...,None];c,s=np.cos(phi),np.sin(phi);lo=0*F*c;b=CEN*c;hi=lo+np.minimum(-b+np.sqrt(b*b+2-CEN**2),np.where(c<0,CEN/np.maximum(-c,1e-300),np.inf))
    for _ in range(60):
        m=(lo+hi)/2;r=CEN+m*c;h=m*s;g=r*r*(2-r*r-h*h)>F;lo=np.where(g,m,lo);hi=np.where(g,hi,m)
    return (lo+hi)/2
GX,GW=np.polynomial.legendre.leggauss(6);GX=(GX+1)/2;GW=GW/2
def mknodes(F,dph,dtm):
    pc=np.arctan2(S2,-CEN);out=[]
    for lo,hi in ((0,pc),(pc,np.pi)):
        p=np.linspace(lo,hi,3001);rho=rho_level(F,p);d=1/dph+1/(dtm*phidot(p,rho))
        C=np.concatenate([[0],np.cumsum((d[1:]+d[:-1])/2*np.diff(p))]);n=int(np.ceil(C[-1]));out.append(np.interp(np.linspace(0,C[-1],n+1),C,p))
    half=np.concatenate([out[0],out[1][1:]]);return np.concatenate([half,2*np.pi-half[-2:0:-1]])
class Orb:
    """orbits at levels F (array m) on phi nodes: arrays (n+1,m)"""
    def __init__(s,F,phi):
        F=np.atleast_1d(np.asarray(F,float));p=np.append(phi,2*np.pi);s.n=len(phi);s.phi=p;s.F=F
        s.rho=rho_level(F,p).T;s.r=CEN+s.rho*np.cos(p)[:,None];s.h=-s.rho*np.sin(p)[:,None]
        dp=np.diff(p);s.dt=np.zeros((s.n,len(F)));
        q=(p[:-1,None]+dp[:,None]*GX).ravel();rq=rho_level(F,q);v=1/phidot(q,rq);s.dt=((v.reshape(len(F),s.n,6)*GW).sum(-1)*dp).T
        # half-time point by one RK4 half step from node j
        f=lambda y:(y[0]*y[1]/2,1-y[0]**2-y[1]**2/2)
        def step(y,d):
            k1=f(y);k2=f((y[0]+d/2*k1[0],y[1]+d/2*k1[1]));k3=f((y[0]+d/2*k2[0],y[1]+d/2*k2[1]));k4=f((y[0]+d*k3[0],y[1]+d*k3[1]))
            return tuple(y[i]+d/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]) for i in (0,1))
        s.rm,s.hm=step((s.r[:-1],s.h[:-1]),s.dt/2);s.pd=phidot(p[:,None],s.rho)
def Lm(R,r,h):
    r=np.asarray(r)[...,None,None];h=np.asarray(h)[...,None,None];c0=3*h*h/16-.25-.75*r*r;sh=np.broadcast_shapes(R.shape[:-2],r.shape[:-2])
    L=np.zeros(sh+(8,8));L[...,:4,:4]=-r*J2;L[...,4:,4:]=-r*J2;L[...,:4,4:]=np.eye(4);L[...,4:,:4]=R+c0*np.eye(4);return L
def trans(R,o):
    """R batch (1 or m, b,4,4); orbit quantities get shape (m,1)"""
    A=[];I=np.eye(8)
    for j in range(o.n):
        f=lambda v:v[:,None]
        L0=Lm(R,f(o.r[j]),f(o.h[j]));L1=Lm(R,f(o.r[j+1]),f(o.h[j+1]));Lh=Lm(R,f(o.rm[j]),f(o.hm[j]));d=f(o.dt[j])[...,None,None]
        # 4th order Magnus with commutator + scaled Taylor
        W=d/6*(L0+4*Lh+L1)-d*d/12*(L0@L1-L1@L0);W2=W@W;W3=W2@W;A.append(I+W+W2/2+W3/6+W2@W2/24+W2@W3/120+W3@W3/720)
    return A
def split(A,k,U,S,loops):
    n=len(A);Ai=[np.linalg.inv(a) for a in A];Us=[0]*(n+1);Ru=[0]*n;Ss=[0]*(n+1);Rs=[0]*n;sh=A[0].shape[:-2]
    U=np.broadcast_to(U,sh+U.shape[-2:]);S=np.broadcast_to(S,sh+S.shape[-2:])
    for l in range(loops):
        for j in range(n):Us[j]=U;U,Ru[j]=np.linalg.qr(A[j]@U)
        for j in range(n-1,-1,-1):Ss[j+1]=S;S,Rs[j]=np.linalg.qr(Ai[j]@S)
        Ss[0]=S;Us[n]=U
    return Us,Ru,Ss,Rs
class Lyap:
    """prepared periodic Lyapunov solver in the split frames"""
    def __init__(s,o,k,sp,lam):
        s.o=o;n=o.n;s.n=n;s.k=k;Us,Ru,Ss,Rs=sp;s.lam=lam;sh=Us[0].shape[:-2];s.sh=sh
        s.TT=[np.concatenate([Us[j],Ss[j]],-1) for j in range(n)];s.Ti=[np.linalg.inv(x) for x in s.TT]
        s.dt=[o.dt[j][:,None,None,None] for j in range(n)]
        ex=[np.exp((lam[j]+lam[j+1])*s.dt[j]/2) for j in range(n)]
        s.Ri=[np.linalg.inv(x)*ex[j] for j,x in enumerate(Ru)];s.Rsi=[np.linalg.inv(x)/ex[j] for j,x in enumerate(Rs)]
        s.OU=tr(Us[0])@Us[n];s.OS=tr(Ss[n])@Ss[0]
        P=np.broadcast_to(np.eye(k),sh+(k,k));PS=np.broadcast_to(np.eye(8-k),sh+(8-k,8-k))
        for j in range(n):P=P@s.Ri[j]
        s.P=P@tr(s.OU)
        for j in range(n-1,-1,-1):PS=PS@s.Rsi[j]
        s.PS=tr(s.OS)@PS
    def solve(s,Wu,Ws):
        n,k,sh,dt=s.n,s.k,s.sh,s.dt
        def per(P,b):
            for _ in range(9):b=b+tr(P)@b@P;P=np.clip(P@P,-1e6,1e6)
            return b
        QU=[0]*n;QS=[0]*n;Qu=np.zeros(sh+(k,k));Qs=np.zeros(sh+(8-k,8-k));Wue=tr(s.OU)@Wu[0]@s.OU;Wse=s.OS@Ws[0]@tr(s.OS)
        for l in range(2):
            for j in range(n):
                QU[j]=Qu;Qu=tr(s.Ri[j])@(Qu+dt[j]/2*Wu[j])@s.Ri[j]+dt[j]/2*(Wu[j+1] if j<n-1 else Wue)
            Qu=s.OU@Qu@tr(s.OU)
            if l==0:Qu=per(s.P,Qu)
        for l in range(2):
            Qs=s.OS@Qs@tr(s.OS)
            for j in range(n-1,-1,-1):Qs=tr(s.Rsi[j])@(Qs+dt[j]/2*(Ws[j+1] if j<n-1 else Wse))@s.Rsi[j]+dt[j]/2*Ws[j];QS[j]=Qs
            if l==0:Qs=per(s.PS,Qs)
        return QU,QS
    def out(s,R,Wu,Ws):
        QU,QS=s.solve(Wu,Ws);k,sh,o=s.k,s.sh,s.o;Q=[];QP=[]
        for j in range(s.n):
            B=np.zeros(sh+(8,8));B[...,:k,:k]=QU[j];B[...,k:,k:]=-QS[j];W=np.zeros(sh+(8,8));W[...,:k,:k]=Wu[j];W[...,k:,k:]=Ws[j];t_=s.Ti[j]
            q=tr(t_)@B@t_;Q.append(q);QP.append((tr(t_)@W@t_-sym(q@Lm(R,o.r[j][:,None],o.h[j][:,None]))-2*s.lam[j]*q)/o.pd[j][:,None,None,None])
        return np.stack(Q),np.stack(QP)
E44=np.zeros((8,8));E44[4:,:4]=np.eye(4);RR=np.zeros((8,8));RR[:4,:4]=-J2;RR[4:,4:]=-J2
def centre(R5,h5,dRs,wt,o,o2,k,iters,wr,wid,wph,cA=1.,cS=1.,cZ=1.,loops=4,reg=1e-5):
    """R5 (P,1,5,4,4): centre, +-xi, +-tau at half box steps. o centre orbit, o2 the two outer levels (or None).
    returns source W0[j], lam[j], U0,Sn, gap"""
    rng=np.random.default_rng(0);A=trans(R5,o);n=o.n
    U=np.linalg.qr(rng.normal(size=(8,k)))[0];S=np.linalg.qr(rng.normal(size=(8,8-k)))[0]
    sp=split(A,k,U,S,loops);lg=lambda X:np.log(abs(np.diagonal(X,axis1=-2,axis2=-1)))
    mu=sum(lg(x) for x in sp[1]).min(-1);mu1=-sum(lg(x) for x in sp[3]).min(-1);gap=mu-mu1
    U5,S5=sp[0],sp[2];sp=tuple([x[:,:,:1] for x in q] for q in sp);R=R5[:,:,:1];mu,mu1=mu[...,:1],mu1[...,:1]
    ev=np.sort(np.linalg.eigvals(R[:,0,0]).real,axis=-1)[:,::-1];sg=np.sqrt(np.maximum(ev+1/8,0));T=o.dt.sum()
    l0=(sg[:,k-1]+(sg[:,k] if k<4 else L4*sg[:,k-1]))/2;r=o.r[:,0];l1=((mu+mu1)[:,0,0]/2-l0*T)/np.sum(o.dt[:,0]*(r[:-1]**2+r[1:]**2)/2)
    lam=[-(l0+l1*x*x)[:,None,None,None,None] for x in r]
    ly=Lyap(o,k,sp,[-x for x in lam]);ly.lam=lam;TT,Ti=ly.TT,ly.Ti
    NP=len(R5);sh=(NP,1,1);J=np.diag([1.]*k+[-1.]*(8-k))
    def proj(Us,Ss):
        t=np.concatenate([Us,Ss],-1);ti=np.linalg.inv(t);return t[...,:k]@ti[...,:k,:]
    if o2 is not None:
        sz=split(trans(R,o2),k,U5[0][:,:,:1],S5[n][:,:,:1],3);PZ=[proj(sz[0][j],sz[2][j]) for j in range(n)]
    dirs=[]
    for j in range(n):
        P=proj(U5[j],S5[j]);l=[cA*(P[:,:,1:2]-P[:,:,2:3]),cA*(P[:,:,3:4]-P[:,:,4:5])]
        if o2 is not None:l.append(cZ*(PZ[j][:,1:2]-PZ[j][:,0:1])/1.74)
        dirs.append([Ti[j]@d@TT[j] for d in l])
    # frame change from node j to its neighbours, for the variation of W inside a cell (half cell steps)
    nxt=[Ti[j]@(TT[j+1] if j<n-1 else TT[0]) for j in range(n)];prv=[Ti[(j+1)%n]@TT[j] for j in range(n)]
    Wu=[np.broadcast_to(np.eye(k),sh+(k,k))]*n;Ws=[np.broadcast_to(np.eye(8-k),sh+(8-k,8-k))]*n;Ds=[]
    for j in range(n):
        l=[Ti[j][...,:,4:]@dR@TT[j][...,:4,:]*w for dR,w in zip(dRs,wt)];c,s=np.cos(o.phi[j]),-np.sin(o.phi[j]);w=wr[j]
        D=RR*(w*c)+E44*(3*2*o.h[j,0]*w*s/16-.75*2*r[j]*w*c);l.append(Ti[j]@D@TT[j]);l.append(np.broadcast_to(np.eye(8)*wid/2,sh+(8,8)));Ds.append(l)
    gp=[(phidot(o.phi[j],o.rho[j,0]+wr[j])-phidot(o.phi[j],o.rho[j,0]-wr[j]))/2/o.pd[j,0] for j in range(n)]
    Lc=[Ti[j]@Lm(R,o.r[j],o.h[j])@TT[j] for j in range(n)]
    def bd(u,s):
        W=np.zeros(sh+(8,8));W[...,:k,:k]=u;W[...,k:,k:]=s;return W
    for it in range(iters):
        QU,QS=ly.solve(Wu,Ws);nU=[];nS=[];mx=0;Wc=[bd(Wu[j],Ws[j]) for j in range(n)]
        for j in range(n):
            B=bd(QU[j],-QS[j]);W=Wc[j];Qt=W-sym(B@Lc[j])-2*lam[j]*B
            E=[sym(B@D) for D in Ds[j]];E[-2]=E[-2]+gp[j]*Qt;E[-1]=absm(B)*wid;E.append(Qt*wph)
            WJ=W@J;E+=[sym(tr(d)@WJ) for d in dirs[j]]
            if cS:
                a_=tr(prv[j])@Wc[(j+1)%n]@prv[j] if j<n-1 or True else 0;b_=tr(nxt[j-1])@Wc[j-1]@nxt[j-1];E.append(cS*(a_-b_)/4)
            SS=sum(absm(e) for e in E);nU.append(SS[...,:k,:k]);nS.append(SS[...,k:,k:]);mx=np.maximum(mx,np.trace(SS,axis1=-2,axis2=-1)[...,None,None]/8)
        Wu=[a/mx+reg*np.eye(k) for a in nU];Ws=[a/mx+reg*np.eye(8-k) for a in nS]
    W0=[]
    for j in range(n):W0.append(tr(Ti[j])@bd(Wu[j],Ws[j])@Ti[j])
    return W0,lam,sp[0][0],sp[2][n],gap.min((1,2))
def patchQ(Rn,o,k,src,loops=2):
    """Rn (1,b,4,4); levels in o; returns Q,QP (n,m,b,8,8)"""
    W0,lam,U,S=src[:4];A=trans(Rn,o);sp=split(A,k,U,S,loops);ly=Lyap(o,k,sp,[-x for x in lam]);ly.lam=lam;n=o.n
    Wu=[tr(sp[0][j])@W0[j]@sp[0][j] for j in range(n)];Ws=[tr(sp[2][j])@W0[j]@sp[2][j] for j in range(n)]
    return ly.out(np.broadcast_to(Rn,(len(Rn),len(o.F))+Rn.shape[2:]),Wu,Ws)

NORM=False;L4=-1.
def buildB(ring,boxes,k,par):
    """batched build: boxes (P,4). returns Q,QP (P,n+1,6,nz,8,8), lam (P,n+1), gap (P,)"""
    it,fr,wid,wph,fw,loops,cA,cS,cZ=par;b=np.asarray(boxes,float);x0,x1,t0,t1=b.T;xc,hx,tc,ht=(x0+x1)/2,(x1-x0)/2,(t0+t1)/2,(t1-t0)/2;P=len(b)
    a=lambda v:v[:,None,None];f5=lambda v,w,e:a(v)+a(w)*np.array(e);D=[dRq(np.array([[xc[i]]]),np.array([[tc[i]]])) for i in range(P)];D=[np.stack([d[q] for d in D]) for q in (0,1)]
    src=centre(Rmat(f5(xc,hx,(0,.5,-.5,0,0)),f5(tc,ht,(0,0,0,.5,-.5))),None,D,((hx*fw)[:,None,None,None,None],(ht*fw)[:,None,None,None,None]),ring.oc,ring.o2,k,it,ring.wr*fr*2,wid,wph,cA,cS,cZ)
    g=np.array([-.87,0,.87]);X,T=[v.ravel() for v in np.meshgrid(g,g,indexing='ij')];V=np.stack([X**p*T**q for p,q in MON2],-1)
    Q,QP=patchQ(Rmat(a(xc)+a(hx)*X,a(tc)+a(ht)*T),ring.on,k,src,loops=loops)     # (n,P,m,9,8,8)
    if NORM:
        nr=np.sqrt((Q*Q).sum((0,-1,-2)));mid=nr[:,nr.shape[1]//2:nr.shape[1]//2+1,4:5];c=(mid/nr)[None,...,None,None];Q=Q*c;QP=QP*c
    Pi=np.linalg.pinv(V);Z=np.linalg.inv(np.vander(ring.zn,increasing=True)) if len(ring.zn)>1 else np.ones((1,1));PZ=np.einsum('ab,cm->acmb',Pi,Z).reshape(6*len(Z),-1)
    f=lambda Q:(PZ@np.moveaxis(Q,0,1).reshape(P,Q.shape[0],PZ.shape[1],64)).reshape(P,Q.shape[0],6,len(Z),8,8);Q,QP=f(Q),f(QP);sy=lambda q:(q+tr(q))/2
    Q,QP=sy(Q),sy(QP);lam=np.concatenate([np.broadcast_to(v,(P,1,1,1,1)).reshape(P,1) for v in src[1]],1)[:,:ring.n+1];return np.concatenate([Q,Q[:,:1]],1),np.concatenate([QP,QP[:,:1]],1),lam,src[4]

def dRq(x,t,h=1e-5):return (Rmat(x+h,t)-Rmat(x-h,t))/(2*h),(Rmat(x,t+h)-Rmat(x,t-h))/(2*h)

# =====================================================================================================================
# PART 3. Interval arithmetic, orbit tables, polynomial enclosure of R
# =====================================================================================================================

U=2.0**-53;TINY=1e-300
dn=lambda a:np.nextafter(a,-np.inf);up=lambda a:np.nextafter(a,np.inf)
class IV:
    """array interval, outward rounded"""
    __array_ufunc__=None
    __slots__=("lo","hi")
    def __init__(s,lo,hi=None):s.lo=np.asarray(lo,float);s.hi=s.lo if hi is None else np.asarray(hi,float)
    @staticmethod
    def w(o):return o if isinstance(o,IV) else IV(o)
    def __add__(s,o):
        if isinstance(o,DV):return NotImplemented
        o=IV.w(o);return IV(dn(s.lo+o.lo),up(s.hi+o.hi))
    __radd__=__add__
    def __neg__(s):return IV(-s.hi,-s.lo)
    def __sub__(s,o):
        if isinstance(o,DV):return NotImplemented
        o=IV.w(o);return IV(dn(s.lo-o.hi),up(s.hi-o.lo))
    def __rsub__(s,o):return IV.w(o)-s
    def __mul__(s,o):
        if isinstance(o,DV):return NotImplemented
        o=IV.w(o);a,b,c,d=s.lo*o.lo,s.lo*o.hi,s.hi*o.lo,s.hi*o.hi
        return IV(dn(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def inv(s):
        if not np.all((s.lo>0)|(s.hi<0)):raise ZeroDivisionError
        return IV(dn(1/s.hi),up(1/s.lo))
    def __truediv__(s,o):
        if isinstance(o,DV):return NotImplemented
        return s*IV.w(o).inv()
    def __rtruediv__(s,o):return IV.w(o)*s.inv()
    def sq(s):
        a,b=s.lo*s.lo,s.hi*s.hi;l=np.where((s.lo<=0)&(s.hi>=0),0.,np.minimum(a,b));return IV(np.maximum(dn(l),0.),up(np.maximum(a,b)))
    def sqrt(s):
        if not np.all(s.lo>0):raise ZeroDivisionError
        return IV(dn(np.sqrt(s.lo)),up(np.sqrt(s.hi)))
    def mag(s):return np.maximum(abs(s.lo),abs(s.hi))
class DV:
    """value + gradient (list), entries IV"""
    __array_ufunc__=None
    def __init__(s,v,g):s.v=v;s.g=g
    def __add__(s,o):
        if isinstance(o,DV):return DV(s.v+o.v,[a+b for a,b in zip(s.g,o.g)])
        return DV(s.v+o,s.g)
    __radd__=__add__
    def __neg__(s):return DV(-s.v,[-a for a in s.g])
    def __sub__(s,o):return s+(-o)
    def __rsub__(s,o):return (-s)+o
    def __mul__(s,o):
        if isinstance(o,DV):return DV(s.v*o.v,[a*o.v+b*s.v for a,b in zip(s.g,o.g)])
        return DV(s.v*o,[a*o for a in s.g])
    __rmul__=__mul__
    def inv(s):
        i=s.v.inv();m=-(i.sq());return DV(i,[a*m for a in s.g])
    def __truediv__(s,o):
        if isinstance(o,DV):return s*o.inv()
        return s*IV.w(o).inv()
    def __rtruediv__(s,o):return s.inv()*o
    def sqrt(s):
        r=s.v.sqrt();i=(r*2.).inv();return DV(r,[a*i for a in s.g])
    def sq(s):return DV(s.v.sq(),[a*s.v*2. for a in s.g])
def sq(a):return a.sq()
def isqrt(a):return a.sqrt()
K3=IV(3.).sqrt();C7=IV(7.)/IV(10.)
def _tay(x,odd):
    """cos/sin at point intervals |x|<=7 by Taylor, 24 terms, remainder |x|^48/48! or so"""
    x2=x.sq();t=x if odd else IV(np.ones_like(x.lo));s=t
    for i in range(1,26):
        a=2*i+(1 if odd else 0);t=-(t*x2)/float(a*(a-1));s=s+t
    return s+IV(-1e-17*np.ones_like(x.lo),1e-17*np.ones_like(x.lo))   # 7^52/52! <1.2e-24, 7^53/53! smaller
def icos(p,odd=False):
    m=(p.lo+p.hi)/2;r=up(np.maximum(p.hi-m,m-p.lo));v=_tay(IV(m),odd);one=np.ones_like(m)
    return IV(np.maximum(dn(v.lo-r),-one),np.minimum(up(v.hi+r),one))
def cosd(p):
    c,s=icos(p.v),icos(p.v,True);return DV(c,[-(s*a) for a in p.g]),DV(s,[c*a for a in p.g])
def pval(C,xs):
    """polynomial sum C[...,i,j] x^i y^j, C float arrays (list of lists of arrays), generic x,y (Horner)"""
    x,y=xs;o=None
    for i in range(len(C)-1,-1,-1):
        q=None
        for j in range(len(C[i])-1,-1,-1):q=IV(C[i][j]) if q is None else q*y+IV(C[i][j])
        o=q if o is None else o*x+q
    return o
def chebn(n):return np.cos(np.pi*(2*np.arange(n)+1)/(2*n))
def fit2(f,ds,dz):
    """f(sig(m),z(k)) values array [m,k,...] on tensor cheb grid with ds+3, dz+3 nodes -> monomial coefs [ds+1,dz+1,...] (least squares)"""
    s=chebn(ds+3);z=chebn(dz+3);A=np.linalg.pinv(np.polynomial.chebyshev.chebvander(s,ds));B=np.linalg.pinv(np.polynomial.chebyshev.chebvander(z,dz))
    c2m=lambda d:np.array([np.pad(np.polynomial.chebyshev.cheb2poly(np.eye(d+1)[i]),(0,d))[:d+1] for i in range(d+1)]).T
    return np.einsum('am,bk,mk...->ab...',c2m(ds)@A,c2m(dz)@B,f)
class Ring:
    """scalars for F^(1/3) in [ua,ub]. ua=0 means the innermost region 0<F<=ub^3"""
    def __init__(s,ua,ub,dph,dtm,ds=2,dz=3,mid=None,res=((6,12),(12,48)),tol=(1.5e-4,2.0e-4)):
        s.ua,s.ub=ua,ub;s.inner=ua==0;s.um=(ua+ub)/2;s.uw=(ub-ua)/2*(1+1e-12);s.ds,s.dz=ds,dz
        s.Fc=(mid*ub)**3 if s.inner else s.um**3;phi=mknodes(s.Fc,dph,dtm);s.n=n=len(phi);s.phi=np.append(phi,2*np.pi);s.oc=Orb(s.Fc,phi)
        s.zn=np.array([0.]) if s.inner else np.array([-.87,0,.87]);s.on=s.oc if s.inner else Orb((s.um+s.uw*s.zn)**3,phi);s.o2=None if s.inner else Orb((s.um+s.uw*s.zn[[0,2]])**3,phi)
        pc=np.arctan2(S2,-CEN);P=s.phi;md=(P[1:]+P[:-1])/2;L=(md>pc)&(md<2*np.pi-pc);D=np.diff(P);s.D=D
        ra,rb=rho_level(0. if s.inner else ua**3,P),rho_level(ub**3,P);s.wr=.5*(ra-rb)
        def rm(rho,ph):r=CEN+rho*np.cos(ph);return r,2-r*r-(rho*np.sin(ph))**2
        if not s.inner:
            r_,m_=rm(rho_level(ub**3,md),md);L=L|((np.cos(md)<-.2)&(r_<.35*m_))
        s.left=L;prim=lambda rho,ph:np.where(L,*rm(rho,ph))
        PS,PZ=(3,1) if s.inner else (4,6);sg=chebn(PS+3);zz=chebn(PZ+3);ph=md[None,:]+sg[:,None]*D/2
        if s.inner:
            s.ex=0*md;top=prim(rho_level((ub*1.003)**3,ph.ravel()).reshape(ph.shape),ph);v=np.stack([top*(1+q)/2 for q in zz],1)
        else:
            pe=[prim(rho_level(x**3,md),md) for x in (ua,ub)];s.ex=np.clip(np.rint(4*np.log(pe[1]/pe[0])/np.log(ub/ua)),2,12).astype(int)
            v=np.stack([prim(rho_level((s.um+s.uw*q)**3,ph.ravel()).reshape(ph.shape),ph)/(s.um+s.uw*q)**(s.ex/4) for q in zz],1)
        s.pc=fit2(v,PS,PZ)
        # approximants of the scalars gs=phi'/D, r, c0
        sg=chebn(ds+3);zz=chebn(dz+3);ph=md[None,:]+sg[:,None]*D/2;vals=[]
        for q in zz:
            pr=sum(sum(s.pc[i,j]*q**j for j in range(PZ+1))*sg[:,None]**i for i in range(PS+1))*(1 if s.inner else (s.um+s.uw*q)**(s.ex/4));cc,ss=np.cos(ph),np.sin(ph);b=CEN*cc
            rho=np.where(L,(pr-CEN)/np.where(L,cc,1),-b+np.sqrt(np.maximum(b*b+1.51-np.where(L,0,pr),0)));r=CEN+rho*cc;h=-rho*ss
            vals.append(np.stack([(-(1-r*r-h*h/2)*cc-(r*h/2)*ss)/rho/D,r,3*h*h/16-.25-.75*r*r],-1))
        s.C=fit2(np.stack(vals,1),ds,dz)      # [i,j,n,3]
        s.eta=np.zeros(n);s.err=np.full((n,3),np.inf);s.good=np.zeros(n,bool);idx=np.arange(n)
        for NS,NZ in res:
            eta,err,good=s.enclose(idx,NS,NZ);s.eta[idx]=eta;s.err[idx]=err;s.good[idx]=good
            idx=np.where(~s.good|(s.err[:,0]*s.D>tol[0]*4)|(s.err[:,1]>tol[1])|(s.err[:,2]>tol[1]))[0]
            if len(idx)==0:break
        s.ok=bool(s.good.all())
    def enclose(s,I,NS,NZ):
        """rigorous: eta (bound for the primary variable), err (bounds for the scalars), good, for the cells I"""
        n=len(I);sh=(n,NS,NZ);ex=lambda a:np.broadcast_to(np.asarray(a)[:,None,None],sh);e=np.linspace(-1,1,NS+1);f=np.linspace(-1,1,NZ+1)
        sl,sh_=[np.broadcast_to(a[None,:,None],sh) for a in (e[:-1],e[1:])];zl,zh=[np.broadcast_to(a[None,None,:],sh) for a in (f[:-1],f[1:])]
        pcf=[[ex(a[I]) for a in b] for b in s.pc];p0,p1=ex(s.phi[:-1][I]),ex(s.phi[1:][I]);Dl=IV(p1)-IV(p0);Lx=ex(s.left[I]);on=Lx*1.;of=1-on;um,uw=IV(s.um),IV(s.uw);k=ex(s.ex[I])
        def pick(a,mul,add):return a*IV(mul)+IV(add)
        def mix(a,b):
            f=lambda x,y:IV(np.where(Lx,x.lo,y.lo),np.where(Lx,x.hi,y.hi))
            return DV(f(a.v,b.v),[f(x,y) for x,y in zip(a.g,b.g)]) if isinstance(a,DV) else f(a,b)
        def pw(z,k):
            q=isqrt(isqrt(z*uw+um));o=None;a=np.abs(k)
            for b_ in range(5):
                bit=((a>>b_)&1).astype(float);f=pick(q,bit,1-bit);o=f if o is None else o*f
                if b_<4:q=sq(q)
            m_=(k<0).astype(float);return pick(o,1-m_,m_)/pick(o,m_,1-m_)
        def geo(sig,z,dl):
            ph=(sig+1.)*(Dl/2.)+IV(p0);q=pval(pcf,(sig,z))+dl;p=q if s.inner else q*pw(z,k)
            if isinstance(sig,DV):c,sn=cosd(ph)
            else:c,sn=icos(ph),icos(ph,True)
            rl=(p-C7)/pick(c,on,of);b=c*C7;rr=isqrt(pick(sq(b)+IV(151.)/IV(100.)-p,of,on))-b
            rho=mix(rl,rr);r=mix(p,rr*c+C7);h=-(rho*sn);m=mix(2.-sq(r)-sq(h),p);return ph,c,sn,rho,r,h,m,(None if s.inner else mix(sq(q)*m,sq(r)*q)*pw(z,np.where(Lx,2*k,k)-12)-1.)
        z0=IV(np.zeros(sh));o1=IV(np.ones(sh));cs_=(sl+sh_)/2;cz_=(zl+zh)/2;rs=up(sh_-cs_);rz=up(zh-cz_)
        def mv(fun,eta):
            ee=ex(eta);c=fun(IV(cs_),IV(cz_),z0);d=fun(DV(IV(sl,sh_),[o1,z0,z0]),DV(IV(zl,zh),[z0,o1,z0]),DV(IV(-ee,ee),[z0,z0,o1]));out=[]
            for a,b in zip(c,d):
                v=a+b.g[0]*IV(-rs,rs)+b.g[1]*IV(-rz,rz)+b.g[2]*IV(-ee,ee);out.append(IV(np.maximum(v.lo,b.v.lo),np.minimum(v.hi,b.v.hi)))
            return out
        if s.inner:
            Fb=IV(s.ub)*sq(IV(s.ub));q=geo(DV(IV(sl,sh_),[o1]),DV(o1,[z0]),z0);c=geo(IV(cs_),o1,z0)
            Fv=c[4].sq()*c[6]+(sq(q[4])*q[6]).g[0]*IV(-rs,rs);good=((Fv.lo>=Fb.hi)&(q[4].v.lo>0)&(q[6].v.lo>0)&(q[4].v.hi<np.where(Lx,.7,9))&(q[6].v.hi<np.where(Lx,9,1.5))).all((1,2));eta=1e-12*np.ones(n)
            lo=pval(pcf,(IV(sl,sh_),IV(-np.ones(sh))));good&=(lo.mag()<1e-12).all((1,2))
        else:
            # geo()[7] = F/u^3-1 at the approximate root shifted by dl
            R0=mv(lambda a,b_,c_:[geo(a,b_,c_)[7]],np.zeros(n))[0].mag().max((1,2));ee=1e-7;dF=lambda e:geo(IV(cs_),IV(cz_),IV(e*np.ones(sh)))[7].lo
            cap=.1*abs(s.pc[0,0][I]);der=((dF(ee)-dF(-ee))/(2*ee)).min((1,2));eta=np.where(der>0,1.5*R0/np.maximum(der,1e-12)+1e-13,cap);eta=np.minimum(eta,cap)
            for it in range(2):
                E=ex(eta)
                def both(sg_):
                    c=geo(IV(cs_),IV(cz_),IV(sg_*E));d=geo(DV(IV(sl,sh_),[o1,z0]),DV(IV(zl,zh),[z0,o1]),IV(sg_*E));g=d[7]
                    return c[7]+g.g[0]*IV(-rs,rs)+g.g[1]*IV(-rz,rz),d
                a,da=both(1.);b_,_=both(-1.)
                good=((a.lo>0)&(b_.hi<0)&(da[4].v.lo>0)&(da[4].v.hi<np.where(Lx,.7,9.))&(da[6].v.hi<np.where(Lx,9.,1.5))).all((1,2))
                if good.all():break
                eta=np.where(good,eta,eta*1.6)
        gD=IV(1.)/Dl;A=s.C[:,:,I];Acf=[[[ex(A[i,j,:,q]) for j in range(s.dz+1)] for i in range(s.ds+1)] for q in range(3)]
        def diff(sig,z,dl):
            ph,c,sn,rho,r,h,m,_=geo(sig,z,dl);h2,r2=sq(h),sq(r);g=(-((1.-r2-h2*.5)*c)-(r*h*.5)*sn)/rho*gD
            return [f-pval(Acf[q],(sig,z)) for q,f in enumerate((g,r,h2*IV(3.)/16.-r2*.75-.25))]
        return eta,np.stack([v.mag().max((1,2)) for v in mv(diff,eta)],-1),good
def Rpoly(x0,x1,t0,t1,deg=2,NB=16):
    """R on the box: float coefs [a,b][4][4] monomials xi^a tau^b, a+b<=deg, and entrywise error bounds"""
    xm,xw,tm,tw=(x0+x1)/2,(x1-x0)/2,(t0+t1)/2,(t1-t0)/2;c=chebn(deg+3);X,T=[v.ravel() for v in np.meshgrid(c,c,indexing='ij')]
    mon=[(a,b) for d in range(deg+1) for a in range(d,-1,-1) for b in (d-a,)];V=np.stack([X**a*T**b for a,b in mon],-1)
    v=Rmat(xm+xw*X,tm+tw*T);C=np.einsum('mp,pij->mij',np.linalg.pinv(V),v)
    e=np.linspace(-1,1,NB+1);sh=(NB,NB);xl,xh=[np.broadcast_to(a[:,None],sh) for a in (e[:-1],e[1:])];tl,th=[np.broadcast_to(a[None,:],sh) for a in (e[:-1],e[1:])]
    o1,z0=IV(np.ones(sh)),IV(np.zeros(sh));xc,tc=(xl+xh)/2,(tl+th)/2;rx,rt=up(xh-xc),up(th-tc);Xm,Xw,Tm,Tw=(IV(x0)+x1)/2.,(IV(x1)-x0)/2.,(IV(t0)+t1)/2.,(IV(t1)-t0)/2.
    def f(xi,ta):
        o=Rq(xi*Xw+Xm,ta*Tw+Tm,isqrt,K3);out=[]
        P=[[None]*(deg+1) for _ in range(deg+1)]
        for s in (0,1):
            for i in (0,1):
                for j in (0,1):
                    cf=[[C[mon.index((a,b)),2*s+i,2*s+j]*np.ones(sh) if a+b<=deg else np.zeros(sh) for b in range(deg+1)] for a in range(deg+1)];out.append(o[s][i][j]-pval(cf,(xi,ta)))
        return out
    c=f(IV(xc),IV(tc));d=f(DV(IV(xl,xh),[o1,z0]),DV(IV(tl,th),[z0,o1]));E=np.zeros((4,4));i_=0
    for s in (0,1):
        for i in (0,1):
            for j in (0,1):
                a,b=c[i_],d[i_];i_+=1;v=a+b.g[0]*IV(-rx,rx)+b.g[1]*IV(-rt,rt);E[2*s+i,2*s+j]=v.mag().max()
    return mon,C,E

# =====================================================================================================================
# PART 4. Check of the cone inequality on one leaf, and the bisection trees
# =====================================================================================================================

tr=lambda a:np.swapaxes(a,-1,-2)
E44=np.zeros((8,8));E44[4:,:4]=np.eye(4);RR=np.zeros((8,8));RR[:4,:4]=-J2;RR[4:,4:]=-J2;KK=np.zeros((8,8));KK[:4,4:]=np.eye(4)
# Hermite basis in sigma in [-1,1] (s=(1+sigma)/2), data order Q0,D0,Q1,D1 (D = derivative in s)
HB=np.array([[2,-3,0,1],[1,-1,-1,1],[2,3,0,-1],[1,1,-1,-1]])[:,::-1].astype(float);HB=np.array([[2,-3,0,1],[.5,-.5,-.5,.5],[2,3,0,-1],[.5,.5,-.5,-.5]])[:,::-1].astype(float)
HB[0]=[.5,-.75,0,.25];HB[1]=[.125,-.125,-.125,.125];HB[2]=[.5,.75,0,-.25];HB[3]=[-.125,-.125,.125,.125]     # exact dyadic, monomials sigma^0..3
DB=np.array([[2*(i+1)*HB[h,i+1] for i in range(3)] for h in range(4)])       # d/ds
def m2c(d):return np.array([np.pad(np.polynomial.chebyshev.poly2cheb(np.eye(d+1)[i]),(0,d))[:d+1] for i in range(d+1)])  # row: monomial i -> cheb coefs (exact dyadic)
MON2=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
MON4=[(a,d-a) for d in range(5) for a in range(d,-1,-1)]
def conv_tab():
    T=np.zeros((6,6),int)
    for i,(a,b) in enumerate(MON2):
        for j,(c,d) in enumerate(MON2):T[i,j]=MON4.index((a+c,b+d))
    return T
TAB=conv_tab()
c5=m2c(4);AB2C=np.zeros((15,15))
for i,(a,b) in enumerate(MON4):
    for p in range(a+1):
        for q in range(b+1):AB2C[i,MON4.index((p,q))]+=c5[a,p]*c5[b,q]
fro=lambda X:np.sqrt((X*X).sum((-1,-2)))
MON3=MON2+[(3,0),(2,1),(1,2),(0,3)]
from math import comb
def sub1(c,w,d):
    """matrix S[i,p] with (c+w y)^i = sum_p S[i,p] y^p ; c,w arrays (items)"""
    S=np.zeros((len(c),d+1,d+1))
    for i in range(d+1):
        for p in range(i+1):S[:,i,p]=comb(i,p)*c**(i-p)*w**p
    return S
def sub2(cx,wx,ct,wt,mon):
    d=max(a+b for a,b in mon);X,T=sub1(cx,wx,d),sub1(ct,wt,d);n=len(mon);S=np.zeros((len(cx),n,n))
    for i,(a,b) in enumerate(mon):
        for j,(p,q) in enumerate(mon):S[:,i,j]=X[:,a,p]*T[:,b,q]
    return S
AB_A=np.array([a>0 for a,b in MON4]);AB_B=np.array([b>0 for a,b in MON4])
CORN=np.array([[a,b,c,d] for a in (1.,-1.) for b in (1.,-1.) for c in (1.,-1.) for d in (1.,-1.)])
def chol_ok(A):
    """floating Cholesky of the batch A (...,8,8), True where all pivots are positive"""
    A=A.copy();ok=np.ones(A.shape[:-2],bool)
    with np.errstate(all='ignore'):
        for i in range(8):
            p=A[...,i,i];ok&=p>0;r=A[...,i+1:,i]/np.sqrt(np.where(p>0,p,1.))[...,None];A[...,i+1:,i+1:]-=r[...,:,None]*r[...,None,:]
    return ok

IU=np.triu_indices(8);PK=IU[0]*8+IU[1];PKT=IU[1]*8+IU[0];WP=np.where(IU[0]==IU[1],1.,2.);UNP=np.zeros((8,8),int)
for q_,(i_,j_) in enumerate(zip(*IU)):UNP[i_,j_]=UNP[j_,i_]=q_
C6=AB2C[:6,:6]
symp=lambda X:(lambda Y:Y[...,PK]+Y[...,PKT])(X.reshape(X.shape[:-2]+(64,)))     # upper triangle of X+X^T
frop=lambda X:np.sqrt((X*X)@WP)
SLK,SMIN=1000.,10.;STAT=dict(leaves=0,below=0,slack=SLK)
def items2(M,C,ER,G,ds,dz,err,lam0,lam1,H,DH):
    n=len(M);nz=M.shape[3];PS=max(2+ds,3+ds,4);PZ=nz-1+dz
    cg=np.zeros((n,4,nz,PS+1,PZ+1));cr=0*cg;cc=0*cg
    for c in range(nz):
        for p in range(3):cg[:,:,c,p:p+ds+1,c:c+dz+1]+=DH[:,:,p,None,None]*G[:,None,...,0]
        for p in range(4):
            q=H[:,:,p,None,None];cr[:,:,c,p:p+ds+1,c:c+dz+1]+=q*G[:,None,...,1];cc[:,:,c,p:p+ds+1,c:c+dz+1]+=q*G[:,None,...,2]
            cg[:,:,c,p,c]+=2*H[:,:,p]*lam0[:,None];cg[:,:,c,p+1,c]+=2*H[:,:,p]*lam1[:,None]
    P2=(PS+1)*(PZ+1);K=np.kron(m2c(PS),m2c(PZ));CC=np.swapaxes(np.concatenate([cg,cr,cc],1).reshape(n,12*nz,P2)@K,1,2)
    q0=(H[:,None,:,0]@M[:,0,:,0].reshape(n,4,64)).reshape(n,8,8);d0=(DH[:,None,:,0]@M[:,0,:,0].reshape(n,4,64)).reshape(n,8,8);gg=G[:,0,0]
    L=KK+gg[:,1,None,None]*RR+gg[:,2,None,None]*E44;L[:,4:,:4]+=C[:,0]
    qL=q0@L;W=d0*gg[:,0,None,None]+qL+tr(qL)+2*lam0[:,None,None]*q0;sc=np.abs(np.trace(W,axis1=-2,axis2=-1))[:,None,None]+1e-300;w,V=np.linalg.eigh(W/sc);bad=w[:,0]<=1e-13
    T=V/np.sqrt(np.maximum(w,1e-13)*sc[...,0])[:,None,:];TM=(tr(T)[:,None]@M.reshape(n,24*nz,8,8)).reshape(n,6,4,nz,8,8)
    f8=lambda X,Y:(X.reshape(n,-1,X.shape[-1])@Y).reshape(n,6,4,nz,8,8)
    A=symp(f8(TM,T))/2;Br=symp(f8(TM,RR@T));Bc=symp(f8(TM[...,4:],T[:,:4]));Bk=f8(TM[...,:4],T[:,4:])
    Rt=C[:,:6]@T[:,None,:4,:];N=np.zeros((n,15,4,nz,8,8));PP=(TM[...,4:].reshape(n,192*nz,4)@np.swapaxes(Rt,1,2).reshape(n,4,48)).reshape(n,6,4,nz,8,6,8)
    for i in range(6):
        for j in range(6):N[:,TAB[i,j]]+=PP[:,i,:,:,:,j]
    N[:,:6]+=Bk;N=symp(N)                                         # (n,15,4,nz,36)
    X1=CC[:,None]@np.concatenate([A,Br,Bc],2).reshape(n,6,12*nz,36);X1=(C6.T@X1.reshape(n,6,-1)).reshape(n,6,PS+1,PZ+1,36)
    HC=np.swapaxes(H@m2c(3),1,2);X2=(HC@(AB2C.T@N.reshape(n,15,-1)).reshape(n,15,4,-1).swapaxes(1,2).reshape(n,4,-1)).reshape(n,4,15,nz,36);X2=np.einsum('npazk,zc->napck',X2,m2c(nz-1))
    X=X1;X[:,:,:4,:nz]+=X2[:,:6]
    CO=X[:,0,0,0][:,None]+(CORN@np.stack([X[:,0,1,0],X[:,0,0,1],X[:,1,0,0],X[:,2,0,0]],1));CO=CO[...,UNP]
    nq=np.zeros((n,15,PS+1,PZ+1));nq[:,:6]=frop(X);nq[:,6:,:4,:nz]=frop(X2[:,6:]);z0=nq[:,0,0,0].copy();nq[:,0,0,0]=0
    con=np.stack([nq[:,:,1:].sum((1,2,3)),nq[:,:,:,1:].sum((1,2,3)),nq[:,AB_A].sum((1,2,3)),nq[:,AB_B].sum((1,2,3))],1)
    nq[:,0,1,0]=0;nq[:,0,0,1]=0;nq[:,1,0,0]=0;nq[:,2,0,0]=0;main=nq.sum((1,2,3))
    aH=np.abs(H).sum(2);aD=np.abs(DH).sum(2);Ht=np.swapaxes(H,1,2);Dt=np.swapaxes(DH,1,2)
    def rg(B,Y):return np.sqrt(((B@np.moveaxis(Y,2,1).reshape(n,4,-1))**2).reshape(n,B.shape[1],6*nz,36)@WP).sum((1,2))
    eg=err[:,0]*rg(Dt,A);er=err[:,1]*rg(Ht,Br);ec=err[:,2]*rg(Ht,Bc)
    TQ=np.abs(Ht@np.moveaxis(TM[...,4:],2,1).reshape(n,4,-1)).reshape(n,-1,32).sum(1).reshape(n,8,4)
    E=ER+np.abs(C[:,6:]).sum(1);eR=2*fro(TQ@E@np.abs(T[:,:4,:]))
    nM=(fro(M)).sum((1,3)).max(1);aG=np.abs(G).sum((1,2));B=nM*(aD.sum(1)*aG[:,0]+2*aH.sum(1)*(4*aG[:,1]+4*aG[:,2]+3+np.abs(C).sum((1,2,3))+np.abs(lam0)+np.abs(lam1)))
    rnd=1e-12*8*(T*T).sum((1,2))*B;core=main+eg+er+ec+eR;mat=lambda k,I:chol_ok(CO[I]-((core+k*rnd)*(1+1e-9)+1e-11)[I][:,None,None,None]*np.eye(8)).all(1)&~bad[I]&(((core+k*rnd)*(1+1e-9)+1e-11)[I]<1)
    # rnd is the allowance derived in proof.md. every leaf must pass with SMIN*rnd. most leaves pass with SLK*rnd, which is tested first. slack = largest factor of rnd that a leaf tolerates
    ok=mat(SLK,np.arange(n));I=np.where(~ok)[0];STAT['leaves']+=int(ok.sum())
    if len(I):
        o=mat(SMIN,I);ok[I]=o;I=I[o];STAT['leaves']+=len(I);STAT['below']+=len(I)
        if len(I):STAT['slack']=min(STAT['slack'],float((((np.linalg.eigvalsh(CO[I])[...,0].min(1)-1e-11)/(1+1e-9)-core[I])/rnd[I]).min()))
    return ok,con,eR
class Pack:
    """several patches of one ring (same nz)"""
    def __init__(s,ring,Q,QP,lam,Rps):
        n=ring.n;D=np.diff(ring.phi)[:,None,None,None,None];s.ring=ring;s.M=np.stack([Q[:,:-1],D*QP[:,:-1],Q[:,1:],D*QP[:,1:]],3);lam=np.concatenate([lam[:,:n],lam[:,:1]],1)
        s.l0=(lam[:,:-1]+lam[:,1:])/2;s.l1=(lam[:,1:]-lam[:,:-1])/2;s.G=np.moveaxis(ring.C,2,0);s.C=np.stack([r[1] for r in Rps]);s.ER=np.stack([r[2] for r in Rps])
    def ev(s,p,j,c,w):
        m_=len(p);ring=s.ring;nz=s.M.shape[4];S=sub1(c[:,0],w[:,0],3);H=HB@S;DH=DB@S[:,:3,:3];Zs=sub1(c[:,1],w[:,1],max(nz-1,ring.dz));AB=sub2(c[:,2],w[:,2],c[:,3],w[:,3],MON3);Mi=s.M[p,j]
        if (w!=1).any():Mi=(np.swapaxes(AB[:,:6,:6],1,2)@Mi.reshape(m_,6,-1)).reshape(m_,24,nz,64);Mi=(np.swapaxes(Zs[:,:nz,:nz],1,2)[:,None]@Mi).reshape(m_,6,4,nz,8,8)
        Ci=(np.swapaxes(AB,1,2)@s.C[p].reshape(m_,10,16)).reshape(m_,10,4,4);d,e=ring.ds+1,ring.dz+1;g=s.G[j]
        Gi=np.stack([np.swapaxes(S[:,:d,:d],1,2)@g[...,q]@Zs[:,:e,:e] for q in range(3)],-1)
        return items2(Mi,Ci,s.ER[p],Gi,ring.ds,ring.dz,ring.err[j],s.l0[p,j]+s.l1[p,j]*c[:,0],s.l1[p,j]*w[:,0],H,DH)
    def adapt(s,cap,chunk=96,maxdepth=14):
        """adaptive check of all patches, returns ok flags per patch, evaluations per patch, axis record per patch (breadth first, 4=leaf)"""
        NP,n=len(s.M),s.ring.n;P=np.repeat(np.arange(NP),n);J=np.tile(np.arange(n),NP);cen=np.zeros((NP*n,4));wid=np.ones((NP*n,4));good=np.ones(NP,bool);cnt=np.zeros(NP,int);rec=[[] for _ in range(NP)]
        for dep in range(maxdepth+1):
            if not len(P):break
            ax=np.full(len(P),4)
            for a in range(0,len(P),chunk):
                sl=slice(a,a+chunk);ok,con,eR=s.ev(P[sl],J[sl],cen[sl],wid[sl]);con[:,2]+=1.5*eR;con[:,3]+=1.5*eR;ax[sl]=np.where(ok,4,con.argmax(1))
            cnt+=np.bincount(P,minlength=NP)
            for q in range(NP):rec[q].append(ax[P==q].astype(np.uint8))
            f=ax<4;P,J,cen,wid,ax=P[f],J[f],cen[f],wid[f],ax[f];nx=np.bincount(P,minlength=NP)*2;good&=~((cnt+nx>cap)|((dep==maxdepth)&(nx>0)));k=good[P];P,J,cen,wid,ax=P[k],J[k],cen[k],wid[k],ax[k];r=np.arange(len(P))
            wid[r,ax]/=2;c1,c2=cen.copy(),cen.copy();c1[r,ax]-=wid[r,ax];c2[r,ax]+=wid[r,ax];P=np.repeat(P,2);J=np.repeat(J,2);cen=np.stack([c1,c2],1).reshape(-1,4);wid=np.repeat(wid,2,0)
        return good,cnt,rec
    def leaves(s,rec,chunk=96):
        """evaluate only the leaves of the recorded trees; returns True if every leaf passes"""
        PP=[];tot=0
        for q in range(len(s.M)):
            n=s.ring.n;J=np.arange(n);cen=np.zeros((n,4));wid=np.ones((n,4));pos=0;R=rec[q]
            while len(J):
                ax=R[pos:pos+len(J)].astype(int);pos+=len(J);assert len(ax)==len(J);l=ax==4;PP.append((np.full(l.sum(),q),J[l],cen[l],wid[l]));f=~l;J,cen,wid,ax=J[f],cen[f],wid[f],ax[f];r=np.arange(len(J));wid[r,ax]/=2;c1,c2=cen.copy(),cen.copy();c1[r,ax]-=wid[r,ax];c2[r,ax]+=wid[r,ax];J=np.repeat(J,2);cen=np.stack([c1,c2],1).reshape(-1,4);wid=np.repeat(wid,2,0)
        P,J,cen,wid=[np.concatenate(v) for v in zip(*PP)];good=np.ones(len(s.M),bool)
        for a in range(0,len(P),chunk):
            sl=slice(a,a+chunk);ok=s.ev(P[sl],J[sl],cen[sl],wid[sl])[0];good[P[sl][~ok]]=False
        return good,len(P)

# =====================================================================================================================
# PART 5. The edge t->1: Taylor models, series, propagation
# =====================================================================================================================

EP=4e-15
# ---------- Taylor models: matrices with polynomial entries (total degree DG) in (xi,lam,eta) in [-1,1]^3, remainder radius R
DG=int('4');MON=sorted([(i,j,k) for i in range(DG+1) for j in range(DG+1) for k in range(DG+1) if i+j+k<=DG],key=lambda m:(sum(m),tuple(-v for v in m)));KM=len(MON);DGS=[[i for i in range(KM) if sum(MON[i])==d] for d in range(DG+1)]
PAIRS=[(i,j,MON.index(tuple(a+b for a,b in zip(MON[i],MON[j])))) for i in range(KM) for j in range(KM) if sum(MON[i])+sum(MON[j])<=DG]
P1=[(i,j,k) for i,j,k in PAIRS if i<4 and j<4 and k<4]
class TM:
    __array_ufunc__=None
    def __init__(s,c,R):s.c=c;s.R=R
    def w(s,o):
        if isinstance(o,TM):return o
        c=np.zeros((len(s.c),)+s.R.shape);c[0]=o;return TM(c,np.zeros_like(s.R))
    def mag(s):return (abs(s.c).sum(0)+s.R)*(1+EP)
    def __add__(s,o):
        o=s.w(o);c=s.c+o.c;return TM(c,(s.R+o.R)*(1+EP)+EP*abs(c).sum(0))
    __radd__=__add__
    def __neg__(s):return TM(-s.c,s.R)
    def __sub__(s,o):return s+(-s.w(o))
    def __rsub__(s,o):return (-s)+o
    def op(s,o,f):
        a,b=s.c,o.c;K=len(a);c=np.zeros((K,)+f(a[0],b[0]).shape);dg=DG if K==KM else 1
        nz=(a!=0).reshape(K,-1).any(1).tolist();ny=(b!=0).reshape(K,-1).any(1).tolist()
        for i,j,k in (PAIRS if K==KM else P1):
            if nz[i] and ny[j]:c[k]+=f(a[i],b[j])
        A=[abs(a[i[0]:i[-1]+1]).sum(0) for i in DGS[:dg+1]];B=[abs(b[i[0]:i[-1]+1]).sum(0) for i in DGS[:dg+1]];sa,sb=sum(A),sum(B)
        R=f(sa,o.R+8*EP*sb)+f(s.R,sb+o.R)
        for d in range(1,dg+1):
            if any(nz[i] for i in DGS[d]) and any(any(ny[i] for i in DGS[e]) for e in range(dg+1-d,dg+1)):R=R+f(A[d],sum(B[dg+1-d:]))
        return TM(c,R*(1+8*EP)+1e-300)
    def low(s):return TM(s.c[:4],(s.R+abs(s.c[4:]).sum(0))*(1+EP))
    def ent(s,m,r):
        """entrywise product with the interval m+-r"""
        c=s.c*m;return TM(c,(s.R*(abs(m)+r)+(abs(s.c).sum(0)+s.R)*r)*(1+EP)+EP*abs(c).sum(0)+1e-300)
    def fr(s):return TM(s.c[...,::-1,:],s.R[...,::-1,:])
    def fc(s):return TM(s.c[...,::-1],s.R[...,::-1])
    def __mul__(s,o):
        if not isinstance(o,TM):c=s.c*o;return TM(c,s.R*abs(o)*(1+EP)+EP*abs(c).sum(0)+1e-300)
        return s.op(o,lambda a,b:a*b)
    __rmul__=__mul__
    def __matmul__(s,o):return s.op(o,lambda a,b:a@b)
    def inv(s):
        g=s.w(1/s.c[0])
        for _ in range(3):g=g*(2.-s*g);g=TM(g.c,0*g.R)
        e=(s*g-1.).mag();
        if not (e<.5).all():raise ZeroDivisionError
        return TM(g.c,g.mag()*e/(1-e)*(1+8*EP))
    def __truediv__(s,o):return s*(o.inv() if isinstance(o,TM) else 1./o)       # 1/o is only used for exact powers of two
    def __rtruediv__(s,o):return s.inv()*o
    def lower(s):return s.c[0]-(abs(s.c[1:]).sum(0)+s.R)*(1+EP)-EP*abs(s.c[0])
    def upper(s):return -(-s).lower()
    def sqrt(s):
        r=s.w(np.sqrt(s.c[0]))
        for _ in range(3):r=(r+s/r)*.5;r=TM(r.c,0*r.R)
        e=(s-r*r).mag();lo=s.lower();l2=r.lower()
        if not ((lo>0)&(l2>0)).all():raise ZeroDivisionError
        return TM(r.c,e/(np.sqrt(lo)+l2)*(1+8*EP))
    def sq(s):return s*s
    def rng(s):return M(s.c[0],((abs(s.c[1:]).sum(0)+s.R)*(1+EP)))
    def iv(s):return IV(s.lower()[...,0,0],s.upper()[...,0,0])
    def sc(s,o):return s*o
def var(c,r,i):
    c=np.asarray(c,float);a=np.zeros((KM,)+c.shape+(1,1));a[0]=c[...,None,None];a[1+i]=np.asarray(r)[...,None,None];return TM(a,EP*abs(a).sum(0))
class J:
    __array_ufunc__=None
    def __init__(s,c,L):s.c=c;s.L=L
    def w(s,o):
        if isinstance(o,J):return o
        z=s.c[0]*0.;return J([z+o,z,z],s.L)
    def val(s):return s.c[0]+(s.c[1]+s.c[2]*s.L)*s.L
    def __add__(s,o):o=s.w(o);return J([a+b for a,b in zip(s.c,o.c)],s.L)
    __radd__=__add__
    def __neg__(s):return J([-a for a in s.c],s.L)
    def __sub__(s,o):return s+(-s.w(o))
    def __rsub__(s,o):return s.w(o)-s
    def __mul__(s,o):
        if not isinstance(o,J):return J([a*o for a in s.c],s.L)
        a,b=s.c,o.c;return J([a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[1]*b[1]+a[2]*b[0]+(a[1]*b[2]+a[2]*b[1]+a[2]*b[2]*s.L)*s.L],s.L)
    __rmul__=__mul__
    def inv(s):
        f=s.c;g0=1./f[0];g1=-(f[1]*g0*g0);return J([g0,g1,-(f[1]*g1+f[2]*g0+f[2]*g1*s.L)/s.val()],s.L)
    def __truediv__(s,o):
        if isinstance(o,J):return s*o.inv()
        return s*(1./o)
    def __rtruediv__(s,o):return s.inv()*o
    def sqrt(s):
        f=s.c;r=f[0].sqrt();r1=f[1]/(r*2.);return J([r,r1,(f[2]-r1*r1)/(s.val().sqrt()+r+r1*s.L)],s.L)
jsqrt=lambda a:a.sqrt()
def params(x,L):
    z=x*0.;z=TM(z.c*0,z.R*0);X=J([x,z,z],L);T=J([z+1.,z-1.,z],L);k3=TM((z+1.).c*np.sqrt(3.),z.R+4e-16)
    A,B=Rq(X,T,jsqrt,J([k3,z,z],L));tr=lambda M:M[0][0]+M[1][1];de=lambda M:M[0][0]*M[1][1]-M[0][1]*M[1][0]
    da,db=de(A),de(B);ab=A[0][0]*B[0][0]+A[0][1]*B[1][0]+A[1][0]*B[0][1]+A[1][1]*B[1][1];ta,tb,q=tr(A),tr(B),ab-da-db
    c00=[v.c[0] for v in (ta,da,tb,db,q)]+[q.c[1]]           # known exactly: 3,0,3,0,0,0
    f=lambda v:v.c[1]+v.c[2]*L;al,dA,be,dB=f(ta),f(da),f(tb),f(db);q2=q.c[2]
    ta,tb=al*L+3.,be*L+3.;sa,sb=(ta*ta-dA*L*4.).sqrt(),(tb*tb-dB*L*4.).sqrt()
    a2,b1=dA*2./(ta+sa),dB*2./(tb+sb);a1,b2=al-a2,be-b1
    s2=(q2-(a1-b2)*(b1-a2))/(sa*sb)
    return dict(a1=a1,a2=a2,b1=b1,b2=b2,s2=s2,c00=c00,dA=dA,dB=dB,al=al,be=be)
class M:
    __array_ufunc__=None
    def __init__(s,m,r=None):s.m=m;s.r=np.zeros_like(m) if r is None else r
    def __add__(s,o):
        m=s.m+o.m;return M(m,(s.r+o.r)*(1+EP)+EP*abs(m))
    def __neg__(s):return M(-s.m,s.r)
    def __sub__(s,o):return s+(-o)
    def __matmul__(s,o):
        a,b=abs(s.m),abs(o.m);return M(s.m@o.m,((s.r@(b+o.r)+a@o.r)+EP*(a@b))*(1+EP)+1e-300)
    def sc(s,o):
        """entrywise product (broadcast)"""
        a,b=abs(s.m),abs(o.m);return M(s.m*o.m,(s.r*(b+o.r)+a*o.r+EP*a*b)*(1+EP)+1e-300)
    def lo(s):return dn(s.m-s.r*(1+EP))
    def hi(s):return up(s.m+s.r*(1+EP))
class LM:
    """F0+l F1, F1 may depend on l"""
    def __init__(s,a,b,L):s.a=a;s.b=b;s.L=L
    def __add__(s,o):return LM(s.a+o.a,s.b+o.b,s.L)
    def __sub__(s,o):return LM(s.a-o.a,s.b-o.b,s.L)
    def __matmul__(s,o):return LM(s.a@o.a,s.a@o.b+s.b@o.a+(s.b@o.b)*s.L,s.L)
    def sc(s,k):return LM(s.a.sc(k),s.b.sc(k),s.L)
    def full(s):return s.a+s.b*s.L
def e(iv):
    m=(iv.lo+iv.hi)/2;return M(m[...,None,None],up(np.maximum(iv.hi-m,m-iv.lo))[...,None,None])
def run(xl,xh,ll,lh,pl,ph,y0,N,full=False):
    sh=xl.shape;hw=lambda a,b:up(np.maximum(b-(a+b)/2,(a+b)/2-a));x=var((xl+xh)/2,hw(xl,xh),0);Lm=var((ll+lh)/2,hw(ll,lh),1);p=var((pl+ph)/2,hw(pl,ph),2)
    P=params(x,Lm);a1,a2,b1,b2=P['a1'],P['a2'],P['b1'],P['b2'];sg=P['s2'].sqrt();s_=sg*Lm;cT=(1.-s_*s_).sqrt();c1=-(sg*sg*Lm)/(cT+1.)
    s=s_.iv();cc=cT.iv();cc=IV(cc.lo,np.minimum(cc.hi,1.))
    const=lambda A:TM(np.concatenate([(np.zeros(sh+A.shape)+A)[None],np.zeros((KM-1,)+sh+A.shape)]),np.zeros(sh+A.shape))
    def put(items,n):
        r=const(np.zeros((n,n)))
        for v,E in items:
            E=np.array(E,float);r=r+v*const(E)
        return r
    E_=lambda *ij:np.array([[1. if (i,j) in ij else 0. for j in range(4)] for i in range(4)])
    H0=np.kron(np.eye(2),1.5*np.ones((2,2)));Z0=np.diag([1.,-1,1,-1]);Zs=np.array([[0,0,0,1.],[0,0,1,0],[0,1,0,0],[1,0,0,0]])
    H1=put([((a1+b1)*.5,E_((0,0),(1,1))),((a1-b1)*.5,E_((0,1),(1,0))),((b2+a2)*.5,E_((2,2),(3,3))),((b2-a2)*.5,E_((2,3),(3,2)))],4);Z1=put([(c1,Z0),(sg,Zs)],4)
    K8=lambda ij,A:np.kron(np.array([[1. if (i,j)==ij else 0. for j in (0,1)] for i in (0,1)]),A)
    def emb(ij,X,f=1.):
        c=np.zeros((KM,)+sh+(8,8));R=np.zeros(sh+(8,8));i,j=ij;c[...,4*i:4*i+4,4*j:4*j+4]=f*X.c;R[...,4*i:4*i+4,4*j:4*j+4]=f*X.R;return TM(c,R)
    Ao=LM(const(K8((0,1),np.eye(4))+K8((1,1),2*Z0)),emb((1,1),Z1,2.),Lm);S=LM(const(K8((1,0),H0)),emb((1,0),H1),Lm);zero=const(np.zeros((8,8)));I8=LM(const(np.eye(8)),zero,Lm)
    A2=Ao@Ao;Pi={2:(A2+Ao.sc(2.)).sc(.125),-2:(A2-Ao.sc(2.)).sc(.125),0:I8-A2.sc(.25)}
    def inv(n,X):
        r=None
        for a in Pi:
            l_=Pi[a]@X
            for b in Pi:
                if a-b==n:continue
                t=(l_@Pi[b]).sc(1./(n-a+b));r=t if r is None else r+t
        return r
    k=[None];g=p*0.+1.
    for n in range(4):k.append((p+1.)*g);g=g*p+1.
    N0=lambda X:LM(zero,X.b,Lm)       # the l^0 part is exactly zero (Kepler)
    P1=inv(1,S.sc(k[1]));SP1=S@P1;r2=S.sc(k[2])+SP1.sc(k[1]);N2=N0(Pi[2]@r2@Pi[0]+Pi[0]@r2@Pi[-2]);P2=inv(2,r2);SP2=S@P2
    r3=S.sc(k[3])+SP1.sc(k[2])+SP2.sc(k[1])-P1@N2;P3=inv(3,r3)
    r4=S.sc(k[4])+SP1.sc(k[3])+SP2.sc(k[2])+(S@P3).sc(k[1])-P2@N2;N4=N0(Pi[2]@r4@Pi[-2])
    L3=P1@N2-N2@P1;L4=P2@N2+N4-L3@P1-N2@P2;Lj=[X.b for X in (N2,L3,L4)]
    HT=const(H0)+H1*Lm;ZT=const(Z0)+Z1*Lm;H=HT.rng();o=IV(np.ones(sh))
    ix=lambda X,i,j:TM(X.c[...,4*i:4*i+4,4*j:4*j+4],X.R[...,4*i:4*i+4,4*j:4*j+4])
    def toT(X):
        l11,l12,l21,l22=[ix(X,i,j) for i in (0,1) for j in (0,1)];return [l12,-l11-(l12@ZT)*2.,l22,-l21-(l22@ZT)*2.]
    TP=[toT(X) for X in Lj];q=y0**-.35;y02=y0*y0
    V=[(TP[0][i]+TP[1][i]+TP[2][i]).low() for i in range(4)];W=[(TP[0][i]*(p*p+p+1.)+TP[1][i]*(p+1.)+TP[2][i]).low() for i in range(4)]
    X=[((TP[0][i]+(TP[1][i]+TP[2][i]*y0)*y0)*y0*y0).low() for i in range(4)]
    top=lambda T:T.mag().max((-1,-2))
    mx=np.array([np.maximum(np.maximum(top(TP[0][i])/q**2,top(TP[1][i])/q**3),top(TP[2][i])/q**4) for i in range(4)])
    yp=y0**5;qj=q**5;Hl=HT.low();pl_=p.low();op=(p+1.).low();Hp=(HT*(p+1.)).low()
    zz=np.array([1.,-1,1,-1]);zi,zk=zz[:,None],zz[None,:];q_=lambda iv:(((iv.lo+iv.hi)/2)[...,None,None],up((iv.hi-iv.lo)/2*(1+EP)+EP*abs(iv.hi))[...,None,None])
    (cm,cr),(sm,sr),(csm,csr),(s2m,s2r),(ccm,ccr)=[q_(v) for v in (cc,s,cc*s,s*s,cc*cc)]
    for j in range(5,N+1):
        D=float(j*j-16);D2=float(j*j-4);E=Hp@W[1]+W[2]@Hp;Zr,Zc=E.fr(),E.fc();f=8/(j*D);g=2/D;h=2/D2
        d=E.ent(1/j+f+cm*(zi-zk)*g-ccm*(zi*zk)*f,cr*abs(zi-zk)*g+ccr*f+4*EP)+(Zr-Zc).ent(sm*g,sr*g+EP)-(Zr.ent(csm*f*zk,csr*f+EP)+Zc.ent(csm*f*zi,csr*f+EP))-Zr.fc().ent(s2m*f,s2r*f+EP)
        F=d+W[0]@Hp;b=F.ent(j/D2-cm*zk*h,cr*h+EP)-F.fc().ent(sm*h,sr*h+EP)
        F=d+Hp@W[0];c=F.ent(j/D2+cm*zi*h,cr*h+EP)+F.fr().ent(sm*h,sr*h+EP)
        a=(b+c).ent(1/j,EP);T=[a,b,c,d]
        for i in range(4):
            V[i]=V[i]+T[i];W[i]=W[i]*pl_+V[i];X[i]=X[i]+T[i].ent(yp,yp*(j+2)*EP);mx[i]=np.maximum(mx[i],top(T[i])/qj)
        yp*=y0;qj*=q
    # tail
    q=float(q)*(1+1e-14);wq=q/(q-1)**2*(1+1e-10);hh=(abs(H.m)+H.r).sum(-1).max(-1);z=cc.hi+s.hi;j=N+1.;Dj=1/j+4*z/(j*j-16)+8*(1+z*z)/(j*(j*j-16))
    tb=j/2;td=(1+ph)*2*hh*wq*tb*Dj*(1+1e-10);okt=((td+(1+ph)*hh*wq)*(j+2*z)/(j*j-4)*(1+1e-10)<tb).all()
    wt=np.array([np.ones(sh),tb*np.ones(sh),tb*np.ones(sh),td]);Mm=(mx/wt).max(0)*(1+1e-9);qy=q*y0*(1+1e-14);tail=Mm*qy**(N+1)/(1-qy)*(1+1e-9)
    X=[TM(X[i].c,X[i].R+(tail*wt[i])[...,None,None]) for i in range(4)]
    return dict(X=X,okt=okt,tail=tail,s=s,c=cc,H=H,HT=HT,P=P)

LA=(1.,.8,.62,.47,.35,.25,.17,.1,.05)
def rat(Nm,Dn):
    """entrywise small f>0 with f*Dn-Nm>0 on the whole box (inf if none found); Dn>0 is checked elsewhere"""
    lo=Dn.lower();ex=np.where(lo>0,Nm.upper()/np.where(lo>0,lo,1.),np.inf);r=np.maximum(Nm.c[0]/Dn.c[0],0.);ex=np.maximum(ex,r)*(1+1e-9)+1e-6;out=np.full(r.shape,np.inf)
    with np.errstate(all='ignore'):
        for la in LA:
            t=r+la*(ex-r);t=np.where(np.isfinite(t),t,1e9);ok=((Dn.ent(t,0*t)-Nm).lower()>0)&(t<1e8);out=np.where(ok,np.minimum(t,out),out)
    return out
def edge_prove(xl,xh,ll,lh,pl,ph,y0,N,copy):
    """copy: index array 0/1 of the dominant copy (same for the whole batch)"""
    r=run(xl,xh,ll,lh,pl,ph,y0,N);D=[2*copy,2*copy+1];S=[2-2*copy,3-2*copy];X=r['X']
    g=lambda k,I,J:TM(X[k].c[...,I[0]:I[1]+1,J[0]:J[1]+1],X[k].R[...,I[0]:I[1]+1,J[0]:J[1]+1])
    dd=[g(k,D,D) for k in range(4)];pos=np.all([x.lower()>0 for x in dd],axis=(0,-1,-2))&r['okt']
    mx=lambda a:np.max(a,axis=(-1,-2))
    ph0=np.max([mx(rat(sg*1.*g(k,I,J)if sg>0 else -g(k,I,J),dd[k])) for k in range(4) for I,J in ((D,S),(S,D)) for sg in (1,-1)],0)
    ps=np.max([mx(rat(-g(k,S,S),dd[k])) for k in range(4)],0);Ga=np.max([mx(rat(g(k,S,S),dd[k])) for k in range(4)],0)
    flr=lambda T:TM(T.c[...,::-1,:],T.R[...,::-1,:]);flc=lambda T:TM(T.c[...,::-1],T.R[...,::-1])
    H=r['HT'];Hd=TM(H.c[...,D[0]:D[1]+1,D[0]:D[1]+1],H.R[...,D[0]:D[1]+1,D[0]:D[1]+1])
    ze=np.max([mx(rat(flr(dd[k]),dd[k])) for k in (2,3)]+[mx(rat(flc(dd[k]),dd[k])) for k in (1,3)]+[mx(rat(flr(Hd),Hd))],0);pos&=(Hd.lower()>0).all((-1,-2))
    Hs=TM(H.c[...,S[0]:S[1]+1,S[0]:S[1]+1],H.R[...,S[0]:S[1]+1,S[0]:S[1]+1]);pos&=(Hs.lower()>0).all((-1,-2))
    s=r['s'].hi;f,q,G,z=ph0.copy(),ps.copy(),Ga.copy(),ze.copy()
    with np.errstate(all='ignore'):
        def step(f,q,G,z):
            ka=4+8*s*f*z;yk=y0**(-ka)*(1+1e-12);I=ze*(yk-1)/ka*(1+1e-10);m=np.maximum(G,q);return ph0+2*s*I*(1+m+2*f*f),ps+4*s*f*I*(1+q),Ga+4*s*f*I*(1+G),ze*yk
        for _ in range(40):f,q,G,z=[np.minimum(v,1e3) for v in step(f,q,G,z)]
        f,q,G,z=f*1.01+.002,q*1.01+.002,G*1.01+.002,z*1.01;n=step(f,q,G,z);good=(n[0]<f)&(n[1]<q)&(n[2]<G)&(n[3]<z)
    return pos&good&(q<1),dict(pos=pos,ph0=ph0,ps=ps,G=Ga,ze=ze,q=q)

def negdet(xl,xh,ll,lh):
    hw=lambda a,b:up(np.maximum(b-(a+b)/2,(a+b)/2-a));P=params(var((xl+xh)/2,hw(xl,xh),0),var((ll+lh)/2,hw(ll,lh),1));return ((P['dA']*P['dB']).upper()<0)[...,0,0]

X0=3**-.5
def dif(P,L):
    a,b,dA,dB=P['al'],P['be'],P['dA'],P['dB'];return b-a,(b*6.+L*b*b-dB*4.)-(a*6.+L*a*a-dA*4.)
def DOM_away(xs,ls):
    xl,ll=[v.ravel() for v in np.meshgrid(xs[:-1],ls[:-1],indexing='ij')];xh,lh=[v.ravel() for v in np.meshgrid(xs[1:],ls[1:],indexing='ij')]
    hw=lambda a,b:up(np.maximum(b-(a+b)/2,(a+b)/2-a));L=var((ll+lh)/2,hw(ll,lh),1);P=params(var((xl+xh)/2,hw(xl,xh),0),L);D=dif(P,L);s=np.where(xl>X0,-1,1)
    return min((np.where(s>0,d.lower()[...,0,0],-d.upper()[...,0,0])).min() for d in D)
def DOM_near(w,n,ls):
    xs=np.linspace(X0-w,X0+w,n+1);xl,ll=[v.ravel() for v in np.meshgrid(xs[:-1],ls[:-1],indexing='ij')];xh,lh=[v.ravel() for v in np.meshgrid(xs[1:],ls[1:],indexing='ij')]
    hw=lambda a,b:up(np.maximum(b-(a+b)/2,(a+b)/2-a));L=var((ll+lh)/2,hw(ll,lh),1);x=var((xl+xh)/2,hw(xl,xh),0);ta,da,tb,db,q=trd(DV(x,[x*0.+1.]),L)
    return max((D.c[1]+D.c[2]*L).g[0].upper().max() for D in (tb-ta,tb*tb-db*4.-ta*ta+da*4.))
def trd(x,L):
    z=x*0.;X=J([x,z,z],L);T=J([z+1.,z-1.,z],L);zz=x.v*0.;k3=TM((zz+1.).c*np.sqrt(3.),zz.R+4e-16);A,B=Rq(X,T,jsqrt,J([z+DV(k3,[zz]),z,z],L));tr=lambda M:M[0][0]+M[1][1];de=lambda M:M[0][0]*M[1][1]-M[0][1]*M[1][0]
    return tr(A),de(A),tr(B),de(B),None

NN=lambda y:int((17 if y>.96 else 14)/(1-y))+60
EDGE_N={y:NN(y) for y in (.922,.937,.952,.968,.971)};EDGE_N[.974]=900      # number of series terms

MAIN=((.25,1.,0.,.86),(.5,.65625,.86,.92))       # the two main rectangles
NCELL=66194                                       # number of cells tested by claim 4

# =====================================================================================================================
# PART 7. The exceptional set: exact cover check, and the test of a box in numpy (a second implementation of the C++ test with the same formulas)
# =====================================================================================================================
EDGE=(1.35,1.45,1.57,1.73,1.93,2.2,2.55,3.0,3.6,4.4,5.4,6.8,8.4,10.2)+tuple(round(12.2+2*i,1) for i in range(18))   # bands in -log(beta)
TAIL=31;BIN=(4.,6.,4.,1.);GS,AS=1e-10,1e-5                      # band 31 is -log(beta)>=46.2 with the end points GS, AS of Section 6.9
class XB:
    """complex ball with a relative allowance of 1e-14 per operation. Element 0 of every array is the centre of the box"""
    __array_ufunc__=None
    def __init__(s,c,r=0.):s.c=np.asarray(c,complex);s.r=np.asarray(r)+0*np.abs(s.c)
    of=staticmethod(lambda o:o if isinstance(o,XB) else XB(o))
    mk=staticmethod(lambda c,r:XB(c,r*(1+1e-13)+np.abs(c)*1e-14))
    def __add__(s,o):o=XB.of(o);return XB.mk(s.c+o.c,s.r+o.r+1e-14*(abs(s.c)+abs(o.c)))
    __radd__=__add__
    def __neg__(s):return XB(-s.c,s.r)
    def __sub__(s,o):return s+(-XB.of(o))
    def __rsub__(s,o):return XB.of(o)+(-s)
    def __mul__(s,o):o=XB.of(o);return XB.mk(s.c*o.c,abs(s.c)*o.r+s.r*abs(o.c)+s.r*o.r)
    __rmul__=__mul__
    def zero(s):                                             # |s-s(centre)|<|s(centre)| on the boundary, so s has no zero inside
        if s.c.ndim:c=s.c.flat[0];assert (np.abs(s.c-c)+s.r+2*s.r.flat[0]<np.abs(c)*.9999).all(),'zero not excluded'
    def inv(s):a=abs(s.c);s.zero();assert (a>s.r*1.0001).all(),'pole';return XB.mk(1/s.c,s.r/(a*(a-s.r)))
    def __truediv__(s,o):return s*XB.of(o).inv()
    def __rtruediv__(s,o):return XB.of(o)*s.inv()
    def sqrt(s):s.zero();assert (s.c.real>s.r).all(),'branch';return XB.mk(np.sqrt(s.c),s.r/np.sqrt(np.abs(s.c)-s.r))
class XD:
    """value and two partial derivatives, each a ball"""
    __array_ufunc__=None
    def __init__(s,v,a=0.,b=0.):s.v,s.a,s.b=XB.of(v),XB.of(a),XB.of(b)
    of=staticmethod(lambda o:o if isinstance(o,XD) else XD(o))
    def __add__(s,o):o=XD.of(o);return XD(s.v+o.v,s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s):return XD(-s.v,-s.a,-s.b)
    def __sub__(s,o):return s+(-XD.of(o))
    def __rsub__(s,o):return XD.of(o)+(-s)
    def __mul__(s,o):o=XD.of(o);return XD(s.v*o.v,s.a*o.v+s.v*o.a,s.b*o.v+s.v*o.b)
    __rmul__=__mul__
    def inv(s):i=s.v.inv();j=-(i*i);return XD(i,j*s.a,j*s.b)
    def __truediv__(s,o):return s*XD.of(o).inv()
    def __rtruediv__(s,o):return XD.of(o)*s.inv()
    def sqrt(s):q=s.v.sqrt();i=(q*2.).inv();return XD(q,i*s.a,i*s.b)
def xmetric(x,t,sqrt,K):
    r,b,h,d,mt,n=geom(x,t,sqrt,K);return [(1.-t)/mt+.5*(r*r),.5*(x*b+1.),1./n+.5*(h*h)]
def xmat(o):return np.moveaxis(np.array([[o[0],o[1]],[o[1],o[2]]]),[0,1],[-2,-1])
xn=lambda M:np.linalg.norm(M,2,axis=(-2,-1))
XJ=np.kron(np.array([[0,-1.],[1,0]]),np.eye(2))
class XBox:
    """frames at the centre of a box and bounds for the deviation of R and of the metric on complex neighbourhoods"""
    def __init__(b,xc,tc,wx,wt):
        b.p=(xc,tc,wx,wt);b.R0=Rmat(xc,tc);b.gi=xmat(xmetric(xc,tc,np.sqrt,np.sqrt(3.)));b.Lc=np.linalg.cholesky(b.gi);O=np.zeros((4,4));d=[]
        for i in (0,2):S=np.linalg.solve(b.Lc,b.R0[i:i+2,i:i+2]@b.Lc);w,V=np.linalg.eigh((S+S.T)/2);O[i:i+2,i:i+2]=b.Lc@V;d+=list(w)
        b.O=O;b.iO=iO=np.linalg.inv(O);b.d=np.array(d);b.s=s=np.maximum(2*abs(b.d),1.)**.25;b.J=iO@XJ@O;b.f=lambda M:(iO@M@O)/s[:,None]/s;b.S=np.concatenate([s,1/s])
        b.nR=xn(b.f(b.R0));b.nA=(s*s).max();b.nI=(1/s**2).max();b.nJ=max(xn(b.J*s[:,None]/s),xn(b.J/s[:,None]*s))
        L0=np.zeros((8,8));L0[:4,:4]=np.eye(4)/2;L0[4:,4:]=-np.eye(4)/2;L0[:4,4:]=np.diag(s*s);L0[4:,:4]=2*b.f(b.R0)
        b.Lam=np.cumsum(np.linalg.eigvalsh((L0+L0.T)/2)[::-1])[:4];b.Ak=np.arange(1,5)*xn((L0-L0.T)/2)
    def dev(b,rho,m=48):
        xc,tc,wx,wt=b.p;th=2*np.pi*(np.arange(m)+.5)/m;z=(rho*np.exp(1j*th)+np.exp(-1j*th)/rho)/2;q=np.pi/m*(rho+1/rho)/2*1.0001;X,T=np.meshgrid(z,z[:m//2],indexing='ij')
        xs,ts=np.append(xc,xc+wx*X.ravel()),np.append(tc,tc+wt*T.ravel());ex,et=np.append(1e-16,np.full(X.size,q*wx)),np.append(1e-16,np.full(X.size,q*wt));K=XB(np.sqrt(3.),2e-16);sq=lambda a:a.sqrt()
        A=XD(XB(xs,ex),1.,0.),XD(XB(ts,et),0.,1.);P=XB(xs,1e-16),XB(ts,1e-16);mg=lambda v:np.abs(v.c)+v.r;mean=lambda D,p:XB(p.c,p.r+mg(D.a)*ex+mg(D.b)*et)
        M,M0,g,g0=Rq(*A,sq,XD(K)),Rq(*P,sq,K),xmetric(*A,sq,XD(K)),xmetric(*P,sq,K);N=len(xs);C=np.zeros((N,4,4),complex);r=np.zeros((N,4,4))
        for s in (0,1):
            for i in (0,1):
                for j in (0,1):e=mean(M[s][i][j],M0[s][i][j]);C[:,2*s+i,2*s+j]=e.c;r[:,2*s+i,2*s+j]=e.r
        dR=(xn(b.f(C-b.R0))+np.sqrt((((np.abs(b.iO)/b.s[:,None])@r@(np.abs(b.O)/b.s))**2).sum((-1,-2)))).max();e=[mean(p,q) for p,q in zip(g,g0)];E,Er=xmat([v.c for v in e])-b.gi,xmat([v.r for v in e]);eps=0.
        # Lemma 12: X=O^-1 (inverse metric at z) O^-T - 1 for each block, eps bounds s^-1 X s and s X s^-1
        for i in (0,2):
            for w in (b.s[i:i+2],1/b.s[i:i+2]):l=b.iO[i:i+2,i:i+2]/w[:,None];r2=b.iO[i:i+2,i:i+2].T*w;eps=max(eps,(xn(l@E@r2)+np.sqrt(((np.abs(l)@Er@np.abs(r2))**2).sum((-1,-2)))).max())
        eps+=1e-13;assert eps<.99;return dR*(1+1e-9)+1e-13,(1+eps)/(1-eps)*(1+1e-9)
def xinv(a):
    r=np.zeros_like(a);r[0]=1/a[0]
    for k in range(1,len(a)):r[k]=-(a[1:k+1]*r[k-1::-1][:k]).sum(0)*r[0]
    return r
def xmul(a,b):return np.array([(a[:k+1]*b[k::-1][:k+1]).sum(0) for k in range(len(a))])
def xexp(c0,rate,n):
    r=[c0]
    for k in range(1,n+1):r.append(r[-1]*rate/k)
    return np.array(r)
def xcells(b,gs,as_,n,mul=1,junction=False,tail=False):
    """series of (alpha,kappa,gamma), eta, width, kind and end values on the cells of the half orbit. b: array of values of beta (complex allowed)"""
    b=np.asarray(b);o=b*0+1.;b2=b*b;out=[];cn=lambda L:mul*max(1,int(np.ceil(L/.25-1e-9)));V=np.arcsinh(1.);m=cn(V);h=V/m
    for i in range(m):
        ep,em=xexp(np.exp(i*h)/2*o,1,n),xexp(np.exp(-i*h)/2*o,-1,n);ch,sh=ep+em,ep-em;De=b2*xmul(sh,sh);De[0]+=1;ka=ch*0;ka[0]=2
        out.append((xinv(ch),ka,2*(1+b2)*xmul(ch,xinv(De)),0.,h*o,0,np.cosh(i*h),np.cosh((i+1)*h)))
    def mid(a,g,h,kind,pm):                                    # a, g: values at the left ends
        a2,g2=xexp(a*a,2,n),xexp(g*g,-2,n);a2[0]+=1;g2[0]+=1;out.append((xinv(g2),xexp(2*g,-1,n),2*(1+b2)*xinv(a2),.5,h,kind,pm,abs(g).max()))
    m=cn(-np.log(gs));h=-np.log(gs)/m
    for i in range(m):g=np.exp(-i*h);mid(b/g if not tail else 0*o,g*o,h*o,1,abs(b).max()/g*np.exp(h) if not tail else 0.)
    sp=len(out)
    if junction:
        L=np.log(as_*gs)-np.log(b);m=max(1,int(np.ceil(abs(L).max()/.25)))
        for i in range(m):a=b/gs*np.exp(L*i/m);mid(a,b/a,L/m,4,0.)
    m=cn(-np.log(as_));h=-np.log(as_)/m
    for i in range(m):a=as_*np.exp(i*h);mid(a*o,b/a if not tail else 0*o,h*o,2,a*np.exp(h))
    m=cn(np.pi/2);h=np.pi/2/m
    for i in range(m):
        E=np.pi/2+i*h;rh=np.array([-(1-b2)*np.cos(E+k*np.pi/2)/float(math.factorial(k)) for k in range(n+1)]);rh[0]+=1+b2;ka=rh*0;ka[0]=2*b;ga=rh*0;ga[0]=1+b2;out.append((xinv(rh),ka,ga,0.,h*o,3,0.,0.))
    return out,sp
def xstep(R,J,c):
    """propagator of one cell for all parameters: R has shape (P,4,4), the series have P columns"""
    al,ka,ga,eta,h=c[:5];n=len(al)-1;ex=(...,None,None);P=len(R);I=np.eye(8)+0*h[0];y=[np.broadcast_to(I[:4],(P,4,8))];p=[np.broadcast_to(I[4:],(P,4,8))];z=[];zz=[];cv=lambda s,q,k:sum(s[j][ex]*q[k-j] for j in range(k+1))
    for k in range(n):z.append(p[k]-J@cv(ka,y,k));a=cv(al,z,k);zz.append(a);y.append((a+eta*y[k])/(k+1));p.append((R@cv(ga,y,k)-J@cv(ka,zz,k)-eta*p[k])/(k+1))
    s=np.concatenate([y[n],p[n]],-2)
    for k in range(n-1,-1,-1):s=s*h[ex]+np.concatenate([y[k],p[k]],-2)
    return s
XP,XQ=[0,1,6,7],[4,5,2,3]
def xinvariants(N,gi,O):
    """e_1,e_2,e_3,e_4 of G=N_PP K_PP, K=N^-1, for N in the frame O. gi: inverse metric"""
    g=np.linalg.inv(gi);H=[np.swapaxes(O[i:i+2,i:i+2],-1,-2)@g@O[i:i+2,i:i+2] for i in (0,2)];WQ=np.zeros(N.shape[:-2]+(4,4),N.dtype);WP=WQ.copy()
    for q,s in ((0,-1),(1,1)):e=slice(2*q,2*q+2);WQ[...,e,e]=s*H[q];WP[...,e,e]=s*np.linalg.inv(H[q])
    A=N[...,XP,:][...,XP];K=WP@np.swapaxes(N[...,XQ,:][...,XQ],-1,-2)@WQ;G=A@K;tr=lambda M:np.trace(M,axis1=-2,axis2=-1)
    ix=[[j for j in range(4) if j!=i] for i in range(4)];mi=lambda M:np.array([[np.linalg.det(M[...,ix[i],:][...,ix[j]]) for j in range(4)] for i in range(4)]);return np.array([tr(G),(tr(G)**2-tr(G@G))/2,(mi(A)*np.swapaxes(mi(K),0,1)).sum((0,1)),np.linalg.det(A)*np.linalg.det(K)])
class XPath:
    """norms of the centre propagators and chain bounds (Section 6.5)"""
    def __init__(s,B,b,gs,as_,tail=False):
        s.B,s.b,s.gs,s.as_,s.tail=B,b,gs,as_,tail;assert gs<1 and as_<1;c,s.sp=xcells(np.array([b]),gs,as_,16,2,False,tail);s.c=c;M=s.M=len(c);R=(B.iO@B.R0@B.O)[None];S=[xstep(R,B.J,q)[0]*B.S[:,None]/B.S for q in c]
        s.nb=np.zeros((4,M+1,M+1));s.ns=np.array([xn(q) for q in S])*(1+1e-9)
        for lo,hi in ((0,s.sp),(s.sp,M)):
            for j in range(lo,hi+1):
                X=np.eye(8);s.nb[:,j,j]=1
                for i in range(j,hi):X=S[i]@X;v=np.linalg.svd(X,compute_uv=False)[:4];s.nb[:,i+1,j]=np.cumprod(v*(1+1e-10)+1e-13*v[0])
    def chain(s,k,dl):
        dk=(s.ns+dl)**k-s.ns**k;B=s.nb[k-1];r=[]
        for lo,hi in ((0,s.sp),(s.sp,s.M)):
            n=np.zeros(s.M+1);n[lo]=1
            for i in range(lo+1,hi+1):n[i]=B[i,lo]+(B[i,lo+1:i+1]*dk[lo:i]*n[lo:i]).sum()
            r.append(n[hi])
        return r
    def deltas(s,dR,re=0.,im=0.):
        B,b=s.B,s.b;bb=b*b;t=np.hypot(re,im);E1,E2=np.expm1(t),np.expm1(2*t);dX=bb*E2;X=bb*(1+E2);er=np.exp(re);wide=im>np.pi/4*(1-1e-9);dl=[]
        for al,ka,ga,eta,h,kind,p,q in s.c:
            A,den,dA,dAK,dAKK=1.,1.,0.,0.,0.
            if kind==0:den=1-X;A,AK,AKK,Gm,dG=1/p,2/p,4/p,2*q*(1+bb),2*q*dX
            elif kind==1:den=1-(p*er)**2;AK,AKK,Gm,dG=2*q,min(4.,4*q*q),2*(1+bb),2*dX+2*(1+bb)*p*p*E2
            elif kind==2:den=1-(q*er)**2;AK,AKK,Gm,dG,dA=2*q,min(4.,4*q*q),2*(1+bb),2*dX,q*q*E2
            else:den=1-X;AK,AKK,Gm,dG,dA=2*b,4*bb,1+bb,dX,dX
            if not wide:den=1.
            assert den>.3,'den'
            if kind<2:dG/=den
            else:dA/=den;dAK=(2*q if kind==2 else 2*b)*(E1/den+dA);dAKK=4*dA
            D=dAK*B.nJ+max(dA*B.nA,(Gm+dG)*dR+dG*B.nR+dAKK*B.nI);L=eta+AK*B.nJ+max(A*B.nA,Gm*B.nR+AKK*B.nI);h=float(abs(h[0]));dl.append(h*D*np.exp(h*(L+D))+1e-10)
        return np.array(dl)
    def bound(s,re,im,gap,dR,kW):
        """log of the bound of |f_k| exp(2 Lam_k Re eta)/binom(4,k), k=1,2,3,4"""
        B,b=s.B,s.b;bb=b*b;t=np.hypot(re,im);E2=np.expm1(2*t);dX=bb*E2;X=bb*(1+E2);dl=s.deltas(dR,re,im);wide=im>np.pi/4*(1-1e-9);a2=b*np.exp(gap);assert not wide or a2<.3;dn=1-a2 if wide else 1.
        dL=max((2*(1+X)*dR+2*dX*B.nR+2*bb*B.nR+2*(1+X)*a2*(B.nR+dR)+4*a2*B.nI)/dn,a2*B.nA/dn)+2*np.sqrt(a2)*B.nJ/dn
        return np.array([2*(np.log(np.prod(s.chain(k,dl)))+gap*B.Lam[k-1]+im*B.Ak[k-1]+np.hypot(gap+re,im)*k*dL)+k*np.log(kW) for k in (1,2,3,4)])
xnode=lambda n:np.cos(np.pi*(np.arange(n)+.5)/n)
def xhalves(n):V=np.linalg.inv(np.polynomial.chebyshev.chebvander(xnode(n),n-1));return [V@np.polynomial.chebyshev.chebvander((xnode(n)+s)/2,n-1) for s in (-1,1)]
def xleaves(q,lim,kmax):
    """bisection: on every leaf |p_k|>lim_k for some k<kmax. returns flag, number of leaves, smallest margin"""
    q=q[:kmax];lim=np.array(lim[:kmax]);Hs=[xhalves(m) for m in q.shape[1:]];st=[(q,0)];cnt=0;worst=np.inf
    while st:
        q,d=st.pop();a=np.abs(q);tot=a.sum((1,2,3));m=2*a[:,0,0,0]-tot
        if (m/lim).max()>1:cnt+=1;worst=min(worst,(m/lim).max());continue
        if d>=90 or cnt>50000:return False,cnt,worst
        k=(m/tot).argmax();ax=int(np.argmax([a[k].sum()-np.take(a[k],0,c).sum() for c in range(3)]));st+=[(np.moveaxis(np.tensordot(H,q,(1,ax+1)),0,ax+1),d+1) for H in Hs[ax]]
    return True,cnt,worst
def xcoef(f):
    for ax in (1,2,3):n=f.shape[ax];f=np.moveaxis(np.tensordot(np.linalg.inv(np.polynomial.chebyshev.chebvander(xnode(n),n-1)),f,(1,ax)),0,ax)
    return f
def xbox(I):return XBox(.25+(I[1]+I[3]/2)/1024,.86+(I[2]+I[4]/2)*.00025,I[3]/2048+1e-12,I[4]*.000125+1e-12)
def xgrid(B,n,Rf=None):
    """R in the frame O and the inverse metric on the n x n Chebyshev grid of the box"""
    xc,tc,wx,wt=B.p;X,T=[v.ravel() for v in np.meshgrid(xc+wx*xnode(n),tc+wt*xnode(n),indexing='ij')];return (B.iO@Rmat(X,T)@B.O,xmat(xmetric(X,T,np.sqrt,np.sqrt(3.)))) if Rf is None else (Rf(X,T),np.broadcast_to(B.gi,(len(X),2,2)))   # Rf: a matrix in the frame O, with the metric of the centre
def xprops(B,cells,nx,P,m=9,Rf=None):
    """propagators of the cells on the nx x nx grid for P values of beta, by interpolation of each cell propagator from an m x m grid (it is entire in R)"""
    Rm=np.repeat(xgrid(B,m,Rf)[0],P,0);V=np.polynomial.chebyshev.chebvander(xnode(nx),m-1)@np.linalg.inv(np.polynomial.chebyshev.chebvander(xnode(m),m-1))
    for c in cells:c=tuple(np.tile(v,(1,m*m)) for v in c[:3])+(c[3],np.tile(c[4],m*m));S=xstep(Rm,B.J,c).reshape(m,m,P,8,8);yield np.einsum('ai,bj,ijpuv->abpuv',V,V,S,optimize=True).reshape(nx*nx*P,8,8)
def xtest(I,Rf=None):
    """the test of one line of the certificate, bands 0 to 30. Double precision at the nodes, so rounding is not bounded here"""
    np.seterr(over='ignore',invalid='ignore')                # e_3 and e_4 may overflow in bands where they are not used
    band,_,_,_,_,rx,rz,nx,nz,order,kmax=I;nx,nz,kmax=int(nx),int(nz),int(kmax);lb=-(EDGE[band]+EDGE[band+1])/2;h=(EDGE[band+1]-EDGE[band])/2+1e-12;re,im=h*(rz+1/rz)/2,h*(rz-1/rz)/2
    B=xbox(I);b=np.exp(lb);gs=np.sqrt(b)*np.exp(re/2);G=XPath(B,b,gs,gs);bd=G.bound(re,im,re,*B.dev(rx));z=xnode(nz);cs,_=xcells(np.exp(lb+h*z),gs,gs,18,1,True);N=None
    for S in xprops(B,cs,nx,nz,9,Rf):N=S if N is None else S@N
    f=xinvariants(N,np.repeat(xgrid(B,nx,Rf)[1],nz,0),B.O)*np.exp(2*B.Lam[:,None]*h*np.tile(z,nx*nx));q=xcoef(f.reshape(4,nx,nx,nz));sz=np.abs(q).sum((1,2,3))
    Sx,Sz=1/(1-1/rx),1/(1-1/rz);tx,tz=rx**-float(nx)*Sx,rz**-float(nz)*Sz;ip=16*np.array(BIN)*np.exp(bd)*(2*tx*Sx*Sz+Sx*Sx*tz);return xleaves(q,np.array(BIN)*np.exp(2*B.Lam*h)+ip,kmax)+(ip/sz,sz)
def xmodel(B,nx):
    """the two parts F_A, F_B of the model N = e^{l_A T} F_A + e^{l_B T} F_B of Section 6.9 on the grid, with the exponents l_A, l_B"""
    R,gi=xgrid(B,nx);ev=[np.linalg.eigvals(R[:,i:i+2,i:i+2]).real.max(-1) for i in (0,2)];l=[np.sqrt(.25+2*v) for v in ev];cs,sp=xcells(np.array([0.]),GS,AS,18,1,False,True);N=[np.eye(8)]*2
    for i,S in enumerate(xprops(B,cs,nx,1)):N[int(i>=sp)]=S@N[int(i>=sp)]
    F=[]
    for q in (0,1):r=R[:,2*q:2*q+2,2*q:2*q+2];tr,la=np.trace(r,axis1=1,axis2=2),l[q][:,None,None];r1=ev[q];p=(r-(tr-r1)[:,None,None]*np.eye(2))/(2*r1-tr)[:,None,None]/(2*la);Pi=np.zeros((len(R),8,8));e,e4=slice(2*q,2*q+2),slice(4+2*q,6+2*q);Pi[:,e,e]=(la+.5)*p;Pi[:,e,e4]=p;Pi[:,e4,e]=2*r1[:,None,None]*p;Pi[:,e4,e4]=(la-.5)*p;F.append(N[1]@Pi@N[0])
    return F,gi,l
def xtail(I):
    """the same for band 31 (Section 6.9). The distance eps to the model is estimated here without the change of frame"""
    rx,nx=I[5],int(I[7]);T0=np.log(AS*GS)+EDGE[TAIL];B=xbox(I);G=XPath(B,0.,GS,AS,True);dR,kW=B.dev(rx);n=[G.chain(k,G.deltas(dR)) for k in (1,2)];m=[G.chain(k,G.deltas(B.dev(1.)[0])) for k in (1,2)];d=B.d;tp=[max(d[:2]),max(d[2:])];lo=[min(d[:2]),min(d[2:])];pr=[]
    for a,u in zip(tp,lo):l=np.sqrt(.25+2*a);z=l-1;s2=max(1.,np.sqrt(2*abs(u)));mm=max(1.,1/(2*l-1),(z+.5+s2)/(z*z-abs(.25+2*u)));assert 1/mm>2*dR;pr.append(1/(1/mm-2*dR))
    F,gi,l=xmodel(B,nx)
    mg=.05*max(np.ptp(l[0]),np.ptp(l[1]));A0,A1,B0,B1=l[0].min()-mg,l[0].max()+mg,l[1].min()-mg,l[1].max()+mg;ul=1/(1+np.exp(-(A0-B1)*T0)) if A0>B1 else 0.;uh=1/(1+np.exp((B0-A1)*T0)) if B0>A1 else 1.
    u=(ul+uh)/2+(uh-ul)/2*xnode(3);e1=np.array([xinvariants(v*F[0]+(1-v)*F[1],gi,B.O)[0] for v in u]).T;c2=xinvariants(F[0]+F[1],gi,B.O)[1];q=xcoef(np.array([e1,np.repeat(c2[:,None],3,1)]).reshape(2,nx,nx,3));sz=np.abs(q).sum((1,2,3));S=1/(1-1/rx)
    ip=32*S*S*rx**-float(nx)*np.array([4*kW*(np.prod(n[0])*max(pr))**2,6*kW**2*(np.prod(n[1])*pr[0]*pr[1])**2]);dm=2*GS*B.nJ+AS**2*B.nR;w=np.exp(-(min(A0,B0)-.71)*T0);eps=np.array([4*2*np.prod(m[0])**2*(dm+w),6*2*np.prod(m[1])**2*(2*dm+w)])
    return xleaves(q,ip+eps+1e-30*sz,2)+((ip+eps)/sz,sz)
def exceptional_cells():
    """cells of the 768 x 560 grid that can meet the exceptional set (the cells of claim 4 on which det R<0 is not certified)"""
    nx,nt=768,560;X=np.linspace(.25,1,nx+1);T=np.linspace(.86,1,nt+1);i,j=[v.ravel() for v in np.meshgrid(range(nx),range(nt),indexing='ij')];led=np.array([min(l for a,b,l in LEDGE if X[q+1]>=a-1e-12 and X[q]<=b+1e-12) for q in range(nx)])
    k=(1-T[j]>led[i])&~((X[i]>=.5-1e-12)&(X[i+1]<=.65625+1e-12)&(T[j+1]<=.92+1e-12));i,j=i[k],j[k];g=negdet_iv(X[i]-1e-14,X[i+1]+1e-14,T[j]-1e-14,T[j+1]+1e-14);E=np.zeros((nx,nt),bool);E[i[~g],j[~g]]=True;return E
def xcover(C,E,skip=-1):
    """integers only: every exceptional cell lies in a box of every band"""
    U=np.zeros((TAIL+1,)+E.shape,bool)
    for n,c in enumerate(C):
        if n!=skip:U[c[0],c[1]:c[1]+c[3],c[2]:c[2]+c[4]]=True
    return [bool((U[r]|~E).all()) for r in range(TAIL+1)]
def readcert():
    L=[l.split() for l in open('exceptional_boxes.txt') if l[0]!='#'];return [tuple(int(v) for v in l[:5])+(float(l[5]),float(l[6]))+tuple(int(v) for v in l[7:]) for l in L]
def xsample(C,L,rng):
    """the three smallest margins, the five smallest outside the slow bands 26 to 30, the four largest trees, and one random line of every band"""
    w=np.array([l[7] for l in L],float);v=np.array([l[6] for l in L],int);b=np.array([c[0] for c in C]);o=np.argsort(w);return sorted(set(o[:3].tolist())|set(o[(b[o]<26)|(b[o]>30)][:5].tolist())|set(np.argsort(-v)[:4].tolist())|{int(rng.choice(np.flatnonzero(b==r))) for r in range(TAIL+1)})
def readlog():
    """the lines of the complete C++ run, by line number, and its last line"""
    D={};last=''
    for l in open('runs/check_exceptional.txt'):
        f=l.split()
        if l[0] not in '#S':D[int(f[0])]=[int(v) for v in f[1:6]]+[int(f[7]) if f[6]=='ok' else -1]*2+[float(f[8])]+[float(v) for v in f[9:17]]
        elif l[0]=='S':last=l.strip()
    return [D.get(n) for n in range(max(D)+1)],last
def xlines(C,L,sel,show=False):
    """numpy test of selected lines, with the sizes compared to the C++ run"""
    ok=True;dev=[0,0,0,0];bad=0;wm=9e9
    # In band 31 the two programs choose different ranges of the third variable u. S1 depends on that range, so only S2 is compared there.
    for n in sel:
        try:q=(xtail if C[n][0]==TAIL else xtest)(C[n])
        except AssertionError as ex:q=(False,0,0,0,[0]*4)
        g=[abs(a/b-1) for a,b in zip(q[4],L[n][12:16]) if b>0][:max(2,C[n][10])];g=[0.,g[1]] if C[n][0]==TAIL else g;o=bool(q[0]) and max(g[:2])<1e-6 and max(g)<1e-2;dev=[max(a,b) for a,b in zip(dev,g+[0]*4)];bad+=not o;wm=min(wm,q[2])
        if show:print(n,*C[n][:5],"ok" if o else "FAIL",q[1],"%.4g"%q[2]," ".join("%.9e"%v for v in q[4]),flush=True)
    return bad,dev,wm
def claim4():
    rng=np.random.default_rng(5);C=readcert();E=exceptional_cells();cov=xcover(C,E);L,last=readlog();F=Fraction;a=2*F('1.35');s=F(1);u=F(1)
    for k in range(1,40):u=u*a/k;s+=u
    ch=s+2*u<15 and all(p<q for p,q in zip(EDGE,EDGE[1:])) and len(EDGE)==TAIL+1 and all(0<=c[0]<=TAIL for c in C);ok=int(E.sum())==NCELL and all(cov) and ch
    say("  %d exceptional cells, %d boxes, bands in which every cell is covered: %d of %d, bands cover beta<15^(-1/2): %s"%(E.sum(),len(C),sum(cov),TAIL+1,ch))
    m=re.match(r"SUMMARY lines 0 to (\d+) of (\d+): (\d+) boxes tested, 0 failed",last);lg=bool(m) and {int(v) for v in m.groups()}=={len(C)} and len(L)==len(C) and all(l is not None and tuple(l[:5])==c[:5] and l[5]>=1 and l[7]>1 for l,c in zip(L,C));ok&=lg
    say("  log of the complete C++ run agrees with the certificate line by line and has no failure:",lg);sel=xsample(C,L,rng);bad,dev,wm=xlines(C,L,sel);ok&=not bad
    say("  numpy test of %d of %d boxes: failed %d, smallest margin %.3f, largest relative difference of S1,S2,S3,S4 to the C++ run %.1e %.1e %.1e %.1e"%(len(sel),len(C),bad,wm,*dev));return bool(ok)
def xpoint(x,t,b,gs,as_,B):
    """e_1..e_4 at one point, complex arguments allowed"""
    np.seterr(over="ignore",invalid="ignore");N=np.eye(8);o=Rq(x,t,np.sqrt,np.sqrt(3.));R=np.zeros((4,4),complex)
    for s in (0,1):R[2*s:2*s+2,2*s:2*s+2]=[[o[s][i][j] for j in (0,1)] for i in (0,1)]
    R=B.iO@R@B.O
    for c in xcells(np.array([b]),gs,as_,20,1,True)[0]:N=xstep(R[None],B.J,c)[0]@N
    return xinvariants(N,xmat(xmetric(x,t,np.sqrt,np.sqrt(3.))),B.O),N
def lemma12_test(rng):
    """K=W^-1 N^T W in the frame of a box at off-centre points, and cond(W) in this frame against the constant of Lemma 12"""
    C=[c for c in readcert() if c[0]<12];d=w=0;bad=9e9
    for n in rng.integers(len(C),size=8):
        I=C[n];rho=I[5];B=xbox(I);D=np.diag(np.concatenate([1/B.s,B.s]));Di=np.linalg.inv(D);xc,tc,wx,wt=B.p
        def form(x,t,weights=True):   # the form W in the frame, with or without the weights s
            H=np.zeros((4,4),complex);G=np.linalg.inv(xmat(xmetric(x,t,np.sqrt,np.sqrt(3.))));H[:2,:2]=H[2:,2:]=G;H=B.O.T@H@B.O;W=np.zeros((8,8),complex);W[:4,4:]=H;W[4:,:4]=-H;return D.T@W@D if weights else W
        b=.2;q=.2+.8*rng.random(2);x,t=xc+wx*q[0],tc+wt*q[1];_,N=xpoint(x,t,b,b**.5,b**.5,B);N=Di@N@D
        for weights in (True,False):
            W=form(x,t,weights);K=np.linalg.solve(W,N.T@W);v=xn(K@N-np.eye(8))/(xn(K)*xn(N))
            if weights:d=max(d,v)
            else:bad=min(bad,v)
        for r,kW in ((rho,B.dev(rho)[1]),(1.,B.dev(1.)[1])):
            for _ in range(40):
                z=r*np.exp(2j*np.pi*rng.random(2));z=(z+1/z)/2;W=form(xc+wx*z[0],tc+wt*z[1]);w=max(w,np.linalg.cond(W)/kW)
    return d,bad,w
def invariant_test(x,t,e,g):
    """the numbers (mu+1)^2/(4 mu) of the four largest multipliers are the eigenvalues of G"""
    b=((1-e)/(1+e))**.5;v,_=xpoint(x,t,b,b**.5,b**.5,XBox(x,t,1e-9,1e-9));m=np.array(sorted(g,key=lambda m:-abs(m))[:4]);nu=(m+1)**2/(4*m);return float((np.abs(np.poly(nu)-np.array([1,-v[0],v[1],-v[2],v[3]]))/np.abs(np.poly(-np.abs(nu)))).max())
def box_test(rng):
    """|f_k| at random complex points against the bound, and the model of band 31 against the propagator"""
    C=readcert();C1=[c for c in C if c[0]<TAIL];C2=[c for c in C if c[0]==TAIL];w=-np.inf;v=0
    for n in rng.integers(len(C1),size=14):
        I=C1[n];band,rx,rz=I[0],I[5],I[6];lb=-(EDGE[band]+EDGE[band+1])/2;h=(EDGE[band+1]-EDGE[band])/2;re,im=h*(rz+1/rz)/2,h*(rz-1/rz)/2;B=xbox(I);b=np.exp(lb);gs=np.sqrt(b)*np.exp(re/2);bd=XPath(B,b,gs,gs).bound(re,im,re,*B.dev(rx))
        for _ in range(4):q=np.array([rx,rx,rz])*np.exp(2j*np.pi*rng.random(3));z=(q+1/q)/2;xc,tc,wx,wt=B.p;e,_=xpoint(xc+wx*z[0],tc+wt*z[1],np.exp(lb+h*z[2]),gs,gs,B);m=2 if band>14 else 4;w=max(w,(np.log(np.abs(e[:m]))+(2*B.Lam*h*z[2].real-np.log(BIN)-bd)[:m]).max())   # e_3 and e_4 are only rounding noise in double precision for small beta
    for n in rng.integers(len(C2),size=4):
        B=xbox(C2[n]);b=np.exp(-EDGE[TAIL]-rng.random());F,gi,l=xmodel(B,1);T=np.log(GS*AS/b);M=sum(np.exp(l[q][0]*T)*F[q][0] for q in (0,1));_,N=xpoint(B.p[0],B.p[1],b,GS,AS,B);v=max(v,xn(N-M)/xn(M))
    return w,v
# =====================================================================================================================
# PART 6. The checks
# =====================================================================================================================
T_START=time.time();RESULT={}
def say(*a):print(*a,"[%.0f s]"%(time.time()-T_START),flush=True)
PADB=1e-13                                    # every (x,t) box is enlarged by this amount before it is checked
def wide(b):return (b[0]-PADB,b[1]+PADB,b[2]-PADB,b[3]+PADB)
def canon(v,what):
    """coordinates of the certificate are multiples of 1/2^20 (x) or 1/(100*2^20) (t) up to rounding. returns the exact integer"""
    s=2**20*(1 if what=='x' else 100);n=round(v*s);assert abs(v-n/s)<PADB/4;return n
def covered(target,boxes):
    """exact check: is the closed box target (integers or floats, any dimension d) contained in the union of the closed boxes"""
    d=len(target)//2;st=[(tuple(target),np.asarray(boxes))]
    while st:
        b,C=st.pop()
        for a in range(d):C=C[(C[:,2*a]<b[2*a+1])&(C[:,2*a+1]>b[2*a])]
        if not len(C):return False
        if np.all([(C[:,2*a]<=b[2*a])&(C[:,2*a+1]>=b[2*a+1]) for a in range(d)],0).any():continue
        for a in range(d):
            v=np.concatenate([C[:,2*a],C[:,2*a+1]]);v=v[(v>b[2*a])&(v<b[2*a+1])]
            if len(v):
                m=v[np.argmin(abs(v-(b[2*a]+b[2*a+1])/2))].item();p,q=list(b),list(b);p[2*a+1]=m;q[2*a]=m;st+=[(tuple(p),C),(tuple(q),C)];break
        else:return False
    return True
def negdet_iv(x0,x1,t0,t1):
    """arrays of boxes: True where det A det B<0 on the whole box (mean value form in interval arithmetic)"""
    z=np.zeros_like(x0);o1,z0=IV(z+1),IV(z);xc,tc=(x0+x1)/2,(t0+t1)/2;rx=up(np.maximum(x1-xc,xc-x0));rt=up(np.maximum(t1-tc,tc-t0))
    def f(x,t):
        o=Rq(x,t,isqrt,K3);return [o[s][0][0]*o[s][1][1]-o[s][0][1]*o[s][1][0] for s in (0,1)]
    a,b=f(IV(xc),IV(tc)),f(DV(IV(x0,x1),[o1,z0]),DV(IV(t0,t1),[z0,o1]));v=[p+q.g[0]*IV(-rx,rx)+q.g[1]*IV(-rt,rt) for p,q in zip(a,b)]
    return ((v[0].hi<0)&(v[1].lo>0))|((v[0].lo>0)&(v[1].hi<0))
def negboxes(B,NB=8):
    B=np.array([wide(b) for b in B]);e=np.arange(NB)/NB;f=np.arange(1,NB+1)/NB;ok=np.ones(len(B),bool)
    for i in range(NB):
        for j in range(NB):
            X=lambda q:B[:,0]+(B[:,1]-B[:,0])*q;T=lambda q:B[:,2]+(B[:,3]-B[:,2])*q
            ok&=negdet_iv(X(e[i])-1e-15,X(f[i])+1e-15,T(e[j])-1e-15,T(f[j])+1e-15)
    return ok
def indef(Q):
    """rigorous indefiniteness of the symmetric float matrix Q[0,0,0] (value of the form at one point) by two Rayleigh quotients"""
    q=Q[0,0,0];w,V=np.linalg.eigh(q);er=1e-13*np.sqrt((q*q).sum());a,b=V[:,0]@q@V[:,0],V[:,-1]@q@V[:,-1];return a<-er and b>er
def tree(s):return np.frombuffer(zlib.decompress(base64.b64decode(s)),np.uint8)
RINGS={}
def make_ring(r):
    k=(r['ua'],r['ub'])
    if k not in RINGS:RINGS[k]=make_ring_(r)
    return RINGS[k]
def make_ring_(r,dph=.12,dtm=.24):return Ring(r['ua'],r['ub'],dph,dtm,mid=r['mid'],ds=2,dz=4,res=((6,12),(12,48),(16,160)),tol=(1e-4,2e-4))
def cone_ok(ring,bx,k,par,trees,Rps=None):
    """rebuilds the forms for the boxes bx (same k, same parameters) and checks every leaf. returns flags and number of leaves"""
    Q,QP,lam,gap=buildB(ring,bx,k,par);fin=np.isfinite(Q).all((1,2,3,4,5))&np.isfinite(QP).all((1,2,3,4,5));assert fin.all()
    ind=np.array([indef(q) for q in Q]);Rps=[Rpoly(*b,deg=3) for b in bx] if Rps is None else Rps;g,n=Pack(ring,Q,QP,lam,Rps).leaves(trees);return g&ind,n

def cone_retry(ring,b,k,par,cap=6000):
    """the same test on one box with a fresh adaptive bisection instead of the stored tree"""
    Q,QP,lam,gap=buildB(ring,[b],k,par);return bool(np.isfinite(Q).all() and np.isfinite(QP).all() and indef(Q[0]) and Pack(ring,Q,QP,lam,[Rpoly(*b,deg=3)]).adapt(cap)[0][0])

# ---------------------------------------------------------------- claim 1
def kepler_exact():
    """exact rational arithmetic: at l=0 the matrices N2 and N4 vanish. they are polynomials of degree <=4 in p, tested at 7 values"""
    from fractions import Fraction as Fr
    n=8;mul=lambda A,B:[[sum((A[i][k]*B[k][j] for k in range(n) if A[i][k] and B[k][j]),Fr(0)) for j in range(n)] for i in range(n)];add=lambda A,B,c=1:[[A[i][j]+c*B[i][j] for j in range(n)] for i in range(n)];sc=lambda A,c:[[v*c for v in r] for r in A]
    Id=[[Fr(int(i==j)) for j in range(n)] for i in range(n)];z=[1,-1,1,-1];Ao=[[Fr(int(j==i+4)) if i<4 else Fr(2*z[i-4]) if i==j else Fr(0) for j in range(n)] for i in range(n)]
    S=[[Fr(3,2) if i>=4 and j<4 and (i-4)//2==j//2 else Fr(0) for j in range(n)] for i in range(n)];A2=mul(Ao,Ao);assert mul(A2,Ao)==sc(Ao,4)
    Pi={2:sc(add(A2,Ao,2),Fr(1,8)),-2:sc(add(A2,Ao,-2),Fr(1,8)),0:add(Id,A2,Fr(-1,4))}
    def inv(m,X):
        r=[[Fr(0)]*n for _ in range(n)]
        for a in Pi:
            for b in Pi:
                if a-b!=m:r=add(r,mul(mul(Pi[a],X),Pi[b]),Fr(1,m-a+b))
        return r
    for p in (Fr(1,3),Fr(2,5),Fr(1,2),Fr(3,5),Fr(5,7),Fr(8,9),Fr(1)):
        k=[None]+[(1+p)*sum(p**i for i in range(m)) for m in range(1,5)]
        P1_=inv(1,sc(S,k[1]));r2=add(sc(S,k[2]),mul(S,P1_),k[1]);N2=add(mul(mul(Pi[2],r2),Pi[0]),mul(mul(Pi[0],r2),Pi[-2]))
        P2_=inv(2,r2);r3=add(add(add(sc(S,k[3]),mul(S,P1_),k[2]),mul(S,P2_),k[1]),mul(P1_,N2),-1);P3_=inv(3,r3)
        r4=add(add(add(add(sc(S,k[4]),mul(S,P1_),k[3]),mul(S,P2_),k[2]),mul(S,P3_),k[1]),mul(P2_,N2),-1);N4=mul(mul(Pi[2],r4),Pi[-2])
        if any(v for r in N2+N4 for v in r):return False
    return True
LEDGE=((.25,.45,.07),(.45,.5,.055),(.5,.63,.04),(.63,.7,.055),(.7,1.,.075))
def claim1(E):
    G=np.array(E['good']);ok=kepler_exact();say("  l=0: N2=N4=0 in exact arithmetic:",ok)
    assert Fraction(3475,10000)<(1-Fraction(4842,10000))/(1+Fraction(4842,10000)) and Fraction(4842,10000)**2>Fraction(15,64)
    # copy 1 is used only at points x<=1/sqrt3, copy 0 only at points x>=1/sqrt3 (the boxes may stick out by rounding)
    D=DOM_away(np.linspace(.3,X0-.01,29),np.linspace(0,.08,9)),DOM_away(np.linspace(X0+.01,.9,33),np.linspace(0,.08,9)),DOM_near(.0101,2,np.linspace(0,.08,9));dom=D[0]>.44 and D[1]>.44 and D[2]<-43;say("  dominance: minima %.4f %.4f, largest derivative near x0 %.2f:"%D,dom)
    bad=0
    for y in sorted(set(G[:,6])):
        for c in (0,1):
            B=G[(G[:,6]==y)&(G[:,7]==c)]
            for a in range(0,len(B),64):bad+=int((~edge_prove(*B[a:a+64,:6].T,y,EDGE_N[y],c)[0]).sum())
    N=np.array(E['neg']);nb=int((~negdet(*N.T)).sum());X=[]
    for xa,xb in ((.25,.32),(.86,1.)):
        x=np.linspace(xa,xb,13);l=np.linspace(0,.075,5);i,j=[v.ravel() for v in np.meshgrid(range(12),range(4),indexing='ij')];q=np.stack([x[i],x[i+1],l[j],l[j+1]],1);nb+=int((~negdet(*q.T)).sum());X.append(q)
    # each copy alone, together with the boxes det R<0, covers its own side up to and including a float slab [XL,XU] with 3 XL^2<1<3 XU^2
    XL,XU=G[G[:,7]==0][:,0].min(),G[G[:,7]==1][:,1].max();slab=3*Fraction(float(XL))**2<1<3*Fraction(float(XU))**2
    M1=G[:,7]==1;hi=lambda b:b[:,1]<=X0+2e-15;lo=lambda b:b[:,0]>=X0-2e-15;side=hi(G[M1]).all() and lo(G[~M1]).all()
    C=np.concatenate([G[:,:6]]+[np.concatenate([q,np.full((len(q),1),.3),np.ones((len(q),1))],1) for q in [N]+X]);cov=all(covered((a,b,0.,l,.3475,1.),C) for a,b,l in LEDGE)
    one=np.concatenate([M1,np.ones(len(C)-len(G),bool)]);zero=np.concatenate([~M1,np.ones(len(C)-len(G),bool)])
    sep=bool(slab)and all(covered((a,min(b,XU),0.,l,.3475,1.),C[one]) for a,b,l in LEDGE if a<XU)and all(covered((max(a,XL),b,0.,l,.3475,1.),C[zero]) for a,b,l in LEDGE if b>XL)
    sw=covered((XL,XU,0.,.04,.3475,1.),C[one])and covered((XL,XU,0.,.04,.3475,1.),C[zero]);bad1=covered((XL,.6,0.,.04,.3475,1.),C[one])
    drop=covered((*LEDGE[2][:2],0.,.04,.3475,1.),np.delete(C,np.argmax((C[:,0]<=.6)&(C[:,1]>=.6)&(C[:,2]<=.02)&(C[:,3]>=.02)&(C[:,4]<=.5)&(C[:,5]>=.5)),0))
    say("  edge boxes %d, failed %d, det R<0 boxes failed %d, sides %s, coverage %s, coverage with one box removed %s"%(len(G),bad,nb,side,cov,drop));say("  copy 1 alone covers x<=1/sqrt3, copy 0 alone covers x>=1/sqrt3: %s, both cover the slab [%r,%r] around 1/sqrt3: %s, copy 1 alone up to x=0.6: %s"%(sep,float(XL),float(XU),sw,bad1))
    return ok and dom and bad==0 and nb==0 and side and cov and sep and sw and not drop and not bad1

# ---------------------------------------------------------------- claims 2 and 3
def claim2(cert,full):
    rng=np.random.default_rng(11);ok=True;tot=0;us=[];STAT.update(leaves=0,below=0,slack=SLK);again=0
    for r in cert['rings']:
        t=time.time();ring=make_ring(r);good=ring.ok;us.append((r['ua'],r['ub']));B=r['boxes'];gr={};nl=0;bad=0
        sz=np.array([len(q) for q in r['trees']]);pick=set(range(len(B))) if full else set(np.argsort(-sz)[:8].tolist())|set(rng.permutation(len(B))[:60].tolist());nt=len(pick)
        for i,b in enumerate(B):
            if i in pick:gr.setdefault((b[4],b[5]),[]).append(i)
        for (k,ip),ids in sorted(gr.items()):
            for a in range(0,len(ids),12):
                J_=ids[a:a+12];g,n=cone_ok(ring,[wide(B[i][:4]) for i in J_],k,cert['pars'][ip],[tree(r['trees'][i]) for i in J_]);nl+=n
                for i in np.array(J_)[~g]:again+=1;bad+=int(not cone_retry(ring,wide(B[i][:4]),k,cert['pars'][ip]))      # stored tree not fine enough on this machine: bisect further
        say("  ring %.4f<=u<=%.4f: %d phase cells, tables %s, %d of %d boxes tested, %d leaves, failed boxes %d"%(r['ua'],r['ub'],ring.n,good,nt,len(B),nl,bad));ok&=good and bad==0;tot+=nl
    us.sort();chain=us[0][0]==0 and all(a[1]==b[0] for a,b in zip(us,us[1:])) and Fraction(us[-1][1])**3>Fraction(15,64);say("  rings cover 0<1-e^2<=15/64:",chain,"total leaves",tot)
    say("  rounding allowance: %d of %d leaves pass even with the allowance times %d. smallest factor tolerated by the other %d leaves: %.1f. boxes bisected again: %d"%(STAT['leaves']-STAT['below'],STAT['leaves'],SLK,STAT['below'],STAT['slack'],again));return ok and chain and STAT['slack']>=SMIN
def claim3(cert):
    N=sorted({tuple(b) for r in cert['rings'] for b in r['neg']});ng=negboxes(N);ok=bool(ng.all());I=lambda b:(canon(b[0],'x'),canon(b[1],'x'),canon(b[2],'t'),canon(b[3],'t'));ctl=False
    for r in cert['rings']:
        C=np.array([I(b) for b in r['boxes']]+[I(b) for b in r['neg']],dtype=np.int64);c=all(covered(I(g),C) for g in MAIN);ok&=c;ctl|=covered(I(MAIN[0]),C[1:])
    say("  det R<0 boxes %d, failed %d, rectangles covered in every ring:"%(len(N),int((~ng).sum())),ok,", covered with one box removed:",ctl);return ok and not ctl
# ---------------------------------------------------------------- claim 5: the model and the enclosures
def masses(x,t):
    k=3**.5;r=(1+x*x)**.5;b=k+t*(x+r-k);h=(1+b*b)**.5;d=b-x;return b,2*b*d*d*(1/8-h**-3)/(1-d**3/r**3),2*x*d*d*(r**-3-1/8)/(1-d**3/h**3)
def full16(x,t,e):
    """monodromy of the 16 dimensional planar Newtonian variational equations along the homographic orbit, no reduction"""
    b,m,n=masses(x,t);M_=np.array([m,n,1,1.]);q=np.array([[x,0],[b,0],[0,1],[0,-1.]]);q=q-(M_[:,None]*q).sum(0)/M_.sum()
    a=np.array([sum(M_[j]*(q[j]-q[i])/np.linalg.norm(q[j]-q[i])**3 for j in range(4) if j!=i) for i in range(4)]);lam=-(a*q).sum()/(q*q).sum();res=abs(a+lam*q).max();q=q*lam**(1/3)
    def rhs(s,Y):
        z=Y[:2];w=Y[2:4];U_=Y[4:].reshape(16,16);r=np.hypot(*z);P=q@np.array([[z[0],-z[1]],[z[1],z[0]]]).T;G=np.zeros((8,8))
        for i in range(4):
            for j in range(4):
                if i!=j:D=P[j]-P[i];n_=np.linalg.norm(D);B=M_[j]*(np.eye(2)/n_**3-3*np.outer(D,D)/n_**5);G[2*i:2*i+2,2*j:2*j+2]+=B;G[2*i:2*i+2,2*i:2*i+2]-=B
        return np.concatenate([w,-z/r**3,np.concatenate([U_[8:],G@U_[:8]]).ravel()])*r
    s=solve_ivp(rhs,(0,2*np.pi),np.concatenate([[1-e,0,0,((1+e)/(1-e))**.5],np.eye(16).ravel()]),method='DOP853',rtol=1e-11,atol=1e-11);return np.linalg.eigvals(s.y[4:,-1].reshape(16,16)),res
def red8(R,e):
    J_=np.kron(np.array([[0,-1.],[1,0]]),np.eye(2));f=lambda th,Y:(lambda V:np.concatenate([V[4:],R@V[:4]/(1+e*np.cos(th))-2*J_@V[4:]]).ravel())(Y.reshape(8,8))
    return np.linalg.eigvals(solve_ivp(f,(0,2*np.pi),np.eye(8).ravel(),method='DOP853',rtol=1e-12,atol=1e-13).y[:,-1].reshape(8,8))
def mpR(x,t):return Rq(x,t,mpmath.sqrt,mpmath.sqrt(3))
def frob(x,l,p,y0):
    """X=T/l at y0 with mpmath: Frobenius series of the 8 dimensional system in the coordinates of (1), then the change to the frame of section 5.2. shares no code with run()"""
    f=mpmath.mpf;A,B=mpR(x,1-l);O=lambda n,m:np.array([[f(0)]*m for _ in range(n)],dtype=object);A,B=[np.array([[f(v) for v in r] for r in Q],dtype=object) for Q in (A,B)];I4=O(4,4);Z=O(4,4);R=O(4,4)
    for i in range(4):I4[i,i]=f(1);Z[i,(i+2)%4]=f(1)
    R[:2,:2]=A;R[2:,2:]=B;S=O(8,8);S[4:,:4]=R;Ao=O(8,8);Ao[:4,4:]=I4;Ao[4:,4:]=2*Z
    U=O(8,8);dg=[f(0)]*4+[f(2)]*2+[f(-2)]*2                       # eigenvectors: (q,0), (q,2q) with Zq=q, (q,-2q) with Zq=-q
    for i in range(4):U[i,i]=f(1)
    for m in (0,1):
        for c,sg in ((4+m,1),(6+m,-1)):
            for a,v in ((m,1),(m+2,sg)):U[a,c]=f(v);U[a+4,c]=f(2*sg*v)
    minv=lambda M_:np.array((mpmath.matrix(M_.tolist())**-1).tolist(),dtype=object).reshape(M_.shape);Ui=minv(U);S=Ui.dot(S).dot(U);P=O(8,8)
    for i in range(8):P[i,i]=f(1)
    V=P.copy();W=P.copy();hist=[P];Ps=P.copy();yp=f(1);N={};J_=int(40/(1-float(y0)))
    for j in range(1,J_):
        r=(1+p)*S.dot(W)
        for m in N:
            if j>=m:r=r-hist[j-m].dot(N[m])
        Pj=O(8,8);res=O(8,8)
        for a in range(8):
            for b in range(8):
                q=j-dg[a]+dg[b]
                if q==0:res[a,b]=r[a,b]
                else:Pj[a,b]=r[a,b]/q
        if j in (2,4):N[j]=res
        hist.append(Pj);V=V+Pj;W=p*W+V;yp*=y0;Ps=Ps+Pj*yp
    L=Ps.dot(N[2]*y0**2+N[4]*y0**4).dot(minv(Ps));L=U.dot(L).dot(Ui)
    # frame: inner product g with gA, gB symmetric, unit eigenvectors, signs as in section 5.2
    c1,c2=[(Q[0,1],Q[1,1]-Q[0,0],-Q[1,0]) for Q in (A,B)];g=[c1[1]*c2[2]-c1[2]*c2[1],c1[2]*c2[0]-c1[0]*c2[2],c1[0]*c2[1]-c1[1]*c2[0]];sg=1 if g[0]>0 else -1;g=[v*sg for v in g];ip=lambda u,v:g[0]*u[0]*v[0]+g[1]*(u[0]*v[1]+u[1]*v[0])+g[2]*u[1]*v[1]
    def eig(Q):
        t=Q[0,0]+Q[1,1];d=mpmath.sqrt(t*t-4*(Q[0,0]*Q[1,1]-Q[0,1]*Q[1,0]));o=[]
        for m in ((t-d)/2,(t+d)/2):v=(Q[0,1],m-Q[0,0]) if abs(m-Q[0,0])>abs(m-Q[1,1]) else (m-Q[1,1],Q[1,0]);n=mpmath.sqrt(ip(v,v));o.append((v[0]/n,v[1]/n))
        return o
    e2,e1=eig(A);f1,f2=eig(B);fl=lambda v,s_:(v[0]*s_,v[1]*s_);sn=lambda v:1 if v>0 else -1;f1=fl(f1,sn(ip(e1,f1)));e2=fl(e2,sn(ip(e2,f1)));f2=fl(f2,sn(ip(e1,f2)));T=O(4,4);h=1/mpmath.sqrt(2)
    for a in (0,1):T[a]=[h*e1[a],h*e1[a],-h*e2[a],h*e2[a]];T[a+2]=[h*f1[a],-h*f1[a],h*f2[a],h*f2[a]]
    Ti=minv(T);b_=lambda i,j:Ti.dot(L[4*i:4*i+4,4*j:4*j+4]).dot(T)/l;Zw=Ti.dot(Z).dot(T);l11,l12,l21,l22=b_(0,0),b_(0,1),b_(1,0),b_(1,1)
    return [l12,-l11-2*l12.dot(Zw),l22,-l21-2*l22.dot(Zw)],Ti.dot(R).dot(T)
def series_test(cert,rng):
    f=mpmath.mpf;G=np.array(cert['edge']['good']);ok=True;w=0;ra=0
    for y in sorted(set(G[:,6])):
        B=G[(G[:,6]==y)&(G[:,4]<.85)];B=B if len(B) else G[G[:,6]==y];b=B[int(rng.integers(len(B)))];xi=[float(v) for v in rng.uniform(-1,1,3)];xi[1]=abs(xi[1]);q=[np.array([v]) for v in b[:6]];cp=int(b[7])
        r=run(*q,y,EDGE_N[y]);pt=[(f(float(b[2*i]))+f(float(b[2*i+1])))/2+(f(float(b[2*i+1]))-f(float(b[2*i])))/2*f(v) for i,v in enumerate(xi)];X,H=frob(*pt,f(float(y)));hv=r['HT']
        for T_,o in list(zip(r['X'],X))+[(hv,H)]:
            mons=MON[:len(T_.c)]
            for i in range(4):
                for j in range(4):
                    v=sum(f(float(T_.c[m][0,i,j]))*f(xi[0])**k[0]*f(xi[1])**k[1]*f(xi[2])**k[2] for m,k in enumerate(mons));d=abs(v-o[i,j]);R_=f(float(T_.R[0,i,j]));ok&=bool(d<=R_+f(10)**-40);w=max(w,float(d/R_)) if R_>1e-13 else w
        g,inf=edge_prove(*q,y,EDGE_N[y],cp);D=slice(2*cp,2*cp+2);x,l,p=[float(v) for v in pt];e=2*p**.5/(1+p);tM=red8(Rmat(x,1-l),e).sum().real-8
        lb=4*np.pi**2*(1+p)/(1-p)*l*(1-inf['q'][0])*float(np.trace(H[D,D].dot(X[0][D,D])));ok&=bool(g[0]) and lb<=tM*(1+1e-6);ra=max(ra,lb/tM)
    return ok,w,ra
def claim5(cert):
    rng=np.random.default_rng(7);ok=True;worst=0;iv=0;small=9e9
    for i in range(4):
        x,t,e=rng.uniform(.3,.95),rng.uniform(.05,.95),rng.uniform(.876,.93);F_,res=full16(x,t,e);g=red8(Rmat(x,t),e);used=[]
        for v in sorted(g,key=lambda v:-abs(v)):
            j=min((j for j in range(16) if j not in used),key=lambda j:abs(F_[j]-v));used.append(j);worst=max(worst,abs(F_[j]-v)/max(1,abs(v)))
        small=min(small,abs(g).max());ok&=res<1e-12;iv=max(iv,invariant_test(x,t,e,g))
    ok&=worst<1e-5;say("  full 16 dimensional monodromy against the reduced system: largest mismatch %.1e, smallest leading modulus %.3g, largest mismatch of the invariants of G %.1e"%(worst,small,iv));ok&=iv<1e-7
    w,v=box_test(rng);ok&=w<=0 and v<1e-3;say("  invariants at 56 complex points: largest log(value/bound) %.2f, model of band 31 at 4 points: largest relative error %.1e"%(w,v))
    d,bad,w=lemma12_test(rng);ok&=d<1e-12 and bad>1e3*d and w<=1;say("  Lemma 12 at 8 off-centre shapes: defect of K=W^-1 N^T W in the frame %.1e (with the weights left out of W: at least %.1e), cond(W)/kappa_W at 640 points at most %.4f"%(d,bad,w))
    # enclosures against 50 digit arithmetic
    mp=mpmath.mp;mp.dps=50;f=mpmath.mpf;w=0
    for v in list(rng.uniform(0,6.4,60))+[0.,1e-300,1e-9,np.pi/2,np.pi,2*np.pi]:
        for odd,fn in ((False,mpmath.cos),(True,mpmath.sin)):q=icos(IV(np.array([v])),odd);z=fn(f(float(v)));ok&=bool(f(float(q.lo[0]))<=z<=f(float(q.hi[0])))
    for v in 10**rng.uniform(-290,290,60):q=IV(np.array([v])).sqrt();z=mpmath.sqrt(f(float(v)));ok&=bool(f(float(q.lo[0]))<=z<=f(float(q.hi[0])));q=IV(np.array([v])).inv();ok&=bool(f(float(q.lo[0]))<=1/f(float(v))<=f(float(q.hi[0])))
    ok&=bool(f(float(K3.lo))<=mpmath.sqrt(3)<=f(float(K3.hi)))
    for _ in range(6):
        x0,t0=rng.uniform(.25,.95),rng.uniform(0,.9);b=(x0,x0+.03,t0,t0+.05);mon,C,Er=Rpoly(*b,deg=3)
        for _ in range(5):
            xi,ta=rng.uniform(-1,1,2);X_,T_=[(f(float(b[2*q]))+f(float(b[2*q+1])))/2+(f(float(b[2*q+1]))-f(float(b[2*q])))/2*f(float(v)) for q,v in enumerate((xi,ta))];o=mpR(X_,T_)
            for s in (0,1):
                for i in (0,1):
                    for j in (0,1):d=abs(o[s][i][j]-sum(f(float(c[2*s+i,2*s+j]))*f(float(xi))**a_*f(float(ta))**b_ for (a_,b_),c in zip(mon,C)));ok&=bool(d<=f(float(Er[2*s+i,2*s+j])));w=max(w,float(d/f(float(Er[2*s+i,2*s+j]))))
    say("  R enclosures: largest error/bound %.3f"%w,ok);w=0
    for r in cert['rings']:
        g=make_ring(r);hz=0
        for _ in range(30):
            j=int(rng.integers(g.n));sg,z=[f(float(v)) for v in rng.uniform(-1,1,2)];u=f(g.ub)*f(10)**f(float(rng.uniform(-8,0))) if g.inner else f(g.um)+f(g.uw)*z
            p0,D=f(float(g.phi[j])),f(float(g.phi[j+1]))-f(float(g.phi[j]));ph=p0+D*(1+sg)/2;c,s=mpmath.cos(ph),mpmath.sin(ph);F_=u**3;lo_,hi_=f(0),f(3)
            Fv=lambda q:(lambda r_,h_:(r_*r_*(2-r_*r_-h_*h_)) if r_>0 and 2-r_*r_-h_*h_>0 else f(-1))(f(7)/10+q*c,-q*s)
            for _ in range(170):
                m_=(lo_+hi_)/2
                if Fv(m_)>F_:lo_=m_
                else:hi_=m_
            r_,h_=f(7)/10+lo_*c,-lo_*s;tv=(((-(1-r_*r_-h_*h_/2))*c-r_*h_/2*s)/lo_/D,r_,3*h_*h_/16-f(1)/4-3*r_*r_/4)
            if g.inner:                                          # here the table variable is the primary variable divided by its value on the outer edge
                p_=[sum(f(float(g.pc[i_,q,j]))*sg**i_ for i_ in range(g.pc.shape[0])) for q in (0,1)];z=((r_ if g.left[j] else 2-r_*r_-h_*h_)-p_[0])/p_[1];ok&=bool(abs(z)<=1+f(10)**-11)
            for q in range(3):
                p_=sum(f(float(g.C[i_,j_,j,q]))*sg**i_*z**j_ for i_ in range(g.ds+1) for j_ in range(g.dz+1));d=abs(p_-tv[q]);ok&=bool(d<=f(float(g.err[j,q])));w=max(w,float(d/f(float(g.err[j,q]))))
    say("  orbit table enclosures, all seven rings: largest error/bound %.3f"%w,ok);o,w,lowr=series_test(cert,rng);say("  edge series at y0 against 50 digit Frobenius series: largest error/bound %.3f, largest (lower bound of tr M-8)/(integrated value) %.3f"%(w,lowr),o);mp.dps=15;return bool(ok and o)
def claim6(cert):
    """negative controls: the test must reject wrong input"""
    r=cert['rings'][3];ring=make_ring(r);i=next(i for i,b in enumerate(r['boxes']) if b[4]==2 and .5<b[0]<.8 and .3<b[2]<.7);b=r['boxes'][i];bx=[wide(b[:4])];tr_=[tree(r['trees'][i])];par=cert['pars'][b[5]]
    a=cone_ok(ring,bx,b[4],par,tr_)[0][0];Rp=Rpoly(*bx[0],deg=3);sh=Rpoly(bx[0][0],bx[0][1],bx[0][2]+.25,bx[0][3]+.25,deg=3);wr=cone_ok(ring,bx,b[4],par,tr_,[sh])[0][0]
    K=np.zeros_like(Rp[1]);K[0]=np.diag([3.,3,0,0]);kep=cone_ok(ring,bx,b[4],par,tr_,[(Rp[0],K,np.zeros((4,4)))])[0][0]      # Kepler block: all multipliers have modulus one
    c=[np.array([v]) for v in (.44,.442,.02,.021,.6,.61)];e1=edge_prove(*c,.94,300,1)[0][0];e0=edge_prove(*c,.94,300,0)[0][0]
    C=readcert();n=next(n for n,c in enumerate(C) if c[0]==3);k3=xtest(C[n],lambda X,T:np.broadcast_to(np.diag([3.,3,0,0]),(len(X),4,4)))[0];c3=all(xcover(C,exceptional_cells(),n));g3=xtest(C[n])[0]
    say("  exceptional set: correct box %s, Kepler block %s, cover with one box removed %s"%(g3,k3,c3))
    say("  correct box %s, form of another kite %s, Kepler block %s, edge box %s, edge box with the wrong dominant copy %s"%(a,wr,kep,e1,e0));return bool(a and not wr and not kep and e1 and not e0 and g3 and not k3 and not c3)
if __name__=="__main__":
    cert=json.load(open('certificate.json'));arg=sys.argv[1:];full='full' in arg
    if arg[:1]==['lines']:
        C=readcert();L,_=readlog();a,b=int(arg[1]),min(int(arg[2]),len(C));bad,dev,wm=xlines(C,L,range(a,b),True);print("LINES %d to %d: %d failed, smallest margin %.4f, differences of S1 to S4 %.1e %.1e %.1e %.1e, %.0f s"%(a,b,bad,wm,*dev,time.time()-T_START));sys.exit(bad>0)
    names={1:"edge theorem: tr M>8 or det R<0 for 0<1-t<=ledge(x), all e in (7/8,1) (complete, interval arithmetic)",2:"cone inequality for all levels 0<1-e^2<=15/64 on every leaf of "+("all boxes" if full else "the sampled boxes (complete run: argument full, log runs/verify_full.txt)"),3:"boxes and det R<0 boxes cover the main rectangles (complete, exact)",4:"exceptional set: exact cover in all 32 bands and complete C++ log agree, numpy test passes on the sampled boxes",5:"model and bounds against independent computations (numerical tests, not part of the proof)",6:"negative controls are rejected"}
    fs={1:lambda:claim1(cert['edge']),2:lambda:claim2(cert,full),3:lambda:claim3(cert),4:claim4,5:lambda:claim5(cert),6:lambda:claim6(cert)};sel=[int(v) for v in arg if v!='full'] or ([1,2,3] if full else list(fs))
    for n in sel:
        try:RESULT[n]=bool(fs[n]())
        except Exception as ex:RESULT[n]=False;say("  exception",type(ex).__name__,ex)
        print("CLAIM %d: %s  %s"%(n,"PASS" if RESULT[n] else "FAIL",names[n]),flush=True)
    say("ALL CLAIMS PASS" if all(RESULT.values()) else "SOME CLAIM FAILED");sys.exit(0 if all(RESULT.values()) else 1)
