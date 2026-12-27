#!/usr/bin/env python3
"""Checks for the lower bound rho(G,k) >= c/ln k, c = 2^(-6000000).

Run:  python3 -I verify.py      (needs numpy, scipy and mpmath, one core)

The theorem is proved in proof.md.  This program
  * verifies with interval arithmetic every numerical constant of the proof,
  * verifies the rounding lemma in exact rational arithmetic by full enumeration,
  * runs every construction of the proof on concrete graphs and tests every
    inequality that the proof states for it.  These graph tests use smaller
    scale parameters (at most 128 vertices, m <= 64, first clustered scale
    s0 = 2 or 4) than the proof (m = 4096 k, s0 = 100), which double precision
    cannot reach.  They test the inequalities that hold for all parameters,
  * contains negative controls (wrong inputs or wrong statements that must fail).
"""
import itertools, math, sys, time
from fractions import Fraction as Fr
import numpy as np
from scipy.stats import norm
from scipy.special import gamma
from mpmath import iv, mpf

T0 = time.time()
RES = {}
TOL = 1e-7


def record(claim, name, ok, info=""):
    RES.setdefault(claim, []).append(bool(ok))
    print(f"  [{claim}] {'ok  ' if ok else 'FAIL'} {name} {info}", flush=True)


# ------------------------------------------------------------------ graphs
def laplacian(n, edges):
    L = np.zeros((n, n))
    for a, b, w in edges:
        L[a, a] += w; L[b, b] += w; L[a, b] -= w; L[b, a] -= w
    return L


def g_random(n, rng, spread=3.0, p=0.3):
    E = {}
    for i in range(1, n):
        E[(int(rng.integers(i)), i)] = 1
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                E[(i, j)] = 1
    return n, [(a, b, float(10 ** rng.uniform(-spread, 0))) for a, b in E]


def g_nested(depth, br, ratio, rng):
    """hierarchical clusters, the coupling drops by `ratio` at every level"""
    n = br ** depth
    E = []
    for i in range(n):
        for j in range(i + 1, n):
            l, a, b = 0, i, j
            while a != b:
                a //= br; b //= br; l += 1
            E.append((i, j, ratio ** (l - 1) * float(rng.uniform(.5, 1)) / br ** l))
    return n, E


def g_cater(n, ratio, rng):
    """caterpillar: vertex i joins the earlier ones with weight ratio^i"""
    return n, [(int(rng.integers(i)), i, ratio ** i * float(rng.uniform(.5, 1))) for i in range(1, n)]


def g_cube(d):
    n = 1 << d
    return n, [(i, i ^ (1 << b), 1.0) for i in range(n) for b in range(d) if i < i ^ (1 << b)]


def g_path(n):
    return n, [(i, i + 1, 1.0) for i in range(n - 1)]


class Spec:
    def __init__(self, n, edges):
        self.n, self.edges = n, edges
        self.L = laplacian(n, edges)
        self.lam, self.U = np.linalg.eigh(self.L)
        self.lam[0] = 0.0
        self.U[:, 0] = 1 / math.sqrt(n)
        inv = np.zeros(n); inv[1:] = 1 / self.lam[1:]
        self.M = (self.U * inv) @ self.U.T
        self.ea = np.array([e[0] for e in edges]); self.eb = np.array([e[1] for e in edges])
        self.ew = np.array([e[2] for e in edges])

    def energy(self, f):
        """sum over edges of w |f(x)-f(y)|^2, f may be vector valued (rows)"""
        d = f[self.ea] - f[self.eb]
        d2 = d * d if d.ndim == 1 else (d * d).sum(1)
        return float((self.ew * d2).sum())


def testgraphs():
    rng = np.random.default_rng(1)
    out = [("nested 3^4 ratio .05", g_nested(4, 3, .05, rng), 40),
           ("nested 2^7 ratio .2", g_nested(7, 2, .2, rng), 64),
           ("nested 4^3 ratio .01", g_nested(3, 4, .01, rng), 20),
           ("caterpillar 40", g_cater(40, .6, rng), 30),
           ("cube 6", g_cube(6), 22), ("path 90", g_path(90), 40),
           ("random 80", g_random(80, rng), 40),
           ("random 60 wide", g_random(60, rng, 6.0, .05), 40)]
    return [(nm, Spec(*g), m) for nm, g, m in out]


# ------------------------------------------------------------------ claim 2: rounding
def det_fr(A):
    A = [r[:] for r in A]; n = len(A); d = Fr(1)
    for i in range(n):
        p = next((r for r in range(i, n) if A[r][i] != 0), None)
        if p is None:
            return Fr(0)
        if p != i:
            A[i], A[p] = A[p], A[i]; d = -d
        d *= A[i][i]
        for r in range(i + 1, n):
            f = A[r][i] / A[i][i]
            for c in range(i, n):
                A[r][c] -= f * A[i][c]
    return d


