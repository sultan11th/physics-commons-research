#!/usr/bin/env python3
"""Checks of the six claims. Only claim 1 is proved without hypotheses. Run: python3 -I verify.py (one core, about half a minute). Exit 0 only if all pass.
Units: every coefficient is a multiple of L/(144 pi^3) per spin, L = int |grad k|^2, k = (6 pi^2 n)^(1/3).
In these units the conjectured 10/81 term is -5 and Sham's 7/81 term is -7/2."""
import os
os.environ.setdefault("OMP_NUM_THREADS","1")
import sys, math, warnings, json, glob
import numpy as np, sympy as sp, mpmath as mp
from numpy.polynomial.legendre import leggauss, legvander
from scipy.linalg import eigh
warnings.filterwarnings("ignore")
U=1/(144*np.pi**3)

def solve(vf,mu,R,n):
    h=R/n; r=h*np.arange(1,n); i=np.arange(1,n)
    d=i[:,None]-i[None,:]; s=i[:,None]+i[None,:]
    with np.errstate(divide='ignore'):
        T=(np.pi/R)**2/4*(-1.)**d*(1/np.sin(np.pi*d/(2*n))**2-1/np.sin(np.pi*s/(2*n))**2)
    T[np.diag_indices(n-1)]=(np.pi/R)**2/4*((2*n*n+1)/3-1/np.sin(np.pi*i/n)**2)
    g=[];N=0;l=0;top=-1e9;low=1e9
    while True:
        e,u=eigh(T+np.diag(vf(r)+l*(l+1)/(2*r*r)))
        k=int((e<mu).sum()); low=min(low,e[k])
        if k==0: break
        top=max(top,e[k-1]); u=u[:,:k]/np.sqrt(h); g.append(u@u.T); N+=k*(2*l+1); l+=1
    return r,h,np.array(g),N,top,low
def exch(r,h,g):
    lm=len(g)-1; x,w=leggauss(2*lm+2); P=legvander(x,2*lm); L=np.arange(2*lm+1)
    c=(2*np.arange(lm+1)+1)/(4*np.pi)
    A=P[:,:lm+1]*c           # nodes x l
    B=(P*w[:,None]).T        # L x nodes : f_L=int P_L F^2 dx
    tot=0.;n=len(r)
    for i in range(n):
        F=(A@g[:,i,:i+1])**2            # r'<=r
        f=B@F                            # L x r'
        q=(r[:i+1]/r[i])
        K=(f*np.exp(np.outer(L,np.log(q)))).sum(0)/r[i]
        tot+=2*K[:-1].sum()+K[-1]
    n0=(g[:,np.arange(n),np.arange(n)]*c[:,None]).sum(0)   # r^2 * density
    tot*=8*np.pi**2*h*h
    # kink correction: trapezoid error h^2/12 * jump of slope in r' ; jump of kernel slope = -(2L+1)/r^2, sum_L (2L+1) f_L = 2 F(1)^2
    tot+= -8*np.pi**2*h*h/12*h*(2*n0**2/r**2).sum()
    return -tot/2, n0/r**2

def bump(r,A):
    s=(r-1.25)/0.7; o=np.zeros_like(r); m=abs(s)<1; o[m]=A*np.exp(1-1/(1-s[m]**2)); return o
def kin(R,n):
    i=np.arange(1,n); d=i[:,None]-i[None,:]; s=i[:,None]+i[None,:]
    with np.errstate(divide='ignore'):
        T=(np.pi/R)**2/4*(-1.)**d*(1/np.sin(np.pi*d/(2*n))**2-1/np.sin(np.pi*s/(2*n))**2)
    T[np.diag_indices(n-1)]=(np.pi/R)**2/4*((2*n*n+1)/3-1/np.sin(np.pi*i/n)**2)
    return T

