# Independent test, no formula of the proof used: S(B)-S(E) from output matrices on a grid of the half disc,
# lower convex envelope by linear programming at many averages, compared with the proposed value.
# usage: envelope_lp.py SEED COUNT
import sys, math, numpy as np
from scipy.optimize import linprog, minimize_scalar
rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2])
def Hv(ev): ev = np.clip(ev, 1e-300, 1); return -(ev*np.log2(ev)).sum(-1)
def f(x, z, p, q):
    r = np.zeros(x.shape+(2, 2)); r[..., 0, 0] = (1+z)/2; r[..., 1, 1] = (1-z)/2; r[..., 0, 1] = r[..., 1, 0] = x/2
    Zr = r*np.array([[1, -1], [-1, 1]]); B = (1-p)*r+p*Zr
    f0 = np.array([math.sqrt(1-p), math.sqrt(p)]); f1 = f0*[1, -1]
    E = r[..., 0, 0, None, None]*np.outer(f0, f0)+r[..., 1, 1, None, None]*np.outer(f1, f1)
    e = np.linalg.eigvalsh
    return (1-q)*(Hv(e(B))-Hv(e(E)))-q*Hv(e(r))
g = np.r_[np.linspace(0, .9, 31), 1-np.geomspace(.09, 1e-6, 14), 1.0]; th = np.linspace(-math.pi, math.pi, 73)
X = np.r_[0, np.outer(g[1:], np.cos(th[:-1])).ravel()]; Zc = np.r_[0, np.outer(g[1:], np.sin(th[:-1])).ravel()]
worst = -9; arg = None; rel = -9
for _ in range(N):
    a2 = rng.random()**rng.choice([1, 2, .3]); a = math.sqrt(a2); p = (1-a)/2; b = 1-a2
    kap = (math.atanh(a)/a-1)/a2; eta = kap*rng.random()**rng.choice([.3, 1, 2]); tau = a2-eta*a2*b; q = tau/(1+tau)
    F = f(X, Zc, p, q); h = lambda s: f(np.array(s), np.array(0.), p, q)
    gr = np.linspace(0, 1, 2001); v = h(gr); i = v.argmin(); m = minimize_scalar(lambda s: float(h(s)), bounds=(gr[max(i-1, 0)], gr[min(i+1, 2000)]), method='bounded', options=dict(xatol=1e-12)).fun
    D = float(h(0.))-min(m, v.min())
    for _ in range(40):
        z0 = rng.random()**rng.choice([1, .3]); r0 = math.sqrt(1-z0*z0)*rng.random()**rng.choice([1, 3]) if rng.random() < .7 else 0.
        s = linprog(F, A_eq=np.array([np.ones_like(X), X, Zc]), b_eq=[1, r0, z0], bounds=(0, None), method='highs')
        if s.status != 0: continue
        gap = float(f(np.array(r0), np.array(z0), p, q))-s.fun
        if gap-D > worst: worst = gap-D; arg = (p, q, r0, z0, D)
        rel = max(rel, gap/D)
print('seed', sys.argv[1], 'max(gap-D) = %.3e' % worst, 'max gap/D = %.6f' % rel, arg)