def inv_fr(A):
    n = len(A)
    B = [list(A[i]) + [Fr(int(i == j)) for j in range(n)] for i in range(n)]
    for i in range(n):
        p = next(r for r in range(i, n) if B[r][i] != 0)
        B[i], B[p] = B[p], B[i]
        q = B[i][i]; B[i] = [v / q for v in B[i]]
        for r in range(n):
            if r != i and B[r][i] != 0:
                f = B[r][i]; B[r] = [u - f * v for u, v in zip(B[r], B[i])]
    return [r[n:] for r in B]


def pinv_fr(n, edges):
    L = [[Fr(0)] * n for _ in range(n)]
    for a, b, w in edges:
        L[a][a] += w; L[b][b] += w; L[a][b] -= w; L[b][a] -= w
    I = inv_fr([[L[i][j] + Fr(1, n) for j in range(n)] for i in range(n)])
    return [[I[i][j] - Fr(1, n) for j in range(n)] for i in range(n)]


def gram(M, P):
    n = len(M)
    MP = [[sum(M[x][y] * p[y] for y in range(n) if p[y]) for x in range(n)] for p in P]
    return [[sum(p[x] * v[x] for x in range(n) if p[x]) for v in MP] for p in P]


def best_disjoint(M, n, q):
    """max over q disjoint nonempty sets of det(<1_A,M 1_B>)/prod|A|"""
    best = Fr(0)
    for asg in itertools.product(range(q + 1), repeat=n):
        P = [[Fr(int(a == i)) for a in asg] for i in range(q)]
        s = [sum(p) for p in P]
        if min(s) > 0:
            best = max(best, det_fr(gram(M, P)) / math.prod(s))
    return best


def claim2():
    import random
    R = random.Random(5)
    ok1 = ok2 = ok3 = True
    cnt = 0
    for (n, q) in [(4, 2)] * 6 + [(5, 2)] * 4 + [(4, 3)] * 3:
        E = [(R.randrange(i), i, Fr(R.randint(1, 20), R.randint(1, 20))) for i in range(1, n)]
        E += [(0, n - 1, Fr(R.randint(1, 9), 7))]
        M = pinv_fr(n, E)
        p = []
        for x in range(n):
            v = [R.randint(0, 6) for _ in range(q)]
            t = sum(v) + R.randint(0, 3) or 1
            p.append([Fr(a, t) for a in v])
        P = [[p[x][i] for x in range(n)] for i in range(q)]
        if min(sum(r) for r in P) == 0:
            continue
        Ed = Es = Fr(0); best = Fr(0)
        for asg in itertools.product(range(q + 1), repeat=n):
            pr = Fr(1)
            for x, a in enumerate(asg):
                pr *= p[x][a] if a < q else 1 - sum(p[x])
            S = [[Fr(int(a == i)) for a in asg] for i in range(q)]
            sz = math.prod(sum(r) for r in S)
            if sz == 0:
                continue
            d = det_fr(gram(M, S))
            if pr:
                Ed += pr * d; Es += pr * sz
                best = max(best, d / sz)
        D = det_fr(gram(M, P)); Z = math.prod(sum(r) for r in P)
        ok1 &= Ed >= D; ok2 &= Es <= Z; ok3 &= best >= D / Z
        cnt += 1
    record(2, "E det >= det of the fractional sets (exact)", ok1, f"{cnt} instances")
    record(2, "E prod|A_i| <= prod of the masses (exact)", ok2)
    record(2, "a disjoint family reaches the fractional ratio (exact)", ok3)
    # negative control: without sum p_i <= 1 the statement is false
    n = 4
    M = pinv_fr(n, [(0, 1, Fr(1)), (1, 2, Fr(1, 50)), (2, 3, Fr(1))])
    b = best_disjoint(M, n, 2)
    bad = 0
    sets = [s for r in range(1, n) for s in itertools.combinations(range(n), r)]
    for A in sets:
        for B in sets:
            P = [[Fr(int(x in A)) for x in range(n)], [Fr(int(x in B)) for x in range(n)]]
            P = [[3 * v for v in r] for r in P]            # sum p_i up to 6, not allowed
            bad += det_fr(gram(M, P)) / (sum(P[0]) * sum(P[1])) > b
    record(2, "negative control: masses above 1 break the lemma", bad > 0, f"{bad} violations found")


# ------------------------------------------------------------------ claim 3: one scale
def tau_of(K):
    return float(norm.isf(1.0 / K))


def exc(tau, q):
    """E (g-tau)_+^q by quadrature"""
    t = np.linspace(0, 14, 200001)
    y = t ** q * np.exp(-tau * t - t * t / 2)
    return math.exp(-tau * tau / 2) / math.sqrt(2 * math.pi) * float(((y[1:] + y[:-1]) / 2).sum() * (t[1] - t[0]))


