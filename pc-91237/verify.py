#!/usr/bin/env python3
"""Checks for "The number of wide unused annuli is bounded uniformly in the pupil size".
Run: python3 -I verify.py   (numpy, scipy, sympy). Exit code 0 only if every line passes.
The theorems rest on proof.md. This program checks exact algebra used there (claims 1, 5)
and tests the analytic estimates numerically (claims 2, 3, 4, 6). Each line says which.
The numerical tests are not part of the proof and cannot confirm the theorems."""
import sys,time
from fractions import Fraction as F
import numpy as np
from scipy.special import j0,jv,gamma
from scipy.linalg import cho_factor,cho_solve
import sympy as sp
T0=time.time(); OK=True
def line(n,ok,msg):
    global OK; OK&=bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'} | {msg}",flush=True)
c0=2**(-1/3)/gamma(7/6)**2

# ---------- claim 1: every exponent condition of the proof, in exact arithmetic ----------
def ledger(g):
    b=g/2; s=F(1,6)
    c={"Hessian of u^g is <= 0 (0<g<1)":0<g<1,
     "kernel sum exponent 11/3-1/5 >= 7/3":F(11,3)-F(1,5)>=F(7,3),
     "profile error exponent 11/3-1/5+1/6 > 3":F(11,3)-F(1,5)+s>3,
     "mass sum in Lemma 5: 1/6-3 < -1":s-3<-1,
     "potential at the rim: 1/6-4/3 < -1":s-F(4,3)<-1,
     "error term with e: g-3+1/6 < -1":g-3+s<-1,
     "smoothing of chi w: g+1/6-2 <= 1/6":g+s-2<=s,
     "errors, high k: -11/3+(g+4/3)+1 = g-4/3 < 0":-F(11,3)+(g+F(4,3))+1==g-F(4,3)<0,
     "errors, low k: -7/3+(g+4/3) = g-1 < 0":-F(7,3)+(g+F(4,3))==g-1<0,
     "commutator remainder: g-3+4/3 < 0":g-3+F(4,3)<0,
     "crossing l=L^b with b <= 1/2":b<=F(1,2),
     "low frequency: 1/2-5b/6 < 1/6":F(1,2)-5*b/6<s,
     "waves: (1-g)/2 < 1/6":(1-g)/2<s}
    return [k for k,v in c.items() if not v],len(c)
# ---------- grid minimizers ----------
gx,gw=np.polynomial.legendre.leggauss(8)
def gram(L,h):
    r=np.linspace(0,L,int(round(L/h))+1); qm=0.95*np.pi/h; m=int(np.ceil(qm*(2*L+2*qm)/7)); d=qm/m
    q=(np.arange(m)[:,None]*d+d*(gx+1)/2).ravel(); W=np.tile(gw*d/2,m); s=q**(-8/3)*np.sin(q*q)**2*W/(2*np.pi)
    G=np.zeros((len(r),)*2)
    for i in range(0,len(q),2000):
        B=j0(np.outer(q[i:i+2000],r))*np.sqrt(s[i:i+2000])[:,None]; G+=B.T@B
    return r,G
def minimize(G,a):
    """x>=0, G(xa)>=1, equality where x>0. Block pivoting, then a monotone active set method."""
    D=G*np.outer(a,a); n=len(a); D[np.diag_indices(n)]*=1+1e-13
    sol=lambda S: cho_solve(cho_factor(D[np.ix_(S,S)]),a[S])
    S=np.ones(n,bool); best=(n+1,S)
    for _ in range(40):
        x=np.zeros(n); x[S]=sol(S); y=D@x-a; b=(S&(x<0))|(~S&(y<-1e-8*a))
        if b.sum()<best[0]: best=(b.sum(),S.copy())
        if not b.any(): return x
        S=S^b
    S=best[1]; x=np.zeros(n); x[S]=np.maximum(sol(S),0); S=x>0
    for _ in range(5000):
        while True:
            z=np.zeros(n); z[S]=sol(S); neg=S&(z<=0)
            if not neg.any(): x=z; break
            al=(x[neg]/(x[neg]-z[neg])).min(); x=x+al*(z-x); S&=~(neg&(x<=1e-12*x.max())); x[~S]=0
        y=(D@x-a)/a; y[S]=0; yy=np.r_[1,y,1]; add=(y<-1e-8)&(y<=yy[:-2])&(y<=yy[2:])
        if not add.any(): return x
        S|=add
    raise RuntimeError("no convergence")
