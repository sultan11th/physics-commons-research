#!/usr/bin/env python3
"""Checker for: a black hole obeying the dominant energy condition (DEC) whose fastest photon period is shorter
than the circumference of the photon ring.  Run:  python3 -I verify.py      (needs sympy and mpmath)
Notation as in proof.md.  Units: ring radius r_*=1.  All intervals use mpmath.iv (outward rounding)."""
import sys, random, time
import sympy as sp
from mpmath import mp, mpf, iv
import mpmath
T0=time.time(); iv.dps=30; mp.dps=50
Q=lambda p,q=1: iv.mpf(p)/iv.mpf(q)
lo=lambda z: mpf(z.a); hi=lambda z: mpf(z.b)
box=lambda a,b: iv.mpf([a,b])
results={}
def report(n,parts):
    ok=all(v for _,v in parts); results[n]=ok
    for name,v in parts: print('   [%s] %s'%('ok' if v else 'FAILED',name))
    return ok
def line(n,txt): print('CLAIM %d: %s  %s\n'%(n,'PASS' if results[n] else 'FAIL',txt),flush=True)

# ---------------------------------------------------------------- symbolic Einstein tensors
def einstein_sym(g,X,simp=False):
    f=sp.simplify if simp else (lambda e:e)
    gi=g.inv().applyfunc(sp.simplify); d=lambda e,i:sp.diff(e,X[i]); R4=range(4)
    Gm=[[[f(sum(gi[a,e]*(d(g[e,b],c)+d(g[e,c],b)-d(g[b,c],e)) for e in R4)/2) for c in R4] for b in R4] for a in R4]
    ric=lambda b,c: f(sum(d(Gm[a][b][c],a)-d(Gm[a][b][a],c) for a in R4)+sum(Gm[a][a][e]*Gm[e][b][c]-Gm[a][c][e]*Gm[e][b][a] for a in R4 for e in R4))
    Rc=sp.zeros(4)
    for b in R4:
        for c in range(b,4): Rc[b,c]=Rc[c,b]=ric(b,c)
    Rs=sum(gi[a,b]*Rc[a,b] for a in R4 for b in R4)
    return Rc-g*Rs/2
def check_beam_tensor():
    t,x,y,ph=X=sp.symbols('t x y phi',real=True)
    F=lambda n:sp.Function(n)(x,y)
    l,LA,LR,h=F('l'),F('LA'),F('LR'),F('h'); A,R=sp.exp(LA),sp.exp(LR); W=A/R
    g=sp.zeros(4); g[0,0]=-A**2+h*R**2*W**2; g[0,3]=g[3,0]=-h*R**2*W; g[3,3]=R**2*(1+h); g[1,1]=g[2,2]=sp.exp(2*l)
    G=einstein_sym(g,X,True); k=sp.Matrix([1,0,0,W])/A; n=sp.Matrix([1,0,0,-W])/(2*A)+h/2*k
    U,V=LA-LR,LA+LR; gr=lambda u,v:sp.diff(u,x)*sp.diff(v,x)+sp.diff(u,y)*sp.diff(v,y); lap=lambda u:sp.diff(u,x,2)+sp.diff(u,y,2)
    z=lambda e:sp.simplify(sp.expand(e))==0; s2=sp.exp(2*l); c=lambda u,v:(u.T*G*v)[0]; m=lambda u,v:(u.T*g*v)[0]
    a0=lap(U)+gr(U,V); G0=G.subs(h,0).doit(); n0=n-h/2*k
    c0=s2*(k.T*G0*n0)[0]
    Ux,Uy,hx,hy=[sp.diff(*q) for q in((U,x),(U,y),(h,x),(h,y))]
    P=[]
    P.append(('k, n null, k.n=-1, det of t,phi block = -A^2R^2',all(z(e) for e in(m(k,k),m(n,n),m(k,n)+1,g[0,0]*g[3,3]-g[0,3]**2+A**2*R**2))))
    P.append(('a = a0 - h|dU|^2',z(s2*c(k,k)-(a0-h*gr(U,U)))))
    P.append(('b = a0(1-h^2)/4 - Lap h/2 - dV.dh/2 + h|dU|^2/4 - h dU.dh - h^3|dU|^2/4',
              z(s2*c(n,n)-(a0*(1-h**2)/4-lap(h)/2-gr(V,h)/2+h*gr(U,U)/4-h*gr(U,h)-h**3*gr(U,U)/4))))
    P.append(('c = c0 + dU.dh/2 + h^2|dU|^2/4',z(s2*c(k,n)-(c0+gr(U,h)/2+h**2*gr(U,U)/4))))
    P.append(('S11,S22,S12 = background + tracefree beam terms',z(G[1,1]-G0[1,1]-(Ux*hx-Uy*hy)/2-h**2*(Ux**2-Uy**2)/4) and
              z(G[2,2]-G0[2,2]+(Ux*hx-Uy*hy)/2+h**2*(Ux**2-Uy**2)/4) and z(G[1,2]-G0[1,2]-(Ux*hy+Uy*hx)/2-h**2*Ux*Uy/2)))
    P.append(('no components mixing (t,phi) with (x,y)',all(z(G[i,j]) for i in(0,3) for j in(1,2))))
    return P
