#!/usr/bin/env python3
"""Checks for the uniform gap 1/2 - Delta >= h/(400(1+h)^2) of the radical-pair contrast.

Exact parts use Python integers and fractions (or int64 with an overflow guard).
Floating point parts are tests of statements whose proof is in proof.md, and are labelled so.
Run: python3 -I verify.py
"""
import itertools, math, sys, time
from fractions import Fraction as Fr
import numpy as np

T0 = time.time()
RES = {}
def report(n, ok, text):
    RES[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)

SR = [np.array([[0, 1], [1, 0]]), np.array([[0, 0], [0, 0]]), np.array([[1, 0], [0, -1]])]
SI = [np.zeros((2, 2), int), np.array([[0, -1], [1, 0]]), np.zeros((2, 2), int)]

# ---------- exact Gaussian-integer matrices (re, im) in int64 with an overflow guard
class Z:
    def __init__(s, r, i): s.r = np.asarray(r, np.int64); s.i = np.asarray(i, np.int64)
    def __add__(s, o): return Z(s.r + o.r, s.i + o.i)
    def __sub__(s, o): return Z(s.r - o.r, s.i - o.i)
    def __rmul__(s, c): return Z(c * s.r, c * s.i)
    def mx(s): return max(int(np.abs(s.r).max()), int(np.abs(s.i).max()))
    def __matmul__(s, o):
        assert 2 * s.mx() * o.mx() * s.r.shape[0] < 2 ** 62
        return Z(s.r @ o.r - s.i @ o.i, s.r @ o.i + s.i @ o.r)
def zkron(a, b): return Z(np.kron(a.r, b.r) - np.kron(a.i, b.i), np.kron(a.r, b.i) + np.kron(a.i, b.r))
def zeye(n): return Z(np.eye(n, dtype=int), np.zeros((n, n), int))
def com(a, b): return a @ b - b @ a
def nsq(a): return sum(int(x) ** 2 for x in a.r.ravel() if x) + sum(int(x) ** 2 for x in a.i.ravel() if x)
def ip(a, b):  # Tr a^dagger b
    re = sum(int(x) * int(y) for x, y in zip(a.r.ravel(), b.r.ravel())) + sum(int(x) * int(y) for x, y in zip(a.i.ravel(), b.i.ravel()))
    im = sum(int(x) * int(y) for x, y in zip(a.r.ravel(), b.i.ravel())) - sum(int(x) * int(y) for x, y in zip(a.i.ravel(), b.r.ravel()))
    return re, im
PA = [Z(SR[c], SI[c]) for c in range(3)]
def tau(N): return [[zkron(zkron(zeye(2 ** j), PA[c]), zeye(2 ** (N - 1 - j))) for c in range(3)] for j in range(N)]
TAU = {N: tau(N) for N in range(1, 5)}
SA = [zkron(PA[c], zeye(2)) for c in range(3)]
SB = [zkron(zeye(2), PA[c]) for c in range(3)]
P4 = zeye(4) - (SA[0] @ SB[0]) - (SA[1] @ SB[1]) - (SA[2] @ SB[2])        # equals 4P
UNIT = [((1, 0, 0), 1), ((0, 0, 1), 1), ((3, 4, 0), 5), ((1, 2, 2), 3), ((-2, 3, 6), 7), ((2, -1, 2), 3)]

