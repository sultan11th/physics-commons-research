#!/usr/bin/env python3
"""Checker for proof.md. Run: python3 -I verify.py   (needs numpy, scipy, mpmath, the profiles in runs/)
Claims 1-4 are theorems proved in proof.md. Here their ingredients (inequalities, constants, identities) are tested.
The bounds on I in claim 2 are certified by exact fractions and interval arithmetic.
Claim 5 is solved here from an analytic starting guess. Claim 6 starts from the saved profiles in runs/ (also perturbed)
and confirms them with a second discretization. It is not an independent search for the solutions."""
import os, sys, time
from fractions import Fraction as Fr
import numpy as np, mpmath as mp
from mpmath import iv
from scipy.integrate import solve_bvp
HERE=os.path.dirname(os.path.abspath(__file__)); rng=np.random.default_rng(14052); T0=time.time(); allok=True
def claim(n,ok,msg):
    global allok; allok&=bool(ok); print('CLAIM %d: %s  %s  [%.0fs]'%(n,'PASS' if ok else 'FAIL',msg,time.time()-T0),flush=True)
def note(ok,msg): print('   %s %s'%('ok  ' if ok else 'BAD ',msg),flush=True); return bool(ok)
c0=1/(3*np.pi**2); C3=4/(3*np.pi)

# ---------------------------------------------------------------- ingredients of Theorem B
def f2(p): return p/np.sqrt(1+p*p)+2*p*p/(1+p*p)*np.arcsinh(p)
def tau(p): w=np.sqrt(1+p*p); return p*w**3+p**3*w-np.arcsinh(p)-8*p**3/3
y=np.linspace(-30,30,60001); hy=y[1]-y[0]; r=np.exp(y)
TR=lambda g:hy*float(np.sum(g))
def functionals(u,rr=None):      # radial u on the log grid: G, A, D, mass
    rr=r if rr is None else rr
    du=np.gradient(u,y)/rr; rho=C3*u**3*rr**3; m=np.cumsum(rho)*hy-rho*hy/2
    return 4*np.pi*TR(du**2*rr**3),TR(rho/rr),.5*TR(m*m/rr),TR(rho)
def rand_u():
    u=np.zeros_like(r)
    for _ in range(3): u+=rng.uniform(.2,2)*(1+(r/np.exp(rng.uniform(-2,2)))**2)**(-rng.uniform(.8,3))
    return u
