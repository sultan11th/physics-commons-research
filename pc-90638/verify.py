"""Checks the claims of README.md. Run: python3 -I verify.py (numpy only, 3 to 4 minutes on one busy core). See proof.md."""
import os
for v_ in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[v_]='1'     # the rounding mode is a property of one thread
import numpy as np, json, sys, time, ctypes, platform
from fractions import Fraction as Fr
PI=np.pi; UP=1+1e-9; DN=1-1e-9       # allowance for the short scalar computations, proof.md Section 7
RHOS=[1.4,1.8,2.2,2.6,3.,3.5,4.,5.,6.,7.,8.,10.,12.,15.,20.]
def cheb(n): return np.cos(PI*(np.arange(n)+.5)/n)[::-1]
def dct(n):
    k=np.arange(n); T=np.cos(k[:,None]*np.arccos(cheb(n))[None])*2/n; T[0]/=2; return T
def Tv(n,x): return np.cos(np.arange(n)[:,None]*np.arccos(np.clip(x,-1,1))[None])
def leb(n): return (1+2/PI*np.log(n))*UP
class Model:
    def __init__(s,m,al,c):
        m=Fr(m);al=Fr(al);a=1/(m+1);A=1/(m+2);C=(1-a)*(1+A);CP=C-al**2*(1+a)**2; assert CP>0 and C/2-al**2*a-al**2*a*a>0
        s.a,s.A,s.C,s.CP,s.al,s.lam,s.d=map(float,(a,A,C,CP,al,2*a,1-a*a)); s.c=[[float(Fr(x)) for x in r] for r in c]; s.S1=sum(abs(x) for r in s.c for x in r)
    def w(s,r,C=None): return np.sqrt(s.d*r*r+(s.CP if C is None else C))*DN
    def Y(s,z,R):
        t=np.hypot(z-s.A,R); u=(z-s.A)/np.maximum(t,1e-300); T=(t-1)/(t+1); return sum(c*T**(2*i+1)*u**j for i,r in enumerate(s.c) for j,c in enumerate(r))
    def f(s,r,th):
        Y=s.Y(r*np.cos(th),r*np.sin(th)); return 2*PI**2*np.sqrt(s.d*r*r+s.C)*.5/(1+Y*Y-Y*np.sqrt(1+Y*Y))   # eta=(1+Y/sqrt(1+Y^2))/2
# ---------- upward rounding for the large sums ----------
class upward:
    """with upward(): every +,*,/,sqrt of numpy (also inside matrix products) is rounded towards +infinity"""
    code={'x86_64':0x800,'AMD64':0x800,'aarch64':0x400000,'arm64':0x400000}.get(platform.machine())
    try: lib=ctypes.CDLL(None); lib.fesetround
    except Exception: lib=None
    def __enter__(s):
        if s.lib is None or s.code is None or s.lib.fesetround(s.code)!=0: raise RuntimeError('directed rounding is not available on this machine')
    def __exit__(s,*a): s.lib.fesetround(0)
def rounding_test():
    """compares sums, products, quotients, roots and matrix products in upward mode with exact rational values"""
    rng=np.random.default_rng(3); ok=True
    for n in (1,3,8,17,64,257):
        x=rng.random((6,n))+.1; y=rng.random(n)+.1; c=rng.random((n,3))+.1
        with upward(): R=[x+y,x*y,x/y,np.sqrt(x),-((-x)*y),x@y,x@c,x.sum(1)]
        X=[[Fr(float(v)) for v in r] for r in x]; Y=[Fr(float(v)) for v in y]; Cc=[[Fr(float(v)) for v in r] for r in c]; F=lambda v:Fr(float(v)); I=range(6);N=range(n)
        ok&=all(F(R[0][i,j])>=X[i][j]+Y[j] and F(R[1][i,j])>=X[i][j]*Y[j] and F(R[2][i,j])*Y[j]>=X[i][j] and F(R[3][i,j])**2>=X[i][j] and F(R[4][i,j])<=X[i][j]*Y[j] for i in I for j in N)
        ok&=all(F(R[5][i])>=sum(X[i][j]*Y[j] for j in N) and F(R[7][i])>=sum(X[i]) and all(F(R[6][i,k])>=sum(X[i][j]*Cc[j][k] for j in N) for k in range(3)) for i in I)
    return bool(ok)
def kern_up(p,zs,Rs,zt,Rt,q=1.):
    """upper bounds of K_0, K_1. call in upward mode. a name ending in n holds an upper bound of MINUS the quantity"""
    lam=p.lam; la=p.lam*p.al*q; lam_=2*PI*lam; Cq=p.C*q*q; S=(zs*zs+Rs*Rs)+(zt*zt+Rt*Rt+Cq); Sn=((-zs)*zs+(-Rs)*Rs)+((-zt)*zt+(-Rt)*Rt+(-Cq))
    X=S+lam*(zs*zt); Xn=Sn+lam*((-zs)*zt); Y=S+la*zs+la*zt+(-la)*(p.al*q); Yn=Sn+la*(-zs)+la*(-zt)+la*(p.al*q)      # Y = Q_P part: S + la(z+z') - la alpha0
    B2=(lam*Rs)*(lam*Rs)*(Rt*Rt); Dn=Xn*(-Xn)+B2; En=Yn*(-Yn)+B2; assert (Dn<0).all() and (En<0).all() and (Xn<0).all() and (Yn<0).all()
    gn=Dn/np.sqrt(-Dn); pn=En/np.sqrt(-En)                                                         # minus lower bounds of the two roots
    return (X+Y)/(-((pn*(-gn))*(-(pn+gn))))*lam_, 1/(-(gn*(-(Xn+gn))))*lam_
def kern1_neg(p,zs,Rs,zt,Rt,tt):
    """upper bound of -K_1. call in upward mode"""
    X=(zs*zs+Rs*Rs+p.C)+tt+p.lam*(zs*zt); r=np.sqrt((X+p.lam*((-Rs)*Rt))*(X+p.lam*(Rs*Rt))); return (-(2*PI*p.lam))/(r*(X+r))
LD=np.longdouble; BL=1024             # block length, keeps the work arrays in the cache
def gauss_ld(n):
    x=np.polynomial.legendre.leggauss(n)[0].astype(LD)
    for _ in range(3):
        a,b=LD(1)*np.ones_like(x),x.copy()
        for k in range(2,n+1): a,b=b,((2*k-1)*x*b-(k-1)*a)/k
        d=n*(x*b-a)/(x*x-1); x=x-b/d
    a,b=np.ones_like(x),x.copy()
    for k in range(2,n+1): a,b=b,((2*k-1)*x*b-(k-1)*a)/k
    d=n*(x*b-a)/(x*x-1); return x,2/((1-x*x)*d*d)
def cheb_ld(n,x):
    T=[np.ones_like(x),x]
    for k in range(2,n): T.append(2*x*T[-1]-T[-2])
    return np.array(T[:n])