REF=(2,3)
def go(c0,A,R,dens):
    n=int(R*max(dens*c0/np.pi,12)); h=R/n; r=h*np.arange(1,n); T=kin(R,n)
    w=np.exp(-r*r-bump(r,A)); w/=(4*np.pi*r*r*w).sum()*h
    v=-.5*c0**2*np.exp(-2*(r*r+bump(r,A))/3); mu=0.
    nl=[]; l=0
    while True:
        e=eigh(T+np.diag(v+l*(l+1)/(2*r*r)),eigvals_only=True); k=int((e<mu).sum())
        if k==0: break
        nl.append(k); l+=1
    N=sum((2*l+1)*k for l,k in enumerate(nl))
    k0=(6*np.pi**2*N*w)**(1/3)
    v=-.5*k0**2; far=N*w*r**0<.3; 
    ph=0.5*r*r; j=np.argmax(far); v=np.where(far,v[j]+ph-ph[j],v)
    tgt=4*np.pi*r*r*N*w
    last=None
    for it in range(60):
        q=np.zeros(n-1); chi=np.zeros((n-1,n-1)); H=-1e9;Lu=1e9; g=[]
        for l in range(len(nl)+1):
            e,u=eigh(T+np.diag(v+l*(l+1)/(2*r*r))); u=u/np.sqrt(h); k=nl[l] if l<len(nl) else 0
            Lu=min(Lu,e[k])
            if k==0: continue
            H=max(H,e[k-1]); o=u[:,:k]; q+=(2*l+1)*(o*o).sum(1); g.append(o)
            for a in range(k):
                M=u[:,a:a+1]*u[:,k:]; chi+=-2*(2*l+1)*(M/(e[k:]-e[a]))@M.T
        err=(q-tgt)
        res=abs(err).sum()*h; 
        if it and res<1e-9*N: break
        # Newton step in relative density, Tikhonov regularised
        s=1/np.sqrt(tgt+1e-9); B=s[:,None]*chi*h*s[None,:]   # unknown y = dv/s
        lam=1e-9*np.linalg.norm(B,2)
        W,X=np.linalg.eigh(-B); y=X@((W/(W*W+lam**2))*(X.T@(s*err)))
        dv=s*y; m=abs(dv).max(where=tgt>1e-6,initial=0); cap=0.1*c0*c0/ (1+0*it)
        dv=np.clip(dv,-cap,cap); v=v+dv
    if Lu<=H: return None
    if 0: print('A %.4f N %d gap %.4f skipped, occupation is not the ground state'%(A,N,Lu-H),flush=True)
    Es=[]
    for f in REF:                       # sine interpolation of the orbitals to an f times finer grid
        nf=f*n; hf=R/nf; rf=hf*np.arange(1,nf)
        S=2/n*np.sin(np.pi*np.outer(np.arange(1,nf),np.arange(1,n))/nf)@np.sin(np.pi*np.outer(np.arange(1,n),np.arange(1,n))/n)
        Es.append(exch(rf,hf,np.array([(S@o)@(S@o).T for o in g]))[0])
    E=(Es[-1]*(REF[-1]/REF[-2])**4-Es[-2])/((REF[-1]/REF[-2])**4-1)   # h^4 extrapolation
    k=(6*np.pi**2*N*w)**(1/3); Wt=4*np.pi*r*r*h
    lda=-(Wt*k**4).sum()/(8*np.pi**3)
    dl=np.gradient(np.log(k),h,edge_order=2) if A else -2*r/3
    G=(Wt*(k*dl)**2).sum()
    if A:   # fine quadrature for the gradient integral
        rr=np.linspace(1e-6,R,200001); b=bump(rr,A); kk=np.interp(0,[0],[1])*np.exp(-(rr*rr+b)/3); kk*=k[n//4]/np.exp(-(r[n//4]**2+bump(r,A)[n//4])/3)
        G=np.trapezoid(4*np.pi*rr**2*np.gradient(kk,rr)**2,rr)
    if 0: print(' '.join('%d:%.5f'%z for z in zip(REF,Es)),'A %.4f N %d lmax %d n %d it %d resid/N %.1e gap %.4f Ex %.6f LDA %.6f coef %.4f  dE/N %.6f'%(A,N,len(nl)-1,n,it,res/N,Lu-H,E,lda,(E-lda)/(U*G),(E-lda)/N),flush=True)
    return N,E,lda,G,res/N,Lu-H,g

def well(c,R=9.,d=2.4):
    n=int(R*max(d*c/np.pi,8)); h=R/n; r=h*np.arange(1,n); T=kin(R,n); v=-.5*c*c*np.exp(-2*r*r/3)
    O=[];l=0;N=0
    while True:
        e,u=eigh(T+np.diag(v+l*(l+1)/(2*r*r)),subset_by_value=(-np.inf,0.))
        if len(e)==0: break
        O.append(u/np.sqrt(h)); N+=(2*l+1)*len(e); l+=1
    E=[]
    for f in (2,3):
        nf=f*n; hf=R/nf; rf=hf*np.arange(1,nf)
        S=2/n*np.sin(np.pi*np.outer(np.arange(1,nf),np.arange(1,n))/nf)@np.sin(np.pi*np.outer(np.arange(1,n),np.arange(1,n))/n)
        x,den=exch(rf,hf,np.array([(S@o)@(S@o).T for o in O])); E.append(x)
    E=E[1]-(E[0]-E[1])/(1.5**4-1)
    lda=-(4*np.pi*rf**2*hf*(6*np.pi**2*den)**(4/3)).sum()/(8*np.pi**3)
    L=np.pi**1.5*(1.5)**2.5*1.5*4/9*c*c      # int |grad k|^2, k=c exp(-r^2/3)
    return (E-lda)/(U*L)
    print(c,N,l-1,E,lda,(E-lda)/(U*L),flush=True)

def bmp(r):   # b and its first two r-derivatives, max b = 1
    y=(r-1.25)/.75; m=abs(y)<.999; q=np.where(m,1-y*y,1.); b=np.where(m,np.exp(1-1/q),0.)
    f1=-2*y/q**2; f2=-2/q**2-8*y*y/q**3
    return b,b*f1/.75,b*(f1*f1+f2)/.75**2
def gauss_T(nr,nc,ns,eta=.06,R=6.,x0=.02,d=0.):
    if d==0: x,w=leggauss(nr); r=R*(x+1)/2; w=w*R/2
    else:
        x,w=leggauss(nr//3); E=(0,.5,2,R); r=np.concatenate([(p+q+(q-p)*x)/2 for p,q in zip(E,E[1:])]); w=np.concatenate([(q-p)/2*w for p,q in zip(E,E[1:])])
    c,wc=leggauss(nc)
    r=np.repeat(r,nc); c=np.tile(c,nr); ww=np.repeat(w,nc)*np.tile(wc,nr); s=np.sqrt(1-c*c)
    b,b1,b2=bmp(r) if d else (0*r,0*r,0*r); k=np.exp(-(r*r+d*b)/3)
    P=2*r+d*b1; g=-P/3*k*k/r; gr=k*k*(2*P*P/9-(2+d*b2)/3)   # accel = g*x, gr = d(accel)/dr
    pa=k*c*g*r; a2=(g*r)**2; paa=k*k*(c*c*gr+(1-c*c)*g)
    A=pa/k**2; B=(a2/4+paa/3)/k**2; c2=(3*A*A/8-B/2)/k
    t0=x0/(k*(1+r)); px,py=k*c,k*s; ax=g*r; jx=gr*px; jy=g*py
    Y=np.array([px*t0+ax*t0**2/2+jx*t0**3/6,py*t0+jy*t0**3/6,px+ax*t0+jx*t0**2/2,py+jy*t0**2/2,0*r,0*r,t0])
    def f(Y):
        X=r+Y[0]; q=X*X+Y[1]**2; rr=np.sqrt(q); bb=bmp(rr) if d else (0.,0.); kk=np.exp(-(q+d*bb[0])/3); D=np.sqrt(Y[0]**2+Y[1]**2); t=Y[6]
        T=(t<1e5)/(1/t+kk*(1+np.sqrt(q))+kk/D); G=-(2+(d*bb[1]/rr if d else 0.))/3*kk*kk*T
        return np.array([T*Y[2],T*Y[3],G*X,G*Y[1],T*(1/(t*t*D)-1/(k*t**3)),T/D,T])
    for i in range(ns):
        k1=f(Y);k2=f(Y+eta/2*k1);k3=f(Y+eta/2*k2);k4=f(Y+eta*k3);Y=Y+eta/6*(k1+2*k2+2*k3+k4)
    I=Y[4]+Y[5]/Y[6]**2-1/(2*k*Y[6]**2)+A/(2*k*t0)+c2*np.log(t0*k*k)   # tail: mean of 1/D times 1/t_end
    q=(r+Y[0])**2+Y[1]**2; en=abs((Y[2]**2+Y[3]**2)/np.exp(-2*(q+(d*bmp(np.sqrt(q))[0] if d else 0))/3)-1)
    Q=(ww*4*np.pi*r*r*k*2*np.pi*I).sum(); L=(ww/2*4*np.pi*r**2*(P/3)**2*k*k).sum()
    return -9/np.pi*Q/L, np.median(en), -9/np.pi*(ww*4*np.pi*r*r*k*2*np.pi*Y[5]/Y[6]**2).sum()/L
def cert(path):
    """Check of a stored potential: one eigenvalue problem per l, no search."""
    d=json.load(open(path)); n,R,occ=d["n"],d["R"],d["occupation"]; v=np.array(d["v"]); h=R/n; r=h*np.arange(1,n); T=kin(R,n)
    H,Lu,q,g=-1e9,1e9,0*r,[]
    for l in range(len(occ)+1):
        e,u=eigh(T+np.diag(v+l*(l+1)/(2*r*r)),subset_by_index=(0,occ[l] if l<len(occ) else 0)); k=occ[l] if l<len(occ) else 0
        Lu=min(Lu,e[k])
        if k: H=max(H,e[k-1]); o=u[:,:k]/np.sqrt(h); q+=(2*l+1)*(o*o).sum(1); g.append(o)
    N=sum((2*l+1)*k for l,k in enumerate(occ)); w=np.exp(-r*r)/np.pi**1.5
    res=abs(q-4*np.pi*r*r*N*w).sum()*h/N; E=[]
    for f in (2,3):
        nf=f*n; hf=R/nf; rf=hf*np.arange(1,nf)
        S=2/n*np.sin(np.pi*np.outer(np.arange(1,nf),np.arange(1,n))/nf)@np.sin(np.pi*np.outer(np.arange(1,n),np.arange(1,n))/n)
        x_,den=exch(rf,hf,np.array([(S@o)@(S@o).T for o in g])); E.append(x_)
    E=E[1]-(E[0]-E[1])/(1.5**4-1); K2=(6*np.pi**2*N)**(2/3)/np.pi
    lda=-K2**2*(3*np.pi/4)**1.5/(8*np.pi**3); L=K2*np.pi**1.5*1.5**3.5*4/9     # closed forms for the Gaussian
    # density error between the grid points, and the first-order bound int (k/pi)|dn| on its effect on the LDA energy
    tn=N*np.exp(-rf*rf)/np.pi**1.5; dn=abs(den-tn)*4*np.pi*rf**2*hf; kk=(6*np.pi**2*tn)**(1/3)
    return N,(E-lda)/(U*L),res,Lu-H,dn.sum()/N,(kk/np.pi*dn).sum()/(U*L),((6*np.pi**2*den)**(4/3)*4*np.pi*rf**2*hf).sum()/(8*np.pi**3)/(U*L)+lda/(U*L)

ok=True
def claim(n,passed,text):
    global ok; ok&=bool(passed); print("CLAIM %d: %s  %s"%(n,"PASS" if passed else "FAIL",text),flush=True)
def control(rejected,text):
    global ok; ok&=bool(rejected); print("   control %s: %s"%("rejected as it must be" if rejected else "NOT REJECTED",text),flush=True)

# ---------- claim 2: local constant
def local():
    p,q,k,K=sp.symbols('p q k kappa',positive=True)
    F=lambda y: ((y*y+K*K)*sp.log(y*y+K*K)-y*y)/2
    H=lambda y: y*sp.log(y*y+K*K)-2*y+2*K*sp.atan(y/K)
    G=((F(p+k)-F(p))-p*(H(p+k)-H(p))-(F(k-p)-F(-p))-p*(H(k-p)-H(-p)))/(2*sp.pi*p)
    D=lambda f: sp.diff(f,p)/p
    J0=p*G/(2*sp.pi**2); J2=J0*p**2
    a,b,c=[f.subs(p,k) for f in (D(J0),D(D(J0)),D(D(J2)))]
    mp.mp.dps=40
    num=lambda f,kk,KK: mp.mpf(sp.N(f.subs({k:kk,K:KK}),40))
    F1=lambda kk,KK: num(a,kk,KK)/8-num(c,kk,KK)/72
    KK=sp.Rational(1,10**8); d=sp.Rational(1,10**6); u=144*mp.pi**3
    return float(-u*num(b,1,KK)/24), float(u*(F1(1+d,KK)-F1(1-d,KK))/(2*mp.mpf(10)**-6))
# ---------- claim 3: linear response, exact
def linresp():
    th,x,d=sp.symbols('theta x delta',positive=True); h=sp.Rational(1,2)
    R=1-sp.cos(th); S=th-sp.sin(th); q=lambda f: sp.integrate(sp.expand((th-x)*f),(x,0,th))
    da=-q(x*sp.cos(x)/2)/th**2; db=-q((sp.sin(x)-x*sp.cos(x))/2)/th**2
    nn=h-S/th+(R**2+S**2)/(2*th**2)
    al=-sp.sin(th)/(2*th)-th*da+3*nn/2-h*(h-S/th); be=-th*db-(R**2+S**2)/(4*th**2)
    def mell(f):
        f=sp.expand(sp.expand(f).subs(sp.cos(th)**2,1-sp.sin(th)**2)); tot=0
        for t in sp.Add.make_args(f):
            c,g=t.as_independent(th)
            for s_,w in ((sp.sin(th),sp.sin),(sp.cos(th),sp.cos)):
                if g.has(w): s=sp.degree(sp.simplify(g/s_)*th**9,th)-11+d; tot+=c*sp.gamma(s)*w(sp.pi*s/2)
        se=sp.series(tot,d,0,1).removeO(); return sp.simplify(se.coeff(d,0)),sp.simplify(se.coeff(d,-1))
    (A,a2),(B,b2)=mell(al),mell(be)
    return sp.simplify(-72*(A/3+a2/9+B+b2)-4), sp.simplify(a2/3+b2)
# ---------- claim 4: scale-invariant pieces
def core(m=12,eps=.005):
    x,w=leggauss(60)
    def pan(a,b,m):
        e=np.linspace(a,b,m+1); return np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*x for i in range(m)]),np.concatenate([(e[i+1]-e[i])/2*w for i in range(m)])
    s2=np.sqrt(2); y,wy=pan(0,s2,m); c=y*y-1; u,wu=pan(np.log(eps),np.log(1e4),6*m); T=np.exp(u)[None]; C=c[:,None]
    t=T+C*T**2/s2+T**3/6; f=(1+s2*C*T+T*T/2)/(t*t*(T/s2*np.sqrt(abs(4+2*s2*C*T+T*T/2))))*T
    t0=eps+c*eps**2/s2+eps**3/6
    I=(f*wu).sum(1)-1/(2*s2*t0**2)-c/4/t0
    return -9/np.pi*s2*2*np.pi*(I*2*y*wy).sum()/.5