def exact_instance(rng, N):
    """Exact check of |LP|^2, of the moment test, of the ladder norm and of the cost of the hybrid test."""
    B = rng.integers(-2, 3, size=(N, 3, 3)); B[:, 0, :2] = 0                 # first row of B_j is (0,0,x_j)
    if not B[:, 0, 2].any(): B[0, 0, 2] = 1
    B = [[[int(v) for v in row] for row in b] for b in B]
    p, q = UNIT[rng.integers(len(UNIT))]; mu = int(rng.integers(-2, 4)); M = 2 ** N
    t = TAU[N]; IM = zeye(M)
    b = []
    for a in range(3):
        s = 0 * IM
        for j in range(N):
            for c in range(3): s = s + B[j][a][c] * t[j][c]
        b.append(s)
    P = zkron(P4, IM)                                                        # 4P
    H = 0 * zeye(4 * M)                                                      # 2qH
    for a in range(3):
        H = H + zkron(SA[a], p[a] * IM + q * b[a]) + p[a] * zkron(SB[a], IM)
    G = [[[sum(B[j][a][c] * B[j][d][c] for c in range(3)) for d in range(3)] for a in range(3)] for j in range(N)]
    trGG = lambda i, j, lo=0: sum(G[i][a][d] * G[j][d][a] for a in range(lo, 3) for d in range(lo, 3))
    h = sum(G[j][a][a] for j in range(N) for a in range(3))
    e2 = sum(G[j][a][a] * G[j][d][d] - G[j][a][d] ** 2 for j in range(N) for a in range(3) for d in range(a))
    pairs = sum(trGG(i, j) for i in range(N) for j in range(i))
    nGn = Fr(sum(p[a] * p[d] * G[j][a][d] for j in range(N) for a in range(3) for d in range(3)), q * q)
    LP = com(H, P)                                                           # 8q LP
    ok = Fr(nsq(LP), 64 * q * q * M) == Fr(h, 2)
    # moment test, U=b, Y=[sigma.b,P]
    J = zkron(SA[0], b[0]) + zkron(SA[1], b[1]) + zkron(SA[2], b[2])
    Y = com(J, P)                                                            # 4Y
    LY = com(H, Y)                                                           # 8q LY
    rhoh2 = 4 * pairs + e2
    ok &= Fr(nsq(LY), 64 * q * q * M) == 2 * h * h + 2 * rhoh2 + 2 * (h - nGn)
    # ladder norm: one frame with n=(0,0,1) is enough by rotation, U = sx + i sy
    S = zkron(PA[0], b[0]) + zkron(PA[1], b[1]) + zkron(PA[2], b[2])
    isy = Z(-PA[1].i, PA[1].r); up = zkron(PA[0] + isy, IM)
    G33 = sum(G[j][2][2] for j in range(N))
    ok &= Fr(nsq(com(S, up)), 4 * 2 * 2 * M) == Fr(h + G33, 2)
    # hybrid test U=(F, mu b2, mu b3)
    eps = [[1 - 2 * ((k >> (N - 1 - j)) & 1) for j in range(N)] for k in range(M)]
    x = [B[j][0][2] for j in range(N)]
    X = [sum(xj * ej for xj, ej in zip(x, e)) for e in eps]
    F = [(v > 0) - (v < 0) for v in X]
    Fm = Z(np.diag(F), np.zeros((M, M), int))
    J = zkron(SA[0], Fm) + mu * zkron(SA[1], b[1]) + mu * zkron(SA[2], b[2])
    Y = com(J, P); LY = com(H, Y)
    y = [[B[j][a][2] for a in (1, 2)] for j in range(N)]
    tj = [sum(B[j][a][c] ** 2 for a in (1, 2) for c in (0, 1)) for j in range(N)]
    beta = [[sum(e[j] * y[j][a] for j in range(N)) for a in (0, 1)] for e in eps]
    Q = [be[0] ** 2 + be[1] ** 2 + sum(tj) for be in beta]
    E = lambda f: Fr(sum(f), M)
    hp = sum(G[j][1][1] + G[j][2][2] for j in range(N))
    b4 = hp * hp + 4 * sum(trGG(i, j, 1) for i in range(N) for j in range(i))
    det = sum(G[j][1][1] * G[j][2][2] - G[j][1][2] ** 2 for j in range(N))
    delta = sum(2 * tj[j] * x[j] * E(F[k] * eps[k][j] for k in range(M)) for j in range(N))
    n = [Fr(v, q) for v in p]
    U2 = E(f * f for f in F) + mu * mu * hp
    nU = n[0] ** 2 * E(f * f for f in F) + 2 * mu * n[0] * E(F[k] * (n[1] * beta[k][0] + n[2] * beta[k][1]) for k in range(M)) \
        + mu * mu * sum(n[a] * n[d] * G[j][a][d] for j in range(N) for a in (1, 2) for d in (1, 2))
    base = 2 * E(X[k] ** 2 * F[k] ** 2 for k in range(M)) + E(F[k] ** 2 * Q[k] for k in range(M)) \
        + 2 * mu * E(abs(X[k]) * Q[k] for k in range(M)) + mu * mu * (2 * b4 + E(X[k] ** 2 * Q[k] for k in range(M)) + 2 * det) + 2 * (U2 - nU)
    cost = Fr(nsq(LY), 64 * q * q * M)
    re, im = ip(Y, LP)
    ok &= im == 0 and Fr(re, 32 * q * M) == E(abs(v) for v in X) + mu * hp and Fr(nsq(Y), 16 * M) == 2 * U2
    ok &= cost == base + mu * delta
    return ok, cost != base

