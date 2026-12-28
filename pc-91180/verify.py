# Checker for: inf_p Z(p) = min_t Z(delta_t) for the half-space walk with exponential steps (see proof.md).
# Run: python3 -I verify.py   (numpy only, about 5 minutes on one core). Exit code 0 only if every claim passes.
# Claim 1 is section 5 of proof.md, claim 2 is section 4, claim 3 is section 3, claim 4 is section 6, claim 5 is the theorem, claim 6 the negative controls.
# No stored search result is used. The trial functions are recomputed here and only their residuals and norms enter the bounds.
# ---------- interval arithmetic (vectorised, outward rounding) ----------
import numpy as np, sys, time
INF=np.inf
def dn(x): return np.nextafter(x,-INF)
def up(x): return np.nextafter(x,INF)
class I:
    __slots__=('a','b')
    __array_priority__=1000
    def __init__(s,a,b=None): s.a=np.asarray(a,float); s.b=s.a if b is None else np.asarray(b,float)
    @staticmethod
    def of(x): return x if isinstance(x,I) else I(float(x)) if np.isscalar(x) else I(x)
    def __neg__(s): return I(-s.b,-s.a)
    def __add__(s,o): o=I.of(o); return I(dn(s.a+o.a),up(s.b+o.b))
    __radd__=__add__
    def __sub__(s,o): o=I.of(o); return I(dn(s.a-o.b),up(s.b-o.a))
    def __rsub__(s,o): return I.of(o)-s
    def __mul__(s,o):
        o=I.of(o); p=(s.a*o.a,s.a*o.b,s.b*o.a,s.b*o.b)
        return I(dn(np.minimum(np.minimum(p[0],p[1]),np.minimum(p[2],p[3]))),up(np.maximum(np.maximum(p[0],p[1]),np.maximum(p[2],p[3]))))
    __rmul__=__mul__
    def inv(s):
        assert np.all((s.a>0)|(s.b<0)); return I(dn(1/s.b),up(1/s.a))
    def __truediv__(s,o): return s*I.of(o).inv()
    def __rtruediv__(s,o): return I.of(o)*s.inv()
    def sq(s):
        m=np.maximum(np.abs(s.a),np.abs(s.b)); l=np.where((s.a<=0)&(s.b>=0),0,np.minimum(np.abs(s.a),np.abs(s.b))); return I(np.maximum(dn(l*l),0),up(m*m))
    def sqrt(s): return I(np.maximum(dn(np.sqrt(np.maximum(s.a,0))),0),up(np.sqrt(np.maximum(s.b,0))))
    def ipow(s,n):
        r=I(np.ones_like(s.a)); 
        for _ in range(n): r=r*s
        return r
    def powneg(s,c): # s^(-c), s>=1, real c>0 ; library pow error < 4 ulp allowed
        return I(np.maximum(np.power(s.b,-c)*(1-1e-15),0),np.power(s.a,-c)*(1+1e-15))
    def clip0(s): return I(np.maximum(s.a,0),np.maximum(s.b,0))
FACT=[1.,1.,2.,6.,24.,120.,720.,5040.,40320.]
# functions of (x,v) are lists of terms (k,[p0,p1,..]) meaning (p0+p1 x+..) exp(-k x)
def hdot(f,g):
    s=None
    for k,p in f:
        for l,q in g:
            r=(k+l).inv(); pw=[r]
            for _ in range(len(p)+len(q)-2): pw.append(pw[-1]*r)
            for i,a in enumerate(p):
                if a is None: continue
                for j,b in enumerate(q):
                    if b is None: continue
                    t=a*b*FACT[i+j]*pw[i+j]; s=t if s is None else s+t
    return s
hn=lambda f: hdot(f,f).clip0()
def sc(c,f): return [(k,[None if z is None else z*c for z in p]) for k,p in f]
VA,VB=4.,40.
P_LOC=[0.15,0.24,1.3,0.77,0.65,-0.2,1.2]
def prod(a,b): return a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2.*a[1]*b[1]+a[0]*b[2]
def cut(v):
    s=(v-VA)/36.; D=I(36.); s=I(np.clip(s.a,0,1),np.clip(s.b,0,1)); ins=(v.b>VA)&(v.a<VB)
    c=1.-3.*s.sq()+2.*s.sq()*s; c1=(s.sq()-s)*(6./D); c2=(12.*s-6.)/D.sq()
    # the cell edges contain VA and VB, so no cell straddles them
    z=np.zeros_like(v.a); return c,I(np.where(ins,c1.a,z),np.where(ins,c1.b,z)),I(np.where(ins,c2.a,z),np.where(ins,c2.b,z))
def mm(v,a):
    aa=I(a)*a; r=(v.sq()+aa).sqrt(); d=prod((aa/(r+v),v/r-1.,aa/(r*r*r)),cut(v)); return v+d[0],1.+d[1],d[2]
def expf(A,m):
    k=1./m[0]; k1=-m[1]*k*k; k2=2.*m[1].sq()*k*k*k-m[2]*k*k
    return [(k,[A[0]])],[(k,[A[1],-A[0]*k1])],[(k,[A[2],-2.*A[1]*k1-A[0]*k2,A[0]*k1.sq()])]
def const(v,c): return I(np.full_like(v.a,c))
def ep(v): o=const(v,1.); z=const(v,0.); return expf((o,z,z),mm(v,P_LOC[0]))
def en(v):       # e at argument -v, derivatives with respect to the argument
    b,c=P_LOC[1:3]; ib=1./(I(b)*b); u=1.+v.sq()*ib; A=u.powneg(c); q=A/u; A1=-2.*c*v*ib*q; A2=-2.*c*ib*q+4.*c*(I(c)+1.)*v.sq()*ib*ib*q/u
    A=prod((A,A1,A2),cut(v)); o=const(v,P_LOC[0]); z=const(v,0.); return expf((A[0],-A[1],A[2]),(o,z,z))
def ph(v):
    a2,b2,c2,d=P_LOC[3:7]; r=(v.sq()+I(b2)*b2).sqrt(); bb=I(b2)*b2; id2=1./(I(d)*d); r3=r*r*r
    A=(v/r,bb/r3,-3.*bb*v/(r3*r*r)); u=1.+v.sq()*id2; Q=(1.+c2/u,-2.*c2*v*id2/u.sq(),-2.*c2*id2/u.sq()+8.*c2*v.sq()*id2*id2/(u*u*u))
    B=prod(A,Q); D=prod((1.-B[0],-B[1],-B[2]),cut(v)); return expf((.5*(1.-D[0]),-.5*D[1],-.5*D[2]),mm(v,a2))
def scal(v,f1,f2,sg):    # (1+v d_v+x d_x) applied to the derivative f1 with second derivative f2
    (k,p),(_,p2)=f1[0],f2[0]; n=4; p=list(p)+[None]*(n-len(p)); p2=list(p2)+[None]*(n-len(p2)); out=[]
    for i in range(n):
        t=None
        if p[i] is not None: t=p[i]*(1.+i)
        if i>0 and p[i-1] is not None: w=-k*p[i-1]; t=w if t is None else t+w
        if p2[i] is not None: w=p2[i]*v*sg; t=w if t is None else t+w
        out.append(t)
    return [(k,out)]
