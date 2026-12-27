"""Largest h/s^3 at which an imaginary crossing exists near the first tip node, at given drag 2*Gamma*l = G."""
import sys, numpy as np
sys.path.insert(0,sys.argv[1])
from lab import F
from scipy.optimize import brentq
tau=brentq(lambda t:np.cos(t)-np.sin(t)+np.exp(-t),1,1.1); ls=np.sqrt(3)*np.exp(-tau)/2/np.sin(tau)/tau**3
def undamped(j):
    f=lambda k:F(1j*k*k,1.,.1,.01,0.)[0].real
    c=(j-.5)*np.pi; return brentq(f,c-.6,c+.6,xtol=1e-14)
def solve(s,G,k,h):
    for it in range(60):
        f=lambda k,h:F(1j*k*k,1.,s,h,G*k)[0]
        dk=1e-6*k; dh=1e-6*h
        f0=f(k,h); a=(f(k+dk,h)-f(k-dk,h))/2/dk; b=(f(k,h+dh)-f(k,h-dh))/2/dh
        J=np.array([[a.real,b.real],[a.imag,b.imag]])
        try: d=np.linalg.solve(J,-np.array([f0.real,f0.imag]))
        except Exception: return None
        d[1]=np.clip(d[1],-.3*h,.3*h); d[0]=np.clip(d[0],-.2,.2)
        k+=d[0];h+=d[1]
        if abs(d[1])<1e-9*h and abs(d[0])<1e-10*k: return k,h
    return None
print('lambda_*',ls)
for j in (5,9,17,33):
    k0=undamped(j)
    for G in (1e-3,.1,1.,10.,100.):
        best=None
        for sg in np.linspace(-1.5,1.5,61):
            s=(tau+sg/k0**2)/k0
            r=solve(s,G,k0,.8*ls*s**3)
            if r and abs(r[0]-k0)<.5 and r[1]>0:
                v=r[1]/s**3
                if best is None or v>best[0]: best=(v,sg,r[0]-k0)
        print(j,'k0=%.4f'%k0,'G=%g'%G,best,flush=True)