def gap_functions(F, g, tau):
    Y = F @ g.T                                  # n x K
    r = np.linalg.norm(F, axis=1)
    o = np.argsort(-Y, axis=1)[:, :2]
    n = len(F); f = np.zeros((n, g.shape[0]))
    top = Y[np.arange(n), o[:, 0]]; sec = np.maximum(tau * r, Y[np.arange(n), o[:, 1]])
    f[np.arange(n), o[:, 0]] = np.maximum(top - sec, 0)
    return f


def mazya(f, sp, R):
    """a level set A and h with h=1 on A, supp h in supp f, E(h) <= 12 R |A|"""
    pos = f[f > 0]
    for l in range(int(math.floor(math.log2(pos.min()))) - 2, int(math.ceil(math.log2(pos.max()))) + 1):
        A = f >= 2.0 ** (l + 1)
        if A.any():
            h = np.minimum(np.maximum(f - 2.0 ** l, 0), 2.0 ** l) / 2.0 ** l
            if sp.energy(h) <= 12 * R * A.sum() * (1 + 1e-9):
                return A, h
    return None


def claim3():
    ok = True
    for K in (8192, 10 ** 5, 10 ** 7, 10 ** 10):
        t = tau_of(K); P = 1.0 / K
        for q in (2, 2.4, 3, 4):
            ok &= exc(t, q) <= P * (1 + t ** -2) * gamma(q + 1) / t ** q * (1 + 1e-6)
        ok &= exc(t, 2) >= P * (2 - 12 / t ** 2) / t ** 2 * (1 - 1e-6)
        ok &= t * t <= 2 * math.log(K)
    record(3, "moments of (g-tau)_+ for K = 8192 .. 1e10", ok)
    # correlated second moment, J(xi) = K E (X-tau)_+^2 (Y-tau)_+^2 by 2D quadrature
    ok = True; worst = 0
    for K in (8192, 10 ** 6):
        t = tau_of(K)
        s = np.linspace(0, 7, 1401); h = s[1] - s[0]
        X, Yy = np.meshgrid(s, s)
        for c in (-.9, -.5, -.1, 0, .05, .1, .2, .3, .4, .5, .6, .8, .95):
            x, y = X + t, Yy + t
            den = np.exp(-(x * x - 2 * c * x * y + y * y) / (2 * (1 - c * c))) / (2 * math.pi * math.sqrt(1 - c * c))
            J = K * float((X ** 2 * Yy ** 2 * den).sum()) * h * h
            b = (308 / K + 167 * c * c) / t ** 4
            worst = max(worst, J / b); ok &= J <= b
    record(3, "fourth moment bound J(xi) <= (308/K + 167 xi^2)/tau^4", ok, f"max ratio {worst:.3f}")
    # expected energy and mass for one segment, Monte Carlo with K Gaussians in R^6
    rng = np.random.default_rng(3); ok = True; w1 = w2 = 0
    K = 200; t = tau_of(K)
    for _ in range(4):
        z0 = rng.normal(size=6); z1 = z0 + rng.normal(size=6) * .3
        en = ms = 0; N = 6000
        for _ in range(N):
            f = gap_functions(np.array([z0, z1]), rng.normal(size=(K, 6)), t)
            en += ((f[0] - f[1]) ** 2).sum(); ms += (f[0] ** 2).sum()
        r1 = en / N / ((z0 - z1) @ (z0 - z1)); r2 = ms / N * t * t / (z0 @ z0)
        w1 = max(w1, r1); w2 = max(w2, 1 / r2)
        ok &= r1 <= 2 and r2 >= .9 * math.exp(-1) * exc(t, 2) * K * t * t
    record(3, "energy <= 2|e|^2 and mass bound (Monte Carlo)", ok, f"largest energy ratio {w1:.3f}")
    # deterministic part on graphs: disjoint functions -> sets -> eigenvalues
    ok = True; nset = 0
    for nm, sp, m in testgraphs():
        F = sp.U[:, :m]
        f = gap_functions(F, rng.normal(size=(m, m)), tau_of(max(m, 23)))
        ok &= bool(((f > 0).sum(1) <= 1).all())
        idx = [i for i in range(m) if (f[:, i] > 0).any()]
        R = {i: sp.energy(f[:, i]) / (f[:, i] ** 2).sum() for i in idx}
        for cut in np.quantile(list(R.values()), [.3, .6, 1]):
            sel = [i for i in idx if R[i] <= cut]
            As = []
            for i in sel:
                got = mazya(f[:, i], sp, cut)
                ok &= got is not None
                if got:
                    As.append(got[0])
            if len(As) < 2:
                continue
            B = np.array([a / math.sqrt(a.sum()) for a in As])
            ev = np.linalg.eigvalsh(B @ sp.M @ B.T)
            ok &= int((ev >= (1 - TOL) / (24 * cut)).sum()) >= len(As) - 1
            nset += len(As)
    record(3, "level sets and the bound mu >= 1/(24 R) on graphs", ok, f"{nset} sets")
    # negative control: dropping the maximum over the other directions loses disjointness
    Y = np.maximum(F @ rng.normal(size=(400, m)).T - 1.0 * np.linalg.norm(F, axis=1)[:, None], 0)
    record(3, "negative control: plain thresholds are not disjoint", bool(((Y > 0).sum(1) > 1).any()))