# claim 1 is proved in proof.md. The program tests the constructions used there on the case N=13.
r1=go(5.,0.,6.8,3.); N,E,lda,G,res,gap,O=r1; n=len(O[0])+1; h=6.8/n; T=kin(6.8,n)
gx=np.linspace(-9,9,20001); m1=np.exp(-gx**2)/np.pi**.5; cdf=np.concatenate([[0],np.cumsum((m1[1:]+m1[:-1])/2)*(gx[1]-gx[0])])
F=np.exp(2j*np.pi*np.outer(np.arange(1,N+1),cdf))*np.sqrt(m1); orth=abs(F@F.conj().T*(gx[1]-gx[0])-np.eye(N)).max()     # Lemma 1
r=h*np.arange(1,n); kin2=2*sum((2*l+1)*np.trace(o.T@(T+np.diag(l*(l+1)/(2*r*r)))@o)*h for l,o in enumerate(O)); hardy=2*np.sqrt(N*kin2)   # Lemma 2
idem=max(abs(o.T@o*h-np.eye(o.shape[1])).max() for o in O)
hb=lambda j,p,q: .1/math.factorial(p+q)*1.5**(p+q)*(p/(p+q))**p*(q/(p+q))**q                                     # Lemma 4
ub=(hb(0,3,3),hb(1,2,3),hb(2,2,2))
claim(1,gap>0 and orth<1e-6 and idem<1e-9 and 0<-2*E<hardy and ub[0]<2.5e-5 and ub[1]<2.2e-4 and ub[2]<1.4e-3,
 "proved in proof.md, tests on N=%d only: orbital construction orthonormal to %.0e, exchange integral %.2f below the bound %.2f, gap %.3f. Class bound |u| <= %.2e"%(N,orth,-2*E,hardy,gap,ub[0]))

