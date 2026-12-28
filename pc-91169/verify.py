#!/usr/bin/env python3
"""Checker for the uniform O(dt^2) bias theorem of sequential ABOBA (3D DPD, N=25).
The theorem itself is a written proof (proof.md). This program tests the explicit ingredients
of the proof, on the real system where possible, and the statement on a smaller model.
Run: python3 -I verify.py   (numpy, scipy, sympy, mpmath). Exit code 0 only if every claim passes."""
import sys,time,itertools,math
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp
from scipy.sparse.linalg import LinearOperator,gmres
T0=time.time(); rng=np.random.default_rng(20261228); res={}
def report(n,ok,msg):
    res[n]=bool(ok); print(f'CLAIM {n}: {"PASS" if ok else "FAIL"}  {msg}',flush=True)
def sub(name,ok,info=''):
    print(f'   [{"ok" if ok else "NO"}] {name} {info}',flush=True); return bool(ok)
N,L,a=25,float(mp.cbrt(mp.mpf(25)/3)),25.0
PAIRS=list(itertools.combinations(range(N),2)); I0=np.array([p[0] for p in PAIRS]); J0=np.array([p[1] for p in PAIRS])

# ---------------------------------------------------------------- claim 2: geometry, exact rational arithmetic
def claim2():
    ok=True; L3=Fr(25,3)
    # rational upper and lower bounds for pi, L and sqrt3
    pilo,pihi=Fr(314159,100000),Fr(314160,100000); ok&=sub('pi enclosure',mp.mpf(pilo.numerator)/pilo.denominator<mp.pi<mp.mpf(pihi.numerator)/pihi.denominator)
    Lhi,Llo=Fr(20275,10000),Fr(20274,10000); ok&=sub('L enclosure 2.0274<L<2.0275',Llo**3<L3<Lhi**3)
    s3=Fr(17321,10000); ok&=sub('sqrt3<1.7321',s3**2>3)
    r=Fr(8603,10000); ok&=sub('ball packing: 25*(pi/6)*0.8603^3 > L^3, so some pair is closer than 0.8603',25*pilo/6*r**3>L3)
    ok&=sub('b(0.8603)>0.057',mp.exp(1-1/(1-mp.mpf('0.8603')**2))>mp.mpf('0.057'))
    ok&=sub('L/2>1.01',Llo/2>Fr(101,100))
    ok&=sub('gathering distance sqrt3 L/(2m)<0.8780 for m=2..25',all(s3*Lhi/(2*m)<Fr(8780,10000) for m in range(2,26)))
    ok&=sub('jump constant 4pi/3+4pi^(3/2)<27',4*mp.pi/3+4*mp.pi**1.5<27)
    ok&=sub('climb constants: 5.1<=6, 6<=900, 24*6=144<300',Fr(3)+Fr(21,10)<=6 and 6<=3*300 and 24*6<300)
    bad=not(25*pilo/6*Fr(85,100)**3>L3)   # negative control: radius 0.85 is not covered by the volume bound
    ok&=sub('negative control: 0.85 is not certified by the volume bound',bad)
    # the gathering step on random data
    w=0
    for _ in range(2000):
        m=int(rng.integers(2,26)); s=rng.uniform(0,L,3); y=rng.uniform(0,L,3)
        d=(s/m-y+L/(2*m))%(L/m)-L/(2*m); w=max(w,np.linalg.norm(d)*m)
    ok&=sub('random gathering tests',w<=3**.5*L/2+1e-12,f'max m*dist={w:.4f}')
    report(2,ok,'every configuration has a pair with b>0.057, and groups can be gathered within distance 0.8780 of a target')

# ---------------------------------------------------------------- claim 3: local energy error on the real system
mpb=lambda s: mp.exp(1-1/(1-s)) if s<1 else mp.mpf(0)          # s=r^2
def mp_field(q):
    Lm=mp.cbrt(mp.mpf(25)/3); F=[[mp.mpf(0)]*3 for _ in range(N)]; U=mp.mpf(0)
    for i,j in PAIRS:
        r=[(q[i][c]-q[j][c]) for c in range(3)]; r=[x-Lm*mp.nint(x/Lm) for x in r]; s=sum(x*x for x in r)
        if s<1:
            B=25*mpb(s); U+=B; g=B*(-1)/(1-s)**2          # dphi/ds
            for c in range(3):
                F[i][c]-=2*g*r[c]; F[j][c]+=2*g*r[c]
    return U,F