def claim1():
    p=np.concatenate([np.logspace(0,12,200001)]); ok=note(np.all(f2(p)>=2*np.log(p)),'(E1) f^2 >= 2 log p on [1,1e12]')
    p=np.logspace(-8,12,200001); ok&=note(np.all(f2(p)<=1+2*np.log(1+2*p)),'(E2) f^2 <= 1+2 log(1+2p)')
    ok&=note(np.all(np.diff(f2(p))>0),'f^2 increasing')
    p=np.logspace(-1,3,20001); ok&=note(np.all(tau(p)<=2*p**4) and np.all(tau(p)>=0),'(E3) 0 <= tau <= 2p^4 (closed form)')
    w=0; bad=0
    for _ in range(40):       # inequality (1) and scaling (E6)
        u=rand_u(); G,A,D,N=functionals(u)
        for R in (.1,1.,10.,100.):
            for th in (.1,.5,1.):
                rhs=TR(C3*u**3*r**3*np.maximum(1/r-1/R,0))-(1-th)*D+1/(2*R*th); bad+=(A-D>rhs*(1+1e-9)+1e-9)
        mu=np.exp(rng.integers(-3000,3000)*hy); G2,A2,D2,N2=functionals(mu*np.interp(np.log(mu*r),y,u))
        w=max(w,abs(G2/G/mu-1),abs(A2/A/mu-1),abs(D2/D/mu-1),abs(N2/N-1))
    ok&=note(bad==0,'inequality (1) on 480 random cases'); ok&=note(w<2e-3,'scaling (E6), worst relative error %.1e'%w)
    u=10**rng.uniform(-3,3,10**6); e=10**rng.uniform(-3,3,10**6); eta=10**rng.uniform(-2,1,10**6); v=np.maximum(u-e,0)
    ok&=note(np.all(u**3<=((1+eta)**3*v**3+(1+1/eta)**3*e**3)*(1+1e-12)),'splitting of u^3 in Step 4, 10^6 samples')
    # energy of the full model along the trial family of Step 1, with u0 = a(1+r)^-2 cut off, in the scaled variables
    u0=57/14*(1+r)**-2.*np.clip(np.log(1e4/r)/np.log(10),0,1); G,A,D,N=functionals(u0); q4=4*np.pi*TR(u0**4*r**3); Ihat=.0400384; res=[]
    for t in (1e3,1e5,1e7):   # alpha lambda = 1/1233
        Lam=8*np.pi**2*Ihat/3*t**(2/3)*1233; lq=(1-.1)*Lam/2; lp=lq+np.log(np.maximum(u0,1e-300)); big=lp>15; P=np.exp(np.minimum(lp,15))
        F=np.where(big,1+2*(lp+np.log(2)),f2(P)); du=np.gradient(u0,y)/r
        res.append((4*np.pi*TR(F*du**2*r**3)*Ihat/Lam-(A-D)+t**(-1/3)*q4/(4*np.pi**2))/(Ihat*G))
    ok&=note(res[-1]<0 and res[-1]<=res[0],'trial energy / (alpha Z^2 I G/r) at alpha^3Z^2=1e3,1e5,1e7: '+' '.join('%.4f'%x for x in res)+' (negative)')
    ok&=note(not np.all(f2(np.logspace(0,12,2001))>=2.2*np.log(np.logspace(0,12,2001))),'negative control: f^2 >= 2.2 log p is false and is rejected')
    claim(1,ok,'liminf N/Z >= nu > 1 when alpha^3 Z^2 -> infinity with alpha*lambda bounded (proved in proof.md, ingredients tested)')

# ---------------------------------------------------------------- bounds on I
def claim2():
    iv.dps=40; pi=iv.pi
    c=[Fr(1,3),Fr(-1,2),Fr(1,5)]; d=sum(c[i]*c[j]/(5+i+j) for i in range(3) for j in range(3)); ok=note(d==Fr(11,12600),'d = %s'%d)
    a=Fr(57,14); q=lambda x: iv.mpf(x.numerator)/iv.mpf(x.denominator)
    lo=q(a)/(8*pi**2)-q(5*d*a**4/3)/pi**3; ok&=note(lo.a>mp.mpf('0.0386'),'certified lower bound I >= %s'%mp.nstr(mp.mpf(lo.a),8))
    G,A,D,N=functionals(57/14*(1+r)**-2.); ok&=note(abs((A-D)/G-float(lo.a))<1e-6,'same trial function by quadrature %.7f'%((A-D)/G))
    third=iv.mpf(1)/3; S=iv.mpf(4)/3/(2*pi**2)**(2*third); R=iv.mpf(65)/2
    up=S**(iv.mpf(3)/2)*iv.sqrt(4*pi*R/3)/(3*pi**2)+1/(2*R); ok&=note(up.b<mp.mpf('0.0462'),'certified upper bound I <= %s'%mp.nstr(mp.mpf(up.b)+mp.mpf('1e-8'),8))
    best=max((lambda x:(x[1]-x[2])/x[0]*1.)(functionals(rand_u()*s)) for s in (1,2,3) for _ in range(60)); ok&=note(best<float(up.b),'largest quotient on 180 random functions %.5f'%best)
    # Sobolev constant: equality for (1+r^2)^(-1/2)
    y2=(1+r*r)**-.5; G6=4*np.pi*TR((r*(1+r*r)**-1.5)**2*r**3); n6=(4*np.pi*TR(y2**6*r**3))**(1/3); ok&=note(abs(n6/G6/(4/3/(2*np.pi**2)**(2/3))-1)<1e-4,'Sobolev constant')
    ok&=note(not lo.a>mp.mpf('0.0390'),'negative control: the claim I >= 0.0390 is not certified by this trial function')
    claim(2,ok,'0.0386 <= I <= 0.0462, I attained (attainment proved in proof.md)')

