# Independent sanity test at small D: linear program for R(D) on a grid. Values are approximate, neither upper nor lower bounds.
import numpy as np, sys
from scipy.optimize import linprog
D=float(sys.argv[1]); N=int(sys.argv[2]); e=np.linspace(0,D/2,N+1); sc=np.cosh(np.pi*D/2)
tri=lambda s,T: T/2-np.abs(np.mod(s,2*T)-T)+T/2      # antiderivative of Q_T
def block(T,nb):
    b=D/2+(np.arange(nb)+.5)/nb*T/2                     # theta in (0,pi/2) and (by symmetry) enough phases
    b=np.r_[b, D/2+T/2+(np.arange(nb)+.5)/nb*T/2][:,None]
    L=lambda u: -tri(b-u,T); w=np.diff(e)
    c=(L(e[1:][None])-L(e[:-1][None]))/w; d=(L((D-e[:-1])[None])-L((D-e[1:])[None]))/w
    ends=(np.sign(np.sin(np.pi*(b-0)/T))+np.sign(np.sin(np.pi*(b-D)/T)))/2
    return np.hstack([(c+d)/2,ends])
Ts=1/np.unique(np.r_[np.linspace(1,1.3,25),np.linspace(1.3,3.2,45),np.linspace(3.2,8,30)])
A=np.vstack([block(T,16) for T in Ts])*sc; m=A.shape[1]
S=np.block([[A,-np.ones((len(A),1))],[-A,-np.ones((len(A),1))]])
r=linprog(np.r_[np.zeros(m),1],A_ub=S,b_ub=np.zeros(len(S)),A_eq=[np.r_[np.ones(m),0]],b_eq=[1],bounds=[(0,None)]*(m+1),method="highs-ipm",options={"time_limit":100})
print(D,N,"C approx",r.fun,r.status,flush=True)