rng = np.random.default_rng(20261228)
t = time.time(); good = True; nd = 0; cnt = 0
for N, reps in ((1, 60), (2, 60), (3, 40), (4, 12)):
    for _ in range(reps):
        a, d = exact_instance(rng, N); good &= a; nd += d; cnt += 1
exact_ops = good
print("  exact operator identities on %d integer models: %s" % (cnt, good))
print("  negative control 1 (formula without the commutator term delta) rejected on %d models: %s" % (nd, nd > 0))
NC1 = nd > 0

# ---------- independent float evaluation of the yield
def yld(B, n, k):
    N = len(B); M = 2 ** N; pf = [SR[c] + 1j * SI[c] for c in range(3)]
    b = [np.zeros((M, M), complex) for _ in range(3)]
    for j in range(N):
        for c in range(3):
            m = np.kron(np.kron(np.eye(2 ** j), pf[c]), np.eye(2 ** (N - 1 - j)))
            for a in range(3): b[a] = b[a] + B[j][a, c] * m
    H = sum(np.kron(np.kron(pf[a], np.eye(2)), b[a] + n[a] * np.eye(M)) + n[a] * np.kron(np.kron(np.eye(2), pf[a]), np.eye(M)) for a in range(3)) / 2
    P = np.kron(np.eye(4) - sum(np.kron(q, q) for q in pf), np.eye(M)) / 4
    w, v = np.linalg.eigh(H); A = np.abs(v.conj().T @ P @ v) ** 2; D = w[:, None] - w[None, :]
    return float((A * k * k / (k * k + D * D)).sum() / M)
def rmodel(rng):
    N = int(rng.integers(1, 5)); B = rng.normal(size=(N, 3, 3)) * np.exp(.5 * rng.normal(size=(N, 1, 1)))
    if rng.random() < .7: B *= rng.choice([.02, .2, 1]) ** np.array([0, 1, 1])[None, :, None]
    h = math.exp(rng.uniform(-3, 6)); B *= math.sqrt(h / (B ** 2).sum()); return B, h, math.exp(rng.uniform(-7, 2))
def runit(rng):
    if rng.random() < .4: return np.eye(3)[rng.integers(3)]
    v = rng.normal(size=3); return v / np.linalg.norm(v)
lo = 9; gap = 9; mxD = 0; cnt = 0; t = time.time()
while cnt < 6000 and time.time() - t < 60:
    B, h, k = rmodel(rng); z = k * k; f = [yld(B, runit(rng), k) for _ in range(3)]
    lo = min(lo, min(f) - (.25 + .25 / (1 + h) + z / 2 / (z + h))); D = max(f) - min(f); mxD = max(mxD, D)
    gap = min(gap, .5 - D - h / 400 / (1 + h) ** 2); cnt += 1
print("  float test on %d random models with 3 directions: min(Phi - lower bound) = %.2e, largest contrast seen %.4f" % (cnt, lo, mxD))
report(1, exact_ops and lo > -1e-10, "norm identities behind the yield lower bound hold exactly, the bound (3) holds in the float test (proof: section 2)")

