# Soundness test of p1.step: true shapes must never be excluded, and the trace bound must be >= the true trace.
import os
import sys
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p1 import step

np.seterr(all="ignore")
rng = np.random.default_rng(5)


def shape(e, x, z, s):
    r13, r14 = 1 + e * x, 1 - e * z
    w = lambda r: r**-s - 1

    def F(y, full=False):
        r24 = 1 + e * y
        p = w(r13) * w(r24)
        r23, r34 = (1 + p / w(r14))**(-1 / s), (1 + p / w(e))**(-1 / s)
        c1 = (e * e + r13**2 - r23**2) / (2 * e * r13)
        c2 = (r13**2 + r14**2 - r34**2) / (2 * r13 * r14)
        c3 = (e * e + r14**2 - r24**2) / (2 * e * r14)
        if full:
            return r24, r23, r34, c3
        if max(abs(c1), abs(c2)) > 1:
            return None
        return np.arccos(min(1, max(-1, c3))) - np.arccos(c1) - np.arccos(c2)
    ys = np.linspace(1e-9, 1, 60)
    v = [F(y) for y in ys]
    for i in range(59):
        if v[i] is not None and v[i + 1] is not None and v[i] < 0 <= v[i + 1]:
            y = brentq(F, ys[i], ys[i + 1], xtol=1e-15)
            r24, r23, r34, c3 = F(y, True)
            if abs(c3) < 1 and r23 >= r14 and e <= min(r14, r34):
                return y, r13, r24, r14, r23, r34


def tr_G(e, s, r13, r24, r14, r23, r34):
    q = np.zeros((4, 2))
    q[2] = (r13, 0)
    c = (e * e + r13**2 - r23**2) / (2 * e * r13)
    q[1] = (e * c, -e * np.sqrt(1 - c * c))
    c = (r13**2 + r14**2 - r34**2) / (2 * r13 * r14)
    q[3] = (r14 * c, r14 * np.sqrt(1 - c * c))
    ar = lambda i, j, k: 0.5 * np.linalg.det(np.array([q[j] - q[i], q[k] - q[i]]))
    A = np.array([ar(1, 2, 3), -ar(0, 2, 3), ar(0, 1, 3), -ar(0, 1, 2)])
    M = sum(A[l] * np.outer(q[l], q[l]) for l in range(4))
    d, n = [], []
    for i in range(4):
        for j in range(i):
            r = np.linalg.norm(q[i] - q[j])
            d.append(abs(A[i] * A[j]) * r * r * abs(1 - r**s) / s)
            n.append(q[i] + q[j])
    d, n = np.array(d), np.array(n)
    c = (d[:, None] * n).sum(0) / d.sum()
    C = (d[:, None] * (n - c)).T @ (n - c)
    Mi = np.linalg.inv(M)
    return np.linalg.eigvalsh(Mi @ C @ Mi), abs(np.linalg.norm(q[1] - q[3]) - r24) + abs(A.sum())


def main():
    rows, best = [], {}
    for it in range(int(sys.argv[1])):
        e, x, z = rng.random(3)
        s = float(rng.choice([2, 3, 4, 8, 12, 16, 18, 19, 20]))
        h = shape(e, x, z, s)
        if h is None:
            continue
        ev, err = tr_G(e, s, *h[1:])
        rows.append((e, x, z, h[0], s, ev.sum(), ev[1], err))
        cand = (ev.sum(), ev[1], e, x, z, h[0])
        if s not in best or cand[0] > best[s][0]:
            best[s] = cand
    R = np.array(rows)
    print("true shapes", len(R), "max geometry error", R[:, 7].max())
    for s in sorted(best):
        print("s", s, "max trace, lambda, eps, x, z, y:", np.round(best[s], 4))
    for w in (1e-6, 1e-2, 0.05):
        u = rng.random((4, len(R)))
        b = []
        for k in range(3):
            lo = np.maximum(0, R[:, k] - w * u[k])
            b += [lo, np.minimum(1, lo + w)]
        sl = np.maximum(2, R[:, 4] - w * u[3])
        b += [np.zeros(len(R)), np.ones(len(R)), sl, sl + w]
        d, tr, bb = step(np.array(b))
        lost = ((bb[6] > R[:, 3] + 1e-9) | (bb[7] < R[:, 3] - 1e-9)).sum()
        print("width", w, "excluded", int(d.sum()), "y lost", int(lost), "min(bound-true)", (tr - R[:, 5]).min(),
              "median", np.median(tr - R[:, 5]), "median y width", np.median(bb[7] - bb[6]))


if __name__ == "__main__":
    main()
