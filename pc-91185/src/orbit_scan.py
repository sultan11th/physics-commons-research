"""Floating point scan with an independent integrator (scipy DOP853). F(-t0,y)-F(t0,y) is the kick of Section 9. Not part of the proof."""
import numpy as np
from scipy.integrate import solve_ivp
g=.3;s2=np.sqrt(2)
def rhs(D,z):
    n=len(z)//2;th=z[:n];p=z[n:]
    C=1-6*D*D+D**4;S=4*D-4*D**3
    return np.concatenate([s2*(1+D*D)*p, s2*g*(1+D*D)**-4*(S*np.cos(2*th)-C*np.sin(2*th))])
def F(th,y,L=6):
    n=len(th)
    z=solve_ivp(rhs,(0,L),np.concatenate([th,y]),method='DOP853',rtol=1e-12,atol=1e-13).y[:,-1]
    th=z[:n];p=z[n:]
    D=L; ab=(1+1j*D)**-5/(1-1j*D)
    # W^+_theta adiabatic: w1=(g/4)ab/(2iw)
    for _ in range(5):
        if _==0: w=p.copy()
        w1=g/4*ab/(2j*w); w=p-2*(2j*w1*np.exp(2j*th)).real
    return w
al=np.linspace(-np.pi/2,np.pi/2,37)
h=F(al,np.zeros(37)+0.0,L=8); print('rest',np.round(h,3))
y=np.concatenate([np.arange(0,1,.05),np.arange(1,8.1,.5)])
for t0 in (np.pi/4,np.pi/5,np.pi/3):
    a=F(-t0+0*y,y); b=F(t0+0*y,y)
    print(t0); 
    for Y,u,v in zip(y,b,a): print(round(Y,2),round(u,4),'%.3e'%(v-u),end=' | ')
    print()