# ---------------------------------------------------------------- key inequality behind mass > 1
xg,wg=np.polynomial.legendre.leggauss(24); ph=np.arange(48)*2*np.pi/48; X,PH=np.meshgrid(xg,ph,indexing='ij'); WS=np.repeat(wg[:,None]/2/48,48,1)
SX=np.sqrt(1-X*X); n=np.array([SX*np.cos(PH),SX*np.sin(PH),X]); M=lambda g:float(np.sum(WS*g))
def harm(co):      # combination of harmonics of degree 0..2 with its tangential gradient squared, on the unit sphere
    a,b,S=co; val=a@n.reshape(3,-1); val=val.reshape(X.shape)+np.einsum('i...,ij,j...',n,S,n); gr=a[:,None,None]+2*np.einsum('ij,j...->i...',S,n); rad=np.einsum('i...,i...',gr,n)
    return val+b,gr-rad*n
def rnd(sc): S=rng.normal(size=(3,3))*sc; S=(S+S.T)/2; S-=np.eye(3)*np.trace(S)/3; return rng.normal(size=3)*sc,rng.normal()*sc,S
def keytest(const,trials=20000):       # -k s^2 mean(v phi) - T <= const (k beta h)^2 whenever mean(phi) >= 0; s=1
    worst=-9e9
    for i in range(trials):
        sc=10**rng.uniform(-3,.3); lv,gt=harm(rnd(sc)); v=np.exp(lv); T=M(np.sum(gt**2,0)); k=10**rng.uniform(-1,1); vb=M(v)
        if i%2: p=-(v-vb)*10**rng.uniform(-1,2)              # adversarial potential, zero mean
        else: p,_=harm(rnd(10**rng.uniform(-2,1)))
        pb=M(p); p=p-pb+(abs(pb) if i%4==0 else 0); ho=np.sqrt(M((p-M(p))**2)); b=v.max()
        if i%4==1:                                            # near the equality case
            dv=np.sqrt(M((v-vb)**2)); p=-(v-vb)/dv; k=2*np.sqrt(2*T)/b; ho=1.
        rhs=(k*b*ho)**2
        if rhs>0: worst=max(worst,(-k*M(v*p)-T)/rhs)
    return worst<=const+1e-9,worst
