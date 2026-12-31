import numpy as np
from fractions import Fraction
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
CEN=.7;S2=np.sqrt(2.)
def chebn(n):return np.cos(np.pi*(2*np.arange(n)+1)/(2*n))
def fit2(f,ds,dz):
    """f(sig(m),z(k)) values array [m,k,...] on tensor cheb grid with ds+3, dz+3 nodes -> monomial coefs [ds+1,dz+1,...] (least squares)"""
    s=chebn(ds+3);z=chebn(dz+3);A=np.linalg.pinv(np.polynomial.chebyshev.chebvander(s,ds));B=np.linalg.pinv(np.polynomial.chebyshev.chebvander(z,dz))
    c2m=lambda d:np.array([np.pad(np.polynomial.chebyshev.cheb2poly(np.eye(d+1)[i]),(0,d))[:d+1] for i in range(d+1)]).T
    return np.einsum('am,bk,mk...->ab...',c2m(ds)@A,c2m(dz)@B,f)
class Ring:
    """scalars for F^(1/3) in [ua,ub]. ua=0 means the innermost region 0<F<=ub^3"""
    def __init__(s,ua,ub,dph,dtm,ds=2,dz=3,mid=None,res=((6,12),(12,48)),tol=(1.5e-4,2.0e-4)):
        from pg import mknodes,Orb,rho_level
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
    from Rq import Rq,Rmat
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
