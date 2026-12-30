# Float only: maximum of tr G and of lambda_max(G) over convex Dziobek shapes for one exponent a.
import os
import sys
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from maxG import shape, G

np.seterr(all="ignore")
a = float(sys.argv[1])
s = a + 2
rng = np.random.default_rng(3)
pts = np.concatenate([rng.uniform(-c, c, (30000, 3)) for c in (3, 8, 15)])
q, l = shape(pts[:, 0], pts[:, 1], pts[:, 2], s)
keep = np.isfinite(q).all((1, 2))
pts, q = pts[keep], q[keep]
A = lambda i, j, k: (q[:, j, 0] - q[:, i, 0]) * (q[:, k, 1] - q[:, i, 1]) - (q[:, j, 1] - q[:, i, 1]) * (q[:, k, 0] - q[:, i, 0])
good = np.min([A(0, 1, 2), A(1, 2, 3), A(2, 3, 0), A(3, 0, 1)], axis=0) > 1e-4
pts, q = pts[good], q[good]
lam, tr, _ = G(q, s)
out = []
for name, val, idx in (("trace", tr, 1), ("lambda", lam, 0)):
    best = (-1, None)
    for i in np.argsort(-np.nan_to_num(val))[:3]:
        def f(y):
            qq, _ = shape(y[:1], y[1:2], y[2:3], s)
            try:
                r = G(qq, s)
            except np.linalg.LinAlgError:
                return 0.0
            return -r[idx][0] if np.abs(r[2]).min() > 1e-4 else 0.0
        r = minimize(f, pts[i], method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-9, maxiter=800))
        if -r.fun > best[0]:
            L = [round(float(v[0]), 4) for v in shape(r.x[:1], r.x[1:2], r.x[2:3], s)[1]]
            best = (-r.fun, L)
    out.append("%s %.5f at r12,r14,r34,r23,r13,r24=%s" % (name, best[0], best[1]))
print("a=%g" % a, " | ".join(out))
