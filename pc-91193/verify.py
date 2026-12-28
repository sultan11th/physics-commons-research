"""Checker for the decay rate of the weakest Stokes V signal at the resolution transition.
Run from this folder:  python3 -I verify.py       (sympy, mpmath, numpy)
Claims 1 to 5 are exact or interval checks of the algebra used in proof.md. Claim 6 is a numerical consistency test:
the limit theorem itself rests on the written proof. Exit code 0 only if every claim passes and every negative control fails."""
import json, os, sys, time
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp
T0=time.time(); HERE=os.path.dirname(os.path.abspath(__file__))
A,y,p,B,X,e=sp.symbols('A y p B X e'); QQ=sp.QQ
cert=json.load(open(os.path.join(HERE,'curve.json')))
loc={'A':A,'y':y}
n=[sp.sympify(s,locals=loc) for s in cert['n']]; Den=sp.sympify(cert['Den'],locals=loc)
U=sum(sp.sympify(s,locals=loc)*p**i for i,s in enumerate(cert['U'])); kk=sp.sympify(cert['k'],locals=loc)
RB=B*(B**2+6)*A**3+(-3*B**4-2*B**3+14*B**2-32*B+32)*A**2+(6*B**4-30*B**3-80*B**2+80*B-96)*A-6*B**4+16*B**3-16*B**2-224*B
R=sp.expand(sp.cancel(y**4*RB.subs(B,y+1/y)))           # relation as a polynomial in (A,y), B=y+1/y
DB=A**2*B**2-A**2*B-A**2-A*B**2+6*A*B-4*A-B**2-4*B+16
NB=(-(B**2+B+4)*A**2+(3*B**3+4*B**2-8*B+16)*A-3*B*(B**2-4*B-16))*(B-2)*(3*B**2-4)   # T=sqrt(B^2-4)*NB/(64*DB*sqrt(A^2-4))
EB=-(B*(B-4)*A**2-4*(B**2-6*B+4)*A+8*(B**2-2*B+6))      # D=arcosh(A/2)+EB/(B*(3B^2-4)*sqrt(A^2-4))
P2=p**2+A*p+1

def is0(expr,rel=R):
    """expr(A,y) (rational) vanishes on the relation curve: exact division of the numerator in Q(y)[A]."""
    num=sp.numer(sp.together(expr))
    if sp.expand(num)==0: return True
    return sp.Poly(num,A,domain='QQ(y)').rem(sp.Poly(rel,A,domain='QQ(y)')).is_zero
def nroots01(g):
    """number of distinct roots of g(y) in the open interval (0,1), exact (Sturm); roots at 0 and 1 removed first."""
    g=sp.Poly(g,y,domain=QQ)
    for c in (0,1):
        while not g.is_zero and g.eval(c)==0: g=g.quo(sp.Poly(y-c,y,domain=QQ))
    return g.count_roots(0,1)
Rh=sp.Poly(R.subs(y,sp.Rational(1,2)),A,domain=QQ)
ISO=[iv for iv,m in Rh.intervals(eps=sp.Rational(1,10**40))]
def sgn(g):
    """sign of the polynomial g(A(y),y) on 0<y<1. 0 means: not certified constant and nonzero."""
    g=sp.expand(g); s=1
    for f,m in sp.factor_list(g)[1]:
        if f.has(A):
            if nroots01(sp.resultant(R,f,A))!=0: return 0
            h=sp.Poly(f.subs(y,sp.Rational(1,2)),A,domain=QQ); lo,hi=ISO[0]
            if h.degree()>0 and h.count_roots(lo,hi)!=0: return 0
            v=h.eval(lo)
        elif f.has(y):
            if nroots01(f)!=0: return 0
            v=f.subs(y,sp.Rational(1,2))
        else: v=1
        s*=(1 if v>0 else -1)**m
    c=sp.factor_list(g)[0]
    return s*(1 if c>0 else -1)
