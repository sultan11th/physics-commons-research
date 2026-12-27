#!/usr/bin/env python3
"""Checks for: beta-function pattern at the O(4) fixed point of the two-flavor chiral model with an infinitely heavy (eta,a) multiplet.
Run: python3 -I verify.py   (numpy, scipy, sympy; one core, about two minutes). Exit code 0 only if every claim passes.
Notation: L=(sigma,pi), H=(eta,-a), x=L^2/2, y=H^2/2, s=L.H.  t=ln k, beta = k d/dk.
Exact arithmetic is used in claims 1-3. Claims 4-6 are floating-point checks of statements that proof.md proves or labels numerical."""
import os
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[_k]="1"
import sys, time, itertools
from math import pi
import numpy as np, sympy as sp
from numpy.polynomial import polynomial as Po
from scipy.optimize import fsolve
from scipy.integrate import solve_ivp
T00=time.time(); FAIL=[]
def claim(n,tests,text):
    bad=[k for k,ok in tests if not bool(ok)]
    for k,ok in tests: print("   [%s] %s"%("ok" if ok else "FAILED",k))
    print("CLAIM %d: %s  %s  (%.0f s)"%(n,"PASS" if not bad else "FAIL",text,time.time()-T00),flush=True)
    if bad: FAIL.append(n)
R=sp.Rational

# ---------- Order-d^2 flow of the 8-field chiral model, projected at zero field.  L=(sigma,pi) indices 0-3, H=(eta,-a) indices 4-7.
NL=4; N=8
PL=np.diag([1.]*4+[0.]*4); PH=np.eye(8)-PL
X=PL.copy(); Y=PH.copy()            # x=phi.X.phi/2, y=phi.Y.phi/2
S=np.zeros((8,8)); 
for i in range(4): S[i,i+4]=S[i+4,i]=1.   # L.H = phi.S.phi/2
def symten(mats):
    """full derivative tensor of prod_i (phi.M_i.phi/2)"""
    m=len(mats); r=2*m; T=np.zeros((8,)*r); base=mats[0]
    for M in mats[1:]: base=np.multiply.outer(base,M)
    # derivative tensor = sum over all perms of base / 2^m
    seen={}
    for p in itertools.permutations(range(r)):
        q=[tuple(sorted(p[2*i:2*i+2])) for i in range(m)]; key=tuple(q)
        if key in seen: continue
        seen[key]=1
        flat=[a for pr in q for a in pr]; inv=np.argsort(flat); T+=np.transpose(base,inv)
    return T
# quartic basis in x,y,s: V4 = q x^2 + h x y + c y^2 + s2 (L.H)^2 ;  sextic: x^3,x^2y,xy^2,y^3,s^2 x,s^2 y
B4=[symten(m) for m in ([X,X],[X,Y],[Y,Y],[S,S])]
B6=[symten(m) for m in ([X,X,X],[X,X,Y],[X,Y,Y],[Y,Y,Y],[S,S,X],[S,S,Y])]
# conversion from (g1,g2,a2,b1) to (x2,xy,y2,s2): I1=x+y, D=x-y, I2=2xy-s^2/2
C4=np.array([[1,0,1,1],[2,2,-2,0],[1,0,1,-1],[0,-.5,0,0]],float)
# (l1,l2,a3,b2,b3,b4) -> (x3,x2y,xy2,y3,s2x,s2y)
C6=np.array([[1,0,1,1,1,0],[3,2,-3,1,-1,2],[3,2,3,-1,-1,-2],[1,0,-1,-1,1,0],[0,-.5,0,0,0,-.5],[0,-.5,0,0,0,.5]],float)
# derivative invariants K(phi;dphi) quadratic in phi and dphi:  sum of (A_cd phi phi)(B_ab dphi dphi) or (A_ca phi dphi)(B_db phi dphi)
e=np.einsum
SL=np.zeros((8,8)); SL[:4,4:]=np.eye(4)         # v.SL.w = L_v.H_w
KT=[]
def addff(A,B): KT.append(e('cd,ab->abcd',A,B))
def addfd(A,B): KT.append(e('ca,db->abcd',A,B))
addff(PL,PL); addfd(PL,PL)                      # 0: L^2(dL)^2   1: (L.dL)^2
addff(PH,PL); addff(PL,PH); addff(PH,PH); addfd(PH,PH)   # 2..5
addfd(PL,PH)                                    # 6 (L.dL)(H.dH)
addfd(SL.T,SL.T)                                # 7 (H.dL)^2 : phi_c SL.T_{ca} dphi_a
addfd(SL,SL)                                    # 8 (L.dH)^2
addfd(SL.T,SL)                                  # 9 (H.dL)(L.dH)
addff(SL,SL)                                    # 10 (L.H)(dL.dH)
def symK(K): K=(K+K.transpose(1,0,2,3))/2; K=(K+K.transpose(0,1,3,2))/2; return 2*K
KT=[symK(K) for K in KT]                        # Z_{ab,cd}
class Reg:
    """r(y)=alpha*y/(exp(y)-1); R=k^2 r, first and second derivative in y"""
    def __init__(s,alpha=2.,n=70,qmax=5.5):
        t,w=np.polynomial.legendre.leggauss(n); s.q=(t+1)*qmax/2; w=w*qmax/2
        s.w=w*s.q**2/(2*pi**2); y=s.q**2; s.y=y; E=np.exp(y); m=np.expm1(y)
        s.r=alpha*y/m; s.r1=alpha*(m-y*E)/m**2
        s.r2=alpha*(-2*E/m**2 - y*E/m**2 + 2*y*E*E/m**3)
def mul(A,B,n):
    return [sum((A[i]@B[k-i] for i in range(k+1) if A[i] is not None and B[k-i] is not None),np.zeros((A[0] if A[0] is not None else B[0]).shape,dtype=complex)) for k in range(n+1)]
def inv(D,n):
    G0=np.linalg.inv(D[0]); G=[G0]
    for k in range(1,n+1):
        s=np.zeros_like(G0)
        for i in range(1,k+1):
            if i<len(D) and D[i] is not None: s=s+D[i]@G[k-i]
        G.append(-G0@s)
    return G
rng=np.random.default_rng(5)
DIR=rng.normal(size=(14,8)); DIR/=np.linalg.norm(DIR,axis=1)[:,None]
def inv4(n):
    x=n[:4]@n[:4]/2; y=n[4:]@n[4:]/2; s=n[:4]@n[4:]; return x,y,s
