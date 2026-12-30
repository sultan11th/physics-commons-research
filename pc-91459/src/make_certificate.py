# Floating-point search for the trial pairs. Writes certificate.json (integers over 2^bits). No rigour needed here.
# usage: python3 -I make_certificate.py SRC_DIR OUT_FILE
import sys, json; sys.path.insert(0,sys.argv[1])
import numpy as np
from explore import solve, leg01
from numpy.polynomial import legendre as Lg
bits=44
def layer(T,n):
    g,w=Lg.leggauss(4*n); t=(g+1)/2*T; W=w*T/2
    V,D=leg01(n,(g+1)/2,T); Vw=t[:,None]*V; Dw=V+t[:,None]*D
    V1,_=leg01(n,np.array([1.]),T)
    fit=lambda F,v:np.linalg.lstsq(F,v,rcond=None)[0]
    U=np.sqrt(.6+(t+.35)**2); R=.9*np.exp(-.8*t-.4*t*t); cz=fit(V,U+R); cw=fit(Vw,U-R)
    Kz=D.T@(W[:,None]*D);Kw=Dw.T@(W[:,None]*Dw); b=np.r_[.5*V1[0],.5*T*V1[0]]
    for it in range(50):
        z=V@cz;y=Vw@cw;P=z*z-y*y
        gr=np.r_[.5*Kz@cz+V.T@(W*P*z)/8,.5*Kw@cw-Vw.T@(W*P*y)/8]-b
        H=np.block([[.5*Kz+V.T@((W*(3*z*z-y*y)/8)[:,None]*V),-V.T@((W*z*y/4)[:,None]*Vw)],[-Vw.T@((W*z*y/4)[:,None]*V),.5*Kw+Vw.T@((W*(3*y*y-z*z)/8)[:,None]*Vw)]])
        d=-np.linalg.solve(H,gr); cz+=d[:n];cw+=d[n:]
        if abs(d).max()<1e-14: break
    print('layer steps',it,'trace',(V.T*0).sum()+0.5*Lg.legval(-1.,cz))
    return cz,cw
q=lambda A:[[int(round(float(v)*2**bits)) for v in r] for r in np.atleast_2d(A)]
T,n=5,26
a,b=layer(T,n)
out={'bits':bits,'layer':{'T':T,'z':q(a)[0],'w':q(b)[0]},'boxes':[]}
for N,nx,ny in ((4,16,14),(6,24,20)):
    cz,cw,m=solve(N,N,nx,ny); out['boxes'].append({'N':N,'z':q(cz),'w':q(cw)})
json.dump(out,open(sys.argv[2],'w'),separators=(',',':'))