g=0.9
rr,rw=np.polynomial.legendre.leggauss(4000); rr=150*(rr+1); rw=150*rw
ph=(jv(4,rr/2)/(rr/2)**4)**2*rr*rw; ph/=ph.sum()           # Phi=|inverse transform of (1-4|x|^2)^3_+|^2
qq=np.linspace(0,1.02,400); PhiT=np.array([(ph*(1-j0(q*rr))).sum() for q in qq])   # 1-Phi^
PhiR=np.r_[PhiT[1]/qq[1]**2,PhiT[1:]/qq[1:]**2]     # (1-Phi^)/q^2, constant near 0
def one_minus_Phi(q): return np.where(q>=1,1.0,np.interp(q,qq,PhiR)*q*q)
def cut(t):
    t=np.clip(t-1,0,1); f=lambda s:np.where(s>0,np.exp(-1/np.maximum(s,1e-9)),0); return f(1-t)/(f(t)+f(1-t))
def study(L,h,kind="min"):
    r,G=gram(L,h); a=2*np.pi*h*r; a[0]=2*np.pi*h*h/8; a[-1]=np.pi*L*h; lam=L**(-1/6); D=1+L-r
    ed=np.r_[0,(r[1:]+r[:-1])/2,L]; wm=np.diff(-c0*lam*2*np.pi*(3/7)*np.maximum(L*L-ed**2,0)**(7/6)); w=wm/a
    if kind=="min": nu=minimize(G,a)*a*lam
    elif kind=="flat": nu=a*wm.sum()/a.sum()                       # control: uniform weight of the same mass
    else: nu=wm*(1+np.cos(np.sqrt(np.pi)*r))                       # control: a full wave with wave number k_1
    U=G@nu-lam; kkt=max(-U.min(),np.abs(U[nu>0]).max())/lam; eta=nu-wm; o={"kkt":kkt}
    o["energy"]=(eta@G@eta+wm@np.maximum(U,0))/L
    r1=np.maximum(r,1); o["mass"]=max(np.abs(eta)[np.abs(r-R)<=1+1e-9].sum()/(max(R,1)*(1+L-R)**(1/6)) for R in r)
    dq=0.25/L; q=np.arange(0.5,int(8/dq))*dq; J=j0(np.outer(q,r)); eh=J@eta; inv=lambda m:J.T@(m*eh*q)*dq/(2*np.pi)
    s=q**(-11/6)*np.sin(q*q)*np.sqrt(one_minus_Phi(q)); u=1+(L*L-r*r)/L; tot=0
    for k in range(-int(np.log2(L))-1,3):
        t=np.log2(q)-k; rho=np.where(np.abs(t)<1,np.cos(np.pi/2*np.clip(t,-1,1)),0)
        tot+=(u**g*(1-cut(u/2.0**abs(k)))*inv(s*rho)**2*a).sum()/L
    o["weighted"]=tot; zo=zi=0
    for n in range(1,9):
        kn=np.sqrt(n*np.pi); wd=min(0.4,(np.sqrt((n+1)*np.pi)-kn)*0.6); t=np.clip((q-kn)/wd,-1,1); z=np.abs(inv(np.cos(np.pi/2*t)**2))
        O=r>=L/2; I=(r>=1)&~O; zo=max(zo,(z[O]/D[O]**.05).max()); zi=max(zi,(z[I]/(L**(1/6)*r[I]**-.5+L**.05)).max())
    o["outer"],o["inner"]=zo,zi
    bump=lambda c:np.where(np.abs(r-c)<1,np.cos(np.pi/2*np.clip(r-c,-1,1))**2,0)
    o["bump"]=max(abs(bump(c)@eta)/(c*(1+D[np.argmin(abs(r-c))]**.05+L**(1/6)*c**-.5)) for c in np.arange(2,L-2,0.5))
    ann=lambda m,c:m[np.abs(r-c)<=1+1e-9].sum(); mid=[ann(nu,c)/ann(wm,c) for c in np.arange(L/4,3*L/4,.1)]; o["lo"],o["hi"]=min(mid),max(mid)
    xs=r[nu>0]; o["gaps"]=int((np.diff(xs)>=0.5-1e-9).sum()); return o
# third order remainder of the symbol, dyadic pieces of s=q^{-11/6} sin q^2, k=0..7
def bumpf(q,k): t=np.log2(np.maximum(q,1e-9))-k; t=np.clip(t,-.999999,.999999); return np.exp(1-1/(1-t*t))
def tt(X,k): q=np.hypot(X[:,0],X[:,1]); return q**(-11/6)*np.sin(q*q)*bumpf(q,k)
def grad(X,k):
    e=1e-5*2.0**-k; return np.stack([(tt(X+e*v,k)-tt(X-e*v,k))/(2*e) for v in np.eye(2)],1)
