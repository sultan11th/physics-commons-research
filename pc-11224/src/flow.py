# direct integration of D''=2 tau phi(D) with the sharp cutoff m=1, nu0=1, slope of the invariant charge at the fixed point
import numpy as np
from math import gamma, sqrt, log
from scipy.special import gammaincc
from scipy.integrate import solve_ivp
def lng(s_ln,e):
    # variables L=ln tau, y=ln D, q=ln D'.  2 phi = u G(2-e) Q(2-e,D) D^(e-2)
    lu=s_ln; A=np.exp(lu)*gamma(2-e)
    def f(L,z):
        y,q=z
        return [np.exp(L+q-y), A*np.exp(2*L-q+(e-2)*y)*gammaincc(2-e,np.exp(min(y,700)))]
    L0=(-45-lu)/e                       # start where the perturbation is exp(-45)
    r=solve_ivp(f,[L0,12],[L0+log(2),log(2)],method='DOP853',rtol=1e-13,atol=1e-13)
    assert r.success
    return lu-3*(r.y[1,-1]-log(2))      # ln of u0/nu_T^3
if __name__=='__main__':
    for e in (0.2,0.3,0.34):
        w=1+e/3-sqrt(9-30*e+13*e*e)/3; c=2*e+(6*e**2-10*e**3)/(9-30*e+22*e*e)
        X=np.arange(4,(26 if e<.25 else 21),2.)               # X=-ln m, ln s = 2 e X
        G=np.exp([lng(2*e*x,e) for x in X])
        d=np.abs(np.diff(G)); sl=-np.diff(np.log(d))/2
        a=sl[-1]-(sl[-1]-sl[-2])**2/(sl[-1]-2*sl[-2]+sl[-3])
        print('eps',e,'formula %.5f conjecture %.5f'%(w,c),'slopes',np.round(sl,5),'Aitken limit %.5f'%a,'noise estimate of the last slope %.0e'%(2e-12*G[-1]/d[-1]))
