# Independent floating-point cross-checks (not part of the proof). No code shared with verify.py.
# 1) e_P from scipy ODE shooting and from a Gaussian variational upper bound. 2) P_nu[psi] with the quartic term D(rho,rho) summed directly.
import json, sys, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
from scipy.linalg import eigh
def rhs(r,y): u,du,V,m=y; return [du,-2*du/r-V*u,-m/r**2,u*u*r*r]
def shot(s,R=40):
    e=1e-3; y0=[s-s*e*e/6,-s*e/3,1-s*s*e*e/6,s*s*e**3/3]
    f=lambda r,y:y[0]; g=lambda r,y:y[1]; f.terminal=g.terminal=True; f.direction=-1; g.direction=1
    return solve_ivp(rhs,(e,R),y0,method='DOP853',rtol=1e-12,atol=1e-14,events=[f,g])
lo,hi=1.0,1.2
for _ in range(45):
    m=(lo+hi)/2; S=shot(m)
    if len(S.t_events[0]): lo=m
    else: hi=m
i=np.searchsorted(S.t,17.); r=S.t[i]; V=S.y[2,i]-S.y[3,i]/r; print('ODE: s*',m,'e_P',4/3*V/S.y[3,i]**2)
def var(p):
    a=np.exp(p); s=a[:,None]+a; Sg=(np.pi/s)**1.5; T=6*a[:,None]*a/s*Sg
    c=np.ones(len(a)); P=s.ravel(); K=2/np.sqrt(np.pi)*np.sqrt(np.outer(P,P)/(P[:,None]+P)); E0=1
    for _ in range(200):
        c=c/np.sqrt(c@Sg@c); d=(np.outer(c,c)*Sg).ravel(); J=(K@d).reshape(s.shape)*Sg
        E=c@T@c-d@K@d
        if abs(E-E0)<1e-13: break
        E0=E; c=eigh(T-2*J,Sg)[1][:,0]
    return E
v=minimize(var,np.log(np.geomspace(.015,.3,6)),method='Nelder-Mead',options=dict(maxiter=1500,fatol=1e-13,xatol=1e-6)); print('6-Gaussian variational e_P <=',v.fun)
d=json.load(open(sys.argv[1])); M=d['scale']; A=np.array([[[p,q],[q,t]] for p,q,t in d['A']],float)/M; c=np.array(d['c'],float); nu=2.3354
n=len(c); wt=[];al=[];N=T=Rp=0
J=np.array([[0,1],[1,0]])
for sw in (0,1):
    B=J@A@J if sw else A
    C=A[:,None]+B[None]; I=np.linalg.inv(C); s=np.linalg.det(C)**-1.5; W=np.outer(c,c)*s
    N+=W.sum(); T+=(W*6*np.einsum('iab,ijbc,jca->ij',A,I,B)).sum()
    q=np.einsum('a,ijab,b->ij',[1,-1],I,[1,-1]); Rp+=(W*2/np.sqrt(np.pi*q)).sum()
    wt+=[W.ravel()]*2; al+=[I[:,:,0,0].ravel(),I[:,:,1,1].ravel()]   # both one-particle marginals
w=np.concatenate(wt)/N; v=np.concatenate(al)   # rho = sum of both marginals, Gaussians of variance v/2 per component
o=np.argsort(v); w,v=w[o],v[o]; D=0
for k in range(0,len(w),250): D+=w[k:k+250]@((1/np.sqrt(v[k:k+250,None]+v))@w)
D*=2/np.sqrt(np.pi); P=T/N+nu*Rp/N-D
print('direct: T',T/N,'R',Rp/N,'D',D,'P_2.3354',P,'virial 2T/(D-nu R)',2*T/N/(D-nu*Rp/N))