# ---------- claim 6: profile error ----------
X16,W16=np.polynomial.legendre.leggauss(16)
def err(L,ds,al=1/6,Q=14.0):
    n=int(Q*(2*L+2*Q)/8)+1; b=np.r_[np.linspace(0,1,400)**6*.2,np.linspace(.2,Q,n)[1:]]; m=(b[1:]+b[:-1])/2; hh=(b[1:]-b[:-1])/2
    q=(m[:,None]+hh[:,None]*X16).ravel(); W=(hh[:,None]*W16).ravel()
    wh=2*np.pi*c0*L**(-al)*L**(2+2*al)*2**al*gamma(1+al)*jv(1+al,q*L)/(q*L)**(1+al)     # transform of c0 L^{-al}(L^2-r^2)^al
    f=W*q**(-8/3)*np.sin(q*q)**2*wh/(2*np.pi); return np.array([(f*j0(q*(L-d))).sum() for d in ds])-L**(-1/6)
def main():
    bad,n=ledger(F(9,10)); ctl=[ledger(F(x))[0] for x in (F(4,5),F(1),F(2,3))]
    vals=F(1,2)-5*F(9,20)/6==F(1,8) and (1-F(9,10))/2==F(1,20) and F(1,8)-F(1,6)==-F(1,24) and F(1,20)-F(1,6)==-F(7,60)
    line(1,not bad and all(ctl) and vals,f"exact: all {n} exponent conditions behind Theorem A hold at g=9/10. Controls g=4/5, 1, 2/3 fail {[len(x) for x in ctl]} conditions. The theorem itself is proved in proof.md")

    # ---------- claims 2, 3, 4: grid minimizers ----------
    Ls=[(7.5,.05),(20,.1),(40,.1),(41,.1),(40,.05),(80,.1),(81,.1),(120,.1),(160,.1)]   # the thresholds were set after a first run on these
    held=[(l,l/round(10*l)) for l in (27.3,55.5,66.7,101.3,133.1,187.7)]                   # chosen after the thresholds were fixed
    R=[]
    for L,h in Ls+held:
        o=study(L,h); R.append(o)
        print(f"  grid minimizer L={L:g} h={h:.3g}{' (held out)' if (L,h) in held else ''}: "+" ".join(f"{k}={v:.3g}" for k,v in o.items()),flush=True)
    mx=lambda k:max(o[k] for o in R); kk=mx("kkt")<1e-6; hx=lambda k:max(o[k] for o in R[len(Ls):])
    cf={L:study(L,.1,"flat") for L in (20,160)}; cw=study(160,.1,"wave")
    print("  controls: "+" ".join(f"flat L={L} weighted={o['weighted']:.3g} kkt={o['kkt']:.3g}" for L,o in cf.items())+f" | wave L=160 outer={cw['outer']:.3g} bump={cw['bump']:.3g}")
    print("  note: gaps = grid count of gaps of width >= 1/2. It still grows up to L=160, and lo/hi (least and largest mass of a width 2 annulus over that of w, L/4<=R<=3L/4) are far from 1. These runs do not reach the asymptotic regime and do not confirm Theorems A and B.")
    big=[o for (L,h),o in zip(Ls+held,R) if L>=20]; gr=lambda k:max(o[k] for o in big)/min(o[k] for o in big); cg=cf[160]["weighted"]/cf[20]["weighted"]
    line(2,kk and mx("bump")<10 and min(cw["kkt"],cf[160]["kkt"])>1e-2,f"numerical test, not a proof (a weak one): pairings of nu-w with bumps of width 2, over R times the wave bound, stay <= 10 (max {mx('bump'):.2f}) for 7.5<=L<=187.7 (held-out L: max {hx('bump'):.2f}). Control: two trial weights violate the optimality condition. Theorem B is proved in proof.md")
    line(3,kk and mx("weighted")<12 and gr("weighted")<1.5 and gr("energy")<1.1 and cg>5,f"numerical test, not a proof: weighted energy/L <= 12 (max {mx('weighted'):.2f}, held-out L: max {hx('weighted'):.2f}), and for L>=20 it varies by a factor {gr('weighted'):.2f} only, (energy+pressure)/L by {gr('energy'):.3f}. Control: for the uniform weight it grows by a factor {cg:.1f}. Proposition 9 is proved in proof.md")
    line(4,kk and mx("outer")<1.2 and mx("inner")<2 and cw["outer"]>1.2,f"numerical test, not a proof: waves n=1..8 over their bounds <= 1.2 outside (max {mx('outer'):.2f}) and <= 2 inside (max {mx('inner'):.2f}), held-out L: {hx('outer'):.2f} and {hx('inner'):.2f}. Control: full wave gives {cw['outer']:.2f}. Lemma 12 is proved in proof.md")
    # ---------- claim 5: double commutator ----------
    rng=np.random.default_rng(1); ok=True
    for _ in range(20):                                               # exact integer matrices
        m=6; A=rng.integers(-9,10,(m,m)).astype(object); S=A+A.T; X=np.diag(rng.integers(-9,10,m).astype(object))
        ok&=bool(np.all(X@S@S+S@S@X-2*(S@X@S)-((X@S-S@X)@S-S@(X@S-S@X))==0))
        ok&=not np.all(X@S@S+S@S@X-2*(S@X@S)==0)                       # control: commutator is not zero
    x,y,l,G=sp.symbols('x y L g',positive=True); U=1+(l*l-x*x-y*y)/l; H=sp.hessian(U**G,(x,y)); a,b=sp.symbols('a b',real=True)
    quad=(sp.Matrix([[a,b]])*H*sp.Matrix([a,b]))[0]; form=-G*U**(G-1)*(2/l)*(a*a+b*b)-G*(1-G)*U**(G-2)*(4/l**2)*(a*x+b*y)**2
    pts=[{x:sp.Rational(i,7),y:sp.Rational(j,5),l:3,G:2,a:i-2,b:j+1} for i in range(4) for j in range(4)]
    ok&=sp.simplify(sp.expand((quad-form)/U**(G-2)))==0 and all(sp.expand((quad-form).subs(p))==0 for p in pts)
    f=sp.symbols('f0:7'); T=sp.symbols('T'); ft=sum(f[j]*T**j/sp.factorial(j) for j in range(7))   # t(xi+T theta), Taylor coefficients
    dif=sp.expand((ft-f[0])**2-T**2*sp.diff(ft,T)*f[1]); ok&=[sp.expand(dif.coeff(T,j)) for j in range(4)]==[0]*4 and sp.expand(dif.coeff(T,4)-(f[2]**2/4-f[1]*f[3]/6))==0
    sup=[]; sup2=[]
    for k in range(8):
        n=200000; q=2.0**(k+rng.uniform(-1,1,n)); an=rng.uniform(0,2*np.pi,n); X=np.c_[q*np.cos(an),q*np.sin(an)]
        th=2.0**-k*10**rng.uniform(-2,1,n); an=rng.uniform(0,2*np.pi,n); Th=np.c_[th*np.cos(an),th*np.sin(an)]
        d=tt(X+Th,k)-tt(X,k); re=d*d-(Th*grad(X+Th,k)).sum(1)*(Th*grad(X,k)).sum(1); A=2.0**(-11*k/6)
        sup.append(np.max(np.abs(re)/(A*A*(2.0**k*th)**3))); sup2.append(np.max(np.abs(d*d)/(A*A*(2.0**k*th)**3)))
    print("  symbol remainder/(A^2 l^3 |theta|^3) for k=0..7: "+" ".join(f"{v:.1f}" for v in sup)+" | without the subtraction: "+" ".join(f"{v:.0f}" for v in sup2))
    line(5,ok and max(sup)<200 and min(sup2)>200,"exact: double commutator identity on integer matrices, the Hessian formula (6.1), and the vanishing of the symbol remainder to fourth order. Numerical test: third order bound of the symbol remainder, uniform in k. Control: the bound fails without the subtraction. Lemma 8 is proved in proof.md")

    ds=np.r_[np.arange(0,10,.25),np.arange(10,40,1.)]; E=[np.max(np.abs(err(L,ds))*(1+ds)**3) for L in (50,100,200,400)]; Ec=np.max(np.abs(err(200,ds,1/3))*(1+ds)**3)
    line(6,max(E)<4 and Ec>100,f"numerical test, not a proof: |K*w-lambda|(1+d)^3 <= 4 for 0<=d<40, L=50..400 (max {max(E):.2f}). Control: exponent 1/3 in place of 1/6 gives {Ec:.3g}. Lemma 4 is proved in proof.md")
    print(f"all passed: {OK}"); print(f"time {time.time()-T0:.0f} s",file=sys.stderr); sys.exit(0 if OK else 1)

if __name__=="__main__": main()