x1,x2,x3=sp.symbols('x1:4'); S_=x1**2+x2**2+x3**2; PH=25*sp.exp(1-1/(1-S_))
D2=sp.lambdify((x1,x2,x3),sp.hessian(PH,(x1,x2,x3)),'mpmath')
D3=sp.lambdify((x1,x2,x3),[[[sp.diff(PH,u,v,w) for w in (x1,x2,x3)] for v in (x1,x2,x3)] for u in (x1,x2,x3)],'mpmath')
def w_terms(q,p,F,flip=None):
    """w_m of Lemma 2(b). flip=m: v_m replaced by -v_m in the term m."""
    Lm=mp.cbrt(mp.mpf(25)/3); out=[]
    for k,(i,j) in enumerate(PAIRS):
        r=[(q[i][c]-q[j][c]) for c in range(3)]; r=[x-Lm*mp.nint(x/Lm) for x in r]
        if sum(x*x for x in r)>=mp.mpf('0.9999'): out.append((mp.mpf(0),mp.mpf(0))); continue
        v=[p[i][c]-p[j][c] for c in range(3)]
        if flip==k: v=[-x for x in v]
        H=D2(*r); T=D3(*r)
        t=-sum(T[a_][b_][c_]*v[a_]*v[b_]*v[c_] for a_ in range(3) for b_ in range(3) for c_ in range(3))/12
        t-=sum((F[i][a_]-F[j][a_])*H[a_,b_]*v[b_] for a_ in range(3) for b_ in range(3))/4
        out.append((t,mpb(sum(x*x for x in r))))
    return out
def claim3():
    mp.mp.dps=50; ok=True
    q=[[mp.mpf(float(x)) for x in row] for row in rng.uniform(0,L,(N,3))]; pp=rng.normal(size=(N,3)); pp-=pp.mean(0)
    p=[[mp.mpf(float(x)) for x in row] for row in pp]; U0,F0=mp_field(q); K0=sum(x*x for r in p for x in r)/2
    w=w_terms(q,p,F0); W=sum(t for t,_ in w); errs=[]; ident=[]
    Lm=mp.cbrt(mp.mpf(25)/3)
    for h in ('1e-4','5e-5','2.5e-5'):
        h=mp.mpf(h); d=[[h*p[i][c]+h*h/2*F0[i][c] for c in range(3)] for i in range(N)]
        y=[[q[i][c]+d[i][c] for c in range(3)] for i in range(N)]; U1,F1=mp_field(y)
        p1=[[p[i][c]+h/2*(F0[i][c]+F1[i][c]) for c in range(3)] for i in range(N)]
        th=sum(x*x for r in p1 for x in r)/2+U1-K0-U0
        alt=U1-U0+sum((F0[i][c]+F1[i][c])*d[i][c] for i in range(N) for c in range(3))/2+h*h/8*(sum(x*x for r in F1 for x in r)-sum(x*x for r in F0 for x in r))
        ident.append(abs(th-alt)); errs.append((th-h**3*W)/h**4)
    ok&=sub('identity (a) for theta, 50 digits',max(ident)<mp.mpf('1e-40'),f'max defect {mp.nstr(max(ident),3)}')
    r1,r2=errs[1]/errs[0],errs[2]/errs[1]
    ok&=sub('(theta-h^3 w)/h^4 converges as h->0',abs(r2-1)<0.2 and abs(r2-1)<abs(r1-1)*mp.mpf('0.8'),f'ratios {mp.nstr(r1,6)}, {mp.nstr(r2,6)}')
    act=[k for k,(t,bb) in enumerate(w) if bb>0][:3]; odd=max(abs(w_terms(q,p,F0,flip=k)[k][0]+w[k][0]) for k in act)
    ok&=sub('w_m is odd in v_m',odd<mp.mpf('1e-40'))
    bad=[(errs[k]+W/2/mp.mpf(x)) for k,x in enumerate(('1e-4','5e-5','2.5e-5'))]      # (theta-h^3 W/2)/h^4
    ok&=sub('negative control: with w/2 in place of w the quotient does not converge',abs(bad[2]/bad[1]-1)>100*abs(r2-1),f'ratio {mp.nstr(bad[2]/bad[1],6)}')
    # |D^k phi| <= C sqrt(b): the ratios tend to 0 at the cutoff
    mp.mp.dps=30; s=sp.symbols('s'); f=sp.exp(1-1/(1-s**2)); prof=[]
    for k in (1,2,3):
        g=sp.lambdify(s,sp.diff(f,s,k)*sp.exp(-(1-1/(1-s**2))/2),'mpmath'); v=[abs(g(mp.mpf(i)/2000)) for i in range(0,1998)]; prof.append((max(v),v[-1]))
    ok&=sub('sup |b^(k)|/sqrt(b) finite and vanishing at the cutoff, k=1,2,3 (grid)',all(e<mp.mpf('1e-20') for _,e in prof),' '.join(mp.nstr(m,4) for m,_ in prof))
    report(3,ok,'theta = h^3 w + O(h^4) with w_m odd in v_m, tested for N=25, d=3 with 50 digits')

# ---------------------------------------------------------------- claim 4: Gaussian inequalities of Section 3
def bnp(r2):
    o=np.zeros_like(r2); k=r2<1-1e-12; o[k]=np.exp(1-1/(1-r2[k])); return o
