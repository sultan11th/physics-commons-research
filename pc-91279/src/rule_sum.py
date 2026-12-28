# rule-based sum at n = e^{lam} virtual; alpha=n(2-pi) mod 2pi given; compare D = m^{1/3} int (m^{2/3}p-(pi/d)^2Ai^2)^2 ds with formula
import numpy as np, sys
from scipy.special import loggamma, digamma, polygamma, zeta, airy
from scipy.optimize import brentq
ge=np.euler_gamma; b=ge+np.log(2); d=(7*zeta(3)/4)**(1/3)
phi=lambda E:-E*np.log(2)+2*np.imag(loggamma(.5-.5j*E))
dphi=lambda E:-np.log(2)-np.real(digamma(.5+.5j*E))
psi=lambda E:b-dphi(E)
u=np.arange(200000)+.5
def dpsi(E): y=E/2; return np.sum(y*u/(u*u+y*y)**2)+ y/(2*(len(u)**2))
rho=lambda E:.5/np.cosh(np.pi*E/2)
s=np.linspace(-2,1,3001)
Ai2=airy(s)[0]**2; w=np.full(len(s),s[1]-s[0]); w[0]/=2;w[-1]/=2
eps=[brentq(lambda E:psi(E)-q,1e-3,200) for q in range(1,6)]
K=[rho(e)**2/dpsi(e) for e in eps]
print('eps',eps[:4],'K',K[:4])
for lam in (1e2,1e3,1e4,4e4,2e5):
  m=int(np.floor(lam)); L=lam+np.log(8); t=m*(L+b)+d*m**(1/3)*s
  for al in (0.3,np.pi/2,2.5):   # al = n(2-pi) mod 2pi ; cos(q al)^2 enters
    W=16; j=np.arange(np.ceil((-W*L+phi(-W)+al)/(2*np.pi)),np.floor((W*L+phi(W)+al)/(2*np.pi))+1)
    E=(2*np.pi*j-al)/L
    for _ in range(60): E=E-(E*L+phi(E)+al-2*np.pi*j)/(L+dphi(E))
    wt=2*np.pi*rho(E)/(L+dphi(E))
    A=np.zeros(len(s),complex)
    for c in range(0,len(E),4000): A+=np.exp(-1j*np.outer(t-t[0],E[c:c+4000]))@(wt[c:c+4000]*np.exp(-1j*np.mod(t[0]*E[c:c+4000],2*np.pi)))
    err=m**(2/3)*abs(A)**2-(np.pi/d)**2*Ai2
    D=m**(1/3)*np.sum(w*err**2); pr=16*np.pi**3/d**2*sum(np.cos((q+1)*al)**2*K[q] for q in range(5))*np.sum(w*Ai2)
    print(f'lam {lam:.0f} al {al:.2f} sup*m^1/6 {abs(err).max()*m**(1/6):.3f} D {D:.4f} pred {pr:.4f} ratio {D/pr:.4f}')