def claim3():
    k_ok,w=keytest(1/8); ok=note(k_ok,'key inequality of Step 2 on 20000 nonradial samples, worst ratio %.5f <= 0.125'%w)
    ok&=note(not keytest(1/9,4000)[0],'negative control: constant 1/9 instead of 1/8 fails')
    # identity s^2 mean(Laplace log v) = L''+L' and log-mean equation, on a nonradial v with known Laplacian
    A=np.array([.3,-.5,.4]); err=0
    vf=lambda P:1/np.sqrt(1+((P-A.reshape(3,1,1))**2).sum(0)); L=lambda s:M(np.log(vf(np.exp(s)*n)))
    for s in (-1.,0.,1.,2.):
        e=1e-3; L1=(L(s+e)-L(s-e))/2/e; L2=(L(s+e)-2*L(s)+L(s-e))/e/e; P=np.exp(s)*n; v=vf(P); g=-(P-A.reshape(3,1,1))*v**3; lap=-3*v**5
        err=max(err,abs(L2+L1-np.exp(2*s)*M(lap/v-(g**2).sum(0)/v**2)))
    ok&=note(err<1e-5,'spherical mean identity, error %.1e'%err)
    # multipole kernel, degree l>=1: s||U-mean|| <= (4 pi/3) int e^{-|sigma-tau|} ||g|| dtau, for off-centre Gaussian charges
    from scipy.special import erf
    bad=0
    for _ in range(20):
        a=rng.uniform(.3,2); z=rng.uniform(.2,2)
        rho=lambda s:(a/np.pi)**1.5*np.exp(-a*((np.exp(s)*n[2]-z)**2+(np.exp(s)*SX)**2)); ts=np.linspace(-6,3,361)
        gn=np.array([np.exp(3*t)*np.sqrt(M(rho(t)**2)) for t in ts])
        for s in (-1.,0.,.7,2.):
            dist=np.sqrt((np.exp(s)*n[2]-z)**2+(np.exp(s)*SX)**2); U=erf(np.sqrt(a)*dist)/dist; lhs=np.exp(s)*np.sqrt(M((U-M(U))**2)); bad+=lhs>4*np.pi/3*np.sum(np.exp(-abs(s-ts))*gn)*(ts[1]-ts[0])*1.001
    ok&=note(bad==0,'kernel bound of Step 3 on 80 cases')
    # Riccati step: Q'=Q-Q^2+eps from Q(0) < -J(0) blows down, from Q(0)=-J(0)+1e-2 may not
    blow=0
    for _ in range(50):
        am,ce,wi=rng.uniform(0,2),rng.uniform(0,4),rng.uniform(.2,1); ep=lambda t:am*np.exp(-((t-ce)/wi)**2); tt=np.linspace(0,40,40001); J=np.sum(np.exp(-tt)*ep(tt))*1e-3
        Q=-J-.02; t=0.
        while t<40 and Q>-1e3: hh=min(1e-2,.05/(1+abs(Q))); k1=Q-Q*Q+ep(t); Qm=Q+hh/2*k1; Q+=hh*(Qm-Qm*Qm+ep(t+hh/2)); t+=hh
        blow+=Q<=-1e3
    ok&=note(blow==50,'Riccati blow-down of Step 4 in %d of 50 random cases'%blow)
    # Proposition 8: pointwise weight inequality
    x=rng.normal(size=(200000,3))*10**rng.uniform(-2,2,(200000,1)); z=rng.normal(size=(200000,3))*10**rng.uniform(-2,2,(200000,1)); e=10**rng.uniform(-3,3,200000)
    nx,nz=np.linalg.norm(x,axis=1),np.linalg.norm(z,axis=1); zx,zz=1/(1+e*nx),1/(1+e*nz)
    ok&=note(np.all(nx*zx+nz*zz>=zx*zz*np.linalg.norm(x-z,axis=1)*(1-1e-12)),'weight inequality of Proposition 8, 200000 samples')
    claim(3,ok,'every maximizer has electron number strictly between 1 and 2 (proved without symmetry, ingredients tested)')

# ---------------------------------------------------------------- numerics: core problem and full atoms by collocation
def core():
    k0=1.265; Y=300.; xs=np.concatenate([np.linspace(-20,10,1500),10+290*np.linspace(0,1,1500)[1:]**2])
    def rhs(s,V,p): g,m,q,n_=V; e=np.exp(g); return np.array([m,m-m*m-p[0]*e*q,n_,n_+C3*e**3])
    def bc(a,b,p): z=p[0]*np.exp(b[0])*b[2]; return np.array([a[0]+20,a[1]-1,a[3]-(a[2]-1),b[3]+C3*np.exp(3*b[0]),b[1]-z-2*z*z])
    rr=np.exp(np.minimum(xs,200)); g=np.log(rr/(1+rr/3))-np.log1p(.5*np.maximum(xs,0)); q=1/(1+rr/3)-.45*rr/(3+rr)
    s=solve_bvp(rhs,bc,xs,np.array([g,np.gradient(g,xs),q,np.gradient(q,xs)]),p=[k0],tol=1e-7,max_nodes=100000)
    if s.status: return None
    yy=np.linspace(-20,Y,600001); h=yy[1]-yy[0]; g,m,q,_=s.sol(yy); e=np.exp(g); w=np.exp(-yy); T=lambda F:h*float(np.sum(F)-(F[0]+F[-1])/2)
    tail=C3*e[-1]**2/(2*s.p[0]*abs(q[-1])); A=T(C3*e**3*w); D=.5*T(C3*e**3*w*(1-q)); G=4*np.pi*T((m-1)**2*e*e*w)
    return s.p[0],(A-D)/G,A/D,T(C3*e**3)+tail,1-q[-1]+tail,1/(2*np.pi**2*s.p[0])