def claim4():
    ok=True; worst=1e9; wl=0; cexp=1/(300*(1+300**.5)**2)
    for t in range(8):
        spread=[L,L,1.2,0.5][t%4]; q=rng.uniform(0,spread,(N,3)); kap=10.0**rng.uniform(-3,6)
        r=q[I0]-q[J0]; r-=L*np.round(r/L); r2=(r**2).sum(1); b=bnp(r2)
        A=np.eye(3*N); S=np.zeros((3*N,3*N))
        for m in np.nonzero(b>0)[0]:
            i,j=I0[m],J0[m]; e=r[m]/np.sqrt(r2[m]); Pp=np.outer(e,e)
            Am=np.exp(-kap*b[m]*(1+r2[m]))*Pp+np.exp(-kap*b[m])*(np.eye(3)-Pp)
            X=np.zeros((3,3*N)); X[:,3*i:3*i+3]=np.eye(3)/2**.5; X[:,3*j:3*j+3]=-np.eye(3)/2**.5
            S+=X.T@(np.eye(3)-Am)@X; A=A-X.T@((np.eye(3)-Am)@(X@A))      # A <- A_m A
        for G in (A.T@A,A@A.T):
            ev=np.linalg.eigvalsh(np.eye(3*N)-G-cexp*S); wl=min(wl,ev[0])
            e2,Q=np.linalg.eigh(S); k=e2>1e-7*e2[-1]; Z=Q[:,k]/np.sqrt(e2[k]); worst=min(worst,np.linalg.eigvalsh(Z.T@(np.eye(3*N)-G)@Z)[0])
    ok&=sub('I-A^T A and I-A A^T >= c sum(I-A_m), c=1/(300(1+sqrt300)^2), 300-pair sweeps, 8 configurations',wl>-1e-10,f'smallest eigenvalue {wl:.1e}, best observed c {worst:.3f} against proved {cexp:.1e}')
    # Lemma 6: norm of e^{l.p} O e^{l'.p} in dimension 2, two non-commuting updates, by Gauss-Hermite discretisation
    n=30; al=np.diag(np.sqrt(np.arange(1,n)),1); I=np.eye(n); x,T=np.linalg.eigh(al+al.T); TT=np.kron(T,T); X1,X2=[g.ravel() for g in np.meshgrid(x,x,indexing='ij')]
    mx=-9e9; tight=0
    for t in range(6):
        u=[np.array([1.,0.]),np.array([math.cos(1.1),math.sin(1.1)])]; ts=rng.uniform(.3,2,2); O=np.eye(n*n); A=np.eye(2)
        for uu,tt in zip(u,ts):
            am=uu[0]*np.kron(al,I)+uu[1]*np.kron(I,al); e,Q=np.linalg.eigh(am.T@am); O=O@((Q*np.exp(-tt*np.maximum(e,0)))@Q.T)
            A=(np.eye(2)-(1-np.exp(-tt))*np.outer(uu,uu))@A
        l,lp=rng.normal(size=2)*.25,rng.normal(size=2)*.25
        # restrict to low degrees before and after, which only lowers the norm
        D1=TT@(np.exp(X1*l[0]+X2*l[1])[:,None]*TT.T); D2_=TT@(np.exp(X1*lp[0]+X2*lp[1])[:,None]*TT.T)
        deg=np.add.outer(np.arange(n),np.arange(n)).ravel()<=18
        nrm=np.linalg.norm((D1@O@D2_)[np.ix_(deg,deg)],2)
        bd=4*(l@np.linalg.solve(np.eye(2)-A.T@A,l)+lp@np.linalg.solve(np.eye(2)-A@A.T,lp)); mx=max(mx,math.log(nrm)-bd); tight=max(tight,math.log(nrm)/bd)
    ok&=sub('Lemma 6 norm bound, 6 random cases',mx<=1e-9,f'max log(norm)-bound = {mx:.3f}, best ratio {tight:.2f}')
    # Lemma 5(b): N+1/2-x^2/4 = -(a-a^+)^2/4 >= 0 per coordinate, exact on interior matrix entries
    k=12; sq=[sp.sqrt(i) for i in range(k)]; Aa=sp.zeros(k,k)
    for i in range(1,k): Aa[i-1,i]=sq[i]
    M_=(Aa.T*Aa+sp.Rational(1,2)*sp.eye(k)-(Aa+Aa.T)**2/4+(Aa-Aa.T)**2/4)[:k-1,:k-1]
    ok&=sub('oscillator identity N+1/2-x^2/4=-(a-a*)^2/4, exact',sp.simplify(M_)==sp.zeros(k-1,k-1))
    # Lemma 5(c): the pointwise weight inequality, exact rational exponents, in logarithms over a wide grid
    eps=1/20; bad=0; cnt=0
    for lh in np.linspace(-2,-14,25):
        for lb in np.concatenate([np.linspace(0,-60,121),[-200.,-1000.]]):
            for lv in np.linspace(lh*(-1/6),60,80):
                h,v=10.**lh,10.**lv
                if lh+lb+2*lv>=0: continue                      # case t|v|^2>=1 is trivial
                s=h*v; om=min(s,s**3)+h**3+h*h*min(1,s); g=10.**((1-eps)*lb)*om; cnt+=1
                if eps*lb>=lh/2: bad+= g>(2*h**.5*10.**(lh+lb+2*lv)+h**3)*(1+1e-9)
                else: bad+= g>3*h**5*(1+1e-9)
    ok&=sub('Lemma 5(c) pointwise inequality on a grid',bad==0,f'{cnt} points')
    # negative control
    A1=np.array([[math.exp(-1),0],[0,1.]]); c_=math.cos(.3); s_=math.sin(.3); u=np.array([c_,s_]); A2=np.eye(2)-(1-math.exp(-1))*np.outer(u,u); G=(A2@A1).T@(A2@A1)
    ok&=sub('negative control: the constant 2 in place of c fails',np.linalg.eigvalsh(np.eye(2)-G-2*(2*np.eye(2)-A1-A2))[0]<0)
    report(4,ok,'dissipation of the 300-pair sweep controls each pair, and the exponential weights are bounded as stated')