# ---------- claim 2: bounds on the cost of the hybrid test, float test of the final loss bound
def test_bound(rng):
    N = int(rng.integers(1, 9)); B = rng.normal(size=(N, 3, 3)) * np.exp(.6 * rng.normal(size=(N, 1, 1)))
    B *= np.array([1, rng.random(), rng.random()])[None, :, None]; B /= math.sqrt((B ** 2).sum())
    G = np.einsum('jac,jdc->jad', B, B); ev, O = np.linalg.eigh(G.sum(0)); O = O[:, ::-1]; B = np.einsum('ba,jbc->jac', O, B)
    G = np.einsum('jac,jdc->jad', B, B); g = ev[2]; e = 1 - g
    x = np.linalg.norm(B[:, 0, :], axis=1); w = B[:, 0, :] / x[:, None]; y = np.einsum('jac,jc->ja', B[:, 1:, :], w)
    tj = (B[:, 1:, :] ** 2).sum((1, 2)) - (y ** 2).sum(1)
    ep = np.array(list(itertools.product((1, -1), repeat=N))); X = ep @ x; F = np.sign(X) * (abs(X) > 1e-12); be = ep @ y; Q = (be ** 2).sum(1) + tj.sum()
    A = abs(X).mean(); th = max(x * (ep * F[:, None]).mean(0)) / A
    cross = 2 * (abs(X) * Q).mean() + 2 * (tj * x * (ep * F[:, None]).mean(0)).sum()
    Gp = G[:, 1:, 1:]; S = Gp.sum(0); b4 = e * e + 2 * (np.trace(S @ S) - np.einsum('jab,jba->', Gp, Gp)); det = np.linalg.det(Gp).sum()
    quad = 2 * b4 + (X ** 2 * Q).mean() + 2 * det
    r = ((x * x / g) ** 2).sum(); tG = G.sum(0); e2 = sum((np.trace(q) ** 2 - np.trace(q @ q)) / 2 for q in G)
    rho = 2 * (np.trace(tG @ tG) - np.einsum('jab,jba->', G, G)) + e2
    return (max(2 + 2 * th, 2 * math.sqrt(2)) * A * e - cross, 6 * e * e + g * e - quad, math.sqrt(2) * r ** .25 - th,
            2 * g * g + 2 * e * e - 5 / 3 * g * g * r - rho, 2 * g * g * (1 - r) + 2 * e * e + g * e - rho, 1.0 * A * e - cross)
mb = np.min([test_bound(rng) for _ in range(6000)], axis=0)
print("  float test of the five structural bounds, smallest slacks:", " ".join("%.1e" % v for v in mb[:5]))
print("  negative control 2 (cross coefficient lowered to 1) rejected:", mb[5] < -1e-3)
report(2, exact_ops and NC1 and mb[:5].min() > -1e-10 and mb[5] < -1e-3, "exact cost formula of the hybrid test holds on integer models, its bounds hold in the float test (proof: sections 3 and 4)")

# ---------- claim 3: stability of the first absolute moment of sign sums, exact on integer weights
def RS(k):
    n = len(k); s = sum(abs(sum(a * b for a, b in zip(k, e))) for e in itertools.product((1, -1), repeat=n))
    v = sum(a * a for a in k); return Fr(s, 2 ** n) ** 2 / v, Fr(sum(a ** 4 for a in k), v * v)
def stab(c):
    m = 9
    for N, top in ((1, 1), (2, 12), (3, 12), (4, 9), (5, 6), (6, 4), (7, 3), (8, 2)):
        for k in itertools.combinations_with_replacement(range(1, top + 1), N):
            R, r = RS(k); m = min(m, R - Fr(1, 2) - c * max(0, 1 - 2 * r))
    return m
s36 = stab(Fr(1, 36)); s16 = stab(Fr(1, 16)); s7 = stab(Fr(1, 7))
# constants of the proof, exact: d=3/4-1/sqrt2 gives sqrt2*d = 3 sqrt2/4 - 1 >= 6/100, and 6/100 - 2/36 - 2*(6/100)/36 >= 0
k1 = Fr(3, 4) ** 2 * 2 >= Fr(106, 100) ** 2
k2 = Fr(6, 100) - Fr(2, 36) - Fr(12, 100) / 36 >= 0
# G(p)^2 bound: (9/16)(1+2p)/(1+p)^2 - 1/2 = (1-2p)(1+4p)/(16(1+p)^2), polynomial identity at 4 points (degree 2)
k3 = all(9 * (1 + 2 * p) - 8 * (1 + p) ** 2 == (1 - 2 * p) * (1 + 4 * p) for p in map(Fr, (0, 1, 2, 3)))
print("  integer weight vectors: min of R-1/2-(1-2r)_+/36 = %s, constants %s %s %s" % (s36, k1, k2, k3))
print("  same weights, constant 1/16 that follows from the published Lemma 1, eq. (6) of arXiv:2610.07526: min %s" % s16)
print("  negative control 3 (constant 1/7 in place of 1/36) rejected:", s7 < 0)
report(3, s36 >= 0 and s16 >= 0 and k1 and k2 and k3 and s7 < 0, "R >= 1/2 + (1-2r)_+/36 holds exactly on all integer weights tried, constants of the proof exact (proof: section 5)")

