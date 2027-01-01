#!/usr/bin/env python3
"""Checks for the theorem in proof.md. Run: python3 -I verify.py  (about 10 s on one core).
Exact parts use sympy or interval arithmetic. The collar part is a floating-point test of one explicit
example. The theorems themselves are proved in proof.md, and the claim lines say what is tested here."""
import sys, time
import numpy as np, sympy as sp
from fractions import Fraction as Q
from mpmath import iv, mp, mpf
iv.dps=40; mp.dps=50
T0=time.time(); bad=0
def line(n,ok,txt):
    global bad; bad+=(not ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {txt}",flush=True)
def sub(ok,txt): print(f"   [{'ok' if ok else 'XX'}] {txt}",flush=True); return bool(ok)
zero=lambda e: sp.simplify(e)==0

# ---------------------------------------------------------------- claim 1: the filling
PK,CP,C0,RA,RB,PA=Q(13,10),Q(37,100),Q(61,20),Q(1,4),Q(1,2),Q(1,5)   # eta(1/2), S on [1/2,1], S=C0 r^2 on [1/4,1/2], kinks, -Phi'(1)
def filling():
    """exact coefficients of Phi_0: right piece 1+k(1/r-1)+CP(1-r^2)/6, left piece A2+k2/r-C0 r^4/20, inner piece al+be/r"""
    k=PA-CP/3; k2=k+CP*RB**3/3-C0*RB**5/5; be=k2+C0*RA**5/5
    A2=1+k*(1/RB-1)+CP*(1-RB**2)/6-k2/RB+C0*RB**4/20
    al=A2+k2/RA-C0*RA**4/20-be/RA
    return k,k2,A2,al,be
def Nval(r,u,eta,etap,S,ps,psp):   # formula (2.3) in the variables r, u=sin^2(theta), for numbers or intervals
    F=2-r*r*eta*u; Fr=-(2*r*eta+r*r*etap)*u; Fp=-(2*eta+r*etap*u); g2=Fr*Fr+4*r*r*eta*eta*u*(1-u)
    return 8*S+4*Fr*psp/F+2*ps*(Fp/F-g2/(4*F*F))
def claim1():
    p,z=sp.symbols('rho z',positive=True); f=sp.Symbol('phi'); F=sp.Function('F')(p,z); W=sp.Function('W')(p,z); X=[p,z,f]
    g=sp.diag(W**4*F,W**4*F,W**4*4*p**2/F); gi=g.inv()
    G=[[[sum(gi[i,l]*(g[l,j].diff(X[k])+g[l,k].diff(X[j])-g[j,k].diff(X[l])) for l in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
    Ric=lambda j:sum(G[i][j][j].diff(X[i])-G[i][j][i].diff(X[j])+sum(G[i][i][l]*G[l][j][j]-G[i][j][l]*G[l][j][i] for l in range(3)) for i in range(3))
    R=sum(gi[j,j]*Ric(j) for j in range(3)); lap=W.diff(p,2)+W.diff(p)/p+W.diff(z,2)
    N=-8*lap+4*(F.diff(p)*W.diff(p)+F.diff(z)*W.diff(z))/F+2*W*(F.diff(p)/(p*F)-(F.diff(p)**2+F.diff(z)**2)/(4*F**2))
    ok=sub(zero(F*W**5*R-N),"formula (2.3): F Phi^5 R = N for all axisymmetric F, Phi (S=-Laplacian of Phi)")
    r,th=sp.symbols('r theta',positive=True); e=sp.Function('e'); Fr=2-r**2*sp.sin(th)**2*e(r); u=sp.sin(th)**2
    e1=e(r).diff(r); a,b=Fr.diff(r),Fr.diff(th)/r; Fp=a*sp.sin(th)+b*sp.cos(th)
    ok&=sub(zero(a+(2*r*e(r)+r**2*e1)*u) and zero(Fp/(r*sp.sin(th))+2*e(r)+r*e1*u) and zero(a**2+b**2-a**2-4*r**2*e(r)**2*u*(1-u)),"F_r, F_rho/rho and |grad F|^2 in the variables r and u=sin^2(theta)")
    k,k2,A2,al,be=[sp.Rational(x.numerator,x.denominator) for x in filling()]; q=lambda x:sp.Rational(x.numerator,x.denominator)
    PR=1+k*(1/r-1)+q(CP)*(1-r**2)/6; PL=A2+k2/r-q(C0)*r**4/20; PI=al+be/r; L=lambda h:-(h.diff(r,2)+2*h.diff(r)/r)
    ok&=sub(zero(L(PR)-q(CP)) and zero(L(PL)-q(C0)*r**2) and zero(L(PI)) and all((A-B).subs(r,q(c))==0 and (A-B).diff(r).subs(r,q(c))==0 for A,B,c in ((PR,PL,RB),(PL,PI,RA)))
        and PR.subs(r,1)==1 and PR.diff(r).subs(r,1)==-sp.Rational(1,5),"Phi_0 is C^1, has source S_0, Phi_0(1)=1, Phi_0'(1)=-1/5")
    I=lambda x:iv.mpf(x.numerator)/x.denominator
    def pieces(R_,right):
        _k,_k2,_A2=map(I,filling()[:3])
        if right: return 1+(R_-1)*I((1-PK)/(1-RB)),I((1-PK)/(1-RB)),I(CP),1+_k*(1/R_-1)+I(CP)*(1-R_*R_)/6,-_k/(R_*R_)-I(CP)*R_/3
        return I(PK/(RB-RA))*(R_-I(RA)),I(PK/(RB-RA)),I(C0)*R_*R_,_A2+_k2/R_-I(C0)*R_**4/20,-_k2/(R_*R_)-I(C0)*R_**3/5
    def certify(right,bound,change=None):
        st=[((RB,Q(1)) if right else (RA,RB),(Q(0),Q(1)))]; cnt=0
        while st:
            (a,b),(c,d)=st.pop(); cnt+=1; R_=iv.mpf([I(a).a,I(b).b]); U=iv.mpf([I(c).a,I(d).b]); v=list(pieces(R_,right))
            if change: v=change(v)
            n=Nval(R_,U,*v)
            if n.a>bound: continue
            if n.b<0 or cnt>40000: return False,cnt
            if (b-a)*3>(d-c): m=(a+b)/2; st+=[((a,m),(c,d)),((m,b),(c,d))]
            else: m=(c+d)/2; st+=[((a,b),(c,m)),((a,b),(m,d))]
        return True,cnt
    o1,n1=certify(False,.02); o2,n2=certify(True,.02)
    ok&=sub(o1 and o2,f"interval proof: N_0 > 0.02 on [1/4,1/2] and on [1/2,1], 0<=u<=1, one-sided slopes at 1/2 ({n1}+{n2} boxes)")
    al_,be_=map(I,filling()[3:]); M=2*iv.sqrt(iv.mpf(2))*al_*be_; x1=iv.sqrt(iv.mpf(2))*I(Q(6,25))*(al_+be_/I(Q(6,25)))**2
    ok&=sub(M.a>.2047 and M.b<.2048 and (be_/al_).b<.1 and x1.a>.5,f"Schwarzschild annulus: 0.2047 < 2 sqrt2 a_0 b_0 < 0.2048, b_0/a_0<1/10, area radius at 6/25 > 1/2")
    kk,kk2=filling()[:2]; f1=kk2+C0*RB**5/5
    ok&=sub(f1<Q(921,10000) and f1*Q(25,6)<Q(39,100) and PA/RB==Q(2,5),"-r^2 Phi_0' <= 0.0921 up to r=1/2, so -r Phi'<0.39 and <=2/5, below 1/2: the spheres have H>0")
    e_=sp.Symbol('e1'); Nn=Nval(r,sp.Symbol('u'),e(r),e_,sp.Symbol('S'),sp.Symbol('P'),sp.Symbol('P1')); Fs=2-r*r*e(r)*sp.Symbol('u')
    ok&=sub(zero(Nn.diff(e_,2)+sp.Symbol('P')*r**4*sp.Symbol('u')**2/Fs**2),"N is concave in eta' (used for the smoothing)")
    c=sp.cos(th); Sg=1+c**2; gs=2-sp.sin(th)**2
    ok&=sub(zero(gs-Sg) and 2+4*PR.diff(r).subs(r,1)==sp.Rational(6,5),"on the unit sphere F=Sigma, and H sqrt(Sigma)=2-4/5=6/5")
    o3,_=certify(False,0,lambda v:[v[0],v[1],v[2]*0,v[3],v[4]])
    ok&=sub(not o3,"negative control: without the source S on [1/4,1/2] the curvature becomes negative")
    line(1,ok,"filling of the extremal Kerr horizon sphere with R>=0 around a Schwarzschild annulus of mass > M_2/5 (exact algebra and interval proof for the piecewise functions, the smoothing is in proof.md, Lemma 2)")

# ---------------------------------------------------------------- claim 2: Kerr slice and corner inequality
def claim2():
    r,x,B,w=sp.symbols('r x B w',positive=True)           # x=cos(theta)
    s2=1-x**2; S=r**2+x**2; D=(r-1)**2; A=(r**2+1)**2-D*s2
    g=sp.Matrix([[-(1-2*r/S),1,0,-2*r*s2/S],[1,0,0,-s2],[0,0,S/s2,0],[-2*r*s2/S,-s2,0,A*s2/S]])
    gi=sp.Matrix([[s2,r**2+1,0,1],[r**2+1,D,0,1],[0,0,s2,0],[1,1,0,1/s2]])/S
    ok=sub((g*gi-sp.eye(4)).applyfunc(sp.simplify)==sp.zeros(4),"inverse of the ingoing extremal Kerr metric")
    X=[sp.Symbol('v'),r,x,sp.Symbol('phi')]
    dg=[[[sp.together(g[i,j].diff(X[k])) for k in range(4)] for j in range(4)] for i in range(4)]
    G1=[[[sp.simplify(sum(gi[i,l]*(dg[l][j][k]+dg[l][k][j]-dg[j][k][l]) for l in range(4))/2).subs(r,1) for k in range(4)] for j in range(4)] for i in range(4)]
    g1=g.subs(r,1); gi1=gi.subs(r,1); S1=1+x**2; M=4*B-s2        # 1/N^2=M/S1 at r=1
    N=sp.Symbol('n',positive=True); m0=sp.Symbol('m0',positive=True); n2=lambda e: sp.simplify(e.subs(N,sp.sqrt(S1/m0)).subs(B,(m0+s2)/4)); wf=sp.Function('w')(r)  # m0=4B-sin^2
    N2i=-(s2-2*wf*(r**2+1)+wf**2*D)/S
    ok&=sub(zero(N2i.subs(r,1).subs(sp.Function('w')(1),B)-M/S1),"1/N^2=(4B-sin^2)/Sigma at r=1")
    df=[1,-B,0,0]; Tup=[-N*sum(gi1[i,j]*df[j] for j in range(4)) for i in range(4)]
    K=[1,0,0,sp.Rational(1,2)]; nu=[sp.simplify(K[i]/N-Tup[i]) for i in range(4)]
    ok&=sub(n2(sum(nu[i]*nu[j]*g1[i,j] for i in range(4) for j in range(4))-1)==0 and n2(sp.expand(N*(nu[0]-B*nu[1])))==0,"L=K/N, nu=L-T is a unit vector tangent to the slice")
    # k(Y,Z)=-N Hess(f)(Y,Z) for Y,Z tangent, one of them along S. Hess f(Y,Z)=-Y^iZ^jG^l_ij df_l +Y^iZ^j d_i df_j
    hess=lambda Y,Z: sum(Y[i]*Z[j]*(-sum(G1[l][i][j]*df[l] for l in range(4))) for i in range(4) for j in range(4))
    ex,ep=[0,0,1,0],[0,0,0,1]
    trk=sp.simplify(-N*(hess(ex,ex)/g1[2,2]+hess(ep,ep)/g1[3,3])); h=2*N/S1    # N=sqrt(Sigma/M), so h=2/sqrt(Sigma M)
    ok&=sub(zero(trk+h) and zero(nu[1]-h),"H_K=h=2/sqrt(Sigma(4B-sin^2)), tr_S k=-h")
    zx=n2(-N*hess(nu,ex)); zp=n2(-N*hess(nu,ep))   # zeta_x=-zeta_theta/sin
    ok&=sub(zero(zx-x/m0) and (zero(zp-2*s2/S1**2) or zero(zp+2*s2/S1**2)),"zeta_theta=-sin cos/(4B-sin^2), |zeta_phi|=2 sin^2/Sigma^2")
    ok&=sub(zero(zp**2/g1[3,3]-s2/S1**3),"|zeta_phi part|^2=sin^2/Sigma^3")
    Js=sp.integrate(sp.factor(2*s2/S1**2*2),(x,-1,1))*2*sp.pi/(8*sp.pi)
    ok&=sub(sp.simplify(Js-1)==0,"(1/8 pi) int |zeta_phi| dA = 1 = J")
    # sign of theta_+ on r-spheres: null root alpha=-beta D/((r^2+1)+sqrt A), L^r=beta D sqrtA/(S((r^2+1)+sqrtA))
    q=sp.Symbol('q',positive=True); al=-D/(r**2+1+q); e1=sp.numer(sp.together(al**2*s2+2*al*(r**2+1)+D)); 
    ok&=sub(sp.rem(sp.expand(e1),sp.expand(q**2-A),q)==0 and zero((al*(r**2+1)+D)-D*q/(r**2+1+q)),"outgoing null normal: L^r=beta Delta sqrt(A)/(Sigma(r^2+1+sqrt A)) >=0 on both sides of r=1")
    c=sp.Symbol('c',positive=True); W=(r**2+1)/(D+c)
    ok&=sub(zero((-2*W*(r**2+1)+W**2*D)+(r**2+1)**2*(D+2*c)/(D+c)**2),"slice condition is sin^2 < (r^2+1)^2(Delta+2c)/(Delta+c)^2")
    # bounds with B=100
    m=Q(399)
    h2=Q(4)/m; z2=1+Q(1,4)/m**2; gap=iv.mpf(12)/10-2/iv.sqrt(iv.mpf(399)); ww=iv.sqrt(iv.mpf(h2.numerator)/h2.denominator+iv.mpf(z2.numerator)/z2.denominator)/gap
    ok&=sub(gap.a>1.0998 and ww.b<0.914 and (ww/(iv.mpf(19)/20)).b<0.963,"sqrt(Sigma)(H_F-h)>1.0998, |w|<0.914, |w|/(1-sigma)<0.963<1")
    vs=(2/iv.sqrt(iv.mpf(399)))/gap/(iv.mpf(19)/20); ok&=sub(vs.b<0.096,"inward shell speed v_s<0.096")
    c1=float(Q(6,5)**2)-2*1.2*2/np.sqrt(4-1)-1
    ok&=sub(c1<0,"negative control: the slice with B=1 violates the corner inequality at the equator")
    line(2,ok,"corner inequality at r=1 with exactly extremal Kerr outside (exact algebra and intervals, complete check of Lemma 3 (iii) and (iv))")
    return vs

# ---------------------------------------------------------------- claim 3: numerical test of one collar
def claim3():
    eps=1e-3; Bd=build(eps); ok=True
    mu,nj,j,tp,R,f=data(Bd,eps,.7,'kerr')
    ok&=sub(max(abs(mu).max(),nj.max())<2e-5,f"chi=0 gives vacuum: max(|mu|,|j|)={max(abs(mu).max(),nj.max()):.1e}")
    worst=0;jm=9;tm=9;mm=9
    for X in np.concatenate([np.arange(.1,1.5,.05),[1.49]]):
        mu,nj,j,tp,R,f=data(Bd,eps,X); worst=max(worst,(nj/mu).max() if mu.min()>0 else 9); mm=min(mm,mu.min()); tm=min(tm,tp.min())
        if X<.95: jm=min(jm,(j[:,0]/mu).min())
    ok&=sub(mm>0 and worst<0.97,f"eps=0.001, 0.1<=X<=1.49, grid with the equator: mu>0 and max |j|/mu={worst:.4f} < 0.97")
    ok&=sub(jm>0,"the momentum density points inward")
    ok&=sub(tm>0,"the spheres r=const<1 have theta_+>0 in the collar")
    # angular momentum and energy of the shell
    th=Bd[0]; n=len(th); xs,ws=np.polynomial.legendre.leggauss(24); xs=.05+(xs+1)/2*.94; ws=ws*.47
    Jt=sum(wi*angmom(Bd,eps,X) for X,wi in zip(xs,ws))*eps
    ok&=sub(abs(abs(Jt)-1)<2e-2,f"|angular momentum| of the shell = {abs(Jt):.4f} (limit 1=M^2)")
    mu,nj,j,tp,R,f=data(Bd,eps,.3,'full',sg=.5)
    ok&=sub((nj/mu).max()>1,"negative control: sigma=1/2 breaks the dominant energy condition")
    line(3,ok,"one explicit collar tested in floating point (the collar for all small eps is proved in proof.md, Lemma 5)")

# ---------------------------------------------------------------- claim 4: the first black hole
def claim4():
    t,x,th,ph=sp.symbols('t x theta phi'); R=sp.Function('R')(t,x); E=sp.Function('E')(x); m=sp.Function('m')(x)
    Rt2=2*m/R+2*E; Rtt=-m/R**2
    # Einstein tensor of -dt^2+R'^2/(1+2E)dx^2+R^2 dOmega, components in the comoving frame, standard spherical formulas
    X=[t,x,th,ph]; g=sp.diag(-1,R.diff(x)**2/(1+2*E),R**2,R**2*sp.sin(th)**2); gi=g.inv()
    G=[[[sum(gi[i,l]*(g[l,j].diff(X[k])+g[l,k].diff(X[j])-g[j,k].diff(X[l])) for l in range(4))/2 for k in range(4)] for j in range(4)] for i in range(4)]
    Ric=lambda j,k:sum(G[i][j][k].diff(X[i])-G[i][j][i].diff(X[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(4)) for i in range(4))
    a,Rx,Rtx,Rttx,Rtt_,Rxx,V=sp.symbols('a Rx Rtx Rttx Rtt Rxx V')
    def red(e):  # use R''=-m/R^2 and its x-derivative, R'^2=2m/R+2E
        e=e.subs(R.diff(t,2,x),sp.diff(Rtt,x)).subs(R.diff(x,t,t),sp.diff(Rtt,x)).subs(R.diff(t,2),Rtt)
        e=e.subs(R.diff(t,x),Rtx).subs(R.diff(x,t),Rtx).subs(R.diff(x,2),Rxx).subs(R.diff(x),Rx).subs(R.diff(t),V).subs(R,a)
        Ex=sp.Symbol('Ex'); mx=sp.Symbol('mx'); Es=sp.Symbol('Es'); ms=sp.Symbol('ms')
        e=e.subs(E.diff(x),Ex).subs(m.diff(x),mx).subs(E,Es).subs(m,ms)
        e=e.subs(Ex,V*Rtx-mx/a+ms*Rx/a**2).subs(Es,V**2/2-ms/a); return sp.simplify(e)
    rho=sp.Symbol('mx')/(4*sp.pi*a**2*Rx)
    want={(0,0):4*sp.pi*rho,(1,1):4*sp.pi*rho*Rx**2/(1+V**2-2*sp.Symbol('ms')/a),(2,2):4*sp.pi*rho*a**2,(0,1):0}
    ok=True
    for (i,k),wv in want.items(): ok&=zero(red(Ric(i,k))-wv)
    ok=sub(ok,"the metric with R''=-m/R^2 solves the Einstein-dust equations, density m'/(4 pi R^2 R')")
    d=sp.Symbol('delta',positive=True)
    ok&=sub(sp.expand((1-d)*(1+2*d)-(1+d-2*d**2))==0 and sp.expand(d-2*d**2-d*(1-2*d))==0,"start: 2m/y <= 1/(1+delta-2delta^2) < 1 for 0<delta<1/2, so no sphere is trapped")
    ok&=sub(sp.expand(2*(1+2*d)-sp.Rational(1,2)*16*d-2*(1-2*d))==0,"end: after T1=16 M1 delta the core edge has R <= 2M1(1-2delta) < 2M1")
    st=lambda y:np.where(y<=0,0,np.where(y>=1,1,1/(1+np.exp(np.clip(1/np.clip(y,1e-12,1)-1/np.clip(1-y,1e-12,1),-700,700)))))
    MF,y0,y1,ys,tau,dl=.2047,.47,.50,.45,.01,.002
    def example(M1,f=1.):
        """data (7.1) with core edge f*2M1(1+2delta), evolved by T1=16 M1 delta"""
        yb=2*M1*(1+2*dl)*f; xs=np.unique(np.concatenate([np.linspace(yb*1e-3,1.05*yb,4000),np.linspace(1.05*yb,.55,6000)]))
        yy=np.linspace(0,1,400001)*yb; dd=1-st((yy/yb-1+dl)/dl); mc=np.concatenate([[0],np.cumsum((yy[1:]**2*dd[1:]+yy[:-1]**2*dd[:-1])/2)]); mc*=M1/mc[-1]
        mm=np.where(xs<=yb,np.interp(xs,yy,mc),M1+(MF-M1)*st((xs-y0)/(y1-y0)))
        ww=-xs/(4*M1)*(1-st((xs-ys)/(y0-ys)))+tau*MF/xs**2*st((xs-y0)/(y1-y0))
        start=(2*mm/xs).max()<1 and (np.diff(mm)>=-1e-15).all()
        R_,V_=xs.copy(),ww.copy(); n=400; h=16*M1*dl/n; good=True; ac=lambda R:-mm/R**2
        for _ in range(n):
            k1,l1=V_,ac(R_);k2,l2=V_+h/2*l1,ac(R_+h/2*k1);k3,l3=V_+h/2*l2,ac(R_+h/2*k2);k4,l4=V_+h*l3,ac(R_+h*k3)
            R_=R_+h/6*(k1+2*k2+2*k3+k4);V_=V_+h/6*(l1+2*l2+2*l3+l4); good&=(R_>0).all() and (np.diff(R_)>0).all()
        an=(xs>=yb)&(xs<=y0); sq=np.sqrt(np.maximum(1+ww**2-2*mm/xs,0)); tr=an&(R_<2*M1); out=(R_>2*M1)
        end=tr.any() and (V_[tr]+sq[tr]<0).all() and (V_[out]+sq[out]>0).all() and R_[an].max()>2.2*M1
        return bool(start),bool(good and end)
    for M1 in (.2,.1,.01): ok&=sub(example(M1)==(True,True),f"example M1={M1}: no trapped sphere at the start, no shell crossing, at the end trapped vacuum spheres inside R=2M1 and theta_+>0 outside")
    ok&=sub(not example(.2,.99)[0],"negative control: a core edge below 2M1 is trapped already at the start")
    line(4,ok,"first Schwarzschild hole of mass M1 from a dust core (exact equation and identities, three numerical examples, all M1 up to M_2/5 in proof.md, Lemma 9)")

# ---------------------------------------------------------------- claim 5, 6
def claim5():
    r,x=sp.symbols('r x',positive=True); S=r**2+x**2; s2=1-x**2; D=(r-1)**2
    ok=sub(zero((sp.Matrix([[s2,r**2+1,0,1]])/S).subs(r,1)[1]-2/(1+x**2)) and D.subs(r,1)==0,"at r=1: grad r=(2 d_v+d_phi)/Sigma, null and future, so r decreases along future timelike curves there")
    A=(r**2+1)**2-D*s2
    ok&=sub(sp.expand(A.diff(r)-(4*r*(r**2+1)-2*(r-1)*s2))==0 and sp.expand(A-((r**2+1)**2-(r-1)**2)-(r-1)**2*x**2)==0,"area density of the r-spheres increases in r near and outside r=1")
    # principal part of the (E,B) equations in the comoving dust system (Section 5)
    xi=sp.symbols('x0:3',real=True); e=sp.symbols('e0:6',real=True); b=sp.symbols('b0:6',real=True)
    sy=lambda c:sp.Matrix([[c[0],c[1],c[2]],[c[1],c[3],c[4]],[c[2],c[4],c[5]]]); Em,Bm=sy(e),sy(b)
    def C(M):
        N=sp.Matrix(3,3,lambda i,j:sum(xi[k]*M[l,i]*sp.LeviCivita(j,k,l) for k in range(3) for l in range(3))); return N,(N+N.T)/2
    dot=lambda A,B_:sum(A[i,j]*B_[i,j] for i in range(3) for j in range(3)); N_,S_=C(Bm); x2=sum(q*q for q in xi)
    ok&=sub(sp.expand(dot(Em,S_)+dot(Bm,C(Em)[1]))==0,"<E,C(xi)B>=-<B,C(xi)E>: the (E,B) equations are symmetric")
    rest=x2*dot(Bm,Bm)-dot(N_,N_)-sum(sum(xi[k]*Bm[k,i] for k in range(3))**2 for i in range(3)); skew=dot(N_,N_)-dot(S_,S_)-dot(N_-S_,N_-S_)
    ok&=sub(sp.expand(rest)==0 and sp.expand(skew)==0,"|xi|^2|B|^2=|C(xi)B|^2+two squares, so |C(xi)B|<=|xi||B|: g-spacelike surfaces are spacelike for the system")
    th_=sp.Symbol('theta',real=True); Sg_=1+sp.cos(th_)**2; dens=sp.sqrt(sp.simplify(Sg_*4*sp.sin(th_)**2/Sg_)/sp.sin(th_)**2)*sp.sin(th_)
    Ar=2*sp.pi*sp.integrate(dens,(th_,0,sp.pi)); ok&=sub(zero(Ar-8*sp.pi) and zero(Ar/(16*sp.pi)+4*sp.pi/Ar-1),"S has area 8 pi. With J=1 (claim 2): A=8 pi|J| and A/(16 pi)+4 pi J^2/A=1=M_2^2")
    line(5,ok,"Theorem 1: only these algebraic ingredients are tested here, the theorem is proved in proof.md, Sections 4 to 8")
def claim6(vs):
    X=sp.Symbol('X',positive=True); l=-1/X-1/(1-X)
    ok=sub(zero(l.diff(X,2)+2/X**3+2/(1-X)**3),"log chi_1' is strictly concave, so chi_1'/chi' does not increase and v_s'<=0")
    c0=lambda y: np.exp(-1/y-1/(1-y)) if 0<y<1 else 0.
    Xs=np.linspace(.001,.999,2000); q=np.array([1/.95 if y<=.5 else c0(y)/(.95*c0(y)+.05*c0(y-.5)) for y in Xs]); pos=Xs-3*q*.096
    ok&=sub((np.diff(q)<=1e-12).all() and (np.diff(pos)>0).all() and pos.max()<2,"backward flow over time 3: no crossing, dust stays at X<2 (grid test)")
    ok&=sub((1-5*iv.mpf(96)/1000/30).a>0.98,"Jacobian of the extended backward flow outside the support is >0.98 for times down to -5")
    w=1/iv.sqrt(1-(iv.mpf(98)/100)**2)
    ok&=sub(w.b<5.1 and (1/(2*w)).a>(iv.mpf(1)/11).b,"|v|<=0.98 gives w<=5.1 and n_0-|n|>=1/(2w)>1/11 (Lemma 12, Step 2)")
    en=(iv.mpf(12)/10-2/iv.sqrt(iv.mpf(399)))*iv.log(1+iv.sqrt(iv.mpf(2)))
    ok&=sub(en.a>0.96,f"shell energy (1/8 pi) int (H_F-h) dA > 0.96 (bound {float(mpf(en.a)):.5f})")
    ok&=sub(2-Q(9,10)*3<0 and not (4-Q(9,10)*3<0),"a signal of speed 0.9 from X=2 leaves the shell region before time 0 (control: from X=4 it does not)")
    line(6,ok,"Theorem 2: only the limit flow and the constants are tested here, the theorem is proved in proof.md, Section 9")
# numerical collar: metric ds^2+gamma_s and k as in proof.md, constraints from the full three-dimensional curvature
from numpy.polynomial import chebyshev as Ch
c=1/50; b=-.1
def gK(r,t):  # induced metric and k on v=F(r), coords (r,theta,phi)
    s2=np.sin(t)**2; S=r*r+np.cos(t)**2; D=(r-1)**2; A=(r*r+1)**2-D*s2; w=(r*r+1)/(D+c)
    g=np.zeros(r.shape+(3,3)); g[...,0,0]=-(1-2*r/S)*w*w+2*w; g[...,0,2]=g[...,2,0]=-2*r*s2*w/S-s2; g[...,1,1]=S; g[...,2,2]=A*s2/S
    be=np.zeros(r.shape+(3,)); be[...,0]=-(1-2*r/S)*w+1; be[...,2]=-2*r*s2/S
    N=1/np.sqrt(-((s2-2*w*(r*r+1)+w*w*D)/S))
    return g,be,N
def d1(f,r,t,i,h=1e-3):  # 8th order central difference
    cs=[4/5,-1/5,4/105,-1/280]; o=0
    for m,a in enumerate(cs,1):
        e=m*h; dr,dt=(e,0) if i==0 else (0,e)
        o=o+a*(f(r+dr,t+dt)-f(r-dr,t-dt))
    return o/h
def chris(g,dg):
    gi=np.linalg.inv(g); L=(np.einsum('...ljk->...ljk',dg)+np.einsum('...lkj->...ljk',dg)-np.einsum('...jkl->...ljk',dg))/2
    return gi,np.einsum('...il,...ljk->...ijk',gi,L)
def dgK(r,t):
    dg=np.zeros(r.shape+(3,3,3))
    for i in (0,1): dg[...,i]=d1(lambda a,b_:gK(a,b_)[0],r,t,i)
    return dg
def kK(r,t):
    g,be,N=gK(r,t); _,G=chris(g,dgK(r,t)); db=np.zeros(r.shape+(3,3))
    for i in (0,1): db[...,i]=d1(lambda a,b_:gK(a,b_)[1],r,t,i)
    Db=db-np.einsum('...kij,...k->...ij',G,be)
    return -(Db+np.swapaxes(Db,-1,-2))/(2*N[...,None,None])
def rk(f,y,S):  # integrate through the nodes S
    out=[y]; 
    for a,bb in zip(S[:-1],S[1:]):
        m=4; h=(bb-a)/m
        for _ in range(m):
            k1=f(y);k2=f(y+h/2*k1);k3=f(y+h/2*k2);k4=f(y+h*k3); y=y+h/6*(k1+2*k2+2*k3+k4)
        out.append(y)
    return np.array(out)
def fd(f):  # Fourier derivative along axis 1
    n=f.shape[1]; k=np.fft.fftfreq(n,1/n)*1j; k[n//2]=0
    return np.real(np.fft.ifft(np.fft.fft(f,axis=1)*k.reshape((1,n)+(1,)*(f.ndim-2)),axis=1))
def build(eps,n=50,ns=10):
    th=(np.arange(n)+.5)*2*np.pi/n
    sm=1.5*eps; x=np.cos(np.pi*np.arange(ns)/(ns-1))[::-1]; s=sm*(x+1)/2
    V=Ch.chebvander(x,ns-1); Vi=np.linalg.inv(V); Dm=np.zeros((ns,ns))
    for j in range(ns): e=np.zeros(ns);e[j]=1; Dm[:,j]=Ch.chebval(x,Ch.chebder(e))
    Dm=Dm@Vi*2/sm
    ds=lambda f:np.einsum('ab,b...->a...',Dm,f)
    # Kerr geodesics
    r0=np.ones(n); g,_,_=gK(r0,th); gi=np.linalg.inv(g); u=-gi[...,0]/np.sqrt(gi[...,0,0])[:,None]
    def rhs(y):
        q=y[:,:3];p=y[:,3:]; G=chris(gK(q[:,0],q[:,1])[0],dgK(q[:,0],q[:,1]))[1]
        return np.hstack([p,-np.einsum('aijk,aj,ak->ai',G,p,p)])
    Y=rk(rhs,np.hstack([np.stack([r0,th,0*th],1),u]),s)
    q=Y[...,:3]; per=q.copy(); per[...,1]-=th
    J=np.zeros(q.shape+(3,)); J[...,0]=Y[...,3:]; J[...,1]=fd(per); J[...,1,1]+=1; J[...,2,2]=1
    pull=lambda T:np.einsum('...ia,...ij,...jb->...ab',J,T,J)
    gk=pull(gK(q[...,0],q[...,1])[0]); kk=pull(kK(q[...,0],q[...,1]))
    # filling geodesics in (rho,z), conformal 2-metric P(drho^2+dz^2), P=Phi^4 F, right piece of the filling (r>1/2)
    k_=float(filling()[0]); cp=float(CP); e1=float((1-PK)/(1-RB))
    def fl(a,z):
        r=np.sqrt(a*a+z*z); eta=1+(r-1)*e1; return r,1+k_*(1/r-1)+cp*(1-r*r)/6,-k_/r**2-cp*r/3,eta,2-a*a*eta
    def P(a,z): r,ps,_,_,F=fl(a,z); return ps**4*F
    def rhsF(y):
        a,z,pa,pz=y.T; r,ps,p1,eta,F=fl(a,z)   # la, lz: half log-derivative of P
        la=2*p1*a/r/ps-(2*a*eta+a**3*e1/r)/(2*F); lz=2*p1*z/r/ps-a*a*e1*z/r/(2*F)
        return np.stack([pa,pz,-(la*(pa*pa-pz*pz)+2*lz*pa*pz),-(lz*(pz*pz-pa*pa)+2*la*pa*pz)],1)
    a0=np.sin(th);z0=np.cos(th);f0=1/np.sqrt(P(a0,z0))
    W=rk(rhsF,np.stack([a0,z0,-a0*f0,-z0*f0],1),s); a,z=W[...,0],W[...,1]; _,ps,_,_,F=fl(a,z)
    gf=np.zeros_like(gk); gf[...,0,0]=1; gf[...,1,1]=P(a,z)*(fd(a)**2+fd(z)**2); gf[...,2,2]=ps**4*4*a*a/F
    return th,s,x,V,Vi,Dm,gk,kk,gf,q[...,0]
def R3(g,dg,ddg):  # dg[..i,j,k]=d_k g_ij, ddg[..i,j,k,l]
    gi,G=chris(g,dg); low=(dg.swapaxes(-1,-1)+np.einsum('...lkj->...ljk',dg)-np.einsum('...jkl->...ljk',dg))/2
    dlow=(np.einsum('...ljkm->...ljkm',ddg)+np.einsum('...lkjm->...ljkm',ddg)-np.einsum('...jklm->...ljkm',ddg))/2
    dgi=-np.einsum('...ia,...abm,...bl->...ilm',gi,dg,gi)
    dG=np.einsum('...ilm,...ljk->...ijkm',dgi,low)+np.einsum('...il,...ljkm->...ijkm',gi,dlow)
    Ric=np.einsum('...ijki->...jk',dG)-np.einsum('...ijik->...jk',dG)+np.einsum('...iil,...ljk->...jk',G,G)-np.einsum('...ikl,...lji->...jk',G,G)
    return np.einsum('...jk,...jk',gi,Ric),gi,G
def chi1p(X):
    o=np.zeros_like(X); m=(X>0)&(X<1); o[m]=np.exp(-1/X[m]-1/(1-X[m])); return o
gx,gw=np.polynomial.legendre.leggauss(60)
def quad(f,a,b_): return (b_-a)/2*np.sum(gw*f((b_-a)/2*gx+(a+b_)/2))
def quadp(f,a,b_,m=6):
    e=np.linspace(a,b_,m+1); return sum(quad(f,e[i],e[i+1]) for i in range(m))
def data(B,eps,X,mode='full',sg=.05):
    """constraints at X=s/eps, mode: 'kerr' chi=0, 'fill' chi=1, 'full'"""
    th,s,x,V,Vi,Dm,gk,kk,gf,rr=B; n=len(th)
    c0=quadp(chi1p,0,1)
    f1=lambda y:chi1p(y)/c0; F1=lambda y:0. if y<=0 else (1. if y>=1 else quadp(f1,0,y))
    f=lambda y:(1-sg)*f1(y)+sg*f1(y-.5); F=lambda y:(1-sg)*F1(y)+sg*F1(y-.5)
    sv=np.array([X*eps]); xv=2*sv/(1.5*eps)-1; ev=Ch.chebvander(xv,len(x)-1)@Vi
    at=lambda T:np.einsum('ab,b...->a...',ev,T)
    D=lambda T:np.einsum('ab,b...->a...',Dm,T)
    if mode=='kerr': chi=chp=chi1=ch1p=0.
    elif mode=='fill': chi=1.;chp=0.;chi1=1.;ch1p=0.
    else: chi=F(X);chp=f(np.array([X]))[0]/eps;chi1=F1(X);ch1p=f1(np.array([X]))[0]/eps
    q=D(gf-gk)
    # int_0^s chi q ds
    if mode=='kerr': I=at(0*q)
    elif mode=='fill': I=at(gf-gk)
    else:
        yy=np.concatenate([(e1-e0)/2*gx+(e0+e1)/2 for e0,e1 in zip(np.linspace(0,X,7)[:-1],np.linspace(0,X,7)[1:])]); ww=np.tile(gw,6)*X/12
        cf=np.array([F(y) for y in yy]); E=Ch.chebvander(2*yy/1.5-1,len(x)-1)@Vi
        I=eps*np.einsum('a,ab,b...->...',ww*cf,E,q)[None]
    g=at(gk)+I; gs=at(D(gk))+chi*at(q); gss=at(D(D(gk)))+chi*at(D(q))+chp*at(q)
    dg=np.zeros(g.shape+(3,)); dg[...,0]=gs; dg[...,1]=fd(g)
    dd=np.zeros(g.shape+(3,3)); dd[...,0,0]=gss; dd[...,0,1]=dd[...,1,0]=fd(gs); dd[...,1,1]=fd(fd(g))
    R,gi,G=R3(g,dg,dd)
    k=(1-chi1)*at(kk); dk=np.zeros(k.shape+(3,)); dk[...,0]=(1-chi1)*at(D(kk))-ch1p*at(kk); dk[...,1]=fd(k)
    tr=np.einsum('...ij,...ij',gi,k); k2=np.einsum('...ia,...jb,...ij,...ab',gi,gi,k,k)
    mu=(R-k2+tr**2)/(16*np.pi)
    Dk=dk-np.einsum('...lim,...lj->...ijm',G,k)-np.einsum('...ljm,...il->...ijm',G,k)
    j=(np.einsum('...ab,...abm->...m',gi,Dk)-np.einsum('...jm,...ijm->...i',gi,Dk))/(8*np.pi)  # momentum density
    nj=np.sqrt(np.einsum('...ij,...i,...j',gi,j,j))
    # expansion of the level sets of Kerr r
    f_=at(rr); df=np.zeros(f_.shape+(3,)); df[...,0]=at(D(rr)); df[...,1]=fd(f_)
    Hs=np.zeros(f_.shape+(3,3)); Hs[...,0,0]=at(D(D(rr))); Hs[...,0,1]=Hs[...,1,0]=fd(at(D(rr))); Hs[...,1,1]=fd(fd(f_))
    Hs=Hs-np.einsum('...kij,...k->...ij',G,df); up=np.einsum('...ij,...j->...i',gi,df); nn=np.sqrt(np.einsum('...i,...i',up,df)); nu=up/nn[...,None]
    H=(np.einsum('...ij,...ij',gi,Hs)-np.einsum('...i,...j,...ij',nu,nu,Hs))/nn
    thp=H+tr-np.einsum('...i,...j,...ij',nu,nu,k)
    return mu[0],nj[0],j[0],thp[0],R[0],f_[0]
def angmom(Bd,eps,X):
    """(1/eps) d/dX of the angular momentum: integral of j_phi dA over the sphere s=eps X"""
    th=Bd[0]; n=len(th); mu,nj,j,tp,R,f=data(Bd,eps,X)
    # area density at s=0 is 2 |sin theta| up to O(eps). Half the circle, trapezoid rule in theta.
    return 2*np.pi*np.sum(j[:,2]*2*np.abs(np.sin(th)))*(2*np.pi/n)/2
if __name__=='__main__':
    claim1(); vs=claim2(); claim3(); claim4(); claim5(); claim6(vs)
    print('all claims pass' if not bad else f'{bad} claim(s) FAIL'); print(f'time {time.time()-T0:.0f} s',file=sys.stderr); sys.exit(1 if bad else 0)
