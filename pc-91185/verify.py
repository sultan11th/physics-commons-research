"""verify.py: finite checks behind the theorem lim M(e)/log P = 3/(4 sqrt 2).

Usage: python3 -I verify.py [number of processes, default 1]
Needs numpy and mpmath (scipy is not needed). Every quantity that enters the proof is an enclosure with outward rounding:
 * midpoint-radius ("ball") arithmetic with explicit rounding terms for the orbit integrator (with a proved Taylor
   remainder), for the tail bound, for the final differences and for the upper sums of Section 8,
 * mpmath interval arithmetic for the scalar inequalities of Section 8,
 * decimal and rational constants are enclosed from exact fractions.
Plain floating point is used to propose step sizes and parameters, in the a priori discs of Section 9.1 and in the bisection
for the curve of Section 8.2 (both with explicit slack far above the rounding errors), and in the consistency check of Claim 2.
The program checks the finite inputs of the limit theorem. It does not prove the theorem. The proof is in proof.md.
Section numbers refer to proof.md."""
import numpy as np, math, sys, time
import mpmath as mp
from fractions import Fraction as Fr
T_START=time.time()
# ---------------------------------------------------------------- ball arithmetic and the orbit integrator (Section 9)
U=2.0**-53; UP=1+2.0**-48; TINY=1e-290
class Ball:
    __slots__=("m","r")
    def __init__(s,m,r=None):
        s.m=np.asarray(m,float); s.r=np.zeros_like(s.m) if r is None else np.asarray(r,float)
    def __add__(a,b):
        b=ball(b); m=a.m+b.m; return Ball(m,(a.r+b.r+U*np.abs(m))*UP+TINY)
    __radd__=__add__
    def __neg__(a): return Ball(-a.m,a.r)
    def __sub__(a,b): return a+(-ball(b))
    def __rsub__(a,b): return ball(b)+(-a)
    def __mul__(a,b):
        b=ball(b); m=a.m*b.m
        return Ball(m,(np.abs(a.m)*b.r+a.r*np.abs(b.m)+a.r*b.r+U*np.abs(m))*UP+TINY)
    __rmul__=__mul__
    def inv(a):
        lo=np.abs(a.m)-a.r*UP; assert np.all(lo>0)
        m=1/a.m; return Ball(m,(a.r/(np.abs(a.m)*lo)+2*U*np.abs(m))*UP*UP+TINY)
    def __truediv__(a,b): return a*ball(b).inv()
    def __rtruediv__(a,b): return ball(b)*a.inv()
    def hi(a): return (a.m+a.r)+np.abs(a.m)*4*U+a.r*4*U+TINY
    def lo(a): return (a.m-a.r)-np.abs(a.m)*4*U-a.r*4*U-TINY
    def mag(a): return (np.abs(a.m)+a.r)*UP+TINY
    def __getitem__(a,i): return Ball(a.m[i],a.r[i])
def ball(x): return x if isinstance(x,Ball) else Ball(x)
def up(x):
    """float upper bound of a nonnegative Fraction"""
    y=float(x)
    while Fr(y)<x: y=math.nextafter(y,math.inf)
    return y
def frac(p,q=1):
    """ball that contains the exact rational p/q (p, q integers, Fractions or decimal strings)"""
    x=Fr(p)/Fr(q); m=float(x); return Ball(m,up(abs(x-Fr(m))))
def bsqrt(a):
    """|sqrt(x)-sqrt(m)| <= |x-m|/sqrt(m)"""
    assert np.all(a.m>0) and np.all(a.lo()>=0); m=np.sqrt(a.m); return Ball(m,(a.r/m+2*U*m)*UP*UP+TINY)
def bexp_up(a):
    """upper bound of exp on balls in [0,1]: exp(x) <= (1-x/64)^(-64)"""
    y=(1.0-a*(1/64)).inv()
    for _ in range(6): y=y*y
    return y
def bsum(a):
    return Ball(a.m.sum(),(a.r.sum()+(a.m.size+3)*U*np.abs(a.m).sum())*(1+2.0**-40)+TINY)
def sqrtb(n):
    m=math.sqrt(n); return Ball(m,2*U*m*UP)
SQ2=sqrtb(2.0)
# pi/2 = PA+PB with |error|<2^-100; PA has 33 bits so k*PA is exact for |k|<2^20
PA=float(np.round(math.pi/2*2**32)/2**32); 
PI_LO=Fr(31415926535897932384626433832795028841,10**37); PI_HI=PI_LO+Fr(1,10**37)
PBm=float(PI_LO/2-Fr(PA)); PB=Ball(PBm,float(max(abs(PI_LO/2-Fr(PA)-Fr(PBm)),abs(PI_HI/2-Fr(PA)-Fr(PBm))))*UP)
def sincos(x):
    k=np.round(x.m/(math.pi/2)); assert np.all(np.abs(k)<2**19)
    t=x.m-k*PA                    # k*PA exact, difference rounded once
    y=Ball(t,U*np.abs(t)*UP+TINY)-Ball(k)*PB
    y2=y*y; s=ball(0.0);c=ball(0.0)
    for n in range(12,-1,-1):
        c=c*y2*(-1.0) if n<12 else c
        s=s*y2*(-1.0) if n<12 else s
        c=c+frac(1,math.factorial(2*n)); s=s+frac(1,math.factorial(2*n+1))
    s=s*y
    a=y.mag(); assert np.all(a<0.8)
    e=1e-27  # (0.8)^26/26! < 1e-27 bounds both alternating tails
    s=Ball(s.m,s.r+e);c=Ball(c.m,c.r+e)
    q=np.mod(k,4)
    sm=np.select([q==0,q==1,q==2],[s.m,c.m,-s.m],-c.m); sr=np.where(np.mod(q,2)==0,s.r,c.r)
    cm=np.select([q==0,q==1,q==2],[c.m,-s.m,-c.m],s.m); cr=np.where(np.mod(q,2)==0,c.r,s.r)
    rr=x.r*UP
    return Ball(sm,(sr+rr)*UP),Ball(cm,(cr+rr)*UP)
