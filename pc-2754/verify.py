#!/usr/bin/env python3
"""Independent checks of the claims in README.md. Run: python3 -I verify.py   (about 45 seconds, one core)
Exact parts use rational or symbolic arithmetic. Monte Carlo parts use fixed seeds and tolerances far above the noise.
Units: energies times rho0, tau in units of t_H = 2 pi hbar rho0. The proof is in proof.md, these checks corroborate it."""
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
import sys,time
from fractions import Fraction as Fr
import numpy as np, sympy as sp
from scipy.stats import chi2,spearmanr,ks_2samp
from scipy.integrate import quad
KAP=0.25; V=2*KAP/np.pi; T0=time.time(); ok={}
def check(c,name,cond,info=""):
    ok.setdefault(c,[]).append(bool(cond)); print(f"  [{c}] {'ok  ' if cond else 'FAIL'} {name}: {info}",flush=True)
# ---------------------------------------------------------------- law of the uncoupled delay
th=(np.arange(400)+.5)*np.pi/400
def uf(t,k=KAP): return k/(np.cos(t)**2+k*k*np.sin(t)**2)
LG=np.linspace(np.log(1e-3),np.log(1e6),1501)
def cdf0(f=1.0):
    u=f*uf(th,KAP*f); return np.array([chi2.sf(u/t,3).mean() for t in np.exp(LG)])
F0=cdf0()
def shift(F,x): return np.interp(LG+x,LG,F,left=0.,right=1.)
def mixture(p,w,F):
    h,e=np.histogram(np.log(p),bins=600,range=(-25,0),weights=w); c=.5*(e[1:]+e[:-1]); k=h>0
    return (h[k]/h.sum())@np.array([shift(F,x) for x in c[k]])
def best(F):
    cs=np.exp(np.linspace(-.3,3.5,381)); d=[np.abs(shift(F0,-np.log(c))-F).max() for c in cs]; i=int(np.argmin(d)); return d[i],cs[i]
# ---------------------------------------------------------------- simulation of the block model
def sample(rng,Jm,n,Om):
    d=[2*j+1 for j in range(Jm+1)]; o=np.cumsum([0]+[x*n for x in d]); H=np.zeros((o[-1],)*2)
    for j in range(Jm+1):
        a=rng.standard_normal((d[j]*n,)*2); H[o[j]:o[j+1],o[j]:o[j+1]]=(a+a.T)*np.sqrt(n/(2*np.pi**2*d[j]))
        if j<Jm:
            c=Om/4*np.sqrt((1/d[j]+1/d[j+1])*.75)*rng.standard_normal((d[j]*n,d[j+1]*n))
            H[o[j]:o[j+1],o[j+1]:o[j+2]]=c; H[o[j+1]:o[j+2],o[j]:o[j+1]]=c.T
    return H
def run(Jm,n,Om,R,seed,nw=6,ES=(-1.5,0.,1.5)):
    rng=np.random.default_rng(seed); P=[];T=[];Th=[]; big=0.
    for _ in range(R):
        e,v=np.linalg.eigh(sample(rng,Jm,n,Om)); p=(v[:n]**2).sum(0); m=np.abs(e)<3; P.append(p[m]); big+=p[m].sum()
        s2=(rng.standard_normal((nw,n))*np.sqrt(V)@v[:n])**2
        for E in ES:
            K=.5*(s2/(e-E)).sum(1); T.append(.5*(s2/(e-E)**2).sum(1)/(1+K*K)/np.pi); Th.append(np.arctan(K/KAP))
    return np.concatenate(P),np.concatenate(T),np.concatenate(Th),big/R/6
def ecdf(t): return np.searchsorted(np.sort(t),np.exp(LG))/len(t)

# ================================================================ CLAIM 1: limit law
print("Claim 1 (limit law)")
# exact: rank-one identities behind the level crossing step, in rational arithmetic
r=np.random.default_rng(5); N=5
A=sp.Matrix(N,N,lambda i,j:0)
for i in range(N):
    for j in range(i,N): A[i,j]=A[j,i]=sp.Rational(int(r.integers(-9,10)),int(r.integers(1,8)))
