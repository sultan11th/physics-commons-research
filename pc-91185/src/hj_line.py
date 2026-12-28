"""Floating point test (not part of the proof) of the bounds behind Claim 3.
Solves the Hamilton-Jacobi coefficient system for the parabola on the line Im t = sigma-3/w (truncated at |k|<=6),
prints the true first harmonic of the nonlinear part against the first-order harmonic."""
import numpy as np, math, sys
from scipy.integrate import solve_ivp
g=.3;S2=math.sqrt(2);sig=2*S2/3
def go(w,c=3.0,N=6,X0=-60.0):
    s=sig-c/w
    ks=[k for k in range(-N,N+1) if k]; ix={k:i for i,k in enumerate(ks)}; K=np.array(ks)
    def ab(D): return (1+1j*D)**-5/(1-1j*D),(1-1j*D)**-5/(1+1j*D)
    def newton(t,D):
        for _ in range(50):
            d=(S2*(D+D**3/3)-t)/(S2*(1+D*D));D-=d
            if abs(d)<1e-14: break
        return D
    D0=newton(X0+1j*s,-(-3*X0/S2)**(1/3)+0j)
    A,B=ab(D0)
    def rhs(x,z):
        D=z[0];w_=z[1:1+2*N];lin=z[1+2*N:]
        A,B=ab(D);q=np.zeros(2*N,complex);kw=K*w_
        for i,j in enumerate(ks):
            for m,l in enumerate(ks):
                if j+l in ix: q[ix[j+l]]+=2*kw[i]*kw[m]
        src=np.zeros(2*N,complex);src[ix[1]]=g/4*A;src[ix[-1]]=g/4*B
        return np.concatenate([[1/(S2*(1+D*D))],-2j*K*w*w_+q+src,[-2j*w*lin[0]+g/4*A,2j*w*lin[1]+g/4*B]])
    z0=np.zeros(1+2*N+2,complex);z0[0]=D0
    z0[1+ix[1]]=z0[-2]=g/4*A/(2j*w);z0[1+ix[-1]]=z0[-1]=-g/4*B/(2j*w)
    z=solve_ivp(rhs,(X0,0),z0,method='DOP853',rtol=1e-10,atol=1e-14).y[:,-1]
    r1=abs(z[1+ix[1]]-z[-2]); lam=2*S2*w
    D1=g/4*S2*(4*math.sqrt(math.pi)/3*lam**1.5-math.pi*lam/3)*math.exp(-2*c)
    print('w=%g |w1|=%.4e |w-1|=%.3e |r1|=%.3e first-order D1=%.4e ratio 2|r1|/D1=%.2e'%(w,abs(z[-2]),abs(z[-1]),r1,D1,2*r1/D1))
for w in (8.0,12.0,20.0): go(w)
