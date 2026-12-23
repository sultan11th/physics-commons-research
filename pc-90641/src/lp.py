import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, fit2, fit3
from fit import v
from scipy.optimize import linprog
ls=np.geomspace
def G(sig,al,b): return 2*v*np.sqrt(2*b)/(b+sig)-al/(2*sig)
def mats(Ts,fam,n=1):
    z,q=fit2.pts(n); return z,q,*fit3.basis(Ts,fam,z,q)
def lp(M,al,b,cap=200.):
    z,q,F,H=M; r1=np.hypot(z-.5,q);r2=np.hypot(z+.5,q);sig=r1+r2;R=np.hypot(z,q)
    ref=(1/r1+1/r2)          # tail 1/r^2, coefficient free
    L=H+G(sig,al,b)*F; ref2=ref/(1+R)     # L ~ 1/r^3 at infinity
    k=len(F); A=np.vstack([np.hstack([-(L/ref2).T,np.ones((len(z),1))]),np.hstack([-(F/ref).T,np.zeros((len(z),1))])])
    bb=np.concatenate([np.zeros(len(z)),-1e-3*np.ones(len(z))])
    # normalise: sum of 1/r coefficient <=1
    r=linprog(np.r_[np.zeros(k),-1],A_ub=A,b_ub=bb,bounds=[(-cap,cap)]*k+[(None,1)],method="highs")
    return r
# basis adds a free tail 1/r^2 function: A_T0/T0 alone
_b=fit3.basis
from fit import A as Afun
def basis2(Ts,fam,z,rho):
    F,H=_b(Ts,fam,z,rho); r1=np.hypot(z-.5,rho);r2=np.hypot(z+.5,rho);a=Afun(Ts[-1],r1);b=Afun(Ts[-1],r2)
    f=(a[0]+b[0])/Ts[-1];g=(a[1]+b[1])/Ts[-1]; V=v*(1/r1+1/r2); f0=1/r1+1/r2
    return np.vstack([F,f,f0]),np.vstack([H,g-V*f,v*(1/r1**2+1/r2**2)-V*f0])
fit3.basis=basis2
if __name__=="__main__":
    C0=[(0,.3),(0,.6),(0,1.2),(0,2.4),(2,.5),(2,1.),(2,2.)]
    cfg={"s":(np.array([.3,1,3,10]),[(0,.5,.3),(0,.5,1.),(0,0,.5),(0,0,1)]),
     "a":(ls(.01,30,9),fit3.fam([ls(.05,3,5),ls(.02,3,6)],C0)),
     "b":(ls(.003,30,11),fit3.fam([ls(.01,3,8),ls(.003,3,9),ls(.02,3,6)],C0))}
    nm=sys.argv[2]; Ts,f=cfg[nm]; M=mats(Ts,f)
    for b in eval(sys.argv[3]):
        out=[]
        lo,hi=0.,.72
        for _ in range(8):
            al=(lo+hi)/2;r=lp(M,al,b)
            if r.status==0 and -r.fun>1e-5: lo=al
            else: hi=al
        out=lo
        print(nm,"b",b,out,flush=True)
