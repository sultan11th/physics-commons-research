# Independent test: minimize the sampled surface maximum of a real harmonic polynomial of degree <= 2m-1 with value 1 at a given ball point.
# Linear program over the full real basis E_klb. It uses none of the transform or of the construction. Usage: lp_test.py EPS m1,m2,...
import sys, numpy as np
from math import factorial
from scipy.optimize import linprog
from scipy.integrate import quad
eps = float(sys.argv[1]); s = .4; c = np.sqrt(.84)
def lapl(g, k):
    d = np.polynomial.polynomial.polyder(g) if len(g) > 1 else np.zeros(1); dd = np.polynomial.polynomial.polyder(d) if len(d) > 1 else np.zeros(1)
    return np.polynomial.polynomial.polyadd(2*(k+1)*d, np.polynomial.polynomial.polymul([1, 2], dd))
def basis(m, x, y, u, z, e):            # columns eps^(-l-b) E_klb at points with u=e*U, z=e*Z given scaled (U,Z)
    cols = []
    for k in range(2*m):
        ang = (x+1j*y)**k
        for b in (0, 1):
            for l in range(m):
                if 2*l+k+b > 2*m-1: continue
                g = np.zeros(l+1); g[l] = 1; t = 0; n = 0
                while np.any(g):
                    t = t+(-1)**n*sum(co*u**i*z**(2*n+b)*e**(i+2*n-l) for i, co in enumerate(g) if co)/factorial(2*n+b); g = lapl(g, k); n += 1
                cols.append((t*ang).real)
                if k: cols.append((t*ang).imag)
    return np.array(cols).T
for m in map(int, sys.argv[2].split(',')):
    n = 6*m; a, b = [v.ravel() for v in np.meshgrid(2*np.pi*np.arange(n)/n, 2*np.pi*(np.arange(n)+.5)/n, indexing='ij')]
    x = np.cos(a)+eps*np.cos(b); y = np.sin(a)+eps*c*np.sin(b); U = np.cos(a)*np.cos(b)+c*np.sin(a)*np.sin(b)+eps*(np.cos(b)**2+c*c*np.sin(b)**2)/2
    A = basis(m, x, y, U, s*np.sin(b), eps); N = A.shape[1]; rng = np.random.default_rng(1); best = []
    pts = [(0., 0., 1.)]+[tuple(v/np.linalg.norm(v)) for v in rng.normal(size=(3, 3))]
    for p in pts:                        # ball point in unscaled variables, functional divided by eps^-m
        q = basis(m, np.array([p[0]]), np.array([p[1]]), np.array([(p[0]**2+p[1]**2-1)/2]), np.array([p[2]]), 1.)[0]
        w = []
        for k in range(2*m):
            for bb in (0, 1):
                for l in range(m):
                    if 2*l+k+bb <= 2*m-1: w += [eps**(m-l-bb)]*(2 if k else 1)
        r = linprog(-q*np.array(w), A_ub=np.vstack([A, -A]), b_ub=np.ones(2*len(a)), bounds=[(None, None)]*N, method='highs')
        best.append(1/(-r.fun) if r.status == 0 else np.nan)
    D = quad(lambda t: (2-t*t)**(m-1), 0, 1)[0]; Cm = (1.4**m-.6**m)/(2*m*D)
    print(f"eps {eps} m {m}: min sampled max / eps^m / C_m = pole {best[0]/Cm:.5f}, random sphere points {' '.join('%.3f'%(v/Cm) for v in best[1:])}; C_m^(1/m) {Cm**(1/m):.4f}", flush=True)