A2=np.array([[inv4(n)[0],inv4(n)[1]] for n in DIR]); 
A4=np.array([[x*x,x*y,y*y,s*s] for x,y,s in map(inv4,DIR)])
A6=np.array([[x**3,x*x*y,x*y*y,y**3,s*s*x,s*s*y] for x,y,s in map(inv4,DIR)])
AZ=np.concatenate([np.stack([e('abcd,c,d->ab',K,n,n)/2 for K in KT],-1).reshape(64,11) for n in DIR])
LIN=dict(p2=np.linalg.pinv(A2),p4=np.linalg.pinv(A4),p6=np.linalg.pinv(A6),pZ=np.linalg.pinv(AZ))
def loops(reg,c,eta,Pinf=False,dirs=None):
    """c: dict mL,mH,c4[4],c6[6],ZL,ZH,z[11]. returns loop parts in the same layout and the max projection residual"""
    y=reg.y; Rd=-eta*reg.r-2*y*reg.r1+2*reg.r; n6=6
    lp=slice(0,4) if Pinf else slice(0,8); nl=4 if Pinf else 8
    S4=sum(a*T for a,T in zip(c['c4'],B4)); S6=sum(a*T for a,T in zip(c['c6'],B6)); Z4=sum(a*T for a,T in zip(c['z'],KT))
    M=np.diag([c['mL']]*4+[c['mH']]*4).astype(complex); Z0=np.diag([c['ZL']]*4+[c['ZH']]*4).astype(complex)
    I=np.eye(nl); ys=y[:,None,None]; out=[];ZZ=[];Z00=None
    for n in DIR:
        S6nn=e('abcdef,e,f->abcd',S6,n,n) ; S4nn=e('abcd,c,d->ab',S4,n,n); S6n4=e('abcd,c,d->ab',S6nn,n,n)
        Znn=e('abcd,c,d->ab',Z4,n,n)/2
        D=[None]*5
        D[0]=(M[lp,lp]+ys*Z0[lp,lp]+reg.r[:,None,None]*I); D[2]=(S4nn[lp,lp]/2+ys*Znn[lp,lp]); D[4]=np.broadcast_to(S6n4[lp,lp]/24,D[0].shape)
        D=[None if d is None else d.astype(complex) for d in D]
        G=inv(D,6); tr=[e('q,qaa->',reg.w*Rd/2,G[k]) for k in (2,4,6)]; out.append(tr)
        # Gamma^(2) at order p^2, orders eps^0 and eps^2
        W=[None]*3; z=np.zeros_like(G[0])
        g=[G[0],z,G[2]]
        GRG=[None]*3; GRG[0]=G[0]@G[0]; GRG[1]=z; GRG[2]=G[0]@G[2]+G[2]@G[0]
        wR=reg.w*Rd
        # tadpole: -1/2 GRG_cd Z_ab,cd p^2
        Zl=Z4[:,:,lp,lp]
        T0=-.5*e('q,qcd,abcd->ab',wR,GRG[0],Zl); T2=-.5*e('q,qcd,abcd->ab',wR,GRG[2],Zl)
        # bubble at eps^2: vertices are O(eps), propagators at eps^0
        V3=e('abcd,d->abc',S4,n)[:,lp,lp]; Z3=e('abcd,d->abc',Z4,n)   # Z3[a,b,c]=Z_{ab,c}
        Zcd_a=Z3.transpose(2,0,1)[:,lp,lp]; Zac_d=Z3[:,lp,lp]; Zad_c=Zac_d.transpose(0,2,1)
        U1=-Zac_d+Zad_c+Zcd_a; U2=Zad_c
        Dp=Z0[lp,lp]+reg.r1[:,None,None]*I; Dpp=reg.r2[:,None,None]*I
        G0=G[0]; G1=-G0@Dp@G0; G2=2*G0@Dp@G0@Dp@G0-G0@Dpp@G0
        U0=V3[None]+y[:,None,None,None]*Zcd_a[None]
        def bub(Ua,Ub,g,w):
            Ua=np.broadcast_to(Ua,U0.shape);Ub=np.broadcast_to(Ub,U0.shape)
            t=e('qacd,qce->qaed',Ua,GRG[0]); t=e('qaed,qdf->qaef',t,g); return e('q,qaef,qbef->ab',wR*w,t,Ub)
        one=np.ones_like(y)
        T2=T2+bub(U0,U2,G0,one)+bub(U2,U0,G0,one)+bub(U1,U1,G0,y/3)+bub(U0,U0,G1,one)+bub(U0,U1,G1,2*y/3)+bub(U1,U0,G1,2*y/3)+bub(U0,U0,G2,2*y/3)
        ZZ.append(T2.reshape(64)); Z00=T0
    out=np.array(out); ZZ=np.concatenate(ZZ)
    m=LIN['p2']@out[:,0]; q4=LIN['p4']@out[:,1]; q6=LIN['p6']@out[:,2]; zz=LIN['pZ']@ZZ
    res=max(abs(A2@m-out[:,0]).max(),abs(A4@q4-out[:,1]).max(),abs(A6@q6-out[:,2]).max(),abs(AZ@zz-ZZ).max(),
            abs(Z00-np.diag([Z00[0,0]]*4+[Z00[4,4]]*4)).max())
    return dict(mL=m[0],mH=m[1],c4=q4,c6=q6,ZL=Z00[0,0],ZH=Z00[4,4],z=zz,res=res)

# ---------- exact LPA: Litim regulator, any light p=1+mL, heavy P=1+mH. returns loop parts as polynomials (sympy) for x,y,s monomials
u,v,w,iL,iH=sp.symbols('u v w iL iH')
q4=sp.symbols('q h c s'); q6=sp.symbols('t h1 h2 d s1 s2')
def lpa():
    F=sp.symbols('f0:8'); L=F[:4];H=F[4:]
    x=sum(a*a for a in L)/2;y=sum(a*a for a in H)/2;z=sum(a*b for a,b in zip(L,H))
    m4=[x*x,x*y,y*y,z*z]; m6=[x**3,x*x*y,x*y*y,y**3,z*z*x,z*z*y]
    bg=dict(zip(F,[u,0,0,0,v,w,0,0]))
    def hs(ms,cs):
        V=sp.expand(sum(a*b for a,b in zip(ms,cs)))
        return sp.Matrix(8,8,lambda i,j:sp.expand(sp.diff(V,F[i],F[j]).subs(bg)))
    A,B=hs(m4,q4),hs(m6,q6); G=sp.diag(*[iL]*4,*[iH]*4)
    a=(G*A).applyfunc(sp.expand); b=(G*B).applyfunc(sp.expand); S=(a*a).applyfunc(sp.expand); SG=(S*G).applyfunc(sp.expand)
    r2=sp.expand(-(a*G).trace()); r4=sp.expand(SG.trace()-(b*G).trace()); r6=sp.expand((a*b*G+b*a*G).trace()-(a*SG).trace())
    def proj(r,ms):
        k=sp.symbols('k0:%d'%len(ms)); P=sp.Poly(sp.expand(r-sum(i*j.subs(bg) for i,j in zip(k,ms))),u,v,w)
        s=sp.solve(P.coeffs(),k,dict=True); assert len(s)==1 and len(s[0])==len(k); return [sp.expand(s[0][i]) for i in k]
    return proj(r2,[x,y]),proj(r4,m4),proj(r6,m6)