def sgnq(expr):
    a,b=sp.fraction(sp.together(expr)); return sgn(a)*sgn(b)

By=y+1/y; Dval={'1/2':mp.mpf('2.8358288180082716'),'1':mp.mpf('3.8284437643466776'),'2':mp.mpf('5.1053738312402756')}   # overwritten by claim 5
OK={}; ONLY=set(map(int,sys.argv[1:])) or {1,2,3,4,5,6}     # optional arguments: run only these claims
def claim(k,parts,text):
    good=all(v for _,v in parts); OK[k]=good
    for nm,v in parts: print('   ',('ok  ' if v else 'BAD ')+nm)
    print(f'CLAIM {k}: {"PASS" if good else "FAIL"}  {text}  [{time.time()-T0:.0f}s]',flush=True)

nu=sum(n[k]*p**k for k in range(4)); nus=sum(n[k]*p**(3-k) for k in range(4))
D=P2*(p-1/y)**2                                          # x(q)=q nu(q^2)/(b Den D(q^2)), b^2=y
M=sp.expand(nus*(y*p-1)**2-nu*(p-y)**2)
lead=sp.Poly(M,p).LC()
# ---------------------------------------------------------------- claim 1
def run1():
    def curve_checks(rel):
        disc=sp.discriminant(rel,A)
        c1=nroots01(disc)==0 and nroots01(sp.Poly(rel,A).LC())==0 and len(ISO)==1
        r=sp.Poly(M-lead*(p-1)*P2**2,p).all_coeffs()
        return c1,all(is0(c,rel) for c in r)
    c1,c2=curve_checks(R)
    con=sp.Poly(sp.expand(y**3*p*nu**2-y**4*(Den*D)**2),p,domain='QQ(A,y)')     # y^4 Den^2 D^2 (x^2-1)
    tri=sp.Poly((p-y)**3,p,domain='QQ(A,y)')
    parts=[('relation has exactly one real root A(y) for every 0<y<1',c1),
     ('A(y) > B = y+1/y (so a<b) and the denominator is not zero',sgn(A*y-y**2-1)==1 and sgn(Den)!=0),
     ('x(b)=1 (sign) ',sp.expand(sp.cancel(nu.subs(p,y)-Den*D.subs(p,y)))==0),
     ('x^2-1 has a zero of order >=3 at q=b',con.rem(tri).is_zero),
     ('x(1/q)-x(q) = kappa q(q^2-1)(q^4+Aq^2+1)/((q^2-y)^2(q^2-1/y)^2)',c2)]
    bad=curve_checks(R+A**2*y**4/1000)[1]
    parts.append(('negative control: perturbed relation is rejected',not bad))
    claim(1,parts,'explicit curve: unique branch, triple contact at the limb, reciprocal difference factorised (exact)')