# ------------------------------------------------------------------ claim 4: star maps
def star_params(s):
    q = s + 1
    th, gam, eps = 1 / q, 1 / q ** 2, 1 / (2 * q ** 4)
    T = math.ceil(math.log(4 * q ** 4) / math.log(1 + q ** -2))
    return dict(q=q, th=th, gam=gam, eps=eps, rho=th / 2, T=T, rp=th / (4 * T), sig=2 * q * q * math.log(2 * q ** 4))


def star_map(sp, F, a, m, Lam, s, par, chk):
    """carving of Lemma 4; returns u (n x cells, the omega_i of the proof), unit vectors, and tests its statements"""
    n, N = F.shape
    r = np.linalg.norm(F, axis=1); as_ = r ** 2; Fh = F / r[:, None]
    lg = np.log(r)
    D = np.sqrt((lg[:, None] - lg[None]) ** 2 + ((Fh[:, None] - Fh[None]) ** 2).sum(2))
    # scale invariant metric against the Euclidean one
    ee = ((F[sp.ea] - F[sp.eb]) ** 2).sum(1)
    chk["metric"] &= bool((np.minimum(as_[sp.ea], as_[sp.eb]) * D[sp.ea, sp.eb] ** 2 <= ee * (1 + 1e-6) + 1e-13).all())
    rho, rp, eps, gam, T = par["rho"], par["rp"], par["eps"], par["gam"], par["T"]
    chk["isotropy"] &= bool((((D <= .5) * as_[None]).sum(1) <= 64 / 49 + 1e-9).all())
    alive = np.ones(n, bool); C = np.zeros(n, bool); dC = np.full(n, np.inf)
    lost = np.zeros(n, bool); u = []; cen = []
    while True:
        mass = ((D <= rho) & alive[None]) @ as_
        cand = np.where(alive & (mass >= eps))[0]
        if len(cand) == 0:
            break
        y = int(cand[np.argmax(mass[cand])])
        g = [float(as_[(D[y] <= rho + 2 * t * rp) & alive].sum()) for t in range(T + 1)]
        t = next((t for t in range(T) if g[t + 1] <= (1 + gam) * g[t] * (1 + 1e-12)), None)
        chk["radius"] &= t is not None
        out = rho + (2 * t + 1) * rp
        cut = np.minimum(1, np.maximum(out - D[y], 0) / rp)
        if C.any():
            cut = cut * np.minimum(1, dC / rp)
        u.append(r * cut); cen.append(Fh[y])
        layer = alive & (D[y] <= out + rp) & ~(D[y] <= out - rp)
        lost |= layer
        C |= D[y] <= out; alive &= ~(D[y] <= out)
        dC = D[:, C].min(1)
    k = len(u)
    u = np.array(u).T if k else np.zeros((n, 1)); cen = np.array(cen) if k else np.zeros((1, N))
    chk["disjoint"] &= bool(((u > 0).sum(1) <= 1).all())
    chk["energyU"] &= sp.energy(u) <= 2 * (1 + 2 / rp) ** 2 * sp.energy(F) * (1 + TOL) + 1e-12
    chk["layers"] &= as_[lost].sum() <= gam * N * (1 + TOL)
    # leftover region Z' and the trace argument
    zeta = np.where(alive, 1.0, 0.0) if not C.any() else np.minimum(1, dC / rp) * alive
    Pi = sp.U[:, :m] @ sp.U[:, :m].T
    Kz = (F @ F.T) * np.exp(-par["sig"] * D ** 2) * np.outer(zeta, zeta)
    e1 = float((Kz * sp.L).sum()); fac = (1 + 1 / rp + math.sqrt(2 * par["sig"])) ** 2
    chk["energyK"] &= e1 <= fac * sp.energy(F) * (1 + TOL) + 1e-9
    chk["traceK"] &= float((Kz * Pi).sum()) <= math.sqrt(2 * eps) * m + 1e-9
    chk["gapK"] &= np.trace(Kz) - float((Kz * Pi).sum()) <= e1 / Lam + 1e-7
    zz = as_[zeta >= 1].sum()
    if "leftmass" in chk or par["q"] == 2 and par["eps"] > .1:
        chk["leftmass"] = max(zz, chk.get("leftmass", 0))
    chk["left"] &= zz <= np.trace(Kz) + 1e-9
    # approximation F ~ u * centre
    err = float(((F - u @ cen) ** 2).sum())
    full = np.isclose(u.sum(1), r, rtol=1e-12)
    chk["served"] &= bool((full | lost | (zeta >= 1)).all())
    chk["approx"] &= err <= par["th"] ** 2 * N + as_[~full].sum() + 1e-9
    chk["n"] += 1; chk["cells"] += k
    return u, cen


