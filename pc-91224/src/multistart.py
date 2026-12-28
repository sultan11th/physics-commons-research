"""Independent search (floating point, not part of the proof): shortest common recovery among piecewise constant controls.
Arguments: seed, number of starts. Variables: arc lengths and intensities of 7 arcs. Minimise T with S_r(T)=1 for both modes."""
import sys
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize
seed, n = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(seed)
R, X, K = (1., 4 / 15), .5529, 7


def ends(p):
    out = []
    for r in R:
        M = np.array([[1, r * X], [0, 1.]])
        for h, u in zip(p[:K], p[K:]):
            w = np.sqrt(max(u, 0) + 1e-14)
            c, s = np.cos(w * r * h), np.sin(w * r * h)
            M = np.array([[c, s / w], [-w * s, c]]) @ M
        S = M @ M.T
        out += [(S[0, 0] - S[1, 1]) / 2, S[0, 1]]
    return np.array(out)


best = []
for it in range(n):
    p0 = np.concatenate([rng.dirichlet(np.ones(K)) * rng.uniform(1.5, 4), rng.choice([0., 4., rng.uniform(0, 4)], K)])
    q = minimize(lambda p: p[:K].sum(), p0, jac=lambda p: np.r_[np.ones(K), np.zeros(K)], constraints={'type': 'eq', 'fun': ends},
                 bounds=[(0, 4)] * (2 * K), method='SLSQP', options=dict(maxiter=300, ftol=1e-13))
    if np.abs(ends(q.x)).max() < 1e-9:
        p = q.x
        chk = max(np.abs((lambda M: M @ M.T - np.eye(2))(np.linalg.multi_dot([expm(r * h * np.array([[0, 1], [-u, 0]])) for h, u in zip(p[:K][::-1], p[K:][::-1])] + [np.array([[1, r * X], [0, 1.]])]))).max() for r in R)
        best.append((p[:K].sum(), chk))
best.sort()
print('seed', seed, 'starts', n, 'recoveries', len(best), 'smallest T', ['%.10f (residual %.0e)' % b for b in best[:2]], 'below T*-1e-8:', sum(b[0] < 2.392897846256 - 1e-8 for b in best))