w=sp.Matrix([sp.Rational(int(r.integers(1,9)),7) for _ in range(3)]+[0,0]); e=sp.Rational(1,3); I=sp.eye(N)
g=(A-e*I).LUsolve(w); K=(w.T*g)[0]/2; Kp=(g.T*g)[0]/2; Hx=A-w*w.T/(2*K)
check(1,"K(e)=x puts a level of H_x at e with eigenvector (H-e)^-1 w",(Hx-e*I)*g==sp.zeros(N,1) and (Hx-e*I).det()==0,"exact")
check(1,"K'(e)=2x^2/(w.psi)^2",Kp==2*K**2/((w.T*g)[0]**2/(g.T*g)[0]),"exact")
x=sp.Rational(3,7); B=A-w*w.T/(2*x); n2=(w.T*w)[0]
check(1,"trace identity for the density of w given A_x",(A*A).trace()==(B*B).trace()+(w.T*B*w)[0]/x+n2**2/(4*x**2),"exact")
kk,t=sp.symbols("kappa t",positive=True)
check(1,"phase factor equals u(theta)",sp.simplify(kk*(1+t**2)/(1+kk**2*t**2)-kk/(1/(1+t**2)+kk**2*t**2/(1+t**2)))==0,"symbolic")
# channel vector in the eigenbasis of the shifted block
# (at n=80 the finite-size bias of the mean is about 1 percent, the statistical error about 0.9 percent)
rng=np.random.default_rng(11); n=80
for xx in (0.15,0.5):
    q=[]
    for _ in range(4000):
        a=rng.standard_normal((n,n)); a=(a+a.T)*np.sqrt(n/(2*np.pi**2)); om=rng.standard_normal(n)*np.sqrt(V)
        e_,v_=np.linalg.eigh(a-np.outer(om,om)/(2*xx)); q.append((om@v_[:,np.abs(e_)<3])**2)
    q=np.concatenate(q)/V; pred=1/(1+KAP**2/xx**2)
    check(1,f"variance factor 1/(1+kappa^2/x^2) at x={xx}, tolerance 4 percent",abs(q.mean()/pred-1)<.04 and abs((q**2).mean()/q.mean()**2-3)<.3,f"{q.mean():.4f} vs {pred:.4f}, kurtosis {(q**2).mean()/q.mean()**2:.2f}, {len(q)} samples")
data={}; corr={}; small={}
for (Jm,n,Om,R) in [(1,40,0.3,2600),(1,40,1.0,2600),(2,20,0.5,1700)]:
    P,T,Th,f=run(Jm,n,Om,R,100*Jm+int(10*Om)); data[Jm,Om]=(P,T,f); F=mixture(P,P,cdf0(f)); Ft=ecdf(T)
    d=np.abs(F-Ft).max(); b=best(Ft)
    check(1,f"simulated delays follow the mixture law with the measured local density factor f, Jmax={Jm} n={n} Omega={Om}",d<.012,f"KS={d:.4f} (f={f:.3f})")
    u=np.sort(np.arctan(np.tan(Th)/f))/np.pi+.5; dth=np.abs(u-(np.arange(len(u))+.5)/len(u)).max()   # kappa -> f kappa at finite size
    corr[Jm,n,Om]=spearmanr(np.abs(Th),T/uf(Th))[0]
    check(1,"phase arctan(K/(f kappa)) is uniform",dth<.012,f"KS={dth:.4f}")
    if Om<1: check(1,"negative control: the best rescaled uncoupled law is rejected",b[0]>.025,f"KS={b[0]:.4f} at c={b[1]:.2f}")

# independence of the phase holds in the limit. At block size n the rank correlation between |theta| and the other factor is of order 1/n.
for n,R in ((10,9000),(20,5000)):
    P_,T_,Th_,f_=run(1,n,1.0,R,60+n); small[n]=(P_,T_,f_); corr[1,n,1.0]=spearmanr(np.abs(Th_),T_/uf(Th_))[0]
c1,c2,c4=(corr[1,n,1.0] for n in (10,20,40)); lim0=np.polyfit([1/10,1/20,1/40],[c1,c2,c4],1)[1]
check(1,"phase independent of the other factor in the limit: correlation falls like 1/n",c1>1.5*c2>0 and c1>2.5*c4 and abs(lim0)<.02,f"n=10, 20, 40: {c1:.4f}, {c2:.4f}, {c4:.4f}, linear extrapolation to 1/n=0: {lim0:+.4f}")

# distance to the pure limit form (f=1, weights as measured at size n). It is larger than with f and falls with the block size.
pure=[np.abs(mixture(P_,P_,F0)-ecdf(T_)).max() for P_,T_,_ in (small[10],small[20],data[1,1.0])]
check(1,"distance to the pure limit form (f=1) falls with the block size, Jmax=1 Omega=1",pure[0]>1.5*pure[1]>1.5*1.5*pure[2] and pure[2]<.025,"n=10, 20, 40: "+", ".join(f"{a:.4f}" for a in pure))
d03=np.abs(mixture(data[1,.3][0],data[1,.3][0],F0)-ecdf(data[1,.3][1])).max()
check(1,"distance to the pure limit form (f=1), Jmax=1 n=40 Omega=0.3",d03<.016,f"KS={d03:.4f}")

