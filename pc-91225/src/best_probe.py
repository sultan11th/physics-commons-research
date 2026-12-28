"""Search for good spin-4 probes: maximise the smallest of S_a = (sum_m sqrt p_a(m))^2/9 over a = x,y,z. A search, not a proof."""
import sys, os, numpy as np
from scipy.optimize import minimize
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sos2 import kraw
C=kraw(9); ph=(-1j)**np.arange(9); A=[np.eye(9),C,C*ph]
rng=np.random.default_rng(int(sys.argv[1])); best=None
def S(v):
    v=v/np.linalg.norm(v); return np.array([np.abs(M@v).sum()**2/9 for M in A])
def f(x,b):
    v=x[:9]+1j*x[9:]; n=np.linalg.norm(v); v=v/n; s=[];g=[]
    for M in A:
        a=M@v; m=np.abs(a)+1e-300; t=m.sum(); s.append(1-t*t/9); h=-(2*t/9)*(M.conj().T@(a/m)); h=h-v*np.real(np.vdot(v,h)); g.append(h/n)
    s=np.array(s); w=np.exp(b*(s-s.max())); F=s.max()+np.log(w.sum()/3)/b; w/=w.sum(); G=sum(wi*gi for wi,gi in zip(w,g))
    return F,np.r_[G.real,G.imag]
import time; T=time.time(); n=0
while time.time()-T<45:
    x=rng.normal(size=18); n+=1
    for b in (30,1e3,3e4,1e6): x=minimize(f,x,args=(b,),jac=True,method='L-BFGS-B',options=dict(maxiter=600,ftol=1e-15,gtol=1e-11)).x
    v=x[:9]+1j*x[9:]; m=S(v).min()
    if best is None or m>best[0]: best=(m,v/np.linalg.norm(v),S(v))
print('starts',n,'best min success %.8f error %.8f'%(best[0],1-best[0]),best[2]); print(np.round(np.abs(best[1])*3,5).tolist(),np.round(np.angle(best[1]*np.conj(best[1][4])),6).tolist())