def scales(sp, m):
    Lam = sp.lam[m - 1]; out = []; s = 1
    while True:
        N = int((sp.lam[:m] <= Lam * 2.0 ** -s).sum())
        if N <= 1:
            return Lam, out
        out.append((s, N)); s += 1


def new_chk():
    c = {k: True for k in ("metric isotropy radius disjoint energyU layers energyK traceK gapK left served approx").split()}
    c["n"] = c["cells"] = 0
    return c


STARS = {}


def claim4():
    chk = new_chk()
    for nm, sp, m in testgraphs():
        Lam, sc = scales(sp, m); a = (sp.U[:, :m] ** 2).sum(1); lst = []
        for s, N in sc:
            u, cen = star_map(sp, sp.U[:, :N], a, m, Lam, s, star_params(s), chk)
            lst.append((s, N, u, cen))
        STARS[nm] = (sp, m, Lam, lst)
    for k, t in (("metric", "min|F| delta <= |dF|"), ("isotropy", "ball mass <= 64/49"), ("radius", "a slow growth radius exists"),
                 ("disjoint", "supports are disjoint"), ("energyU", "energy of the star map"), ("layers", "mass of the layers <= N/q^2"),
                 ("energyK", "energy of the leftover kernel"), ("traceK", "tr(K Pi) <= sqrt(2 eps) m"), ("gapK", "tr K(1-Pi) <= E/Lambda"),
                 ("left", "leftover mass <= tr K"), ("served", "every vertex is served, in a layer, or left over"), ("approx", "error of F ~ omega e")):
        record(4, t, chk[k])
    print(f"      {chk['n']} scales, {chk['cells']} cells")
    # the same statements for other parameters (they hold for all theta <= 1/2, gamma, eps), chosen to force a leftover region
    chk = new_chk(); left = 0
    for nm, (sp, m, Lam, lst) in STARS.items():
        for eps, gam in ((.3, .3), (.6, .2), (.9, .5)):
            T = math.ceil(math.log(2 / eps) / math.log(1 + gam))
            par = dict(q=2, th=.5, gam=gam, eps=eps, rho=.25, T=T, rp=.5 / (4 * T), sig=math.log(1 / eps) / (2 * .25 ** 2))
            for s, N, _, _ in lst:
                star_map(sp, sp.U[:, :N], None, m, Lam, s, par, chk)
                left += chk.pop("leftmass", 0) > .01
    record(4, "all statements again with parameters that force leftovers", all(chk[k] for k in chk if k not in ("n", "cells")) and left > 0,
           f"{chk['n']} runs, {left} with a leftover region")
    # negative control: a kernel without low energy violates the trace bound
    sp, m, Lam, lst = STARS["cube 6"]
    K = np.eye(sp.n)
    Pi = sp.U[:, :m] @ sp.U[:, :m].T
    record(4, "negative control: the identity kernel is not caught by m modes", np.trace(K) - (K * Pi).sum() > m)


# ------------------------------------------------------------------ claim 5: joint clustering
def mp_radius(D2):
    n = len(D2); r2 = np.zeros(n)
    for x in range(n):
        d = np.sort(D2[x]); c = np.cumsum(d)
        for i in range(1, n + 1):
            v = (1 + c[i - 1]) / i
            if i == n or v <= d[i]:
                r2[x] = v; break
    return np.sqrt(r2)


def cluster(D, r):
    cen = []
    for x in np.argsort(r, kind="stable"):
        if not cen or D[x, cen].min() > 4 * r[x]:
            cen.append(int(x))
    lab = np.argmin(D[:, cen], axis=1)
    return cen, lab


CLUST = {}


