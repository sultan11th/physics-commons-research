"""Checker for: every global minimizer of the Gaussian spring log symbol over area-one planar lattices has a mirror line (all t>0).
Run: python3 -I verify.py     (one core, needs numpy and mpmath, reads certificate.npz in the same folder)
     python3 -I verify.py N   (same checks, the tree slabs spread over N processes)
The statements and the proofs behind each check are in proof.md, with the same names."""
import os,sys,time
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np
from numpy.polynomial.legendre import leggauss
pi=np.pi
# ---------- directed rounding: intervals of arrays, every operation moves both ends one float outward ----------
dn=lambda a:np.nextafter(a,-np.inf)
upw=lambda a:np.nextafter(a,np.inf)
class Iv:
    """interval [lo,hi]. a divisor is known to be >=0, so a lower end <=0 gives the upper end infinity"""
    __array_ufunc__=None
    def __init__(s,lo,hi=None): s.lo=np.asarray(lo,float); s.hi=s.lo if hi is None else np.asarray(hi,float)
    def __add__(s,o): o=iv(o); return Iv(dn(s.lo+o.lo),upw(s.hi+o.hi))
    def __neg__(s): return Iv(-s.hi,-s.lo)
    def __sub__(s,o): return s+(-iv(o))
    def __rsub__(s,o): return iv(o)+(-s)
    def __mul__(s,o):
        o=iv(o); p=(s.lo*o.lo,s.lo*o.hi,s.hi*o.lo,s.hi*o.hi); return Iv(dn(np.minimum(np.minimum(p[0],p[1]),np.minimum(p[2],p[3]))),upw(np.maximum(np.maximum(p[0],p[1]),np.maximum(p[2],p[3]))))
    def __truediv__(s,o):
        o=iv(o)
        if not (o.hi>0).all(): raise ValueError('divisor')
        return s*Iv(dn(1/o.hi),np.where(o.lo>0,upw(1/np.where(o.lo>0,o.lo,1)),np.inf))
    def __rtruediv__(s,o): return iv(o)/s
    def __pow__(s,n):
        r=s
        for _ in range(n-1): r=r*s
        return r
    __radd__=__add__; __rmul__=__mul__
    def __getitem__(s,i): return Iv(s.lo[i],s.hi[i])
def iv(a): return a if isinstance(a,Iv) else Iv(a)
PIv=Iv(np.nextafter(pi,0),np.nextafter(pi,4))
XT=1e-14        # relative allowance for the library functions exp, log, sin, cos, sinh, cosh (about 45 units in the last place)
def iexp(x): x=iv(x); return Iv(np.maximum(dn(np.exp(x.lo)*(1-XT)),0),upw(np.exp(x.hi)*(1+XT))+1e-300)
def ilog(x): a,b=np.log(x.lo),np.log(x.hi); return Iv(a-XT*np.abs(a)-1e-15,b+XT*np.abs(b)+1e-15)
def isqrt(x): x=iv(x); return Iv(np.maximum(dn(np.sqrt(x.lo)),0),upw(np.sqrt(x.hi)))
def imin(a,b): return Iv(np.minimum(a.lo,b.lo),np.minimum(a.hi,b.hi))
def isum(x,axis=0):
    """the pad covers the summation error in any order: n terms, relative error n*1.2e-16 of the sum of moduli"""
    n=x.lo.shape[axis]+2; return Iv(x.lo.sum(axis)-n*2.3e-16*np.abs(x.lo).sum(axis),x.hi.sum(axis)+n*2.3e-16*np.abs(x.hi).sum(axis))
def total(L):
    r=L[0]
    for x in L[1:]: r=r+x
    return r
# ---------- Part I: harm/lead < 1 on region I (h=pi*y/t, tau=t*y) ----------
STAIR=[(.25,.866),(.30,.95),(.35,1.11),(.40,1.32),(.45,1.65)]   # region I = union {t<=t_i, y>=y_i}. .866<sqrt(3)/2, so all reduced shapes with t<=.25 are included
J=4
def words(i,h):
    """bound of the sum over words of length i with V>=2 of V exp(-hV) (Lemma 3)"""
    return iexp(-2*(h-1))*(Iv(2.)/iexp(1.))*(1+isqrt(2*i*PIv))**(i-1)
def S_iv(a,tau):
    """interval of sum_{n>=1} n^a exp(-pi n^2 tau), tau>=.05: the terms with n>=80 are below 1e-300 in total"""
    n=np.arange(1,80.)[:,None]; r=isum(Iv(n**a)*iexp(-(PIv*Iv(n*n)*Iv(np.asarray(tau,float)[None,:])))); return Iv(r.lo,r.hi+1e-300)
def S_direct(a,tau): r=S_iv(a,tau); return (r.lo+r.hi)/2
def mu_low(ta,tb):
    """lower bound of mu on tau in [ta,tb]"""
    ta,tb=np.asarray(ta,float),np.asarray(tb,float); qa,qb=iexp(-(PIv*ta)),iexp(-(PIv*tb)); T=Iv(tb); f=Iv(.25)-T/PIv
    big=4*PIv*qb**2*(1-4*qa**6); small=1/isqrt(2*T)*(PIv/(T*T))*Iv(np.maximum(f.lo,0),np.maximum(f.hi,0))*iexp(-(PIv/(8*Iv(ta))))
    return np.where(ta>=.5,big.lo,small.lo)
def part1_ratio(h,T0u,T0l,S,ql,mu,nu=120,eps_split=False):
    """upper bound of (sum of harmful terms)/lead at the points h (arrays over cells). theta(0) in [T0l,T0u], S[a]>=sum n^a q^{n^2}, ql<=q, mu a lower bound"""
    S=[iv(s) for s in S]; T0=Iv(np.asarray(T0l,float)+0*h,np.asarray(T0u,float)+0*h); q=Iv(np.asarray(ql,float)+0*h); h=Iv(h); mu=iv(mu)
    B1,B2,B3,B4=[c*PIv**p*S[p] for c,p in ((4,1),(8,2),(16,3),(32,4))]; A2=4*PIv*S[2]; A4=4*PIv*S[4]; r2_=isqrt(2.)
    H=isqrt(h/PIv); G=iexp(-h); k=range(1,6)          # sums over k are cut at 5, the factors 1.001 and 2.001 cover the rest since h>=8
    sG=total([iexp(-(j*j*h)) for j in k]); s2G=total([j*j*iexp(-(j*j*h)) for j in k])
    Du=T0*(1+2.001*sG); lead=mu*iexp(-(h*.5))/(r2_*H*Du*Du)
    a_=A2*2.001*s2G/T0*(1+J/(H*T0))
    b_=A2/(r2_*H*T0*T0)*1.001*total([j*j*iexp(-(h*(j*j/2))) for j in (2,3,4)])
    c_=total([A2/(isqrt(float(i))*H*T0)*words(i,h) for i in range(3,J+2)])
    e=np.arange(nu+1)/(2.*nu); lo,hi=e[:-1,None],e[1:,None]; wid=2*(Iv(hi)-Iv(lo)); mean=lambda f:isum(wid*f)       # integral over |u|<=1/2 of an even function
    g=iexp(-(h*(Iv(lo)*lo))); gl=iexp(-(h*(Iv(hi)*hi))); om=1-g; om=Iv(np.maximum(om.lo,0),np.maximum(om.hi,1e-300))
    X={j:iexp(-(h*((j-Iv(hi))*(j-Iv(hi)))))+iexp(-(h*(j*j))) for j in k}
    sg=lambda a,k0=1:1.001*total([float(j**a)*X[j] for j in k if j>=k0])
    s=[sg(a) for a in range(5)]; z=[sg(a,2) for a in range(5)]; gJ=g**(J+1)
    r0=2*G*A4*mean(2*gJ/(T0*om+4*q*g))
    aa=4*(1-iexp(-(h*.25)))*T0; cc=16*q*gl; ac=isqrt(aa*cc)
    def rat(s0,s1,s2,b0,b1,b2,direct):
        qd=.5*(4*h*h*s2*b0/aa+2*h*s1*b1/ac+s0*b2/cc); di=direct/(T0*om)
        if not eps_split: return imin(qd,di)
        m=hi<=.25; return Iv(np.where(m,qd.lo,di.lo),np.where(m,qd.hi,di.hi))
    rd=rat(s[0],s[1],s[2],T0,B1,B2,s[0]*T0); ok=rd.hi.max(0)<1; rd=Iv(rd.lo,np.where(ok,rd.hi,.5))
    rN=rat(s[1],s[2],s[3],B1,B2,B3,2*B1*s[1]); rNx=rat(s[2],s[3],s[4],B2,B3,B4,2*B2*s[2]); r2=rat(z[2],z[3],z[4],B2,B3,B4,2*B2*z[2])
    P=g+s[0]; ie=1/(1-rd); PJ=P**J
    I=rNx*ie*((J+1)*PJ*s[0]+gJ*rd)+r2*gJ+rN*ie*((J+1)*PJ*s[1]*B1/T0*(1+P)+PJ*P*rN*ie)
    return np.where(ok,((a_+b_+c_+r0+.25*mean(I))/lead).hi,np.inf)