def weights_ld(p,gs,tc,par,cF,ng):
    """second computation of the two weight vectors, in extended precision and with Chebyshev recurrences, and the size of their terms"""
    gx,gw=gauss_ld(ng); c=tc.astype(LD); rm,hr,tm,ht=mids(c); r=rm[:,None]+hr[:,None]*np.repeat(gx,ng); t=tm[:,None]+ht[:,None]*np.tile(gx,ng); T=cheb_ld(cF.shape[1],gx)
    F=np.einsum('cab,ai,bj->cij',cF.astype(LD),T,T).reshape(len(c),-1); W=(hr*ht)[:,None]*np.outer(gw,gw).ravel()*r*r*np.sin(t)*F; z=r*np.cos(t);R=r*np.sin(t); out=[]; al=LD(p.al)
    for k in (0,1):
        g=gs[k]; v=np.empty_like(r); i=par<g.nc; Rm,Hr,Tm,Ht=mids(g.c[par[i]].astype(LD)); X=cheb_ld(g.n,(r[i]-Rm[:,None])/Hr[:,None]);Yy=cheb_ld(g.n,(t[i]-Tm[:,None])/Ht[:,None])
        q=np.zeros_like(v[i]); cf=g.core[par[i]].astype(LD)
        for a in range(g.n): q+=X[a]*sum(cf[:,a,b][:,None]*Yy[b] for b in range(g.n))
        v[i]=q; pi=4*np.arctan(LD(1)); j=np.rint(g.c[par[~i],2]/(PI/g.na)).astype(int); Yy=cheb_ld(g.n,(t[~i]-((j+LD(.5))*pi/g.na)[:,None])/(pi/2/g.na)); cg=g.g[j].astype(LD)
        v[~i]=sum(cg[:,b][:,None]*Yy[b] for b in range(g.n))*(r[~i]/g.R)**(-LD(g.b)); w=(z-al)**2 if k==0 else R*R; e=(r+al)**2 if k==0 else R*R; out.append(((v*W*w).ravel(),(v*W*e).ravel()))
    return out
def kern(p,zs,Rs,zt,Rt,q=1.):
    lam=p.lam; al=p.al*q; X=zs*zs+Rs*Rs+(zt*zt+Rt*Rt+p.C*q*q)+(lam*zs)*zt; B2=(lam*Rs)**2*(Rt*Rt)
    Y=X-(lam*(zs-al))*(zt-al); rG=np.sqrt(X*X-B2); rP=np.sqrt(Y*Y-B2)
    return (X+Y)/(rP*rG*(rP+rG))*(2*PI*lam), 1/(rG*(X+rG))*(2*PI*lam)
def Mfac(kind,h,r,w,rho,extra=0.,NF=24):
    """sup |K|/K(ref) when one polar coordinate runs over the ellipse of parameter rho (half width h)"""
    X,Y=(rho+1/rho)/2,(rho-1/rho)/2; fs=np.linspace(0,PI/2,NF+1); M=0.
    for f0,f1 in zip(fs[:-1],fs[1:]):
        if kind=='r': ex=h*X*np.cos(f0); ey=h*Y*np.sin(f1)
        else: y=h*Y*np.sin(f1); ex=r*(h*X*np.cos(f0)+np.cosh(y)-1); ey=r*np.sinh(y)
        ex=(ex+extra)/w*UP; ey=ey/w*UP; v=np.where(ex<1,(1-ex)**2,0)-ey*ey; M=np.maximum(M,np.where(v>1e-3,np.maximum(v,1e-3)**-2.,np.inf))
    return M*UP
def interp_eps(kind,h,r,w,n):         # relative sup-norm error of degree n-1 best approximation
    return np.min([2*Mfac(kind,h,r,w,q)*q**-(n-1.)/(q-1) for q in RHOS],0)*UP
def grid_edges(p,kap,A,R,Rmax,nang):
    e=[0.,A/3,2*A/3,A]
    while e[-1]<Rmax:
        h=2*kap*p.w(e[-1]); h=2*kap*p.w(e[-1]+h/2); e.append(e[-1]+h)
        if e[-2]<R and e[-1]>=R*.97: e[-1]=R
    out=[]
    for r0,r1 in zip(e[:-1],e[1:]):
        n=nang if r0>=R else max(2,int(np.ceil(PI*r1/(2*kap*p.w((r0+r1)/2)))))
        out+=[(r0,r1,PI*i/n,PI*(i+1)/n) for i in range(n)]
    return np.array(out)
def mids(c): return (c[:,0]+c[:,1])/2,(c[:,1]-c[:,0])/2,(c[:,2]+c[:,3])/2,(c[:,3]-c[:,2])/2
def nodes(c,x):
    rm,hr,tm,ht=mids(c); n=len(x); return np.repeat(rm[:,None]+hr[:,None]*x,n,1),np.tile(tm[:,None]+ht[:,None]*x,(1,n))
def tipcell(p,c): return (c[...,2]==0)&(c[...,0]<=p.A)&(c[...,1]>=p.A)
def refine(p,cells,n,tol,maxlev=9):
    x=cheb(n);xf=np.linspace(-1,1,7);L=(dct(n).T@Tv(n,xf)).T; act=np.array(cells);par=np.arange(len(cells));O=[];Pa=[]
    for lev in range(maxlev+1):
        rm,hr,tm,ht=mids(act); r,t=nodes(act,x); V=(1/p.f(r,t)).reshape(-1,n,n); r2,t2=nodes(act,xf); W=1/p.f(r2,t2).reshape(-1,7,7)
        ok=(np.abs(np.einsum('ai,cij,bj->cab',L,V,L)/W-1).max((1,2))<tol)&~tipcell(p,act)
        if lev==maxlev: ok[:]=True
        O.append(act[ok]);Pa.append(par[ok]); act=act[~ok];par=par[~ok]
        if not len(act): break
        rm,hr,tm,ht=mids(act); nw=[];np_=[]
        for i in range(len(act)):
            a0,a1,b0,b1=act[i]; sr=[(a0,rm[i]),(rm[i],a1)];st=[(b0,tm[i]),(tm[i],b1)]; dr=2*hr[i];dt=2*ht[i]*rm[i]
            if dt>1.6*dr: sr=[(a0,a1)]
            elif dr>1.6*dt: st=[(b0,b1)]
            for u in sr:
                for v in st: nw.append(u+v);np_.append(par[i])
        act=np.array(nw);par=np.array(np_)
    return np.vstack(O),np.concatenate(Pa)
class G:
    """g_k: node values on core cells (r<R), gamma(theta)(r/R)^-b outside with gamma given on nang angular cells"""
    def __init__(s,cells,ncore,R,b,nang,n,core,gam): s.c=cells;s.nc=ncore;s.R=R;s.b=b;s.na=nang;s.n=n;D=dct(n);s.core=np.einsum('ai,cij,bj->cab',D,core.reshape(-1,n,n),D);s.g=gam@D.T; s.cv=core
    def at(s,par,r,t):            # r,t arrays (cells,pts), par index into cells
        out=np.empty_like(r); i=par<s.nc
        if i.any():
            rm,hr,tm,ht=mids(s.c[par[i]]); X=np.cos(np.arange(s.n)[:,None,None]*np.arccos(np.clip((r[i]-rm[:,None])/hr[:,None],-1,1))); Y=np.cos(np.arange(s.n)[:,None,None]*np.arccos(np.clip((t[i]-tm[:,None])/ht[:,None],-1,1)))
            out[i]=np.einsum('cab,acp,bcp->cp',s.core[par[i]],X,Y,optimize=True)
        if (~i).any():
            j=np.rint(s.c[par[~i],2]/(PI/s.na)).astype(int); tm=(j+.5)*PI/s.na; Y=np.cos(np.arange(s.n)[:,None,None]*np.arccos(np.clip((t[~i]-tm[:,None])/(PI/2/s.na),-1,1)))
            out[~i]=np.einsum('cb,bcp->cp',s.g[j],Y)*(r[~i]/s.R)**-s.b
        return out
# ---------- interval arithmetic with first derivatives (outward rounded) ----------
def ro(l,h): return l-np.abs(l)*1e-15-1e-290,h+np.abs(h)*1e-15+1e-290
def imul(a,b):
    q=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]]; return ro(np.minimum(np.minimum(q[0],q[1]),np.minimum(q[2],q[3])),np.maximum(np.maximum(q[0],q[1]),np.maximum(q[2],q[3])))