g2,lap=local(); quantum=g2+lap; classical=sp.Rational(-7,2); a=quantum-float(classical)
claim(2,abs(g2-4.5)<1e-6 and abs(lap+5)<1e-6 and abs(a-3)<1e-6,"short-range constant %.7f %+.7f = %.7f, classical short-range part -7/2, local constant a = %.7f, Yukawa coefficient %.6f/81"%(g2,lap,quantum,a,-2*(quantum-3)))

T,logc=linresp()
claim(3,T==-5 and logc==0,"linear response of the trajectory term is exactly %s, that is %s/81 (log coefficient %s)"%(T,-2*T,logc))

z=sp.symbols('z',positive=True)
J=sp.Rational(-1,8)+sp.integrate(2/z**4,(z,2,sp.oo))      # fp of the angular average for a linear potential
edge=sp.Rational(-9)*4*J                                   # = 3/2
c0=core(); cq=sp.Rational(-21,2)
bohr=lambda core_,edge_,ref: -2*(core_*4+edge_*sp.Rational(4,3)+ref)*sp.pi/(144*sp.pi**3)/3
Bbeyond=sp.simplify(bohr(cq,edge,-32)); Blda=sp.simplify(bohr(3,3,0)); Btot=sp.simplify(Bbeyond+Blda)
trap=lambda a_: -3-6+edge+a_
claim(4,abs(c0+10.5)<1e-3 and edge==sp.Rational(3,2) and Bbeyond==1/(3*sp.pi**2) and Blda==-2/(27*sp.pi**2) and Btot==7/(27*sp.pi**2) and trap(3)==sp.Rational(-9,2),
 "core %.5f, edge %s, Bohr atom B = %s, LDA %s, total %s, trap log %s"%(c0,edge,Bbeyond,Blda,Btot,trap(3)))