def cells(n1=40000,v0=.02):
    r=np.r_[0,np.linspace(0,v0,400)[1:],np.geomspace(v0,VA,n1)[1:],np.geomspace(VA,VB,n1//2)[1:]]; r[-1]=VB; return I(r[:-1],r[1:]),I(dn(r[1:]-r[:-1]),up(r[1:]-r[:-1]))
def tot(x,h): y=x*h; n=len(y.b); return float(np.sum(y.a)*(1-n*2.3e-16)-1e-300) if np.all(y.a>=0) else float(np.sum(y.a)-n*2.3e-16*np.sum(np.abs(y.a))), float(np.sum(y.b)+n*2.3e-16*np.sum(np.abs(y.b)))
def Cconst():
    s=0.
    for lo,hi,n in ((0.,.02,1500),(.02,.3,20000),(.3,1,30000),(1,4,60000),(4,15,60000),(15,40,40000)):
        r=np.linspace(lo,hi,n) if lo==0 else np.geomspace(lo,hi,n); r[0],r[-1]=lo,hi; v,h=I(r[:-1],r[1:]),I(dn(r[1:]-r[:-1]),up(r[1:]-r[:-1])); e,m,f=ep(v),en(v),ph(v)
        pp=[sc(.5,e[i])+sc(.5*(-1)**i,m[i])+sc(-1.,f[i]) for i in range(3)]; pm=[sc(.5*(-1)**i,e[i])+sc(.5,m[i])+sc((-1.)**i,f[i]) for i in range(3)]
        sg=lambda q,z:[scal(v,[a],[b],z)[0] for a,b in zip(q[1],q[2])]
        s+=.5*tot(hn(sg(pp,1.)).sqrt()+hn(sg(pm,-1.)).sqrt(),h)[1]
    return s
def eps_terms(v):  # only for v>0 cells
    k=1./v; return [(k,[const(v,1.)])]
def local_constants():
    v,h=cells(); e,n,f=ep(v),en(v),ph(v)
    vv=I(np.maximum(v.a,1e-300),v.b)
    # first cell [0,r]: 1/v unbounded; eps there is handled by |eps|_H^2=v/2
    vp=I(v.a[1:],v.b[1:]); sl=lambda t:[(I(k.a[1:],k.b[1:]),[None if z is None else I(z.a[1:],z.b[1:]) for z in p]) for k,p in t]; h1=I(h.a[1:],h.b[1:]); r0=v.b[0]
    ke,kn=e[0][0][0],n[0][0][0]; one=const(v,1.)
    wp=[(ke,[(1.-v*ke)])]; wn=[(kn,[(1.+v*kn)*n[0][0][1][0]])]
    r=(v.sq()+I(P_LOC[0])*P_LOC[0]).sqrt(); dev=(I(P_LOC[0])*P_LOC[0]/(r+v)*cut(v)[0]).clip0(); dp=dev.sq()/(2.*(2.*v+dev)); dpos=I(dp.a[1:],dp.b[1:])   # |delta(v)|^2=(m-v)^2/(2(m+v))
    q2=.5*tot(hdot(wp,n[0])+hdot(wn,e[0]),h)[1]-.5*tot(hdot(sl(wn),eps_terms(vp)),h1)[0]
    g=.5*tot(hn(sc(.5,e[1])+sc(.5,n[1])+sc(-1.,f[1])),h)[1]
    wo=sc(.5,wp)+sc(-.5,wn); w2=tot(hn(wo),h)[1]; Ft=sc(-.5,f[2])
    ce=eps2norm(); tl=ce/(32*VB**2)
    t=tot(hn(wo+Ft),h)[1]+tl; h4=tot(hn(Ft),h)[1]+tl
    pp=[sc(.5,e[i])+sc(.5*(-1)**i,n[i])+sc(-1.,f[i]) for i in range(3)]; pm=[sc(.5*(-1)**i,e[i])+sc(.5,n[i])+sc((-1.)**i,f[i]) for i in range(3)]
    c1=np.sqrt(.5*tot(hn(pp[2])+hn(pm[2]),h)[1]+ce/(4*VB**2)); cc_=lambda p:max(float(np.max((np.sqrt(hn(sc(v.sq(),p[2])+sc(2.*v,p[1])).b)[1:]/np.sqrt(v.a[1:])))),1.001*sqrt(r0)*(r0*sqrt(hn(p[2]).b[0])+2*sqrt(hn(p[1]).b[0])))   # first cell [0,r0] separately
    cqp=.5*np.hypot(cc_(pp),max(cc_(pm),1.0001*eps1c()))
    C=Cconst()
    L1F=tot(hn(Ft).sqrt(),h)[1]+.25*np.sqrt(ce)*2/np.sqrt(VB)
    L1w=tot(hn(wo).sqrt(),h)[1]; dn2=hn(n[0])
    L1d=.5*(tot(dpos.sqrt(),h1)[1]+tot(dn2.sqrt(),h)[1]+r0); d2=.5*(tot(dpos,h1)[1]+tot(dn2,h)[1]+r0)
    gpsi=.5*tot(hn(pp[1])+hn(pm[1]),h)[1]     # 1/2 int_{|v|<VB} |psi'|^2
    phi2=tot(hn(f[0]),h)[1]                    # int_0^VB |phi|^2
    supF=np.max(np.sqrt(hn(f[2]).b)); supf1=np.max(np.sqrt(hn(f[1]).b))
    fo2=tot(hn(sc(.5,e[0])+sc(-.5,n[0])+sc(-1.,f[0])),h)[1]
    # constants for the curvature correction mu^2 phi''+2 mu phi'
    cq=cc_(f)
    return dict(q2=q2,g=g,w2=w2,t=t,h4=h4,c1=c1,C=C,L1F=L1F,L1w=L1w,L1d=L1d,d2=d2,gpsi=gpsi,fo2=fo2,cq=max(cq,.50005*eps1c()),ce=ce,cqp=cqp)
def eps1c():   # |v^2 eps''+2v eps'|_H/sqrt(v)=|(x/v)^2 e^(-x/v)|_H/sqrt(v)=(24/32)^(1/2)
    return sqrt(.75)
def eps2norm():   # eps''(v) at v=1 : eps'=x/v^2 e, eps''=(-2x/v^3+x^2/v^4) e ; |.|^2=int(4x^2-4x^3+x^4)e^{-2x}
    return 4*2/8-4*6/16+24/32   # =0.25 exact
# ---------- lower bound of G(y)=(g(y)+g(-y))/4 , g(y)=1/2 int <e'(v),e'(y-v)>_H dv ----------
def cut3(v): ins=(v.b>VA)&(v.a<VB); z=np.where(ins,12/36.**3,0.); return I(z*(1-1e-15),z*(1+1e-15))
def e3norm2():
    # upper bounds of int |e''|^2, int |e'''|^2 over the line without the points 0, VA, +-VB (one-sided), and of the jumps of e''
    v,h=cells(12000); a=P_LOC[0]; aa=I(a)*a
    r=(v.sq()+aa).sqrt(); r3=r*r*r; dj=(aa/(r+v),v/r-1.,aa/r3,-3.*aa*v/(r3*r*r)); c0,c1,c2=cut(v); c3=cut3(v)
    p3=lambda x,y: x[3]*y[0]+3.*x[2]*y[1]+3.*x[1]*y[2]+x[0]*y[3]
    m0,m1,m2=mm(v,a); m3=p3(dj,(c0,c1,c2,c3)); k=1./m0; k1=-m1*k*k; k2=2.*m1.sq()*k*k*k-m2*k*k
    k3=-m3*k*k+6.*m1*m2*k*k*k-6.*m1*m1*m1*k.sq().sq()
    f3=[(k,[None,-k3,3.*k1*k2,-k1*k1*k1])]; f1,f2=ep(v)[1:]
    b,c=P_LOC[1:3]; ib=1./(I(b)*b); u=1.+v.sq()*ib; A=u.powneg(c); q=A/u; A1=-2.*c*v*ib*q; A2=-2.*c*ib*q+4.*c*(I(c)+1.)*v.sq()*ib*ib*q/u
    A3=I(12.)*c*(I(c)+1.)*v*ib*ib*q/u-8.*c*(I(c)+1.)*(I(c)+2.)*v*v.sq()*ib*ib*ib*q/u.sq()
    D3=p3((A,A1,A2,A3),(c0,c1,c2,c3)); ka=1./const(v,a); n3=[(ka,[D3])]; n1,n2=en(v)[1:]
    N1=tot(hn(f1),h)[1]+tot(hn(n1),h)[1]; N2=tot(hn(f2),h)[1]+tot(hn(n2),h)[1]; N3=tot(hn(f3),h)[1]+tot(hn(n3),h)[1]
    s1=max(np.sqrt(hn(f1).b.max()),np.sqrt(hn(n1).b.max())); 
    # jumps of e'': at 0 : both one-sided values bounded; at VA,VB: jump of cut'' times dev
    j0=np.sqrt(hn(f2).b[0])+np.sqrt(hn(n2).b[0]); jj=0.
    for i in (np.flatnonzero(v.b==VA)[0],len(v.a)-1):
        dv=dj[0].b[i]; jj+=6/36.**2*(dv*np.sqrt(2/(2*k.a[i])**3)*k.b[i]**2+A.b[i]*np.sqrt(a/2))*1.001
    return N1,N2,N3,s1,j0+jj
def e1val(u):  # float values of e'(u): (k,p0,p1)
    a,b,c=P_LOC[:3]; v=np.abs(u); s=np.clip((v-VA)/36,0,1); ct=1-3*s*s+2*s**3; c1=6*(s*s-s)/36
    r=np.sqrt(v*v+a*a); d=a*a/(r+v); m=v+d*ct; m1=1+(v/r-1)*ct+d*c1; w=1+(v/b)**2; A=w**-c; A1=(-2*c*v/b**2*A/w)*ct+A*c1
    pos=u>0; return np.where(pos,1/m,1/a),np.where(pos,0,-A1),np.where(pos,m1/m**2,0)
def gmin(ymax=6.,dy=.005,h=.0025,R=4.):
    N1,N2,N3,s1,J=e3norm2(); tv=2*np.sqrt(N1*N3)+2*N2+2*J*s1; er=.5*h*h/8*tv; ey=dy*dy/8*.5*N2
    ys=np.arange(0,ymax+dy/2,dy); G=[]
    for y in ys:
        s=0
        for z in (y,-y):
            n=int(round((z+2*R)/h)); 
            if n<=0: continue
            v=-R+h*(np.arange(n)+.5); k,p,q=e1val(v); l,r,t=e1val(z-v); w=1/(k+l); s+=.5*h*np.sum(p*r*w+(p*t+q*r)*w*w+2*q*t*w**3)
        G.append(s/4)
    G=np.array(G); lo=G.min()*(1-1e-10)-(2*er+2*ey)/4
    th=np.linspace(0,1,4001); eps=P_LOC[0]/ymax; f=lambda t0,t1: np.minimum(t0*(1-t0),t1*(1-t1))/(np.sqrt(t1**2+eps**2)+np.sqrt((1-t0)**2+eps**2))**3
    far=np.sum(f(th[:-1],th[1:]))/4000*(1-1e-10)/4
    return min(lo,far),dict(N1=N1,N2=N2,N3=N3,s1=s1,J=J,tv=tv,near=G.min(),lo=lo,far=far)
# ---------- the numerical half-space solution and the a posteriori (linear) estimates ----------
from math import gamma,lgamma,log,exp,pi,sqrt
TC=-0.3823895894; UU=1.2e-16; T0=time.time()
def tick(s): print('  [%.1fs] %s'%(time.time()-T0,s),flush=True)
def leg(nmax,t):
    t=np.atleast_1d(np.asarray(t,float)); P=np.empty((nmax+1,len(t))); P[0]=1; P[1]=t
    for l in range(1,nmax): P[l+1]=((2*l+1)*t*P[l]-l*P[l-1])/(l+1)
    return P
LD=np.longdouble; UL=2.0**-64
assert np.finfo(LD).eps<1.1e-19, 'extended precision (80 bit) is required'
def rec(l,s,u=None):   # bound of the rounding error of the three term recurrence for P_l, s=1-t^2 (proof.md, Lemma 8)
    return 11.1*(l+1)*(UU if u is None else u)*np.minimum(l+1,1/np.sqrt(np.maximum(s,1e-300)))
def legl(nmax,t):      # values of P_l computed in extended precision, returned in double precision
    t=np.atleast_1d(np.asarray(t,LD)); P=np.empty((nmax+1,len(t))); a,b=np.ones_like(t),t; P[0]=1; P[1]=t.astype(float)
    for l in range(1,nmax): a,b=b,((2*l+1)*t*b-l*a)/LD(l+1); P[l+1]=b.astype(float)
    return P
_GL={}; _DL={}
def gaussx(n):         # Gauss-Legendre rule on (-1,1): Newton iteration in extended precision, with bounds of the relative weight errors (proof.md, Lemma 10)
    if n not in _GL:
        x=-np.cos(np.pi*(4*np.arange(1,n+1)-1)/(4*n+2)).astype(LD)
        for k in range(7):
            a,b=np.ones_like(x),x.copy()
            for l in range(1,n): a,b=b,((2*l+1)*x*b-l*a)/LD(l+1)
            v=1-x*x; dp=n*(a-x*b)/v; dx=b/dp
            if k<6: x=x-dx
        v_=v.astype(float); ad=np.abs(dp).astype(float); e=rec(n,v_,UL)+np.abs(b).astype(float); dl=1.01*e/ad+4*UL; eta=4.1*n*rec(n,v_,UL)/v_/ad+4.1*dl/v_+40*UL
        assert np.all(np.diff(x)>0) and dl.max()<1e-16 and eta.max()<1e-5; _GL[n]=(x,2/(v*dp*dp),eta); _DL[n]=float(dl.max())
    return _GL[n]
def gaussl(n): return gaussx(n)[:2]
def leggauss(n): x,w,_=gaussx(n); return x.astype(float),w.astype(float)
def surf(c,bE,K):      # S=int_0^1 x (x-sum_l c_l phi_l)^2 dx with an error bound. bE: bounds of the coefficient errors. The nodes are rounded Gauss nodes
    n=len(c); L=np.arange(n); sq=np.sqrt(2*L+1); x,w,eta=gaussx(K+6); x=((x+1)/2).astype(float); w=(w/2).astype(float); P=leg(n-1,x); a=np.abs(c)*sq; f=x-(c*sq)@P; aP=np.abs(P)
    de=(bE*sq)@aP+(n+8)*UU*(a@aP)+12.1*UU*np.minimum(np.sum(a*(L+1.)**2),np.sum(a*(L+1.))/np.sqrt((1-x)*(1+x)))+2*UU; S=w@(x*f*f)
    return S,w@(x*(2*np.abs(f)*de+de*de))+(w*(eta+3*UU))@(x*f*f)+n*UU*S
gam=lambda l: l/np.sqrt(4.0*l*l-1)
def modes(N,t):
    K=N//2; le=np.arange(0,N+1,2); lo=np.arange(1,N+2,2); g=np.r_[0,gam(np.arange(1,N+3.))]; sq=np.sqrt(2*np.arange(N+2.)+1)
    Pl=legl(N+1,t)[:,0]; r=1-Pl; i=np.arange(K+1); C=np.zeros((K+1,K+1)); C[i,i]=g[lo]; C[i[:-1],i[1:]]=g[lo[:-1]+1]
    G=(C.T/r[lo])@C; G00=G[0,0]; gg=G[0,1:]; Gs=G[1:,1:]-np.outer(gg,gg)/G00; sR=np.sqrt(r[le[1:]])
    lm,U=np.linalg.eigh(Gs/np.outer(sR,sR)); k=1/np.sqrt(lm)
    V=np.zeros((K+1,K+1)); V[1:,1:]=U/sR[:,None]*k; V[0,1:]=-(gg@V[1:,1:])/G00; V[0,0]=1/np.sqrt(G00); Vo=(C@(V[:,1:]*k))/r[lo][:,None]
    x,w=leggauss(N+4); x=(x+1)/2; w=w/2; Pe=leg(N,x)[le]*sq[le][:,None]; W=w*x; B=Pe.T@V; H=(B.T*W)@B; H[i[1:],i[1:]]+=k
    bc=lambda f,u,v: np.linalg.solve(H,(B.T*W)@(f-Pe.T@u)-V.T@(C.T@v))
    return dict(N=N,K=K,le=le,lo=lo,g=g,sq=sq,Pl=Pl,r=r,C=C,V=V,Vo=Vo,k=k,bc=bc,x=x,w=w,Pe=Pe)
def plain(N,t):   # approximate solution without subtraction (used for k-hat and for Part III)
    M=modes(N,t); K=M['K']; al=M['bc'](M['x'],np.zeros(K+1),np.zeros(K+1)); c=np.zeros((N+2,K)); c[M['le']]=M['V'][:,1:]*al[1:]; c[M['lo']]=M['Vo']*al[1:]
    return dict(N=N,c=c,ex=M['k'],const=M['V'][0,0]*al[0],M=M)
def epsq(N,ppw=.85,nq=40):     # quadrature nodes for eps: mu=sin(alpha), composite Gauss, dyadic panels near 0. Returns extended precision nodes and weights
    hm=nq/(ppw*2/np.pi*N); a0=np.pi/2; top=2.0**-6; aq,wa,pan=[],[],[]
    x1,w1=gaussl(24); lv=2.0**-np.arange(54,5,-1); ed=np.r_[0,lv]
    def add(p,q,x,w,n): p_,q_=LD(p),LD(q); aq.append((p_+q_)/2+(q_-p_)/2*x); wa.append((q_-p_)/2*w); pan.append((p,q,n))
    for a,b in zip(ed[:-1],ed[1:]):
        n=max(1,int(np.ceil((b-a)/(.3*hm)))); e=[a+(b-a)*j/n for j in range(n)]+[b]
        for p,q in zip(e[:-1],e[1:]): add(p,q,x1,w1,24)
    x1,w1=gaussl(nq); n=int(np.ceil((a0-top)/hm)); e=[top+(a0-top)*j/n for j in range(n)]+[a0]
    for p,q in zip(e[:-1],e[1:]): add(p,q,x1,w1,nq)
    aq,wa=np.concatenate(aq),np.concatenate(wa); return np.sin(aq),wa*np.cos(aq),lv[0],pan
def epserr(N,mq,wq,h0,pan):    # proof.md, Lemma 9: |eps_l-eps^q_l|<=sqrt(2l+1)(V+(l+1)V1), |(eps_l-eps^q_l)'|<=sqrt(2l+1)(D+(l+1)D1), l<=N+1
    V=(2/3)*h0**1.5; D=sqrt(2*h0)                                  # first panel (0,h0): integral plus Gauss sum
    for p,q,n in pan[1:]:
        best=[INF,INF]; m,h=(p+q)/2,(q-p)/2
        for rho in (2.5,3.,3.5,4.,4.5,5.,5.5):
            A,B=h*(rho+1/rho)/2,h*(rho-1/rho)/2; lo=m-A; hi=min(m+A,np.pi-(m+A))   # ellipse in |Re z-m|<=A, |Im z|<=B
            if lo<=0: continue
            re=min(np.sin(lo),np.sin(hi)) if m+A>np.pi/2 else np.sin(lo); mod=np.sin(min(m+A,np.pi/2))*np.cosh(B)+np.sinh(B); c=8*h*rho**(-2.*n)/(1-1/rho)*np.exp((N+1)*B)*np.cosh(B)*1.001
            best=[min(best[0],c*mod/sqrt(2*re)),min(best[1],c/sqrt(2*re))]
        V+=.5*best[0]; D+=.5*best[1]
    mu=mq.astype(float); w=wq.astype(float); sn=1/np.sqrt((1-mq)*(1+mq)).astype(float)     # rounding of P_l at the nodes: Lemma 8 and 4 UL |P_l'| for the nodes
    e=11.1*UL*np.minimum(N+2,sn)+4*UL*sn+max((q-p)/2*_DL[n] for p,q,n in pan)+4*UL; et=np.concatenate([gaussx(n)[2] for p,q,n in pan])+8*UL; V+=.5*np.sum(w*et*np.sqrt(mu/2)); D+=.5*np.sum(w*et/np.sqrt(2*mu)); return V,.5*np.sum(w*e*np.sqrt(mu/2)),D,.5*np.sum(w*e/np.sqrt(2*mu))
def solve(N):
    M=modes(N,TC); K=M['K']; le,lo,V,C,r,k,Pl=[M[z] for z in('le','lo','V','C','r','k','Pl')]; mq,wq,h0,pan=epsq(N); ql=epserr(N,mq,wq,h0,pan); kap=(1/mq).astype(float); nQ=len(mq)
    eps=legl(N+1,mq)*M['sq'][:,None]*wq.astype(float)/2; kk=np.r_[0,k]; S=-Pl[:,None]*eps; rhs=S[le]+(C.T@(S[lo]/r[lo][:,None]))*kap
    Xe=V@((V.T@rhs)/(kk[:,None]**2-kap**2)); Xo=(S[lo]+(C@Xe)*kap)/r[lo][:,None]; x=M['x']
    ah=M['bc'](x,np.zeros(K+1),np.zeros(K+1)); ae=M['bc'](np.ones(len(x)),Xe.sum(1),Xo.sum(1))
    def co(al,p):
        c=np.zeros((N+2,K+nQ)); c[le,:K]=V[:,1:]*al[1:]; c[lo,:K]=M['Vo']*al[1:]
        if p: c[le,K:]=Xe; c[lo,K:]=Xo
        return c
    ch,ce=co(ah,0),co(ae,1); ex=np.r_[k,kap]; e0=np.zeros_like(ch); e0[:,K:]=eps
    L=np.arange(N+2.); c3=heat(N); p0=leg(N+1,0.)[:,0]*M['sq']; a=ch.sum(1); b=ce.sum(1); a[0]+=V[0,0]*ah[0]; b[0]+=V[0,0]*ae[0]
    q=float((c3*Pl*a)@p0/(1.5-(c3*Pl*b)@p0)); return M,ch+q*ce,ex,e0,q,V[0,0]*(ah[0]+q*ae[0]),ql
TH=lambda N:(5.5/N)**2
def heat(N): L=np.arange(N+2.); c=1-(1-np.exp(-TH(N)*L*(L+1)))**3; c[N+1]=0; return c
def quint(N): L=np.arange(N+2.); s=np.clip((L-.6*N)/(.35*N),0,1); c=1-(10*s**3-15*s**4+6*s**5); c[N+1]=0; return c
class Hn:       # H norms of exponential sums sum_k a_k exp(-x k): trapezoidal rule in y=log x with step hy
    # |1/s - rule| <= (1/s)(2 sum_n |Gamma(1+2 pi i n/hy)| + tails) and |Gamma(1+iy)|^2 = pi y/sinh(pi y)
    def __init__(s,ex,hy=.15):
        kM,km=2*ex.max(),2*ex.min(); lo,hi=-(log(kM)+62),log(70/km); n=int((hi-lo)/hy)+2; y=lo+hy*np.arange(n); s.ex=ex; s.n=len(ex)
        s.E=np.exp(-ex[:,None]*np.exp(y)[None,:])*np.exp(y/2)[None,:]*sqrt(hy); s.eta=1e-26; s.y0=(lo,hy); s.Y=hi-lo+max(abs(lo),abs(hi)); assert 1.21*s.Y+40<=400; s.u=(s.n+400)*UU   # node errors <=Y*u, Lemma 11: the stored exponentials change the norm by at most (1.21Y+40)u
    def smp(s,a): return a@s.E
    def nm(s,a,T=None,cu=0.):   # upper bound of the norm of each row, T: majorant of the terms, cu: relative coefficient error
        A=np.abs(a) if T is None else T; v=np.sqrt(np.sum((a@s.E)**2,1))*(1+1e-13); t=np.sqrt(np.sum((A@s.E)**2,1)); return v+t*(s.u+cu*UU)+t*sqrt(s.eta)
    def lo(s,a,T,cu=0.):         # lower bound of the norm of each row
        v=np.sqrt(np.sum((a@s.E)**2,1))*(1-1e-13); t=np.sqrt(np.sum((T@s.E)**2,1)); return np.maximum(v-t*(s.u+cu*UU)-t*sqrt(s.eta),0)
    def ip(s,a,b):
        fa,fb=a@s.E,b@s.E; ta,tb=[np.sqrt(np.sum((np.abs(z)@s.E)**2,1)) for z in(a,b)]; na,nb=[np.sqrt(np.sum(z*z,1)) for z in(fa,fb)]
        return np.sum(fa*fb,1),(s.u*(na*tb+nb*ta)+s.eta*ta*tb+1e-13*na*nb)*1.01
def raw(N,Nk=400):
    M,c,ex,e0,q,const,ql=solve(N); tick('P_N system solved, %d exponents'%len(ex)); Pl,g,sq=M['Pl'],M['g'],M['sq']; L=np.arange(N+2.); G=Hn(ex); ae=np.abs(e0); ac=np.abs(c)
    dE=sq*(ql[0]+(L+1)*ql[1]); d1=sq*(ql[2]+(L+1)*ql[3])      # |eps_l-eps^q_l| and |eps_l'-eps^q_l'|
    o=dict(N=N,q=q,const=const,Pl=Pl,dE=dE,dE1=d1); C=lambda z:z[:,None]; CU=44.
    o['rr'],o['rrE']=G.ip(c,c); o['re'],o['reE']=G.ip(c,e0); o['rn']=G.nm(c); o['reE']=o['reE']+o['rn']*dE
    def Dx(A): R=np.zeros_like(A); R[:-1]+=g[1:N+2][:,None]*A[1:]; R[1:]+=g[1:N+2][:,None]*A[:-1]; return R
    hx=(C(quint(N))*c-q*e0)*ex; o['xx'],o['xxE']=G.ip(hx,hx); w1,w2=G.ip(hx[:-2],hx[2:]); o['xc'],o['xcE']=np.r_[0,w1,0],np.r_[0,w2,0]   # <h'_{l-1},h'_{l+1}>
    o['tq']=q*(np.abs(e0.sum(1))+1.2e-12*ae.sum(1)); o['tq'][1::2]=0; o['tq'][0]=2/sqrt(5)*o['tq'][2]     # trace of q eps^q_l, even l>=2 (the exact value for eps is 0)
    P3=np.maximum(np.abs(Pl),.3); rP=rec(L,1-TC*TC,UL)+UU      # error of the stored P_l(tc), it multiplies h-hat_l itself
    for nm,ch in (('q',quint(N)),('h',heat(N))):
        cc=C(ch)*c; hh=cc-q*e0; T0=np.abs(cc)+q*ae; o['h0'+nm]=G.nm(hh,T0,8)+q*dE; o['h1'+nm]=G.nm(hh*ex,T0*ex,8)+q*d1
        mdx=Dx(-cc*ex); R=mdx+C(1-Pl)*cc+C(q*Pl)*e0; aD=Dx(np.abs(cc)*ex); T=aD+C(1-Pl)*np.abs(cc)+C(q*P3)*ae
        kk=np.zeros(N+2); kk[2]=g[2]*G.nm(hh[1:2]*ex,T0[1:2]*ex,8)[0]          # setting h-hat_1=0 changes row 2 only
        f=lambda A,p,x=0.:(G.nm(A*ex**p,T*ex**p,CU)+x)**2; o['R0'+nm]=f(R,0,q*np.abs(Pl)*dE+kk+rP*o['h0'+nm]); o['R1'+nm]=f(R,1,q*np.abs(Pl)*d1+rP*o['h1'+nm])
        if nm=='h': o['R1h'][2]=(sqrt(o['R1h'][2])+g[2]*G.nm(hh[1:2]*ex*ex,T0[1:2]*ex*ex,8)[0])**2
        if nm=='h': dd=C(ch)*(c-q*e0); aa=C(ch)*(ac+q*ae); o['d0']=G.nm(dd,aa,8)+q*ch*dE; o['d1']=G.nm(dd*ex,aa*ex,8)+q*ch*d1
        if nm=='h': R=R-C(q*Pl*(1-ch))*e0; o['C0']=f(R,0,q*np.abs(Pl)*ch*dE+kk+rP*o['d0']); o['C1']=f(R,1,q*np.abs(Pl)*ch*d1+rP*o['d1']); o['C1'][2]=(sqrt(o['C1'][2])+g[2]*G.nm(hh[1:2]*ex*ex,T0[1:2]*ex*ex,8)[0])**2
        if nm=='q':
            T=aD+q*ae; od=L%2==1; o['Dhat']=np.where(od,(G.nm(mdx+q*e0,T,CU)+q*dE)**2,0); o['DhatL']=np.where(od,np.maximum(G.lo(mdx+q*e0,T,CU)-q*dE,0)**2,0); o['h0qL']=np.maximum(G.lo(hh,T0,8)-q*dE,0)
    w=c.astype(LD); o['b0']=w.sum(1); o['b1']=-(w@ex.astype(LD)); o['bE']=len(ex)*1.1e-19*ac.sum(1)+2*UU*np.abs(o['b0'].astype(float)); o['b1E']=len(ex)*1.1e-19*(ac@ex)+2*UU*np.abs(o['b1'].astype(float))
    for k in ('b0','b1'): o[k]=o[k].astype(float)
    k2=2/sqrt(5); o['row0']=abs(o['b0'][0]+const-(const-k2*o['b0'][2]+q/2)); o['b0'][0]=const-k2*o['b0'][2]+q/2; o['bE'][0]=k2*o['bE'][2]+4*UU; o['b0'][1]=q*sqrt(3)/4; o['bE'][1]=2*UU     # exact traces after the adjustment of rows 0 and 1
    o['b1'][1]=-q*sqrt(3)/2; z=-k2*o['b1'][2]-.75*q; o['row0']=max(o['row0'],abs(z-o['b1'][0])/abs(z)); o['b1'][0]=z; o['b1E'][0]=k2*o['b1E'][2]+4*UU; o['b1E'][1]=2*UU; tick('norms and residuals')
    d=.01; A,B=plain(Nk,TC+d),plain(Nk,TC-d); n2=Nk//2; ck=np.zeros((N+2,Nk)); ck[:Nk+2,:n2]=A['c']/(2*d); ck[:Nk+2,n2:]=-B['c']/(2*d); xk=np.r_[A['ex'],B['ex']]
    dP=np.zeros(N+2); dP[1:]=L[1:]*(Pl[:-1]-TC*Pl[1:])/(1-TC*TC); G2=Hn(np.r_[xk,ex]); Rk=np.c_[Dx(-ck*xk)+C(1-Pl)*ck,-C(dP)*(C(quint(N))*c-q*e0)]; Tk=np.c_[Dx(np.abs(ck)*xk)+C(1-Pl)*np.abs(ck),C(np.abs(dP)+L/100)*(C(quint(N))*ac+q*ae)]
    G3=Hn(xk); r2=G2.nm(Rk,Tk,CU)+q*np.abs(dP)*dE+rP*G3.nm(ck)+2.5*L*rP*o['h0q']; r2[2]+=g[2]*G3.nm(ck[1:2]*xk)[0]; r2[:2]=0; o['Rk']=r2**2; o['k2']=G3.nm(ck)**2; o['kb']=ck.sum(1); o['kb'][0]=(A['const']-B['const'])/(2*d)-k2*o['kb'][2]; o['kb'][1]=0; o['kE']=Nk*1.2e-16*np.abs(ck).sum(1); tick('k-hat')
    return o
# ---------- constants of the exact solution at the optimal cosine t0 ----------
LX=200000
def bern(L,T):    # bounds of |P_l|,|P_l'|,|P_l''| on [-T,T]
    b0=np.minimum(1,np.sqrt(2/(np.pi*(L+.5)))*(1-T*T)**-.25); b0[0]=1; b1=np.zeros_like(b0); b1[1:]=L[1:]*(b0[:-1]+T*b0[1:])/(1-T*T); lam=L*(L+1)
    b1=np.minimum(b1,lam/2); b2=np.minimum((2*T*b1+lam*b0)/(1-T*T),lam*(lam-2).clip(0)/8); return b0,b1,b2
def beck3(L): f=np.array([lgamma(l+4/3)-lgamma(l+2/3) for l in L]); return np.exp(f)*gamma(2/3)/gamma(4/3)*(1+1e-9)
def beck(L,Q): f=np.array([lgamma(l+2-2/Q)-lgamma(l+2/Q) for l in L]); return np.exp(f)*gamma(2/Q)/gamma(2-2/Q)*(1+1e-9)
C25=1.2684   # beck(l,5/2)<=C25*(l+.63)^(2/5)
def everr(c,sq,x): L=np.arange(len(c)); w=np.abs(c)*sq; z=float(np.max(np.abs(x))); return float(np.sum(w*(1.1*rec(L,(1-z)*(1+z))+(len(c)+8)*UU)))   # rounding error of sum c_l phi_l at all given points (rec grows with |x|)
def ezeller(vals,n,M): return np.max(np.abs(vals))/np.cos(np.pi*n/(2*M))
rt=lambda x: float(np.sqrt(np.sum(x)))
def sups(vals,wts,n,M): return ezeller(vals*wts,n,M)
def inflow(b,ch,q,N,L,sq,pg,pg1):
    # polynomial inflow defect g(mu)=mu+q-sum ch b phi_l on (0,1]: L2, L4 (exact Gauss), sup sqrt(mu)|g|, same for the gradient g' sqrt(1-mu^2)
    x,w=leggauss(2*N+8); x=(x+1)/2; w=w/2; P=leg(N+1,x); D=np.zeros_like(P); D[1:]=L[1:,None]*(P[:-1]-x*P[1:])/((1-x)*(1+x)); c=ch*b*sq
    g=x+q-c@P; A1,A2=[25*UU*np.sum(np.abs(c)*(L+1)**k) for k in(2,3)]; er=lambda z:np.minimum(A1/((1-z)*(1+z)),A2/np.sqrt((1-z)*(1+z)))   # rounding error of the gradient
    G=np.abs(1-c@D)*np.sqrt((1-x)*(1+x))+er(x); n4=lambda f:(w@f**4)**.25*(1+1e-5); n2=lambda f,h=1.:np.sqrt(w@(f*f*h))*(1+1e-5)
    M=4*N+16; y=(1+np.cos(np.pi*(2*np.arange(M)+1)/(2*M)))/2; P=leg(N+1,y); g2=(y+q-c@P)**2*y; s1=np.sqrt(ezeller(g2,2*N+3,M))
    y=(1+np.cos(np.pi*(2*np.arange(M)+1)/(2*M)))/2; D=np.zeros_like(P); D[1:]=L[1:,None]*(P[:-1]-y*P[1:])/((1-y)*(1+y)); gp=1-c@D; s2=np.sqrt(ezeller(y*(np.abs(gp)*np.sqrt(1-y*y)+er(y))**2,2*N+3,M))
    return dict(L2=n2(g)+pg,L4=n4(g)+pg,W2=n2(g,x)+pg,sw=s1+pg,GW2=n2(G,x)+pg1,G2=n2(G)+pg1,G4=n4(G)+pg1,Gs=s2+pg1)
def LL(o,x,Ttrace=None):
    N,q=int(o['N']),float(o['q']); L=np.arange(N+2.); lam=L*(L+1); Lt=np.arange(N+2,LX+1.); lt=Lt*(Lt+1); cq,c3=quint(N),heat(N); T=abs(TC)+x
    Pl=o['Pl']; b0,b1,b2=bern(np.arange(LX+1.),T); t0,t1=b0[N+2:],b1[N+2:]; B0,B1,B2=b0[:N+2],b1[:N+2],b2[:N+2]; pad=1+1e-9
    # eps_l and x-derivative beyond N, with integral remainders beyond LX
    et=(2*Lt+1)/(16*(Lt-.5)**2*(Lt+1.5)**2); e1t=1/(2*(2*Lt+1)); P0=np.minimum(np.abs(Pl)+x*B1+1e-13,B0)
    cP=.6367/np.sqrt(1-T*T)*1.0001   # P_l^2 <= cP/l
    k_=np.min(np.r_[1-Pl[2:]-x*B1[2:],1-B0[2000:]])*(1-1e-12); Ai=1/np.maximum(1-Pl-x*B1,k_); Ai[:2]=1/k_; Ait=1/(1-t0[0])
    ke_=np.min(np.r_[1-Pl[2::2]-x*B1[2::2],1-B0[2000:]])*(1-1e-12); r=dict(N=N,q=q,x=x,kap=k_,kape=ke_)
    b=o['b0']; xg,wg=leggauss(N+4); xg=(xg+1)/2; wg=wg/2; sq=np.sqrt(2*L+1); Ph=leg(N+1,xg)*sq[:,None]; pg=float(np.sum(o['bE']*sq))+everr(b,sq,[1.])
    gq=xg+q-(cq*b)@Ph; gn=np.sqrt(.25*np.sum(wg*xg*gq**2))*(1+1e-5)+pg; gk=np.sqrt(.25*np.sum(wg*xg*((o['kb'])@Ph)**2))*(1+1e-5)+float(np.sum(o['kE']*sq))+everr(o['kb'],sq,[1.])
    dE,dE1=o['dE'],o['dE1']; ld=lambda P2,w:np.sqrt(np.sum(P2[2:N+2]*w[2:N+2]))
    tail0=q*np.sqrt(np.sum(t0**2*et)+cP*.126/(3*LX**3))
    # sharp blend at tc and at t0 (with the k-hat correction)
    AR=np.sqrt(np.sum(Ai*o['R0q'])+Ait*tail0**2); Tc=gn+AR; r['Tc']=Tc; r['gap']=9*Tc**2
    hq=o['h0q']; rem=x*x*np.sqrt(np.sum((.5*B2*hq)**2))+x*x*np.sqrt(np.sum(B1**2*o['k2'])); tk=q*np.sqrt(np.sum(t1**2*et)+.25/LX); Tq=gn+x*gk+AR+(x*np.hypot(rt(o['Rk']),tk)+rem)/np.sqrt(k_)
    r['Tq']=Tq; r['Z']=Tq/np.sqrt(k_); r['xk']=x*rt(o['k2'][1:]); r['lapk']=x*rt(lam**2*o['k2']) 
    # heat blend at t0: residual norms (value, x derivative, gradient)
    h0,h1=o['h0h'],o['h1h']; sh=np.minimum(x*B1,2*B0); 
    s0=np.sqrt(o['R0h'])+sh*h0; s1=np.sqrt(o['R1h'])+sh*h1; s0[:2]=0; s1[:2]=0; sg=np.sqrt(lam)*s0
    tl0=tail0**2; tl1=q*q*(np.sum(t0**2*e1t)+cP*.25/LX); tlg=q*q*(np.sum(t0**2*lt*et)+cP*.1251/LX)
    c=beck(L,3.); ct=1.5165*(Lt+.63)**(2/3); f3=lambda s,t: np.sqrt(np.sum(c*s**2)+t); c5=beck(L,2.5); c5t=C25*(Lt+.63)**.4; f5=lambda s,t: np.sqrt(np.sum(c5*s**2)+t)
    X5=f5(s1,q*q*(np.sum(c5t*t0**2*e1t)+cP*.25*1.27/.6*LX**-.6)); G5=f5(sg,q*q*(np.sum(c5t*t0**2*lt*et)+cP*.1251*1.27/.6*LX**-.6)); R3=f3(s0,q*q*np.sum(ct*t0**2*et)*pad+1e-12)
    AR0=np.sqrt(np.sum(Ai*s0**2)+Ait*tl0); AR1=np.sqrt(np.sum(Ai*s1**2)+Ait*tl1); ARg=np.sqrt(np.sum(Ai*sg**2)+Ait*tlg)
    J=inflow(b,c3,q,N,L,sq,pg,float(np.sum(o['bE']*sq*np.sqrt(lam)))); g3=J['L2']**(1/3)*J['L4']**(2/3); r['infl']=str({k:'%.2e'%v for k,v in J.items()})
    gnh=.5*J['W2']; Th=gnh+AR0; Zh=Th/np.sqrt(k_); zinf=1.5*(gnh+Th); z2=1.35*Zh; z3=z2+R3+.562*g3+zinf*(.5*2**-1.5/2.5)**(1/3)
    CQ=lambda mu:(.5*(2/np.pi)**(5/3)*(2*np.sqrt(1-T*T)*np.sqrt(1-mu*mu))**(-2/3)*11.56573)**.6   # B(1/6,1/6)=11.565727...
    CK=lambda mu:(.5*(2/np.pi)**1.5*(2*np.sqrt(1-T*T)*np.sqrt(1-mu*mu))**-.5*7.41630)**(2/3)
    Rsum=1.12838*(np.sum(s0)+q*(np.sum(t0*np.sqrt(et))+.83*.36*1.05/LX)); Bf=max((CK(0)*z3+Rsum)/np.sqrt(2),1.19*J['sw'])+zinf; r.update(Zh=Zh,zinf=zinf,z3=z3,B=Bf)
    # E(mu)=-(g+Res(0,mu)) at tc on [0,1/2]: odd polynomial in s=sqrt(mu) after division
    cc=np.sqrt(1-TC**2); kp=lambda m:.5+np.arcsin(TC*m/(cc*np.sqrt(1-m*m)))/np.pi
    def E(m): Q=leg(N+1,m)*sq[:,None]; return -q*kp(m)-q-m+(c3*Pl*b)@Q-m*((c3*o['b1'])@Q)
    E0=float(E(np.array([0.]))[0]); M=2*(2*N+3); j=np.arange(M//2); s=np.sqrt(.5)*np.cos(np.pi*(2*j+1)/(2*M)); mu=s*s; pe=float(np.sum((o['bE']+o['b1E'])*sq))
    Es=(E(mu)-E0)/s; pe+=everr(np.abs(c3*b)*(1+np.abs(Pl))+.5*np.abs(c3*o['b1']),sq,[.5])+8*UU; supE=ezeller(np.abs(Es)+pe/s,2*N+3,M)
    y1,w1=leggauss(N+6); m1=(y1+1)/4; w1=w1/4; I1=np.sum(w1*(np.abs(E(m1)-E0)+pe)**2/m1)*(1+1e-5)
    # shift of the trace source, |D(mu)-D(0)| <= Sx*mu on [0,1/2]
    d1h=np.minimum(L*(L+1)/2,B0*0+L*(np.sqrt(2/np.pi/(np.maximum(L,1)-.5))*1.0+.5*np.sqrt(2/np.pi/(L+.5)))*(4/3)**.25/(1-.25)); Sx=x*(np.sum(B1*np.abs(c3*b)*sq*d1h)+3*q)
    CH=CHOLD; nL=np.sqrt(I1)+Sx/np.sqrt(8)+CH*Bf*np.sqrt(.5); nS=supE+Sx*np.sqrt(.5)+CH*Bf    # weighted L2 and sup of |n|/sqrt(mu) on (0,1/2]
    D=np.zeros(N+2); g_=np.r_[0,gam(np.arange(1,N+3.))]; db=c3*o['b1']; D[:-1]+=g_[1:N+2]*db[1:]; D[1:]+=g_[1:N+2]*db[:-1]
    one=(leg(N+2,0.)[:,0]); ind=np.zeros(N+2); ind[0]=.5; ind[1:]=sq[1:]/2*(one[:N+1]-one[2:N+3])/(2*L[1:]+1)
    R0t=D+(1-Pl)*c3*b+q*Pl*ind; H0t=np.abs(c3*b)+q*np.abs(ind); T2=np.sum((np.abs(R0t)+sh*H0t+o['bE']+o['b1E']+2*np.r_[o['b1E'][1:],0])**2)+q*q*cP*.35/(2*N**2)   # |1_+ coefficient|^2 <= .35/l^2
    d_=1.05*Bf+.6*J['L4']+abs(E0)+pe+x*np.sum(B1*np.abs(c3*b)*sq*np.minimum(1,.8/np.sqrt(L+.5))); r['d']=d_
    n2=np.sqrt(2)*(np.sqrt(2*T2)+Bf*2.75*np.sqrt(2)+zinf+J['L2']+d_)   # sqrt(int_{1/2}^1 n^2/mu)
    # terms with d in the energy estimates (proof.md 4.4 (g)): P_l^2 bounds for all l, |eps_l|^2<=ea, |eps_l'|^2<=eb
    la=np.arange(LX+1.); ea=(2*la+1)/(16*(la-.5)**2*(la+1.5)**2); eb=1/(2*(2*la+1)); eb[0]=.3466; P2a=np.minimum(np.r_[(np.abs(Pl)+x*B1)**2,t0**2],1); ra=np.r_[1/Ai[2:],np.full(len(t0),1-t0[0])]; lm=la*(la+1)
    kE=np.sqrt(np.sum(P2a[2:]/ra*eb[2:])+cP*.26/LX/k_); kEy=np.sqrt(np.sum((P2a*lm*ea)[1:]/np.r_[1-T,ra])+cP*.13/LX/k_); bk=np.r_[c5,c5t]; kE5=np.sqrt(np.sum(bk*P2a*eb)+cP*.55*LX**-.6); kEy5=np.sqrt(np.sum((bk*P2a*lm*ea)[1:])+cP*.28*LX**-.6)
    ea1=np.sqrt(ea[1]); srt=np.sqrt(.3466); r2_=1-abs(Pl[2])-x*B1[2]; al=kE+srt*2/np.sqrt(5*r2_); be_=np.sqrt(srt*np.sqrt(3)*ea1+T*eb[1]); PB=.5*(nL+n2)
    Xp=PB+AR1+d_*(al+be_); P=Xp/np.sqrt(k_); Pt=np.sqrt(1.8)*P+d_*(np.sqrt(3)*ea1+np.sqrt(eb[1])); r['P']=P; r['dcon']=(kE,kEy,kE5,kEy5,al+be_)
    gg=.5*J['GW2']; r['gg']=gg
    Xy=Pt/np.sqrt(k_)+ARg+d_*kEy+gg; G=Xy/np.sqrt(k_); r['G2h']=G
    p5=Pt+X5+d_*kE5+(.5*2**-1.25*nL**2*nS**.5)**.4+2*(z3+R3+z2+d_+2*zinf); y5=G+p5+G5+d_*kEy5+(.5*2**-1.25*J['GW2']**2*J['Gs']**.5)**.4; r.update(X5=X5,G5=G5,p5=p5,y5=y5,nS=nS,nL=nL,E0=E0)
    mu0=MU0; ph=1.12838*(1-mu0**2)**-.25; lt_=KTAIL
    lx=ph*np.sum((np.sqrt(o['C1'])+sh*o['d1'])[2:])+lt_; lg=1.09*ph*np.sum(np.sqrt(lam)*(np.sqrt(o['C0'])+sh*o['d0']))+lt_
    pl=CQ(mu0)*p5+lx+d_*1.4+nS/np.sqrt(2); Y=CQ(mu0)*y5+pl+lg+d_*4+J['Gs']/np.sqrt(2)
    # back to the sharp blend: zeta=r*-chi_q rhat
    dr=np.abs(c3-cq)*o['rn']; r['Y']=Y+1.09*ph*np.sum(np.sqrt(lam)*dr); r['G2']=G+rt(lam*dr**2); r.update(lx=lx,lg=lg)
    r.update(dr2=rt(lam*dr**2),drs=ph*np.sum(np.sqrt(lam)*dr),AR1=AR1,ARg=ARg,PB=PB,n2=n2,supE=supE,I1=np.sqrt(I1),T2=np.sqrt(T2),Sx=Sx,Bg=J['sw'],Rsum=Rsum,gn=gn,AR=AR,xR=x*rt(o['Rk']),xk=x*rt(o['k2'][1:]))
    return r
CHOLD=30.; KTAIL=.004; MU0=.10
# ---------- small forward part: 0<=tau<=tau1, every concentrated part ----------
CL={}   # filled by the interval computation of claim 1
pr_=rec
def rcells(ta,tb,n,l1):   # enclosures of r_l on cells
    T=np.maximum(abs(ta),abs(tb)); tm=(ta+tb)/2; hw=(tb-ta)/2*(1+1e-12)+1e-16; P=leg(n,tm).T; l=np.arange(n+1.); s=np.maximum(1-T*T,1e-300)[:,None]; lam=l*(l+1)
    b0=np.minimum(1,np.sqrt(2/(np.pi*(l+.5)))*s**-.25); b1=np.minimum(lam/2,l*(np.c_[np.ones(len(tm)),b0[:,:-1]]+b0)/s); b1[:,0]=0
    lo=np.maximum(1-P-hw[:,None]*b1-pr_(l,s),np.where(l>0,1-b0,0)); hi=np.minimum(1-P+hw[:,None]*b1+pr_(l,s),1+b0); hi[:,0]=0; lo[:,0]=0; m=tb<=0; lo[m,5::2]=np.maximum(lo[m,5::2],.27)
    T=np.maximum(-ta,tb).max(); lo[:,1]=1-tb-3e-16; hi[:,1]=1-ta+3e-16; lo=np.maximum(lo,0); return lo,hi,b0,b1
class IV:
    def __init__(s,o,r,e3,x):
        s.N=N=int(o['N']); s.q=float(o['q'])+r['d']; s.L=L=np.arange(N+2.); s.lam=L*(L+1); s.ev=(L%2==0)&(L>0); s.od=L%2==1; s.r=r; s.x=x; s.o=o
        s.hh=o['h0q'].copy(); s.hh[0]=0; s.et=(2*L+1)/(16*(L-.5)**2*(L+1.5)**2); s.e3=np.zeros(N+2); s.e3[:len(e3)]=e3*(s.ev[:len(e3)]); s.Zd=r['Z']+r['xk']+float(np.sqrt(np.sum((o['h0q']-o['h0qL'])[2:]**2)))   # |h*_l|-h0q_l in l^2
        s.hu=s.hh+s.Zd; s.tail=(s.q+r['d'])/(4*N)*1.001+r['G2']/N    # norm of h* over l>N+1
        s.btc=1.001*bern(L,abs(TC)+r['x'])[0][-1]; s.hh[1]=0; s.r0=1-o['Pl']; s.dr0=r['x']*bern(L,abs(TC)+r['x'])[1]+4*UU; s.LapR=np.sqrt(np.sum((s.lam*quint(N)*o['rn'])**2)); s.LapRo=np.sqrt(np.sum(((s.lam*quint(N)*o['rn'])**2)[s.od])); s.om0=np.sum(s.e3*s.r0); s.om0e=np.sum(s.e3*s.dr0)
    def omega(s,lo,hi,ta): 
        n=int(np.flatnonzero(s.e3)[-1])+1; a,b=lo[:,:n]@s.e3[:n],hi[:,:n]@s.e3[:n]; f=np.where(ta<-.5,.05*s.om0,0); return np.maximum(a,f),np.maximum(b,f)
    def W(s,y0,n=600):   # upper bound of W(s) for 1-s<=y0, s>=.999
        q=float(s.o['q']); bt=np.zeros(s.N+2); cq=quint(s.N); bt=cq**2*s.o['rr']-2*q*cq*s.o['re']; be=cq**2*s.o['rrE']+2*q*cq*s.o['reE']+2*s.r['d']*cq*s.o['rn']*np.sqrt(s.et); bt[0]=be[0]=0
        y=np.linspace(0,y0,n+1); y=(y[1:]+y[:-1])/2; R=np.zeros((s.N+2,n)); R[1]=1; l=s.L
        for i in range(1,s.N+1): R[i+1]=((2*i+1)*((1-y)*R[i]+1)-i*R[i-1])/(i+1)
        lip=np.minimum(s.lam*(s.lam-2)/16,1e300); hw=y0/n/2; J=(-1.)**l
        return (J*bt)@R+np.sum(np.minimum(hw*lip,s.lam/2)*abs(bt))+1.01*np.sum(be*s.lam/2)+np.sum(abs(bt)*s.lam/2*(l+2)**2)*1.1*UU
    def near(s,H=.03,L1=1e9,n=400):   # upper bound of Psi'' on |t-tc|<=H ; Psi=wE+D/w-E0-O0
        N=s.N; ed=TC+np.linspace(-H,H,n+1); ta,tb=ed[:-1],ed[1:]; tm=(ta+tb)/2; hw=(tb-ta)/2; P=leg(N+1,tm).T; l=s.L; d=1-tm**2
        P1=np.zeros_like(P); P1[:,1:]=l[1:]*(P[:,:-1]-tm[:,None]*P[:,1:])/d[:,None]; P2=(2*tm[:,None]*P1-s.lam*P)/d[:,None]; T=abs(ed).max(); b0,b1,b2=bern(l,T); b3=np.minimum((4*T*b2+s.lam*b1)/(1-T*T),1e300)
        h2=s.hh**2; Z=s.Zd; r=1-P; p0=rec(l,d.min()); p1=2.1*l*p0/d.min()+8*UU*b1; p2=(2*p1+s.lam*p0)/d.min()+8*UU*b2; out=dict(b0=b0,b1=b1,b2=b2)
        dh=lambda c:Z*np.sqrt(np.sum((2*c*s.hh)**2))+np.max(np.where(l<=L1,c,0))*Z*Z
        S=lambda A,b,m,e:(A@np.where(m,h2,0),hw*np.sum(np.where(m,h2*b,0))+np.sum(h2*e)*1.01)
        # E,E',E'' and D pieces as (value, radius); tail over l>N for second derivatives by interpolation Z^.5 G^1.5
        LN=np.arange(N+2,200000.); bt=lambda k:.8*(1-T*T)**-.25*LN**(k-.5)*(1.05/np.sqrt(1-T*T))**k; hq=s.q**2/(8*LN**3)*1.001
        tl2=.51*(np.sum(bt(2)*hq)+s.q**2/8*1.3*2/np.sqrt(2e5))+1.4*(s.r['G2']**2/np.sqrt(N)+2*s.q*s.r['G2']/np.sqrt(8*N)); tl1=2*np.sum(bt(1)*hq)+1.4*(s.r['G2']**2/N**1.5+2*s.q*s.r['G2']/N/np.sqrt(8*N)); tl0=1.1*s.tail**2
        hw2=np.minimum(hw[:,None]*b3,2*b2)+p2
        ev,od=s.ev,s.od; r=np.where(l>0,r,1.); e2=-P2@np.where(ev,h2,0); e2r=hw2@np.where(ev,h2,0)+dh(b2)+tl2; e1,e1r=S(-P1,b2,ev,p1); e1r=e1r+dh(b1)+tl1; e0,e0r=S(r,b1,ev,p0); e0r=e0r+dh(b0+1)+tl0
        # D_t=sum r0^2 h^2/r ; (1/r)'=P'/r^2, (1/r)''=P''/r^2+2P'^2/r^3
        rlo=np.maximum(r-hw[:,None]*b1-p0,1-b0); rho=r+hw[:,None]*b1+p0; w2=np.where(od,h2,0)*s.r0**2; k=rlo.min(0); k[0]=1; s.kH=k; assert np.max((s.r0+s.dr0)[od])<1.5
        rl=np.where(od,rlo,1); rh=np.where(od,rho,1); d0lo,d0hi=(w2/rh).sum(1),(w2/rl).sum(1)
        P1a=np.minimum(abs(P1)+hw[:,None]*b2+p1,b1); d1=(P1/r**2@w2); d1r=hw*np.sum(w2*(b2/k**2+2*b1**2/k**3))+np.sum(w2*(p1/k**2+2.1*b1*p0/k**3))+dh(b1/k**2*4)+1.05*tl1
        P2hi=P2+hw2; d2=np.where(P2hi>0,P2hi/rl**2,P2hi/rh**2)@w2+(2*P1a**2/rl**3)@w2+dh(2.25*(b2/k**2+2*b1**2/k**3))+1.1*tl2
        n3=int(np.flatnonzero(s.e3)[-1])+1; e=s.e3[:n3]; W0=r[:,:n3]@e; W0r=hw*(b1[:n3]@e)+p0[:n3]@e; W1=-P1[:,:n3]@e; W1r=hw*(b2[:n3]@e)+p1[:n3]@e; W2=-P2[:,:n3]@e; W2r=hw2[:,:n3]@e; O=s.om0
        i=lambda c,r:I(dn(c-r),up(c+r)); w0,w1_,w2_=i(W0,W0r),i(W1,W1r),i(W2,W2r); o0=i(np.full(n,O),np.full(n,s.om0e))
        w=o0/w0; wp=-1.*o0*w1_/w0.sq(); wpp=2.*o0*w1_.sq()/(w0*w0*w0)-o0*w2_/w0.sq(); v0=w0/o0; vp=w1_/o0; vpp=w2_/o0
        E,E1,E2=i(e0,e0r),i(e1,e1r),i(e2,e2r); D0=I(d0lo-dh(1+0*b0)*5-tl0,d0hi+dh(1+0*b0)*5+tl0); ex=np.sum(np.where(od,h2*(2*s.r0+s.dr0)*s.dr0,0)*(b2/k**2+2*b1**2/k**3+b1/k**2+1/k)); D0=I(D0.a-ex,D0.b+ex); D1=i(d1,d1r+ex); d2=d2+ex; D2=I(d2-1e9,d2)
        Ps=(wpp*E+2.*wp*E1+w*E2).b+(vpp*D0+2.*vp*D1).b+(v0.b*np.maximum(D2.b,0)+v0.a*np.minimum(D2.b,0))
        wpm,wm=np.maximum(abs(wp.a),abs(wp.b)),w.b; mid=lambda z:(z.a+z.b)/2; rad=lambda z:(z.b-z.a)/2*1.001
        dv=np.abs(mid(wp)[:,None]*r-mid(w)[:,None]*P1)+rad(wp)[:,None]*(1+b0)+rad(w)[:,None]*b1+wpm.max()*p0+wm.max()*p1+hw[:,None]*(wm.max()*b2+2*wpm.max()*b1+wpp.b.max()*(1+b0)*0+np.maximum(abs(wpp.a),abs(wpp.b)).max()*(1+b0)); s.lev=[]
        for Hl in (.0025,.01,H):
            m=(ed[1:]>=TC-Hl-s.x)&(ed[:-1]<=TC+Hl+s.x); s.lev.append((Hl,np.minimum(dv[m].max(0),wm.max()*b1+wpm.max()*(1+b0)),np.maximum(rlo[m].min(0),1-b0)))
        s.S1=np.max(np.maximum(abs(wp.a),abs(wp.b))); s.wr=(np.min(w.a),np.max(w.b)); s.vm=(np.max(v0.b),np.max(np.maximum(abs(vp.a),abs(vp.b))),np.max(np.maximum(abs(vpp.a),abs(vpp.b)))); s.H=H-s.x; s.b1n=b1; s.b0n=b0
        s.ed=ed; s.Ps=Ps; return -np.max(Ps)/2,Ps
    def curv(s,h): m=(s.ed[1:]>=TC-h-s.x)&(s.ed[:-1]<=TC+h+s.x); return -np.max(s.Ps[m])/2
    # ---- pieces of the bound that do not depend on t, divided by tau
    def base(s,tb,W):
        q,r=s.q,s.r; assert CL['q2']>0 and q>2*r['d']; dl=min(1.1284*CL['L1d']*tb**.75,sqrt(CL['d2']*tb)); d2=CL['d2']*tb; p=np.abs(s.o['Pl'])+s.dr0; cs=np.cumsum(p); LL_=np.array([30,100,300,1000,3000,s.N]); b=lambda l:.8*1.05*l**-.5
        Kd1=min(cs[l]*dl**2+b(l)*d2 for l in LL_); s.Kd2=min(np.sum(p[:l+1][1::2]**2)*dl**2+b(l)**2*d2 for l in LL_); KX=N0=s.N; KX=N0*10.**np.arange(0,13,2); Kd1=min(Kd1,np.min((cs[-1]+2*.84*np.sqrt(KX))*dl**2+b(KX)*d2)); s.Kd2=min(s.Kd2,np.min((np.sum(p[1::2]**2)+.71*np.log(KX/N0))*dl**2+b(KX)**2*d2))
        s.dl,s.dd,s.n1=dl,sqrt(d2),q*sqrt((CL['w2']+CL['t'])*tb)+q*tb*CL['cq']/sqrt(2)/2; s.g1=q*1.1284*(CL['L1w']+CL['L1F'])*tb**.75
        return W+1e-6+.5*r['G2']**2+s.LapR*(r['Z']+r['xk']+.3536*r['d'])+q*r['lapk']*.36+2*q*r['d']*.5*(sqrt(CL['gpsi']+.7)*sqrt(CL['N1']/2+.7)+CL['c1']*sqrt(CL['d2']))+q*s.LapR*s.dd+(q*q if CL['g']>=CL['gmin'] else (q-2*r['d'])**2)*(CL['g']-CL['gmin'])+q*q*(CL['q2']+Kd1/tb)      # q=qhat+d>=q0>=q-2d=qhat-d, the coefficient g-gmin is negative
    def pair(s,ta,tb):   # 2q|<A_s psi,zeta>|/tau
        a=CL['a']; e=np.maximum(np.geomspace(1e-4,1.3e-3,1500)*a,a*sqrt(tb)); k=1/a   # scale e*k in [1e-4,1.3e-3]
        return 1.001*s.q*np.min(CL['c1']*s.r['Z']/(e*k)+2*CL['C']*(np.sqrt(e*k)-sqrt(sqrt(ta)))*s.r['Y'])
    # t dependent pieces: dA bounds |w r_l(t)-r_l(t0)|, th |1-r_l(t0)/(w r_l(t))|, ka (P_l)_+/(1-P_l), all arrays (cells x l), dAt,tht tails
    def tpart(s,tb,dA,th,ka,wmin,dAt,tht,kt,LpA,LpT,lin=False):   # lin: only terms h^j tau^p with j/2+p>=1
        # LpA, LpT: slopes with dA_l<=LpA*sqrt(l), th_l<=LpT*sqrt(l) for every l (inf if unknown)
        mn=(lambda A,B:B) if lin else np.minimum; q=s.q; L=s.L; od,ev=s.od,s.ev; hh=s.hh; dl,dd,n1,g1=s.dl,s.dd,s.n1,s.g1; nz=od|ev; Z=s.Zd; N=s.N
        KX=N*10.**np.arange(0,17,2); lg_=np.log(KX/N); qd=(q+s.r['d'])/sqrt(8)*1.001; G2=s.r['G2']; tf=lambda g,n:np.min((qd*lg_+G2*np.sqrt(lg_))*g+n*(qd+G2)/np.sqrt(KX))+np.sqrt(N+2.)*Z*n; zg=0; ht=0
        s1=2*q*(dl*(dA@np.where(nz,hh,0))+mn(dd*(dA.max(1)*Z+dAt*s.tail),LpA*tf(dl,dd)))
        s2=q*q*(dA.sum(1)*dl**2+dAt*dd**2)
        n2=tb/2*s.LapRo+q*np.sqrt(s.Kd2)+q*(np.sqrt((dA[:,od]**2).sum(1))*dl+dd*dAt)
        p0=np.minimum(np.abs(s.o['Pl'])+s.dr0,1); gl=g1+tb/2*(s.lam*quint(N)*s.o['rn'])[od]+q*(p0[od]+dA[:,od])*dl; kc=np.cumsum(ka[:,od]*gl**2,1); kq=np.sqrt(np.minimum(np.min((kc[:,-1:]+1.0*kt(KX)*KX[None,:]*2*g1**2*1.05 if np.ndim(LpA) else np.full((len(kc),1),np.inf))+(kt(KX)[None,:] if np.ndim(LpA) else 0)*((n1+n2)[:,None]**2),1),np.min(kc+(lambda k:k if k.ndim==2 else k[None,:])(kt(L[od]))*(n1+n2)[:,None]**2,1)))
        gq=((n1+n2)**2+kq**2)/wmin
        tho=th[:,od]*(hh[od]+0); cc=np.cumsum(tho,1); tl=Z*np.max(th[:,od],1)+tht*s.tail; t2=np.sqrt(np.maximum((tho**2).sum(1)[:,None]-np.cumsum(tho**2,1),0))
        cr=2*np.min(cc*g1+t2*n1,1)+2*mn(tl*n1,LpT*tf(g1,n1))+tb*(th[:,od]@((s.lam*quint(N)*s.o['rn']*s.hh)[od])+tl*s.LapRo)
        p=np.abs(s.o['Pl'])+s.dr0; m=2000; to=tho
        cr+=2*q*((to*np.minimum(p[od],1))@np.ones(od.sum())*dl+ (to*np.minimum(dA[:,od],9))@np.ones(od.sum())*dl+(1+dA[:,od].max(1)+dAt)*mn(dd*tl,LpT*tf(dl,dd)))
        s.terms=dict(s1=s1,s2=s2,gq=gq,cr=cr); return s1+s2+gq+cr
    def nearmax(s,ta,tb,base,he,c,linear=False,raw=False):   # sup over ta<tau<=tb, h cells he[i]..he[i+1]. X grows with tau, so (X-c h^2)/tau <= max of the values at ta and tb. linear (ta=0): see section 6, scaling
        h=he[1:]; b0,b1=s.b0n,s.b1n; wm=s.wr[0]; ix=np.searchsorted([l[0]-s.x for l in s.lev],h); S=np.array([l[1] for l in s.lev])[ix]; r1=np.array([l[2] for l in s.lev])[ix]; r1[:,0]=1; H_=h.max()
        if linear: S=np.repeat(np.array([l[1] for l in s.lev]).max(0)[None],len(h),0); r1=np.repeat(np.array([l[2] for l in s.lev]).min(0)[None],len(h),0); r1[:,0]=1; c=np.full(len(h),np.min(c))
        dA=h[:,None]*S if linear else np.minimum(h[:,None]*S,(1+h[:,None]*s.S1)*(1+b0)+1+b0); dA[:,0]=0; wm=1-(np.full(len(h),H_) if linear else h)*s.S1; Lp=h*(s.S1*2+np.max(b1[1:]/np.sqrt(s.L[1:]))*1.05)*1.02; wm=wm[:,None]; th=dA/(wm*r1); ka=np.maximum(1-r1,0)/r1; dAt=h*s.S1*1.01+2.02*b0[-1]; kt=lambda l:np.where(l>200,1.08*np.sqrt(2/np.pi/(l+.5))*1.04,9)
        X=s.tpart(tb,dA,th,ka,wm[:,0],np.minimum(dAt,2.1*b0[-1]+h*s.S1),1.05*dAt,kt,Lp,1.05*Lp,linear)
        if raw: return X
        V=X-c*he[:-1]**2
        if linear: assert X[-1]<c[-1]*he[-2]**2; return base+V/tb
        return base+np.maximum(V/tb,V/ta)
    def farmax(s,tb,ta,te,chunk=250,Dh=None):   # sup over cells of Psi + t dependent pieces (tau<=tb)
        out=[]; q=s.q; Z=s.Zd
        for j in range(0,len(ta),chunk):
            a,b=ta[j:j+chunk],te[j:j+chunk]; lo,hi,b0,b1=rcells(a,b,s.N+1,None); rt_=np.maximum(1-b0[:,-1],.35); wl,wh=s.omega(lo,hi,a); o0,oe=s.om0,s.om0e; Wl,Wh=(o0-oe)/wh,(o0+oe)/np.maximum(wl,1e-300)
            hq=s.hh.copy(); hq[1]=0; h2=hq**2; e3=s.e3; ev,od=s.ev,s.od.copy(); od[1]=False; r0h,r0l=s.r0+s.dr0,np.maximum(s.r0-s.dr0,0)
            # even part: om0*E_t/omega(t)-E0
            df=np.where(ev,abs(h2-e3),0); c=Wh[:,None]*hi; evp=c@df+2*Z*np.sqrt((c**2)@np.where(ev,h2,0))+Z*Z*np.max(c,1)+(Wh*(1+b0[:,-1])*s.tail**2)
            e00=np.sum((s.r0*np.where(ev,df,0)))+4*Z*np.sqrt(h2.sum())+oe+2.1*s.tail**2
            lo1=np.where(od,lo,1); c=np.where(od,r0h**2/lo1,0)/Wl[:,None]; odp=c@h2+2*Z*np.sqrt((c**2)@h2)+Z*Z*np.max(c,1)+1.022*s.tail**2/rt_/Wl
            O0=np.sum(np.where(od,r0l*h2,0))-4*Z*np.sqrt(h2.sum()); Psi=evp+e00+oe+odp-O0
            if Dh is not None:
                Do=np.where(od,Dh,0); out.append(evp+e00+oe+(np.where(od,1/lo1,0)@Do+1.022*s.tail**2/rt_)/Wl-np.sum(np.where(od,s.o['DhatL']/np.maximum(r0h,.1),0))); continue
            dA=np.maximum(Wh[:,None]*hi-r0l,r0h-Wl[:,None]*lo); dA[:,0]=0; l1=np.where(s.L>0,np.maximum(lo,1e-300),1); th=np.maximum(1-r0l/(Wh[:,None]*np.maximum(hi,1e-300)),r0h/(Wl[:,None]*l1)-1).clip(0); ka=np.maximum(1-lo,0)/l1; ka[:,0]=th[:,0]=0
            bt=1.02*b0[:,-1]; dAt=np.maximum(abs(Wh-1),abs(Wl-1))+(1+Wh)*bt; tht=np.maximum(abs(1-1/Wh),abs(1-1/Wl))+(bt+s.btc)/rt_/Wl
            T=np.maximum(-a,b); cb=(.8*1.05*1.05*np.maximum(1-T*T,1e-12)**-.25)[:,None]; km_=np.where(a<0,1.,1e200)[:,None]; kt=lambda l:np.where(cb*l[None,:]**-.5<.5,2*cb*l[None,:]**-.5,km_*2.8)
            hs=s.hh; s.hh=hq; th[:,1]=0; X=s.tpart(tb,dA,th,ka,Wl,dAt,tht,kt,np.inf,np.inf); s.hh=hs
            out.append(np.c_[Psi,X,s.terms['s1'],s.terms['s2'],s.terms['gq'],s.terms['cr']])
        return np.concatenate(out)
def tcells(tc,h0,s1=.999,f=1.):
    e=[]; 
    for sg,end in ((-1,-1.),(1,s1)):
        t=tc+sg*h0; r=[t]
        while abs(t-end)>1e-12:
            st=min(.006*f*abs(t-tc),max(.04*(1-abs(t)),4e-5)*f,.004*f); t=t+sg*st if abs(t-end)>st else end; r.append(t)
        r=np.array(r); e.append((np.minimum(r[1:],r[:-1]),np.maximum(r[1:],r[:-1])))
    return np.concatenate([x[0] for x in e]),np.concatenate([x[1] for x in e])
def slope(o):    # |d/dt F_{omega(tc)/omega(t) delta_t}(u-hat)| at t=tc
    N=int(o['N']); q=float(o['q']); LX_=200000; P=np.empty(LX_+1); P[0],P[1]=1,TC
    a,b=1.,TC
    for l in range(1,LX_): a,b=b,((2*l+1)*TC*b-l*a)/(l+1); P[l+1]=b
    l=np.arange(LX_+1.); d=np.r_[0,l[1:]*(P[:-1]-TC*P[1:])/(1-TC*TC)]; r=1-P; r[0]=1; E=np.zeros(LX_+1); D=np.zeros(LX_+1); E[2:N+1:2]=(o['h0q'][2:N+1:2])**2; D[3:N+2:2]=o['Dhat'][3:N+2:2]/r[3:N+2:2]**2
    EL=np.zeros(LX_+1); DL=np.zeros(LX_+1); EL[2:N+1:2]=o['h0qL'][2:N+1:2]**2; DL[3:N+2:2]=o['DhatL'][3:N+2:2]/r[3:N+2:2]**2; b0,b1,_=bern(l,abs(TC)); rm=1/(1-b0[N])
    m=l>N+1; et=np.where(m,q*q*(2*l+1)/(16*(l-.5)**2*(l+1.5)**2),0); ev=l%2==0; s=-np.sum(d*E)+np.sum(d*D)+np.sum(np.where(ev,-d*et,d*et/r**2)); LN=float(LX_)
    er=np.sum(abs(d)*et*1.6/np.maximum(l-.5,1)**2)*rm**2+q*q*np.max(b1[-1000:]/np.sqrt(l[-1000:]))*1.001*rm**2/12*LN**-1.5+np.sum(abs(d)*(E-EL+D-DL))+np.sum((2.2*l*rec(l,1-TC*TC)/(1-TC*TC))*(E+D+et*rm**2))
    e_=(o['h0q'][:1401]**2)*(ev[:1401]&(l[:1401]>0)); lw=abs(np.sum(d[:1401]*e_)/np.sum(r[:1401]*e_))*1.0001          # |omega'/omega| at tc
    ED=abs(np.sum(E*r)+np.sum(et*r*ev)-np.sum(D*r)-np.sum(np.where(ev,0,et/r)))+np.sum(2*(E-EL)+2*(D-DL))+np.sum(et*1.6/np.maximum(l-.5,1)**2)*2+q*q*rm*1.01/8/LN**2; return abs(s)+er+lw*ED,s,er,ED,lw
def Jupper(o):   # lower and upper bound of F_tc(u-hat), u-hat the even part of the trial
    N=int(o['N']); q=float(o['q']); L=np.arange(N+2.); r=1-o['Pl']; ev=(L%2==0); c=quint(N)*o['b0']*ev; c[0]-=q/2; S,dS=surf(c,o['bE']*ev,N)
    e2=lambda k:np.sum((r*o[k]**2)[2::2]); d2=lambda k:np.sum((o[k]/np.where(L%2==1,r,1))[3::2]); E,EL,D,DL=e2('h0q'),e2('h0qL'),d2('Dhat'),d2('DhatL')
    LN=np.arange(N+2,400000.); b0=bern(np.arange(400000.),abs(TC))[0][N+2:]; ea=q*q*(2*LN+1)/(16*(LN-.5)**2*(LN+1.5)**2); rd=1e-12*(S+E+D)
    return S-dS+EL+DL+np.sum(ea*(1-1.6/(LN-.5)**2)*(1-b0))-rd,S+dS+E+D+np.sum(ea/(1-b0))+q*q/15.9/400000.**2+rd,(S,dS,E-EL,D-DL)
# ---------- forward part sigma of size tau>=tau1 : trial = heat-tapered numerical solution ----------
def geo(a,b,r): n=int(np.ceil(np.log(b/a)/np.log(r))); return a*(b/a)**(np.arange(n+1)/n)
class III:
    def __init__(s,o,e3,J0,N3,s1=.999,H0=.05,nc=301):
        s.o,s.J0,s.K=o,J0,N3; n=N3+2; s.L=L=np.arange(n*1.); s.lam=lam=L*(L+1); s.e3=np.zeros(n); m=min(n,len(e3)); s.e3[:m]=e3[:m]; s.e3[1::2]=0; s.le=np.arange(2,N3+1,2); s.lo=np.arange(3,n,2); s.nc=nc
        s.om0=s.e3@(1-o['Pl'][:n])
        # s cells : y=1-s
        ys=np.r_[0,geo(2e-9,1-s1,1.04)]; n1=len(ys); R=np.empty((n,n1)); R[0]=0; R[1]=1
        for l in range(1,n-1): R[l+1]=((2*l+1)*((1-ys)*R[l]+1)-l*R[l-1])/(l+1)
        h=np.diff(ys); sl=np.minimum(h*h/8*np.abs(lam*(lam-2)*(lam-6))[:,None]/144,h/2*np.abs(lam*(lam-2))[:,None]/16)+(.55*UU*lam*(L+2)**2)[:,None]
        lo=np.maximum(np.minimum(R[:,:-1],R[:,1:])-sl,0); hi=np.minimum(np.maximum(R[:,:-1],R[:,1:])+sl,lam[:,None]/2)
        t=1-ys[1:-1]; B=np.minimum(1,np.sqrt(2/(np.pi*(L+.5)))[:,None]/((1-t)*(1+t))**.25); lo[1:,1:]=np.maximum(lo[1:,1:],(1-B[1:])/ys[2:]); s.Rlo,s.Rhi=lo[s.lo].T,hi[s.le].T
        # far t cells
        ta,te=tcells(TC,H0,s1,2.); lo,hi,bt,_=rcells(ta,te,n-1,None); a,b=lo@s.e3,hi@s.e3; f=np.where(ta<-.5,.05*s.om0,0); a,b=np.maximum(a,f),np.maximum(b,f); P=0
        # sharper values: ends of the cell plus second order term
        s.fo=(lo,hi,a,b); s.farA=lo[:,s.lo]*(s.om0/b)[:,None]; s.ta,s.te=ta,te; assert N3>=800; s.tf=(s.om0/a*(1+bt[:,-1]),b/s.om0/np.maximum(1-bt[:,-1],.35))   # factors of the rows beyond K, far cells
        # near cells
        s.hn=H0/nc; tn=TC-H0+s.hn*(2*np.arange(nc)+1); P=leg(n-1,tn).T; d=1-tn**2; P1=np.zeros_like(P); P1[:,1:]=L[1:]*(P[:,:-1]-tn[:,None]*P[:,1:])/d[:,None]; b0,b1,b2=bern(L,abs(TC)+H0); rc=1-P; e=s.e3
        om=rc@e; o1=-P1@e; o2=b2@e; hn=s.hn; omin=om.min()-abs(o1).max()*hn-o2*hn**2; q=s.om0/om; q1=-q*o1/om; O1=abs(o1).max()+o2*hn; q2b=s.om0*(2*O1**2/omin**3+o2/omin**2); qb=s.om0/omin; q1b=qb*O1/omin
        s.nE=(q[:,None]*rc)[:,s.le]; s.nE1=(q1[:,None]*rc-q[:,None]*P1)[:,s.le]; s.nE2=(q2b*(1+b0)+2*q1b*b1+qb*b2)[s.le]
        s.nA=(q[:,None]*rc)[:,s.lo]; s.nA1=(q1[:,None]*rc-q[:,None]*P1)[:,s.lo]; s.A1b=(b1*qb+(1+b0)*q1b)[s.lo]; s.A2b=(b2*qb+2*b1*q1b+(1+b0)*q2b)[s.lo]
        p0=rec(L,d.min()); p1=2.1*L*p0/d.min()+8*UU*b1; s.pr=(1.1*qb*p0[s.le],qb*p0[s.lo]*1.1,1.1*qb*p1[s.le]+2*q1b*p0[s.le],1.1*qb*p1[s.lo]+2*q1b*p0[s.lo]); s.tn=(qb*(1+b0[-1]),(om.max()+O1*hn)/s.om0/(1-b0[-1]))
        s.amin=np.maximum((rc-b1*hn-p0).min(0),1-b0)[s.lo]*(s.om0/(om.max()+O1*hn)); assert s.amin.min()>.1
    def trial(s,th):
        o=s.o; N=int(o['N']); n=s.K+2; m=np.exp(-th*s.lam); m[s.K+1:]=0; LT=np.arange(s.K+1,s.K+90001.); lt=LT*(LT+1); tl=np.zeros(3); full=s.K>.955*N; b=quint(N)*o['b0']; q=float(o['q']); sq=np.sqrt(2*s.L+1); g=np.r_[0,gam(np.arange(1,n+2.))]
        c=np.zeros(n); c[s.le]=m[s.le]*b[s.le]; h20=b[2]; c[0]=b[0]-q/2+2/sqrt(5)*(1-m[2])*h20; S=sum(surf(c,np.where(s.L%2==0,m*(o['bE'][:n]+o['tq'][:n]),0),s.K))
        e=(m*o['h0q'][:n])**2; e=e[s.le]*(1+1e-12)
        l=s.lo; mp=np.r_[m,0,0]; A,B=g[l]*mp[l-1],g[l+1]*mp[l+1]; xx,xe,xc,xce=[np.r_[o[k][:n+3]] for k in('xx','xxE','xc','xcE')]
        d=A*A*(xx+xe)[l-1]+B*B*(xx+xe)[l+1]+2*A*B*(xc+xce)[l]; 
        if full:   # rows beyond K involve only the explicit part -q eps
            et=(2*LT+1)/(16*(LT-.5)**2*(LT+1.5)**2); mt=lambda L_:np.exp(-th*L_*(L_+1)); ev=LT%2==0; e1=1/np.sqrt(2*(2*LT-1)); gm=.5*(1+1/LT**2)
            r_=q*(mt(LT)*np.sqrt(et)+gm*(np.abs(mt(LT-1)-mt(LT))+np.abs(mt(LT+1)-mt(LT)))*e1); r_[0]+=q*o['dE1'][s.K]*mt(s.K); z=q*q*mt(LT)**2*et; tl=np.array([np.sum(z[ev]),np.sum(r_[~ev]**2),np.sum(z[ev]*lt[ev]/2)]); assert mt(LT[-1])**2<1e-300; d[-1]=0
        return S,e,np.maximum(d,0)*(1+1e-12),tl
    def check(s,tau,c,tr):    # upper bound of F-J0 for rho_t+tau*(1-P(s))/(1-s), depth scale 1/(1+c tau); tau=inf: rho=0
        S,e,d,tl=tr; es=s.Rhi@e; p=1e-12     # p: rounding of sums with fewer than 1e4 terms, 1e4*UU times the sum of the absolute values
        if np.isinf(tau): assert tl.max()==0 and S+es.max()/c+c*d.sum()/s.Rlo.min()<100; p=1e-10; return np.max(S+es/c+(d*c)@(1/s.Rlo.T)-s.J0)+p,'inf'
        big=S+max(1,tau)*es.max()/(1+c*tau)+(1+c*tau)*d.sum()/min(s.farA.min(),s.amin.min()); assert big<100; p=max(p,1.2e-12*big); cv=1+c*tau; pf=(tl[0]*s.tf[0]+cv*tl[1]*s.tf[1]+tl[2]*min(tau,1/c)).max(); pn=tl[0]*s.tn[0]+cv*tl[1]*s.tn[1]+tl[2]*min(tau,1/c)
        lb=1/(1+c*tau); lo,hi,a,b=s.fo; de=e-s.e3[s.le]; Ef=s.om0*(1+hi[:,s.le]@np.maximum(de,0)/a+lo[:,s.le]@np.minimum(de,0)/b); lam=lb; best=(-1,''); nE,nE1,nE2=s.nE@e,s.nE1@e,s.nE2@e; F=[]; Nn=[]; hn=s.hn; dl=d/lb
        for i in range(len(es)):
            r=tau*s.Rlo[i]; X=dl@(1/(s.farA+r)).T; F.append(np.max(S+lb*(Ef+tau*es[i])+X-s.J0))
            Y=1/(s.nA+r); D0=Y@dl; D1=-(s.nA1*Y*Y)@dl; xm=1/(s.amin+r); D2=dl@(2*s.A1b**2*xm**3+s.A2b*xm**2); Nn.append(np.max(S+lb*(nE+tau*es[i])+D0-s.J0+hn*np.abs(lb*nE1+D1)+hn**2/2*(lb*nE2+D2)))
        im=1/(s.amin+tau*s.Rlo.min(0)); pn+=s.pr[0]@e+(s.pr[1]*im**2)@dl*1.01+hn*(s.pr[2]@e+(s.pr[3]*im**2+2*s.pr[1]*s.A1b*im**3)@dl)     # rounding of P_l, P_l' on the near cells
        return mx((mx(F)+pf,mx(Nn)+pn))+p,'far %.4f near %.4f'%(mx(F)/min(tau,1),mx(Nn)/min(tau,1))
# ====================================== the claims ======================================
TAU1=7e-7; XT=1.12e-5; J0=0.0152580615; J1=0.0152580617; S1=.999
OK={}
ru=lambda x,k: '%.*f'%(k,np.ceil(float(x)*10.**k+1e-6)/10.**k)      # decimal rounded up
rd_=lambda x,k: '%.*f'%(k,np.floor(float(x)*10.**k-1e-6)/10.**k)     # decimal rounded down
mx=lambda v:float(np.max(np.asarray(v,float)))      # maximum in which a NaN stays a NaN, so that every test 'mx(..)<0' then fails
def claim(n,ok,txt): OK[n]=OK.get(n,True) and bool(ok); print('CLAIM %d: %s  %s'%(n,'PASS' if ok else 'FAIL',txt),flush=True)
def local():
    c=local_constants(); g,gd=gmin(); f=lambda x:float(np.ceil(float(x)*1e5+1)/1e5)
    for k in ('q2','g','w2','t','c1','C','d2','gpsi','cq'): CL[k]=f(c[k])
    CL['c1']=f(c['c1']+1.3e-3*c['cqp']); k4=(1-1600*1.001*TAU1)**-.25     # (1-mu^2)^(-1/4) for |mu|<=40 sqrt(tau)
    CL['L1d']=f(c['L1d']*k4); CL['L1w']=f(c['L1w']*k4); CL['L1F']=f(c['L1F']*k4+(1.001*TAU1)**.25*(.25*sqrt(c['ce'])*.3057+.5*CL['cq']*.8473)); CL['gmin']=float(np.floor(g*(1-2e-3)*1e5)/1e5); CL['N1']=f(gd['N1']); CL['a']=P_LOC[0]
    CL['Q']=CL['q2']+CL['g']+CL['w2']+CL['t']-CL['gmin']; return CL
def lawscan(T,plan,ncheck=None):
    w=-9.; rows=[]
    for ta,tb,thc,c in plan:
        th=thc*min(1,ta if np.isinf(tb) else sqrt(ta*tb)); tr=T.trial(th); v=[T.check(z,c,tr)[0]/min(z,1) for z in (ta,tb)]; rows.append((ta,tb,mx(v))); w=mx((w,mx(v)))
    return w,rows
PLAN=((5900,401,((7e-7,3e-6,.05,5.),)),(3600,201,((3e-6,1.2e-5,.05,5.),)),(2000,201,((1.2e-5,6e-5,.05,5.),)),(1200,201,((6e-5,4e-4,.05,5.),(4e-4,3e-3,.05,5.),(3e-3,2e-2,.05,5.))),(800,201,((2e-2,8e-2,.05,5.),(.08,.2,.03,5.2),(.2,.4,.03,5.),(.4,.8,.03,4.),(.8,1.5,.03,3.6),(1.5,6.,.03,3.6),(6.,INF,.03,3.6))))
def partIII(o,e3,J,plan=PLAN):
    w=-9.; edges=[]
    for K,nc,pl in plan:
        T=III(o,e3,J,K,S1,nc=nc); a,rows=lawscan(T,pl); w=mx((w,a)); edges+=rows; tick('large forward part, K=%d: '%K+', '.join('[%.1e,%.1e] %.4f'%r for r in rows))
    return w,edges
def partIV(o,r,e3,x,ratio=1.03,tlast=1e-10):
    s=IV(o,r,e3,x); s.near(); W=s.W(1-S1).max(); he=np.r_[0,np.geomspace(1e-8,.0299,250)]; cc=np.array([s.curv(h) for h in he[1:]]); s.cc=cc; out=[]; tb=1.001*TAU1
    while tb>1e-15:
        ta=tb/ratio if tb>tlast else 0.; B=s.base(tb,W); pr=s.pair(ta,tb); out.append((tb,B+pr,s.nearmax(ta,tb,B+pr,he,cc,ta==0.).max())); tb=ta if ta>0 else 0.
    s.base(1.001*TAU1,W); s.he=he; ta,te=tcells(TC,.0295,S1); F=s.farmax(1.001*TAU1,ta,te); return s,W,np.array(out),F
def main():
    np.seterr(invalid='raise',divide='raise',over='raise')      # no infinity or NaN can enter silently
    c=local(); tick('local constants '+str({k:round(v,5) for k,v in c.items()})); claim(1,c['Q']<.0100 and c['gmin']>.0400-1e-9 and c['c1']<1.41 and c['C']<.38,'local forward layer: q2+g+w2+t-gmin <= %s, gmin >= %s'%(ru(c['Q'],5),rd_(c['gmin'],5)))
    N=6000; o=raw(N); e3=o['h0q'][:1401]**2; r=LL(o,XT); tick('a posteriori constants: Z %.3g, Y %.3g, G %.3g, d %.3g, kappa %.3f'%tuple(r[k] for k in('Z','Y','G2','d','kap')))
    lo,Fu,parts=Jupper(o); lo-=r['gap']; sl=slope(o); s0=IV(o,dict(r,Z=0.,xk=0.,d=0.,G2=0.),e3,0.); s0.near(); c0=s0.curv(.001); cz=s0.curv(.0299)
    tick('F(trial) in [%.14f, %.14f], surface term error %.1e, norm errors %.1e and %.1e, gap %.1e'%(lo+r['gap'],Fu,parts[1],parts[2],parts[3],r['gap']))
    ta,te=tcells(TC,.0295,S1); fl=s0.farmax(0.,ta,te,Dh=o['Dhat']).max(); l=s0.L; b0,b1,b2=bern(l,abs(TC)+.03); k=s0.kH; od=(l%2==1)&(l>1); v0,v1,v2=s0.vm; al=(s0.r0*s0.hh)**2
    ex=np.sum(np.where(od,np.maximum(abs(o['Dhat']-al),abs(o['DhatL']-al))*(v0*(b2/k**2+2*b1**2/k**3)+2*v1*b1/k**2+v2/k),0))/2; c0-=ex; cz-=ex; hi=Fu+sl[0]**2/(4*c0); xn=(sl[0]+sqrt(sl[0]**2+4*c0*r['gap']))/(2*c0)
    loc=cz>0 and sl[0]*.001-cz*1e-6+r['gap']<0 and sl[0]<2*cz*.001 and fl+r['gap']+1e-11<0
    tick('localisation: slope %.2g, curvature/2 %.4f (near), %.4f (|t-tc|<.0299), far part %.2g, residual correction %.1e'%(sl[0],c0,cz,fl,ex))
    claim(2,lo>J0 and hi<J1 and xn<XT and loc,'J(delta_tc) >= %s > J0, max J(delta_t) <= %s < J1, curvature >= %s, |t0-tc| <= %se-5 near tc'%(rd_(lo,13),ru(hi,13),rd_(2*c0,4),ru(xn*1e5,2)))
    w,rows=partIII(o,e3,J0); cov=rows[0][0]<=TAU1 and np.isinf(rows[-1][1]) and all(a[1]>=b[0] for a,b in zip(rows[:-1],rows[1:]))
    claim(3,w<0 and cov,'forward part tau in [%.0e,inf]: (F-J0)/min(tau,1) <= %s'%(TAU1,ru(w,5)))
    s,W,out,far=partIV(o,r,e3,XT); fm=(far[:,0]+far[:,1]).max(); tick('small forward part: W <= %.5f, %d tau cells, %d far cells'%(W,len(out),len(far)))
    claim(4,out[:,2].max()<0 and out[:,1].max()<0 and fm<0 and far[:,0].max()<0,'forward part 0<tau<=%.0e: near t0 (F-J*)/tau <= %s, away from t0 F-J* <= %se-6, tau=0 away from t0 <= %se-6'%(TAU1,ru(out[:,2].max(),5),ru(fm*1e6,2),ru(far[:,0].max()*1e6,2)))
    claim(5,all(OK.get(i,False) for i in (1,2,3,4)),'inf over all laws = min over point masses, min in [%.10f, %.10f], minimiser t0 with |t0-(%.10f)| <= %.3g'%(.75-3*J1,.75-3*J0,TC,XT))
    # negative controls: each modified statement is false and must be rejected by the same code
    T=III(o,e3,J0,800,S1,nc=201); n2,_=lawscan(T,((1e-9,2e-9,.05,5.),)); sv=CL['gmin']; CL['gmin']=0.; n3=partIV(o,r,e3,XT)[2][:,2].max(); CL['gmin']=sv
    claim(6,n2>0 and n3>0,'negative controls rejected: large-tau test used at tau=1e-9 gives %.3g > 0, small-tau test without the gain gmin gives %.3g > 0'%(n2,n3))
    tick('done'); sys.exit(0 if all(OK.values()) and len(OK)==6 else 1)
if __name__=='__main__': main()