def iadd(a,b): return ro(a[0]+b[0],a[1]+b[1])
class J:                       # interval value v and derivative intervals d = (d/dr, d/dtheta)
    def __init__(s,v,d): s.v=v;s.d=d
    def __add__(s,o):
        if not isinstance(o,J): return J(iadd(s.v,(o,o)),s.d)
        return J(iadd(s.v,o.v),[iadd(x,y) for x,y in zip(s.d,o.d)])
    __radd__=__add__
    def __mul__(s,o):
        if not isinstance(o,J): return J(imul(s.v,(o,o)),[imul(x,(o,o)) for x in s.d])
        return J(imul(s.v,o.v),[iadd(imul(x,o.v),imul(s.v,y)) for x,y in zip(s.d,o.d)])
    __rmul__=__mul__
    def un(s,v,dv): return J(ro(*v),[imul(x,ro(*dv)) for x in s.d])
    def inv(s): assert (s.v[0]>0).all(); l,h=s.v; return s.un((1/h,1/l),(-1/l**2,-1/h**2))
    def sqrt(s): l,h=s.v; l=np.maximum(l,1e-300); return s.un((np.sqrt(l),np.sqrt(h)),(.5/np.sqrt(h),.5/np.sqrt(l)))
def fJ(p,r,t,point):           # f on boxes r=(lo,hi), t=(lo,hi) inside [0,pi]
    o=np.ones_like(r[0]); z=0*o; one=(o,o);zer=(z,z)
    jr=J(r,[one,zer]); c=J(ro(np.cos(t[1]),np.cos(t[0])),[zer,ro(-smax(t),-smin(t))])
    zz=jr*c; r2=J(ro(r[0]**2,r[1]**2),[ro(2*r[0],2*r[1]),zer]); s2=r2+zz*(-2*p.A)+p.A**2
    # s^2 = (r-A)^2 + 2Ar(1-cos t): direct lower bound, avoids cancellation near the tip
    lo=np.where((r[0]<=p.A)&(r[1]>=p.A),0,np.minimum((r[0]-p.A)**2,(r[1]-p.A)**2))+4*p.A*r[0]*np.sin(t[0]/2)**2
    s2.v=(np.maximum(s2.v[0],lo*(1-1e-13)),s2.v[1]); s=s2.sqrt(); T=(s+1).inv()*(-2.)+1.; u=(zz+(-p.A))*s.inv(); u.v=(np.maximum(u.v[0],-1),np.minimum(u.v[1],1))
    Y=None; Tp=T; T2=T*T
    for i,row in enumerate(p.c):
        q=row[-1]
        for cc in row[-2::-1]: q=u*q+cc
        q=q*Tp; Y=q if Y is None else Y+q; Tp=Tp*T2
    # eta(Y)=(1+Y/sqrt(1+Y^2))/2 increasing, eta'=(1+Y^2)^(-3/2)/2
    e=lambda y: .5*np.where(y>0,1+y/np.sqrt(1+y*y),1/(1+y*y+np.abs(y)*np.sqrt(1+y*y)))
    l,h=Y.v; m=np.where((l<0)&(h>0),0,np.minimum(abs(l),abs(h))); M=np.maximum(abs(l),abs(h)); E=Y.un((e(l)*(1-1e-14),e(h)*(1+1e-14)),(.5*(1+M*M)**-1.5*(1-1e-14),.5*(1+m*m)**-1.5*(1+1e-14)))
    return (r2*p.d+p.C).sqrt()*(2*PI**2)*E
def smax(t): return np.where((t[0]<=PI/2)&(t[1]>=PI/2),1.,np.maximum(np.sin(t[0]),np.sin(t[1])))
def smin(t): return np.maximum(0,np.minimum(np.sin(t[0]),np.sin(t[1]))-1e-16)
def polyJ(cf,x,y,hr,ht):       # tensor Chebyshev series on boxes, x,y intervals in [-1,1]
    o=np.ones_like(x[0]);z=0*o; X=J(x,[(o/hr,o/hr),(z,z)]);Yy=J(y,[(z,z),(o/ht,o/ht)]); n=cf.shape[1]
    def T(v):
        L=[J((o,o),[(z,z),(z,z)]),v]
        for i in range(2,n): L.append(v*L[-1]*2.+L[-2]*(-1.))
        return L
    A=T(X);B=T(Yy); S=None
    for i in range(n):
        q=None
        for j in range(n): w=B[j]*cf[:,i,j]; q=w if q is None else q+w
        q=A[i]*q; S=q if S is None else S+q
    return S
def check_majorant(p,cells,V,maxit=9,eta_scale=1.):
    """V: node values of F on each cell. proves F*f>=1 on every cell by the mean value form, adaptive boxes"""
    n=int(round(V.shape[1]**.5)); D=dct(n); cf=np.einsum('ai,cij,bj->cab',D,V.reshape(-1,n,n),D); tip=tipcell(p,cells); ok=True
    if tip.any():
     y=p.S1; elow=.5/(1+y*y+y*np.sqrt(1+y*y))*(1-1e-12); r0=cells[tip,0]; need=1/(2*PI**2*np.sqrt(p.d*r0**2+p.C)*elow); ok&=bool((V[tip].min(1)>=need*(1+1e-12)).all() and np.ptp(V[tip],axis=1).max()==0)
    ids=np.where(~tip)[0]; k=6; g=np.linspace(-1,1,k+1); I=np.repeat(ids,k*k); x0=np.tile(np.repeat(g[:-1],k),len(ids));x1=np.tile(np.repeat(g[1:],k),len(ids));y0=np.tile(np.tile(g[:-1],k),len(ids));y1=np.tile(np.tile(g[1:],k),len(ids)); tot=0; rm,hr,tm,ht=mids(cells)
    for it in range(maxit):
        bad=[]
        for a in range(0,len(I),40000):
            i=I[a:a+40000]; bx=[q[a:a+40000] for q in (x0,x1,y0,y1)]; tot+=len(i)
            def ev(xl,xh,yl,yh):
                R=ro(rm[i]+hr[i]*xl,rm[i]+hr[i]*xh); Tt=ro(tm[i]+ht[i]*yl,tm[i]+ht[i]*yh); Tt=(np.clip(Tt[0],0,PI),np.clip(Tt[1],0,PI)); R=(np.maximum(R[0],0),R[1])
                return polyJ(cf[i],(xl,xh),(yl,yh),hr[i],ht[i])*fJ(p,R,Tt,False)
            xm=(bx[0]+bx[1])/2;ym=(bx[2]+bx[3])/2; c=ev(xm,xm,ym,ym); w=ev(*bx)
            lo=c.v[0]-np.maximum(abs(w.d[0][0]),abs(w.d[0][1]))*hr[i]*(bx[1]-bx[0])/2*(1+1e-12)-np.maximum(abs(w.d[1][0]),abs(w.d[1][1]))*ht[i]*(bx[3]-bx[2])/2*(1+1e-12)
            f=~(lo*eta_scale>=1); bad.append(np.where(f)[0]+a)
        bad=np.concatenate(bad)
        if not len(bad): return ok,tot
        X0,X1,Y0,Y1=(q[bad] for q in (x0,x1,y0,y1)); XM=(X0+X1)/2;YM=(Y0+Y1)/2; I=np.tile(I[bad],4)
        x0=np.r_[X0,XM,X0,XM];x1=np.r_[XM,X1,XM,X1];y0=np.r_[Y0,Y0,YM,YM];y1=np.r_[YM,YM,Y1,Y1]
        if len(I)>3e6: break
    return False,tot