def check_drag_tensor():
    t,r,th,ph=X=sp.symbols('t r theta phi',positive=True)
    m,w,A=[sp.Function(q)(r) for q in('m','w','A')]; B=1-2*m/r; s=sp.sin(th); A1=A*m/(r*(r-2*m)); A2=sp.diff(A1,r)
    g=sp.zeros(4); g[0,0]=-A**2+r**2*s**2*w**2; g[0,3]=g[3,0]=-r**2*s**2*w; g[3,3]=r**2*s**2; g[1,1]=1/B; g[2,2]=r**2
    G=einstein_sym(g,X); e=[sp.Matrix([1,0,0,w])/A,sp.Matrix([0,sp.sqrt(B),0,0]),sp.Matrix([0,0,1/r,0]),sp.Matrix([0,0,0,1/(r*s)])]
    P=r*s*sp.sqrt(B)*sp.diff(w,r)/A; K=2*sp.diff(m,r)/r**2; p=K*m/(2*(r-2*m))
    j=sp.sqrt(B)*s/(2*r**3)*sp.diff(r**4*sp.sqrt(B)*sp.diff(w,r)/A,r)
    z=lambda q:sp.simplify(q.subs(sp.diff(A,r,2),A2).subs(sp.diff(A,r),A1).doit().subs(sp.diff(A,r),A1))==0
    T=lambda i,k:(e[i].T*G*e[k])[0]
    return [('dragged background: rho=K-P^2/4, p1=P^2/4, p2=p-P^2/4, p3=p-3P^2/4, T03=j, rest 0',
      z(T(0,0)-K+P**2/4) and z(T(1,1)-P**2/4) and z(T(2,2)-p+P**2/4) and z(T(3,3)-p+3*P**2/4) and z(T(0,3)-j) and all(z(T(*q)) for q in((0,1),(0,2),(1,2),(1,3),(2,3))))]

# ---------------------------------------------------------------- explicit functions (mpmath, for the direct test)
def S(u):                      # smooth step, 0 for u<=0, 1 for u>=1
    if u<=0: return mpf(0)
    if u>=1: return mpf(1)
    return 1/(1+mp.exp(1/u-1/(1-u)))
def S1(u): return mpf(0) if u<=0 or u>=1 else S(u)*(1-S(u))*(1/u**2+1/(1-u)**2)
def mprime(r): return mpf(3)/10*S((r-mpf(12)/25)*50)*(1-S((r-2)*10))
class J:                       # 2-jet in two variables: v, d1, d2, d11, d12, d22
    __slots__=('q',)
    def __init__(s,*q): s.q=[mpf(z) for z in q]+[mpf(0)]*(6-len(q))
    def __add__(s,o): o=o if isinstance(o,J) else J(o); return J(*[a+b for a,b in zip(s.q,o.q)])
    __radd__=__add__
    def __neg__(s): return J(*[-a for a in s.q])
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,J): return J(*[a*o for a in s.q])
        a,b=s.q,o.q
        return J(a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],
                 a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5])
    __rmul__=__mul__
    def f(s,f0,f1,f2):         # composition with a function whose value and derivatives at s.v are given
        a=s.q; return J(f0,f1*a[1],f1*a[2],f1*a[3]+f2*a[1]**2,f1*a[4]+f2*a[1]*a[2],f1*a[5]+f2*a[2]**2)
    def inv(s): v=s.q[0]; return s.f(1/v,-1/v**2,2/v**3)
    def sqrt(s): v=mp.sqrt(s.q[0]); return s.f(v,1/(2*v),-1/(4*v**3))
    def exp(s): v=mp.exp(s.q[0]); return s.f(v,v,v)
    def log(s): v=s.q[0]; return s.f(mp.log(v),1/v,-1/v**2)