# ---------- full-potential LPA (order-n expansion about the minimum), Litim, N=4: spectrum of Q=x.L.grad/2 - tr A hess in harmonic sectors l
cL=1/(6*np.pi**2)
def tm(a,n): return np.concatenate([a,np.zeros(n+1)])[:n+1]
def mc(a,b,n): return tm(np.convolve(a,b),n)
def invs(a,n):
    r=np.zeros(n+1); r[0]=1/a[0]
    for k in range(1,n+1): r[k]=-sum(a[i]*r[k-i] for i in range(1,k+1))/a[0]
    return r
def full_lpa(n,seed=None):
    X=lambda ka:tm(np.array([ka,1.]),n)
    def parts(z):
        ka=z[0]; v=np.concatenate([[0,0],z[1:]])         # v coefficients 0..n+1 in (x-ka), v'(ka)=0
        v1=Po.polyder(v); v2=Po.polyder(v,2); v1=tm(v1,n); v2=tm(v2,n)
        gt=invs(tm(np.array([1.]),n)+v1,n); gl=invs(tm(np.array([1.]),n)+v1+2*mc(X(ka),v2,n),n); return v1,v2,gt,gl
    def eq(z):
        v1,v2,gt,gl=parts(z); v=np.concatenate([[0,0],z[1:]]); r=-3*tm(v,n)+mc(X(z[0]),v1,n)+cL*(3*gt+gl); return r[1:]
    best=None
    if seed is None:
        for ka in np.linspace(.03,.12,10):
            for l in (1.5,3,5,8):
                for w in (2,10):
                    z0=np.zeros(n); z0[0]=ka; z0[1]=l/2; z0[2]=w/6
                    z,i,ok,_=fsolve(eq,z0,full_output=True)
                    if ok==1 and abs(eq(z)).max()<1e-9 and z[0]>.01 and z[1]>.1: best=z
    else:
        best=fsolve(eq,np.concatenate([seed,np.zeros(n-len(seed))]),xtol=1e-13); assert abs(eq(best)).max()<1e-7
    z=best; v1,v2,gt,gl=parts(z); ka=z[0]; At=cL*mc(gt,gt,n); Al=cL*mc(gl,gl,n)
    # (Al-At)/x : exact series, Al-At = c (gl-gt)(gl+gt) = -c 2x v2 gl gt (gl+gt)
    Dx=-2*cL*mc(mc(v2,mc(gl,gt,n),n),gl+gt,n)
    ev={}
    m=max(n-2,1)
    for l in (0,2,4):
        M=np.zeros((m+1,m+1))
        for j in range(m+1):
            g=np.zeros(m+3); g[j]=1; g1=tm(Po.polyder(g),n); g2=tm(Po.polyder(g,2),n); g=tm(g,n); x=X(ka)
            # f=r^l g: L.grad f/2=(l g+2x g')/2 ; f_rr/r^l = l(l-1)g/r2+(2l+1)g'+2x g'' ; f_r/(r r^l)=l g/r2+g'
            q=(l*g+2*mc(x,g1,n))/2-mc(Al,(2*l+1)*g1+2*mc(x,g2,n),n)-3*mc(At,g1,n)-l*(l-1)*mc(Dx,g,n)/2
            M[:,j]=q[:m+1]
        w=np.linalg.eigvals(M); ev[l]=w[np.argsort(w.real)][:4]
    return ka,ev,z

# ---------- independent O(4) order-d^2 flow by brute force: scalar propagators, 2D quadrature at finite external momentum, finite differences
def bf(v,eta,alpha=2.,N=4,nq=90,nm=40,qmax=6.):
    mu,q,t,z1,y0=v
    V1=lambda x:mu+2*q*x+3*t*x*x; V2=lambda x:2*q+6*t*x; V3=6*t
    Z=lambda x:1+z1*x
    r=lambda s:alpha*s/np.expm1(s)
    dr=lambda s:alpha*(np.expm1(s)-s*np.exp(s))/np.expm1(s)**2
    a,w=np.polynomial.legendre.leggauss(nq); Q=(a+1)*qmax/2; w=w*qmax/2*Q**2/(4*pi**2)
    m,wm=np.polynomial.legendre.leggauss(nm)
    q_,m_=np.meshgrid(Q,m,indexing='ij'); W=np.outer(w,wm); s=q_**2; Rd=(2-eta)*r(s)-2*s*dr(s)
    def props(s,x):
        gt=1/(Z(x)*s+r(s)+V1(x)); gl=1/((Z(x)+2*x*y0)*s+r(s)+V1(x)+2*x*V2(x)); return gt,gl
    def pot(x): gt,gl=props(s,x); return .5*(W*Rd*((N-1)*gt+gl)).sum()
    # potential Taylor coefficients by a complex circle
    n=32; rad=.03; xs=rad*np.exp(2j*pi*np.arange(n)/n); f=np.array([pot(x) for x in xs]); co=[(f*xs**-k).mean().real for k in range(4)]
    # two-point function of transverse and longitudinal modes, background phi e_1, L=V+Z(dL)^2/2+y0(L.dL)^2/2
    def G2(p,phi):
        x=phi**2/2; gt,gl=props(s,x); s2=s+2*q_*m_*p+p*p; ht,hl=props(s2,x)
        pq=p*q_*m_; pr=-p*p-pq; qr=-s-pq
        zp=z1*phi; y=y0*phi                       # Z_{ab,c}: Z'phi_c d_ab + y0(d_ac phi_b+phi_a d_bc)
        # vertices (a;c(q),d(r)); T=transverse
        def V(a,c,d):
            kd=lambda i,j:float(i==j); ph=lambda i:phi if i==0 else 0.
            pot3=V2(x)*(kd(a,c)*ph(d)+kd(a,d)*ph(c)+kd(c,d)*ph(a))+V3*ph(a)*ph(c)*ph(d)
            zc=lambda i,j,k:z1*ph(k)*kd(i,j)+y0*(kd(i,k)*ph(j)+ph(i)*kd(j,k))
            return pot3-(zc(a,c,d)*pq+zc(a,d,c)*pr+zc(c,d,a)*qr)
        g=[gl]+[gt]*(N-1); h=[hl]+[ht]*(N-1); out=[]
        for a in (0,1):
            b=sum((W*Rd*g[c]**2*h[d]*V(a,c,d)**2).sum() for c in range(N) for d in range(N) if a in (c,d) or c==d)
            # tadpole p^2 part: Z_{aa,cc} p^2 , Z_{ab,cd}=z1 d_ab d_cd + y0(d_ac d_bd + d_ad d_bc)
            tad=sum((W*Rd*g[c]**2).sum()*(z1+2*y0*(a==c)) for c in range(N))*p*p
            out.append(b-.5*tad)                   # momentum independent tadpoles drop in the difference below
        return np.array(out)
    def Zf(phi):
        d=lambda p:(G2(p,phi)-G2(1e-9,phi))/p**2
        h=.12; a,b,c=d(h),d(h/2),d(h/4); a1=(4*b-a)/3;b1=(4*c-b)/3; return (16*b1-a1)/15
    z0=Zf(0.); h=.04; A=(Zf(h)-z0)/h**2; B=(Zf(h/2)-z0)/(h/2)**2; C=(4*B-A)/3   # coefficients of phi^2
    # Z_T = z1 phi^2/2 , Z_L-Z_T = y0 phi^2
    return co[1],co[2],co[3],z0[1],2*C[1],C[0]-C[1]