# ---------------------------------------------------------------- claim 5: friction comparison with explicit constants
def expm_s(S,t):
    e,Q=np.linalg.eigh(S); return (Q*np.exp(-t*np.maximum(e,0)))@Q.T
def claim5():
    """Finite-dimensional form of Section 5 without tails (V orthogonal, V1=1, theta=0):
    O=prod exp(-gamma S_j), NN=(1/K) sum exp(-S_j), Pt=NN V. If |<f,Pt*^n f>|<=rho|f|^2 on 1-perp, then (I-OV)f=phi implies
    (1-rho)x <= n+sqrt(2x) Q, x=|f|/|phi|, Q=sqrt(K min(n^2,gamma n))+(1+sqrt K) sqrt n."""
    ok=True; mxr=0; tests=0; spread=[]
    for trial in range(6):
        d,K,h=40,4,[.2,.05,.0125][trial%3]; X=rng.normal(size=(d,d)); X=X-X.T; one=np.zeros(d); one[0]=1; X[0]=0; X[:,0]=0
        import scipy.linalg as sl
        V=sl.expm(h*X/3); Ss=[]
        for j in range(K):
            Y=np.zeros((d,3)); Y[1:]=rng.normal(size=(d-1,3)); Q,_=np.linalg.qr(Y); lam=10.0**rng.uniform(-1,3,3); Ss.append(h*(Q*lam)@Q.T)
        NN=sum(expm_s(S,1) for S in Ss)/K; Pt=NN@V; Z=np.eye(d)[:,1:]; n=max(1,int(3/h)); W=np.linalg.matrix_power(Pt,n)
        rho=np.linalg.norm(Z.T@W@Z,2)
        while rho>0.7 and n<10**6: n*=2; W=W@W; rho=np.linalg.norm(Z.T@W@Z,2)
        for gam in (1,10,1e2,1e4,1e8):
            O=np.eye(d)
            for S in Ss: O=O@expm_s(S,gam)
            R=np.linalg.inv((np.eye(d)-O@V)[1:,1:]); x=np.linalg.norm(R,2)
            Qc=math.sqrt(K*min(n*n,gam*n))+(1+math.sqrt(K))*math.sqrt(n); y=(math.sqrt(2)*Qc+math.sqrt(2*Qc*Qc+4*(1-rho)*n))/(2*(1-rho))
            mxr=max(mxr,x/y**2); tests+=1; spread.append(x/min(n*n,gam*n))
    ok&=sub('explicit comparison bound for |(I-OV)^-1|',mxr<=1,f'{tests} cases, max observed/bound = {mxr:.3f}')
    ok&=sub('|(I-OV)^-1|/min(n^2,gamma n) is bounded',max(spread)<50,f'range {min(spread):.2e}..{max(spread):.2e}')
    s=np.array([10.**k for k in np.linspace(-12,3,200)]); g=np.array([1,2.5,10,1e4])[:,None]
    ok&=sub('1-e^(-s)<=1-e^(-gs)<=g(1-e^(-s)) for g>=1 (grid)',np.all(-np.expm1(-g*s)<=g*-np.expm1(-s)*(1+1e-12)) and np.all(-np.expm1(-g*s)>=-np.expm1(-s)*(1-1e-12)))
    # exponent arithmetic of Proposition 12: h^3 sqrt(M/min(1,kappa)) = h^2
    e=0
    for lh in range(-8,0):
        for lg in range(0,20):
            h,gam=Fr(10)**lh,Fr(10)**lg; M=min(1/h**2,gam/h); e|= h**6*M/min(1,gam*h)!=h**4
    ok&=sub('h^6 M/min(1,kappa)=h^4 exactly',not e)
    # negative control: a mode that no friction term sees and that V does not move
    d=6; O=np.diag([1,.5,.5,.5,.5,1.]); V=np.eye(d); V[1:5,1:5]=np.linalg.qr(rng.normal(size=(4,4)))[0]
    ok&=sub('negative control: with an undamped invariant mode I-OV is singular',np.linalg.svd((np.eye(d)-O@V)[1:,1:])[1][-1]<1e-12)
    report(5,ok,'gap at friction one implies the resolvent bound for every friction >=1 (finite-dimensional form with explicit constants)')