inner=sp.simplify(-2*3*4*sp.pi/(144*sp.pi**3)/3); core_only=cq/-5
ok&=bool(inner==-1/(18*sp.pi**2) and core_only==sp.Rational(21,10)); print("   claim 4 note: inner-region LDA term %s. Unresolved: the core alone gives %s times the gradient term for neutral atoms, the published conjecture is 27/10"%(inner,core_only),flush=True)
gea=sp.simplify(bohr(-5,-5,0)); control(gea!=1/(3*sp.pi**2) and sp.simplify(Bbeyond/gea)==sp.Rational(27,10),"10/81 alone gives %s for the Bohr atom, short by the factor 27/10"%gea)
control(trap(-3)!=sp.Rational(-9,2),"local constant a=-3 gives trap log %s instead of -9/2"%trap(-3))

v=[gauss_T(48,64,9000,eta=.08)[0],gauss_T(60,72,9000,eta=.06)[0]]
L0=(6*np.pi**2)**(2/3)/np.pi*np.pi**1.5*1.5**3.5*4/9
du=[gauss_T(48,48,6000,eta=.08,d=q)[0] for q in (.02,1e-9,-.02)]; shift=max(abs(du[0]-du[1]),abs(du[2]-du[1]))/.02*2.5e-5
claim(5,all(abs(q+8.2)<.05 for q in v) and shift<1e-3,"value of the formula (not a test of the hypotheses), u=0: T/L = %.3f and %.3f at two resolutions, estimated coefficient under the hypotheses %.1f/81. Order-zeta term %.4f zeta, the 10/81 term is %.4f zeta. Estimated shift for |u| <= 2.5e-5: %.0e"%(v[0],v[1],-2*v[1],2*v[1]*U*L0,-10*U*L0,shift))
control(all(abs(q+5)>3 for q in v),"T/L = -5 (the 10/81 expansion)")