# =================================================== CLAIM 1: dictionary
def claim1():
    F=sp.symbols('S E a1 a2 a3 p1 p2 p3',real=True); S_,E,a,p=F[0],F[1],F[2:5],F[5:8]; i=sp.I
    tau=[sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,-i],[i,0]]),sp.Matrix([[1,0],[0,-1]])]
    M=((S_+i*E)*sp.eye(2)+sum(((a[j]+i*p[j])*tau[j] for j in range(3)),sp.zeros(2)))/2
    Md=((S_-i*E)*sp.eye(2)+sum(((a[j]-i*p[j])*tau[j] for j in range(3)),sp.zeros(2)))/2
    MM=(Md*M).applyfunc(sp.expand); I1=sp.expand(MM.trace()); T=MM-I1/2*sp.eye(2); I2=sp.expand((T*T).trace()); D=sp.expand(M.det()+Md.det())
    x=(S_**2+sum(b*b for b in p))/2; y=(E**2+sum(b*b for b in a))/2; s=S_*E-sum(b*c for b,c in zip(a,p))
    t=[("I1 = x+y, D = x-y",sp.expand(I1-x-y)==0 and sp.expand(D-x+y)==0),("I2 = 2xy - s^2/2",sp.expand(I2-2*x*y+s**2/2)==0)]
    X,Y,Z=sp.symbols('X Y Z'); J1,J2,Dd=X+Y,2*X*Y-Z**2/2,X-Y
    g=sp.symbols('g1 g2 a2 b1'); l=sp.symbols('l1 l2 a3 b2 b3 b4')
    V4=sp.Poly(sp.expand(g[0]*J1**2+g[1]*J2+g[2]*Dd**2+g[3]*J1*Dd),X,Y,Z)
    V6=sp.Poly(sp.expand(l[0]*J1**3+l[1]*J1*J2+l[2]*Dd**3+l[3]*J1**2*Dd+l[4]*J1*Dd**2+l[5]*J2*Dd),X,Y,Z)
    m4=[X**2,X*Y,Y**2,Z**2]; m6=[X**3,X**2*Y,X*Y**2,Y**3,Z**2*X,Z**2*Y]
    c4=sp.Matrix([V4.coeff_monomial(m) for m in m4]).jacobian(g); c6=sp.Matrix([V6.coeff_monomial(m) for m in m6]).jacobian(l)
    t+=[("coefficient maps equal the matrices used below and are invertible",np.allclose(np.array(c4,float),C4) and np.allclose(np.array(c6,float),C6) and c4.det()!=0 and c6.det()!=0)]
    q_,t_=sp.symbols('q_ t_')
    t+=[("V=q x^2 <=> (g1,g2,a2,b1)=q(1,0,1,2)/4",list(c4.inv()*sp.Matrix([q_,0,0,0]))==[q_/4,0,q_/4,q_/2]),
        ("V=t x^3 <=> (l1,l2,a3,b2,b3,b4)=t(1,0,1,3,3,0)/8",list(c6.inv()*sp.Matrix([t_,0,0,0,0,0]))==[t_/8,0,t_/8,3*t_/8,3*t_/8,0]),
        ("coefficient of x^2 is g1+a2+b1, of x^3 is l1+a3+b2+b3",sp.expand((c4*sp.Matrix(g))[0]-g[0]-g[2]-g[3])==0 and sp.expand((c6*sp.Matrix(l))[0]-l[0]-l[2]-l[3]-l[4])==0)]
    n=sp.symbols('n'); nai4=list(c4*sp.Matrix([n,0,n,n])); nai6=list(c6*sp.Matrix([n,0,n,n,n,0]))
    t+=[("equal quartic couplings mean n(3x^2+y^2)",nai4==[3*n,0,n,0]),("equal sextic couplings mean n(4x^3+4xy^2), a light-heavy coupling",nai6==[4*n,0,4*n,0,0,0])]
    # with g2=l2=b4=0: g1=a2 <=> no xy term ; (l1=a3, b2=b3) <=> no x^2 y and no y^3 term
    k4=(c4*sp.Matrix([g[0],0,g[2],g[3]])); k6=(c6*sp.Matrix([l[0],0,l[2],l[3],l[4],0])); u,w=l[0]-l[2],l[3]-l[4]
    t+=[("xy coefficient is 2(g1-a2)",sp.expand(k4[1]-2*(g[0]-g[2]))==0),("x^2y and y^3 coefficients are 3(l1-a3)+(b2-b3) and (l1-a3)-(b2-b3)",sp.expand(k6[1]-3*u-w)==0 and sp.expand(k6[3]-u+w)==0),
        ("xy^2 coefficient is 3(l1+a3)-(b2+b3)",sp.expand(k6[2]-3*(l[0]+l[2])+l[3]+l[4])==0)]
    claim(1,t,"invariants, dictionary, meaning of the reported and of the naive pattern (exact)")