def conv(am,ar,bm,br,k):
    # ball for sum_{i=0}^k a_i b_{k-i}, arrays of shape (order, batch)
    A=am[:k+1];B=bm[k::-1] if k<bm.shape[0] else None
    Ar=ar[:k+1];Br=br[k::-1]
    m=(A*B).sum(0); aA=np.abs(A);aB=np.abs(B)
    r=(aA*Br+Ar*(aB+Br)).sum(0)+(k+3)*U*(aA*aB).sum(0)
    return Ball(m,r*(1+2.0**-44)+TINY)
G=frac(3,10)
def coeff_series(D,h,K):
    """Taylor coefficients in tau (D+h tau) of q1=sqrt2(1+D^2), Gc=sqrt2 g C/(1+D^2)^4, Gs"""
    d=Ball(np.array([D]));hh=float(h)
    def poly(c):   # Taylor shift of integer polynomial c (low to high), exact in Fractions
        n=len(c);F=Fr(D);H=Fr(h);out=[]
        for j in range(n):
            out.append(sum(Fr(c[i]*math.comb(i,j))*F**(i-j) for i in range(j,n))*H**j)
        m=np.zeros((K,1));r=np.zeros((K,1))
        for j,v in enumerate(out):
            m[j,0]=float(v); r[j,0]=abs(float(v))*2*U+(0 if v==Fr(float(v)) else TINY)
        return m,r
    w=poly([1,0,1])
    inv=np.zeros((K,1)),np.zeros((K,1))
    w0=Ball(w[0][0],w[1][0]).inv(); inv[0][0]=w0.m;inv[1][0]=w0.r
    for k in range(1,K):
        t=ball(np.zeros(1))
        for j in (1,2):
            if k-j>=0: t=t+Ball(w[0][j],w[1][j])*Ball(inv[0][k-j],inv[1][k-j])
        t=-(t*w0); inv[0][k]=t.m;inv[1][k]=t.r
    def mul(a,b):
        m=np.zeros((K,1));r=np.zeros((K,1))
        for k in range(K):
            t=conv(a[0],a[1],b[0],b[1],k); m[k]=t.m;r[k]=t.r
        return m,r
    def scal(a,s):
        t=Ball(*a)*s; return t.m,t.r
    i2=mul(inv,inv);i4=mul(i2,i2)
    sg=SQ2*G
    return scal(w,SQ2),scal(mul(poly([1,0,-6,0,1]),i4),sg),scal(mul(poly([0,4,0,-4]),i4),sg)
def pick_step(D,pmax,frac_h):
    """largest R (over trial A) with verified a priori bounds on |D'-D|<=R"""
    rho=math.sqrt(1+D*D); best=None
    for A in (0.3,0.5,0.8,1.2,1.6,2.0,2.5):
        R=0.5*rho
        for _ in range(150):
            Bp=1.5*R*math.sqrt(2)*0.3*(rho+R)**4*(rho-R)**-8*math.cosh(2*A)
            ok = 1.0001*R*math.sqrt(2)*(rho+R)**2*(pmax+Bp)<A and R*R*4*0.3*1.001*(rho+R)**6*(rho-R)**-8*math.cosh(2*A)<0.9
            if ok: break
            R*=0.93
        if ok and (best is None or R>best[0]): best=(R,A,Bp)
    return best