# ---------- claim 4: the polynomial inequalities of the cover, exact by Bernstein coefficients with subdivision
def pmul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
def padd(*ps):
    r = [Fr(0)] * max(map(len, ps))
    for p in ps:
        for i, x in enumerate(p): r[i] += x
    return r
def P_(*c): return [Fr(x) for x in c]
def nonneg(p, lo, hi, depth=0):
    n = len(p) - 1; lo, hi = Fr(lo), Fr(hi)
    q = [Fr(0)]
    for c in reversed(p): q = padd(pmul(q, [lo, hi - lo]), [c])
    q = (q + [Fr(0)] * (n + 1))[:n + 1]
    bern = [sum(Fr(math.comb(i, k), math.comb(n, k)) * q[k] for k in range(i + 1)) for i in range(n + 1)]
    if min(bern) >= 0: return True
    if bern[0] < 0 or bern[-1] < 0 or depth > 40: return False
    mid = (lo + hi) / 2; return nonneg(p, lo, mid, depth + 1) and nonneg(p, mid, hi, depth + 1)
neg = lambda p: [-x for x in p]
e_, g_, u_ = P_(0, 1), P_(1, -1), P_(1, 1); u2 = pmul(u_, u_); ge = pmul(g_, e_)
q14, q12 = Fr(1, 4), Fr(1, 2); L = Fr(396, 100); mm = Fr(26, 10) ** 2          # (lambda/2)^2 <= 2.6^2
checks = {
 "C1 T at s=0, R=1/2 is at least e/5": nonneg(padd(pmul(e_, P_(5, -15)), neg(pmul(e_, u_))), 0, q14),
 "C2 s coefficient in case C": nonneg(padd(pmul(P_(2), pmul(g_, pmul(P_(1, 3), P_(1, 3)))), neg(pmul(P_(2), u2)), pmul(P_(-4), ge)), 0, q14),
 "C3 c0 <= 4.1 in case C": nonneg(padd(pmul(P_(Fr(21, 10), 1), u2), neg(pmul(P_(8), pmul(ge, u_))), neg(pmul(P_(4), pmul(ge, P_(1, 5))))), 0, q14),
 "BC (1+e)^2 - 8 g e = (1-3e)^2 as polynomials": padd(u2, pmul(P_(-8), ge)) == pmul(P_(1, -3), P_(1, -3)),
 "B1 (6-2.49v)^2-(24-16v^2)-1.9 >= 0": nonneg(P_(Fr(101, 10), -12 * Fr(249, 100), Fr(249, 100) ** 2 + 16), 0, 1),
 "B2 2.49^4 >= 64*0.6, (8-2sqrt2)^2 >= 25.9": Fr(249, 100) ** 4 >= 64 * Fr(6, 10) and (Fr(461, 10) / 32) ** 2 >= 2,
 "B3 lambda >= 3.96": (Fr(204, 249)) ** 2 >= Fr(2, 3) and (2 * Fr(202, 100)) ** 2 >= 8,
 "B4 g e/(1+e) >= 0.15": nonneg(padd(ge, pmul(P_(-Fr(15, 100)), u_)), q14, q12),
 "B5 monotone in p: 3(1-2e) <= 2(1+e)": nonneg(P_(-1, 8), q14, q12),
 "B6 s coefficient in case B": nonneg(padd(pmul(g_, padd(pmul(P_(2), pmul(P_(1, 1 + L / 2), P_(1, 1 + L / 2))), P_(0, -(L / 2) ** 2))), neg(pmul(P_(2), u2))), q14, q12),
 "B7 c0 <= 6 in case B": nonneg(padd(pmul(P_(4, 1), u2), neg(pmul(P_(8), pmul(ge, u_))), neg(pmul(P_(mm), pmul(ge, P_(1, 5))))), q14, q12),
 "B8 (8-2sqrt2)/2 <= 2.6, w <= 1.85": Fr(14, 10) ** 2 <= 2 and 1 + mm / 8 <= Fr(185, 100),
 "R1 remark 1: s part at R=1/2 is >= 0 up to e=1/3": nonneg(P_(1, 4, -9), 0, Fr(1, 3)),
 "R2 remark 1: s-free part (1+e)(-e)+2ge = e(1-3e)": padd(neg(pmul(e_, u_)), pmul(P_(2), ge)) == P_(0, 1, -3),
 "F1 case A constant": 400 >= 16,
 "F2 case C constant: 96(4.1h+3) <= 400(1+h)": 96 * Fr(41, 10) <= 400 and 96 * 3 <= 400,
 "F3 case B constant, h>2": 400 * 3 * Fr(2375, 10000) * Fr(15, 100) >= 4 * (6 + Fr(185, 100)),
}
for k_, v in checks.items(): print("   %-48s %s" % (k_, v))
bad = nonneg(padd(pmul(e_, P_(5, -15)), neg(pmul(e_, u_))), 0, Fr(1, 3))
print("  negative control 4 (case C stretched to e <= 1/3) rejected:", not bad)
# float test of the assembled scalar cover with the true R, r of random weights
def cover(rng, mu0=None):
    N = int(rng.integers(1, 11)); a = np.abs(rng.normal(size=N)) ** rng.choice([.01, .3, 1, 3])
    if N > 2 and rng.random() < .3: a[2:] *= .05 * rng.random()
    a /= np.linalg.norm(a); R = np.abs(np.array(list(itertools.product((1, -1), repeat=N))) @ a).mean() ** 2; r = (a ** 4).sum()
    g = rng.uniform(.5, 1); e = 1 - g; s = rng.uniform(0, .5 if g <= .75 else 2)
    if g <= .75:
        if r > .6 * ((2 * g - 1) / g) ** 2: return None
        kap = max(2 + 2 * min(1, math.sqrt(2) * a.max()), 2 * math.sqrt(2))
    else:
        if s / 2 - 1.25 * e > 1 - 2 * r: return None
        kap = 4
    A = math.sqrt(g * R); mu = (8 - kap) * A / 2 / (1 + e) if mu0 is None else mu0
    c0 = 1 + g + kap * A * e * mu + mu * mu * e * (1 + 5 * e); w = 1 + mu * mu * e
    T = 4 * (1 + s) * (A + mu * e) ** 2 - c0 - 2 * s * w
    return T - (.0356 if g <= .75 else s / 24)