def einstein_num(g):           # g: 4x4 of jets in coordinates (x0=t, x1, x2, x3=phi); returns metric and G_ab
    R4=range(4); z=J(0); M=mp.matrix(4,4)
    for i in R4:
        for j in R4: M[i,j]=g[i][j].q[0]
    I=M**-1
    D=lambda i,j,c: g[i][j].q[c] if c in(1,2) else mpf(0)
    def DD(i,j,c,d):
        if c not in(1,2) or d not in(1,2): return mpf(0)
        return g[i][j].q[{2:3,3:4,4:5}[c+d]]
    low=[[[(D(e,b,c)+D(e,c,b)-D(b,c,e))/2 for c in R4] for b in R4] for e in R4]
    dlow=[[[[(DD(e,b,c,d)+DD(e,c,b,d)-DD(b,c,e,d))/2 for d in R4] for c in R4] for b in R4] for e in R4]
    Gm=[[[mp.fsum(I[a,e]*low[e][b][c] for e in R4) for c in R4] for b in R4] for a in R4]
    # d(g^-1) = -g^-1 dg g^-1  gives  dGamma^a_bc,d = g^ae (dlow_ebc,d - dg_ef,d Gamma^f_bc)
    dG=[[[[mp.fsum(I[a,e]*(dlow[e][b][c][d]-mp.fsum(D(e,f,d)*Gm[f][b][c] for f in R4)) for e in R4) for d in R4] for c in R4] for b in R4] for a in R4]
    Rc=mp.matrix(4,4)
    for b in R4:
        for c in R4: Rc[b,c]=mp.fsum(dG[a][b][c][a]-dG[a][b][a][c]+mp.fsum(Gm[a][a][e]*Gm[e][b][c]-Gm[a][c][e]*Gm[e][b][a] for e in R4) for a in R4)
    Rs=mp.fsum(I[a,b]*Rc[a,b] for a in R4 for b in R4)
    return M,I,Rc-M*Rs/2
F0=None
def beam_point(x,y,d,e,k=mpf(3)/2):       # metric jets at (x,y) in the plateau, A normalised to A(1)=1 (a rescaling of t)
    global F0
    X,Y=J(x,1,0),J(y,0,1); s10=mp.sqrt(10)
    z=X*(1/s10)+mp.atanh(mp.sqrt(mpf(5)/6)); v=z.q[0]
    ch=z.f(mp.cosh(v),mp.sinh(v),mp.cosh(v)); sh=z.f(mp.sinh(v),mp.cosh(v),mp.sinh(v)); r=ch*ch*(mpf(1)/6)
    LA=(sh*sh*(mpf(1)/5)).log()*(mpf(5)/4)-r.log()*(mpf(1)/2); A=LA.exp()
    cs=Y.f(mp.cos(y),-mp.sin(y),-mp.cos(y)); R=r*cs; R2=R*R
    s=(X*X+Y*Y+d*d).sqrt(); sv=s.q[0]
    if sv<1:
        En=lambda q: mp.exp(k*q-q*q/(1-q*q)); g1=lambda q:(En(q)-1)/q if q>0 else k
        dp=mp.dps; mp.dps=20
        Fv=-mp.log(sv)+mp.quad(g1,[min(sv,mpf(1)),(1+sv)/2,1]) ; mp.dps=dp
        E0=En(sv); E1=E0*(k-2*sv/(1-sv*sv)**2); h=s.f(e*Fv,-e*E0/sv,-e*(E1/sv-E0/sv**2))
    else: h=J(0)
    W=A*R.inv(); z0=J(0); A2=A*A
    g=[[z0]*4 for _ in range(4)]
    g[0][0]=h*A2-A2; g[0][3]=g[3][0]=-(h*A*R); g[3][3]=R2*(1+h); g[1][1]=g[2][2]=r*r
    return g,r.q[0],W.q[0],A.q[0],h.q[0]