P_MAJ=(.001,.02,3e-4)
# ---------- the supersolution inequality ----------
def make_majorant(p,cells,nt=5):
    tc,par=refine(p,cells,nt,P_MAJ[2],8); tip=tipcell(p,tc); rm,hr,tm,ht=mids(tc); r,t=nodes(tc,cheb(nt)); dist=np.hypot(rm*np.cos(tm)-p.A,rm*np.sin(tm))
    V=(1+P_MAJ[0]+P_MAJ[1]*np.minimum(1,.05/np.maximum(dist,1e-9)))[:,None]/p.f(r,t); y=p.S1
    if tip.any(): V[tip]=(1.000001/(2*PI**2*np.sqrt(p.d*tc[tip,0]**2+p.C)*.5/(1+y*y+y*np.sqrt(1+y*y))))[:,None]
    return tc,par,V
def Ylow(p,r0,ua,ub):          # lower bound of Y for |s'|>=r0 and cos(theta) in [ua,ub]
    s0=r0-p.A; ua=np.maximum(ua-2*p.A/r0,-1);ub=np.minimum(ub+2*p.A/r0,1); um=(ua+ub)/2;h=(ub-ua)/2; J_=len(p.c[0]); co=[sum(r[j] for r in p.c) for j in range(J_)]
    v=sum(co[j]*um**j for j in range(J_))-h*sum(j*abs(co[j]) for j in range(J_)); return v-2/(s0+1)*sum((2*i+1)*sum(map(abs,r)) for i,r in enumerate(p.c))
def etaf(y): return .5*(1+y/np.sqrt(1+y*y))*(1-1e-12)
def quad_err(p,c,nt,sup_g,cg,cF,wfun,wmin,pw=None):
    """per cell: factor e_c with |integral - Gauss sum| <= e_c K(s,centre). sup_g(rlo) or Chebyshev coefficients cg; wfun(k-specific) returns bounds"""
    rm,hr,tm,ht=mids(c); best=[np.full(len(c),np.inf)]*2; sm=smax((c[:,2],c[:,3])); r1=c[:,1]
    for q in RHOS:
        X,Y=(q+1/q)/2,(q-1/q)/2; po=q**np.arange(cF.shape[1] if cF is not None else 1); tl=16*q**-(2*nt-1.)/(q-1)
        for d in (0,1):
            if d==0:
                M=Mfac('r',hr,rm,wmin,q,extra=rm*ht); rc=rm+hr*X; dz=hr*X; sn=sm; Fb=1. if cF is None else np.abs(cF).sum(2)@po
            else:
                M=Mfac('t',ht,r1,wmin,q,extra=hr); y=ht*Y; dv=ht*X+np.cosh(y)-1+np.sinh(y); rc=r1; dz=r1*dv; sn=sm+dv; Fb=1. if cF is None else np.abs(cF).sum(1)@po
            b=hr*ht*tl*M*sn*Fb*sup_g(d,q,X,rc)*wfun(d,dz,rc,sn)
            best[d]=np.minimum(best[d],np.where(np.isfinite(b),b,np.inf))
    return (best[0]+best[1])*UP
def supersolution(P,G0,nu,mode='full',log=lambda *a:None,cells_subset=None,probe=None):
    """Checks T g <= nu g for all |s|>=0 (both sectors)."""
    p=Model(P['m'],P['alpha'],P['eta']); nt=P['nt'];ng=P['ng'];n=P['n'];R=float(P['R']);b=float(P['b']);na=P['nang']
    cells=grid_edges(p,P['kappa'],p.A,R,P['Rfar'],na); nc=int((cells[:,0]<R).sum()); R2=cells[-1,1]
    gs=[G(cells,nc,R,b,na,n,np.array(G0['core%d'%k]),np.array(G0['gamma%d'%k])) for k in (0,1)]
    # positivity of g
    for g in gs:
        for cf in (g.core,g.g[:,None,:]):
            a=np.abs(cf).sum((1,2)); 
            if not (2*cf[:,0,0]-a>1e-3*a).all(): return dict(majorant=False,core=False,tail=False,margin=-1.)
    tc,par,V=make_majorant(p,cells,nt); ok,tot=check_majorant(p,tc,V); log('majorant F f >= 1 on %d cells, %d boxes: %s'%(len(tc),tot,ok))
    if not ok: return dict(majorant=False,core=False,tail=False,margin=-1.)
    gx,gw=np.polynomial.legendre.leggauss(ng); r,t=nodes(tc,gx); rm,hr,tm,ht=mids(tc); D=dct(nt); cF=np.einsum('ai,cij,bj->cab',D,V.reshape(-1,nt,nt),D); Tx=Tv(nt,gx)
    F=np.einsum('cab,ai,bj->cij',cF,Tx,Tx).reshape(len(tc),-1); W0=(hr*ht)[:,None]*np.outer(gw,gw).ravel()[None]*r*r*np.sin(t)*F; zt=r*np.cos(t);Rt=r*np.sin(t)
    rn,tn=nodes(tc,cheb(n)); Dn=dct(n); wm=p.w(rm); core=par<nc; vec=[];ec=[];cgs=[]
    gmax=[np.abs(g.g).sum(1).max()*UP for g in gs]
    zdev=np.maximum(np.abs(tc[:,[0]]*np.cos(tc[:,2:])-p.al),np.abs(tc[:,[1]]*np.cos(tc[:,2:])-p.al)).max(1)
    for k in (0,1):
        gv=gs[k].at(par,r,t); vec.append((gv*W0*((zt-p.al)**2 if k==0 else Rt**2)).ravel())
        cg=np.abs(np.einsum('ai,cij,bj->cab',Dn,gs[k].at(par,rn,tn).reshape(-1,n,n),Dn)); cgs.append(cg); gth=np.abs(gs[k].at(par,rn,tn).reshape(-1,n,n)[:,0]@Dn.T)*(np.maximum(tc[:,0],1e-9)/rn.reshape(-1,n,n)[:,0,0])[:,None]**-b   # |g(r,.)|<=(r0/R)^-b |gamma| for r>=R
        def sg(d,q,X,rc,k=k,cg=cg,gth=gth):
            po=q**np.arange(n); o=cg.sum(2)@po if d==0 else np.where(core[:,None],cg.sum(1),gth)@po
            if d==0: lo=rm-hr*X; o=np.where(core,o,np.where(lo>0,gmax[k]*(np.maximum(lo,1e-9)/R)**-b,np.inf))
            return o
        wf=(lambda d,dz,rc,sn:(zdev+dz)**2*rc**2) if k==0 else (lambda d,dz,rc,sn:(rc*sn)**2*rc**2)
        ec.append(quad_err(p,tc,ng,sg,None,cF,wf,wm))
    ext=weights_ld(p,gs,tc,par,cF,ng); dev=0.
    for k in (0,1):          # both computations of the weights must agree, the larger one plus an allowance is used
        x,env=(v.astype(float) for v in ext[k]); dev=max(dev,float((np.abs(vec[k]-x)/env).max())); vec[k]=np.maximum(vec[k],x)*(1+1e-12)+1e-12*env; assert (vec[k]>=0).all()
    log('weights in double and in extended precision: largest difference %.1e of the size of the terms'%dev)
    if not dev<1e-12: return dict(majorant=True,core=False,tail=False,margin=-1.)
    zc=rm*np.cos(tm);Rc=rm*np.sin(tm)
    S=cells[cells[:,0]<P['Rd']]; 
    Rs_=S[:,1].max(); beta=1-p.a*(Rs_+p.al)/R2; far=[2*fac*2*PI**0/beta**4*gmax[k]/(2*PI**2*np.sqrt(p.d)*etaf(Ylow(p,R2,-1.,1.)))*(R2/R)**-b/b*UP for k,fac in ((0,2*PI*p.lam*(1+p.al/R2)**2),(1,PI*p.lam))]
    idx=np.arange(len(S)) if cells_subset is None else np.array(cells_subset(S)); S=S[idx]
    rs,ts=nodes(S,cheb(n)); srm,shr,stm,sht=mids(S); er=interp_eps('r',shr,srm,p.w(srm),n); et=interp_eps('t',sht,S[:,1],p.w(S[:,1]),n); L=leb(n); eps=(1+L)*er+L*(1+L)*et
    z=(rs*np.cos(ts)).ravel();Q=(rs*np.sin(ts)).ravel(); H=[np.zeros(z.size) for _ in (0,1)];E=[np.zeros(z.size) for _ in (0,1)]; zf=zt.ravel()[None];Rf=Rt.ravel()[None]; ch=10
    for i in range(0,z.size,ch):
        with upward():
            for out,zz,RR,vv in ((H,zf,Rf,vec),(E,zc[None],Rc[None],ec)):
                for j in range(0,zz.shape[1],BL):
                    K=kern_up(p,z[i:i+ch,None],Q[i:i+ch,None],zz[:,j:j+BL],RR[:,j:j+BL])
                    for k in (0,1): out[k][i:i+ch]+=K[k]@vv[k][j:j+BL]
    if probe is not None: probe.update(p=p,gs=gs,tc=tc,par=par,cF=cF,ec=ec,vec=vec,far=far,S=S,idx=idx,H=H,E=E,eps=eps,zt=zt.ravel(),Rt=Rt.ravel(),R2=R2,rs=rs,ts=ts,nc=nc)
    worst=np.inf; allok=True
    for k in (0,1):
        gn=gs[k].at(idx,rs,ts); h=H[k].reshape(gn.shape)*UP; e=E[k].reshape(gn.shape)*UP; d=h-nu*gn*DN; cf=np.einsum('ai,cij,bj->cab',Dn,d.reshape(-1,n,n),Dn)
        hf=np.abs(np.einsum('ai,cij,bj->cab',Dn,h.reshape(-1,n,n),Dn)).sum((1,2)); Sup=(hf+L*L*e.max(1))/(1-eps); q_=[]
        for q in RHOS:
            lo=(srm-shr*(q+1/q)/2)/R; q_.append(np.where(lo>0,2*np.maximum(lo,1e-9)**-b*q**-(n-1.)/(q-1),np.inf))
        eg=np.where(S[:,0]>=R,(1+L)*np.min(q_,0)*gmax[k]*nu,0)
        val=cf[:,0,0]+np.abs(cf).sum((1,2))-np.abs(cf[:,0,0])+L*L*e.max(1)+eps*Sup+far[k]+eg; mar=-val/gn.mean(1)
        log('node ratio for r<25: %.5f, for r>25: %.5f'%((h/gn)[S[:,1]<=R].max(initial=0),(h/gn)[S[:,0]>=R].max(initial=0))); log('sector %s: node ratio max %.5f, quadrature error %.1e, interpolation error %.1e, far part %.1e, smallest margin %.4f at r=%.2f'%(('k=0','|k|>=1')[k],(h/gn).max(),(e/gn).max(),(eps*Sup/gn.min(1)).max(),(far[k]/gn.min(1)).max(),mar.min(),srm[mar.argmin()]))
        worst=min(worst,mar.min()); allok&=bool((val<0).all())
    res=dict(majorant=True,core=allok,tail=None,margin=float(worst))
    if mode!='full' or not allok: return res
    a_,w_=scaling_tail(P,p,gs,cgs,cF,tc,par,nc,nu,R,R2,b,na,n,gmax,log,probe=probe); res['tail']=bool(a_);res['tail_margin']=float(w_); return res
