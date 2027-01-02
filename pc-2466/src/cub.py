import sys; sys.path.insert(0,sys.argv[1])
from tc import *
from math import pi
c7=25*3**4.25*pi**1.5/1024/gamma(2.25)**2
def Rc(v,rv,rob=None):  # rv in units rbar (eq 14); cubic only through r34 -> 0
    r3=rv/(18*pi/16)**(1/3.); r34=1e-4; h=(r3/r34)**-1.5
    t=T(2*v*r34,h,robin=None if rob is None else rob/r34)/(C2*(v*r34)**1.5)
    return c7/v/(v*rv)**1.5*t,t
print('c7',c7)
print('outgoing      P2/PKG  Om rt=pi/n:',[(n,round(Rc(2*pi/n,25)[0],3),round(Rc(2*pi/n,25)[1],3)) for n in (22,25,30,33,38,44)])
print('with boundary 30a:',[(n,round(Rc(2*pi/n,25,30.)[0],3)) for n in (22,25,30,33,38,44)])
print('table: 22:.6 25:.8 30:1.3 33:1.6')
vs=2*pi/np.array([22,25,30,33,38,44]); 
for rob in (None,30.): print('slope',np.polyfit(np.log(vs),np.log([Rc(v,25,rob)[0] for v in vs]),1)[0])
print('rv scan',[(k,round(Rc(2*pi/22,k/2)[0],3)) for k in (27,31,34,39,44,50)],'table 1.4 1.2 1.0 .9 .7 .6')
rv=np.array([50,44,39,34,31,27.]); print(np.polyfit(np.log(rv),np.log([Rc(2*pi/22,k/2)[0] for k in rv]),1)[0])