def atom(Z,bump=0.):     # bump: size of a smooth perturbation of the saved profile used as the starting point
    d=np.load(os.path.join(HERE,'runs','atom_Z%d.npz'%Z),allow_pickle=False); al,lam,ZZ,lR=d['par']; y0,g0,q0=d['y'],d['g'],d['q']; Lz=np.log(Z)/3
    assert ZZ==Z and abs(al*lam*1233-1)<1e-12
    def co(g,yy):
        lp=Lz+g-yy; big=lp>15; p=np.exp(np.minimum(lp,15)); w=1+p*p; sq=np.sqrt(w); As=np.where(big,lp+np.log(2),np.arcsinh(p))
        a=np.where(big,1,p/sq); b=np.where(big,1,p*p/w); i=np.where(big,0,1/w); F=a+2*b*As
        return F,(a*i+4*b*As*i+2*a*b)/(2*F),np.where(big,1-np.exp(-np.clip(lp,0,300)),p/(1+sq))
    def rhs(yy,V):
        g,m,q,n_=V; F,eta,tp=co(g,yy); e=np.exp(g); return np.array([m,m-m*m-eta*(m-1)**2-4*al*Z**(4/3)/(3*lam*F)*e*(q-Z**(-2/3)/al*e*tp),n_,n_+C3*e**3])
    def bc(A,B):
        F,eta,tp=co(B[:1],np.array([lR])); e=np.exp(B[0]); m=B[1]
        return np.array([A[1]-1,A[3]-(A[2]-1),B[3],m/2+m*m-m+eta[0]*(m-1)**2+4*al*Z**(4/3)/(3*lam*F[0])*e*(B[2]-Z**(-2/3)/al*e*tp[0])])
    z=y0-y0[0]-20; gs=g0+bump*np.exp(-(z/6)**2)*np.cos(z); qs=q0+bump*.3*np.exp(-((z-3)/4)**2)   # z = distance to the core in log r
    s=solve_bvp(rhs,bc,y0,np.array([gs,np.gradient(gs,y0),qs,np.gradient(qs,y0)]),tol=1e-5,max_nodes=60000)
    x=s.x; fm=lambda t:C3*np.exp(3*s.sol(t)[0]); N=float(np.sum(np.diff(x)/6*(fm(x[:-1])+4*fm((x[1:]+x[:-1])/2)+fm(x[1:]))))
    # log of q = Z^{1/3} W/Z^2 with W/Z^2 = int C3 w^3 (1+psi)/2 e^{-y} dy (used for Theorem D)
    yy=np.linspace(x[0],x[0]+60,60001); V=s.sol(yy); W=np.sum(C3*np.exp(3*V[0]-(yy-yy[0]))*(1+V[2])/2)*(yy[1]-yy[0]); lq=Lz+np.log(W)-yy[0]
    # energy / (alpha Z^2) times e^{y_left}: direct sum of the terms, and the dilation identity -E = kappa int (d f^2/d log p)|grad p|^2 + (1/8 pi^2) int (p tau'-4 tau)
    # (the last term is at most of order N, exponentially small against the first, and is dropped)
    g,m,q,_=V; h=yy[1]-yy[0]; wt=np.exp(-(yy-yy[0])); F,eta,_=co(g,yy); lp=Lz+g-yy; P=np.exp(np.minimum(lp,6)); small=lp<-3
    t4=np.where(lp>6,2-8/3*np.exp(-np.clip(lp,0,300)),np.where(small,.8*P,tau(P)/P**4)); kap=3*lam/(8*np.pi**2)*4*np.pi*Z**(-4/3)/al; e=np.exp(g)
    grad=kap*e*e*(m-1)**2*wt; Edir=h*np.sum(F*grad+Z**(-2/3)/(2*np.pi*al)*e**4*t4*wt-C3*e**3*(1+q)/2*wt); Evir=-h*np.sum(2*eta*F*grad); lE=Lz+np.log(-Evir)-yy[0]
    Lam=8*np.pi**2*.0400384*al*Z**(4/3)/(3*lam); return s.status==0,N-1,-s.sol(lR)[2],-q0[-1],lq/Lam,al**3*Z**2,lE/Lam,Edir/Evir,Lam