def scaling_tail(P,p,gs,cgs,cF,tc,par,nc,nu,R,R2,b,na,n,gmax,log,nsub=30,nr=64,probe=None):
    N=na*nsub; dth=PI/N; Gam=[np.zeros(N),np.zeros(N)]; nt=cF.shape[1]; sq=lambda n:np.arange(n)**2.
    ua=np.cos((np.arange(N)+1)*dth);ub=np.cos(np.arange(N)*dth); thc=(np.arange(N)+.5)*dth
    gsub=[]
    for k in (0,1):            # sup of gamma on the sub-intervals
        x=(2*np.arange(nsub)+1)/nsub-1; v=gs[k].g@Tv(n,x)+(np.abs(gs[k].g)@sq(n))[:,None]/nsub; gsub.append(v.ravel())
    Fr=1/(2*PI**2*np.sqrt(p.d)*etaf(Ylow(p,R2,ua,ub)))
    for k in (0,1):
        w=(np.maximum(abs(ua),abs(ub))+p.al/R2)**2 if k==0 else smax((thc-dth/2,thc+dth/2))**2; Gam[k]=np.maximum(Gam[k],gsub[k]*Fr*w)
    xr=(2*np.arange(nr)+1)/nr-1; RE=150.; inner=[0.,0.]
    for c in np.argsort(-tc[:,0],kind='stable'):          # outer cells first, so Gam is final when r<RE starts
        r0,r1,a0,a1=tc[c]; m=int(np.ceil((a1-a0)/dth*(1-1e-9))); xt=(2*np.arange(m)+1)/m-1; re=np.linspace(r0,r1,nr+1); rl,rh=re[:-1],re[1:]; te=np.linspace(a0,a1,m+1); cl=np.cos(te)
        aF=np.abs(cF[c]); Fv=Tv(nt,xr).T@cF[c]@Tv(nt,xt)+(sq(nt)@aF).sum()/nr+(aF@sq(nt)).sum()/m
        j0=np.floor(te[:-1]/dth+1e-9).astype(int); j1=np.minimum(np.ceil(te[1:]/dth-1e-9).astype(int),N)-1
        for k in (0,1):
            if k==0: rr=np.maximum(rl,1e-9)[:,None]; w=np.max([np.abs(rh[:,None]*cl[None,:-1]-p.al),np.abs(rh[:,None]*cl[None,1:]-p.al),np.abs(rl[:,None]*cl[None,:-1]-p.al),np.abs(rl[:,None]*cl[None,1:]-p.al)],0)**2; w=np.where(rl[:,None]>=R,np.max([np.abs(cl[None,i:i+m]-p.al/q[:,None]) for i in (0,1) for q in (rr[:,0],rh)],0)**2*rh[:,None],w*rh[:,None]**(b-1)*R**-b)
            else: s=smax((te[:-1],te[1:])); w=np.where(rl[:,None]>=R,s[None]**2*rh[:,None],s[None]**2*rh[:,None]**(b+1)*R**-b)
            if par[c]<nc:
                C_=gs[k].at(np.array([par[c]]),*nodes(tc[c:c+1],cheb(n))).reshape(n,n); C_=dct(n)@C_@dct(n).T; aC=np.abs(C_); gv=Tv(n,xr).T@C_@Tv(n,xt)+(sq(n)@aC).sum()/nr+(aC@sq(n)).sum()/m
            else: gv=np.maximum(gsub[k][np.minimum(j0,N-1)],gsub[k][j1])[None]
            vv=gv*Fv*w; v=vv.max(0)
            if r0<RE:                # excess over the outer profile, weighted with r^(3-b) sin(theta) dr dtheta
                exc=np.maximum(vv-np.array([Gam[k][j0[j]:j1[j]+1].min() for j in range(m)])[None],0); inner[k]+=(exc*rh[:,None]**(3-b)*smax((te[:-1],te[1:]))[None]).sum()*(rh[0]-rl[0])*(te[1]-te[0]); continue
            for j in range(m):
                q=slice(j0[j],j1[j]+1); Gam[k][q]=np.maximum(Gam[k][q],v[j])
    RE_=tc[tc[:,0]<RE,1].max(); e=[np.exp(-5.)]; 
    while e[-1]<np.exp(5.): e.append(e[-1]*(1+2*.2*np.sqrt(p.d)))
    e=np.array(e); c=np.array([(x0,x1,j*dth,(j+1)*dth) for x0,x1 in zip(e[:-1],e[1:]) for j in range(N)]); nx=len(e)-1
    gx,gw=np.polynomial.legendre.leggauss(4); r,t=nodes(c,gx); rm,hr,tm,ht=mids(c); W=(hr*ht)[:,None]*np.outer(gw,gw).ravel()*r**(3-b)*np.sin(t); z=(r*np.cos(t)).ravel()[None];Q=(r*np.sin(t)).ravel()[None]
    er=quad_err(p,c,4,lambda d,q,X,rc:1.,None,None,lambda d,dz,rc,sn:rc**(3-b),np.sqrt(p.d)*rm*DN)
    S=np.array([(1.,1.,PI*i/na,PI*(i+1)/na) for i in range(na)]); ts=((S[:,2]+S[:,3])/2)[:,None]+PI/2/na*cheb(n)[None]; H=np.empty((2,na*n));E=np.empty((2,na*n)); g_=[np.tile(Gam[k],nx) for k in (0,1)]
    for i in range(na*n):
        a=ts.ravel()[i]; ca,sa,zm,Rm=np.cos(a),np.sin(a),rm*np.cos(tm),rm*np.sin(tm)
        with upward():
            K=kern_up(p,ca,sa,z,Q,0.); Kc=kern_up(p,ca,sa,zm,Rm,0.)
            for k in (0,1): H[k,i]=(K[k].reshape(len(c),-1)*W).sum(1)@g_[k]; E[k,i]=(Kc[k]*er)@g_[k]
    ok=True;worst=np.inf; L=leb(n); et=interp_eps('t',PI/2/na,1.,np.sqrt(p.d)*DN,n); eps=(1+L)*et
    for k in (0,1):
        G1=(Gam[k]*smax((thc-dth/2,thc+dth/2))).sum()*dth; fac=(2*PI*p.lam,PI*p.lam)[k]; Rd=P['Rd']; ends=fac*inner[k]*Rd**(b-4)/(1-p.a*RE_/Rd)**4+fac*G1*(e[0]**(4-b)/(4-b)/(1-p.a*e[0])**4+e[-1]**-b/b/(1-p.a/e[-1])**4)
        D=1. if k else 1/(1-p.lam*p.al*1.2072/((1-p.a)*P['Rd'])); h=H[k].reshape(na,n)*UP*D; e_=(E[k].reshape(na,n)+ends)*UP*D; gn=gs[k].g@Tv(n,cheb(n)); cf=(h-nu*gn*DN)@dct(n).T
        if probe is not None: probe['tail%d'%k]=(ts,h,e_)
        val=cf[:,0]+np.abs(cf[:,1:]).sum(1)+L*e_.max(1)+eps*L*(h+e_).max(1)/(1-eps); mar=-val/gn.mean(1); log('inner excess term %.2e'%(fac*inner[k]*Rd**(b-4)/(1-p.a*RE_/Rd)**4/gn.min())); log('sector %s, |s|>=%g: node ratio max %.5f, error %.1e, smallest margin %.4f'%(('k=0','|k|>=1')[k],P['Rd'],(h/gn).max(),(e_/gn).max(),mar.min())); ok&=bool((val<0).all());worst=min(worst,mar.min())
    return ok,worst