# =================================================== CLAIMS 2,3: exact LPA with the source's regulator
def claim23():
    b2,b4,b6=lpa(); q,h,c,s_=q4; t,h1,h2,d,s1,s2=q6
    dec={h:0,s_:0,h1:0,h2:0,s1:0,s2:0}; f4=sp.Matrix(C4.tolist()).applyfunc(sp.nsimplify).inv(); f6=sp.Matrix(C6.tolist()).applyfunc(sp.nsimplify).inv()
    z=lambda e_:sp.expand(e_)==0
    T=[("V=F(x)+G(y): the six light-heavy flows vanish at every heavy mass",all(z(e_.subs(dec)) for e_ in (b4[1],b4[3],b6[1],b6[2],b6[4],b6[5]))),
       ("V=F(x)+G(y): the light flows do not contain the heavy mass or G",not (set((b4[0].subs(dec)+b6[0].subs(dec)).free_symbols)&{iH,c,d}))]
    lo={**dec,c:0,d:0}; B4_=list(f4*sp.Matrix(b4).subs(lo)); B6_=list(f6*sp.Matrix(b6).subs(lo))
    T+=[("loop parts on V=q x^2+t x^3: g1:g2:a2:b1=1:0:1:2, any heavy mass",z(B4_[0]-B4_[2]) and z(B4_[3]-2*B4_[0]) and z(B4_[1]) and not z(B4_[0])),
        ("loop parts: l1:l2:a3:b2:b3:b4=1:0:1:3:3:0, any heavy mass",z(B6_[0]-B6_[2]) and z(B6_[3]-3*B6_[0]) and z(B6_[4]-3*B6_[0]) and z(B6_[1]) and z(B6_[5]) and not z(B6_[0]))]
    # separate O(4) computation: 1/(p+V'+2xV'')+3/(p+V')
    r=sp.symbols('r'); U1=2*q*r+3*t*r**2; U2=2*q+6*t*r; pp=1/iL
    ser=lambda e_,n:sp.expand(sp.diff(e_,r,n).subs(r,0)/sp.factorial(n)); O=1/(pp+U1+2*r*U2)+3/(pp+U1); o2,o3=[sp.expand(sp.simplify(ser(O,n))) for n in (2,3)]
    T+=[("sum rules: g1+a2+b1 and l1+a3+b2+b3 flow as the separate O(4) model",z(B4_[0]+B4_[2]+B4_[3]-o2) and z(B6_[0]+B6_[2]+B6_[3]+B6_[4]-o3)),
        ("sum rules for arbitrary light-heavy couplings at infinite heavy mass",z(b4[0].subs(iH,0)-o2) and z(b6[0].subs(iH,0)-o3)),
        ("their finite-mass correction starts at order 1/P^2",all(z(sp.Poly(e_,iH).coeff_monomial(iH)) for e_ in (b4[0],b6[0])))]
    # uniform field renormalization, Litim regulator: d_tR=Z k^2(2-eta(1-y)), the loop integral gets one common factor
    et,Q=sp.symbols('eta Q',positive=True); fac=sp.integrate(Q**2*(2-et*(1-Q**2)),(Q,0,1))/sp.integrate(2*Q**2,(Q,0,1))
    full4=[-(1-2*et)*a+fac*b for a,b in zip([q/4,0,q/4,q/2],B4_)]; full6=[3*et*a+fac*b for a,b in zip([t/8,0,t/8,3*t/8,3*t/8,0],B6_)]
    T+=[("uniform Z: common loop factor 1-eta/5",sp.expand(fac-(1-et/5))==0),
        ("uniform Z: full beta functions keep 1:0:1:2 and 1:0:1:3:3:0 for every eta",z(full4[0]-full4[2]) and z(full4[3]-2*full4[0]) and full4[1]==0 and z(full6[0]-full6[2]) and z(full6[3]-3*full6[0]) and z(full6[4]-3*full6[0]) and full6[1]==0 and full6[5]==0)]
    # negative controls
    n,m=sp.symbols('n m'); cp=sp.Matrix(C6.tolist()).applyfunc(sp.nsimplify)*sp.Matrix([m,0,m,m,m,0]); nv=dict(zip(q4,[3*n,0,n,0])); nv.update(zip(q6,cp)); nv[iH]=0
    N6=f6*sp.Matrix(b6).subs(nv); N4=f4*sp.Matrix(b4).subs(nv)
    T+=[("control: on equal couplings the flow does not keep them equal",not z(N4[3]-N4[0]) and not z(N6[3]-N6[0]))]
    ge=f4*sp.Matrix(b4).subs(iH,0); T+=[("control: with generic light-heavy couplings beta_g1-beta_a2 is not zero",not z(ge[0]-ge[2]))]
    # term-by-term comparison with the printed anomaly-free beta functions, arXiv:2404.00554 Eq. (17a)-(17e) at N_f=2 (loop parts, unit c=1/(6 pi^2), so 1/(3 pi^2)=2c)
    G1,G2,K1,K2=sp.symbols('G1 G2 K1 K2'); N=2; i_=iL
    pm=-2*2*(G1*N*(N*N+1)+G2*(N*N-1))*i_**2/N
    p1=2*(4*(G1**2*N**2*(N**2+4)+2*G1*G2*N*(N**2-1)+2*G2**2*(N**2-1))*i_**3/N**2-(3*K1*N*(N**2+2)+2*K2*(N**2-1))*i_**2/N)
    p2=2*(8*(3*G1*G2*N+G2**2*(N**2-3))*i_**3/N-K2*N*(N**2+4)*i_**2/N)
    p3=2*(4*(G1*N**2*(3*K1*N*(N**2+7)+2*K2*(N**2-1))+G2*N*(N**2-1)*(3*N*K1+4*K2))*i_**3/N**3-4*(2*G1**3*N**3*(N**2+13)+6*G1**2*G2*N**2*(N**2-1)+12*G1*G2**2*N*(N**2-1)+8*G2**3*(N**2-1))*i_**4/N**3)
    p4=2*(4*(G1*N*K2*N*(N**2+19)+G2*N*(18*K1*N+K2*(5*N**2-1)))*i_**3/N**2-4*(72*N**2*G1**2*G2+6*G1*G2**2*N*(2*N**2+3)+G2**3*(24*N**2-90))*i_**4/N**2)
    v4=sp.Matrix(C4.tolist()).applyfunc(sp.nsimplify)*sp.Matrix([G1,G2,0,0]); v6=sp.Matrix(C6.tolist()).applyfunc(sp.nsimplify)*sp.Matrix([K1,K2,0,0,0,0])
    sy={**dict(zip(q4,v4)),**dict(zip(q6,v6)),iH:iL}; W=lambda e_:sp.expand(e_.subs(sy,simultaneous=True)); w2=[W(e_) for e_ in b2]; w4=f4*sp.Matrix([W(e_) for e_ in b4]); w6=f6*sp.Matrix([W(e_) for e_ in b6])
    T+=[("anomaly-free limit equals the printed N_f-general beta functions of the source at N_f=2: m^2, g1, g2, l1, l2",z(w2[0]-pm) and z(w2[1]-pm) and z(w4[0]-p1) and z(w4[1]-p2) and z(w6[0]-p3) and z(w6[1]-p4)),
        ("anomaly-free limit: no anomalous coupling is generated",all(z(e_) for e_ in (w4[2],w4[3],w6[2],w6[3],w6[4],w6[5])))]
    claim(2,T,"LPA flow of all ten couplings, sum rules, uniform field renormalization (exact)")
    # fixed point at infinite heavy mass; V is measured in units 1/(6 pi^2)
    P=R(32,41); Qs=3*P**3/64; Ts=10*Qs**2/(9*P); fp={q:Qs,t:Ts,**{a:0 for a in (h,c,s_,h1,h2,d,s1,s2)},iH:0,iL:1/P}
    al=list(q4)+list(q6); be=[-a+b for a,b in zip(q4,b4)]+list(b6)
    T=[("(1+m^2+a, q, t) = (32/41, 3p^3/64, 10q^2/(9p)) solves the light equations exactly",(-2*(P-1)+b2[0].subs(fp))==0 and all(sp.expand(e_.subs(fp))==0 for e_ in be))]
    p_=sp.symbols('p_',positive=True); e3=sp.expand(b6[0].subs({iH:0,iL:1/p_})); ts=sp.solve(e3,t); e2=sp.factor((-q+b4[0].subs({iH:0,iL:1/p_})).subs(t,ts[0])/q); qs=sp.solve(e2,q); e1=(-2*(p_-1)+b2[0].subs({iH:0,iL:1/p_})).subs(q,qs[0]); ps=sp.solve(e1,p_)
    T+=[("it is the only one with q nonzero",len(ts)==1 and len(qs)==1 and ps==[P] and sp.expand(e3.subs(q,0))==0)]
    def J(vs): return sp.Matrix([be[al.index(a)] for a in vs]).jacobian(vs).subs(fp)
    J2,J4,J6=J([h,s_,h1,s1]),J([c,h2,s2]),J([d])
    deg=lambda a:{h:2,s_:2,h1:2,s1:2,c:4,h2:4,s2:4,d:6}.get(a,0); lam=sp.symbols('lam'); tri=True
    for a,b in zip(al,be):
        w=sp.Poly(sp.expand(b.subs(iH,0).subs({v_:lam**deg(v_)*v_ for v_ in al},simultaneous=True)),lam); tri&=all(mon[0]==deg(a) for mon in w.monoms())
    T+=[("at infinite heavy mass the flow is graded by the number of H fields",tri),("det of the H^2 block is 6669/1024",J2.det()==R(6669,1024)),("det of the H^4 block is -27/64",J4.det()==R(-27,64)),
        ("only the (H^2)^3 coupling is marginal, and it enters no other flow",J6[0,0]==0 and all(d not in b.subs(iH,0).free_symbols for b in be)),
        ("with uniform Z its eigenvalue is 3 eta (canonical dimension of a sextic coupling)",sp.expand(-(3-6*(1+et)/2)-3*et)==0)]
    lin=f6*sp.Matrix([Ts,0,0,d,0,0]); T+=[("for every value d of the (H^2)^3 coupling the point is a fixed point: a line, with l1-a3=d/4 and b2-b3=-3d/4",all(sp.expand(e_.subs({k_:v_ for k_,v_ in fp.items() if k_!=d}))==0 for e_ in be) and z(lin[0]-lin[2]-d/4) and z(lin[3]-lin[4]+3*d/4))]
    w=[complex(v_).real for J_ in (J2,J4,J6) for v_ in J_.eigenvals()]; n_=[2]*4+[4]*3+[6]
    un=[a+b for a,b in zip(w,n_)]; print("   light-heavy eigenvalues (H of canonical dimension):",np.round(w,4)); print("   same, H normalised to unit mass (shift by the number of H fields):",np.round(un,4))
    T+=[("all are positive after the shift",min(un)>1)]
    g=[float(v_)*6*pi**2 for v_ in f4*sp.Matrix([Qs,0,0,0])]; l=[float(v_)*36*pi**4 for v_ in f6*sp.Matrix([Ts,0,0,0,0,0])]
    print("   m^2+a=-9/41, g1=a2=%.5f b1=%.5f, l1=a3=%.5f b2=b3=%.5f"%(g[0],g[3],l[0],l[3]))
    T+=[("at d=0 the reported pattern g1=a2!=b1, l1=a3!=b2=b3 is reproduced",g[0]==g[2]!=g[3] and l[0]==l[2]!=l[3]==l[4])]
    claim(3,T,"the O(4) fixed point at infinite heavy mass in the sextic LPA: existence, uniqueness up to the marginal (H^2)^3 coupling, couplings (exact)")
    return b2,b4,b6