def dec_direct(M,I,G,k,n,e2,e3,rng,N):    # definition: J^a=-G^a_b u^b future causal for random future causal u
    ok=True; worst=mpf('inf'); tr=mp.fsum(I[i,j]*G[i,j] for i in range(4) for j in range(4))
    for i in range(N):
        a=mp.exp(rng.uniform(-1,1)*(N>1)*lmax[0]); b=1/a; f=mp.sqrt(2*a*b)*(1 if i%2 else mpf(rng.random())); t=rng.uniform(0,6.2831853)
        u=k*a+n*b+(e2*mp.cos(t)+e3*mp.sin(t))*f
        v=-(I*(G*u)); JJ=(v.T*M*v)[0]; kv=-(k.T*M*v)[0]; nv=-(n.T*M*v)[0]
        sec=(u.T*G*u)[0]-(u.T*M*u)[0]*tr/2      # Ricci(u,u), strong energy condition
        ok=ok and v[0]>0 and JJ<=0 and sec>=0
        worst=min(worst,-JJ/(2*kv*nv) if kv*nv>0 else mpf(-1))
    return ok,worst
lmax=[mpf(3)]
def beam_test(rng,d,e,npt,k=mpf(3)/2,left=False,nu=6):
    ok=True; worst=mpf('inf'); bounds=True; ld=-mp.log(d); mn=[mpf('inf')]*4
    for i in range(npt):
        q=rng.random(); ls=-ld*q if i%3 else -ld+rng.uniform(-3,3)       # log of rho
        rho=min(mp.exp(ls),mpf('0.999')) if i%4 else mpf(rng.uniform(.3,1)); an=rng.uniform(0,6.2831853) if not left else rng.uniform(2.9,3.4)
        mp.dps=int(60+4*max(0,-mp.log10(max(min(rho,mpf(1)),d))))
        x,y=rho*mp.cos(an),rho*mp.sin(an)
        g,r,W,A,h=beam_point(x,y,d,e,k); M,I,G=einstein_num(g)
        kk=mp.matrix([1,0,0,W])/A; nn=mp.matrix([1,0,0,-W])/(2*A)+kk*(h/2); e2=mp.matrix([0,1/r,0,0]); e3=mp.matrix([0,0,1/r,0])
        a,b,c=[r*r*(u.T*G*v)[0] for u,v in((kk,kk),(nn,nn),(kk,nn))]
        B=mpf(2)/5-1/(15*r); a0=mpf(3)/20*(3+1/B); s=mp.sqrt(rho**2+d*d)
        S11,S22,S12=[r*r*(u.T*G*v)[0] for u,v in((e2,e2),(e3,e3),(e2,e3))]; nS=abs(S11+S22)/2+mp.sqrt((S11-S22)**2/4+S12**2)
        mn=[min(p,q) for p,q in zip(mn,(a/a0,4*b/a0,c,c+mp.sqrt(max(a*b,0))-nS))]
        bounds=bounds and mn[0]>=mpf('.924') and mn[1]>=mpf('.62') and mn[2]>=mpf('.08') and mn[3]>=mpf('.036')
        lmax[0]=1+(abs(mp.log(abs(b)))/2 if b!=0 else 0)
        o,w=dec_direct(M,I,G,kk,nn,e2,e3,rng,nu); ok=ok and o; worst=min(worst,w)
    mp.dps=50
    return ok,mn,bounds