# ---------- instability: trial charge in the sector L=1, even parity ----------
def Mfac_x(h,s,w,rho,extra=0.,NF=24):
    X,Y=(rho+1/rho)/2,(rho-1/rho)/2; fs=np.linspace(0,PI/2,NF+1); M=0.
    for f0,f1 in zip(fs[:-1],fs[1:]):
        x=h*X*np.cos(f0); y=h*Y*np.sin(f1); g=y<1.5; y=np.minimum(y,1.5); ex=(s*(np.exp(x)-1+1-np.cos(y))+extra)/w*UP; ey=s*np.exp(x)*np.sin(y)/w*UP
        v=np.where(ex<1,(1-ex)**2,0)-ey*ey; M=np.maximum(M,np.where((v>1e-3)&g,np.maximum(v,1e-3)**-2.,np.inf))
    return M*UP
def kern1(p,zs,Rs,zt,Rt,tt):
    X=(zs*zs+Rs*Rs+p.C)+tt+(p.lam*zs)*zt; B=(p.lam*Rs)*Rt; r=np.sqrt((X-B)*(X+B)); return 2*PI*p.lam/(r*(X+r))
def trial_value(P,mass=None,log=lambda *a:None,probe=None):
    """rigorous lower bound of N=2<chi,K chi> and upper bound of D=<chi,L chi> per unit of log scale"""
    p=Model(mass or P['m'],'1/1000',[['0'],['1']]); a,A,d=p.a,p.A,p.d; W=P['W'];nh=P['nh']; cf=np.array(P['h']); na_,nb=cf.shape[1:]; ng=P['ng']
    # h > 0 on the whole support: values at centres of small boxes minus derivative bounds
    X0=(2*np.arange(16)+1)/16-1; T0=(np.arange(400)+.5)*PI/400; i_=np.arange(na_);b0=np.arange(nb); low=(np.einsum('iab,ap,bq->ipq',cf,Tv(na_,X0),np.cos(b0[:,None]*T0))).min((1,2))-(np.abs(cf).sum(2)@(i_**2))/16-(np.abs(cf).sum(1)@b0)*PI/800
    log('trial function: h > 0 on the whole support: %s, smallest lower bound on an interval relative to its size %.3f'%(bool((low>0).all()),(low/np.abs(cf).sum((1,2))).min()))
    if not (low>1e-9*np.abs(cf).sum((1,2))).all(): return -np.inf
    cells=[]
    for i in range(-nh,nh):
        x0,x1=i*W/nh,(i+1)*W/nh; kap=P['kappa']*(1+.5*min(1,max(0,max(x0,-x1)-1)/5)); s1=np.exp(x1); wmin=p.w(max(0,np.exp(x0)-A),p.C); m=int(np.ceil(s1*(x1-x0)/(2*kap*wmin))); m=max(m,P['mx']); mt=max(P['mt'],int(np.ceil(PI*s1/(2*kap*wmin))))
        for j in range(m):
            for k in range(mt): cells.append((x0+(x1-x0)*j/m,x0+(x1-x0)*(j+1)/m,PI*k/mt,PI*(k+1)/mt,i))
    c=np.array(cells); hi=c[:,4].astype(int); c=c[:,:4]; xm,hx,tm,ht=mids(c); C_=cf[np.where(hi>=0,hi,-hi-1)]; sg=np.where(hi>=0,1.,-1.); x0=np.where(hi>=0,hi,-hi-1)*W/nh+W/nh/2; hw=W/nh/2
    gx,gw=np.polynomial.legendre.leggauss(ng); x,t=nodes(c,gx); xi=np.clip((sg[:,None]*x-x0[:,None])/hw,-1,1); w=(hx*ht)[:,None]*np.outer(gw,gw).ravel()
    TA=np.cos(np.arange(na_)[:,None,None]*np.arccos(xi)); TB=np.cos(np.arange(nb)[:,None,None]*t); h=np.einsum('cab,acp,bcp->cp',C_,TA,TB,optimize=True)
    
    # second computation of h and of the weights in extended precision (Chebyshev recurrences)
    lx,lw=gauss_ld(ng); cl=c.astype(LD); Xm,Hx,Tm,Ht=mids(cl); xl=Xm[:,None]+Hx[:,None]*np.repeat(lx,ng); tl_=Tm[:,None]+Ht[:,None]*np.tile(lx,ng); wl=(Hx*Ht)[:,None]*np.outer(lw,lw).ravel(); TA=cheb_ld(na_,(sg[:,None]*xl-x0[:,None])/LD(hw)); TB=cheb_ld(nb,np.cos(tl_))
    hl=sum(TA[a_]*sum(C_[:,a_,b][:,None].astype(LD)*TB[b] for b in range(nb)) for a_ in range(na_)); st=np.sin(tl_); D=float((wl*2*(4*np.arctan(LD(1)))**2*np.sqrt(2*d*np.cosh(xl)+2*a*(1-a)*np.cos(tl_))*st**3*hl*hl).sum()); ql=(wl*np.exp(LD(2.25)*xl)*st**3*hl).ravel().astype(float)
    PP=np.exp(2.25*x)*np.sin(t)**3*h; q=(w*PP).ravel(); dev=float(np.abs(q/ql-1).max()); assert dev<1e-11 and (ql>0).all(); q=np.minimum(q,ql)*(1-1e-11);  s=np.exp(x); z=(s*np.cos(t)+A).ravel();R=(s*np.sin(t)).ravel(); sm=np.exp(xm); zc=sm*np.cos(tm)+A;Rc=sm*np.sin(tm); wc=p.w(np.hypot(zc,Rc),p.C)
    # coefficients of h on each cell, in x (Chebyshev, cell coordinates) for every b
    nx=cheb(na_); xx=xm[:,None]+hx[:,None]*nx; X2=np.clip((sg[:,None]*xx-x0[:,None])/hw,-1,1); T2=np.cos(np.arange(na_)[:,None,None]*np.arccos(X2)); cc=np.einsum('kp,acp,cab->ckb',dct(na_),T2,C_,optimize=True); ac=np.abs(cc)
    sinm=smax((c[:,2],c[:,3])); b_=[np.full(len(c),np.inf)]*4
    for r in RHOS:
        X,Y=(r+1/r)/2,(r-1/r)/2; tl=16*r**-(2*ng-1.)/(r-1)
        hs=(ac.sum(2)@(r**np.arange(na_))); xr=np.abs(xm)+hx*X; yx=hx*Y
        M=Mfac_x(hx,sm,wc,r,extra=sm*ht); v=hx*ht*tl*M*np.exp(2.25*(xm+hx*X))*sinm**3*hs; b_[0]=np.minimum(b_[0],v)
        lo=2*d*np.cos(np.minimum(yx,1.5))-2*a*(1-a); v=np.where((yx<1.5)&(lo>0),hx*ht*tl*2*PI**2*np.sqrt(2*d*np.cosh(xr)+2*a*(1-a))*sinm**3*hs**2,np.inf); b_[2]=np.minimum(b_[2],v)
        yt=ht*Y; ch=np.cosh(np.arange(nb)[None]*yt[:,None]); ht_=(ac.sum(1)*ch).sum(1); sn=sinm+ht*X+np.cosh(yt)-1+np.sinh(yt); smx=np.exp(c[:,1])
        M=Mfac('t',ht,smx,wc,r,extra=smx-sm); v=hx*ht*tl*M*np.exp(2.25*c[:,1])*sn**3*ht_; b_[1]=np.minimum(b_[1],v)
        lo=2*d-2*a*(1-a)*np.cosh(yt); v=np.where(lo>0,hx*ht*tl*2*PI**2*np.sqrt(2*d*np.cosh(np.abs(xm)+hx)+2*a*(1-a)*np.cosh(yt))*sn**3*ht_**2,np.inf); b_[3]=np.minimum(b_[3],v)
    e=(b_[0]+b_[1])*UP; eD=(b_[2]+b_[3]).sum()*UP; N=0.;Q=np.empty(len(c)); aq=np.abs(q); ch_=16
    tt=z*z+R*R
    with upward():                      # lower bound of the sum: every step bounds -N from above
        for i in range(0,len(q),ch_):   # symmetric kernel: the diagonal block once, the blocks to its right twice
            zi,Ri,b=z[i:i+ch_,None],R[i:i+ch_,None],q[i:i+ch_]; N+=b@(kern1_neg(p,zi,Ri,z[None,i:i+ch_],R[None,i:i+ch_],tt[None,i:i+ch_])@b)
            for j in range(i+ch_,len(q),BL): N+=2*(b@(kern1_neg(p,zi,Ri,z[None,j:j+BL],R[None,j:j+BL],tt[None,j:j+BL])@q[j:j+BL]))
    N=-N; aq=aq*(1+1e-10)
    see=0.
    for i in range(0,len(c),16):
        Q[i:i+16]=kern1(p,zc[i:i+16,None],Rc[i:i+16,None],z[None],R[None],tt[None])@aq; see+=(e[i:i+16]@(kern1(p,zc[i:i+16,None],Rc[i:i+16,None],zc[None],Rc[None],(zc*zc+Rc*Rc)[None])@e))
    N*=2; eN=2*(2*(e@Q)+see)*UP; 
    if probe is not None: probe.update(p=p,c=c,e=e,q=q,z=z,R=R,zc=zc,Rc=Rc,tt=tt,C_=C_,sg=sg,x0=x0,hw=hw,N=N,eN=eN,D=D,eD=eD)
    log('trial: weights agree to %.1e with extended precision'%dev); log('trial: %d cells, %d nodes, N=%.6f +- %.1e, D=%.6f +- %.1e, ratio >= %.5f'%(len(c),len(q),N,eN,D,eD,(N*DN-eN)/(D*UP+eD))); return (N*DN-eN)/(D*UP+eD)