# ================================================================ CLAIM 2: weight law
print("Claim 2 (weight law)")
# Lemma 8 for two blocks of size 1: H=[[a,b],[b,c]], a,c ~ N(0,2 al_j), b ~ N(0,s^2). Compare with the direct change of variables.
al0,al1,s=.7,.4,.5; E0=.3
gs=lambda y,v:np.exp(-y*y/(2*v))/np.sqrt(2*np.pi*v)
def direct(p):   # density of (E, p) of a level: other level E+D, eigenvector (cos,sin), Jacobian |D| dE dD dtheta, both signs of theta
    c,s_=np.sqrt(p),np.sqrt(1-p)
    F=lambda D:abs(D)*gs(E0*p+(E0+D)*(1-p),2*al0)*gs(E0*(1-p)+(E0+D)*p,2*al1)*gs(-D*c*s_,s*s)
    return 2*quad(F,-15,15,points=[0],limit=400,epsabs=1e-13)[0]/(2*c*s_)
def lemma8(p):
    r_=np.sqrt((1-p)/p)
    F=lambda v:gs(v,s*s)*np.exp(-(E0-r_*v)**2/(4*al0)-(E0-v/r_)**2/(4*al1))*abs(v/r_)
    return quad(F,-9,9,points=[0],limit=400,epsabs=1e-13)[0]/(p*p*(1-p))
ra=[lemma8(p)/direct(p) for p in (.02,.1,.3,.5,.8,.97)]
check(2,"exact intensity formula, blocks of size 1 and 1",max(ra)/min(ra)-1<1e-6,f"ratio constant to {max(ra)/min(ra)-1:.1e}")
check(2,"negative control: a wrong power of p is detected",max(a*b for a,b in zip(ra,(.02,.1,.3,.5,.8,.97)))/min(a*b for a,b in zip(ra,(.02,.1,.3,.5,.8,.97)))>2)
# Lemma 8 for blocks of size 2 and 3 by Monte Carlo over V and the free entries
rng=np.random.default_rng(21); n0,n1=2,3; M=400000; W=.15
def symg(n,al): a=rng.standard_normal((M,n,n)); return (a+a.transpose(0,2,1))*np.sqrt(al/2)
H=np.zeros((M,5,5)); H[:,:2,:2]=symg(2,al0); H[:,2:,2:]=symg(3,al1); c=s*rng.standard_normal((M,2,3)); H[:,:2,2:]=c; H[:,2:,:2]=c.transpose(0,2,1)
ev,vec=np.linalg.eigh(H); p=(vec[:,:2]**2).sum(1)[np.abs(ev)<W]
grid=(np.arange(24)+.5)/24; f8=[]; A0=symg(2,al0); A1=symg(3,al1); C=s*rng.standard_normal((M,2,3))
for pp in grid:
    r_=np.sqrt((1-pp)/pp); t0=r_*C[:,:,0]; t1=C[:,0,:]/r_
    Mx=np.zeros((M,4,4)); Mx[:,0,0]=A0[:,1,1]; Mx[:,0,1:]=C[:,1,:]; Mx[:,1:,0]=C[:,1,:]; Mx[:,1:,1:]=A1
    Mx[:,1,1]=-t1[:,0]; Mx[:,2:,1]=-t1[:,1:]; Mx[:,1,2:]=-t1[:,1:]
    wgt=np.exp(-t0[:,1]**2/(2*al0)-t0[:,0]**2/(4*al0)-(t1[:,1:]**2).sum(1)/(2*al1)-t1[:,0]**2/(4*al1))
    f8.append((wgt*np.abs(np.linalg.det(Mx))).mean()/(pp*pp*(1-pp)))
f8=np.array(f8)/np.sum(f8); h=np.histogram(p,24,(0,1))[0]/len(p); d=np.abs(np.cumsum(f8)-np.cumsum(h)).max()
check(2,"exact intensity formula, blocks of size 2 and 3",d<.01,f"distance of distribution functions {d:.4f}, {len(p)} levels")
rr,S,d0,d1=sp.symbols("r S d0 d1",positive=True); Q=S*(d0**2*rr**2+d1**2/rr**2)
check(2,"exponent minus its minimum is a square, minimum at p1/p0=d1/d0",sp.simplify(Q-2*S*d0*d1-S*(d0*rr-d1/rr)**2)==0,"symbolic")
P=data[1,0.3][0]; h=np.histogram(P,40,(0,1),density=True)[0]
check(2,"weights are spread out at Omega=0.3 (bounded density, not constant)",P.var()/P.mean()**2>1 and h.max()<12,f"relative variance {P.var()/P.mean()**2:.3f}")
P6=run(1,60,4.0,250,77,1)[0]; P3=run(1,60,2.0,250,78,1)[0]
check(2,"concentration at p=1/4 for large coupling",np.mean(abs(P6-.25)>.1)<np.mean(abs(P3-.25)>.1)<np.mean(abs(data[1,1.0][0]-.25)>.1),"P(|p-1/4|>0.1) at Omega=1,2,4: "+", ".join(f"{np.mean(abs(a-.25)>.1):.4f}" for a in (data[1,1.0][0],P3,P6)))

