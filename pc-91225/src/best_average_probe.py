"""Search for a spin-4 probe with the largest mean of S_x, S_y, S_z. A search, not a proof. usage: best_average_probe.py seed seconds"""
import sys, os, time, numpy as np
from scipy.optimize import minimize
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sos2 import kraw
C=kraw(9); A=[np.eye(9),C,C*(-1j)**np.arange(9)]
def f(x):
    v=x[:9]+1j*x[9:]; n=np.linalg.norm(v); v=v/n; F=1.; G=0
    for M in A:
        a=M@v; m=np.abs(a)+1e-300; t=m.sum(); F-=t*t/27; h=-(2*t/27)*(M.conj().T@(a/m)); G=G+h-v*np.real(np.vdot(v,h))
    return F,np.r_[G.real,G.imag]/n
rng=np.random.default_rng(int(sys.argv[1])); T=time.time(); b=9; n=hits=0
while time.time()-T<float(sys.argv[2]):
    r=minimize(f,rng.normal(size=18),jac=True,method='L-BFGS-B',options=dict(maxiter=2000,ftol=1e-15,gtol=1e-11)); n+=1
    if r.fun<b-1e-8: b=r.fun; x=r.x; hits=1
    elif r.fun<b+1e-8: hits+=1
v=x[:9]+1j*x[9:]; v=v/np.linalg.norm(v)*3; v*=np.exp(-1j*np.angle(v[4]))
print('starts',n,'hits',hits,'smallest average error found %.9f'%b); print([["%.6f"%z.real,"%.6f"%z.imag] for z in v])