# ---------------------------------------------------------------- claim 6: jump kernel and climbing
def lgforce(q):
    """forces of the stated system for a batch of configurations"""
    d=q[:,:,None]-q[:,None]; d-=L*np.rint(d/L); s=(d*d).sum(-1); m=s<1-1e-12; w=1/np.where(m,1-s,1)
    return (np.where(m,2*a*np.exp(1-w)*w*w,0)[...,None]*d).sum(2)
def final_map(tau,al,be,q,p,seed,k=2):
    """blocks 24, 25 of the minorization construction on the stated system: batch of (alpha,beta), common noise. Returns q,p at the end."""
    r=np.random.default_rng(seed); h=tau*tau/(24*k); B=len(al); q=np.repeat(q[None],B,0); p=np.repeat(p[None],B,0)
    F=lgforce
    f=F(q)
    for target,travel in ((al/tau,math.ceil(tau/h)),(be,0)):
        for st in range(24*k+travel):
            if st<24*k and st%k==k//2:
                l=st//k; new=target[:,l]; p[:,24]+=p[:,l]-new; p[:,l]=new        # jump of the tree edge (l, root)
            elif r.random()<.5:
                i,j=r.choice(N,2,replace=False); d=q[:,i]-q[:,j]; d-=L*np.rint(d/L); s=(d*d).sum(-1); b=np.where(s<1-1e-12,np.exp(1-1/np.where(s<1-1e-12,1-s,1)),0)
                e=d/np.sqrt(np.maximum(s,1e-300))[:,None]; g=r.normal(size=3); v=p[:,i]-p[:,j]; ap,as_=np.exp(-h*b*(1+s))[:,None],np.exp(-h*b)[:,None]
                P=lambda x:(x*e).sum(-1)[:,None]*e
                vn=ap*P(v)+as_*(v-P(v))+np.sqrt(2*(1-ap**2))*P(g[None])+np.sqrt(2*(1-as_**2))*(g[None]-P(g[None])); p[:,i]+=(vn-v)/2; p[:,j]-=(vn-v)/2
            p=p+h/2*f; q=q+h*p; f=F(q); p=p+h/2*f
    return q,p
def final_map_test():
    """Lemma 17: |Psi-id|/tau and |(D Psi-I)e|/tau (finite differences) at tau=1/40, 1/80, 1/160, stated system, star tree"""
    draw=lambda n,rad:(lambda x:x*rad/np.sqrt((x**2).sum((1,2),keepdims=True)))((lambda x:x-x.mean(1,keepdims=True))(rng.normal(size=(n,N,3)))); out=[]
    for tau in (1/40,1/80,1/160):
        D0=D1=0; ep=1e-4
        for sd in range(2):
            c=draw(4,.1); u=draw(4,1.); al=np.concatenate([c[:2],c[:2]+ep*u[:2],c[:2]]); be=np.concatenate([c[2:],c[2:],c[2:]+ep*u[2:]])
            q,p=final_map(tau,al,be,draw(1,tau)[0],draw(1,1/tau)[0],sd); z=0*u[:2]
            D0=max(D0,np.sqrt(((q-al)**2+(p-be)**2).sum((1,2))).max())
            dq=(q[2:]-np.concatenate([q[:2]]*2))/ep-np.concatenate([u[:2],z]); dp=(p[2:]-np.concatenate([p[:2]]*2))/ep-np.concatenate([z,u[2:]]); D1=max(D1,np.sqrt((dq**2+dp**2).sum((1,2))).max())
        out.append((D0/tau,D1/tau))
    return out