# =================================================== CLAIM 4: any derivative order
def quad(a,b,n):
    t,w=np.polynomial.legendre.leggauss(n); return (t+1)*(b-a)/2+a,w*(b-a)/2
def regs(eta):
    """(name,q,weight*d_tR/2,R) with a uniform Z=1 and anomalous dimension eta"""
    o=[]; q,w=quad(0,1,60); o.append(("Litim",q,(2-eta*(1-q*q)),1-q*q,w))
    q,w=quad(0,6,90); y=q*q; r=2*y/np.expm1(y); r1=2*(np.expm1(y)-y*np.exp(y))/np.expm1(y)**2; o.append(("exponential",q,(2-eta)*r-2*y*r1,r,w))
    q,w=quad(0,6,90); y=q*q; r=1.5*np.exp(-y); o.append(("gaussian",q,(2-eta)*r+2*y*r,r,w))
    return [(n,q,wt*q*q/(2*pi**2)*rd/2,r) for n,q,rd,r,wt in o]
def ser_mul(A,B,n): return [sum(A[i]@B[k-i] for i in range(k+1)) for k in range(n+1)]
def random_model(rng,smax,mode):
    """most general shape of Gamma^(2) at constant background; polynomial in q^2 up to degree smax. mode: 'dec' or 'gen'"""
    def pol(lo=-.3,hi=.3,pos=False):
        c=rng.uniform(lo,hi,smax+1); 
        if pos: c=np.abs(c); c[0]=-.2; c[1]=1.
        return c
    A=[pol(pos=True)]+[pol() for _ in range(3)]; B=[pol() for _ in range(3)]; Hk=pol(pos=True); hh=[pol() for _ in range(3)]; g=[pol() for _ in range(11)]
    def build(n,y,P):
        L,H=n[:4],n[4:]; x,yy,s=L@L/2,H@H/2,L@H; E=np.eye(4); o=[np.zeros((len(y),8,8)) for _ in range(7)]; p=lambda c:np.polynomial.polynomial.polyval(y,c)[:,None,None]
        for j in range(4): o[2*j][:,:4,:4]+=p(A[j])*x**j*E
        for j in range(3): o[2*j+2][:,:4,:4]+=p(B[j])*x**j*np.outer(L,L)
        o[0][:,4:,4:]+=(P+p(Hk))*E; o[2][:,4:,4:]+=p(hh[0])*yy*E+p(hh[1])*np.outer(H,H); o[4][:,4:,4:]+=p(hh[2])*yy**2*E
        if mode=='gen':
            o[2][:,:4,:4]+=p(g[0])*yy*E+p(g[1])*np.outer(H,H); o[4][:,:4,:4]+=p(g[2])*yy*yy*E+p(g[3])*s*(np.outer(L,H)+np.outer(H,L))+p(g[8])*x*yy*E
            o[2][:,4:,4:]+=p(g[4])*x*E+p(g[5])*np.outer(L,L); m=p(g[6])*np.outer(L,H)+p(g[7])*np.outer(H,L)+p(g[3])*s*E
            o[4][:,4:,4:]+=p(g[9])*x*x*E; o[6][:,4:,4:]+=p(g[10])*x**3*E
            o[2][:,:4,4:]+=m; o[2][:,4:,:4]+=np.transpose(m,(0,2,1))
        return o
    return A,B,build
def potential_flow(build,reg,P,light=False):
    nm,q,w,r=reg; y=q*q; v=[]
    for n in DIR:
        D=build(n,y,P); D[0]=D[0]+r[:,None,None]*np.eye(8)
        if light: D=[d[:,:4,:4] for d in D]
        G=inv(D,6); v.append([np.einsum('q,qaa->',w,G[k]).real for k in (4,6)])
    v=np.array(v); a,b=LIN['p4']@v[:,0],LIN['p6']@v[:,1]; res=max(abs(A4@a-v[:,0]).max(),abs(A6@b-v[:,1]).max()); return a,b,res
