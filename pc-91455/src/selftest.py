"""kernel functions of verify.py against mpmath with 50 digits, on random and extreme arguments.
run from inside out/: python3 -I src/selftest.py"""
import importlib.util, sys, numpy as np, mpmath as mp
sp = importlib.util.spec_from_file_location('v', 'verify.py'); v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
mp.mp.dps = 50; rng = np.random.default_rng(5); M = mp.mpf; worst = {}
def g(z): return M(1) if z == 0 else ((z / 2) / mp.sinh(z / 2)) ** 2
def B(b, t): return t if b == 0 else b / mp.expm1(b / t)
def put(n, a, b, abs_=None):
    d = abs(M(float(a)) - b) / (abs(b) if abs_ is None else abs_); worst[n] = max(worst.get(n, 0), d)
for i in range(4000):
    t = float(rng.uniform(.03, 1)); k = float(rng.uniform(.4, 1)); b = float(np.exp(rng.uniform(np.log(1e-6), np.log(3000)))) if i % 10 else [0., 1e-9, 1e-4, 1e-3, 5000.][i // 10 % 5]
    z = b / t; T, K, bb = M(t), M(k), M(b); Z = bb / T
    put('zq', v.zq(np.float64(z)), M(1) if z == 0 else M(z) / -mp.expm1(-M(z))); 
    if z > 0: put('c2m', v.c2m(np.float64(z)), M(z) * mp.coth(M(z) / 2) - 2)
    r = g(Z) / g(bb / K)
    if 1e-290 < r < 1e290: put('gr', v.gr(np.float64(t), b, k), r); put('BB', v.BB(np.float64(t), b, k), B(bb, T) / g(bb / K))
    if z < 600: put('ggp', v.ggp(np.float64(z)), g(M(z)))
    b2 = float(rng.uniform(0, 1.4)) if i % 7 else 0.; Q = lambda x: -1 / (12 * x) if b2 == 0 else -(mp.diff(lambda w: B(mp.sqrt(w), x), M(b2) ** 2) + 1 / (4 * M(b2)))
    if i % 8 == 0: q = Q(T); put('qhat', v.qhat(np.float64(t), b2), q)
    if i % 8 == 0 and z < 600:
        h = M(1) / 12 if z == 0 else g(M(z)) * (M(z) * mp.coth(M(z) / 2) - 2) / (2 * M(z) ** 2); hv = M(float(v.hh(np.float64(z)))); worst['hh too low by'] = max(worst.get('hh too low by', 0), (h - hv) / h)
print('largest relative errors:', {n: mp.nstr(x, 3) for n, x in worst.items()})
sys.exit(0 if all(x < 2e-12 for x in worst.values()) else 1)