# ---------- exact identities (rational arithmetic) and the main program ----------
def exact_identities(m):
    m=Fr(m); a=1/(m+1);A=1/(m+2);C=(1-a)*(1+A);d=1-a*a; assert d==m*(m+2)/(m+1)**2 and 2*a*(1-a)==2*m/(m+1)**2 and C==m/(m+1)*(A+1)
    vals=[Fr(-3),Fr(-1),Fr(0),Fr(1,2),Fr(2),Fr(5,3)]; import random; rnd=random.Random(1); al=Fr(3,50)
    dot=lambda x,y:sum(i*j for i,j in zip(x,y))
    for _ in range(400):
        s,t,q=([rnd.choice(vals)*rnd.randint(1,7) for _ in range(3)] for _ in range(3)); mu=Fr(rnd.randint(0,9),4)
        g=dot(s,s)+dot(t,t)+dot(q,q)+2*a*(dot(s,t)+dot(s,q)+dot(t,q))+mu; sp=[x+A*y for x,y in zip(s,q)];tp=[x+A*y for x,y in zip(t,q)]
        assert g==dot(sp,sp)+dot(tp,tp)+2*a*dot(sp,tp)+C*dot(q,q)+mu                                             # shift
        assert d*(dot(s,s)+dot(q,q))+2*a*(1-a)*dot(s,q)==d*dot(sp,sp)+C*dot(q,q)                                 # L^2
        assert dot(s,s)+dot(q,q)+2*a*dot(s,q)-a*a*dot([x+y for x,y in zip(s,q)],[x+y for x,y in zip(s,q)])==d*dot(sp,sp)+C*dot(q,q)
        S,T=sp,tp; QG=dot(S,S)+dot(T,T)+2*a*dot(S,T)+C; QP=QG-2*a*(S[2]-al)*(T[2]-al)
        v=[a*S[0],a*S[1],a*al]; k2=d*(S[0]**2+S[1]**2)+S[2]**2+C+2*a*al*S[2]-2*a*al**2-a*a*al**2
        assert QP==sum((x+y)**2 for x,y in zip(T,v))+k2 and QG==sum((x+a*y)**2 for x,y in zip(T,S))+d*dot(S,S)+C  # squares
        assert k2>=d*dot(S,S)+C-al**2*(1+a)**2
        As=lambda z:dot(z,z)+C/2+2*a*al*z[2]-a*al**2
        assert QP==As(S)+As(T)+2*a*(S[0]*T[0]+S[1]*T[1]) and As(S)>=C/2-a*al**2-a*a*al**2>0
    return True
