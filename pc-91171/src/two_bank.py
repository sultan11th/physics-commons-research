"""Gap of the earlier two-bank device (Zhang and Cui) with n=2m probes, bridge band centred at b=c0 with half-width h, both optimized.
K=(2 M^-1 + N^-1)^-1 with M the moment matrix of the complement of I and N = m times that of the bridge band."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from device import *
from scipy.optimize import minimize
V=1.8654;s=opt_s(V);z=V+s;b1,b2=(2-R8)*s,(2+R8)*s;wb=lambda b:w(b+z)
mm=lambda lo,hi:np.array([[cint(lambda b:b**(i+j)*wb(b),lo,hi,200) for j in (0,1)] for i in (0,1)])
M=mm(-70,b1)+mm(b2,b2+60);D=mm(b1,b2);B=Bval(V,s);x=np.array([s,1.]);one=np.array([1.,0])
def gap(m,c,h):
    if c-h<b1 or c+h>b2: return 1.
    K=np.linalg.inv(2*np.linalg.inv(M)+np.linalg.inv(m*mm(c-h,c+h)));return B-V*one@(D+K)@x
for n in map(int,sys.argv[1:]):
    m=n//2;r=min((minimize(lambda p:gap(m,p[0],np.exp(p[1])),[c,np.log(t/np.sqrt(m))],method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-12)) for c in (0,-.3) for t in (2,5)),key=lambda r:r.fun)
    print('n=%d two-bank gap %.4e centre %.3f half-width %.4f'%(n,r.fun,r.x[0],np.exp(r.x[1])))
