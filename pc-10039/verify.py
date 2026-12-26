#!/usr/bin/env python3
"""Checks for "Two (in fact three) isochronal steady Euler flows in one vessel".
Run:  python3 -I verify.py   (from this folder, needs numpy, scipy, sympy, mpmath, and flows.json)
The theorem is proved by hand in proof.md. No program run proves it, and a PASS below is not a machine proof of it. This program
 - checks in exact arithmetic the closed identities on which the proof rests (marked EXACT),
 - checks numerically stored flows and eigenvalues that illustrate the theorem (marked NUMERICAL, not part of the proof).
It shares no code with the solver in src/. Each claim contains negative controls: wrong inputs that must be rejected."""
import json, os, sys
import numpy as np, sympy as S, mpmath as mp
from scipy.linalg import eigh
HERE=os.path.dirname(os.path.abspath(__file__)); RES={}
def check(n,name,ok): RES.setdefault(n,[]).append(bool(ok)); print('   [%s] %s'%('ok' if ok else 'FAILED',name),flush=True)
x,p,al,t,r=S.symbols('x p alpha t r',positive=True); R0=S.Rational
rho=x**2+p**2; j=1-al+al*rho; nu=1/j; Yal=(1-al+al*x**2)*p+al*p**3/3; q=1-rho; psi0=q-al*q**2/2
zero=lambda e:S.simplify(S.together(e))==0
dY=lambda f:S.diff(f,p)*nu
Mop=lambda f:S.diff(nu*S.diff(f,p),p)+2*al*nu**2*f          # L = nu*Mop
def mean(f):
    """circle mean of a polynomial in x,p as a polynomial in t=radius^2 (exact)"""
    out=0
    for (a,b),c in S.Poly(S.expand(f),x,p).terms():
        if a%2 or b%2: continue
        out+=c*S.gamma(R0(a+1,2))*S.gamma(R0(b+1,2))/(S.pi*S.gamma(R0(a+b,2)+1))*t**((a+b)//2)
    return S.expand(S.simplify(out))

# ---------------------------------------------------------------- map evaluation for stored flows
def jac_jets(k,a,b,z):
    """Jacobi polynomial P_k^(a,b)(z) with first and second derivative, three-term recurrence"""
    P0=[np.ones_like(z),0*z,0*z]; P1=[(a+1)+(a+b+2)*(z-1)/2,0*z+(a+b+2)/2,0*z]
    if k==0: return P0
    for n in range(2,k+1):
        c=2*n+a+b; A=2*n*(n+a+b)*(c-2); B=(c-1)*c*(c-2); C=(c-1)*(a*a-b*b); D=2*(n+a-1)*(n+b-1)*c
        P2=[((B*z+C)*P1[0]-D*P0[0])/A,((B*z+C)*P1[1]+B*P1[0]-D*P0[1])/A,((B*z+C)*P1[2]+2*B*P1[1]-D*P0[2])/A]; P0,P1=P1,P2
    return P1
def rad(n,m,s):
    k=(n-m)//2; z=2*s*s-1; f,g,h=jac_jets(k,0,m,z); d1=4*s*g; d2=4*g+16*s*s*h
    a=s**m; b=m*s**(m-1) if m else 0*s; c=m*(m-1)*s**(m-2) if m>1 else 0*s
    return a*f, b*f+a*d1, c*f+2*b*d1+a*d2
def modes(N): X=[(n,m) for m in range(N+1) for n in range(m,N+1,2)]; return X,[o for o in X if o[1]>0]
def jets(N,v,eps,s,th):
    """x and y=eps*Y with all derivatives up to order two in (r,theta)"""
    mx,my=modes(N); K=('v','r','t','rr','rt','tt'); X={k:0. for k in K}; Y={k:0. for k in K}
    for md,co,Z,odd,f in ((mx,v[:len(mx)],X,0,1.),(my,v[len(mx):-2],Y,1,eps)):
        for (n,m),c in zip(md,co):
            a,b,d=rad(n,m,s); C,Sn=np.cos(m*th),np.sin(m*th); T=(Sn,m*C,-m*m*Sn) if odd else (C,-m*Sn,-m*m*C); c=c*f
            Z['v']=Z['v']+c*a*T[0]; Z['r']=Z['r']+c*b*T[0]; Z['t']=Z['t']+c*a*T[1]; Z['rr']=Z['rr']+c*d*T[0]; Z['rt']=Z['rt']+c*b*T[1]; Z['tt']=Z['tt']+c*a*T[2]
    return X,Y
def laplace_psi(X,Y,s):
    """Laplacian of psi=(1-r^2)/2 carried by the map, from the chain rule in physical coordinates"""
    d=X['r']*Y['t']-X['t']*Y['r']; dr=X['rr']*Y['t']+X['r']*Y['rt']-X['rt']*Y['r']-X['t']*Y['rr']; dt=X['rt']*Y['t']+X['r']*Y['tt']-X['tt']*Y['r']-X['t']*Y['rt']
    P=-s*Y['t']/d; Q=s*X['t']/d
    Pr=-(Y['t']+s*Y['rt'])/d-P*dr/d; Pt=-s*Y['tt']/d-P*dt/d; Qr=(X['t']+s*X['rt'])/d-Q*dr/d; Qt=s*X['tt']/d-Q*dt/d
    return (Pr*Y['t']-Pt*Y['r']-Qr*X['t']+Qt*X['r'])/d, d/s
def quality(N,v,eps,alpha,c=None):
    """largest relative errors: vorticity not constant on level curves, Jacobian not constant, wall mismatch"""
    c=2*alpha/3 if c is None else c
    s=np.linspace(.05,1,24); th=(np.arange(97)+.37)*2*np.pi/97; Rg,T=np.meshgrid(s,th,indexing='ij')
    X,Y=jets(N,v,eps,Rg,T); L,d=laplace_psi(X,Y,Rg)
    vort=np.max(np.ptp(L,axis=1)/abs(L.mean(1))); jc=np.ptp(d)/d.mean()
    xb,yb=X['v'][-1],Y['v'][-1]; qq=np.maximum(1-xb*xb,0); wall=np.max(abs(abs(yb)-eps*(np.sqrt(qq)-c*qq**1.5)))/eps
    return vort,jc,wall,d.min()
def lagrange(N,v,eps):
    """Euler equation along particles: (X_rt.X_t-X_tt.X_r)/r = vorticity times a constant must not depend on the angle. No division by the Jacobian."""
    s=np.linspace(.05,1,24); th=(np.arange(97)+.37)*2*np.pi/97; Rg,T=np.meshgrid(s,th,indexing='ij'); X,Y=jets(N,v,eps,Rg,T)
    W=sum(Z['rt']*Z['t']-Z['tt']*Z['r'] for Z in (X,Y))/Rg; return np.max(np.ptp(W,axis=1)/abs(W.mean(1)))
def odd_eigs(N,v,eps,M):
    """two lowest eigenvalues of -Laplace+F'(psi) on functions odd in x, even in y (Galerkin)"""
    g,w=np.polynomial.legendre.leggauss(M+N//2+8); s=(g+1)/2; w=w/2; nt=2*(M+N//2+12); th=(np.arange(nt)+.5)*2*np.pi/nt
    Rg,T=np.meshgrid(s,th,indexing='ij'); X,Y=jets(N,v,eps,Rg,T); L,d=laplace_psi(X,Y,Rg); W=w[:,None]*Rg*2*np.pi/nt
    V=-2*np.polynomial.Chebyshev.fit(s*s,L.mean(1),N//2-1,domain=[0,1]).deriv()(Rg**2)
    xr,xt,yr,yt=X['r'],X['t']/Rg,Y['r'],Y['t']/Rg; B=[]
    for m in range(1,M+1,2):
        a0,b0,_=rad(m,m,Rg)
        for n in range(m+2,M+1,2): a,b,_=rad(n,m,Rg); B.append([((a-a0)*np.cos(m*T)),((b-b0)*np.cos(m*T)),(-m*(a-a0)/Rg*np.sin(m*T))])
    f,fr,ft=[np.array([o[i].ravel() for o in B]) for i in range(3)]
    gx=((fr*yt.ravel()-ft*yr.ravel())/d.ravel()); gy=((-fr*xt.ravel()+ft*xr.ravel())/d.ravel()); W=(W*d).ravel()
    A=(gx*W)@gx.T+(gy*W)@gy.T+(f*(W*V.ravel()))@f.T; return eigh(A,(f*W)@f.T,eigvals_only=True,subset_by_index=[0,1])

def claim1(D):
    print('CLAIM 1 (illustration of the Theorem by stored flows): the theorem itself is proved by hand in proof.md and is not tested by a program.')
    th=S.symbols('theta',real=True); a,e=S.symbols('a e',positive=True); X=S.cos(th); Y=e*(S.sin(th)-2*a/3*S.sin(th)**3)
    check(1,'EXACT wall velocity is (-sin, eps cos (1-2 al sin^2))',zero(S.diff(X,th)+S.sin(th)) and zero(S.diff(Y,th)-e*S.cos(th)*(1-2*a*S.sin(th)**2)))
    check(1,'EXACT chart maps the unit circle to the wall',zero(S.expand(Yal.subs(x,S.sqrt(1-p**2))-(p-2*al/3*p**3))))
    for o in D['off']:
        v=np.array(o['v']); e=o['eps']; A=v[-1]; vort,jc,wall,dm=quality(o['N'],v,e,A); la=lagrange(o['N'],v,e)
        print('   eps=%g, al=%.7f, off-centre flow: Lagrangian Euler residual %.1e, Jacobian spread %.1e, wall error %.1e, vorticity spread by the chain rule %.1e'%(e,A,la,jc,wall,vort))
        check(1,'NUMERICAL eps=%g: off-centre flow, Lagrangian residual, Jacobian and wall to 1e-5, vorticity to 5e-4'%e,max(la,jc,wall)<1e-5 and vort<5e-4 and dm>0 and A>.5)
        X,Y=jets(o['N'],v,e,np.array([0.]),np.array([0.])); check(1,'NUMERICAL its stagnation point is at x=%.4f, the mirror image has it at x=%.4f'%(X['v'][0],-X['v'][0]),abs(X['v'][0])>.02)
        s=[k for k in D['sym'] if abs(k['al']-A)<1e-6 and k['eps']==e][0]; u=np.array(s['v']); vv,jj,ww,dd=quality(s['N'],u,e,A); lu=lagrange(s['N'],u,e)
        X,Y=jets(s['N'],u,e,np.array([0.]),np.array([0.]))
        check(1,'NUMERICAL symmetric flow in the same vessel, Lagrangian residual %.1e, other errors at most %.1e, stagnation point at the centre'%(lu,max(vv,jj,ww)),lu<1e-5 and max(vv,jj,ww)<5e-4 and dd>0 and abs(X['v'][0])<1e-10)
        bad=v.copy(); bad[1]*=1.05; check(1,'control: a flow with one coefficient changed by 5 percent is rejected',max(quality(o['N'],bad,e,A)[1:3])>2e-3 and lagrange(o['N'],bad,e)>1e-4)
        check(1,'control: a wall with sin^3 coefficient al/2 is rejected',quality(o['N'],v,e,A,c=A/2)[2]>2e-3)

def claim2(D):
    print('CLAIM 2 (Lemmas 2 and 3): the limit flow is isochronal, and every order in eps^2 is solvable by smooth functions.')
    check(2,'EXACT dY/dp = j, psi0_Y = -2p, psi0_YY = -2/j',zero(S.diff(Yal,p)-j) and zero(dY(psi0)+2*p) and zero(dY(dY(psi0))+2*nu))
    check(2,'EXACT d(psi0)/d(rho) = -j, so the area function is pi(I1-s)',zero(S.diff(psi0,p)+2*p*j) and zero(S.diff(psi0,x)+2*x*j))
    e=1-al+al*x**2-al*p**2; check(2,'EXACT kernel element e of L',zero(Mop(e))); check(2,'control: 1-al+al x^2+al p^2 is not in the kernel',not zero(Mop(e+2*al*p**2)))
    ok1=ok2=ok3=ok4=ok5=True; T=S.Symbol('T',positive=True)
    for n in range(6):
        K=rho**(n+1)/(n+1); f=-K+2*p*S.integrate(S.expand((x**2+r**2)**n),(r,0,p))
        ok1&=mean(f)==0; ok2&=zero(Mop(f)-(2*nu*rho**n-2*al*nu**2*K))
        m0=mean(x**(2*n)); ok3&=S.expand(mean(x**(2*n)*e)-((1-al+al*t)*m0-al*S.integrate(m0.subs(t,T),(T,0,t))))==0
        w=S.expand(S.integrate(S.expand((1-1+p**2-r**2)**n),(r,0,p))*2*p); edge=S.expand((f+S.Rational(1,n+1)).subs(x,S.sqrt(1-p**2)))
        # k(s)=(1-s)^n gives the wall value -K(1)+2p int (p^2-r^2)^n
        k=S.expand((1-x**2-r**2)**n); Kn=S.integrate((1-T)**n,(T,0,rho)); g=-Kn+2*p*S.integrate(k,(r,0,p)); ok4&=S.expand(g.subs(x,S.sqrt(1-p**2))-(-R0(1,n+1)+w))==0
        cn=S.binomial(2*n,n)/S.Integer(4)**n; dn=S.integrate(S.expand((1-r**2)**n),(r,0,1)); ok5&=(m0==cn*t**n) and cn*dn==R0(1,2*n+1)
    check(2,'EXACT phi_k has zero mean, n<6',ok1); check(2,'EXACT L phi_k is a function of rho, n<6',ok2); check(2,'EXACT mean of a(x)e, n<6',ok3)
    check(2,'EXACT wall values of phi_k, n<6',ok4); check(2,'EXACT c_n d_n = 1/(2n+1), n<6',ok5)
    M0=S.Function('m')(t); jj=1-al+al*t; MM=S.Symbol('c')*jj; check(2,'EXACT j M\' - al M = j^2 (M/j)\'',zero(jj*S.diff(M0,t)-al*M0-jj**2*S.diff(M0/jj,t)))
    err=[]
    for ep in (.1,.05):
        k=[k for k in D['sym'] if k['eps']==ep and k['al']==.55][0]; a=k['al']; s=np.linspace(.1,1,40); X,_=jets(k['N'],np.array(k['v']),ep,s,0*s)
        I=(1-a/2)*s*s; ro=(-(1-a)+np.sqrt((1-a)**2+2*a*I))/a; err.append(abs(X['v']-np.sqrt(ro)).max())
    print('   distance of the exact flow from the limit flow at eps=0.1, 0.05: %.3e, %.3e, ratio %.2f'%(err[0],err[1],err[0]/err[1]))
    check(2,'NUMERICAL the correction is of order eps^2 (ratio near 4)',3.3<err[0]/err[1]<4.7)

def claim3(D):
    print('CLAIM 3 (Lemmas 5 and 6): the leading form is coercive on even-even functions with zero circle means, also for al slightly above 1/2.')
    ok=True; bad=False; X=S.Symbol('X',positive=True)
    def rhs(f):
        out=0
        for (a,b),c in S.Poly(S.expand(S.diff(f,p)),x,p).terms():   # x^a p^b with a even, b odd
            i1=X**(a+b)*S.gamma(R0(a+1,2))*S.gamma(R0(b+1,2))/(2*S.gamma(R0(a+b,2)+1)); i2=S.sqrt(S.pi)*S.gamma(R0(b,2)+1)/(2*S.gamma(R0(b+3,2)))
            out+=c*X*i1*i2
        return S.simplify(-2/S.pi*out)
    c=S.symbols('c0:4')
    for m,k in ((1,0),(1,1),(2,0),(2,2),(3,0),(3,1)):
        f=S.expand(S.re(S.expand((x+S.I*p)**(2*m)))*rho**k); ok&=mean(f)==0 and S.simplify(f.subs({p:0,x:X})-rhs(f))==0
    f=rho; bad=S.simplify(f.subs({p:0,x:X})-rhs(f))!=0
    check(3,'EXACT trace identity on zero-mean polynomials up to degree 8',ok); check(3,'control: it fails for rho, which has nonzero mean',bad)
    def low(a,N,m0):
        g,w=np.polynomial.legendre.leggauss(N+10); s=(g+1)/2; w=w/2; nt=2*N+20; th=(np.arange(nt)+.5)*2*np.pi/nt; Rg,T=np.meshgrid(s,th,indexing='ij'); W=(w[:,None]*Rg*2*np.pi/nt).ravel(); V=[];Vp=[]
        for m in range(m0,N+1,2):
            a0,b0,_=rad(m,m,Rg)
            for n in range(m+2,N+1,2): f,d,_=rad(n,m,Rg); f=f-a0; d=d-b0; V.append((f*np.cos(m*T)).ravel()); Vp.append((d*np.sin(T)*np.cos(m*T)-m*f/Rg*np.sin(m*T)*np.cos(T)).ravel())
        V=np.array(V);Vp=np.array(Vp); n_=(1/(1-a+a*Rg**2)).ravel(); return eigh((Vp*(W*n_))@Vp.T-(V*(W*2*a*n_**2))@V.T,(Vp*W)@Vp.T+(V*W)@V.T,eigvals_only=True,subset_by_index=[0,0])[0]
    L=[low(a,30,2) for a in (.4,.5,.55,.6)]; print('   lowest even ratio at al=0.4,0.5,0.55,0.6: '+', '.join('%.4f'%z for z in L)); check(3,'NUMERICAL even class stays coercive (Galerkin values, not a proof)',min(L)>.5)
    L0=low(.6,30,0); print('   with circle means allowed, al=0.6: %.4f'%L0); check(3,'control: without the zero-mean condition coercivity fails at al=0.6',L0<0)

def claim4(D):
    print('CLAIM 4 (Lemma 7): the lowest odd eigenvalue is positive below al=1/2 and negative above, so it crosses zero.')
    f=1-rho; check(4,'EXACT d_p(nu f_p)+2 al nu^2 f = -2 nu^2 (1-2al(1-x^2)) for f=1-rho',zero(Mop(f)+2*nu**2*(1-2*al*(1-x**2))))
    check(4,'control: the same with 1-al(1-x^2) fails',not zero(Mop(f)+2*nu**2*(1-al*(1-x**2))))
    e=1-al+al*x**2-al*p**2; check(4,'EXACT wall value of e is 1-2al(1-x^2)',zero(S.expand(e.subs(p,S.sqrt(1-x**2)))-(1-2*al*(1-x**2))))
    z=S.Function('z')(p); g=e*z; check(4,'EXACT Jacobi identity: nu g_p^2-2al nu^2 g^2 = nu e^2 z_p^2 + d_p(nu e e_p z^2)',zero(nu*S.diff(g,p)**2-2*al*nu**2*g**2-nu*e**2*S.diff(z,p)**2-S.diff(nu*e*S.diff(e,p)*z**2,p)))
    for ep,als in ((.1,(.52,.57)),(.5,(.70,.77))):
        out=[]
        for a in als:
            k=[k for k in D['sym'] if k['eps']==ep and k['al']==a][0]; v=np.array(k['v']); Q=max(quality(k['N'],v,ep,a)[:3]); w=odd_eigs(k['N'],v,ep,30); out.append((w[0],w[1],Q))
            print('   eps=%g al=%.4f: odd eigenvalues %.3f, %.3f (flow errors %.0e)'%(ep,a,w[0],w[1],Q))
        check(4,'NUMERICAL sign change at eps=%g, second eigenvalue positive'%ep,out[0][0]>.5 and out[1][0]<-.5 and min(o[1] for o in out)>5 and max(o[2] for o in out)<1e-3)

def claim5(D):
    print('CLAIM 5 (Lemma 10): at the stagnation point the common-period constraint leaves only integer exponents.')
    mp.mp.dps=30; ok=True; ctrl=True
    for mu,a1,a2 in ((mp.mpc('1.3','.7'),1,3),(mp.mpf('.5'),2,mp.mpf('.5')),(mp.mpc('2.4','-3'),mp.mpf('.7'),1),(mp.mpf('3.7'),1,mp.mpf('2.5')),(mp.mpc('-1.5','1'),1,2)):
        n=400; ww=[1/(a1*mp.cos(2*mp.pi*i/n)**2+a2*mp.sin(2*mp.pi*i/n)**2) for i in range(n)]; Dd=1/mp.sqrt(mp.mpf(a1)*a2)
        rh=[w**((2-mu)/2) for w in ww]; g=[mp.mpf(0)]*n; E=[mp.expjpi(2*mp.mpf(i)/n) for i in range(n)]
        for m in range(-70,71,2):
            c=sum(rh[i]*E[(-m*i)%n] for i in range(n))/n/(mu*mu-m*m); g=[g[i]+c*E[(m*i)%n] for i in range(n)]
        val=sum(g[i]*ww[i]**(mu/2)*ww[i] for i in range(n))/n/Dd; ok&=abs(val-Dd/mu**2)<1e-12*abs(val); ctrl&=abs(val-Dd/(mu**2+1))>1e-3*abs(val)
    check(5,'NUMERICAL (30 digits) mean of g_1 equals D/mu^2 at five complex exponents',ok); check(5,'control: D/(mu^2+1) is rejected',ctrl)
    a,b=S.symbols('a b',positive=True); ok=True
    for n in range(1,8):
        cs=S.symbols('c0:%d'%(n+1)); G=S.Symbol('G'); P=sum(cs[i]*x**i*p**(n-i) for i in range(n+1)); L=a*S.diff(P,x,2)+b*S.diff(P,p,2)-(G*rho**((n-2)//2) if n%2==0 else 0)
        eq=S.Poly(S.expand(L),x,p).coeffs() if S.expand(L)!=0 else []; eq=list(eq)+([S.expand(mean(P)/t**(n//2))] if n%2==0 else [])
        M=S.Matrix([[S.diff(E,c) for c in cs+(G,)] for E in eq]) if eq else S.zeros(1,n+2)
        ok&=(n+1+(1 if n%2==0 else 0)-M.rank())==2
    check(5,'EXACT for degree n=1..7 exactly two zero-mean polynomials with P(pi) a multiple of R^(n-2)',ok)
    f=x**2-p**2; check(5,'EXACT x^2-p^2 and xp are the ones of degree two',mean(f)==0 and mean(x*p)==0 and S.diff(a*S.diff(f,x,2)+b*S.diff(f,p,2),x)==0)

if __name__=='__main__':
    D=json.load(open(os.path.join(HERE,'flows.json')))
    for c in (claim1,claim2,claim3,claim4,claim5): c(D)
    WHAT={1:'illustration of the Theorem, not a machine proof',2:'identities of Lemmas 2 and 3',3:'identities of Lemmas 5 and 6',4:'identities of Lemma 7, eigenvalue illustration',5:'identities of Lemma 10'}
    print('\nSummary (PASS means that the checks above passed. The general statements, the Theorem included, are proved by hand in proof.md)')
    for n in sorted(RES): print('CLAIM %d: %s (%s)'%(n,'PASS' if all(RES[n]) else 'FAIL',WHAT[n]))
    sys.exit(0 if all(all(v) for v in RES.values()) else 1)