def shell_test(rng,npt,JJ):    # transitions and dragging window, coordinates (t,r,theta,phi), no beam
    ok=True; lmax[0]=mpf(2)
    for i in range(npt):
        mp.dps=60; r=mpf(rng.uniform(*[(.4802,.5),(.5,.55),(2,2.0985)][i%3])); K=2*mprime(r)/r**2
        mp.dps=int(60-3*min(0,mp.log10(K))); th=mpf(rng.uniform(.02,3.12))
        m=mpf(541)/3000+mp.quad(mprime,[mpf(12)/25,min(r,mpf(1)/2)]) if r<.5 else ((9*r+1)/30 if r<=2 else mpf(19)/30+mp.quad(mprime,[2,r]))
        m1=mprime(r); m2=mpf(3)/10*(50*S1((r-mpf(12)/25)*50)-10*S1((r-2)*10))
        X=J(r,1,0); Y=J(th,0,1); mj=X.f(m,m1,m2); B=1-2*mj*X.inv()
        L1=m/(r*(r-2*m))                    # d/dr of m/(r^2-2mr) = (m' r^2 -2 r m +2 m^2)/(r^2-2mr)^2
        L2=(m1*r*r-2*r*m+2*m*m)/(r*(r-2*m))**2
        A=X.f(1,L1,L2+L1**2)
        u=(r-mpf(1)/2)*40; v=(mpf(11)/20-r)*40; chi=S(u)*S(v); dchi=40*(S1(u)*S(v)-S(u)*S1(v))
        Bv,Br=B.q[0],B.q[1]; w1=-JJ*chi/(mp.sqrt(Bv)*r**4); w2=-JJ*(dchi+chi*(L1-Br/(2*Bv)-4/r))/(mp.sqrt(Bv)*r**4)
        w=X.f(mpf('1e-5'),w1,w2); sn=Y.f(mp.sin(th),mp.cos(th),-mp.sin(th)); R2=X*X*sn*sn; z0=J(0)
        g=[[z0]*4 for _ in range(4)]; g[0][0]=R2*w*w-A*A; g[0][3]=g[3][0]=-(R2*w); g[3][3]=R2; g[1][1]=B.inv(); g[2][2]=X*X
        M,I,G=einstein_num(g); R=r*mp.sin(th); q2=mp.sqrt(2)
        e0=mp.matrix([1,0,0,w.q[0]]); e3=mp.matrix([0,0,0,1/R]); o,_=dec_direct(M,I,G,(e0+e3)/q2,(e0-e3)/q2,mp.matrix([0,mp.sqrt(Bv),0,0]),mp.matrix([0,0,1/r,0]),rng,6)
        ok=ok and o
    mp.dps=50
    return ok

# ---------------------------------------------------------------- interval helpers and self test
def ivtan(z): return iv.sin(z)/iv.cos(z)
def E_iv(s): return iv.exp(Q(3,2)*s-s*s/(1-s*s))
def enclosure_selftest(rng):
    bad=0
    for _ in range(400):
        a=mpf(rng.uniform(1e-6,.98)); b=a+mpf(rng.random())*mpf('.01'); p=a+(b-a)*mpf(rng.random()); z=box(a,b)
        for f,g in((ivtan,mp.tan),(E_iv,lambda s:mp.exp(1.5*s-s*s/(1-s*s))),(iv.log,mp.log),(iv.exp,mp.exp),(iv.sqrt,mp.sqrt)):
            w=f(z); v=g(p); bad+=not(lo(w)<=v<=hi(w))
    return bad==0

EPS=Q(1,100); Bm,Bp=Q(4,15),Q(11,30)
def b_ratio_boxes(eps,n=3000):  # lower bound of 4b/a0 on e^-7.5<=s<1, uniform in d (Lemma 6)
    alo=Q(3,20)*(3+1/Bp); V0=(1+Bm)/(2*iv.sqrt(Bm)); worst=mpf('inf'); s0=lo(iv.exp(-Q(15,2)))
    lg=mp.log(s0); pts=[s0]+[mp.exp(lg*(1-mpf(i)/n)) for i in range(1,n)]+[mpf(1)]
    for p,q in zip(pts,pts[1:]):
        z=box(p,q); h=box(0,hi(eps*(iv.log(1/iv.mpf(p))+Q(5,2)))); tn=ivtan(iv.mpf(q)); u0=1/(1-iv.mpf(p)**2)
        ez=iv.exp(Q(3,2)*iv.mpf(q))
        Euu=ez*u0**2*iv.exp(1-u0) if lo(u0)>=2 else ez*4*iv.exp(iv.mpf(-1))       # E u^2, u^2 e^(1-u) decreases for u>=2, max 4/e
        Emax=ez*iv.exp(1-u0); v=iv.sqrt(V0**2+tn**2); gap=max(mpf(0),hi(v-Q(3,2)))
        cost=eps*(Euu+iv.mpf(gap)*Emax/(2*iv.mpf(p)))+eps*h*Emax*tn/iv.mpf(q)+h**3*tn**2/4
        worst=min(worst,lo(1-h*h-4*cost/alo))
    return worst

