#!/usr/bin/env python3
"""Floating-point test of the final statements with code that shares nothing with verify.py (angular momentum matrices,
partial trace over qubits).  usage: python3 independent_test.py   (numpy, scipy)"""
import numpy as np
from itertools import product
from math import comb, sqrt
from multiprocessing import Pool
from scipy.optimize import least_squares, minimize
j = 4.5
m = j - np.arange(10)
Jz = np.diag(m).astype(complex)
Jp = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1).astype(complex)
Jx, Jy = (Jp + Jp.T) / 2, (Jp - Jp.T) / 2j
DIR = np.random.default_rng(0).normal(size=(24, 3)); DIR /= np.linalg.norm(DIR, axis=1)[:, None]
OPS = [[np.linalg.matrix_power(n[0] * Jx + n[1] * Jy + n[2] * Jz, k) for n in DIR] for k in (1, 2, 3)]
def state(x):
    p = x[:10] + 1j * x[10:]
    return p / np.linalg.norm(p)
def spread(p, k):
    v = np.array([(p.conj() @ O @ p).real for O in OPS[k - 1]])
    return v - v.mean()
# full 2^9 vector, partial trace onto three qubits
IDX = np.array([sum(b) for b in product((0, 1), repeat=9)]); W = np.array([1 / sqrt(comb(9, k)) for k in IDX])
def A3(p):
    v = (p[IDX] * W).reshape(8, 64)
    r = v @ v.conj().T
    return 4 / 3 * (1 - np.trace(r @ r).real)
def job(seed):
    rng = np.random.default_rng(seed)
    a = A3(state(rng.normal(size=20)))
    q = minimize(lambda x: -A3(state(x)), rng.normal(size=20), tol=1e-13)
    s = least_squares(lambda x: np.concatenate([spread(state(x), 1), spread(state(x), 2), [np.linalg.norm(x) - 1]]), rng.normal(size=20), xtol=1e-15, ftol=1e-15, gtol=1e-15)
    t = least_squares(lambda x: np.concatenate([spread(state(x), k) for k in (1, 2, 3)]), rng.normal(size=20))
    return a, -q.fun, A3(state(s.x)) if s.cost < 1e-22 else np.nan, t.cost
if __name__ == "__main__":
    with Pool(12) as pool:
        R = np.array(pool.map(job, range(240), chunksize=4))
    B2, B4 = (11623 + 40 * sqrt(42)) / 11907, 0.99808534
    psi = np.zeros(10, complex); psi[0] = psi[9] = 6 ** -.5; psi[3] = psi[6] = -3 ** -.5
    print("Psi_-: moment spreads k=1,2,3", ["%.1e" % abs(spread(psi, k)).max() for k in (1, 2, 3)], "A_3 %.12f, formula %.12f" % (A3(psi), B2))
    e = np.zeros(10, complex); e[9] = sqrt(13) / 8; e[5] = np.exp(.7j) * sqrt(15 / 32); e[1] = -sqrt(21) / 8
    print("Eq. (65): spreads", ["%.1e" % abs(spread(e, k)).max() for k in (1, 2, 3)], "A_3 %.12f, 2347/2352 = %.12f" % (A3(e), 2347 / 2352))
    print("random states: max A_3 %.8f" % R[:, 0].max(), "| maximised over all states: %.12f (bound %.8f)" % (R[:, 1].max(), B4))
    o = R[:, 2][~np.isnan(R[:, 2])]
    print("random order-2 states: %d found, max A_3 %.10f (bound %.10f)" % (len(o), o.max(), B2))
    print("search for order 3: smallest residual %.3e in 240 starts" % R[:, 3].min())
    assert R[:, :2].max() < B4 and o.max() <= B2 + 1e-12 and R[:, 3].min() > 1e-4
    print("all statements consistent")