def claim5():
    rng = np.random.default_rng(9)
    ok = {k: True for k in "lip grid norm trace energy sum ncen cost scost".split()}
    worst = 0
    for nm, (sp, m, Lam, lst) in STARS.items():
        for s0 in (2, 4):
            use = [q for q in lst if q[0] >= s0]
            if not use:
                continue
            Phi = np.concatenate([u for _, _, u, _ in use], axis=1)
            G2 = (Phi ** 2).sum(1); D2 = np.maximum(G2[:, None] + G2[None] - 2 * Phi @ Phi.T, 0); np.fill_diagonal(D2, 0)
            D = np.sqrt(D2); r = mp_radius(D2)
            ok["lip"] &= bool((np.abs(r[:, None] - r[None]) <= D + 1e-6).all() and r.max() <= 1 + 1e-12)
            n = sp.n; G = np.zeros((n, n)); level = np.ceil(-np.log2(r) - 1e-12).astype(int)
            level = np.where(2.0 ** -level < r, level - 1, level); level = np.where(2.0 ** -(level + 1) >= r, level + 1, level)
            for j in np.unique(level):
                R = 2.0 ** -int(j); Y = level == j
                for _ in range(200):
                    b = np.ones(n); key = np.zeros((n, len(use)), int)
                    for t, (s, N, u, _) in enumerate(use):
                        beta = (s0 - 1) / (4 * s * s); h = R * math.sqrt((s0 - 1) / (128 * s * s))
                        tau = rng.uniform(0, h); v = u.max(1); br = u.argmax(1)
                        lev = np.floor((v - tau) / h).astype(int)
                        inn = v < tau
                        dist = np.where(inn, tau - v, np.minimum(v - tau - lev * h, tau + (lev + 1) * h - v))
                        b = np.minimum(b, np.minimum(1, np.maximum(dist, 0) / (beta * h)))
                        key[:, t] = np.where(inn, 0, 1 + br + u.shape[1] * np.maximum(lev, 0))
                    core = b >= 1
                    if (r[Y & core] ** 2).sum() >= .5 * (r[Y] ** 2).sum():
                        break
                else:
                    ok["grid"] = False
                _, lab = np.unique(key, axis=0, return_inverse=True); lab = lab.ravel()
                for q in np.unique(lab[Y & core]):
                    Q = lab == q
                    ok["grid"] &= D[np.ix_(Q, Q)].max() <= R / 8 + 1e-7
                    eta = (r[Q & Y & core] ** 2).sum(); psi = np.where(Q, b, 0); psi = psi / np.linalg.norm(psi)
                    G += eta * np.outer(psi, psi)
            Sr = float((r ** 2).sum())
            Eb = sum(sp.energy(u) / (((s0 - 1) / (4 * s * s)) ** 2 * (s0 - 1) / (128 * s * s)) for s, N, u, _ in use)
            Pi = sp.U[:, :m] @ sp.U[:, :m].T
            ok["norm"] &= np.linalg.eigvalsh(G)[-1] <= 2 + 1e-9
            ok["trace"] &= np.trace(G) >= .5 * Sr - 1e-9 and (G * Pi).sum() <= 2 * m + 1e-9
            ok["energy"] &= (G * sp.L).sum() <= 4 * Eb * (1 + TOL) + 1e-9
            ok["sum"] &= Sr <= 2 * (2 * m + 4 * Eb / Lam) + 1e-9
            cen, lab = cluster(D, r); cst = float((D[np.arange(n), np.array(cen)[lab]] ** 2).sum())
            ok["ncen"] &= len(cen) <= 4 * Sr + 1e-9; ok["cost"] &= cst <= 16 * Sr + 1e-9
            worst = max(worst, Sr / m)
            tot = lhs = 0
            for s, N, u, ce in use:
                F = sp.U[:, :N]
                for q in np.unique(lab):
                    Q = lab == q; lhs += float(((F[Q] - F[Q].mean(0)) ** 2).sum())
                tot += 2 * float(((F - u @ ce) ** 2).sum())
            ok["scost"] &= lhs <= tot + 4 * cst + 1e-8
            CLUST[nm] = lab
    for k, t in (("lip", "r is 1-Lipschitz and at most 1"), ("grid", "cells have diameter <= R/8, half of the mass is padded"), ("norm", "||G|| <= 2"),
                 ("trace", "tr G >= sum r^2/2 and tr(G Pi) <= 2m"), ("energy", "tr(G L) <= 4 sum E/(beta c)^2"),
                 ("sum", "sum r^2 <= 2(2m + 4 sum E/(beta c)^2/Lambda)"), ("ncen", "at most 4 sum r^2 centres"),
                 ("cost", "cost <= 16 sum r^2"), ("scost", "total cost over all scales")):
        record(5, t, ok[k])
    print(f"      largest sum r^2 / m = {worst:.3f}")
    D = np.abs(np.subtract.outer(np.arange(6.), np.arange(6.)))
    bad = 1.5 * mp_radius(D ** 2)
    record(5, "negative control: a radius that is 1.5 times too large is detected",
           abs(np.maximum(bad[:, None] ** 2 - D ** 2, 0).sum(1) - 1).min() > .1)


