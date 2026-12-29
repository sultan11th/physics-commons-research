"""Search for a state with small (H-H_min)/T^2 (search tool, not part of the proof). Usage: python3 -I witness.py SEED"""
import sys, os, time; seed = int(sys.argv[1]); d = os.path.dirname(os.path.abspath(__file__)); sys.argv = ['x', 'x', '0', '1']; sys.path.insert(0, d)
import numpy as np, search as S
from scipy.optimize import minimize
def f(v):
    y = v[:4]+1j*v[4:]; return (S.H(y)-S.HMIN)/max(1e-6, 1-(np.abs(S.ORB.conj()@y)**2).max()/np.vdot(y, y).real)
rng = np.random.default_rng(seed); b = None; t0 = time.time()
while time.time()-t0 < 20:
    r = minimize(f, rng.normal(size=8), method='BFGS'); r = minimize(f, r.x, method='Nelder-Mead', options={'maxiter': 2500})
    if r.fun > .01 and (b is None or r.fun < b.fun): b = r
y = b.x[:4]+1j*b.x[4:]; k = np.argmax(abs(y)); y *= abs(y[k])/y[k]; y /= np.linalg.norm(y)
print(b.fun, [(int(round(t.real*1e6)), int(round(t.imag*1e6))) for t in y])