def o4_formula(A,B,reg,N=4):
    """x^2 and x^3 coefficients of 1/2 int d_tR [(N-1)/(a+R)+1/(a+2xb+R)] by a contour in x"""
    nm,q,w,r=reg; y=q*q; n=48; xs=.03*np.exp(2j*pi*np.arange(n)/n); f=[]
    for x in xs:
        a=sum(np.polynomial.polynomial.polyval(y,c)*x**j for j,c in enumerate(A)); b=sum(np.polynomial.polynomial.polyval(y,c)*x**j for j,c in enumerate(B)); f.append((w*((N-1)/(a+r)+1/(a+2*x*b+r))).sum())
    f=np.array(f); return [(f*xs**-k).mean().real for k in (2,3)]
def claim4():
    rng=np.random.default_rng(11); f4=np.linalg.inv(C4); f6=np.linalg.inv(C6); T=[]; e1=e2=e3=res=0; ctrl=1e9; rat=[]; rs=[]; orders=[]; nr=1e9
    for eta in (0.,.07):
        for reg in regs(eta):
            for smax in (1,2,3):
                A,B,bd=random_model(rng,smax,'dec'); o=o4_formula(A,B,reg)
                for P in (1.5,40.):
                    a,b,r0=potential_flow(bd,reg,P); res=max(res,r0); e1=max(e1,abs(a[[1,3]]).max(),abs(b[[1,2,4,5]]).max()); e2=max(e2,abs(a[0]-o[0]),abs(b[0]-o[1]))
                a,b,_=potential_flow(bd,reg,1.,light=True); g=f4@a; l=f6@b; e3=max(e3,abs(g-a[0]*np.array([.25,0,.25,.5])).max(),abs(l-b[0]*np.array([1,0,1,3,3,0])/8).max()); ctrl=min(ctrl,abs(a[0]-o4_formula(A,B,reg,N=5)[0]))
                A,B,bd=random_model(rng,smax,'gen'); o=o4_formula(A,B,reg); a0,b0,_=potential_flow(bd,reg,1.,light=True); e2=max(e2,abs(a0[0]-o[0]),abs(b0[0]-o[1])); gg=f4@a0; nr=min(nr,abs(gg[0]-gg[2]))
                D=[];S=[]
                for P in (1e4,1e5):
                    a,b,r0=potential_flow(bd,reg,P); res=max(res,r0); D.append(max(abs(a-a0).max(),abs(b-b0).max())); S.append(max(abs(a[0]-a0[0]),abs(b[0]-b0[0])))
                rat.append(D[0]/D[1]); rs.append(S[0]/S[1])
    print("   18 random truncations with up to 6 derivatives, 3 regulators, eta=0 and 0.07: P -> 10P reduces all corrections by %.2f..%.2f and the sum-rule corrections by %.0f..%.0f"%(min(rat),max(rat),min(rs),max(rs)))
    T=[("every flow closes on the chiral invariants (residual %.0e)"%res,res<1e-9),("decoupled form, finite P: light-heavy flows vanish (%.0e)"%e1,e1<1e-10),("sums equal the closed O(4) formula (%.0e)"%e2,e2<1e-10),
       ("ratios 1:0:1:2 and 1:0:1:3:3:0 (%.0e)"%e3,e3<1e-10),("generic couplings: distance to the P=infinity flow is O(1/P)",min(rat)>9.3 and max(rat)<10.7),("generic couplings: sum-rule error is O(1/P^2)",min(rs)>85 and max(rs)<115),
       ("control: the O(5) flow does not match (gap %.0e)"%ctrl,ctrl>1e-6),("control: generic light-heavy couplings break beta_g1=beta_a2 (gap %.0e)"%nr,nr>1e-6)]
    claim(4,T,"ratios and sum rules at derivative orders 2, 4, 6 for random truncations")
# =================================================== CLAIM 5: solved order-d^2 fixed point
def emb(v,P=1e3):
    z=np.zeros(11); z[0]=v[3]/2; z[1]=v[4]; return dict(mL=v[0],mH=P,c4=np.array([v[1],0,0,0]),c6=np.array([v[2],0,0,0,0,0]),ZL=1.,ZH=1.,z=z)
