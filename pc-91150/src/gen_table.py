"""Finds the feasible points and the bounds stored in table.json (search, not part of the proof)."""
import sys, os, json, math, importlib.util
import numpy as np
from scipy.optimize import minimize
here = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('construct', os.path.join(here, 'construct.py')); con = importlib.util.module_from_spec(sp); sp.loader.exec_module(con)
con.mp.dps = 30
a = np.array([float(v) for v in con.Half(60).a]); N = len(a)
D = lambda x: x**4*(11*x**3+77*x*x+217*x+175)/210
G = lambda s: D(s*s-1)/s**6*729/D(8.)
C = (6*3**.5)**(1/3); K = 1024*C/(9*(2*D(8.))**(2/3)); k0 = 729*K/1024
def rho(c, s, q):
    """largest rho for given s,q by bisection"""
    lo, hi = .5, 1.5874
    for _ in range(60):
        m = (lo+hi)/2; r1 = 2*(3*k0*m)**.25*c**(-1/6)*(3-s)/(2**.5+np.interp(q-1, np.arange(N), a))
        if r1 < 1 and q*r1 < 1 and m**1.5*((1-r1)**-1.5+G(s)*(1-q*r1)**-1.5) <= 2: lo = m
        else: hi = m
    return lo, r1
out = []
for c in sys.argv[1:]:
    best = max((rho(float(c), s, q)[0], s, q) for s in np.linspace(2**.5+1e-9, 3, 60) for q in np.linspace(1, 45, 89))
    f = lambda v: -rho(float(c), min(max(v[0], 2**.5+1e-9), 3), min(max(v[1], 1), 49))[0]
    r = minimize(f, best[1:], method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-12))
    s, q = min(max(r.x[0], 2**.5+1e-9), 3), min(max(r.x[1], 1), 49); s = round(s, 7)+(1e-7 if s < 1.4142137 else 0); q = round(q, 6)
    v, r1 = rho(float(c), s, q)
    lo = math.floor(v*1e4-.01)/1e4; r1 = rho(float(c), s, q)[1]
    # r1 slightly above the load needed at the rounded-down value
    r1 = 2*(3*k0*lo)**.25*float(c)**(-1/6)*(3-s)/(2**.5+np.interp(q-1, np.arange(N), a))*(1+1e-9)
    out.append([c, '%.4f' % lo, '%.4f' % (lo+.0003), '%.8f' % s, '%.12f' % r1, '%.6f' % q])
    print(out[-1], 'x1', s*s-1, 'rho', v)
json.dump(out, open(os.path.join(here, '..', 'table.json'), 'w'), indent=0)
