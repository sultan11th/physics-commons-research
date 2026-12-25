#!/usr/bin/env python3
"""Checks for: every absolutely PPT state on C^m x C^n, m,n>=3, satisfies the covariance matrix criterion.
Run: python3 -I verify.py   (numpy, scipy).  Notation and lemma numbers follow proof.md.
Exact parts use Fractions, or integers below 2^53 followed by a few float operations with a margin of 1e-6."""
import itertools, math, sys, time
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog, minimize
T0 = time.time(); RES = {}
def report(k, ok, txt):
    RES[k] = bool(ok); print("CLAIM %d: %s  %s  [%.0fs]" % (k, "PASS" if ok else "FAIL", txt, time.time() - T0), flush=True)
tri = lambda k: k * (k - 1) // 2

# ---------------------------------------------------------------- spectra and polytopes
def gvec(v, d):
    """g[i] = value of the inequality of Lemma 5 for the vector v on the spectrum (1^i, 0^(d-i))."""
    mu = [a * a for a in v]
    for a, b in itertools.combinations(v, 2): mu += [a * b, -a * b]
    mu = sorted(mu + [0] * (d - len(mu))); g = [0]
    for x in mu: g.append(g[-1] + x)
    return g
def rank(M):
    M = [r[:] for r in M]; k = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(k, len(M)) if M[i][c]), None)
        if p is None: continue
        M[k], M[p] = M[p], M[k]
        for i in range(k + 1, len(M)):
            if M[i][c]:
                a, b = M[k][c], M[i][c]; M[i] = [a * x - b * y for x, y in zip(M[i], M[k])]
        k += 1
    return k
