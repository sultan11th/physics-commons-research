# integral of |V| dtheta (LG error) for l=2, and N integral kappa(h)
import sys; sys.path.insert(0,sys.argv[1])
import sympy as sp, numpy as np
from scipy.integrate import quad
y,h=sp.symbols('y h',positive=True)
D=y*(h+y+y*y); r=D**sp.Rational(-1,3); Kr=h+2*y+3*y*y; Ko=(h*h+h*y+(1-3*h)*y*y)/Kr; Kt=(h*h+2*h*y+(3-6*h)*y*y+6*y**3+9*y**4)/Kr
drdy=sp.diff(r,y); th=sp.sqrt(Kt/Kr)*drdy   # dtheta/dy (negative)
Z=sp.sqrt(r*r*sp.sqrt(Kr*Kt)); Zt=sp.diff(Z,y)/th; Ztt=sp.diff(Zt,y)/th
V=Ztt/Z+6*Ko/(r*r*Kt)
c=sp.sqrt(Kr/Kt); cp=sp.diff(c,y)/drdy; yp=1/drdy
G=-2*(1/c**2-1)/(c*r)-cp/c**2+3*(-2*y*(1/c**2-1)/(c*r)-2*y*cp/c**2+2*(y+r*yp)/(c*r))
beta=c*G/(2*Kr*Z)
Vf=sp.lambdify((y,h),abs(V)*(-th)*y); bf=sp.lambdify((y,h),beta*(-drdy)*y); b0=sp.lambdify((y,h),beta); rf=sp.lambdify((y,h),r)
import mpmath as mp
for hh in (1/3.,.1,1e-2,1e-3,1e-4,1e-6):
    hi=np.log(1e3); lo=np.log(1e-7*hh)
    pts=[np.log(hh),0]
    I=quad(lambda s:Vf(np.exp(s),hh),lo,hi,points=pts,limit=400)[0]
    J=quad(lambda s:bf(np.exp(s),hh),lo,hi,points=pts,limit=400)[0]
    r3=hh**(-2/3.)
    bs=[b0(v,hh) for v in np.geomspace(1e-6*hh,1e2,400)]
    print('h',hh,'int|V|',round(I,5),'int beta',J,'kappa=',J*8*3**.25/r3**1.25, 'min beta',min(bs),'N coeff: N/(a Om^2 r3 (r3/r34)^.25)=',J*3**.5/2/r3**1.25)
# small-r behaviour of beta
for v in (10,100,1000): print('beta/r small',b0(v,1e-3)/rf(v,1e-3))
