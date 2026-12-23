# trajectory term for v=-1/r at the escape energy (scale-invariant core of a heavy atom)
import numpy as np
from numpy.polynomial.legendre import leggauss
x,w=leggauss(60)
def panels(a,b,m):
    e=np.linspace(a,b,m+1); return np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*x for i in range(m)]),np.concatenate([(e[i+1]-e[i])/2*w for i in range(m)])
s2=np.sqrt(2)
def run(m,eps):
    # u=ln tau ; c=cos(alpha); 1+c=y^2 clustering at the backward direction
    y,wy=panels(0,s2,m); c=y*y-1; wc=2*y*wy
    u,wu=panels(np.log(eps),np.log(1e4),6*m)
    T=np.exp(u)[None,:]; C=c[:,None]
    t=T+C*T**2/s2+T**3/6; W=1+s2*C*T+T*T/2; D=T/s2*np.sqrt(np.abs(4+2*s2*C*T+T*T/2))
    f=W/(t*t*D)*T
    I=(f*wu).sum(1)
    t0=eps+c*eps**2/s2+eps**3/6
    I-=1/(2*s2*t0**2)          # power term; the 1/t0 term is odd in c up to O(eps), removed below
    # 1/t0 coefficient: -(p.a)/(2k^3), p.a=-s2*c, k=s2
    I-= (s2*c/(2*2*s2))/t0
    Q=s2*2*np.pi*(I*wc).sum()
    return -9/np.pi*Q/0.5
for m,e in ((6,.02),(12,.02),(12,.01),(24,.01),(24,.005)): print(m,e,run(m,e),'factor',run(m,e)/-5)