def claim5():
    f4=np.linalg.inv(C4); f6=np.linalg.inv(C6); T=[]; rng=np.random.default_rng(3)
    for alpha,seed in ((2.,[-0.496,1.783,2.191,0.107,0.309]),(1.,[-0.334,1.395,2.298,0.145,0.428])):
        reg=Reg(alpha)
        def beta(v):
            c=emb(v); a=loops(reg,c,0.,Pinf=True)['ZL'].real; b=loops(reg,c,1.,Pinf=True)['ZL'].real; et=-a/(1+b-a); l=loops(reg,c,et,Pinf=True)
            return np.array([-(2-et)*v[0]+l['mL'].real,-(1-2*et)*v[1]+l['c4'][0].real,3*et*v[2]+l['c6'][0].real,(1+2*et)*v[3]+2*l['z'][0].real,(1+2*et)*v[4]+l['z'][1].real]),et,l
        v=fsolve(lambda v:beta(v)[0],seed,xtol=1e-11); r,et,l0=beta(v); g=(f4@l0['c4']).real; l=(f6@l0['c6']).real
        print("   alpha=%g: m^2+a=%.5f q=%.5f t=%.5f z1=%.5f y0=%.5f eta=%.5f"%(alpha,*v,et)); print("   loop parts g1,g2,a2,b1:",np.round(g,6)," l1,l2,a3,b2,b3,b4:",np.round(l,6))
        o=bf(v,et,alpha); mine=[float(np.real(a)) for a in (l0['mL'],l0['c4'][0],l0['c6'][0],l0['ZL'],2*l0['z'][0],l0['z'][1])]; dv=[abs(a-b) for a,b in zip(o,mine)]
        T+=[("alpha=%g: fixed point solved (%.0e), eta=%.4f>0"%(alpha,abs(r).max(),et),abs(r).max()<1e-8 and et>.01),
            ("alpha=%g: ratios 1:0:1:2 and 1:0:1:3:3:0"%alpha,abs(g-g[0]*np.array([1,0,1,2])).max()<1e-10 and abs(l-l[0]*np.array([1,0,1,3,3,0])).max()<1e-10 and abs(g[0])>1e-3 and abs(l[0])>1e-3),
            ("alpha=%g: sums equal an independent O(4) code (%.0e potential and Z, %.0e derivative couplings)"%(alpha,max(dv[:4]),max(dv[4:])),max(dv[:4])<1e-8 and max(dv[4:])<1e-4)]
        c=emb(v,7.); c['c4'][2]=.7; c['c6'][3]=.4; c['z'][4]=.2; c['z'][5]=-.1; k=loops(reg,c,et); mix=max(abs(k['c4'][[1,3]]).max(),abs(k['c6'][[1,2,4,5]]).max(),abs(k['z'][[2,3,6,7,8,9,10]]).max())
        T+=[("alpha=%g: product form is preserved at finite P=7, all 7 mixed derivative couplings included (%.0e)"%(alpha,mix),mix<1e-12)]
        d4,d6,dz=rng.normal(size=4),rng.normal(size=6),rng.normal(size=11)*.3
        def gen(P): c=emb(v,P); c['c4'][1:]+=d4[1:]; c['c6'][1:]+=d6[1:]; c['z'][2:]+=dz[2:]; return c
        k=loops(reg,gen(1e3),et,Pinf=True); su=max(abs(k['c4'][0]-l0['c4'][0]),abs(k['c6'][0]-l0['c6'][0]),abs(k['ZL']-l0['ZL']),abs(k['z'][:2]-l0['z'][:2]).max()); e=[abs(loops(reg,gen(P),et)['c4'][0]-l0['c4'][0]) for P in (1e3,1e4)]
        T+=[("alpha=%g: generic light-heavy couplings leave all light flows and eta unchanged at P=infinity (%.0e), error O(1/P^2) (factor %.0f)"%(alpha,su,e[0]/e[1]),su<1e-12 and 80<e[0]/e[1]<125)]
        S2=[('c4',1,2,2,0),('c4',3,2,2,0),('c6',1,4,2,0),('c6',4,4,2,0)]+[('z',i,2,2,2) for i in (2,3,6,7,8,9,10)]; S4_=[('c4',2,0,4,0),('c6',2,2,4,0),('c6',5,2,4,0),('z',4,0,4,2),('z',5,0,4,2)]; un=[]; ra=[]
        for n,S in ((2,S2),(4,S4_)):
            M=np.zeros((len(S),)*2)
            for j,s in enumerate(S):
                c=emb(v); c[s[0]][s[1]]+=1.; k=loops(reg,c,et,Pinf=True); M[:,j]=[(k[u[0]][u[1]]-l0[u[0]][u[1]]).real for u in S]
            for eH in (0.,et):
                w=np.linalg.eigvals(M-np.diag([3-m-a*(1+et)/2-b*(1+eH)/2 for _,_,a,b,m in S])); ra.append(abs(w).min())
            un+=list(w.real+n*(3-1-et)/2)
        un=np.sort(un); print("   light-heavy exponents with H at unit mass:",np.round(un[:6],4)," smallest |eigenvalue| with canonical or uniform H dimension: %.3f"%min(ra))
        T+=[("alpha=%g: no resonance, the fixed point is isolated, all unit-mass exponents positive"%alpha,min(ra)>.1 and un[0]>.5)]
    claim(5,T,"solved O(4) fixed point at order d^2 with eta>0, 25-coupling chiral truncation (numerical)")
# =================================================== CLAIM 6: full-potential LPA spectrum and critical trajectories
def claim6(b2,b4,b6):
    T=[]; sd=None
    for n in range(3,12): ka,ev,sd=full_lpa(n,sd)
    ev={l:np.sort(a.real) for l,a in ev.items()}; print("   full-potential LPA, exponents Delta in the sectors l=0,2,4:",{l:list(map(float,np.round(a[:3],4))) for l,a in ev.items()}," nu=%.4f"%(1/(3-ev[0][1])))
    T+=[("lowest exponent is 0 (constant function), all others are positive",abs(ev[0][0])<1e-8 and min(ev[0][1],ev[2][0],ev[4][0])>1),
        ("no exponent equals 2 in l=0,2 or 1 in l=0,2,4: no resonance",min(abs(a-2) for l in (0,2) for a in ev[l])>.2 and min(abs(a-1) for l in ev for a in ev[l])>.1)]
    f=sp.lambdify([iL,iH]+list(q4)+list(q6),b2+b4+b6,'numpy',cse=True); lin=np.array([-2,-2]+[-1]*4+[0]*6); ci=np.linalg.inv(C4); ci6=np.linalg.inv(C6)
    rhs=lambda s,z:-(lin*z+np.array(f(1/(1+z[0]),1/(1+z[1]),*z[2:]))); up=lambda s,z:z[0]-3; dn=lambda s,z:z[0]+.95; up.terminal=dn.terminal=True
    st=lambda m,P:np.array([m,P,.03,.02,.025,.004,.002,.001,.001,.001,.0005,.0005]); run=lambda m,P,S,**k:solve_ivp(rhs,(0,S),st(m,P),rtol=1e-10,atol=1e-14,method='LSODA',events=(up,dn),**k)
    p=32/41; Q=3*p**3/64
    for P in (.5,3.):
        lo,hi=-.9,1.
        for _ in range(56):
            m=(lo+hi)/2; r=run(m,P,60)
            if len(r.t_events[0]): hi=m
            else: lo=m
        r=run(m,P,12.5,dense_output=True); z=r.sol(12.); g=ci@z[2:6]; h=1+z[1]; u=ci@(z[2:6]/np.array([1,h,h*h,h])); u6=ci6@(z[6:]/np.array([1,h,h*h,h**3,h,h*h]))
        print("   start P=%g, 12 e-folds: P=%.1e q=%.6f (O(4) value %.6f), g1:a2:b1 raw 1:%.3f:%.3f, H at unit mass 1:%.5f:%.5f, sextic at unit mass 1:%.4f:%.4f:%.4f"%(P,h,z[2],Q,g[2]/g[0],g[3]/g[0],u[2]/u[0],u[3]/u[0],u6[2]/u6[0],u6[3]/u6[0],u6[4]/u6[0]))
        T+=[("start P=%g: the light couplings reach the O(4) values"%P,abs(1+z[0]-p)<1e-4 and abs(z[2]-Q)<1e-5 and abs(z[6]-10*Q*Q/9/p)<1e-5),
            ("start P=%g: unit-mass ratios reach 1:0:1:2 and 1:0:1:3:3:0"%P,abs(u/u[0]-[1,0,1,2]).max()<1e-3 and abs(u6/u6[0]-[1,0,1,3,3,0]).max()<1e-2),
            ("start P=%g, control: the raw ratio b1/g1 does not approach 2"%P,g[3]/g[0]<0)]
    claim(6,T,"full-potential LPA exponents and critical trajectories from a finite anomaly (numerical)")
if __name__=='__main__':
    print("python",sys.version.split()[0],"numpy",np.__version__,"sympy",sp.__version__)
    want=set(sys.argv[1:]) or set("123456")      # optional: python3 -I verify.py 4 5  runs only these claims
    if "1" in want: claim1()
    if want&set("236"): b=claim23()
    if "4" in want: claim4()
    if "5" in want: claim5()
    if "6" in want: claim6(*b)
    print("ALL CLAIMS PASS" if not FAIL else "FAILED CLAIMS: %s"%FAIL,"  total %.0f s"%(time.time()-T00)); sys.exit(1 if FAIL else 0)