def integrate(th0,y0,L=3.0,K=30,ratio=0.3,var=True):
    n=y0.m.shape[0]; D=0.0; th=th0; p=y0
    et=Ball(np.zeros(n)); pi=Ball(np.ones(n)); steps=0
    while D<L:
        R,A,Bp=pick_step(D,float(p.mag().max()),ratio)
        h=ratio*R; e=math.floor(math.log2(h)); h=math.floor(h/2.0**(e-4))*2.0**(e-4)
        # keep D on a dyadic grid
        if D+h>L: h=L-D
        q1,gc,gs=coeff_series(D,h,K)
        T=[np.zeros((K+1,n)) for _ in range(12)]
        tm,tr,pm,pr,cm,cr,sm,sr,em,er,vm,vr=T
        s,c=sincos(th*2.0)
        tm[0],tr[0]=th.m,th.r;pm[0],pr[0]=p.m,p.r;cm[0],cr[0]=c.m,c.r;sm[0],sr[0]=s.m,s.r
        em[0],er[0]=et.m,et.r;vm[0],vr[0]=pi.m,pi.r
        um=np.zeros((K+1,n));ur=np.zeros((K+1,n))   # (j+1) * coefficient of 2 theta
        def sc(a,b,k): # scalar series times batch series
            return conv(a[0],a[1],b[0],b[1],k)
        for k in range(K):
            f=ball(h)/ball(float(k+1))
            k3=min(k,2)
            # q1 has degree 2
            t=Ball(np.zeros(n))
            for i in range(k3+1): t=t+Ball(q1[0][i],q1[1][i])*Ball(pm[k-i],pr[k-i])
            x=t*f; tm[k+1],tr[k+1]=x.m,x.r
            x2=t*(2*h) ; um[k],ur[k]=x2.m,x2.r
            g1=sc(gs,(cm,cr),k)-sc(gc,(sm,sr),k); x=g1*f; pm[k+1],pr[k+1]=x.m,x.r
            j=ball(1.0)/ball(float(k+1))
            x=-(conv(um,ur,sm,sr,k)*j); y=conv(um,ur,cm,cr,k)*j
            if var:
                t=Ball(np.zeros(n))
                for i in range(k3+1): t=t+Ball(q1[0][i],q1[1][i])*Ball(vm[k-i],vr[k-i])
                z=t*f; em[k+1],er[k+1]=z.m,z.r
                w=(sc(gs,(sm,sr),k)+sc(gc,(cm,cr),k))*(-2.0)
                if k==0: wm=np.zeros((K,n));wr=np.zeros((K,n))
                wm[k],wr[k]=w.m,w.r
                z=conv(wm,wr,em,er,k)*f; vm[k+1],vr[k+1]=z.m,z.r
            cm[k+1],cr[k+1]=x.m,x.r; sm[k+1],sr[k+1]=y.m,y.r
        q=h/R*1.0001; rem=q**(K+1)/(1-q)*1.001
        def fin(m,r,bound):
            mm=m.sum(0); return Ball(mm,(r.sum(0)+(K+2)*U*np.abs(m).sum(0)+bound*rem)*(1+2.0**-44)+TINY)
        th=fin(tm,tr,A); p=fin(pm,pr,Bp)
        if var:
            rho=math.sqrt(1+D*D)
            a1=1.0001*math.sqrt(2)*(rho+R)**2; a2=1.0001*2*math.sqrt(2)*0.3*(rho+R)**4*(rho-R)**-8*math.cosh(2*A)
            E0=np.abs(em[0])+er[0];P0=np.abs(vm[0])+vr[0]; den=1-R*R*a1*a2; assert den>0.05
            # B'=R a2 (E0+A'), A'=R a1 (P0+B')
            Ap=1.001*(R*a1*P0+R*R*a1*a2*E0)/den; Bv=1.001*R*a2*(E0+Ap)
            et=fin(em,er,Ap);pi=fin(vm,vr,Bv)
        assert Fr(D)+Fr(h)==Fr(D+h)      # the grid is exact
        D+=h; steps+=1
    return th,p,et,pi,steps
# ---------------------------------------------------------------- outgoing spin and kicks (Section 9)
TH0=0.78515625   # dyadic, close to pi/4
D_END=3.0
EXP_HALF=bexp_up(ball(0.5))   # upper bound of e^(2 d0), d0=1/4
def tail(th,p):
    """enclosure of the outgoing spin of an orbit with state (th,p) at D=3 (balls)"""
    kap=0.005
    w=Ball(p.m,(p.r+kap)*UP); wl=w.lo(); assert np.all(wl>0.15)
    s,c=sincos(th*2.0)
    A=(c*28.0-s*96.0)*frac(1,10**5)*G/(w*2.0)
    iw=ball(wl).inv()
    lin=frac("0.3")/4*iw*iw*frac("3.4e-4")
    lam=frac("0.0375")*iw; E2=EXP_HALF
    B=E2*lam*frac("0.0794"); ex=bexp_up(B*4.0)
    assert np.all((B*2.0+ex*B*B*8.0).hi()<0.25)
    b0=E2*lam*frac("4.54"); rho=ex*b0*b0*4.0*frac("8.0e-6")
    err=(lin+rho*2.0).hi()
    assert np.all((ball(A.mag())+ball(err)).hi()<kap)
    F=p-A; return Ball(F.m,(F.r+err)*UP), A, err
def batch(a):
    lo,hi,n=a
    e=np.linspace(lo,hi,n+1); c=(e[1:]+e[:-1])/2; r=np.maximum(e[1:]-c,c-e[:-1])*(1+1e-12)
    t0=np.concatenate([np.full(n,-TH0),np.full(n,TH0)])
    y=np.concatenate([c,c]);rr=np.concatenate([r,r])
    _,pc,_,_,st=integrate(Ball(t0),Ball(y),var=False)
    tb,pb,_,pi,_=integrate(Ball(t0),Ball(y,rr),var=True)
    # difference of the spins at D=3: mean value form
    dc=pc[:n]-pc[n:]; dp=pi[:n]-pi[n:]
    Fb,A,err=tail(tb,pb)
    dA=A[:n]-A[n:]
    low=(dc-dA-ball(dp.mag())*ball(r)-ball(err[:n])-ball(err[n:])).lo()
    return lo,hi,n,st,float((low/dc.m).min()),float(low.min())
