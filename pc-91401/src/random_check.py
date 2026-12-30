"""Floating-point check of the final statement on random parameters. Shares no code with verify.py (adaptive scipy quadrature).
Run: python3 -I random_check.py     A test, not part of the proof."""
import numpy as np
from scipy.integrate import quad
rng = np.random.default_rng(7); PS = (5-17**.5)/2; worst = 9e9; n = 0; near = 9e9
def avg(f): return quad(f, 0, np.pi, epsabs=1e-13, epsrel=1e-13, limit=400)[0]/np.pi
for i in range(6000):
    t = [rng.uniform(.05, 1), rng.uniform(.9, .99999), 10**rng.uniform(-1.3, -.7)][i % 3]
    lo = max((1+t)/(3-t), PS-.02); p = lo+(1-lo)*rng.uniform(1e-6, 1)**[1, 3, 2][i % 3 if i % 2 else 0]
    V = lambda s: 3*p-1-p*t*t+2*(1-p)*s-s*s
    Z = avg(lambda y: (1-t*np.cos(y))/np.sqrt(V(t*np.cos(y)))); M = avg(lambda y: (p+t*np.cos(y))*(1-t*np.cos(y))/np.sqrt(V(t*np.cos(y))))/Z
    B2 = M*M/((1-p)*(p-t*t)); Phi = Z*Z*(2*B2-1)/(1+B2)
    if B2 >= (17**.5-1)/4:
        n += 1; q = (Phi-1)/t**4
        if q < worst: worst = q; arg = (p, t, B2**.5)
print('pairs with B >= b*: %d, smallest (A^2/A_lin^2-1)/t^4 = %.4f at p=%.5f t=%.5f b=%.4f (theorem: above 0.5)' % ((n, worst)+arg))