def two_plus_one(m):           # kappa/(2 pi^2 sqrt(1-a^2)) for the 2+1 system
    a=1/(1+float(m)); return 2/(PI*a*a)*(a/np.sqrt(1-a*a)-np.arcsin(a))
def kernel_check(P):        # closed forms of K_0, K_1 against the azimuthal integral of the original kernel
    p=Model(P['m'],P['alpha'],P['eta']); rng=np.random.default_rng(0); ph=2*PI*np.arange(4000)/4000; e=0.
    for _ in range(200):
        r1,r2=np.exp(rng.uniform(-3,3,2)); a1,a2=rng.uniform(.05,PI-.05,2); z,R,y,S=r1*np.cos(a1),r1*np.sin(a1),r2*np.cos(a2),r2*np.sin(a2)
        zs,zt=z-p.A,y-p.A                      # unshifted variables s = s'-A q, t = t'-A q, |q|=1
        G=1/(R*R+zs*zs+S*S+zt*zt+1+p.lam*(R*S*np.cos(ph)+zs*zt+zs+zt)); PP=1/(1/G-p.lam*(z-p.al)*(y-p.al)); k=kern(p,z,R,y,S); I=lambda v:v.mean()*2*PI
        e=max(e,abs(I(PP-G)/((z-p.al)*(y-p.al)*k[0])-1) if abs((z-p.al)*(y-p.al))>1e-3 else 0,abs(-I(np.cos(ph)*G)/(R*S*k[1])-1))
    return e
def main():
    t0=time.time(); say=lambda *x:print('   [%5.1fs]'%(time.time()-t0),*x,flush=True); P=json.load(open('cert_stability.json')); Q=json.load(open('cert_instability.json')); res=[]
    def claim(i,ok,txt): res.append(bool(ok)); print('CLAIM %d: %s  %s'%(i,'PASS' if ok else 'FAIL',txt),flush=True)
    nu=.998; rt=rounding_test(); say('upward rounding against exact rational values:',rt); r=supersolution(P,P,nu,'full',say)
    ok=rt and exact_identities(P['m']) and exact_identities(Q['m'])
    ke=kernel_check(P); say('closed forms of K_0, K_1 against direct azimuthal integration: largest relative difference %.1e'%ke); ok=ok and ke<1e-6
    claim(1,ok and r['majorant'],'exact identities, positivity of the comparison kernel, F f >= 1 for the partition (m = 2/25, alpha = 3/50)')
    claim(2,ok and r['majorant'] and r['core'] and r['tail'],'supersolution T g <= 0.998 g in all sectors, so T_off >= -0.998 T_diag at m = 2/25')
    claim(3,ok and r['majorant'] and r['core'] and r['tail'] and Fr(P['m'])==Fr(2,25) and concavity_check(say),'stability for every m >= 2/25 and every alpha (claim 2 and concavity)')
    v=trial_value(Q,None,say); claim(4,ok and v>1.002 and Fr(Q['m'])==Fr(93,1250),'trial charge: -T_off/T_diag >= %.5f > 1.002 at m = 93/1250 = 0.0744, so instability for every m <= 0.0744'%(np.floor(v*1e5)/1e5))
    k1,k2=two_plus_one(Fr(93,1250)),two_plus_one(Fr(147,2000)); k3=two_plus_one(Fr(734,10000)); say('2+1 values at m = 0.0744, 0.0735, 0.0734: %.6f %.6f %.6f'%(k1,k2,k3))
    lo,hi=.1,.4                   # comparison only: root of Lambda(m,3) = 2 Lambda_2(m) = 1, arXiv:1201.5740 Eq. (2.16)
    for _ in range(60): mid=(lo+hi)/2; lo,hi=(mid,hi) if 2*two_plus_one(mid)>1 else (lo,mid)
    say('for comparison: Theorem 2.2 of arXiv:1201.5740 at N = 3 gives stability for m > %.5f'%hi)
    claim(5,k1<.992 and k2<1-1e-5 and k3>1+1e-5 and res[3],'2+1 system stable at m = 0.0735 and at 0.0744, so m_c(3+1) >= 0.0744 > m_c(2+1), with m_c(2+1) in (0.0734, 0.0735)')
    # negative controls
    sub=lambda S:np.arange(0,len(S),25); quiet=lambda *x:None
    c1=supersolution(P,P,.98,'core',quiet,sub); a=not c1['core'] and c1['majorant']; say('control 1, same certificate with the too small constant 0.98: rejected =',a,'margin %.4f'%c1['margin'])
    P3=dict(P); n2=P['n']**2; x=list(P['core0']); j=100; x[j*n2:(j+1)*n2]=[.97*y for y in x[j*n2:(j+1)*n2]]; P3['core0']=x; c2=supersolution(P3,P3,nu,'core',quiet,lambda S:np.array([j-1,j,j+1])); b=not c2['core']; say('control 2, one cell of the certificate lowered by 3 percent: rejected =',b,'margin %.4f'%c2['margin'])
    Q2=dict(Q); Q2['m']='2/25'; v2=trial_value(Q2,None,quiet); c=v2<1; say('control 3, trial charge at the stable mass m = 0.08: ratio %.4f, rejected ='%v2,c)
    claim(6,a and b and c,'negative controls are rejected'); print('ALL CLAIMS PASS' if all(res) else 'SOME CLAIM FAILED','(%.0f s)'%(time.time()-t0)); return 0 if all(res) else 1
def concavity_check(say):
    """numerical illustration of d^2L/da^2 = -int 2B^2/D^3 dt (proved in proof.md), one point"""
    s2,q2,sq,mu,a=1.3,.7,-.4,.5,.6; v2=s2+q2+2*sq; g=lambda a:2*PI**2*np.sqrt(s2+q2+2*a*sq-a*a*v2+mu); h=1e-3; l=(g(a+h)-2*g(a)+g(a-h))/h**2
    x,w=np.polynomial.legendre.leggauss(400); y=(x+1)/2; r=y/(1-y); jw=w/2/(1-y)**2; u,wu=np.polynomial.legendre.leggauss(80); B=2*(r[:,None]*np.sqrt(v2)*u+sq); D=r[:,None]**2+s2+q2+mu+a*B; i=(2*B**2/D**3*wu).sum(1)@(jw*r*r)*2*PI
    say('second derivative of L in a: %.6f, minus the integral: %.6f'%(l,-i)); return abs(l+i)<1e-4*abs(l)
if __name__=='__main__': sys.exit(main())