# ---------------------------------------------------------------- claim 2
def run2():
    S=[sp.Integer(1)]; ch=[sp.Integer(2),2-X]                 # X=4 sin^2(phi), 2cos(2phi)=2-X ; S[k]=sin((2k+1)phi)/sin(phi)
    for k in range(2,9): ch.append(sp.expand((2-X)*ch[-1]-ch[-2]))
    for k in range(1,9): S.append(sp.expand(S[-1]+ch[k]))
    def imag_over_sin(sc):
        """Im[ zeta nu(sc zeta^2) * conj(D(sc zeta^2)) ]/sin(phi), zeta=e^{i phi}, as a polynomial in X"""
        Dd={2*m[0]:c for m,c in sp.Poly(sp.expand(D.subs(p,sc*p)),p).terms()}; out=0
        for i in range(4):
            for j,c in Dd.items():
                m=2*i+1-j; out+=(1 if m>0 else -1)*n[i]*sc**i*c*S[(abs(m)-1)//2]
        return sp.expand(out)
    def bern(sc,want):
        f=sp.Poly(sp.expand(imag_over_sin(sc)),X); co=f.all_coeffs()[::-1]
        if len(co)>4 or sp.simplify(co[0])!=0: return False
        co=co[1:]+[0]*(4-len(co)); c0,c1_,c2_=co[:3]
        sd=sgn(Den)
        return all(sgnq(g)*sd==want for g in (c0,c0+2*c1_,c0+4*c1_+16*c2_))
    kap=sgnq(lead)*sgn(Den)
    nu1=sp.expand(sp.cancel(nu.subs(p,1/y)*y**3))
    parts=[('kappa<0, hence Im x>0 on |q|=1, Im q>0',kap==-1),
     ('Im x<0 on |q|=b, Im q>0 (all Bernstein coefficients)',bern(y,-1)),
     ('Im x>0 on |q|=1/b, Im q>0 (all Bernstein coefficients)',bern(1/y,1)),
     ('coefficient of the double pole of x at q=1/b is positive',sgn(nu1)*sgn(Den)==1),
     ('negative control: the opposite sign on |q|=b is rejected',not bern(y,1))]
    claim(2,parts,'sign conditions on three circles for all 0<y<1 (exact resultants and Sturm counts)')

# ---------------------------------------------------------------- claim 3
def run3():
    fd=P2*(y*p-1)**2; L=p-1/y
    # x(1/q)dx = (1/y)[f(1/p)f(p)/(2p)+f(1/p)f'(p)]dp, f=nu/(Den D). times Den^2:
    def prim_ok(k,at=None):
        lhs=(sp.diff(U,p)*P2*L-U*(2*sp.diff(P2,p)*L+3*P2)+k*P2**2*L**4)*2*y*(p-y)**2          # over P2^3 L^4
        # f=y^2 nu/(Den fd), f(1/p)=nus p y^2/(Den P2 (p-y)^2)
        rhs=nus*(nu*fd+2*p*(sp.diff(nu,p)*fd-nu*sp.diff(fd,p)))
        # integrand = (1/y) y^4 rhs/(2 P2 (p-y)^2 fd^2), fd^2=P2^2 y^4 L^4  => rhs/(2 y P2^3 L^4 (p-y)^2)
        d=lhs-rhs
        return sp.Poly(sp.numer(sp.together(d.subs(at) if at else d)),p,A,y).is_zero
    U0=U.subs(p,0)
    sub=lambda f:sp.together(f.subs(B,By))
    # T = k/(2 Den^2 sqrt(A^2-4)) equals sqrt(B^2-4) NB/(64 DB sqrt(A^2-4)), sqrt(B^2-4)=(1-y^2)/y
    tT=is0(kk*64*sub(DB)-2*Den**2*(1-y**2)/y*sub(NB))
    # D=2log(1/a)-K0/(4T), K0=-y^3 U(0)/Den^2 -> algebraic part = y^3 U0 sqrt(A^2-4)/(2k)
    def tE_(E): return is0(y**3*U0*(A**2-4)*sub(B*(3*B**2-4))-2*kk*sub(E))
    # monotonicity: d/dy of T^2 along the curve
    G=(B**2-4)*NB**2/(DB**2*(A**2-4)); dG=sp.diff(G,B)-sp.diff(G,A)*sp.diff(RB,B)/sp.diff(RB,A)
    dn=sp.Poly(sp.numer(sp.together(dG)),A,domain='QQ(B)').rem(sp.Poly(RB,A,domain='QQ(B)')).as_expr()
    rs=sp.resultant(sp.numer(sp.together(dn)),RB,A)                # polynomial in B
    def nroots_gt2(g):
        g=sp.Poly(g,B,domain=QQ)
        while g.eval(2)==0: g=g.quo(sp.Poly(B-2,B,domain=QQ))
        return g.count_roots(2,None)
    mono=(not sp.expand(rs)==0) and nroots_gt2(rs)==0
    parts=[('primitive of x(1/q)dx: rational part and one logarithm (polynomial identity)',prim_ok(kk)),
     ('T=tau^2 formula agrees with the logarithm coefficient',tT),
     ('T>0 for all 0<y<1, and the denominator in the T formula is positive',sgnq(kk)==1 and sgnq(sub(DB))==1),
     ('closed form of the algebraic part of D',tE_(EB)),
     ('dT/dB has no zero for B>2',mono),
     ('negative control: changed logarithm coefficient is rejected',not prim_ok(kk*sp.Rational(1001,1000),{A:7,y:sp.Rational(1,3)})),
     ('negative control: changed algebraic part is rejected',not tE_(EB+B))]
    claim(3,parts,'closed form of D(tau), and T is a monotone positive function of the parameter (exact)')

# ---------------------------------------------------------------- claim 4
def run4():
    def root_series(F,a0,order):
        c=[sp.Integer(a0)]; s=sp.symbols('s')
        for k in range(1,order+1):
            ex=sp.expand(F(sum(ci*e**i for i,ci in enumerate(c))+s*e**k)); j=0
            while sp.expand(ex.coeff(e,j))==0: j+=1
            c.append(sp.solve(ex.coeff(e,j),s)[0])
        return sum(ci*e**i for i,ci in enumerate(c))
    def ser(f,k): return sp.series(f,e,0,k).removeO()
    at2=sp.factor(RB.subs(B,2)); 
    An=root_series(lambda a:RB.subs({A:a,B:2+e}),6,5)
    tn=sp.simplify(ser(sp.together(NB/(64*DB)).subs({A:An,B:2+e}),4)/e**3)      # T=sqrt(e)sqrt(4+e)/sqrt(A^2-4)*NB/(64DB)
    cT=sp.nsimplify(tn.subs(e,0)*2/sp.sqrt(32))
    dn1=sp.simplify(ser(1/sp.sqrt(An**2-4),2).coeff(e,1)*(EB/(B*(3*B**2-4))).subs({A:6,B:2})+ (sp.diff(An,e).subs(e,0)+ser(sp.together(EB/(B*(3*B**2-4))).subs({A:An,B:2+e}),2).coeff(e,1))/sp.sqrt(32))
    Aw=root_series(lambda a:sp.expand(e**7*RB.subs({A:a/e,B:1/e})),3,5)         # A=Aw/e, B=1/e
    sB=ser(sp.sqrt(1-4*e**2),5); sA=ser(sp.sqrt(1-4*e**2/Aw**2)*Aw,5)            # sqrt(B^2-4)=sB/e, sqrt(A^2-4)=sA/e
    Tw=ser(sp.together(sB*sp.expand(sp.together(NB*e**6).subs({A:Aw/e,B:1/e}))/(64*e*sA*sp.expand((DB*e**4).subs({A:Aw/e,B:1/e})))),4)   # e*T
    Ew=ser(sp.together(sp.expand((EB*e**4).subs({A:Aw/e,B:1/e}))/((3-4*e**2)*sA)),4)
    Lw=ser(sp.log((Aw+sA)/2)-sp.log(Tw),4)                                       # log(A+sqrt)/2 - log T
    Wd=sp.expand(Lw+Ew); w0=sp.simplify(sp.expand_log(Wd.coeff(e,0)-(sp.log(108)-1),force=True)); w1=sp.simplify(Wd.coeff(e,1))
    parts=[('at B=2 the relation is 20(A-6)(A+2)^2',sp.expand(at2-20*(A-6)*(A+2)**2)==0),
     ('D -> arcosh(3)=log(3+sqrt8) and T -> 0 as B->2',EB.subs({A:6,B:2})==0 and NB.subs({A:6,B:2})==0 and DB.subs({A:6,B:2})!=0),
     ('T ~ (sqrt2/160)(B-2)^(7/2), D-log(3+sqrt8) ~ (7 sqrt2/40)(B-2)',sp.simplify(cT-sp.sqrt(2)/160)==0 and sp.simplify(dn1-7*sp.sqrt(2)/40)==0),
     ('T/B -> 1/36 and A/B -> 3 as B->infinity',Tw.coeff(e,0)==sp.Rational(1,36) and Aw.subs(e,0)==3),
     ('T = B/36 + O(1/B)',sp.simplify(Tw.coeff(e,1))==0),
     ('D - 2 log tau -> log 108 - 1',w0==0),
     ('next term (4/27)/tau^2',sp.simplify(w1-sp.Rational(4,27)*36)==0)]
    claim(4,parts,'both ends: D->log(3+sqrt8) with a tau^(4/7) law, and D=2log(tau)+log108-1+(4/27)/tau^2+... (exact series)')

# ---------------------------------------------------------------- claim 5
def run5():
    iv=mp.iv; iv.dps=50
    fR=sp.lambdify((A,B),RB,'math'); 
    def A_of(Bq):
        """rational bracket of the real root A of the relation at rational B, by exact sign change"""
        lo,hi=Fr(Bq),Fr(6)+4*Fr(Bq); s=fR(lo,Bq)>0
        assert (fR(hi,Bq)>0)!=s
        for _ in range(150):
            m=(lo+hi)/2; m=Fr(round(m*2**170),2**170)
            if (fR(m,Bq)>0)==s: lo=m
            else: hi=m
        return lo,hi
    def ivq(lo,hi=None):
        hi=lo if hi is None else hi
        a=iv.mpf(lo.numerator)/iv.mpf(lo.denominator); b=iv.mpf(hi.numerator)/iv.mpf(hi.denominator); return iv.mpf([a.a,b.b])
    gT=sp.lambdify((A,B),sp.Integer(1)*NB/(64*DB),'math')
    def T_iv(Bq):
        a=ivq(*A_of(Bq)); b=ivq(Bq); return iv.sqrt(b*b-4)*gT(a,b)/iv.sqrt(a*a-4)
    gE=sp.lambdify((A,B),EB/(B*(3*B**2-4)),'math')
    def D_iv(T):
        """T rational. T is increasing in B (claim 3), so a bracket of B follows from certified comparisons."""
        lo,hi=Fr(21,10),Fr(10**4); 
        assert T_iv(lo).b<ivq(T).a and T_iv(hi).a>ivq(T).b
        for _ in range(110):
            m=Fr(round((lo+hi)/2*2**140),2**140); v=T_iv(m)
            if v.b<ivq(T).a: lo=m
            elif v.a>ivq(T).b: hi=m
            else: break
        Alo=A_of(lo)[0]; Ahi=A_of(hi)[1]                       # A increasing in B is checked below
        a=ivq(Alo,Ahi); b=ivq(lo,hi); s=iv.sqrt(a*a-4)
        return iv.log((a+s)/2)+gE(a,b)/s
    incA=sgnq(sp.together((-sp.diff(RB,B)/sp.diff(RB,A)).subs(B,By)))==1
    targets={'1/2':(Fr(1,4),'2.835828818008','2.835828818009'),'1':(Fr(1),'3.828443764346','3.828443764347'),'2':(Fr(4),'5.105373831240','5.105373831241')}
    parts=[('A increases with B',incA)]
    def inside(v,lo,hi): return v.a>=iv.mpf(lo).b and v.b<=iv.mpf(hi).a
    for k,(T,lo,hi) in targets.items():
        v=D_iv(T); Dval[k]=mp.mpf(v.a); parts.append((f'D({k}) in [{lo}, {hi}]',inside(v,lo,hi)))
        if k=='1': parts.append(('negative control: the interval [3.828443764347, 3.828443764348] is rejected',not inside(v,'3.828443764347','3.828443764348')))
    claim(5,parts,'values of D at tau = 1/2, 1, 2 (interval arithmetic)')

# ---------------------------------------------------------------- claim 6 (numerical consistency, not a proof)
def run6():
    def gl(M):
        assert M%2==0                                            # the rule below has no node at 0
        xs=[];ws=[]
        for i in range(1,M//2+1):
            x=mp.cos(mp.pi*(i-mp.mpf(1)/4)/(M+mp.mpf(1)/2)); last=False
            while True:
                p0,p1=mp.mpf(1),x
                for k in range(2,M+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
                dp=M*(x*p1-p0)/(x*x-1)
                if last: break
                dx=p1/dp; x-=dx; last=abs(dx)<mp.mpf(10)**(-mp.mp.dps*0.55)
            w=2/((1-x*x)*dp*dp); xs+=[x,-x]; ws+=[w,w]
        return xs,ws
    def gram(sig2,n,dps,M):
        """Gram matrix of G_sigma*(r r^j 1_{|x|<1}), j=0..n, by Gauss-Legendre in the angle"""
        mp.mp.dps=dps; Sc=1<<int(dps*3.33); fx=lambda v:int(mp.nint(v*Sc)); xs,ws=gl(M)
        ph=[mp.pi/4*(1+x) for x in xs]; w=[mp.pi/4*v for v in ws]; Xs=[mp.sin(t) for t in ph]; Rr=[mp.cos(t) for t in ph]
        c=1/(4*mp.mpf(sig2)); pr=2*mp.sqrt(c/mp.pi); g=lambda z:mp.exp(-c*z*z)
        K=np.array([[fx(pr*(g(Xs[i]-Xs[k])+g(Xs[i]+Xs[k]))) for k in range(M)] for i in range(M)],dtype=object)
        F=np.empty((n+1,M),dtype=object); cur=[fx(w[k]*Rr[k]**2) for k in range(M)]; Ri=[fx(r) for r in Rr]
        for j in range(n+1): F[j]=cur; cur=[(u*v)//Sc for u,v in zip(cur,Ri)]
        H=(((F@K)//Sc)@F.T)//Sc
        return [[mp.mpf(int(H[i,j]))/Sc for j in range(n+1)] for i in range(n+1)]
    def mins(H):
        """m_k^2, k=0..n, from an LDL^T elimination applied to e=((-1)^j)"""
        n=len(H)-1; Q=[r[:] for r in H]; ev=[mp.mpf((-1)**j) for j in range(n+1)]; acc=mp.mpf(0); out=[]
        for k in range(n+1):
            d=Q[k][k]; assert d>0; acc+=ev[k]**2/d; out.append(1/acc)
            for i in range(k+1,n+1):
                f=Q[i][k]/d; ev[i]-=f*ev[k]
                for j in range(k+1,i+1): Q[i][j]-=f*Q[j][k]
            for i in range(k+1,n+1):
                for j in range(k+1,i+1): Q[j][i]=Q[i][j]
        return out
    def d_n(T,n):
        dps=int(n*(4.6+2*max(0.0,float(mp.log(T)))))+60
        m=mins(gram(mp.mpf(T)/n,n,dps,3*n+60)); return -mp.log(m[n])/(2*n), all(m[i+1]<m[i] for i in range(n))
    def variational(T):
        """mass of rho_0 on (0,1) and the value of formula (6.1), by quadrature along the curve (no use of Section 6)"""
        mp.mp.dps=30; fR=sp.lambdify((A,B),RB,'math'); fT=sp.lambdify((A,B),NB/(64*DB),'math'); fn=[sp.lambdify((A,y),c,'math') for c in n+[Den]]
        def rootA(Bv):
            lo,hi=Bv,6+4*Bv; s=fR(lo,Bv)>0
            for _ in range(105):
                m=(lo+hi)/2; lo,hi=(m,hi) if (fR(m,Bv)>0)==s else (lo,m)
            return lo
        lo,hi=mp.mpf('2.1'),mp.mpf(10)**4
        for _ in range(115):
            m=(lo+hi)/2; Am=rootA(m); lo,hi=(m,hi) if mp.sqrt(m*m-4)*fT(Am,m)/mp.sqrt(Am*Am-4)<T else (lo,m)
        Bv=lo; Av=rootA(Bv); yv=(Bv-mp.sqrt(Bv*Bv-4))/2; b=mp.sqrt(yv); d=2*T; c=[f(Av,yv) for f in fn]; c,s=c[:4],b*c[4]
        Dn=[mp.fsum(u*w for i,u in enumerate((1,Av,1)) for j,w in enumerate((1/yv**2,-2/yv,1)) if i+j==k) for k in range(5)]
        x=lambda q:q*mp.polyval(c[::-1],q*q)/(s*mp.polyval(Dn[::-1],q*q)); w=lambda q:x(1/q)-x(q)
        def on_arc(x0):
            co=[mp.mpf(0)]*9                                                                   # q nu(q^2)-x0 s Dn(q^2), ascending
            for k in range(4): co[2*k+1]=c[k]
            for k in range(5): co[2*k]=-x0*s*Dn[k]
            while co[-1]==0: co.pop()                                                          # x0=0: the degree drops
            r=[q for q in mp.polyroots(co[::-1],maxsteps=200,extraprec=120) if q.imag>1e-12 and b<abs(q)<1]; assert len(r)==1; return r[0]
        rho=lambda x0:-w(on_arc(x0)).imag/(mp.pi*d)
        def both(x0):
            r=mp.sqrt(1-x0*x0); return rho(x0),2*mp.log((1+r)/x0)                              # log((1+r)/(1-r)), as 1-r^2=x^2
        gs,gwt=gl(24); mass=val=mp.mpf(0); top=mp.mpf(1)/2; vt=mp.root(top,6)
        for z,g in zip(gs,gwt):                                                                # x=1-v^6 on (1/2,1), x=z^4 on (0,1/2)
            v=(1+z)/2*vt; a,l=both(1-v**6); f=g/2*vt*6*v**5*a; mass+=f; val+=f*l
        cs=[mp.cos(mp.pi*(j+mp.mpf(1)/2)/40) for j in range(40)]; rv=[rho((1+z)/4) for z in cs]
        ch=[(2-(k==0))*mp.fsum(rv[j]*mp.cos(k*mp.pi*(j+mp.mpf(1)/2)/40) for j in range(40))/40 for k in range(40)]
        rs=lambda x0:mp.fsum(ck*mp.cos(k*mp.acos(4*x0-1)) for k,ck in enumerate(ch))           # Chebyshev fit of rho_0 on (0,1/2)
        mass+=mp.quad(rs,[0,top]); val+=mp.quad(lambda x0:rs(x0)*2*mp.log((1+mp.sqrt(1-x0*x0))/x0),[0,top])
        s0=on_arc(mp.mpf(0)).imag; X_=lambda t:x(1j*t).imag; W_=lambda t:w(1j*t).imag           # path of x=0: q=it, theta=-x/w
        th=lambda t:-X_(t)/W_(t)
        val+=mp.quad(lambda t:W_(t)**2*mp.diff(th,t),mp.linspace(s0,1/s0,5))/(4*d)             # (pi^2 tau^2/2) int rho(theta,0)^2 dtheta
        return mass,val
    parts=[]
    for k,T in (('1/2',mp.mpf(1)/4),('1',mp.mpf(1)),('2',mp.mpf(4))):
        ns=[10,12,14,18,24,28,34,40]; vals=[d_n(T,m) for m in ns]; mp.mp.dps=40
        sol=mp.lu_solve(mp.matrix([[mp.mpf(m)**(-j) for j in range(8)] for m in ns]),mp.matrix([v[0] for v in vals])); ex=sol[0]
        parts.append((f'tau={k}: finite rates {mp.nstr(vals[0][0],7)} (n=10) .. {mp.nstr(vals[-1][0],7)} (n=40), fit in 1/n gives {mp.nstr(ex,13)}, D={mp.nstr(Dval[k],13)}, difference below 1e-11',abs(ex-Dval[k])<mp.mpf('1e-11')))
        ma,dv=variational(T); parts.append((f'tau={k}: boundary density has mass {mp.nstr(ma,12)}, formula (6.1) by quadrature on the curve gives {mp.nstr(dv,13)}, both within 1e-10',abs(ma-1)<1e-10 and abs(dv-Dval[k])<1e-10))
        parts.append((f'tau={k}: minima decrease with the degree at fixed width',all(v[1] for v in vals)))
        if k=='1': parts.append(('negative control: D(1)+1e-9 is rejected by the two tests',not abs(ex-Dval[k]-mp.mpf('1e-9'))<mp.mpf('1e-11') and not abs(dv-Dval[k]-mp.mpf('1e-9'))<1e-10))
    # the physical minimum at L=32, tau=1, inclination pi/3, from the angular formula Q(r)=int cos(th)[r cos(th)A(rw)-c D(rw)]dth
    def physical(L,T):
        dps=int(4.6*L)+70; H=gram(mp.mpf(T)/L,L+1,dps,3*L+70); c=mp.mpf(1)/2; s=mp.sqrt(3)/2
        I=[[mp.mpf(0)]*(L+4) for _ in range(L+4)]                # I[u][v]=int cos^u sin^v over (-pi/2,pi/2)
        for u in range(L+4):
            for v in range(0,L+4-u,2): I[u][v]=mp.beta(mp.mpf(u+1)/2,mp.mpf(v+1)/2)
        mom=lambda k,j: mp.fsum(mp.binomial(j,v)*c**(j-v)*s**v*I[j-v+k][v] for v in range(0,j+1,2))
        Uj=[mom(2,j) for j in range(L+1)]; Vj=[c*mom(1,j) for j in range(L+1)]
        C=[[mp.mpf(1)],[mp.mpf(0),mp.mpf(3)]]                    # C_j=P'_{j+1}
        for j in range(1,L): 
            nx=[mp.mpf(0)]*(j+2)
            for i,v in enumerate(C[j]): nx[i+1]+=(2*j+3)*v/(j+1)
            for i,v in enumerate(C[j-1]): nx[i]-=(j+2)*v/mp.mpf(j+1)
            C.append(nx)
        M_=[]
        for l in range(1,L+1):
            q=[mp.mpf(0)]*(L+2)
            for j,v in enumerate(C[l]): q[j+1]+=Uj[j]*v
            for j,v in enumerate(C[l-1]): q[j]-=Vj[j]*v
            M_.append([v/mp.sqrt(l+1) for v in q])
        W=[[mp.fsum(H[i][j]*r[j] for j in range(L+2)) for i in range(L+2)] for r in M_]
        S_=mp.matrix(L,L)
        for i in range(L):
            for j in range(L): S_[i,j]=mp.fsum(M_[i][k]*W[j][k] for k in range(L+2))
        inv=S_**-1; v=mp.matrix([mp.mpf(1)]*L)
        for _ in range(60): v=inv*v; nr=mp.norm(v); v=v/nr
        return mp.log(nr)/(2*L)
    ph=physical(32,1); parts.append((f'physical minimum at L=32, tau=1, inclination pi/3: rate {mp.nstr(ph,8)}, inside the published interval [3.51979, 3.52001]',mp.mpf('3.51979')<ph<mp.mpf('3.52001')))
    claim(6,parts,'numerical consistency of the limit theorem with finite minima (the theorem itself is proved in proof.md)')

for k,fn in ((1,run1),(2,run2),(3,run3),(4,run4),(5,run5),(6,run6)):
    if k in ONLY: fn()
good=all(OK.values()) and len(OK)==len(ONLY)
print(('ALL CLAIMS PASS' if len(ONLY)==6 else 'SELECTED CLAIMS PASS') if good else 'SOME CLAIM FAILED',f'[{time.time()-T0:.0f}s]'); sys.exit(0 if good else 1)