def part1(stair=STAIR,tau0=.08,tau1=1.6,rel=.002):
    n=int(np.log(tau1/tau0)/rel)+1; ed=np.geomspace(tau0,tau1,n+1); ed[0]=tau0; ed[-1]=tau1; ta,tb=ed[:-1],ed[1:]
    h=np.min([np.maximum((PIv*ta/(Iv(t)*t)).lo,(PIv*(Iv(y)*y)/tb).lo) for t,y in stair],0)
    S=[S_iv(a,ta).hi for a in range(5)]; T0u=(1+2*S_iv(0,ta)).hi; T0l=(1+2*S_iv(0,tb)).lo; q=iexp(-(PIv*tb)).lo; mu=mu_low(ta,tb)
    r=np.concatenate([part1_ratio(h[c],T0u[c],T0l[c],[s[c] for s in S],q[c],mu[c]) for c in (slice(i,i+64) for i in range(0,n,64))])
    # tail tau->0 on y=sqrt3/2: majorants gamma/2 (pi tau)^{-(a+1)/2} + (a/(2 e pi tau))^{a/2}
    t=np.array([tau0]); pt=PIv*t; rp=isqrt(PIv); gam=[rp,iv(1.),rp*.5,iv(1.),rp*.75]
    Sm=[(.5*gam[a]/isqrt(pt)**(a+1)+(isqrt(a/(2*iexp(1.)*pt))**a if a else 1.)).hi for a in range(5)]; T=1/isqrt(Iv(t))
    rs=part1_ratio((.75*PIv/t).lo,(T*(1+1e-9)).hi,T.lo,Sm,iexp(-pt).lo,mu_low(t,t),eps_split=True)[0]
    # tail tau->infinity on t=t_last
    t=np.array([tau1]); S=[S_iv(a,t).hi for a in range(5)]
    rl=part1_ratio((PIv*t/(Iv(stair[-1][0])*stair[-1][0])).lo,(1+2*S_iv(0,t)).hi,1+0*t,S,iexp(-(PIv*t)).lo,mu_low(t,t))[0]
    return h.min(),r,ed,rs,rl

# ---------- interval arithmetic, quadrature, tree (Part II) ----------
NC,ND=20,16       # Gauss nodes per panel: centre values, derivative bounds
IDX=['x','y','t','xx','xy','yy','xt','yt','xxx','xxy','xyy','yyy','xxt','xyt','yyt']
KI={k:i for i,k in enumerate(IDX)}
srt=lambda p:''.join(sorted(p,key='xyt'.index))
# ---------- outward rounded interval arithmetic on pairs (lo,hi) ----------
def wd(lo,hi): return np.nextafter(lo,-np.inf),np.nextafter(hi,np.inf)       # one rounded operation per call
def mul(a,b):
    p=a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]
    return wd(np.minimum(np.minimum(p[0],p[1]),np.minimum(p[2],p[3])),np.maximum(np.maximum(p[0],p[1]),np.maximum(p[2],p[3])))
def add(a,*r):
    for b in r: a=wd(a[0]+b[0],a[1]+b[1])
    return a
def sc(c,a): return wd(c*a[0],c*a[1]) if c>=0 else wd(c*a[1],c*a[0])
def sq(a): return wd(np.where((a[0]<=0)&(a[1]>=0),0,np.minimum(a[0]**2,a[1]**2)),np.maximum(a[0]**2,a[1]**2))
PI=(np.nextafter(pi,0),np.nextafter(pi,4))
def dens(m,n,T,X0,Y):
    """intervals of the derivatives of E=-pi t((m+nx)^2/y+n^2 y)"""
    X=(m+n*X0[0]-1e-14,m+n*X0[1]+1e-14); iy=wd(1/Y[1],1/Y[0]); iy2=sq(iy); X2=sq(X); nX=wd(n*X[0],n*X[1]); X2iy2=mul(X2,iy2); n2=n*n; e={}
    e['']=add(mul(X2,iy),wd(n2*Y[0],n2*Y[1])); e['']=(-e[''][1],-e[''][0])
    e['x']=sc(-2,mul(nX,iy)); e['xx']=sc(-2,(n2*iy[0],n2*iy[1])); e['y']=wd(-(n2-X2iy2[0]),-(n2-X2iy2[1])); e['yy']=sc(-2,mul(X2iy2,iy))
    e['xy']=sc(2,mul(nX,iy2)); e['xyy']=sc(-4,mul(nX,mul(iy2,iy))); e['xxy']=sc(2,(n2*iy2[0],n2*iy2[1])); e['yyy']=sc(6,mul(X2iy2,iy2)); e['xxx']=(0*X[0],0*X[0])
    E={}
    for k in list(e): p=mul(PI,wd(*e[k])); E[k]=mul(p,T); E[k+'t']=p
    return E
def wders(E,keys):
    w=(np.exp(E[''][0])*(1-1.01*XT),np.exp(E[''][1])*(1+1.01*XT)+1e-300); out={'':w}
    for k in keys:
        if len(k)==1: b=E[k]
        elif len(k)==2: b=add(E[k],sq(E[k[0]]) if k[0]==k[1] else mul(E[k[0]],E[k[1]]))
        else:
            a,c,d=k; b=add(E[k],mul(E[srt(a+c)],E[d]),mul(E[srt(a+d)],E[c]),mul(E[srt(c+d)],E[a]),mul(E[a],mul(E[c],E[d])))
        out[k]=mul(b,w)
    return out
def logd(A,k):
    neg=lambda a:(-a[1],-a[0])
    if len(k)==1: return A[k]
    if len(k)==2: return add(A[k],neg(sq(A[k[0]]) if k[0]==k[1] else mul(A[k[0]],A[k[1]])))
    a,c,d=k; return add(A[k],neg(mul(A[srt(a+c)],A[d])),neg(mul(A[srt(a+d)],A[c])),neg(mul(A[srt(c+d)],A[a])),sc(2,mul(A[a],mul(A[c],A[d]))))