v1 = [v for v in (cover(rng) for _ in range(30000)) if v is not None]; v0 = [v for v in (cover(rng, 0.) for _ in range(6000)) if v is not None]
print("  float test of the assembled margin on %d weight vectors: smallest slack %.2e" % (len(v1), min(v1)))
print("  negative control 5 (mu=0, plain sign test) rejected:", min(v0) < -1e-3)
report(4, all(checks.values()) and not bad and min(v1) > -1e-12 and min(v0) < -1e-3, "every polynomial inequality of the cover is proved exactly, the assembled margin passes a float test (proof: section 6)")

# ---------- claim 5
def chain(rng, kind):
    """Gap certified by the proof (case A formula or Lemma 6) for one real tensor set, divided by h/(1+h)^2."""
    if kind == 0:                                                            # generic
        N = int(rng.integers(1, 8)); B = rng.normal(size=(N, 3, 3)) * np.array([1, rng.random(), rng.random()])[None, :, None]
    elif kind == 1:                                                          # nearly collinear, few large sites
        N = int(rng.integers(3, 8)); B = rng.normal(size=(N, 3, 3)) * 10. ** rng.uniform(-4, -.3)
        c = np.ones(N); c[2:] = rng.choice([1, 10. ** rng.uniform(-2, 0)]); B[:, 0, :] = 0; B[:, 0, 2] = c
    else:                                                                    # many weak sites, nearly planar field
        N = int(rng.integers(6, 10)); B = np.zeros((N, 3, 3)); B[:, 0, 2] = 1 + .1 * rng.normal(size=N)
        B[:, 1, 0] = rng.uniform(.55, 1) * (1 + .1 * rng.normal(size=N)); B[:, 2, 1] = .05 * rng.random()
    h = math.exp(rng.uniform(-3, 12)); s = 1 / h; B = B / math.sqrt((B ** 2).sum())     # scale h=1 for g, rho, R, r
    G = np.einsum('jac,jdc->jad', B, B); tG = G.sum(0); ev, O = np.linalg.eigh(tG); g = ev[2]; e = max(0., 1 - g)
    rho = 2 * (np.trace(tG @ tG) - np.einsum('jab,jba->', G, G)) + sum((np.trace(q) ** 2 - np.trace(q @ q)) / 2 for q in G)
    if rho <= 1 + s / 2:
        return 'A', h * (1 + (1 - rho) * h) / (4 * (1 + h) * (1 + (1 + rho) * h)) * (1 + h) ** 2 / h
    a = np.linalg.norm(O[:, 2] @ B, axis=1); a = a / np.linalg.norm(a)
    E = np.array(list(itertools.product((1, -1), repeat=N))); Zs = E @ a; F = np.sign(Zs) * (abs(Zs) > 1e-12); m1 = abs(Zs).mean()
    th = max(a * (E * F[:, None]).mean(0)) / m1; kap = max(2 + 2 * th, 2 * math.sqrt(2)) if g <= .75 else 4.
    A = math.sqrt(g) * m1; mu = (8 - kap) * A / 2 / (1 + e); c0 = 1 + g + kap * A * e * mu + mu * mu * e * (1 + 5 * e); w = 1 + mu * mu * e
    TT = 4 * (1 + s) * (A + mu * e) ** 2 - c0 - 2 * s * w
    return ('B' if g <= .75 else 'C'), TT / (4 * (1 + s) * (c0 + 2 * s * w)) * (1 + h) ** 2 / h
