# Independent audit: solves the problem on a graded grid as a linear program (no contact formula, no Taylor coefficients).
# python3 audit_lp.py c s e n x1 l1 x2 l2 [R] : n points geometrically graded around each guessed summit x_j down to scale l_j, plus a uniform grid
import sys, numpy as np
from scipy.optimize import linprog
c, s, e = map(float, sys.argv[1:4]); n = int(sys.argv[4]); g = list(map(float, sys.argv[5:9])); t = 2*np.pi
R = float(sys.argv[9]) if len(sys.argv) > 9 else 0.3        # half range of the graded grids
def cl2(x):                      # sum sin(nx)/n^2 for x in (-2pi, 2pi), by reduction to |x|<=pi and the log-corrected Bernoulli series
    x = (x + np.pi) % t - np.pi; a = np.abs(x); r = np.zeros_like(a); m = a > 0; y = a[m]
    B = [1/6, 1/30, 1/42, 1/30, 5/66, 691/2730, 7/6, 3617/510, 43867/798, 174611/330, 854513/138, 236364091/2730, 8553103/6, 23749461029/870]
    v = y - y*np.log(y); f = 1.0
    for k, b in enumerate(B, 1):
        f *= (2*k - 1)*(2*k); v += b/(2*k*(2*k + 1)*f)*y**(2*k + 1)
    r[m] = v; return np.sign(x)*r
X = [np.linspace(0, t, 81)[:-1]]
for x0, l in ((g[0], g[1]), (g[2], g[3])):
    u = np.linspace(-np.arcsinh(R/l), np.arcsinh(R/l), n); X.append((x0 + l*np.sinh(u)) % t)
X = np.unique(np.concatenate(X)); X = X[np.concatenate(([True], np.diff(X) > 1e-13))]
b = np.cos(2*X) + c*np.cos(X) + s*np.sin(X); db = -2*np.sin(2*X) - c*np.sin(X) + s*np.cos(X)
A = b[None, :] - b[:, None] + e*2*cl2(X[:, None] - X[None, :])       # gap at row point = A mu >= 0
sc = 1/np.maximum(np.abs(A).max(1), 1e-300)
out = []
for sg in (1, -1):
    r = linprog(sg*db, A_ub=-A*sc[:, None], b_ub=np.full(len(X), 1e-12), A_eq=np.ones((1, len(X))), b_eq=[1], bounds=(0, None), method='highs')
    out.append(sg*r.fun if r.status == 0 else float('nan'))
print('c=%s e=%s nodes %d  D range of the discrete problem: %.8g .. %.8g' % (sys.argv[1], sys.argv[3], len(X), *out))