def rays_dd(d, vs):
    """Extreme rays (exact integers) of {x>=0, g_v.x>=0 for v in vs}, x = weights of the indicators (1^i,0^(d-i))."""
    R = {((i, 1),) for i in range(1, d + 1)}; Gs = []
    for v in vs:
        g = gvec(v, d); Gs.append(g); val = {r: sum(g[i] * c for i, c in r) for r in R}
        P = [r for r in R if val[r] > 0]; N = [r for r in R if val[r] < 0]; new = {r for r in R if val[r] >= 0}
        for p in P:
            sp = {i for i, _ in p}
            for q in N:
                if len(sp.union(i for i, _ in q)) > len(Gs) + 1: continue
                e = {}
                for i, c in p: e[i] = e.get(i, 0) - val[q] * c
                for i, c in q: e[i] = e.get(i, 0) + val[p] * c
                t = 0
                for c in e.values(): t = math.gcd(t, c)
                z = tuple(sorted((i, c // t) for i, c in e.items()))
                if z in new: continue
                S = [i for i, _ in z]; tight = [[h[i] for i in S] for h in Gs if sum(h[i] * c for i, c in z) == 0]
                if rank(tight) == len(S) - 1: new.add(z)
        R = new
    return R
def rays_two(d, v1, v2):
    """All candidates for extreme rays for two inequalities, vectorised: index array I and integer weights X (3 columns)."""
    g = np.array([gvec(v1, d), gvec(v2, d)], dtype=np.int64); n = np.arange(1, d + 1); out = []
    for i in n:
        if (g[:, i] >= 0).all(): out.append(np.array([[i, i, i, 1, 0, 0]]))
    i, j = [a.ravel() + 1 for a in np.triu_indices(d, 1)]
    for l in (0, 1):
        s = g[l, i] * g[l, j] < 0; a, b = i[s], j[s]; x, y = abs(g[l, b]), abs(g[l, a]); o = 1 - l
        k = g[o, a] * x + g[o, b] * y >= 0
        out.append(np.c_[a, b, b, x, y, 0 * x][k])
    for a in n[:-2]:                      # support a<b<c, both tight
        b, c = [t.ravel() + a + 1 for t in np.triu_indices(d - a, 1)]
        X = np.c_[g[0, b] * g[1, c] - g[0, c] * g[1, b], g[0, c] * g[1, a] - g[0, a] * g[1, c], g[0, a] * g[1, b] - g[0, b] * g[1, a]]
        s = (X > 0).all(1) | (X < 0).all(1)
        out.append(np.c_[0 * b[s] + a, b[s], c[s], abs(X[s])])
    Z = np.concatenate(out); return Z[:, :3], Z[:, 3:]

# ---------------------------------------------------------------- Proposition 1 (criterion h)
def hmin(X, Y, k):
    """min of h(x,y)=(1-x)(1-y)+x^2+k y^2 on [0,X]x[0,Y] (exact for Fractions). x is eliminated, the rest is piecewise quadratic."""
    def h(y):
        x = min((1 - y) / 2, X); return (1 - x) * (1 - y) + x * x + k * y * y
    c = [0 * Y, Y, 1 - 2 * X, (1 - X) / (2 * k)] + ([1 / (4 * k - 1)] if 4 * k > 1 else [])
    return min(h(min(Y, max(0 * Y, y))) for y in c)
def quality_vec(m, n, I, W):
    """(m+1) Delta / min h for all rays, without spike splitting. Integers stay below 2^53, checked."""
    d = m * n; T = (I * W).sum(1); Q = np.zeros(len(I), dtype=np.int64)
    for a in range(3):
        for b in range(3): Q += W[:, a] * W[:, b] * np.minimum(I[:, a], I[:, b])
    assert float(Q.max()) * d < 2**53 and float(T.max())**2 < 2**53
    A = (W * np.maximum(0, I - (d - n))).sum(1); B = (W * np.maximum(0, I - (d - m))).sum(1)
    De = (d * Q - T * T) / (T * T); X = 1 - A * m / T; Y = 1 - B * n / T; k = (m - 1) / (n - 1)
    def h(y):
        x = np.minimum((1 - y) / 2, X); return (1 - x) * (1 - y) + x * x + k * y * y
    c = [0 * Y, Y, 1 - 2 * X, (1 - X) / (2 * k)] + ([0 * Y + 1 / (4 * k - 1)] if 4 * k > 1 else [])
    return (m + 1) * De / np.min([h(np.clip(y, 0, Y)) for y in c], axis=0)
def spectrum(d, ray):
    lam = [0] * d
    for i, c in ray:
        for j in range(i): lam[j] += c
    return lam
def quality(m, n, lam, split, thr=None):
    """Best ratio over the spike thresholds g (Lemma 4). thr: purity threshold of Proposition 2 instead of h. Exact."""
    d = m * n; best = F(10**6); lv = sorted(set(lam))
    gs = lv + [a + (b - a) * F(i, 6) for a, b in zip(lv, lv[1:]) for i in range(1, 6)] if split else [lv[-1]]
    for g in gs:
        X = [min(x, g) for x in lam]; sh = F(sum(lam) - sum(X)) / m; Y = [x - sh for x in X]
        if Y[-1] < 0: continue
        T = sum(Y)
        if T == 0: return F(0)            # pure mixture of spike states
        De = d * sum(y * y for y in Y) / T**2 - 1
        q = De / thr if thr else (m + 1) * De / hmin(1 - m * sum(Y[-n:]) / T, 1 - n * sum(Y[-m:]) / T, F(m - 1, n - 1))
        best = min(best, q)
    return best

# ================================================================= CLAIM 2: Lemmas 2 and 3, Proposition 1 (random tests)
rng = np.random.default_rng(8555)
def herm(m, r=None):
    z = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
    if r: z[r:, :] = 0; z[:, r:] = 0
    z = z + z.conj().T; return z - np.trace(z).real / m * np.eye(m)
def minvar(A):
    """numerical minimum of the total variance over pure states (multi start). An overestimate is possible, never an underestimate."""
    m = A[0].shape[0]; S = sum(a @ a for a in A); A = np.array(A)
    def f(x):
        p = x[:m] + 1j * x[m:]; nn = (p.conj() @ p).real; Ap = A @ p; e = (Ap @ p.conj()).real / nn; s = (p.conj() @ S @ p).real / nn
        g = 2 * (S @ p - s * p) / nn - 4 * (e @ (Ap - e[:, None] * p)) / nn
        return s - e @ e, np.r_[g.real, g.imag]
    return min(minimize(f, rng.normal(size=2 * m), jac=True, method="BFGS").fun for _ in range(12))
def paulis():
    s = [np.array(x, complex) for x in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; e = np.eye(2)
    return [np.kron(s[0], e), np.kron(s[1], e), np.kron(s[2], s[0]), np.kron(s[2], s[1]), np.kron(s[2], s[2])]
def family(m, kind):
    if kind == 0: return [herm(m) for _ in range(rng.integers(1, 7))]
    if kind == 1: return [herm(m, 2) for _ in range(3)]
    if kind == 2: return [rng.uniform(.6, 1) * herm(m) / 4 for _ in range(m * m - 1)]
    v = rng.normal(size=(2 * m - 2, m)) + 1j * rng.normal(size=(2 * m - 2, m)); v[:, 0] = 0; e = np.eye(m)[0]
    return [np.outer(e, x.conj()) + np.outer(x, e) for x in v]
def norm_data(A):
    m = A[0].shape[0]; U = minvar(A); S = sum(a @ a for a in A); D = S - U * np.eye(m); dA = np.trace(D).real
    a = [x / math.sqrt(dA) for x in A]; G = np.array([[np.trace(x @ y).real for y in a] for x in a]); w = D / dA
    return U, dA, a, G, w, U / dA
slack = 9; worst = 9; ncase = 0; n33 = 0
for it in range(60):
    m = int(rng.integers(3, 6)); n = int(rng.integers(m, 7)); fa = [family(m, it % 4), family(n, (it // 4) % 4)]
    if m == 4 and it % 3 == 0: fa[0] = [x / 2 for x in paulis()]
    if n == 4 and it % 2 == 0: fa[1] = [x / 2 for x in paulis()]
    L = min(len(fa[0]), len(fa[1])); fa = [f[:L] for f in fa]; ds = [norm_data(f) for f in fa]
    for (U, dA, a, G, w, u), q in zip(ds, (m, n)):
        ev = np.linalg.eigvalsh(w); z = math.sqrt(q / (q - 1) * max(0, (ev**2).sum() - 1 / q))
        slack = min(slack, ev[0], 1 - np.linalg.eigvalsh(G)[-1], q + 1 - np.trace(G), 1 - z / (q + 2) - u)
    (UA, dA, a, GA, wA, uA), (UB, dB, b, GB, wB, uB) = ds
    K = sum(np.kron(x, y) for x, y in zip(a, b)); slack = min(slack, 1 + min(m * uA, n * uB) - np.linalg.norm(K)**2)
    d = m * n; O = [np.kron(x, np.eye(n)) + np.kron(np.eye(m), y) for x, y in zip(*fa)]; SO = sum(o @ o for o in O)
    # adversarial state: gradient descent of the total variance inside the purity ball given by Proposition 1, then a check of the conclusion
    k = (m - 1) / (n - 1); De = .199 if m == n == 3 else hmin(1.0, 1.0, k) / (m + 1); rho = np.eye(d) / d; rad = math.sqrt(De / d)
    for _ in range(40):
        e = [np.trace(rho @ o).real for o in O]; g = SO - 2 * sum(x * o for x, o in zip(e, O)); g = g - np.trace(g).real / d * np.eye(d)
        cand = np.eye(d) / d - rad * g / np.linalg.norm(g); ev, V = np.linalg.eigh(cand); ev = np.maximum(ev, 0); cand = (V * (ev / ev.sum())) @ V.conj().T
        if d * np.trace(cand @ cand).real - 1 > De: cand = np.eye(d) / d + (cand - np.eye(d) / d) * math.sqrt(De / (d * np.trace(cand @ cand).real - 1))
        rho = cand
    var = np.trace(rho @ SO).real - sum(np.trace(rho @ o).real**2 for o in O)
    n33 += m == n == 3
    worst = min(worst, (var - UA - UB) / (dA / m + dB / n)); ncase += 1
report(2, slack > -1e-5 and worst > -1e-5, "Lemmas 2, 3 and Props 1, 2: %d operator families (%d with m=n=3), min slack of the lemmas %.2g, min normalised (variance sum - bound) on adversarial states %.3f" % (ncase, n33, slack, worst))

# ================================================================= CLAIM 3: Proposition 2 (m=n=3, purity 9 Tr rho^2 - 1 <= 199/1000), exact
De = F(199, 1000); w0 = F(17, 100)
# case B of the proof: 2 z r > 1 - w forces w > w0, then (1-w)^2/2 - w > 4 (De - w)
cB = 4 * w0 < (1 - w0)**2 and (1 - De)**2 / 2 - De > 4 * (De - w0)
# case A, r < 1/10
cA0 = F(99, 100)**2 - 4 * De > 0 and F(99, 100)**2 - F(198, 1000) - 4 * De + F(3, 5) * De > 0
# case A, r >= 1/10: derivative in z at z = 1 is negative (two ranges of r), then the convex polynomial p is bounded by a tangent line
rmax = F(4462, 10000)
cA1 = rmax**2 > De and 2 * F(1, 10) * (1 - F(1, 5) - F(1, 25)) > F(3, 5) * (De - F(1, 100)) and 2 * F(1, 5) * (1 - rmax - rmax**2) > F(3, 5) * (De - F(1, 25))
p = lambda r: (1 - r - r * r)**2 - F(17, 5) * (De - r * r); dp = lambda r: 4 * r**3 + 6 * r * r + F(24, 5) * r - 2
r0 = F(2911, 10000); tang = min(p(r0) + dp(r0) * (F(1, 10) - r0), p(r0) + dp(r0) * (rmax - r0)); cA2 = tang > 0
# smallest lower bound for F over the cases z = 0, A (r < 1/10), A (r >= 1/10), B. Exact, printed rounded down
low = min(1 - 4 * De, F(99, 100)**2 - 4 * De, F(99, 100)**2 - F(198, 1000) - 4 * De + F(3, 5) * De, tang, (1 - De)**2 / 2 - De - 4 * (De - w0))
g = np.linspace(0, 1, 41); X, Yy, Z, Wv = np.meshgrid(g, g, g[1:], np.linspace(0, .199, 60), indexing="ij"); ok = X**2 + Yy**2 <= 2 * Z**2 * Wv
gridmin = (((1 - X - Wv) * (1 - Yy - Wv) - (4 - .6 * Z) * (.199 - Wv))[ok]).min()
bad = (((1 - X - Wv) * (1 - Yy - Wv) - (4 - .6 * Z) * (.215 - Wv))[ok]).min()
report(3, cA0 and cA1 and cA2 and cB and low > 0 and gridmin >= low and bad < 0, "Prop 2 exact inequalities hold, proved lower bound %.4f for the margin (rounded down), smallest value on a coarse grid %.4f (not the true minimum), control threshold 0.215 gives %.4f < 0" % (math.floor(low * 10**4) / 10**4, gridmin, bad))

# ================================================================= CLAIM 4: Proposition 3, all n >= N0(m) for 3<=m<=15 and all n>=m for m>=16, exact
def S(m): return F(5) if m == 3 else F(11, 2) + sum(F(2, 2 * k + 1) for k in range(3, m - 1))
def L0(m): return 1 - min(F(k) if m <= tri(k + 1) else F(m * k, tri(k + 1)) for k in range(2, m + 1)) / m
def large_ok(m, n):
    R = F(m + 1, m * n) * (S(m) + F(m, 2 * (m - 1))); l = L0(m); one = F(1)
    f = lambda L, s: L - L * L / 4 - max(F(0), 2 * s * F(m + 1, m - 1) - L)**2 / (4 * (m + 1))
    g = lambda L, s: L - L * L / 4 - L * (1 - s) / n
    return n >= 5 and min(f(l, l), f(one, one), g(l, F(0)), g(l, l), g(one, one)) >= R
N0 = {3: 41, 4: 28, 5: 24, 6: 19, 7: 19, 8: 19, 9: 18, 10: 17, 11: 17, 12: 17, 13: 17, 14: 17, 15: 16}
t = all(large_ok(m, n) for m, n in N0.items())
rhs = lambda m: F(m + 1, m * m) * (S(m) + F(m, 2 * (m - 1)))
t16 = L0(16) >= F(2, 3) and S(16) >= 7 and rhs(16) <= F(5, 9) - F(2, 48) and F(2, 3) - (F(1, 4) + F(19, 15)**2 / 68) * F(4, 9) >= F(5, 9) - F(2, 48)
tm = all(large_ok(m, m) for m in range(16, 200))
def smax_lp(m):   # independent: random decreasing z with Z(j_k)<=k never exceeds S(m) in sum of squares
    M = tri(m + 1); best = 0
    for _ in range(300):
        c = np.sort(rng.exponential(size=M)**rng.uniform(.5, 3))[::-1]; Zc = np.cumsum(c); sc = min([k / Zc[tri(k) - 1] for k in range(2, m + 1)] + [m / Zc[-1]]); best = max(best, ((c * sc)**2).sum())
    return best
tl = all(smax_lp(m) <= float(S(m)) + 1e-9 for m in (3, 4, 5, 8))
report(4, t and t16 and tm and tl and not large_ok(3, 40), "Prop 3: thresholds N0 confirmed, base case m=16 exact, sampled m=n up to 199, control (3,40) not covered")

# ================================================================= CLAIM 5: Proposition 4, the finite list, all m<=n<N0(m)
one = lambda k: (1,) * k
SPECIAL = {(3, 3): [(1, 1), (2, 1), one(3), (2, 2, 1), (3, 2, 2), (2, 1, 1), (3, 3, 1)], (3, 4): [(1, 1), (2, 1), one(3), (2, 2, 1), (3, 2, 2)],
           (3, 5): [(1, 1), (2, 1), one(3), (2, 2, 1)], (3, 6): [(1, 1), (2, 1), one(3)], (4, 4): [(1, 1), (2, 1), one(3), one(4)],
           (4, 5): [(1, 1), (2, 1), one(3), one(4)], (5, 5): [(1, 1), one(3), one(5)]}
nfl = 0; dev = 0.; rows = []; pairs = [(m, n) for m in N0 for n in range(m, N0[m])]
for m, n in pairs:
    d = m * n
    if (m, n) in SPECIAL:
        R = rays_dd(d, SPECIAL[m, n]); q = max(quality(m, n, spectrum(d, r), True, F(199, 1000) if (m, n) == (3, 3) else None) for r in R)
        rows.append((m, n, "+".join("".join(map(str, v)) for v in SPECIAL[m, n]) + " split", len(R), float(q), q < 1, q)); continue
    best = None
    for ks in ((3, m), (4, m), (2, m)):
        if ks[0] >= ks[1]: continue
        I, W = rays_two(d, one(ks[0]), one(ks[1])); qv = quality_vec(m, n, I, W); q = float(qv.max())
        if best is None or q < best[4]: best = (m, n, "G%d+G%d" % ks, len(I), q, q < 1 - 1e-6)
        if best[5]:                       # the 20 rays with the largest floating point ratio once more, with fractions
            top = np.argsort(qv)[-20:]; ex = [quality(m, n, spectrum(d, [(int(i), int(w)) for i, w in zip(I[t], W[t]) if w]), False) for t in top]
            nfl += 1; dev = max(dev, max(abs(float(e) - qv[t]) for e, t in zip(ex, top))); best += (max(ex),); break
    if not best[5]:
        R = rays_dd(d, [one(2), one(3), one(m)]); q = max(quality(m, n, spectrum(d, r), False) for r in R)
        best = (m, n, "G2+G3+G%d" % m, len(R), float(q), q < 1, q)
    rows.append(best)
try:
    with open("runs/finite_pairs.csv", "w") as f:
        f.write("m,n,inequalities,rays,worst_ratio,exact_worst_ratio\n"); [f.write("%d,%d,%s,%d,%.6f,%s\n" % (r[:5] + (r[6],))) for r in rows]
except OSError: pass
w = max(rows, key=lambda r: r[4])
w2 = max((r for r in rows if r[2].count('G') == 2), key=lambda r: r[6])
report(5, len(rows) == 152 and all(r[5] and r[6] < 1 for r in rows) and dev < 1e-9, "%d pairs, %d extreme spectra, largest ratio %.4f at (%d,%d) (must be < 1). %d pairs use floats with margin 1e-6, their top 20 rays agree with fractions within %.0e, closest %s at (%d,%d)" % (len(rows), sum(r[3] for r in rows), w[4], w[0], w[1], nfl, dev, w2[6], w2[0], w2[1]))

# ================================================================= CLAIM 6: Lemma 5 and completeness of the ray lists
okl = True
for m, n in ((3, 3), (3, 4), (4, 4), (5, 5), (3, 7)):       # LP optimum over the polytope = maximum over the rays
    d = m * n; vs = SPECIAL.get((m, n), [one(3), (1, 1)]); G = np.array([gvec(v, d)[1:] for v in vs], float)
    if (m, n) == (3, 7): I, W = rays_two(d, *vs); Rm = np.zeros((len(I), d)); [np.add.at(Rm, (np.arange(len(I)), I[:, a] - 1), W[:, a]) for a in range(3)]
    else:
        R = list(rays_dd(d, vs)); Rm = np.zeros((len(R), d))
        for a, r in enumerate(R):
            for i, c in r: Rm[a, i - 1] = c
    idx = np.arange(1, d + 1); Rm = Rm / (Rm @ idx)[:, None]
    for _ in range(40):
        c = rng.normal(size=d) * idx; lp = linprog(-c, A_ub=-G, b_ub=np.zeros(len(G)), A_eq=[idx], b_eq=[1]); okl &= abs(-lp.fun - (Rm @ c).max()) < 1e-7
def ptmin(lam, v, m, n):      # smallest eigenvalue of the partial transpose for the unitary that pairs lam with |v><v|^Gamma
    d = m * n; vec = np.zeros(d); vec[[i * n + i for i in range(m)]] = v; P = np.outer(vec, vec).reshape(m, n, m, n).transpose(0, 3, 2, 1).reshape(d, d)
    ev, V = np.linalg.eigh(P); rho = (V * np.sort(lam)[::-1]) @ V.T
    return np.linalg.eigvalsh(rho.reshape(m, n, m, n).transpose(0, 3, 2, 1).reshape(d, d))[0]
for _ in range(200):          # a spectrum that violates an inequality of Lemma 5 is not APPT: explicit unitary
    m = int(rng.integers(3, 5)); n = int(rng.integers(m, 6)); d = m * n; lam = np.sort(rng.exponential(size=d) + rng.uniform(0, 1))[::-1]; v = rng.integers(1, 5, size=m)
    val = lam @ np.diff(gvec(tuple(int(x) for x in v), d))
    if val < -1e-9: okl &= ptmin(lam, v, m, n) < 0

# ================================================================= CLAIM 6 (continued): Lemma 4 and negative controls
okc = True; mins = 9
for it in range(24):
    m = int(rng.integers(3, 5)); n = int(rng.integers(m, 6)); fa = [family(m, it % 4), family(n, it % 4)]; L = min(map(len, fa)); fa = [f[:L] for f in fa]
    UA, UB = minvar(fa[0]), minvar(fa[1]); O = [np.kron(x, np.eye(n)) + np.kron(np.eye(m), y) for x, y in zip(*fa)]; SO = sum(o @ o for o in O); d = m * n
    phi = np.linalg.eigh(SO)[1][:, 0]; rho = (np.eye(d) + m * np.outer(phi, phi.conj())) / (d + m)
    mins = min(mins, (np.trace(rho @ SO).real - sum(np.trace(rho @ o).real**2 for o in O) - UA - UB) / (UA + UB + 1))
def gm(m):                    # orthonormal traceless basis
    B = []
    for i in range(m):
        for j in range(i): E = np.zeros((m, m), complex); E[i, j] = 1; B += [(E + E.T) / 2**.5, (1j * E - 1j * E.T) / 2**.5]
    for k in range(1, m): B.append(np.diag([1.] * k + [-k] + [0] * (m - k - 1)) / (k * (k + 1))**.5)
    return B
def iso(m, pp):               # variance sum minus bound for the isotropic state, observables G_a x 1 - 1 x G_a^T, bound 2(m-1)
    v = np.eye(m).ravel() / m**.5; rho = (1 - pp) * np.eye(m * m) / m**2 + pp * np.outer(v, v); O = [np.kron(x, np.eye(m)) - np.kron(np.eye(m), x.T) for x in gm(m)]
    return sum(np.trace(rho @ o @ o).real - np.trace(rho @ o).real**2 for o in O) - 2 * (m - 1)
ctrl = [iso(m, 1 / (m + 1) + .01) < -1e-6 and iso(m, 1 / (m + 1) - .01) > 1e-6 for m in (3, 4, 5)]
lamb = [5] + [1] * 8          # not APPT: must be rejected by the inequalities and by the criterion
c2 = sum(a * b for a, b in zip(lamb, np.diff(gvec((1, 1), 9)))) < 0 and quality(3, 3, lamb, True, F(199, 1000)) > 1
I, W = rays_two(16, one(2), one(4)); c3 = quality_vec(4, 4, I, W).max() > 1       # too weak a polytope must fail
report(6, okl and mins > -1e-6 and all(ctrl) and c2 and c3, "Lemma 5 and ray lists (200 linear programs), Lemma 4 on random families (min %.3g), controls: isotropic states (m=3,4,5) violate at p=1/(m+1)+0.01 and not at p=1/(m+1)-0.01, spectrum (5,1^8) and the polytope G2+G4 for (4,4) are rejected" % mins)
report(1, len(RES) == 5 and all(RES.values()), "(conjunction of the other claims, not a separate test) Theorem: every absolutely PPT state on C^m x C^n, m,n>=3, satisfies the CMC. Follows from proof.md with the inputs of claims 3, 4 and 5")
print("ALL PASS" if all(RES.values()) else "SOME CLAIM FAILED"); sys.exit(0 if all(RES.values()) else 1)
