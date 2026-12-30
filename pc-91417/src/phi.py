"""Floating point helpers: phi(theta) and the test function A on the cut strip."""
import numpy as np
a=np.arccosh(2.0); S3=np.sqrt(3.0)
_x,_w=np.polynomial.legendre.leggauss(80)
def K(eta):
    c=S3*np.sinh(np.abs(eta)); s=np.arccosh(np.maximum(c,1.0))
    return np.arctanh(S3/2*np.tanh(s))
eta0=np.arcsinh(1/S3)
def phi(th):
    # K has a square root singularity at eta0: substitute eta=eta0+t^2
    T=np.sqrt(20.0); tot=0
    for lo,hi in zip(np.linspace(0,T,9)[:-1],np.linspace(0,T,9)[1:]):
        t=(lo+hi)/2+(hi-lo)/2*_x; e=eta0+t*t
        tot+=np.sum(_w*(hi-lo)/2*2*t*K(e)*np.sin(2*th)/(np.cosh(2*e)+np.cos(2*th)))
    return 2*tot/np.pi
if __name__=='__main__':
    for rho in (0.1,.25,.5,.75,.9): print(rho,'%.12f'%np.exp(phi(np.pi*rho/2)))