r,h,g,Nt,_,_=solve(lambda r:.5*r*r,17.,14.,700); Et=exch(r,h,g)[0]; c3=6*np.log(2)+np.euler_gamma+47/6
Ef=-(1/np.pi**2)*(64*2**(2/3)*3**(1/6)/35*Nt**(7/6)+(5*np.log(6*Nt)+15*c3-176)/(30*3**.5)*Nt**.5)
trap_ok=abs(Et/Ef-1)<1e-5
S=sorted(cert(f) for f in glob.glob('cert/*.json')); big=[q for q in S if q[0]>=1000]
print("   exact Gaussian density, stored potentials checked without a search (N, coefficient):")
for i in range(0,len(S),9): print("     "+" ".join("%d:%.3f"%q[:2] for q in S[i:i+9]))
print("   largest L1 density error per particle: %.0e at the grid points, %.1e between them for all N, %.1e for N >= 1000"%(max(q[2] for q in S),max(q[4] for q in S),max(q[4] for q in big)))
print("   first-order bound on the LDA effect of that error, in units of the coefficient: %.1e for all N, %.1e for N >= 1000. Actual change of the LDA energy: at most %.1e for all N, %.1e for N >= 1000. Smallest gap %.4f"%(max(q[5] for q in S),max(q[5] for q in big),max(abs(q[6]) for q in S),max(abs(q[6]) for q in big),min(q[3] for q in S)))
for lo in (13,100,1000):
    n_,y_=np.array([q[:2] for q in S if q[0]>=lo]).T; M_=np.c_[np.ones(len(n_)),n_**(-1/3)]; q_,rr_,_,_=np.linalg.lstsq(M_,y_,rcond=None)
    print("   fit C + b N^(-1/3) to these data, N >= %d (%d cases): C = %.2f, standard error %.2f"%(lo,len(n_),q_[0],np.sqrt(rr_[0]/(len(n_)-2)*np.linalg.inv(M_.T@M_)[0,0])))
