import sys; sys.path.insert(0,sys.argv[1])
from tc import *
def R(v,r34,r3,rob=None,F=1.):   # lengths in units of a
    h=(r3/r34)**-1.5; r42=r3**1.5*r34**.5
    return 675/256/r42*v**-4*T(2*v*r34,h,robin=None if rob is None else rob/r34)*F
k3,k4,v0=1.70e5,1.35e9,.2
def par(k3,k4,v):
    A,B,S=2*k3,2*k4,v*2**.5/3/np.pi**.5; E0=(S/B)**(1/3.); return B*E0/A/2,(A*S)**(1/3.)/2   # in units of rbar
print('reading K: r34,r3 (units a)',par(k3,k4,v0),'crossing',par(k3,k4,v0)[0]*2**(-1/3.))
a34,a3=par(k3,k4,v0)
# reading F: crossing at 1.67 a , linear=nonlinear at 20 a : y=1/A.. 
c34=1.67*2**(1/3.); 
# y+Ay^2=.. at r=20: A y~1 -> S A/r^3=2 -> r3=20/2^(1/3)
c3=20*2**(-1/3.)
def fit(f,vs): return np.polyfit(np.log(vs),np.log([f(v) for v in vs]),1)[0]
for lo,hi in ((.05,.1),(.07,.14),(.1,.2),(.143,.286),(.1,.3),(.2,.3)):
    vs=np.geomspace(lo,hi,7); o=[]
    for (p,q) in ((a34,a3),(c34,c3)):
        for rob in (None,25.):
            o.append(fit(lambda v:R(v,p,q,rob),vs))                       # r34, r3 fixed
            o.append(fit(lambda v:R(v,p*(v/v0)**(1/3.),q*(v/v0)**(1/3.),rob),vs))  # kappas fixed: S~v
            o.append(fit(lambda v:R(v,p*(v/v0)**(2/3.),q*(v/v0)**(2/3.),rob),vs))  # Lambdas fixed
    print(lo,hi,np.round(o,2))
print('cubic test: local slopes of T'); 
print('R at .2',R(.2,a34,a3),R(.2,c34,c3),R(.2,a34,a3,25.),R(.2,c34,c3,25.))
for (p,q) in ((a34,a3),(c34,c3)): print('N sim', .18*.04*q*(q/p)**.25)