low = {}; num = {}
for i in range(15000):
    c_, v = chain(rng, i % 3); low[c_] = min(low.get(c_, 9e9), v); num[c_] = num.get(c_, 0) + 1
chain_ok = set(low) == {'A', 'B', 'C'} and min(low.values()) >= 1 / 400
print("  float test of the constant along the proof, smallest certified gap over h/(1+h)^2 (needs 1/400 = 0.0025):",
      ", ".join("case %s %.4f on %d tensor sets" % (c_, low[c_], num[c_]) for c_ in sorted(low)))
print("  negative control 7 (constant 1/2 in place of 1/400) rejected by the same test:", min(low.values()) < .5)
def loss_float(rng):
    """Largest contrast over many directions for random models near the hardest shapes."""
    B, h, k = rmodel(rng)
    if len(B) > 3: B = B[:3]; h = float((B ** 2).sum())
    ds = [np.eye(3)[i] for i in range(3)] + [runit(rng) for _ in range(9)]
    f = [yld(B, n, k) for n in ds]; return .5 - (max(f) - min(f)) - h / 400 / (1 + h) ** 2
g2 = min(loss_float(rng) for _ in range(1500))
t_ = 1e-4; kk = 1e-6; Bz = [np.diag([0, 0, t_])]; D1 = yld(Bz, np.array([1., 0, 0]), kk) - yld(Bz, np.array([0, 0, 1.]), kk); h1 = t_ ** 2
print("  float test of the true contrast (it stays far from the bound and does not test the constant): smallest (1/2 - contrast - bound) = %.4f and %.4f" % (gap, g2))
print("  known weak-coupling example h=1e-8: contrast %.5f, bound respected: %s" % (D1, .5 - D1 >= h1 / 400 / (1 + h1) ** 2))
print("  negative control 6 (a gap of 1/100 independent of h) rejected by this example:", .5 - D1 < .01)
report(5, all(RES.values()) and chain_ok and min(low.values()) < .5 and gap > 0 and g2 > 0 and .5 - D1 >= h1 / 400 / (1 + h1) ** 2 and .5 - D1 < .01,
       "1/2 - Delta >= h/(400(1+h)^2) passes all float tests, for all N, k, B_j it rests on the written proof (section 7)")
print("time %.0f s" % (time.time() - T0))
sys.exit(0 if all(RES.values()) else 1)
