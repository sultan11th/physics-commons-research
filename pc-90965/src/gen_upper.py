# convex-concave procedure for the primal: rho=(1/pi) sum a_n sin n th, g=sum a_n e^{-i n th}; q=rho/|g|^2<=M, rho>=0, int rho^2<=cap
# usage: python3 gen_upper.py OUTDIR   (500+1 odd modes, M=0.07006, writes up.json)
import sys,json,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sdp import run
import numpy as np, time
from bound import *
K,M,cap=500,.07006,10/9-3e-9
R=run(.07,60,180,22,.1); a,F=qp(float(R['alpha']),R['p'],1/M,K); n=2*np.arange(K+1)+1
J=6*K; th=(np.arange(J)+.5)/J*pi/2; S=np.sin(np.outer(th,n)); C=np.cos(np.outer(th,n))
x,w=np.polynomial.legendre.leggauss(2*K+40); tt=(x+1)*pi/4; Sq=np.sin(np.outer(tt,n)); Q=2*b/pi**2*(Sq*(w*pi/4*np.sin(tt))[:,None]).T@Sq
MG=1e-7; eps=2e-6 # floor: rho>=eps sin(th), M|g|^2-rho>=MG
fl=eps*np.sin(th)
def newton(a,sl,ar,mu,phase):
    # variables a[1:],sl ; constraints linearised at ar
    gC,gS=C@ar,S@ar
    L=2*M*(C*gC[:,None]+S*gS[:,None])-S/pi; c0=-M*(gC**2+gS**2)-MG
    A=np.vstack([L,S/pi]); c=np.concatenate([c0,-fl]); o=1. if phase==1 else 0.
    def fun(a,sl):
        v=A@a+c+o*sl; w=cap+o*sl-a@Q@a
        if (v<=0).any() or w<=0: return np.inf
        return (sl if phase==1 else a.sum())-mu*(np.log(v).sum()/J+np.log(w))
    f0=fun(a,sl)
    for it in range(60):
        v=A@a+c+o*sl; w_=cap+o*sl-a@Q@a; q=2*Q@a
        B=np.hstack([A,np.full((len(A),1),o)]); qv=np.append(-q,o)
        g=np.append(np.zeros(K+1) if phase==1 else np.ones(K+1),o)-mu*(B.T@(1/v)/J+qv/w_)
        H=mu*((B.T/v**2)@B/J+np.outer(qv,qv)/w_**2); H[:K+1,:K+1]+=mu*2*Q/w_
        idx=np.arange(1,K+2 if phase==1 else K+1); d=np.zeros(K+2); d[idx]=-np.linalg.solve(H[np.ix_(idx,idx)],g[idx]); dec=-g@d
        if dec<1e-10: break
        st=1.
        while st>1e-10 and not fun(a+st*d[:-1],sl+st*d[-1])<=f0-.1*st*dec: st*=.5
        if st<=1e-10: break
        a=a+st*d[:-1]; sl+=st*d[-1]; f0=fun(a,sl)
        if phase==1 and sl<-1e-7: return a,sl
    return a,sl
t0=time.time()
def viol(a): gC,gS=C@a,S@a; return max((S@a/pi-M*(gC**2+gS**2)+MG).max(),(fl-S@a/pi).max(),a@Q@a-cap)
sl=viol(a)*1.5+1e-6; mu=sl
for r in range(200):
    if viol(a)<0: break
    sl=max(sl,viol(a)+1e-9); a,sl=newton(a,sl,a,mu,1); mu=max(mu*.5,1e-9)
print("phase1",r,sl,viol(a),"%.1f"%(time.time()-t0))
mu=1e-3
while mu>2e-10:
    for r in range(6):
        o=a.sum(); a,_=newton(a,0.,a,mu,2)
        if abs(o-a.sum())<1e-9: break
    mu/=3
tf=np.linspace(0,pi/2,40001)[1:]; rh=np.sin(np.outer(tf,n))@a/pi; g2=(np.cos(np.outer(tf,n))@a)**2+pi**2*rh**2
print(f"K{K} M={M} grid cost {M*a.sum()/2:.8f}; true max q {(rh/g2).max():.8f} cost {(rh/g2).max()*a.sum()/2:.8f} int {a@Q@a-10/9:.3e} min rho/sin {(rh/np.sin(tf)).min():.2e} {time.time()-t0:.1f}s",flush=True)
SC=10**10; json.dump(dict(M=M,qmax=(rh/g2).max(),a=[int(round(x*SC)) for x in a]),open(os.path.join(sys.argv[1],"up.json"),"w"))
