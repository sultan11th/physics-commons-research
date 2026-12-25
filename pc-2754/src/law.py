# Limit law tools. tau in units of t_H = 2 pi hbar rho0. Law: tau = u(theta)/(pstar*chi2_3).
import numpy as np
from scipy.stats import chi2
KAP=0.25
_th=(np.arange(200)+.5)*np.pi/200
_u=KAP/(np.cos(_th)**2+KAP**2*np.sin(_th)**2)
def F0(t):
    """distribution function of the uncoupled delay (periodic midpoint rule in theta)"""
    t=np.atleast_1d(np.asarray(t,float));out=np.empty(len(t))
    for i in range(0,len(t),2000): out[i:i+2000]=chi2.sf(_u/t[i:i+2000,None],3).mean(1)
    return out
LG=np.linspace(np.log(1e-3),np.log(1e6),6001)      # log t grid
F0G=F0(np.exp(LG))
def F0i(lt): return np.interp(lt,LG,F0G,left=0.,right=1.)
C0=np.mean(_u**1.5)/np.sqrt(2*np.pi)               # P0(t) ~ C0 t^(-5/2)
def mix(p,w,lt):
    """F_Omega on log grid lt for levels with weights p. w = p gives the size-biased mixture"""
    h,e=np.histogram(np.log(p),bins=1500,range=(-30,0),weights=w);c=.5*(e[1:]+e[:-1]);k=h>0
    return (h[k]/h.sum())@np.array([F0i(lt+x) for x in c[k]])
def best(F,lt,cs):
    """best rescaled uncoupled law in sup distance: returns (distance, c)"""
    d=np.array([np.abs(F0i(lt-np.log(c))-F).max() for c in cs]);i=int(d.argmin());return d[i],cs[i]
