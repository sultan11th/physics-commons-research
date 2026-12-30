"""Second look at the code of claims 4 and 5 with separate formulas (mpmath, no routine of verify.py inside the reference values).
A. For many exponents in [18.768,36] find every trapezoid solution by a sign scan in the diagonal d and evaluate (14) and the Hessian.
B. The interval routine must succeed on short windows just above the threshold and fail just below it.
C. The three solutions for a = 30, masses (10,10,1,1), put into the original equations with sum m q = 0 and sum m |q|^2 = 1.
D. The derivative in verify.py (field) against difference quotients."""
import importlib.util, os
import numpy as np
from mpmath import mp, mpf, mpc
sp = importlib.util.spec_from_file_location("v", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verify.py"))
v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
mp.dps = 30
M = 7922.0

def shape(dl, s):
    """x, y, leg from delta: y by bisection of its own equation, y = x M (1-r^-s)-relations written without T"""
    lo, hi = np.full_like(dl, 0.0), np.full_like(dl, 1.0)          # t = log(x/y) in [0,1]
    for _ in range(60):
        t = (lo + hi) / 2
        F = s * t - np.log1p(dl * M * np.exp(t)) + np.log1p(dl * np.exp(-t) / M)
        lo, hi = np.where(F < 0, t, lo), np.where(F < 0, hi, t)
    x, y = (1 + dl * np.exp(-t) / M)**(-1 / s), (1 + dl * M * np.exp(t))**(-1 / s)
    return x, y, (1 + dl)**(-1 / s)

grid = np.concatenate([np.geomspace(1e-9, 1e-2, 2000), np.linspace(1e-2, 1 - 1e-2, 6000), 1 - np.geomspace(1e-2, 1e-9, 2000)[1:]])
ss = np.concatenate([20.768 + np.geomspace(1e-7, 1, 500) - 1e-7, np.linspace(21.768, 38, 500)])
most, worst, first = 0, -1.0, None
for s in ss:
    g = lambda dl: (lambda x, y, l: l * l + x * y - (1 - dl)**(-2 / s))(*shape(dl, s))
    w = g(grid); k = np.flatnonzero(np.sign(w[:-1]) != np.sign(w[1:])); most = max(most, k.size)
    for i in k:
        a, b = grid[i], grid[i + 1]
        for _ in range(60):
            c = (a + b) / 2
            a, b = (c, b) if np.sign(g(np.array([c]))[0]) == np.sign(w[i]) else (a, c)
        x, y, l = [float(u[0]) for u in shape(np.array([(a + b) / 2]), s)]
        d = np.sqrt(l * l + x * y); k2, rho2 = 4 * l * l / (x - y)**2 - 1, ((x + y) / (x - y))**2
        left = d**-s + s / 2 * x * y * k2 / (d**(s + 2) + rho2 * l**(s + 2))
        first = left if first is None else first
        worst = max(worst, left)
print("A. %d exponents, at most %d trapezoid solution(s) each, left side of (14) at a = 18.768: %.9f, largest: %.9f, %s" % (ss.size, most, first, worst, "PASS" if most == 1 and worst < 1 else "FAIL"))
up_ = [v.trapezoids_unstable(7922, a, a + 1e-5, 20000)[0] for a in (18.768, 18.7681, 18.77, 20, 30)]
dn_ = [v.trapezoids_unstable(7922, a, a + 1e-6, 20000)[0] for a in (18.7, 18.76, 18.7679)]
print("B. above the threshold", up_, "below", dn_, "PASS" if all(up_) and not any(dn_) else "FAIL")
m, a, res, ds = [10, 10, 1, 1], 30, mpf(0), []
for u in v.STARTS30:
    X = v.krawczyk(u, m, 32); mp.dps = 30
    u = [(mpf(str(c.a).strip("[]").split(",")[0]) + mpf(str(c.b).strip("[]").split(",")[0])) / 2 for c in X]
    q = [mpc(0), mpc(u[0], 0), mpc(u[1], u[2]), mpc(u[3], u[4])]
    com = sum(mi * z for mi, z in zip(m, q)) / 22; q = [z - com for z in q]
    c = mp.sqrt(sum(mi * abs(z)**2 for mi, z in zip(m, q))); q = [z / c for z in q]
    acc = [a * sum(m[j] * (q[j] - q[i]) / abs(q[j] - q[i])**(a + 2) for j in range(4) if j != i) for i in range(4)]
    om = -(acc[0] * q[0].conjugate()).real / abs(q[0])**2
    res = max([res] + [abs(acc[i] + om * q[i]) / om for i in range(4)])
    ds.append((mp.nstr(abs(q[0] - q[2]), 8), mp.nstr(abs(q[1] - q[3]), 8)))
    turn = [((q[(i + 1) % 4] - q[i]).conjugate() * (q[(i + 2) % 4] - q[(i + 1) % 4])).imag for i in range(4)]
    res = max(res, 0 if min(turn) > 0 and om > 0 else 1)
print("C. normalised diagonals", ds, "largest relative residual %s, %s" % (mp.nstr(res, 3), "PASS" if res < mpf(10)**-14 and len(set(ds)) == 3 else "FAIL"))
mp.dps = 70                                  # the error of a central quotient must fall like h^2: factor 1e4 per step
errs = []
for h in (mpf(10)**-13, mpf(10)**-15, mpf(10)**-17):
    rng, e = np.random.default_rng(3), mpf(0)
    for _ in range(30):
        u = [mpf(t) for t in np.array([1, .9, .8, .1, .9]) + rng.normal(size=5) * 0.1]; s = int(rng.integers(3, 33)); mm = [mpf(t) for t in rng.uniform(.1, 5, 4)]
        D = v.field(u, mm, s, mpf(1))[1]
        for c in range(5):
            p, n = list(u), list(u); p[c] += h; n[c] -= h
            fp, fn = v.field(p, mm, s, mpf(1))[0], v.field(n, mm, s, mpf(1))[0]
            e = max(e, max(abs((fp[r] - fn[r]) / (2 * h) - D[r][c]) / (1 + abs(D[r][c])) for r in range(5)))
    errs.append(e)
ratios = [errs[0] / errs[1], errs[1] / errs[2]]
print("D. derivative against central quotients, h = 1e-13, 1e-15, 1e-17: errors %s, ratios %s (10000 expected), %s" % (", ".join(mp.nstr(e, 3) for e in errs),
      ", ".join(mp.nstr(r, 6) for r in ratios), "PASS" if all(abs(r - 10**4) < 1 for r in ratios) else "FAIL"))