W=[(cc,[well(c) for c in np.linspace(a_,b_,m)]) for cc,a_,b_,m in ((12,10,14,24),(22,20,24,24),(33,32,34,12))]
W=[(np.mean(np.linspace(a_,b_,m)),np.mean(w)) for (cc,w),(a_,b_,m) in zip(W,((10,14,24),(20,24,24),(32,34,12)))]
fit=np.polyfit([1/c for c,_ in W],[y for _,y in W],1)[1]
print("   window means of the Gaussian well (c, coefficient): "+" ".join("%.0f:%.3f"%w for w in W)+"   1/c extrapolation %.2f"%fit)
claim(6,trap_ok and len(S)==34 and S[0][0]==13 and S[-1][0]==8648 and max(q[4] for q in S)<1e-3 and all(-7.72<s[1]<-6.06 and s[2]<1e-8 and s[3]>0 for s in S) and W[0][1]>W[1][1]>W[2][1],
 "exact-density orbital sums: %d particle numbers from %d to %d, all coefficients between %.3f and %.3f, none near -5. Numerical evidence at finite N, not a limit. Trap test of the code %.1e"%(len(S),S[0][0],S[-1][0],min(s[1] for s in S),max(s[1] for s in S),abs(Et/Ef-1)))
control(min(abs(s[1]+5) for s in S)>1,"coefficient -5 at the particle numbers computed")
bad=json.load(open('cert/N1086.json')); r_=bad['R']/bad['n']*np.arange(1,bad['n']); bad['v']=list(np.array(bad['v'])*1.01); import tempfile
with tempfile.NamedTemporaryFile('w',suffix='.json') as t: json.dump(bad,t); t.flush(); control(cert(t.name)[2]>1e-8,"a stored potential changed by 1 percent")
print("ALL PASS" if ok else "SOME CHECK FAILED"); sys.exit(0 if ok else 1)