class Band:
    """bond list, quadrature matrix and ellipse tables for t in [ta,tb], x in [0,.5], y in [ya,yb]"""
    def __init__(s,ta,tb,ya,yb,rho=None,cut=34.,quad=True):
        s.box=(ta,tb,ya,yb); s.rho=rho or ((1.8,1.35) if ya>1.6 else (1.8,1.5) if ya>1.2 else (1.6,1.8) if tb<.3001 else (1.7,1.8) if tb<.4501 else (1.8,1.6)); L=[(m,n) for n in range(0,26) for m in range(-45,46) if n>0 or m>0]
        m=np.array([a for a,b in L],float)[:,None]; n=np.array([b for a,b in L],float)[:,None]
        # upper bound of the weight over the band, y split in slices
        ys=np.linspace(ya,yb,41); I=lambda a,b:(np.array([a]),np.array([b])); wm=np.zeros(len(L)); tail=np.zeros((16,len(L)))
        Cb=(pi**2*(abs(m)+abs(n))**2)[:,0]
        for a,b in zip(ys[:-1],ys[1:]):
            E=dens(m,n,I(ta,tb),I(0,.5),I(a,b)); w=wders(E,IDX); wm=np.maximum(wm,w[''][1][:,0])
            tail=np.maximum(tail,np.stack([np.maximum(abs(w[k][0]),abs(w[k][1]))[:,0] for k in ['']+IDX]))
        keep=wm>np.exp(-cut); om=tail[:,~keep]; k1=(abs(m)+abs(n))[~keep,0]; tl=lambda U:(om@U)*1.001+1e-14      # omitted bonds, the rest outside the list is below 1e-14 (proof.md)
        s.tail=tl(Cb[~keep]); bR,bS=[(r-1/r)/4*(1+1e-9) for r in s.rho]; s.tailR=tl(2*(1+np.cosh(pi*bR*k1))); s.tailS=tl(pi**2*(1.1*k1)**2+4*np.sinh(pi*bS*k1/2)**2); s.tailT=lambda far:tl(2*(np.cosh(pi*far[None,:]*k1[:,None])-1)/far[None,:]**2)
        s.m=m[keep];s.n=n[keep]; s.ok=keep.sum()<=100 and (abs(m)+abs(n))[keep].max()<=30;s.Cb=Cb[keep]; s.W,s.C=s.rule(NC); s.WD,s.CD=s.rule(ND)
        if not s.ok: raise ValueError('bond list')
        if quad: s.tables()
    def rule(s,N):
        g,w=leggauss(N); r=(g+1)/2; wr=w/2; sg=np.concatenate([(g-1)/2,(g+1)/2]); ws=np.concatenate([w/2,w/2]); R,S=np.meshgrid(r,sg,indexing='ij'); W=(np.outer(wr*r,ws)/2).ravel()
        P1=(R[...,None]*(s.m.T+S[...,None]*s.n.T)/2).reshape(-1,len(s.m)); P2=(R[...,None]*(s.m.T*S[...,None]+s.n.T)/2).reshape(-1,len(s.m)); rr=np.concatenate([R.ravel()]*2)[:,None]
        return np.concatenate([W,W]),4*np.sin(pi*np.concatenate([P1,P2]))**2/rr**2
    # ---- ellipse tables ----
    def tables(s,ns=24,nph=48,nr=20):
        ph=np.linspace(0,pi,nph+1); p0,p1=ph[:-1],ph[1:]
        def ell(rho):
            A,B=(rho+1/rho)/4*(1+1e-12),(rho-1/rho)/4*(1+1e-12); a1=.5+A*np.cos(p0)+1e-13; a0=.5+A*np.cos(p1)-1e-13
            return a0,a1,np.maximum(B*np.minimum(np.sin(p0),np.sin(p1))-1e-13,0),B*np.where((p0<=pi/2)&(p1>=pi/2),1,np.maximum(np.sin(p0),np.sin(p1)))+1e-13
        a0,a1,b0,b1=ell(s.rho[0])
        def absr(u,v): return np.where((u<=0)&(v>=0),0,np.minimum(abs(u),abs(v))),np.maximum(abs(u),abs(v))
        def cosr(A0,A1):
            k=np.ceil(A0/(2*pi)-1e-12); mx=np.where(2*pi*k<=A1+1e-11,1.,np.maximum(np.cos(A0),np.cos(A1)))+1e-12
            k=np.ceil((A0-pi)/(2*pi)-1e-12); mn=np.where(2*pi*k+pi<=A1+1e-11,-1.,np.minimum(np.cos(A0),np.cos(A1)))-1e-12; return mn,mx
        nb=len(s.m); sg=np.linspace(-1,1,2*ns+1); Zp=[];Zn=[];Up=[];TQ=[];TC=[];far_=[]
        aa0,aa1=absr(a0,a1); far=np.hypot(aa1,b1)
        for (m,n) in ((s.m,s.n),(s.n,s.m)):
            u,v=(m+n*sg[:-1])/2,(m+n*sg[1:])/2; G0,G1=absr(np.minimum(u,v)-1e-13,np.maximum(u,v)+1e-13); G0=G0[:,:,None];G1=G1[:,:,None]
            c0,c1=cosr(2*pi*aa0*G0,2*pi*aa1*G1); C0=np.cosh(2*pi*b0*G0);C1=np.cosh(2*pi*b1*G1)
            z=2*(1-np.where(c1>=0,c1*C1,c1*C0)); Zp.append(np.maximum(z,0));Zn.append(np.maximum(-z,0)); Up.append(2*(C1-c0))
            TC.append(4*np.sinh(pi*far*G1)**2/far**2); TQ.append(np.broadcast_to(2*(2*pi*G0)**2,z.shape))
        f=lambda L:np.stack(L,1).reshape(nb,-1); s.r=[f(x) for x in (Zp,Zn,Up,TQ,TC)]; s.a0=a0; s.nph=nph; s.far2=far**2; s.tT=np.tile(s.tailT(far*(1+1e-9)),(1,2*2*ns))
        a0,a1,b0,b1=ell(s.rho[1])   # s-direction
        r1=np.linspace(0,1,nr+1)[1:]; r0=r1-1/nr; r1=r1[None,:,None]; r0=np.maximum(r0,0)[None,:,None]; Zp=[];Zn=[];Up=[]
        for (m,n) in ((s.m,s.n),(s.n,s.m)):
            for sh in (0,-1):
                m_=m[:,:,None];n_=n[:,:,None]; u=m_+n_*(a0+sh); v=m_+n_*(a1+sh); D0,D1=absr(np.minimum(u,v)-1e-13,np.maximum(u,v)+1e-13); bn=abs(n_)
                c0,c1=cosr(pi*r0*D0,pi*r1*D1); C0=np.cosh(pi*r0*bn*b0);C1=np.cosh(pi*r1*bn*b1); ch=2*np.sinh(pi*r1*bn*b1/2)**2/r1**2
                z=2*(1-np.where(c1>=0,c1*C1,c1*C0)); z=np.where(z>=0,z/r1**2,z/np.maximum(r0,1e-9)**2)
                tay=lambda D:2*(pi**2*D**2/2*(1-1e-12)-pi**4*r1**2*D**4/24*(1+1e-12)-ch*(1+1e-12)); z=np.maximum(z,np.minimum(tay(D0),tay(D1)))
                Zp.append(np.maximum(z,0));Zn.append(np.maximum(-z,0)); Up.append(2*(ch+np.minimum(pi**2*D1**2/2,(1-c0)/np.maximum(r0,1e-9)**2)))
        s.s=[f(x) for x in (Zp,Zn,Up)]
    def quad_error(s,T,X,Y,logF=False):
        """bounds E[k] of |int L_k - quadrature| valid for all parameters in the boxes (arrays), or raises"""
        E=dens(s.m,s.n,T,X,Y); w=wders(E,IDX); wl,wu=w[''][0].T,w[''][1].T; nb=wl.shape[0]
        Uk=np.stack([np.maximum(abs(w[k][0]),abs(w[k][1])).T for k in IDX])       # keys x boxes x bonds
        Zp,Zn,Up,TQ,TC=s.r; sl=1e-9
        lam=(wl@Zp-wu@Zn)-sl*(wu@(Zp+Zn))-s.tailR[0]; tay=wl@TQ-wu@TC-sl*(wu@(TQ+TC))-s.tT[0]
        sh=(nb,-1,s.nph); re=(lam>0).reshape(sh); td=(tay>0).reshape(sh)
        lastRe=np.where(re.all(2),s.nph,np.argmin(re,2))                      # number of leading boxes with Re lambda>0
        firstT=s.nph-np.where(td.all(2),s.nph,np.argmin(td[:,:,::-1],2))      # Taylor boxes from firstT on
        edge=np.arange(s.nph); okidx=(s.a0>=0).sum()                          # box edges phi_j, j<=okidx, have Re zeta>=0
        if not ((firstT<=np.minimum(lastRe,okidx)).all()): raise ValueError('winding')
        a=np.where(lam>0,1/np.where(lam>0,lam,1),np.inf); b=np.where(tay>0,1/np.where(tay>0,tay,1),np.inf)
        ul=(Uk@Up)*(1+1e-9)+s.tailR[1:,None,None]; ut=(Uk@TC)*(1+1e-9)+s.tT[1:,None,:]
        with np.errstate(invalid='ignore'): R=np.fmin(np.where(np.isfinite(a),ul*a,np.inf),np.where(np.isfinite(b),ut*b,np.inf))
        if not np.isfinite(R).all(): raise ValueError('r')
        Zp,Zn,Up=s.s; ls=(wl@Zp-wu@Zn)-sl*(wu@(Zp+Zn))-s.tailS[0]
        if not (ls>0).all(): raise ValueError('s')
        Rs=((Uk@Up)*(1+1e-9)+s.tailS[1:,None,None])/ls; M=[Mb(R),Mb(Rs)]; geo=lambda N,j:s.rho[j]**(-2.*N)/(1-1/s.rho[j])*1.0001
        # panel sums: r-direction 4 panels x 1/2 x 4 x sup|zeta|<=1.15, s-direction 4 panels x 1/2 x 4 x int r dr
        out=[{k:9.2*geo(N,0)*M[0][k]+4*geo(N,1)*M[1][k] for k in IDX} for N in (NC,ND)]; s.Mmax=max(M[j][k].max() for j in (0,1) for k in IDX if len(k)<3)
        if logF:   # |log(lambda/zeta^2)|: modulus between bounds, |Im|<=3 pi/2 in r, <=pi/2 in s (argument count in proof.md)
            fr=np.tile(s.far2,lam.shape[1]//s.nph); lo=.99*min(np.maximum(lam/fr,np.where(tay>0,tay,-1)).min(),ls.min()); hi=max((wu@TC).max(),(wu@Up).max())*1.01
            out[0]['F']=(9.2*geo(NC,0)+4*geo(NC,1))*(max(abs(np.log(lo)),abs(np.log(hi)))+4.7124)
        return out
def Mb(R):
    M={}; r=lambda k:R[KI[srt(k)]]
    for k in IDX:
        if len(k)==1: m=r(k)
        elif len(k)==2: m=r(k)+r(k[0])*r(k[1])
        else: a,c,d=k; m=r(k)+r(a+c)*r(d)+r(a+d)*r(c)+r(c+d)*r(a)+2*r(a)*r(c)*r(d)
        M[k]=m.max(1)
    return M
SUBKEYS={'x':['x'],'y':['y'],'xx':['x','xx'],'s':['x','y','xx','xy','yy']}
def lmat(B,w,k):
    """interval of C@w_k with matrix error, bond tail"""
    lo,hi=w[k]; e=1e-12*(B.Cb@np.maximum(abs(lo),abs(hi)))+B.tail[0 if k=='' else 1+KI[k]]; return B.C@lo-e,B.C@hi+e
def integrals(B,T,X,Y,keys,want):
    w=wders(dens(B.m,B.n,T,X,Y),keys); l=lmat(B,w,''); 
    if not (l[0]>0).all(): raise ValueError('lambda')
    il=wd(1/l[1],1/l[0]); A={k:mul(lmat(B,w,k),il) for k in keys}; out={}
    for k in want: z=logd(A,k); out[k]=(B.W@z[0]-1e-12*np.abs(z[0]).max(0),B.W@z[1]+1e-12*np.abs(z[1]).max(0))
    return out

# ---------- Part II: tree of boxes ----------
REF,OUT,TRI=3,8,9; TBOX=(.552,.5536,.48,.89)     # t range, x>=, y<= of the triangle neighbourhood
TEST={4:'x',5:'y',6:'xx',7:'s'}
def slabs():
    """t slabs with y range [ylo,yhi]; the complement in y is region I (t<=.45) or the large-y bound"""
    L=[]
    for t0,t1,dt,yh in [(.25,.30,.01,.95),(.30,.35,.01,1.11),(.35,.40,.01,1.32),(.40,.45,.01,1.65),(.45,.50,.01,2.70),(.50,.55,.01,2.50),(.55,.552,.002,2.25),(.552,.5536,.0016,2.25),(.5536,.56,.0016,2.25),(.56,.60,.01,2.25),(.60,.70,.02,2.10),(.70,.80,.02,1.75),(.80,1.0,.025,1.50)]:
        n=round((t1-t0)/dt); e=[t0+(t1-t0)*i/n for i in range(n)]+[t1]; L+=[(e[i],e[i+1],a,b) for i in range(n) for a,b in ([(.866,yh)] if yh<1.6 else [(.866,1.4),(1.4,yh)] if yh<1.8 else [(.866,1.4),(1.4,1.75),(1.75,yh)])]
    return L
def roots(sl,dx=.05,dy=.04):
    t0,t1,y0,y1=sl; nx=round(.5/dx); ny=int(np.ceil((y1-y0)/dy)); xe=np.arange(nx+1)/(2*nx); ye=y0+(y1-y0)*np.arange(ny+1)/ny
    X,Y=np.meshgrid(np.arange(nx),np.arange(ny),indexing='ij'); X=X.ravel();Y=Y.ravel(); o=np.ones(len(X))
    return np.stack([t0*o,t1*o,xe[X],xe[X+1],ye[Y],ye[Y+1]])
def hull(b):
    """extended box: to x=0 or x=1/2 when close, and down to the arc along rays when close"""
    t0,t1,x0,x1,y0,y1=b; dx,dy=(x1-x0)/2,(y1-y0)/2; d=2*np.maximum(dx,dy)
    L=x0<=2*dx; R=x1>=.5-2*dx; arc=np.hypot(x0,y0)-1<=d; rho=np.where(arc,np.maximum(np.hypot(x1,y1),1)*(1+1e-14),1)
    return np.where(L,0,x0/rho),np.where(R,.5,x1),y0/rho,y1,L|R,arc
def sup_derivs(B,T,X,Y):
    """upper bounds of |quadrature of L_k| over boxes, midpoint-radius arithmetic, all keys. Rounding: every value is widened by 1e-12 of its magnitude"""
    w=wders(dens(B.m,B.n,T,X,Y),IDX); g=1e-12
    def mr(k): lo,hi=w[k]; e=1e-12*(B.Cb@np.maximum(abs(lo),abs(hi)))+B.tail[0 if k=='' else 1+KI[k]]; return B.CD@((lo+hi)/2),B.CD@((hi-lo)/2*(1+g))+e
    m0,r0=mr(''); lo=m0-r0
    if not (lo>0).all(): raise ValueError('lambda')
    hi=1/lo; lo=1/(m0+r0); mi=(lo+hi)/2; ri=(hi-lo)/2+g*mi; M={};R={};S={}
    for k in IDX: m,r=mr(k); M[k]=m*mi; a=np.abs(m); R[k]=a*ri+r*(mi+ri)+g*a*mi; S[k]=np.abs(M[k])+R[k]
    out=[]
    for k in IDX:
        if len(k)==1: m,r=M[k],R[k]
        elif len(k)==2: p,q=k; m=M[k]-M[p]*M[q]; r=R[k]+S[p]*R[q]+R[p]*S[q]+g*(S[k]+S[p]*S[q])
        else:
            a,c,d=k; m=M[k]; r=R[k]+g*S[k]
            for p,q in ((srt(a+c),d),(srt(a+d),c),(srt(c+d),a)): m=m-M[p]*M[q]; r=r+S[p]*R[q]+R[p]*S[q]+g*S[p]*S[q]
            u=M[a]*M[c]; su=S[a]*S[c]; m=m+2*u*M[d]; r=r+2*(su*R[d]+(S[a]*R[c]+R[a]*S[c])*S[d]+g*su*S[d])
        out.append((np.abs(B.WD@m)+B.WD@r)*(1+1e-11)+1e-11*np.abs(m).max(0))
    return np.stack(out)
def refresh(B,b,E):
    X0,X1,Y0,Y1,ed,arc=hull(b); return np.concatenate([sup_derivs(B,(b[0],b[1]),(X0,X1),(Y0,Y1))+E[1],ed[None],arc[None]])
def leaf(B,b,D,E2,which):
    """returns |f(centre)|-errors and the three radius contributions (hull radii, own radii)"""
    E=dict(zip(IDX,E2[0])); t0,t1,x0,x1,y0,y1=b; t,x,y=(t0+t1)/2,(x0+x1)/2,(y0+y1)/2; up=1+1e-12; dt,dx,dy=(t1-t0)/2*up+1e-15,(x1-x0)/2*up+1e-15,(y1-y0)/2*up+1e-15; d=lambda k:D[KI[srt(k)]]
    P=integrals(B,(t,t),(x,x),(y,y),SUBKEYS[which],SUBKEYS[which]); mag=lambda lo,hi:np.maximum(np.maximum(lo,-hi),0)
    if which in 'xy': return mag(*P[which])-E[which],[dt*d(which+'t'),dx*d(which+'x'),dy*d(which+'y')],None
    if which=='xx':
        L=x<.25; ex=np.where(L,x,.5-x)*up+1e-15
        return np.where(D[15]>0,mag(*P['xx'])-E['xx'],-1),[dt*d('xxt'),ex*d('xxx'),dy*d('xxy')],[dt*d('xxt'),dx*d('xxx'),dy*d('xxy')]
    X=(x,x);Y=(y,y); f=add(mul(sq(X),P['xx']),sc(2,mul(mul(X,Y),P['xy'])),mul(sq(Y),P['yy']),mul(X,P['x']),mul(Y,P['y']))
    e=x*x*E['xx']+2*x*y*E['xy']+y*y*E['yy']+x*E['x']+y*E['y']
    rho=np.maximum(np.hypot(x1,y1),1)*(1+1e-14); ex=np.maximum(x-x0/rho,dx)*up+1e-15; ey=np.maximum(y-y0/rho,dy)*up+1e-15
    gt=x1*x1*d('xxt')+2*x1*y1*d('xyt')+y1*y1*d('yyt')+x1*d('xt')+y1*d('yt')
    gx=x1*x1*d('xxx')+2*x1*y1*d('xxy')+y1*y1*d('xyy')+3*x1*d('xx')+3*y1*d('xy')+d('x')
    gy=x1*x1*d('xxy')+2*x1*y1*d('xyy')+y1*y1*d('yyy')+3*x1*d('xy')+3*y1*d('yy')+d('y')
    return np.where(D[16]>0,mag(*f)-e*up,-1),[dt*gt,ex*gx,ey*gy],[dt*gt,dx*gx,dy*gy]
def chunks(n,k): return [np.arange(i,min(i+k,n)) for i in range(0,n,k)]
TOL=lambda ya:(2e-6,1e-1) if ya<1.2 else (8e-6,2e-1) if ya<1.6 else (3e-4,1.)   # targets: centre error of F_x, coarse error of F_xxx
def box_error(B,T,X,Y,depth=0):
    """quadrature errors (2 rules x 15 keys) over one parameter box, subdividing in x and y when the ellipse test fails or is crude"""
    try:
        e=B.quad_error(tuple(np.array([v]) for v in T),tuple(np.array([v]) for v in X),tuple(np.array([v]) for v in Y)); e=np.array([[u[q][0] for q in IDX] for u in e])
        if depth>=2 or (e[0,0]<TOL(B.box[2])[0] and e[1,KI['xxx']]<TOL(B.box[2])[1]): return e
    except ValueError:
        if depth>4: raise
    xm,ym=sum(X)/2,sum(Y)/2; return np.max([box_error(B,T,u,v,depth+1) for u in ((X[0],xm),(xm,X[1])) for v in ((Y[0],ym),(ym,Y[1]))],0)
def root_data(B,sl):
    b=roots(sl); X0,X1,Y0,Y1,_,_=hull(b)
    if Y0.min()<B.box[2] or Y1.max()>B.box[3]: raise ValueError('band')
    return b,np.stack([box_error(B,(b[0,i],b[1,i]),(X0[i],X1[i]),(Y0[i],Y1[i])) for i in range(b.shape[1])],2)
def in_tri(b): return (b[0]>=TBOX[0])&(b[1]<=TBOX[1])&(b[2]>=TBOX[2])&(b[5]<=TBOX[3])
def split(b,c):
    l=b.copy();r=b.copy(); j=np.arange(b.shape[1]); m=(b[2*c,j]+b[2*c+1,j])/2; l[2*c+1,j]=m; r[2*c,j]=m; return l,r
def check_slab(sl,levels,K=32):
    """verify the tree of one slab; returns (ok, number of leaves per test)"""
    y0,y1=sl[2],sl[3]; B=Band(sl[0],sl[1],y0/1.08,y1); b,E=root_data(B,sl); D=np.concatenate([refresh(B,b[:,c],E[:,:,c]) for c in chunks(b.shape[1],K)],1); cnt=np.zeros(10,int)
    for co in levels:
        if len(co)!=b.shape[1]: return False,cnt
        cnt+=np.bincount(co,minlength=10)
        if co.max()>9 or not in_tri(b[:,co==TRI]).all(): return False,cnt
        i=np.where(co==OUT)[0]
        if not (b[3,i]**2+b[5,i]**2<1-1e-14).all(): return False,cnt
        for q,w in TEST.items():
            i=np.where(co==q)[0]
            for c in chunks(len(i),K):
                j=i[c]; f,con,_=leaf(B,b[:,j],D[:,j],E[:,:,j],w)
                if not (f>(con[0]+con[1]+con[2])*(1+1e-12)+1e-12).all(): return False,cnt
        i=np.where(co==REF)[0]; Dn=[refresh(B,b[:,i[c]],E[:,:,i[c]]) for c in chunks(len(i),K)]
        j=np.where(co<3)[0]; l,r=split(b[:,j],co[j])
        b,E,D=np.concatenate([b[:,i],l,r],1),np.concatenate([E[:,:,i],E[:,:,j],E[:,:,j]],2),np.concatenate(Dn+[D[:,j],D[:,j]],1)
    return b.shape[1]==0,cnt
# ---------- large y: rows n=0,+-1 only, Jensen in v ----------
def F_values(ts,x,y,y1=None):
    """rigorous lower and upper bounds of F for all t in the increasing array ts, valid for every y in [y,y1] (one error bound for the t range)"""
    y1=y1 or y; B=Band(ts[0],ts[-1],y,y1,rho=(1.7,1.6)); a=lambda v:np.array([v]); o=np.ones(len(ts)); w=wders(dens(B.m,B.n,(ts,ts),(x*o,x*o),(y*o,y1*o)),[]); l=lmat(B,w,'')
    e=float(np.max(B.quad_error((a(ts[0]),a(ts[-1])),(a(x),a(x)),(a(y),a(y1)),logF=True)[0]['F']))+1e-10; return B.W@np.log(l[0])-1-e,B.W@np.log(l[1])-1+e       # 1e-10 covers log, weights and the product
YT=(np.nextafter(3**.5/2,0),np.nextafter(3**.5/2,1))      # contains sqrt(3)/2
def F_upper(ts,x,y,y1=None,step=5):
    return np.concatenate([F_values(ts[i:i+step],x,y,y1)[1] for i in range(0,len(ts),step)])
def tri_local(n=160):
    """min over pieces of F(triangle neighbourhood)-F(square) for t in TBOX: F falls in t, gradient zero at the triangle"""
    ta,tb,xl,yh=TBOX; a=lambda v:np.array([v]); B=Band(ta,tb,.80,yh,rho=(1.8,1.6)); k=16
    X,Y=[q.ravel() for q in np.meshgrid(np.arange(k),np.arange(k))]; xe=np.linspace(xl,.5,k+1); ye=np.linspace(.866,yh,k+1); o=np.ones(k*k)
    D=np.max([sup_derivs(B,(p*o,q*o),(xe[X],xe[X+1]),(ye[Y],ye[Y+1])).max(1) for p,q in ((ta,(ta+tb)/2),((ta+tb)/2,tb))],0)+box_error(B,(ta,tb),(xl,.5),(.866,yh))[1]
    dx,dy=.5-xl,yh-.866; osc=(dx*dx*D[KI['xx']]+2*dx*dy*D[KI['xy']]+dy*dy*D[KI['yy']])/2*(1+1e-12)
    e=np.linspace(ta,tb,n+1); lo,_=F_values(e,.5,*YT); _,up=F_values(e,0.,1.); return float((lo[1:]-osc-up[:-1]).min())-1e-9,float(osc)
BIGY=[(.45,.50,2.70),(.50,.55,2.50),(.55,.60,2.25),(.60,.70,2.10),(.70,.80,1.75),(.80,.90,1.50),(.90,1.0,1.50)]
def large_y(L=BIGY):
    worst=9
    for t0,t1,Y in L:
        n=round((t1-t0)/.01); ts=np.linspace(t0,t1,n+1); refs=np.minimum(F_upper(ts,0.,1.),F_upper(ts,.5,*YT))      # mirror value at t=a bounds the mirror value on [a,b]
        for i in range(n):
            a,b,ref=ts[i],ts[i+1],refs[i]
            ys=np.concatenate([np.arange(Y,8,.05),[8.,np.inf]]); lo=min(row_bound2(a,b,p,q) for p,q in zip(ys[:-1],ys[1:])); worst=min(worst,lo-ref)
    return worst
MR=400; UR=np.arange(1,MR)/(2.*MR); MB=np.arange(1,30.)
SN=(2*2*np.maximum(np.abs(np.sin(pi*MB[:,None]*UR))-1e-12,0)**2)*(1-1e-12)           # lower bound of 2(1-cos 2 pi m u)
def row_bound2(a,b,ya,yb):
    """lower bound of F for t in [a,b], y in [ya,yb], all x: R at (b,ya), W minimal over the box, directed rounding"""
    c=iexp(-(PIv*b*(Iv(MB)*MB)/ya)).lo; R=Iv((c@SN)*(1-1e-13)); W=Iv(0.)
    if np.isfinite(yb): H=isqrt(Iv(ya)/b); W=iexp(-(PIv*b*yb))*H*(1-2*iexp(-(PIv*(H*H))))
    if not W.lo>=0: raise ValueError('W')
    f=ilog((R+2*W+isqrt(R*R+4*(R*W)))*.5); e=Iv(1.)/(2.*MR); return float((2*(e*isum(f)+e*(ilog(16*iexp(-(PIv*b/ya))*e*e)-2))).lo)

# ---------- Part III: t>=1 (three rotation argument) ----------
A0=3.62
def part3(A0=A0):
    """scalar checks (a) triangle energy, (b) shapes with small s, (c) distortion, (d) the one-variable inequality. returns lower bounds of the margins"""
    T=6+6*iexp(-2*Iv(A0))+6*iexp(-3*Iv(A0))+total([16.*k*iexp(-(A0*Iv(k-1.))) for k in range(5,80)])+1e-12; T=Iv(T.hi); Etri=ilog(T)-3/(T*T)-4/(T*T*T); m=[]
    def low(l,u,x): rho=iexp(-(A0*(.75/Iv(l)+(Iv(x*x)-1)*l)*.5)); return A0*(1-Iv(u))+4/PIv*(rho-rho*rho*rho/9)
    for hi,x in ((.61,.5),(.68,.125)): e=np.linspace(.5,hi,2001); m.append((low(e[:-1],e[1:],x)-Etri).lo.min())
    b=min(m+[(Iv(A0)*.5-Etri).lo,(1-Iv(.68)-4/(PIv*iexp(1.)*A0)).lo,(A0<=(2*PIv/isqrt(3.)).lo)-.5])
    ch=lambda s,d:(Iv(s)+1/Iv(s))*.5+2*Iv(s)/3*(Iv(d)*d); c=max(ch(*p).hi for p in ((.68,.5),(1.,.5),(.61,.375),(1.,.375))); rmax=isqrt((Iv(c)-1)/(Iv(c)+1)).hi
    z0=lambda r:2*A0*Iv(r)/(1-Iv(r)*r); e=np.linspace(.05,.294,4001); z=z0(e[:-1]); x=iexp(1.5*z)
    d=min(((5+2*(x+1/x))/9/iexp(3*Iv(e[1:])*z)-1).lo.min(),(2*Iv(A0)-3*(2+z0(.05)*z0(.05))).lo)
    return float(b),float(.294-rmax),float(d)

# ---------- coverage of the half strip {t>0, y>=sqrt3/2} ----------
def coverage():
    """for 0<t<=1 every (t,y) lies in region I, in a tree slab, or above a large-y threshold. exact comparison of the box ends"""
    S=slabs(); ts=sorted({s[0] for s in S}|{s[1] for s in S}); ok=ts[0]<=.25 and ts[-1]>=1. and STAIR[0]==(.25,.866) and Iv(.866).__mul__(.866).hi<.75
    for a,b in zip(ts[:-1],ts[1:]):
        iv=sorted((s[2],s[3]) for s in S if s[0]<=a and s[1]>=b); top=iv[0][0] if iv else 9; ok&=bool(iv) and top<=.866
        for p,q in iv: ok&=p<=top; top=max(top,q)
        up=[y for t,y in STAIR if b<=t]+[y for p,q,y in BIGY if p<=a and b<=q]; ok&=bool(up) and min(up)<=top
    return bool(ok)

# ---------- tests of the enclosures and negative controls ----------
def test_enclosures(seed=1):
    import mpmath as mp; mp.mp.dps=50; rng=np.random.default_rng(seed); n=0; ok=True; g=lambda t,x,y,m,k:mp.exp(-mp.pi*t*((m+k*x)**2/y+k*k*y))
    cases=[(rng.uniform(.25,1),rng.uniform(0,.5),rng.uniform(.8,2.7),int(rng.integers(-6,7)),int(rng.integers(0,5)),10.**rng.uniform(-9,-2)) for _ in range(40)]
    cases+=[(1.,0.,.8,30,0,1e-3),(1.,.5,2.7,-45,25,1e-3),(.25,0.,2.7,0,1,1e-12),(.25,.5,.8,-1,2,0.),(1.,0.,2.7,1,0,1e-2)]     # extremes: tiny weights (underflow), X=0, zero width
    for t,x,y,m,k,w in cases:
        iv=lambda c:(np.array([c-w]),np.array([c+w])); W=wders(dens(np.array([[float(m)]]),np.array([[float(k)]]),iv(t),iv(x),iv(y)),IDX)
        for f in ((0,0,0),tuple(rng.uniform(-1,1,3)),(1,-1,1)):
            p=[mp.mpf(float(c+w*s)) if abs(s)==1 else mp.mpf(c)+mp.mpf(w)*mp.mpf(s)*mp.mpf('.999999') for c,s in zip((t,x,y),f)]
            for q in ['']+IDX:
                o=(q.count('t'),q.count('x'),q.count('y')); v=mp.diff(lambda a,b,c:g(a,b,c,m,k),tuple(p),o) if q else g(*p,m,k); n+=1
                tol=mp.mpf(10)**-20*(abs(v)+g(*p,m,k)); ok&=bool(W[q][0][0,0]-tol<=v<=W[q][1][0,0]+tol)
    for tau in (.01,.08,.3,.4999,.5,.9,1.6,6.):          # mu, theta sums and their majorants
        T=mp.mpf(tau); mu=4*mp.pi*mp.nsum(lambda j:(-1)**(int(j)-1)*j*j*mp.exp(-2*mp.pi*T*j*j),[1,mp.inf],method='d') if tau>.05 else None
        if mu is not None: ok&=bool(mu_low(np.array(tau),np.array(tau))<=mu*(1+mp.mpf(10)**-12)); n+=1
        if tau>.05:
            for a in range(5): s=mp.nsum(lambda j:j**a*mp.exp(-mp.pi*T*j*j),[1,mp.inf],method='d'); ok&=abs(S_direct(a,np.array([tau]))[0]/s-1)<1e-12; n+=1
    return bool(ok),n
def test_rounding(seed=3):
    """Gauss nodes and weights against 50 digits, and the interval class on random and extreme arguments"""
    import mpmath as mp; mp.mp.dps=50; ok=True; n=0; rng=np.random.default_rng(seed)
    for N in (NC,ND):
        x,w=leggauss(N)
        for a,b in zip(x,w): r=mp.findroot(lambda z:mp.legendre(N,z),mp.mpf(float(a))); d=N*(r*mp.legendre(N,r)-mp.legendre(N-1,r))/(r*r-1); v=2/((1-r*r)*d*d); ok&=bool(abs(r-float(a))<1e-15 and abs(v/float(b)-1)<1e-13); n+=2
    inside=lambda I,v:bool(mp.mpf(float(I.lo))<=v<=mp.mpf(float(I.hi)))
    for x,y in list(zip(rng.uniform(-30,30,60),10.**rng.uniform(-12,12,60)))+[(-800.,1e-300),(0.,1.),(700.,1e300),(-1e-300,5.)]:
        X,Y=mp.mpf(float(x)),mp.mpf(float(y)); a,b=Iv(float(x)),Iv(float(y)); L=[(a+b,X+Y),(a-b,X-Y),(a/b,X/Y),(iexp(a),mp.exp(X)),(ilog(b),mp.log(Y)),(isqrt(b),mp.sqrt(Y))]+([(a*b,X*Y)] if abs(x*y)>1e-300 or x==0 else []); L=[l for l in L if abs(l[1])<1e308]
        ok&=all(inside(*l) for l in L); n+=len(L)
    v=rng.uniform(-1,1,500)*10.**rng.uniform(-8,8,500); ok&=inside(isum(Iv(v)),mp.fsum(mp.mpf(float(t)) for t in v)); return ok,n+1
def test_tables(seed=5,rep=2,tweak=1.):
    """every entry of the ellipse tables against direct complex evaluation at random points of its piece. written from the definitions in proof.md, not from Band.tables"""
    rng=np.random.default_rng(seed); ok=True; cnt=0; wind=0.; slack=lambda v:1e-10*(1+abs(v)); zeta=lambda rho,ph:.5+(rho*np.exp(1j*ph)+np.exp(-1j*ph)/rho)/4
    for ta,tb,ya,yb in ((.25,.26,.80,.95),(.30,.31,.80,1.11),(.54,.55,.80,1.4),(.60,.62,1.3,1.75),(.45,.46,1.62,2.7)):
        B=Band(ta,tb,ya,yb); nb=len(B.m); np_,ns,nr=48,24,20; Zp,Zn,Up,TQ,TC=[a.reshape(nb,2,2*ns,np_) for a in B.r]; sp,sn,su=[a.reshape(nb,4,nr,np_) for a in B.s]
        for _ in range(rep):
            for tri in (0,1):
                A,C=(B.m,B.n) if tri==0 else (B.n,B.m); A=A[:,:,None]; C=C[:,:,None]
                ph=(np.arange(np_)+rng.random((1,2*ns,np_)))*pi/np_; s=-1+(np.arange(2*ns)[None,:,None]+rng.random((1,2*ns,np_)))/ns; z=zeta(B.rho[0]*tweak,ph); G=(A+s*C)/2; v=4*np.sin(pi*z*G)**2; Q=(2*pi*G)**2; o=slice(None),tri
                ok&=bool((Zp[o]-Zn[o]<=v.real+slack(v)).all() and (abs(v)<=Up[o]+slack(v)).all() and (TQ[o]<=2*Q+slack(Q)).all() and (abs(v/z**2-Q)+Q<=TC[o]+slack(TC[o])).all()); cnt+=4*v.size
                for sh in (0,-1):
                    ph=(np.arange(np_)+rng.random((1,nr,np_)))*pi/np_; r=(np.arange(nr)[None,:,None]+rng.random((1,nr,np_)))/nr; z=zeta(B.rho[1]*tweak,ph)+sh; v=4*np.sin(pi*r*(A+C*z)/2)**2/r**2; o=slice(None),2*tri-sh
                    ok&=bool((sp[o]-sn[o]<=v.real+slack(v)).all() and (abs(v)<=su[o]+slack(v)).all()); cnt+=2*v.size
        for _ in range(20):                       # zeros of lambda/zeta^2 inside the r-ellipse, counted by the argument principle
            t,x,y,s=rng.uniform(ta,tb),rng.uniform(0,.5),rng.uniform(max(ya,.866),yb),rng.uniform(-1,1); w=np.exp(-pi*t*((B.m+B.n*x)**2/y+B.n**2*y)); z=zeta(B.rho[0],np.linspace(0,2*pi,4001))
            for A,C in ((B.m,B.n),(B.n,B.m)): f=(w*4*np.sin(pi*z*(A+s*C)/2)**2).sum(0)/z**2; wind=max(wind,abs(np.angle(f[1:]/f[:-1]).sum())); cnt+=1
    return ok and wind<1e-6,cnt
def torus_mean(t,x,y,N=1200):
    """independent float evaluation of F and F_x: midpoint sums on an N x N grid of the full torus, with one Richardson step"""
    def one(N):
        u=(np.arange(N)+.5)/N; m=np.arange(-9,10)[:,None]; l=0.;lx=0.
        for k in range(-7,8):
            w=np.exp(-pi*t*((m+k*x)**2/y+k*k*y)); wx=w*(-2*pi*t*k*(m+k*x)/y); a=np.exp(2j*pi*m*u); r=np.exp(2j*pi*k*u)[:,None]
            l=l+w.sum()-(r*(w*a).sum(0)).real; lx=lx+wx.sum()-(r*(wx*a).sum(0)).real
        return np.array([np.log(l).mean(),(lx/l).mean()])
    a,b=one(N//2),one(N); return (4*b-a)/3
def test_quadrature():
    """rigorous centre values against the torus sums, and F_x>=lead(1-ratio) at points of region I"""
    ok=True; w1=0
    for t,x,y in ((.31,.2,1.),(.5,.5,.8660254037844386),(.62,.37,1.3),(.95,.11,1.45)):
        lo,hi=F_values(np.array([t,t+1e-3]),x,y); r=torus_mean(t,x,y); B=Band(t,t,y,y,rho=(1.7,1.6)); p=np.array([x]),np.array([x]); T=np.array([t]),np.array([t]); Y=np.array([y]),np.array([y])
        e=B.quad_error(T,p,Y)[0]['x'][0]; d=integrals(B,T,p,Y,['x'],['x'])['x']; ok&=lo[0]-2e-5<r[0]<hi[0]+2e-5 and d[0][0]-e-2e-5<r[1]<d[1][0]+e+2e-5; w1=max(w1,hi[0]-lo[0])
    for t,x,y in ((.2,.25,.9),(.25,.4,1.),(.3,.1,1.),(.44,.25,1.7)):
        h=pi*y/t; tau=t*y; S=[S_direct(a,np.array([tau])) for a in range(5)]; T0=1+2*S[0]; q=np.exp(-pi*tau); mu=mu_low(np.array([tau]),np.array([tau]))
        ra=part1_ratio(np.array([h]),T0,T0,S,q,mu)[0]; H=np.sqrt(h/pi); lead=np.sin(2*pi*x)*mu[0]*np.exp(-h/2)/(np.sqrt(2)*H*(T0[0]*(1+2.001*np.exp(-h)))**2)
        fx=torus_mean(t,x,y)[1]; ok&=ra<1 and fx>lead*(1-ra)
    return bool(ok),w1
def controls(Z):
    """wrong inputs, each must be rejected"""
    r=[]; r.append(('Part I with the corner t=0.55, y=0.866',part1([(.55,.866)])[1].max()>=1))
    S=slabs(); i=next(j for j,s in enumerate(S) if abs(s[0]-.9)<1e-9); L=levels(Z,i); k=np.where(L[1]<3)[0][0]; M=[c.copy() for c in L]; M[1][k]=4
    r.append(('tree with one split replaced by a leaf',not check_slab(S[i],M)[0])); M=[c.copy() for c in L[:-1]]; r.append(('tree with its last level removed',not check_slab(S[i],M)[0]))
    B=Band(.5,.5,.8,1.4); b=np.array([[.5],[.5],[0.],[.01],[1.2],[1.21]]); E=np.stack([box_error(B,(.5,.5),(0.,.03),(1.1,1.25))],2); D=refresh(B,b,E)
    f=lambda w:(lambda f,c,_:bool((f>sum(c)).all()))(*leaf(B,b,D,E,w)); r.append(('claim F_x nonzero on a cell touching the mirror line x=0',not f('x')))
    r.append(('Part III with A0=2 in place of 3.62',min(part3(2.))<=0)); r.append(('ellipse tables compared on ellipses 2 percent larger',not test_tables(rep=1,tweak=1.02)[0])); r.append(('large y threshold 1.0 at t=0.8',large_y([(.8,.81,1.0)])<=0)); return r
def levels(Z,i): return np.split(Z['c%d'%i],np.cumsum(Z['n%d'%i])[:-1])
def _job(i): T=time.process_time(); r=check_slab(slabs()[i],levels(_job.Z,i)); return i,r[0],r[1],time.process_time()-T
def main(nproc=1):
    T=time.time(); ok={}; here=os.path.dirname(os.path.abspath(__file__)); say=lambda s:print(s,flush=True); line=lambda n,c,s:say('CLAIM %d: %s  %s'%(n,'PASS' if c else 'FAIL',s))
    e,ne=test_enclosures(); g,ng=test_rounding(); tb,nt=test_tables(); q,wq=test_quadrature(); say('enclosure tests against mpmath (50 digits): %s, %d comparisons'%('ok' if e else 'FAILED',ne)); say('rounding tests (Gauss nodes, interval class) against mpmath: %s, %d comparisons'%('ok' if g else 'FAILED',ng)); say('ellipse tables against direct complex evaluation: %s, %d comparisons'%('ok' if tb else 'FAILED',nt)); say('quadrature tests against torus sums: %s, widest F enclosure %.1e'%('ok' if q else 'FAILED',wq))
    hm,r,ed,rs,rl=part1(); ok[1]=hm>=8 and r.max()<.99 and rs<.99 and rl<.99
    line(1,ok[1],'F_x>0 on region I: harmful/leading <= %.4f, small-tau tail %.4f, large-tau tail %.4f, h>=%.2f'%(r.max(),rs,rl,hm))
    with np.load(os.path.join(here,'certificate.npz')) as z: Z={k:z[k] for k in z.files}
    _job.Z=Z; S=slabs(); n=len(S)
    if nproc>1:
        from multiprocessing import Pool
        with Pool(nproc) as p: R=p.map(_job,range(n),chunksize=1)
    else: R=[_job(i) for i in range(n)]
    c=sum(a[2] for a in R); ok[2]=len(Z)==2*n and all(a[1] for a in R)
    line(2,ok[2],'no interior critical point in %d of %d slabs, leaves: F_x %d, F_y %d, F_xx %d, F_ss %d, outside %d, triangle %d, nodes %d (cpu %.0f s)'%(sum(a[1] for a in R),n,*c[4:10],c.sum(),sum(a[3] for a in R)))
    a,osc=tri_local(); b=large_y(); ok[3]=a>0 and b>0; line(3,ok[3],'value exclusions: near the triangle for t in [0.552,0.5536] margin %.2e, large y margin %.2e'%(a,b))
    p3=part3(); ok[4]=min(p3)>1e-6; line(4,ok[4],'triangle is the unique minimizer for t>=1: margins %.4f %.6f %.4f'%p3)
    cv=coverage(); C=controls(Z)
    for s,g in C: say('negative control rejected: %s  (%s)'%('yes' if g else 'NO',s))
    ok[5]=all(ok.values()) and cv and e and g and tb and q and all(k for _,k in C); line(5,ok[5],'main theorem: claims 1 to 4 hold and their regions cover all t>0 (coverage %s)'%cv)
    say('time %.0f s'%(time.time()-T)); return 0 if all(ok.values()) else 1
if __name__=='__main__': sys.exit(main(int(sys.argv[1]) if len(sys.argv)>1 else 1))