# ------------------------------------------------------------------ claim 1 and 6
def pdet_ratio(sp, lab, k):
    B = np.array([(lab == q) / math.sqrt((lab == q).sum()) for q in range(k)])
    ev = np.linalg.eigvalsh(B @ sp.M @ B.T)[1:]
    return math.exp((np.log(ev).sum() + np.log(sp.lam[1:k]).sum()) / (k - 1))


def partitions(n, k):
    def rec(i, lab, mx):
        if n - i < k - mx:
            return
        if i == n:
            if mx == k:
                yield np.array(lab)
            return
        for c in range(min(mx + 1, k)):
            lab.append(c)
            yield from rec(i + 1, lab, max(mx, c + 1))
            lab.pop()
    yield from rec(0, [], 0)


def claim6():
    rng = np.random.default_rng(11)
    ok = {k: True for k in "count minor merge final".split()}; nocost = 0
    for nm, (sp, m, Lam, lst) in STARS.items():
        labs = [CLUST[nm]] if nm in CLUST else []
        labs += [rng.integers(0, 12, sp.n), np.arange(sp.n) // 3]
        for lab in labs:
            _, lab = np.unique(lab, return_inverse=True); K = lab.max() + 1
            B = np.array([(lab == q) / math.sqrt((lab == q).sum()) for q in range(K)])
            ev = np.linalg.eigvalsh(B @ sp.M @ B.T)
            for s, N, _, _ in lst:
                F = sp.U[:, :N]; cost = N - ((B @ F) ** 2).sum()
                ok["count"] &= int((ev >= 2.0 ** (s - 1) / Lam * (1 - TOL)).sum()) >= N - 1 - 2 * cost - 1e-7
                nocost += int((ev >= 2.0 ** (s - 1) / Lam * (1 - TOL)).sum()) < N - 1
    # two families, Cauchy-Binet, rounding with p = 1/2, principal minor
    for t in range(12):
        n = 9; sp = Spec(*g_random(n, rng)); k = int(rng.integers(2, 5))
        fam = []
        for _ in range(2):
            lab = rng.integers(0, k + 1, n)
            fam += [lab == q for q in range(k + 1) if (lab == q).any()]
        B = np.array([s / math.sqrt(s.sum()) for s in fam]); K = len(B)
        ev = np.sort(np.linalg.eigvalsh(B @ sp.M @ B.T))[::-1]
        best = max(itertools.combinations(range(K), k - 1), key=lambda I: np.linalg.det((B @ sp.M @ B.T)[np.ix_(I, I)]))
        d = np.linalg.det((B @ sp.M @ B.T)[np.ix_(best, best)])
        ok["merge"] &= d >= np.prod(ev[:k - 1]) / math.comb(K, k - 1) * (1 - 1e-6) - 1e-12
        goal = d / 2 ** (k - 1); found = False
        opts = [[i for i, I in enumerate(best) if fam[I][x]] + [k - 1] * (2 - sum(fam[I][x] for I in best)) for x in range(n)]
        for asg in itertools.product(*[sorted(set(o)) for o in opts]):
            lab = np.array(asg)
            if len(set(asg)) < k:
                continue
            C = np.array([(lab == q) / math.sqrt((lab == q).sum()) for q in range(k)]); W = C @ sp.M @ C.T
            dm = np.linalg.det(W[:-1, :-1]); pd = np.prod(np.linalg.eigvalsh(W)[1:])
            ok["minor"] &= abs(pd - dm * n / (lab == k - 1).sum()) <= 1e-6 * pd + 1e-12
            if dm >= goal * (1 - 1e-9):
                found = True; break
        ok["final"] &= found
    record(6, "eigenvalue count >= N_s - 1 - 2 cost_s at every scale", ok["count"])
    record(6, "Cauchy-Binet selection from two overlapping families", ok["merge"])
    record(6, "rounding with p = 1/2 gives k disjoint cells", ok["final"])
    record(6, "pdet = principal minor times n/|C|", ok["minor"])
    record(6, "negative control: the count without the cost term fails", nocost > 0, f"{nocost} violations found")


LOG2C = 6_000_000                                # c = 2^(-LOG2C)


def constants(log2c):
    """interval check of the constants of the proof; list of (name, truth)"""
    I = lambda a, b=1: iv.mpf(a) / iv.mpf(b)
    e = iv.exp(1); ln = iv.log; out = []
    def gt(name, a, b):
        out.append((name, iv.mpf(a).a > iv.mpf(b).b))
    # P(g > 3.66) > 1/8192 from the Mills lower bound phi(t) t/(t^2+1) is too weak, use a lower Riemann sum
    S = I(0); h = I(1, 200)
    for i in range(1, 600):
        x = I(366, 100) + h * i
        S += h * iv.exp(-x * x / 2)
    gt("P(g>3.66) > 1/8192", S / iv.sqrt(2 * iv.pi), I(1, 8192))
    t2 = I(366, 100) ** 2; f = 1 + 1 / t2
    gt("mass constant (2-12/tau^2)/e > 0.40", (2 - 12 / t2) / e, I(40, 100))
    gt("fourth moment, constant part < 308", 308, (6 * f) ** 2 * e ** 2)
    gt("fourth moment, c^2 part < 167", 167, (6 * f) ** 2 * 4)
    gt("fourth moment, |c|>1/2 < 167", 167, 24 * f * 4)
    gt("energy, radial part < 1", 1, 2 * 2 * f / t2)
    a, b = I(1, 2500), I(1, 100)
    gt("number of good functions > k", 4096 * (I(40, 100) - 475 * a - 2 * b) * 4 * a, 1)
    gt("tau^2/b <= 2600 ln k needs ln 4096 <= 12 ln 2", ln(2) * 12 + I(1, 10 ** 9), ln(4096))
    # star maps and clustering from scale 100 on, s in [100, 399] summed, tail by ratio
    s0 = 100; Sr = I(0); err = I(0)
    for s in range(s0, 400):
        q = I(s + 1); p2 = iv.mpf(2) ** (-s)
        T = ln(4 * q ** 4) / ln(1 + 1 / q ** 2) + 1
        ir = 4 * q * T; sig2 = 2 * q * iv.sqrt(ln(2 * q ** 4))
        be = I(s0 - 1, 4 * s * s); c2 = I(s0 - 1, 128 * s * s)
        Sr += 8 * (1 + 2 * ir) ** 2 * p2 / (be ** 2 * c2)
        err += 3 / q ** 2 + (1 + ir + sig2) ** 2 * p2
    q = I(401); tail = I(0)
    # for q >= 101: T <= q^3, so the two terms are at most 1.4 q^14 2^-s and 25 q^8 2^-s, ratio of terms < 0.6
    gt("4 ln q + 1.4 < q/4 at q = 101", I(101, 4), 4 * ln(101) + I(14, 10))
    gt("ratio of the tail terms < 0.6", I(6, 10), (1 + I(1, 101)) ** 14 / 2)
    gt("8*81*2048/99^3 < 1.4", I(14, 10), I(8 * 81 * 2048, 99 ** 3))
    tail = I(5, 2) * I(14, 10) * q ** 14 * iv.mpf(2) ** (-400)
    Sr = 2 * (2 + Sr + tail)
    err += 3 / I(400) + I(5, 2) * 25 * q ** 8 * iv.mpf(2) ** (-400)
    gt("sum r^2 < 4.1 m", I(41, 10), Sr)
    D = 99 + 2 * err + 64 * I(41, 10)
    gt("sum over scales of the cost < 362 m", 362, D)
    K = 2 * (4 * I(41, 10) * 4096 + 1)
    gt("number of sets < 134400 (k-1)", 134400, K)
    logloss = ln(62400 * 4 * 2 * e * 134400) / ln(2) + 2 * 8192 * 362
    gt("total loss < 2^%d" % log2c, log2c, logloss)
    gt("case n < 4096 k", iv.mpf(log2c), ln(8192 * e / ln(2)) / ln(2))
    return out


def claim1():
    for nm, t in constants(LOG2C):
        record(1, "interval: " + nm, t)
    rng = np.random.default_rng(21); lo = {}; ok = True
    for n in (4, 5, 6, 7):
        for _ in range(6 if n < 7 else 3):
            sp = Spec(*g_random(n, rng, float(rng.uniform(0, 4))))
            for k in range(2, n):
                b = max(pdet_ratio(sp, lab, k) for lab in partitions(n, k))
                lo[k] = min(lo.get(k, 9), b); ok &= b <= 1 + 1e-7 and math.log2(b * math.log(k)) >= -LOG2C
    record(1, "all partitions of small random graphs, smallest rho per k", ok, " ".join(f"k={k}:{v:.3f}" for k, v in lo.items()))
    record(1, "negative control: c = 2^(-5000000) is not certified by these constants", not all(t for _, t in constants(5_000_000)))


if __name__ == "__main__":
    for i, f in ((1, claim1), (2, claim2), (3, claim3), (4, claim4), (5, claim5), (6, claim6)):
        print(f"--- claim {i}, {time.time() - T0:.0f} s"); f()
    names = {1: "Theorem, constants of the proof and small graphs", 2: "rounding lemma", 3: "localized sets at one scale",
             4: "star maps at every scale", 5: "one clustering for all scales", 6: "counting, selection and merger"}
    good = True
    for c in sorted(names):
        t = bool(RES.get(c)) and all(RES[c]); good &= t
        print(f"CLAIM {c}: {'PASS' if t else 'FAIL'} {names[c]}")
    sys.exit(0 if good else 1)
