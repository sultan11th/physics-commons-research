"""Search for good designs with K = 2, 3, 4 atoms (best found, not proved optimal).
Run from out/: python3 -I src/best_designs.py runs/best_designs.txt"""
import sys, os
import numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from verify import states


def J(a, t):
    s = 0.
    for k, c in states(a, t):
        s += (c @ np.exp(-k * (t + 1)) / (2 * k)) ** 2
    return s


def design(p, m, K):
    w = np.exp(p[:K] - p[:K].max())
    return m * w / w.sum(), np.r_[0, np.cumsum(np.exp(p[K:]))]


def run(x):
    m, K, seed = x
    rng = np.random.default_rng(seed)
    f = lambda p: -J(*design(np.clip(p, -9, 4), m, K))
    p = np.r_[np.sort(rng.normal(0, 1.2, K)), np.sort(rng.normal(np.log(3 / np.sqrt(m)), 1., K - 1))]
    if seed % 2:
        p[:K] = rng.permutation(p[:K])
    r = minimize(f, p, method='Nelder-Mead', options=dict(maxiter=700, xatol=1e-7, fatol=1e-13))
    return m, K, -r.fun, *design(np.clip(r.x, -9, 4), m, K)


if __name__ == '__main__':
    ms = (3, 4, 10, 12, 16, 40, 80)
    jobs = [(m, K, s) for m in ms for K in (2, 3, 4) for s in range(12)]
    with Pool(12) as P:
        R = P.map(run, jobs, chunksize=3)
    with open(sys.argv[1], 'w') as fh:
        for m in ms:
            for K in (2, 3, 4):
                b = max((r for r in R if r[:2] == (m, K)), key=lambda r: r[2])
                print(f"m={m} K={K} J={b[2]:.7f} eJ={np.e*b[2]:.6f} a={np.round(b[3],5).tolist()} t={np.round(b[4],5).tolist()}", file=fh)