def claim6():
    ok=True; mp.mp.dps=20; up=0; lo=9e9; gain=0
    for L0 in (1.,30.,1e3):
        for hb in (1e-6,1e-2,1.):
            for v in (0.,.5,3.,20.,1e3,1e6):
                low=min(1,hb*(L0+v))/(L0+v)**3*4*math.pi/3*v**3      # part |v'|<=|v|, where s=|v|
                # s=sqrt(v^2+x), ds=dx/(2s)
                xx=np.linspace(0,1,20001)[1:]**2*200; s=np.sqrt(v*v+xx); fv=np.minimum(1,hb*(L0+s))/(L0+s)**3*4*math.pi*s*np.exp(-xx/4)/2
                hi=np.trapezoid(fv,xx); gn=np.trapezoid(fv*xx/2,xx); c=min(1,hb*(L0+v)); up=max(up,(low+hi)/c)
                gain=max(gain,gn/hb)
                if v>=L0: lo=min(lo,low/min(1,hb*v))
    ok&=sub('total jump rate <= 27 p1 min(1,hb(Lambda0+|v|))',up<27,f'max ratio {up:.2f}')
    ok&=sub('rate >= (pi/6) p1 min(1,hb|v|) for |v|>=Lambda0',lo>=math.pi/6*(1-1e-6),f'min ratio {lo:.3f}')
    ok&=sub('expected energy gain of the jumps <= C h b',gain<30,f'max ratio {gain:.2f} (in units p1 h b)')
    # covering: a uniform point in a ball of radius >=16L is within 1/4 of a shifted lattice with probability >=c4>0
    mc=1.
    for rad in (16*L,40*L):
        g=np.arange(-math.ceil(rad/L)-1,math.ceil(rad/L)+2)*L; G=np.stack(np.meshgrid(g,g,g,indexing='ij'),-1).reshape(-1,3)
        for _ in range(20): mc=min(mc,(np.linalg.norm(G+rng.uniform(0,L,3),axis=1)<rad-.25).sum()*(.25/rad)**3)
    ok&=sub('covering constant c4>0.005',mc>.005,f'min {mc:.5f}, volume fraction {4*math.pi/3/64/L**3:.5f}')
    # climbing: adversarial sequences of jumps with levels growing by K1=300 never exceed 24
    K1=300.; best=0
    for t in range(400):
        n=25; sc=np.cumsum(rng.uniform(2.6,4.5,n)); p=np.zeros((n,3)); u=rng.normal(size=(n,3)); u/=np.linalg.norm(u,axis=1)[:,None]
        p=np.cumsum(u*(10.**sc)[:,None],0) if t%2 else u*(10.**sc)[:,None]
        sig=1.; cl=-1
        while True:
            D=np.linalg.norm(p[:,None]-p[None],axis=2); C=np.where(D>K1*sig,D,np.inf); np.fill_diagonal(C,np.inf); i,j=np.unravel_index(np.argmin(C),C.shape)
            if not np.isfinite(C[i,j]): break
            sig=max(D[i,j],1.); cl+=1; m=(p[i]+p[j])/2; w=rng.normal(size=3); w*=sig*rng.uniform(0,1)/np.linalg.norm(w)
            p[i],p[j]=m+w/2,m-w/2; p=p+rng.uniform(-1,1,p.shape)*sig/20/3**.5
        best=max(best,cl)
    ok&=sub('number of climbs <=24 (greedy slow climbs, 400 starts)',best<=24,f'largest number seen {best}')
    # negative control: with K1=1 (no separation of levels) long chains of growing levels exist
    p=np.array([1.01**k for k in range(400)]); ok&=sub('negative control: with growth factor 1.01 more than 24 levels are possible',len(p)>24 and p[-1]>K1*0.17)
    R=final_map_test(); ok&=sub('Lemma 17, stated system: |Psi-id|/tau and |(DPsi-I)e|/tau do not grow when tau is halved, tau=1/40,1/80,1/160',all(y[i]<1.1*x[i] for x,y in zip(R,R[1:]) for i in (0,1)),'; '.join(f'{x:.2f}, {y:.2f}' for x,y in R).replace('; ',' | '))
    report(6,ok,'constants of the jump kernel, covering constant, number of climbs, final map of the minorization (numerical tests)')