def main():
    rng=random.Random(20261229)
    print('mpmath',mpmath.__version__,'sympy',sp.__version__); print()
    # ---- 1
    report(1,check_beam_tensor()+check_drag_tensor())
    line(1,'exact Einstein tensor of the beam ansatz and of the dragged background (symbolic, general functions)')
    # ---- 2
    P=[]; r=sp.symbols('r',positive=True); m=(9*r+1)/30; B=sp.expand(1-2*m/r); K=sp.Rational(3,5)
    P.append(('plateau: B=2/5-1/(15r), mu/B = (1-B)/(2B)',sp.simplify(B-sp.Rational(2,5)+1/(15*r))==0 and sp.simplify(m/(r-2*m)-(1-B)/(2*B))==0))
    LA=sp.Rational(5,4)*sp.log((6*r-1)/5)-sp.log(r)/2
    P.append(('ln A = ln A(1)+(5/4)ln((6r-1)/5)-(1/2)ln r on the plateau',sp.simplify(sp.diff(LA,r)-m/(r*(r-2*m)))==0))
    P.append(('3m-r = (1-r)/10 on the plateau, so (A/r)\' changes sign only at r=1',sp.simplify(3*m-r-(1-r)/10)==0))
    x=sp.symbols('x',real=True); z=x/sp.sqrt(10)+sp.atanh(sp.sqrt(sp.Rational(5,6))); rx=sp.cosh(z)**2/6
    P.append(('r=cosh^2(z)/6 solves dr/dx=r sqrt(B), r(0)=1',sp.simplify((sp.diff(rx,x)**2-rx**2*B.subs(r,rx)).rewrite(sp.exp))==0 and sp.simplify(rx.subs(x,0)-1)==0))
    # total masses: S is symmetric about 1/2, so its integral over [0,1] is 1/2
    m1=sp.Rational(11,60)-sp.Rational(3,10)*sp.Rational(1,50)/2; Mt=sp.Rational(19,30)+sp.Rational(3,10)*sp.Rational(1,10)/2
    P.append(('m1=541/3000, M=389/600, horizon 2m1<12/25, and r>=5m/2 at the shell start',m1==sp.Rational(541,3000) and Mt==sp.Rational(389,600) and 2*m1<sp.Rational(12,25) and sp.Rational(5,2)*sp.Rational(11,60)<sp.Rational(12,25)))
    P.append(('m\' integral agrees numerically',abs(mp.quad(mprime,[mpf(12)/25,mpf(49)/100,mpf(1)/2])-mpf('.003'))<1e-12 and abs(mp.quad(mprime,[2,mpf('2.05'),mpf('2.1')])-mpf('.015'))<1e-12))
    ln2=iv.log(iv.mpf(2))
    P.append(('beam disc |x|<=1 lies in 11/20<r<2 : ln(20/11)*sqrt3>1 and ln2/sqrt(11/30)>1',lo(iv.log(Q(20,11))*iv.sqrt(iv.mpf(3)))>1 and lo(ln2/iv.sqrt(Bp))>1))
    Ainv2=[3*q*iv.sqrt(q) for q in(Q(11,5),Q(58,25))]
    P.append(('1/A(1)^2 in [9.789,10.602]',lo(Ainv2[0])>=mpf('9.789') and hi(Ainv2[1])<=mpf('10.602')))
    f=lambda q:(lambda mm:mm/(q*(q-2*mm)))(mpf(19)/30+mp.quad(mprime,[2,q]))
    mp.dps=20; I=mp.quad(f,[2,mpf('2.05'),mpf('2.1')]); mp.dps=50
    A1=mp.sqrt(1-2*mpf(389)/600/mpf('2.1'))*mp.exp(-I-(mpf(5)/4*mp.log(mpf(11)/5)-mp.log(2)/2)); print('   value for the explicit m: A(1) = %s, 1/A(1)^2 = %s'%(mp.nstr(A1,8),mp.nstr(1/A1**2,8)))
    P.append(('explicit profile lies in that range (floating point)',mpf('9.789')<1/A1**2<mpf('10.602')))
    report(2,P); line(2,'background black hole: closed forms and constants of Lemmas 3 and 4')
    # ---- 3
    P=[('interval functions contain 50 digit values at random arguments',enclosure_selftest(rng))]
    alo,ahi=Q(3,20)*(3+1/Bp),Q(3,20)*(3+1/Bm); V0=(1+Bm)/(2*iv.sqrt(Bm)); tn=ivtan(iv.mpf(1)); e1=iv.exp(iv.mpf(1))
    P.append(('a0 in [0.859,1.0125], w<=11/16, |V_x|<=1.2265, |U_xx|<=0.225',lo(alo)>=mpf('.859') and hi(ahi)<=mpf('1.0125')+mpf(10)**-25 and hi((1-Bm)/(4*Bm))<=mpf(11)/16+mpf(10)**-25 and hi(V0)<=mpf('1.2265') and hi((1+3*Bm)*(Q(2,5)-Bm)/(4*Bm))<=mpf('.225')+mpf(10)**-25))
    ser=sum((Q(3,2)**n/(n*iv.mpf(sp.factorial(n).__int__())) for n in range(1,25)),iv.mpf(0))+Q(1,10**6)
    P.append(('sum (3/2)^n/(n n!) <= 5/2, so F(s)<=ln(1/s)+5/2',hi(ser)<mpf(5)/2))
    ha=EPS*(1/(2*e1)+Q(5,2))*tn**2
    P.append(('h|dU|^2 <= 0.0652 <= 0.076 a0',hi(ha)<=mpf('.0652') and hi(ha/alo)<=mpf('.076')))
    c1=EPS*(iv.exp(Q(3,2))*4/e1+tn**2/(4*V0)*iv.exp(Q(9,16))); c2=EPS/10*iv.exp(Q(9,16))*tn; c3=tn**2/4000; br=1-Q(1,100)-4*(c1+c2+c3)/alo
    P.append(('hand estimate for e^-7.5<=s<1: 4b/a0 >= 0.62 (value %s)'%mp.nstr(lo(br),5),lo(br)>=mpf('.62')))
    bb=b_ratio_boxes(EPS); P.append(('same inequality by 3000 interval boxes in s (value %s)'%mp.nstr(bb,5),bb>=mpf('.62')))
    st=iv.exp(-Q(15,2)); gain=(Q(3,2)-2*st/(1-st**2)**2-iv.sqrt(V0**2+ivtan(st)**2))
    L2=Q(15,2)**2; g2=gain/200*iv.exp(Q(15,2))/L2; cst=ahi/4/5625+Q(1,7500)*iv.exp(Q(3,2)*st)*ivtan(st)/st/Q(15,2)+Q(15,2)/(4*75**3)*(ivtan(st))**2
    P.append(('core s<=e^-7.5: gain >= 0.04 L^2 > cost (<= 0.0001 L^2)',lo(gain)>=mpf('.27') and lo(g2)>=mpf('.04') and hi(cst)<=mpf('.0001')))
    tau=iv.sqrt(Q(924,1000)*Q(62,100)); mar=Q(3,10)*(Q(27,16)*tau-Q(17,16)); gq=EPS*iv.exp(Q(9,16))*tn
    P.append(('c+sqrt(ab)-|S| >= 0.0643-0.0274 > 0.036 and c >= 0.08',lo(mar)>=mpf('.0643') and hi(gq)<=mpf('.0274') and lo(Q(3,10)*Q(5,16)-gq/2)>=mpf('.08')))
    print('   direct tests: Einstein tensor from the metric, DEC and strong condition on 6 random causal u per point, margins >= the proved ones')
    for nm,d,npt in(('9/10',mpf('.9'),60),('3/10',mpf('.3'),150),('1e-3',mpf('1e-3'),200),('1e-30',mpf('1e-30'),300),('exp(-1000)',mp.exp(-1000),200),('exp(-4200)',mp.exp(-4200),100)):
        ok,mn,bd=beam_test(rng,d,mpf(1)/100,npt); P.append(('d=%s, %d points. Smallest a/a0, 4b/a0, c, c+sqrt(ab)-|S| seen: %s'%(nm,npt,', '.join(mp.nstr(q,4) for q in mn)),ok and bd))
    P.append(('direct test in the shell (4802/10000<r<11/20 and 2<r<2.0985), 90 points',shell_test(rng,90,mpf(0))))
    bad1=beam_test(rng,mpf('1e-3'),mpf(1)/4,40)[0]; bad2=beam_test(rng,mpf('1e-30'),mpf(1)/100,24,k=mpf(0),left=True)[0]; bad3=b_ratio_boxes(Q(1,10),400)
    P.append(('negative controls: beam 25 times too strong FAILS, slope k=0 FAILS, interval bound at eps=1/10 FAILS',not bad1 and not bad2 and bad3<0))
    report(3,P); line(3,'constants of the DEC proof (Lemmas 5 to 7). The direct tests are samples. The statement for all points and all 0<d<1 rests on proof.md')
    # ---- 4
    P=[('E>=1 on (0,7/10]: 21/20 >= 49/51',sp.Rational(21,20)>=sp.Rational(49,51))]
    up=lambda L:iv.sqrt(Ainv2[1]/(1+EPS*(iv.mpf(L)+iv.log(Q(7,10))))); u1,u2=up(1000),up(4200)
    P.append(('d=exp(-1000): T/L <= 0.982 < 1',hi(u1)<=mpf('.982'))); P.append(('d=exp(-4200): T/L <= 0.497 < 1/2',hi(u2)<=mpf('.497')))
    lw=iv.sqrt(Ainv2[0]/(1+EPS*(1000+Q(5,2)))); P.append(('d=exp(-1000): T/L >= 0.940, so the size is known',lo(lw)>=mpf('.940')))
    P.append(('T<L for every ln(1/d)>=961, and T>L for every ln(1/d)<=876',hi(up(961))<1 and lo(iv.sqrt(Ainv2[0]/(1+EPS*(876+Q(5,2)))))>1))
    cF=mp.quad(lambda q:(mp.exp(1.5*q-q*q/(1-q*q))-1)/q,[0,.5,.9,1]); th=100*(1/A1**2-1)-cF
    print('   explicit member: F(d) = ln(1/d) + %s for small d, so T<L exactly when ln(1/d) > %s (floating point)'%(mp.nstr(cF,6),mp.nstr(th,6)))
    P.append(('explicit threshold between 918 and 919 (floating point)',918<th<919))
    g,rr,W,A,h=beam_point(mpf(0),mpf(0),mp.exp(-1000),mpf(1)/100); A*=A1; W*=A1; C=rr**2*(1+h); al=A*rr/mp.sqrt(C); om=h*W*rr**2/C
    P.append(('explicit member: alpha+omega sqrt(C) = %s > 1, T/L = %s (floating point)'%(mp.nstr(al+om*mp.sqrt(C),7),mp.nstr(1/(W*mp.sqrt(C)),7)),al+om*mp.sqrt(C)>1 and abs(om+al/mp.sqrt(C)-W)<1e-30))
    P.append(('negative control: d=1/10 does not violate the bound',hi(iv.sqrt(Ainv2[0]/(1+EPS*(iv.log(iv.mpf(10))+Q(5,2)))))>1 and lo(iv.sqrt(Ainv2[0]/(1+EPS*(iv.log(iv.mpf(10))+Q(5,2)))))>1))
    report(4,P); line(4,'the bound T >= L fails at the unique maximum of Omega_+')
    # ---- 5
    ok=all(hi(up(L))<=lo(33/iv.sqrt(iv.mpf(L))) for L in(10,100,1000,10**4,10**6,10**12))
    P=[('T/L <= 33/sqrt(ln(1/d)) : 100*10.602 <= 33^2 and 1+ln(7/10)/100>0',hi(100*Ainv2[1])<=33**2 and lo(1+EPS*iv.log(Q(7,10)))>0),('sample values of ln(1/d) up to 10^12',ok)]
    report(5,P); line(5,'T/L tends to 0 along the family with fixed background, mass and beam strength (the limit rests on proof.md)')
    # ---- 6
    J0=Q(1,2000); P=[]
    K1=Q(3,5)/Q(11,20)**2; j=J0*iv.sqrt(Q(1,3))*200/(2*Q(1,8)); p2=(8*J0)**2
    P.append(('|S\'|<=5 on a fine sample (proved in proof.md)',max(S1(mpf(i)/2000) for i in range(1,2000))<=5))
    P.append(('dragging window: K(1-11/16)-|j|-P^2 > 0.38',lo(K1*Q(5,16)-j-p2)>mpf('.38')))
    rat=iv.exp(Q(5,4)*iv.log(Q(23,50))-Q(3,2)*iv.log(Q(11,20))); w0=J0*Q(1,20)*Q(11,20)*rat/iv.sqrt(Bm)*16
    P.append(('Omega_+ inside r<=11/20 is at most 0.93 of its value at the ring',hi(rat+w0)<=mpf('.93')))
    P.append(('direct test with dragging, 90 points, DEC and strong condition',shell_test(rng,90,mpf(1)/2000)))
    P.append(('negative control: dragging 100 times larger FAILS',not shell_test(rng,18,mpf(1)/20)))
    report(6,P); line(6,'the same with a horizon of nonzero angular velocity')
    ok=all(results.values()) and len(results)==6
    print('ALL CLAIMS PASS' if ok else 'SOME CLAIM FAILED'); print('time %.0f s'%(time.time()-T0),file=sys.stderr)
    return 0 if ok else 1
if __name__=='__main__': sys.exit(main())
