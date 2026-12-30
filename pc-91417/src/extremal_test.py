"""Floating point test of the extremal function of Lemma 5 with D=0: f(pi+iv)=f(iv) and f(0)=phi(theta)."""
import numpy as np, sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
from phi import phi
w=lambda u:(lambda x:x+np.sqrt(x-1+0j)*np.sqrt(x+1+0j))(2*np.cos(u))
g=lambda w,z:np.log(abs((1-np.conj(z)*w)/(w-z)))
gx,gw=np.polynomial.legendre.leggauss(400); V=18.0
# nodes in v, graded towards 0
vv=V*((gx+1)/2)**2; ww=gw*V*((gx+1)/2)
for rho in (.25,.5,.75):
    th=np.pi*rho/2; zs=np.arccos(np.sqrt((1+3*np.cos(th)**2)/4)); wz=w(np.pi-zs+0j)
    eta=np.arcsinh(2*np.sinh(vv)/np.sqrt(3)); dpsi=4*np.sinh(2*vv)/(3*np.sinh(2*eta))   # d eta/d v = |d psi/d u|
    b=2*(np.sin(2*th)/(np.cosh(2*eta)-np.cos(2*th)))*dpsi
    f=lambda u:g(w(u),wz)-np.sum(ww*b*g(w(u),w(np.pi+1j*vv)))/np.pi
    print(rho,'f(0)=%.8f phi=%.8f'%(f(1e-9+0j),phi(th)),' f(pi-0+iv)-f(iv):',['%.1e'%(f(np.pi-1e-7+1j*v)-f(1j*v)) for v in (.03,.5,1.3,2.7,5)],'flux/2pi %.8f'%(-2*np.sum(ww*b)/2/np.pi))