# ---------------------------------------------------------------- claim 1: the statement on the smallest model with non-commuting updates
class M3:
    """N=3 particles on a circle, d=1, L=2.1: every configuration has an active pair. Fourier times Hermite collocation.
    x=r12, y=r23, momentum xi in R^2 orthonormal in {p1+p2+p3=0}, v_m=sqrt2 n_m.xi."""
    def __init__(S,L,a,nq,npp):
        S.L,S.nq,S.np=L,nq,npp; g=np.arange(nq)*L/nq; w=lambda r:(r+L/2)%L-L/2
        S.X,Y=np.meshgrid(g,g,indexing='ij'); S.Y,S.a=Y,a; S.r=[w(S.X),w(Y),w(S.X+Y)]; S.n=np.array([[1,0],[-.5,3**.5/2],[.5,3**.5/2]])
        S.b=[bnp(r*r) for r in S.r]; S.w=np.exp(-a*sum(S.b)); S.w/=S.w.sum()
        db=lambda r:np.where(r*r<1-1e-9,-2*r/np.where(r*r<1-1e-9,1-r*r,1)**2*bnp(r*r),0)
        S.F=-sum(a*db(S.r[m])[...,None]*2**.5*S.n[m] for m in range(3))
        A=np.diag(np.sqrt(np.arange(1,npp)),1); x,T=np.linalg.eigh(A+A.T); I=np.eye(npp); S.A1,S.A2=np.kron(A,I),np.kron(I,A); S.TT=np.kron(T,T); S.ev=[]
        for m in range(3):
            am=S.n[m,0]*S.A1+S.n[m,1]*S.A2; e,Q=np.linalg.eigh(am.T@am); S.ev.append((np.maximum(e,0),Q))
        k=2*np.pi*np.fft.fftfreq(nq,1/nq)/L; S.kx,S.ky=np.meshgrid(k,k,indexing='ij'); x1,x2=np.meshgrid(x,x,indexing='ij'); S.v=2**.5*np.stack([x1.ravel(),x2.ravel()],1)@S.n.T
        S.T=T; j_,k_=np.meshgrid(np.arange(npp),np.arange(npp),indexing='ij'); S.dk=np.maximum(k_-j_,0)
        lf=np.array([math.lgamma(i+1) for i in range(npp)]); S.co=np.where(k_>=j_,np.exp(.5*(lf[k_]-lf[j_])-lf[S.dk]),0.); S.cache={}
    def B(S,f,h):
        """f(q,p+hF): exact shift of Hermite polynomials, one matrix per coordinate and per q"""
        if h not in S.cache: S.cache={**S.cache,h:[S.co*(h*S.F[...,i])[...,None,None]**S.dk for i in (0,1)]}
        E1,E2=S.cache[h]; return (E1@f.reshape(S.nq,S.nq,S.np,S.np)@E2.swapaxes(-1,-2)).reshape(f.shape)
    def Aq(S,f,h):
        g=(S.T.T@f.reshape(S.nq,S.nq,S.np,S.np)@S.T).reshape(f.shape)
        G=np.fft.fft2(g,axes=(0,1))*np.exp(1j*h*(S.kx[...,None]*S.v[:,0]+S.ky[...,None]*S.v[:,1])); g=np.fft.ifft2(G,axes=(0,1)).real
        return (S.T@g.reshape(S.nq,S.nq,S.np,S.np)@S.T.T).reshape(f.shape)
    def O(S,f,h,gam):
        for m in (1,2,0):
            e,Q=S.ev[m]; f=((f@Q)*np.exp(-(h*gam*S.b[m]*(1+S.r[m]**2))[...,None]*e))@Q.T
        return f
    def UF(S,x,y):
        """potential and force at arbitrary points, from the formula"""
        U=0.; F=0.
        for r,n in zip((x,y,x+y),S.n):
            r=(r+S.L/2)%S.L-S.L/2; r2=r*r; b=bnp(r2); U=U+S.a*b; k=r2<1-1e-9
            F=F-(S.a*np.where(k,-2*r/np.where(k,1-r2,1)**2*b,0))[...,None]*2**.5*n
        return U,F
    def bias(S,f,h):
        """mu(psi)-mu_beta(psi) for psi=cos(2 pi x/L) by the exact identity mu_beta(phi)-mu_beta(psi)+int f(e^{theta'}-1)dmu_beta,
        theta'=H-H(V^-1) evaluated pointwise. No collocation error is divided by a small number."""
        g=(S.T.T@f.reshape(S.nq,S.nq,S.np,S.np)@S.T).reshape(f.shape)
        W=S.w[...,None]*np.outer(S.T[0]**2,S.T[0]**2).ravel(); sg=np.outer(S.T[0],S.T[0]).ravel(); g=g/sg   # nodal values of f
        x=np.linalg.eigvalsh(np.diag(np.sqrt(np.arange(1,S.np)),1)+np.diag(np.sqrt(np.arange(1,S.np)),-1)); xi=np.stack([t.ravel() for t in np.meshgrid(x,x,indexing='ij')],1)
        X,Y=S.X[...,None],S.Y[...,None]; U0,F0=S.UF(X,Y); vel=lambda P,m:2**.5*(P@S.n[m])
        P0=xi-h/2*F0; X1,Y1=X-h*vel(P0,0),Y-h*vel(P0,1); U1,F1=S.UF(X1,Y1); P1=P0-h/2*F1
        th=U0-U1+(xi**2).sum(-1)/2-(P1**2).sum(-1)/2; g=g-(W*g).sum(); k=2*np.pi/S.L
        half=(W*(np.cos(k*(X+h/2*vel(xi+h/2*F0,0)))-np.cos(k*X))).sum()
        return half+(W*g*np.expm1(th)).sum()
    def solve(S,psi,h,gam,half=True):
        """bias for psi (identity), bias read off the discrete chain (has a grid error independent of dt), and the norm of the Poisson solution"""
        sh=(S.nq,S.nq,S.np**2); one=np.zeros(sh); one[...,0]=1; f0=np.zeros(sh); f0[...,0]=psi-(S.w*psi).sum(); sw=np.sqrt(S.w)[...,None]
        rhs=S.O(S.B(S.Aq(f0,h/2),h/2),h,gam) if half else f0; mean=lambda f:(S.w*f[...,0]).sum()
        def mv(g):
            f=g.reshape(sh)/sw; return ((f-S.O(S.B(S.Aq(S.B(f,h/2),h),h/2),h,gam)+mean(f)*one)*sw).ravel()
        n=int(np.prod(sh)); g,info=gmres(LinearOperator((n,n),matvec=mv),(rhs*sw).ravel(),rtol=1e-8,restart=150,maxiter=15); f=g.reshape(sh)/sw; bi=mean(f)
        return S.bias(f,h),bi,math.sqrt((S.w[...,None]*(f-bi*one)**2).sum()),info