def claims456():
    c=core(); ok5=c is not None
    if ok5:
        k,I,ad,N,Nf,Ik=c
        ok5&=note(abs(I-Ik)<2e-6 and abs(I-.040038)<3e-6,'quotient %.7f, from the multiplier %.7f'%(I,Ik)); ok5&=note(abs(ad-4)<1e-4,'virial A/D = %.6f'%ad); ok5&=note(abs(N-1.4523)<3e-4 and abs(N-Nf)<1e-4,'electron number %.6f (quadrature), %.6f (flux)'%(N,Nf))
    ref={500:1.28e-2/500,1600:1.22e-2/1600,2000:1.19e-2/2000,3000:.02136,5000:.10076,10000:.20727,20000:.28893,50000:.35985}; ok6=True; out=[]
    for Z,v in ref.items():
        s,a,b,sv,l,t,lE,rE,Lam=atom(Z); good=s and abs(a-b)<2e-5*max(1,a) and abs(b-v)<max(2e-4*v,3e-7) and abs(sv-b)<max(4e-4*b,1e-6); out.append((Z,b,l,lE,rE,Lam)); ok6&=note(good,'Z=%6d alpha^3Z^2=%8.3g excess=%11.4f excess/Z=%.6f saved %.6f'%(Z,t,Z*b,b,sv))
    for Z in (3000,10000):
        s,a,b,*_=atom(Z,.2); b0=[o[1] for o in out if o[0]==Z][0]; ok6&=note(s and abs(b-b0)<2e-4*b0,'Z=%6d started from a profile perturbed by 20 percent in the core: excess/Z=%.6f'%(Z,b))
    big=[o for o in out if o[0]>=3000]
    for o in out: print('        Z=%6d log(q)/Lambda=%.4f  log(-E/(alpha Z^{5/3}))/Lambda=%.4f  E(direct)/E(dilation identity)=%.4f'%(o[0],o[2],o[3],o[4]))
    ok4=note(all(abs(o[4]-1)<2e-3 for o in out if o[0]<=20000),'energy by direct summation agrees with the dilation identity to 0.2 percent for Z <= 20000, so E<0 (at Z=50000 cancellation spoils the direct sum)')
    ok4&=note(all(x[3]<y[3] for x,y in zip(big,big[1:])) and .44<big[-1][3]<.5,'log(-E/(alpha Z^{5/3}))/Lambda increases toward 1/2 for Z=3000..50000 (weak illustration: uncertified critical points)')
    claim(4,ok4,'log(-E_Z) = (4 pi^2 alpha I/(3 lambda)+o(1)) Z^{4/3} (theorem, proved in proof.md, the numbers here only illustrate it)')
    claim(5,ok5,'radial solution of the core problem: I about 0.040038, about 1.4523 electrons per unit nuclear charge (numerical)')
    ok6&=note(all(x[1]<y[1] for x,y in zip(big,big[1:])),'excess/Z increases for Z >= 3000'); ok6&=note(max(Z*b for Z,b,*_ in out if Z<=2000)<.219,'for Z <= 2000 the excess is below 0.219')
    ok6&=note(not abs(out[-1][1]-.30)<2e-4*.3,'negative control: a wrong reference value 0.30 at Z=50000 is rejected')
    claim(6,ok6,'radial critical points at alpha=1/137, lambda=1/9: excess about 0.012 at Z=2000, 64 at 3000, 2073 at 10000, 17992 at 50000 (numerical, saved profiles confirmed by a second discretization)')
if __name__=='__main__':
    np.seterr(all='ignore'); claim1(); claim2(); claim3(); claims456(); print('ALL CLAIMS PASS' if allok else 'SOME CLAIM FAILED'); sys.exit(0 if allok else 1)