def single(th,y):
    a,p,_,_,_=integrate(Ball(np.array([th])),Ball(np.array([y])),var=False)
    return tail(a,p)[0]
def plan(y_end):
    out=[];y=0.2
    edges=[0.2,0.3,0.5,1,2]+[2+0.5*k for k in range(1,13)]+[y_end]
    for a,b in zip(edges[:-1],edges[1:]):
        gb=min(.12,8*max(b,.5)**1.5*2.0*math.exp(-1.8856*b))
        if a<0.6: gb={0.2:.12,0.3:.2,0.5:.38}[a]
        dl=min(.004,0.45*math.sqrt(gb/90))
        n=max(4,int(math.ceil((b-a)/(2*dl))))
        while n>0:   # split in chunks
            k=max(1,round(n/400)); 
            g=[a+(b-a)*i/k for i in range(k+1)]; g[-1]=b
            out+= [(g[i],g[i+1],-(-n//k)) for i in range(k)]; break
    return out
# ---------------------------------------------------------------- explicit bounds for w>=8 (Section 8)
# (plain floats here, used to propose parameters. The checked inequalities use IV further down.)
g=0.3; UPR=1+1e-9; S2=math.sqrt(2); sp=math.sqrt(math.pi); W0=8.0; CC=3.0; SIG=2*S2/3
J=lambda p: sp*math.gamma((p-1)/2)/math.gamma(p/2)/2*UPR
H=lambda p: 1/(p-2)
XG=np.concatenate([[0.0],np.geomspace(1e-5,.05,150),np.linspace(.05,3,900)[1:],np.geomspace(3,50,250)[1:]])
def vb(kap,x,side):
    """rigorous lower (side=-1) or upper (side=+1) bound for the root v in [0,1] of v(1+x^2)-v^3/3=kap"""
    t=kap+side*1e-13*(1+x*x); lo=np.zeros_like(x);hi=np.ones_like(x)
    for _ in range(55):
        m=(lo+hi)/2; b=m*(1+x*x)-m**3/3<t; lo=np.where(b,m,lo);hi=np.where(b,hi,m)
    return lo if side<0 else hi
def curve(k0,k1):
    """upper bounds, for every level kap in [k0,k1], of Kbar, V2=2V(a) at the end point, L=int h^-4|dD|"""
    x=XG; vl=vb(k0,x,-1); vu=vb(k1,x,1)
    a,b=x[:-1],x[1:]              # |x| runs over [a,b]; v decreases in |x|
    v0=vl[1:]; v1=vu[:-1]         # v in [v0,v1] on the cell
    A,B_,V0,V1=ball(a),ball(b),ball(v0),ball(v1)
    h2=A*A+(V0+1.0)*(V0+1.0); q=bsqrt(B_*B_+(V1+2.0)*(V1+2.0))/3.0
    e0=4.0-V0*6.0; e1=4.0-V1*6.0
    l=bsqrt(ball(np.maximum((e0*e0).hi(),(e1*e1).hi()))+B_*B_*36.0)
    den=(1.0+A*A-V1*V1).lo(); good=den>1e-9
    sl=ball(np.where(good,np.minimum(1.0,(B_*V1*2.0/ball(np.where(good,den,1.0))).hi()),1.0))
    dl=bsqrt(1.0+sl*sl)*(B_-A)
    h4=(h2*h2).inv(); h6=h4*h2.inv(); X=50.0; X3=(ball(X)*X*X).inv()/3.0
    K=SQ2*2.0*(bsum(q*l*h6*dl)+SQ2*14.0*X3)
    L=bsum(h4*dl)+SQ2*X3
    V=None
    if v1.max()<1: V=float((bsum(l*h6*(A*A+(1.0-V1)*(1.0-V1)).inv()*dl)*2.0+SQ2*14.0*X3*X3*1.5).hi())
    return float(K.hi()),V,float(L.hi())
k1=1+3*J(3.5);k2=.135*(1+3*J(2.5))
def plus(w,e):
    C=g/8/w*2**.25
    return [UPR*z for z in (C*((J(2.5)+3*H(3.5))*e**-1.5+.135*(J(1.5)+3*H(2.5))*e**-.5),
      C*C*(k1**2*e**-3*H(5)+2*k1*k2*e**-2*H(4)+k2**2*e**-1*H(3)),
      C*(k1*e**-1.5*(2/3)**.5*(5/3)**-1.25+k2*e**-.5*2**.5*3**-.75),
      C*C*(k1**2*e**-4*J(5)+2*k1*k2*e**-3*J(4)+k2**2*e**-2*J(3)),
      C*(k1*e**-2.5+k2*e**-1.5))]
# ---- the same formulas in interval arithmetic. The float versions below only propose parameters (d0,mu).
IV=mp.iv; IV.prec=80
def agm(a,b):
    """encloses the arithmetic-geometric mean, a>=b>0: it lies between the two iterates"""
    for _ in range(7): a,b=(a+b)/2,IV.sqrt(a*b)
    return IV.mpf([min(a.a,b.a),max(a.b,b.b)])
iS2=IV.sqrt(2); iG=IV.mpf(3)/10; iPI=IV.pi
GA14=IV.sqrt((2*iPI)*IV.sqrt(2*iPI)/agm(iS2,IV.mpf(1))); GA34=iPI*iS2/GA14   # Gamma(1/4), Gamma(3/4)
iJ={3:IV.sqrt(iPI)/2*GA14/GA34, 5:IV.sqrt(iPI)/2*GA34/(GA14/4), 7:IV.sqrt(iPI)/2*(GA14/4)/(GA34*3/4)}   # J_{3/2}, J_{5/2}, J_{7/2}
ik1=1+3*iJ[7]; ik2=IV.mpf(27)/200*(1+3*iJ[5])
iu1=IV.sqrt(IV.mpf(2)/3)/(IV.mpf(5)/3*IV.sqrt(IV.sqrt(IV.mpf(5)/3))); iu2=iS2/IV.sqrt(3*IV.sqrt(IV.mpf(3)))   # sup u(1+u^2)^(-5/4), sup u(1+u^2)^(-3/4)
iBa=iJ[5]+2; iBb=IV.mpf(27)/200*(iJ[3]+6)
def iplus(w,e):
    C=iG/8/w*IV.sqrt(iS2); se=IV.sqrt(e)
    return [C*(iBa/(e*se)+iBb/se), C*C*(ik1**2/(3*e**3)+ik1*ik2/e**2+ik2**2/e), C*(ik1*iu1/(e*se)+ik2*iu2/se),
            C*C*(ik1**2*2/3/e**4+2*ik1*ik2*iPI/4/e**3+ik2**2/e**2), C*(ik1/(e*e*se)+ik2/(e*se))]
def iloss(d,m,Bp,X1,xb,Bm):
    E=IV.exp(2*d); B=E*(m*Bp+Bm/m); X=E*E*(m*m*X1+2*xb*Bm+Bm*Bm/m/m); g4=4*IV.exp(4*B)
    return 2*B+2*g4*X, g4*X, g4
def up_iv(x): return math.nextafter(float(x.b),math.inf)
def check_loss(d,m,P,Bm):
    """upper bound of loss/width"""
    d,m=IV.mpf(float(d)),IV.mpf(float(m)); return up_iv(iloss(d,m,*P[:3],Bm)[0]/d)
def check_ratio(d,m,P,Bm,vm,w):
    """upper bound of 2|r_1|/|D_1|, or infinity when the existence condition fails"""
    d,m=IV.mpf(float(d)),IV.mpf(float(m)); ls,ir,g4=iloss(d,m,*P[:3],Bm)
    if not ls.b<d.a: return math.inf
    E=IV.exp(2*d); rho=g4*E*E*(m*m*P[3]+2*P[4]*Bm+vm*Bm/m/m)
    lam=2*iS2*w; sl=IV.sqrt(lam); D1=iG/4*iS2*(4*IV.sqrt(iPI)/3*lam*sl-iPI*lam/3-IV.sqrt(iPI)*sl/36)*IV.exp(IV.mpf(-2*CC))
    assert D1.a>0
    return up_iv(8*IV.exp(-6*(d-ls))*ir*(rho+E*vm/m)/(m*D1))
def loss(d0,mu,Bp,X1,xb,Bm):
    E=math.exp(2*d0);B=E*(mu*Bp+Bm/mu);X=E*E*(mu*mu*X1+2*xb*Bm+Bm*Bm/mu/mu);G=4*math.exp(4*B)
    return (2*B+2*G*X)*UPR,G*X*UPR,G
def ratio(d0,mu,P,Bm,vm,D1):
    Bp,X1,xb,S1,b0=P
    ls,ir,G=loss(d0,mu,Bp,X1,xb,Bm)
    if ls>=d0: return 9e9
    E=math.exp(2*d0);rho=G*E*E*(mu*mu*S1+2*b0*Bm+vm*Bm/mu/mu)
    return 2*4*math.exp(-6*(d0-ls))*ir*(rho+E*vm/mu)/(mu*D1)*UPR
def D1low(w):
    lam=2*S2*w
    return g/4*S2*(4*sp/3*lam**1.5-math.pi*lam/3-sp*lam**.5/36)*math.exp(-2*CC)/UPR
D0=np.linspace(.05,.6,23); MU=np.geomspace(.3,3,25)

def claim3(cc=3.0,report=True):
    """returns True when every inequality of Section 8 holds with s1 = sigma - cc/w"""
    global CC
    CC=cc; ok=True
    w0=IV.mpf(W0); cw=IV.mpf(CC)
    def pick(f,cands): return min(cands,key=lambda dm:f(*dm))
    es=np.linspace(CC/W0,SIG,41); worst=0
    for ea,eb in zip(es[:-1],es[1:]):
        K,_,_=curve(max(0,2/3-eb/S2-1e-12),2/3-ea/S2+1e-12); Bm=g/8/W0*K; P=plus(W0,ea); m0=math.sqrt(Bm/P[0])
        d,m=pick(lambda d,m:loss(d,m,*P[:3],Bm)[0]/d,[(d,m0) for d in D0])
        worst=max(worst,check_loss(d,m,iplus(w0,IV.mpf(float(ea))),iG/8/w0*IV.mpf(K)))
    a=worst; ok&=a<0.99
    K,_,_=curve(0,1e-12); P=plus(W0,SIG-1e-9); Bm=g/8/W0*K
    d,m=pick(lambda d,m:loss(d,m,*P[:3],Bm)[0]/d,[(d,1.0) for d in D0]); b=check_loss(d,m,iplus(w0,2*iS2/3),iG/8/w0*IV.mpf(K)); ok&=b<0.99
    grid=lambda m0:[(d,m0*m) for d in D0 for m in MU]
    ws=np.geomspace(W0,400,200); ws[0]=W0; ws[-1]=400.0; worst=0
    for wa,wb in zip(ws[:-1],ws[1:]):
        wa,wb=float(wa),float(wb)
        K,V,_=curve(2/3-CC/wa/S2-1e-12,2/3-CC/wb/S2+1e-12); P=plus(wb,CC/wb); Bm=g/8/wa*K; vm=g/8/wa*V; m0=math.sqrt(Bm/P[0])
        d,m=pick(lambda d,m:ratio(d,m,P,Bm,vm,D1low(wa)),grid(m0)); ia,ib=IV.mpf(wa),IV.mpf(wb)
        worst=max(worst,check_ratio(d,m,iplus(ib,cw/ib),iG/8/ia*IV.mpf(K),iG/8/ia*IV.mpf(V),ia))
    ok&=worst<0.99
    K,_,L=curve(2/3-CC/400/S2-1e-12,2/3); P=plus(400.0,CC/400); Bm=g/8/400*K; vm=g/4*S2*L; m0=math.sqrt(Bm/P[0]); i4=IV.mpf(400)
    d,m=pick(lambda d,m:ratio(d,m,P,Bm,vm,D1low(400.0)),grid(m0)); c=check_ratio(d,m,iplus(i4,cw/i4),iG/8/i4*IV.mpf(K),iG/4*iS2*IV.mpf(L),i4); ok&=c<0.99
    if report: print('  existence, lines 0<=s<=sigma-3/8 at w=8: worst loss/width %.4f, real line with weight 1: %.4f'%(a,b)); print('  2|r_1|/|D_1|: worst %.4f on 8<=w<=400, %.4f for all w>=400'%(worst,c))
    return bool(ok)
def first_order(w):
    lam=mp.mpf(2)*mp.sqrt(2)*w
    return mp.sqrt(2)*mp.exp(-2*lam/3)*(4*mp.sqrt(mp.pi)/3*lam**1.5-mp.pi*lam/3), mp.sqrt(2)*mp.exp(-2*lam/3)*mp.sqrt(mp.pi*lam)/36
def integral(w):
    """I(w) by quadrature on the line D = y + i/2 (not an enclosure, used in tests and in the consistency check only)"""
    lam=mp.mpf(2)*mp.sqrt(2)*w; h=mp.mpf(1)/2
    return mp.re(mp.sqrt(2)*mp.quad(lambda y:(1+1j*(y+1j*h))**-4*mp.exp(1j*lam*((y+1j*h)+(y+1j*h)**3/3)),list(range(-8,9))))
def tests():
    """enclosure functions against mpmath with 50 digits, and the pointwise inequalities on random points"""
    mp.mp.dps=50; rng=np.random.default_rng(1); ok=True
    xs=np.concatenate([rng.uniform(-600,600,1500),rng.uniform(-1,1,300)*10.0**rng.uniform(-300,0,300),[0.0,math.pi/4,math.pi/2,-math.pi,1e5]])
    rs=np.where(rng.random(xs.size)<.5,0,10.0**rng.uniform(-12,0,xs.size)); s,c=sincos(Ball(xs,rs))
    for x,r,a,b,cc,d in zip(xs,rs,s.m,s.r,c.m,c.r):
        for y in (mp.mpf(float(x)),mp.mpf(float(x))+mp.mpf(float(r)),mp.mpf(float(x))-mp.mpf(float(r))):
            ok&=bool(abs(mp.sin(y)-mp.mpf(float(a)))<=mp.mpf(float(b)) and abs(mp.cos(y)-mp.mpf(float(cc)))<=mp.mpf(float(d)))
    u=rng.normal(size=400)*10.0**rng.uniform(-20,20,400);v=rng.normal(size=400)*10.0**rng.uniform(-20,20,400);ru=abs(u)*10.0**rng.uniform(-17,-1,400);rv=abs(v)*10.0**rng.uniform(-17,-1,400)
    A,B=Ball(u,ru),Ball(v,rv)
    for name,Z,f in (('+',A+B,lambda p,q:p+q),('-',A-B,lambda p,q:p-q),('*',A*B,lambda p,q:p*q),('/',A/B,lambda p,q:p/q)):
        for i in range(400):
            for e1 in (-1,1):
                for e2 in (-1,1):
                    p=mp.mpf(float(u[i]))+e1*mp.mpf(float(ru[i]));q=mp.mpf(float(v[i]))+e2*mp.mpf(float(rv[i]))
                    ok&=bool(abs(f(p,q)-mp.mpf(float(Z.m[i])))<=mp.mpf(float(Z.r[i])))
    # pointwise bounds of Section 8 on random points of the half strip
    x=-10.0**rng.uniform(-6,3,200000);v=rng.random(200000); D=x+1j*v; t=S2*(D+D**3/3); m=(t.imag<SIG)&(t.imag>=0); D=D[m];t=t[m]
    dl=abs(D-1j);h=abs(1-1j*D);r=S2*dl**2*abs(2-1j*D)/3;  # exact factorisation of |t-i sigma|, no cancellation
    ab=dl**-5/h; dab=ab*abs(4-6j*D)/(dl*h)/(S2*dl*h); q=np.sqrt(1+.27*r); e=1+1e-12
    ok&=bool(np.all(ab<=2**.25*r**-2.5*q*e) and np.all(dab<=3*2**.25*r**-3.5*q*e))
    # polynomial inequality 1+.27 (sqrt2/3) h(h^2-4) >= ((h+1)/3)^3 for h>=2: sqrt2>7/5, derivatives at h=2
    k=Fr(27,100)*Fr(7,5)/3*Fr(101,100) # sqrt2 > 1.414 = 1.4*1.01
    ok&=(Fr(27,27)<=1 and Fr(9,9)<=k*8 and Fr(6,9)<=k*12 and Fr(2,9)<=k*6)
    # Section 8.5 (b): at e=3/w each bound c1*w^m+c2*w^(m-1)(+c3*w^(m-2)) increases for w>=8 (only negative powers can decrease)
    r3=IV.sqrt(IV.mpf(3))
    for x,y in ((iBa/(3*r3),iBb/r3),(ik1*iu1/(3*r3),ik2*iu2/r3)): ok&=bool((x*8).a>y.b)     # x*w^.5+y*w^-.5
    ok&=bool((ik1**2/81*64).a>(ik2**2/3).b)                                               # x*w+const+y/w
    # interval constants and formulas against mpmath and against the float versions
    for m_,jv in iJ.items():
        jt=mp.quad(lambda y:(1+y*y)**(-mp.mpf(m_)/4),[0,1,10,mp.inf]) if m_>3 else mp.sqrt(mp.pi)/2*mp.gamma(mp.mpf(1)/4)/mp.gamma(mp.mpf(3)/4)
        ok&=bool(abs(jt-mp.mpf(jv.mid))<mp.mpf(10)**-12)
    for s_,ex_ in ((iu1,mp.mpf(5)/4),(iu2,mp.mpf(3)/4)):
        ut=1/mp.sqrt(2*ex_-1); ok&=bool(abs(ut*(1+ut*ut)**-ex_-mp.mpf(s_.mid))<mp.mpf(10)**-20)
    for w_,e_ in ((8.0,.375),(30.0,.1),(400.0,.0075)):
        for z1,z2 in zip(iplus(IV.mpf(w_),IV.mpf(e_)),plus(w_,e_)): ok&=bool(abs(float(z1.mid)/z2-1)<1e-7)
    # new enclosure functions and rational constants
    sm=10.0**rng.uniform(-12,12,400); sr=sm*10.0**rng.uniform(-17,-1,400); Z=bsqrt(Ball(sm,sr)); xe=rng.random(400); Y=bexp_up(ball(xe)).hi()
    for i in range(400):
        for e1 in (-1,0,1): ok&=bool(abs(mp.sqrt(mp.mpf(float(sm[i]))+e1*mp.mpf(float(sr[i])))-mp.mpf(float(Z.m[i])))<=mp.mpf(float(Z.r[i])))
        ok&=bool(0<=mp.mpf(float(Y[i]))/mp.exp(mp.mpf(float(xe[i])))-1<0.01)
    for num,den in [(1,math.factorial(n)) for n in range(26)]+[(1,10**5),(3,10),("3.4e-4",1),("8.0e-6",1)]:
        z=frac(num,den); ok&=bool(abs(Fr(num)/Fr(den)-Fr(float(z.m)))<=Fr(float(z.r)))
    # upper sums against direct quadrature
    for kap in (0.1,0.45,0.6):
        def curvept(x):
            lo,hi=mp.mpf(0),mp.mpf(1)
            for _ in range(70):
                mm=(lo+hi)/2
                if mm*(1+x*x)-mm**3/3<kap: lo=mm
                else: hi=mm
            return lo
        def f(x,which):
            v=curvept(x);h=mp.sqrt(x*x+(1+v)**2);q=mp.sqrt(x*x+(2+v)**2)/3;l=mp.sqrt((4-6*v)**2+36*x*x);sl=2*x*v/(1+x*x-v*v);dd=x*x+(1-v)**2
            return mp.sqrt(1+sl*sl)*(2*mp.sqrt(2)*q*l/h**6 if which==0 else 2*l/h**6/dd)
        mp.mp.dps=20
        I0=mp.quad(lambda x:f(x,0),[0,.3,1,3,20,200],maxdegree=5);I1=mp.quad(lambda x:f(x,1),[0,.3,1,3,20,200],maxdegree=5); K,V,L=curve(kap,kap)
        ok&=bool(I0<=K<=1.1*I0 and I1<=V<=1.1*I1); mp.mp.dps=50
    # first-order integral: closed form with remainder against quadrature on the line D = y + i/2 (below the pole D = i)
    for w in (2,8):
        mp.mp.dps=30; J_=integral(w)
        a,b=first_order(w); ok&=bool(abs(J_-a)<=b*(1+mp.mpf(10)**-6)); mp.mp.dps=50
    return ok
def main():
    np_=int(sys.argv[1]) if len(sys.argv)>1 else 1
    res={}
    t=tests(); print('enclosure tests against mpmath and random points:','ok' if t else 'FAILED',flush=True)
    c3=claim3()&t; res[3]=(c3,'for every w>=8 the parabolic encounter raises the spin of some orbit of incoming spin w')
    jobs=plan(8.01)
    if np_>1:
        from multiprocessing import Pool
        with Pool(np_) as P: out=P.map(batch,jobs,chunksize=1)
    else: out=[batch(j) for j in jobs]
    chain=jobs[0][0]==0.2 and jobs[-1][1]==8.01 and all(a[1]==b[0] for a,b in zip(jobs[:-1],jobs[1:]))
    for o in out: print('  y in [%.4g,%.4g], %d boxes, %d steps: kick >= %.3e'%(o[0],o[1],o[2],o[3],o[5]))
    wl=float(single(TH0,0.2).hi()[0]);wh=float(single(TH0,8.01).lo()[0]); print('  incoming spins covered: [%.5f, %.5f]'%(wl,wh))
    c4=bool(t and chain and all(o[5]>0 for o in out) and wl<=0.181 and wh>=8.0099)
    res[4]=(c4,'for every incoming spin in [0.181, 8.0099] the parabolic encounter raises the spin of some orbit')
    st=float(single(-0.0873,0.0).lo()[0]); print('  outgoing spin from rest at orientation -0.0873: >= %.6f'%st)
    res[5]=(bool(t and st>=0.2175),'a parabolic launch from rest at periapsis leaves with spin at least 0.2175')
    # kick law: enclosures of the full nonlinear kick against first order AT THE INCOMING SPIN. The orbit from (-TH0,y) has incoming spin F(TH0,y).
    rat=[]; mp.mp.dps=25
    for y in (5.0,6.0,7.0,8.0):
        th=Ball(np.array([-TH0,TH0]));p=Ball(np.array([y,y])); a,b,_,_,_=integrate(th,p,var=False); F,_,_=tail(a,b); k=F[0:1]-F[1:2]
        sn=mp.mpf(3)/10*mp.sin(2*mp.mpf(TH0)); hi=sn*integral(mp.mpf(float(F[1:2].lo()[0]))); lo=sn*integral(mp.mpf(float(F[1:2].hi()[0])))   # I decreases here
        rat.append((float(k.lo()[0]/hi),float(k.hi()[0]/lo)))
    print('  nonlinear kick / first-order kick at the incoming spin, periapsis spin 5, 6, 7, 8:',', '.join('[%.4f, %.4f]'%r for r in rat))
    near=all(0.995<r[0]<=r[1]<1.005 for r in rat[:2]) and all(0.95<r[0]<=r[1]<1.05 for r in rat[2:])
    res[2]=(bool(t and near),'consistency check only: rigorous kicks at four spins agree with the kick law (the law itself is proved in proof.md, not here)')
    # constants of the theorem: b=2 sigma, sigma = int_0^1 sqrt2 (1-y^2) dy = 2 sqrt2/3, 1/b = 3/(4 sqrt2)
    sig2=2*Fr(2,3)**2; b2=4*sig2; const=(1/b2==Fr(9,32)); join=wl<=0.181<0.2175<=st and wh>8.0
    res[1]=(bool(const and join and c3 and c4 and res[5][0]),'finite inputs of the limit theorem hold: Claims 3, 4, 5, overlap of the spin ranges, 1/b=3/(4 sqrt2) (the theorem itself is proved in proof.md, not here)')
    # negative controls
    neg1=not claim3(2.0,report=False)
    r=batch((3.0,3.02,4));
    sw=globals()['TH0']; globals()['TH0']=-sw; bad=batch((3.0,3.02,4)); globals()['TH0']=sw
    neg2=r[5]>0 and not bad[5]>0
    print('negative controls: Section 8 with the line sigma-2/w is rejected: %s, mirrored orientation is rejected: %s'%(neg1,neg2))
    for n in sorted(res): print('CLAIM %d: %s  %s'%(n,'PASS' if res[n][0] else 'FAIL',res[n][1]))
    print('time %.0f s'%(time.time()-T_START)); sys.exit(0 if all(v[0] for v in res.values()) and neg1 and neg2 else 1)
if __name__=='__main__': main()