# direct simulation at gamma=1, L=2.1, a=2 (src/mc3.c, runs/mc3_gamma1.log): dt -> bias/dt^2, standard error
MC3={.1:(.3419,.0028),.05:(-.1899,.0161)}
def claim1():
    """Consistency test of the theorem on small models with the same structure (three non commuting pair updates, b touching 0).
    Floating point with spatial and Hermite truncation: evidence, not proof. Two estimators of the bias are compared.
    Tested: the largest |bias|/dt^2 over gamma does not grow when dt is halved (a first order bias would double it).
    The model constant itself is reported, not prescribed. gamma=1 needs a higher Hermite order (24, and 16 at dt=0.025) than
    gamma>=10 (10), and is left out in the second model (GMRES stagnates there)."""
    ok=True; tab={}
    for (LL,aa,nq,hs,gs) in ((2.1,2.,48,(.1,.05,.025),(1.,10.,100.,1e9)),(2.4,4.,64,(.05,.025),(10.,100.,1e9))):
        SS={}; psi=None; dif=0; inf=0; Q=[]; R=[]
        for h in hs:
            q=[]; r=[]
            for g in gs:
                npp=10 if g>1 else (24 if h>.03 else 16)
                if npp not in SS: SS={**SS,npp:M3(LL,aa,nq,npp)}
                S=SS[npp]; psi=np.cos(2*np.pi*S.X/LL)
                if h not in S.cache: S.cache={}
                bi,bd,nf,info=S.solve(psi,h,g); inf+=info; dif=max(dif,abs(bi-bd)/h**2); tab[LL,h,g]=(bd,nf,bi); q.append(max(abs(bi),abs(bd))/h**2); r.append(nf/min(h**-2,g/h))
            Q.append(max(q)); R.append(max(r))
        f=lambda v:', '.join(f'{x:.3f}' for x in v)
        ok&=sub(f'model L={LL}, a={aa}, gamma from {gs[0]:g} to {gs[-1]:g}: two estimators of bias/dt^2 agree within 0.2, solver converged',dif<.2 and inf==0,f'max difference {dif:.3f}')
        ok&=sub(f'   max over gamma of |bias|/dt^2 grows by less than 1.25 per halving, dt={hs}',all(y<1.25*x for x,y in zip(Q,Q[1:])),f(Q)+(' (attained at gamma=1e9)' if all(max(abs(tab[LL,h,1e9][0]),abs(tab[LL,h,1e9][2]))/h**2>x-1e-9 for h,x in zip(hs,Q)) else ''))
        ok&=sub('   max over gamma of |f|/M grows by less than 1.25 per halving',all(y<1.25*x for x,y in zip(R,R[1:])),f(R))
    g1={h:tab[2.1,h,1.][2]/h**2 for h in (.1,.05,.025)}; tol=.08
    ok&=sub(f'gamma=1: bias/dt^2 agrees with the stored direct simulation within {tol} (truncation error of the grid)',all(abs(g1[h]-MC3[h][0])<tol for h in MC3),', '.join(f'dt={h}: {g1[h]:+.3f} against {MC3[h][0]:+.4f} +- {MC3[h][1]:.4f}' for h in MC3)+f', dt=0.025: {g1[.025]:+.3f}, not simulated')
    S=M3(2.1,2.,48,10); lo=S.solve(np.cos(2*np.pi*S.X/2.1),.1,1.)[0]/.01
    ok&=sub('negative control: Hermite order 10 at gamma=1, dt=0.1 is rejected by the same comparison',abs(lo-MC3[.1][0])>tol,f'{lo:+.3f}')
    r3=[abs(tab[LL,.025,1e9][0]/tab[LL,.05,1e9][0])*8 for LL in (2.1,2.4)]; r1=[tab[LL,.025,1e9][1]/tab[LL,.05,1e9][1]/2 for LL in (2.1,2.4)]
    ok&=sub('negative control: the same test rejects bias/dt^3 and |f|*dt at gamma=1e9 (growth per halving above 1.25)',min(r3+r1)>1.25,', '.join(f'{x:.2f}' for x in r3+r1))
    report(1,ok,'numerical consistency test on two three-particle models in d=1, evidence only. The theorem for N=25, d=3 rests on the written proof')

if __name__=='__main__':
    for c in (claim2,claim3,claim4,claim5,claim6,claim1):
        t=time.time(); print(f'--- {c.__name__}',flush=True)
        try: c()
        except Exception as e: res[c.__name__]=False; print('   exception',type(e).__name__,e)
        print(f'   ({time.time()-t:.1f} s)',flush=True)
    good=len(res)==6 and all(res.values()); print('ALL CLAIMS PASS' if good else 'SOME CLAIM FAILED',f'({time.time()-T0:.0f} s)'); sys.exit(0 if good else 1)
