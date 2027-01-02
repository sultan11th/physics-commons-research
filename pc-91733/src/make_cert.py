# Writes cert_eps.json: for k=1..4 and an explicit eps, functionals nu_M on forms in x of degree M=6k-1+n (n odd, n<=2k-1)
# that vanish on grad F_eps . v for deg v = n and are positive definite on squares. numpy and mpmath, no search.
# Stored: the values on the non-pivot monomials, as integers over 10^40, and the pivot monomials. The checker solves for the pivot values exactly.
import json, sys, os
import numpy as np, mpmath as mp
from fractions import Fraction as Fr
mp.mp.dps = 70
here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here, '..', 'verify.py')).read().split('\n# MAIN\n')[0])
EPS = {1: 10 ** 3, 2: 10 ** 5, 3: 10 ** 8, 4: 10 ** 11}
q = lambda x: mp.mpf(Fr(x).numerator) / Fr(x).denominator
out = []
for k, inv in EPS.items():
    pts = []
    for z in ZER:
        lam = z[0] + 2 * z[1]; a = mp.mpf(2 * z[0]) / (3 * lam); b = mp.mpf(2 * z[2]) / (3 * lam)
        pts += [(mp.cos((mp.acos(a) + 2 * mp.pi * i) / k), mp.cos((mp.acos(b) + 2 * mp.pi * j) / k)) for i in range(k) for j in range(k)]
    F = add((1, forms(k)[0]), (Fr(1, inv), pw(R2, 3 * k))); gr = [dif(F, j) for j in range(3)]
    for n in range(1, 2 * k, 2):
        M = 6 * k - 1 + n; E = exps(3, M); N0 = [mp.fsum(s ** e[0] * t ** e[1] for s, t in pts) for e in E]
        rows = [mul({e: Fr(1)}, g) for g in gr for e in exps(3, n)]
        W = [q(Fr(factorial(e[0]) * factorial(e[1]) * factorial(e[2]), factorial(M))) for e in E]
        A = mp.matrix(len(rows), len(E))
        for i, r in enumerate(rows):
            m = max(abs(x) for x in r.values())
            for j, e in enumerate(E):
                if e in r: A[i, j] = q(r[e] / m)
        b = -A * mp.matrix(N0); AW = A.copy()
        for j in range(len(E)):
            for i in range(len(rows)): AW[i, j] = A[i, j] * W[j]
        d = AW.T * mp.lu_solve(AW * A.T, b); nu = [N0[j] + d[j] for j in range(len(E))]
        X = np.array([[float(A[i, j] * mp.sqrt(W[j])) for j in range(len(E))] for i in range(len(rows))]); piv = []
        for _ in rows:   # greedy column pivoting
            c = int(np.argmax((X ** 2).sum(0))); piv.append(c); u = X[:, c] / np.linalg.norm(X[:, c]); X = X - np.outer(u, u @ X)
        out.append({"k": k, "eps_inverse": inv, "M": M, "pivots": sorted(piv), "nu": [None if j in piv else str(int(mp.nint(nu[j] * mp.mpf(10) ** 40))) for j in range(len(E))]})
        print(k, M, len(E), len(piv), flush=True)
json.dump(out, open(os.path.join(here, '..', 'cert_eps.json'), 'w'), separators=(',', ':'))