# ================================================================ CLAIM 3: no rescaling
print("Claim 3 (the rescaled form fails)")
ref={(1,.3):(0.0415,0.0414),(1,1.0):(0.0190,0.0179)}   # (value of the separate sweep at the same size n=40, limit value of the README table)
for (Jm,Om),(D40,Dlim) in ref.items():
    P=data[Jm,Om][0]; d,c=best(mixture(P,P,F0))
    check(3,f"distance to the best rescaled law from the weights at n=40, Jmax={Jm} Omega={Om}",abs(d-D40)<.0015 and abs(d-Dlim)<.0025,f"{d:.4f} at c={c:.2f}, sweep at n=40 {D40}, extrapolated to infinite size {Dlim}")
rng=np.random.default_rng(31); a=uf(np.pi*rng.random(400000))/rng.chisquare(3,400000)
check(3,"negative control: with constant weight 1/4 a rescaling is found",best(ecdf(4*a))[0]<.004,f"{best(ecdf(4*a))[0]:.4f}")

# ================================================================ CLAIM 4: mean and tail
print("Claim 4 (mean and tail)")
C0=np.mean(uf(th)**1.5)/np.sqrt(2*np.pi)
p0=lambda t:np.mean(uf(th)**1.5*np.exp(-uf(th)/(2*t)))*t**-2.5/np.sqrt(2*np.pi)
check(4,"P0 is a density with mean 1 and tail C0 t^(-5/2)",abs(quad(lambda y:p0(np.exp(y))*np.exp(y),-8,30)[0]-1)<1e-8 and abs(quad(lambda y:p0(np.exp(y))*np.exp(2*y),-8,60)[0]-1)<1e-8 and abs(p0(1e7)*1e7**2.5/C0-1)<1e-6,f"C0={C0:.6f}")
for (Jm,Om),(P,T,f) in data.items():
    G=(Jm+1)**2; ps=P/(P.mean()*G); tail=G*np.mean(ps**-.5); sb=(P**-1.5*P).sum()/P.sum()*(P.mean()*G)**1.5
    check(4,f"tail factor exceeds G^(3/2), Jmax={Jm} Omega={Om}",tail>1.02*G**1.5 and abs(tail/sb-1)<1e-9 and abs(P.mean()*G-1)<.05,f"T={tail:.2f}, G^(3/2)={G**1.5:.0f}, G*mean(p)={P.mean()*G:.3f}")
P,T,f=data[1,.3]; tt=60.; sim=np.mean(T>tt); F=mixture(P,P,cdf0(f)); law=1-np.interp(np.log(tt),LG,F); d,c=best(ecdf(T)); res=1-np.interp(np.log(tt/c),LG,F0)
check(4,"counted long delays (tau>60 t_H, Omega=0.3) match the law, the best rescaled fit misses them",abs(sim/law-1)<.2 and res<.5*law,f"simulated {sim:.2e}, law {law:.2e}, rescaled fit {res:.2e}")

# ================================================================ CLAIM 5: limits of the coupling, block size
print("Claim 5 (weak and strong coupling, block size)")
Pa=run(1,30,0.05,2500,51,1)[0]; ta=4*np.mean((Pa/(4*Pa.mean()))**-.5); F=mixture(Pa,Pa,F0)
check(5,"weak coupling: bulk close to P0 while the tail factor is large",np.abs(F-F0).max()<.09 and ta>60,f"KS to P0 {np.abs(F-F0).max():.3f}, T={ta:.1f}, T*Omega={ta*.05:.2f} (expansion: 3.88 plus O(Omega))")
Pq=P6/(4*P6.mean()); check(5,"strong coupling: T close to G^(3/2)=8 at Omega=4",abs(4*np.mean(Pq**-.5)-8)<.2,f"T={4*np.mean(Pq**-.5):.3f}")
D=[]
for n in (10,20,40):
    P_,T_,f_=small[n] if n<40 else data[1,1.0]
    D.append((n,best(ecdf(T_))[0],(1-f_)*n))
check(5,"block size: the misfit of the rescaled form does not vanish",all(d[1]>.013 for d in D),", ".join(f"n={a}: {b:.4f}" for a,b,_ in D))
check(5,"block size: local density deficit falls like 1/n",all(.6<d[2]<2.2 for d in D),"n(1-f) = "+", ".join(f"{d[2]:.2f}" for d in D))
print(f"time {time.time()-T0:.0f} s")
good=True
for c in sorted(ok):
    g_=all(ok[c]); good&=g_; print(f"CLAIM {c}: {'PASS' if g_ else 'FAIL'} ({sum(ok[c])}/{len(ok[c])} checks)")
sys.exit(0 if good else 1)
