#!/usr/bin/env python3
"""Checks for PC-6506 (steep Mie pairs). Run: python3 -I verify.py [processes]   (needs numpy, scipy, sympy)

Claims 1 to 4 and 6 are proved in proof.md. For them this program checks the exact algebra used by the proof (sympy,
integers) and compares with an independent floating-point minimization over all lattices at (n,m)=(96,48).
Claim 5 is a rigorous computation (exact rationals and outward-rounded interval arithmetic): a certificate
(certificate.json) of rational Gram matrices is checked against lower bounds that hold for the whole BCT family (FCC included) and the whole SH family. The search is not rerun.
"""
import itertools, json, math, os, sys, time
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
from multiprocessing import Pool
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
results = {}
JOBS = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 1    # optional number of processes

def ok(cond, text):
    print(("   ok   " if cond else "   BAD  ") + text + "  [%.0f s]" % (time.time() - T0), flush=True)
    return bool(cond)

# ---------------------------------------------------------------- exact contact combinatorics
# superbase v0+v1+v2+v3=0, Selling numbers p_ij = -v_i.v_j >= 0
P = {(i, j): sp.Symbol('p%d%d' % (i, j), nonnegative=True) for i in range(4) for j in range(i + 1, 4)}
pp = lambda i, j: P[(min(i, j), max(i, j))]
V3 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]                      # v1, v2, v3 as basis
vec = {'0': (-1, -1, -1), '1': V3[0], '2': V3[1], '3': V3[2]}
for a, b in (('0', '1'), ('0', '2'), ('0', '3')):
    vec[a + b] = tuple(x + y for x, y in zip(vec[a], vec[b]))
NAMES = ['0', '1', '2', '3', '01', '02', '03']
def norm(name):
    S = {int(c) for c in name}
    return sum(pp(i, j) for i in S for j in range(4) if j not in S)
GRAM = sp.Matrix(3, 3, lambda i, j: norm(str(i + 1)) if i == j else -pp(i + 1, j + 1))
DET = sp.expand(GRAM.det())

def signed_zero(names):
    for s in itertools.product((1, -1), repeat=len(names)):
        if all(sum(e * vec[x][k] for e, x in zip(s, names)) == 0 for k in range(3)):
            return True
    return False
def det3(names):
    return abs(int(sp.Matrix([vec[x] for x in names]).det()))

def combinatorics():
    g = True
    g &= ok(sp.expand(norm('01') + norm('02') + norm('03') - sum(norm(c) for c in '0123')) == 0,
            "N01+N02+N03 = N0+N1+N2+N3")
    types = {'triangle+1': 0, 'zero-sum quadruple': 0, 'infeasible': 0, 'other': 0}
    for S in itertools.combinations(NAMES, 4):
        cuts = sum(len(x) == 2 for x in S)
        if cuts == 3: types['infeasible'] += 1               # 3 = N0+..+N3 >= 4
        elif any(signed_zero(t) and any(det3(q + (r,)) == 1 for r in S if r not in t for q in itertools.combinations(t, 2))
                 for t in itertools.combinations(S, 3)): types['triangle+1'] += 1
        elif signed_zero(S) and det3(S[:3]) == 1: types['zero-sum quadruple'] += 1
        else: types['other'] += 1
    g &= ok(types == {'triangle+1': 24, 'zero-sum quadruple': 7, 'infeasible': 4, 'other': 0},
            "all 35 four-contact patterns: %s" % types)
    a, b, c, s = sp.symbols('a b c s')
    # four unit singles: N01=a, N02=b, N03=c=4-a-b
    sol = sp.solve([norm(x) - 1 for x in '0123'] + [norm('01') - a, norm('02') - b], list(P.values()), dict=True)[0]
    g &= ok(sp.simplify(DET.subs(sol) - a * b * (4 - a - b) / 4) == 0, "four unit superbase vectors: V^2 = N01 N02 N03 / 4")
    five = {'BCO': 0, 'V^2<=1/2': 0, 'infeasible': 0}
    for S in itertools.combinations(NAMES, 5):
        cuts = [x for x in S if len(x) == 2]
        if len(cuts) == 3: five['infeasible'] += 1; continue
        if len(cuts) == 1: five['BCO'] += 1; continue
        sol = sp.solve([norm(x) - 1 for x in S], list(P.values()), dict=True)[0]
        d = sp.expand(DET.subs(sol)); fr = list(d.free_symbols)
        assert len(fr) == 1
        vals = {k: sol.get(k, k) for k in P.values()}
        t = next(v for v in vals.values() if sp.simplify(d - (sp.Rational(1, 2) - v / 2 - v ** 2)) == 0)
        five['V^2<=1/2'] += 1                                # t = p_ij >= 0
    g &= ok(five == {'BCO': 3, 'V^2<=1/2': 12, 'infeasible': 6}, "all 21 five-contact patterns: %s" % five)
    six = []
    for S in itertools.combinations(NAMES, 6):
        if sum(len(x) == 2 for x in S) == 3: continue        # infeasible: 3 = N0+..+N3 >= 4
        sol = sp.solve([norm(x) - 1 for x in S], list(P.values()), dict=True)[0]
        six.append(sp.nsimplify(DET.subs(sol)))
    g &= ok(six == [sp.Rational(1, 2)] * 3, "six contacts: only 4 singles + 2 cuts, V^2 = 1/2 (FCC)")
    return g

# ---------------------------------------------------------------- floating-point global search at (96,48)
gr = np.arange(-3, 4)
IDX = np.array([v for v in itertools.product(gr, gr, gr) if v > (0, 0, 0)], float)
def basis(p, V):
    B = np.array([[math.exp(p[0]), 0, 0], [p[2], math.exp(p[1]), 0], [p[3], p[4], 1.0]])
    B[2, 2] = V / (B[0, 0] * B[1, 1]); return B
def energy(p, n, m, V):
    if max(abs(p)) > 3: return 1e3
    B = basis(p, V)
    if np.linalg.cond(B) > 12: return 1e3
    q = ((IDX @ B) ** 2).sum(1)
    with np.errstate(over='ignore'):
        e = np.sum(m * q ** (-n / 2) - n * q ** (-m / 2)) / (n - m)
    return float(min(e, 1e30))
def search(n, m, V, starts=60, seed=5):
    rng = np.random.default_rng(seed); best = (9e99, None)
    for _ in range(starts):
        p = np.concatenate([rng.normal(0, .15, 2), rng.uniform(-.6, .6, 3)])
        r = minimize(energy, p, args=(n, m, V), method='BFGS', options=dict(gtol=1e-8))
        if r.fun < best[0]: best = (r.fun, r.x)
    B = basis(best[1], V); return best[0], B @ B.T
def group_order(G, tol=2e-4):
    B = np.linalg.cholesky(G); v = [B[0], B[1], B[2], -B.sum(0)]
    for _ in range(1000):                                    # Selling reduction
        t = [(v[i] @ v[j], i, j) for i in range(4) for j in range(i)]
        d, i, j = max(t)
        if d < 1e-9: break
        k, l = [x for x in range(4) if x not in (i, j)]
        vi = v[i]; v[k] = v[k] + vi; v[l] = v[l] + vi; v[i] = -vi
    G = np.array([[v[i] @ v[j] for j in range(3)] for i in range(3)])
    E = np.array([e for e in itertools.product((-1, 0, 1), repeat=3) if any(e)], float)
    H = E @ G @ E.T; c = 0
    for i in range(26):
        if abs(H[i, i] - G[0, 0]) > tol: continue
        for j in range(26):
            if abs(H[j, j] - G[1, 1]) > tol or abs(H[i, j] - G[0, 1]) > tol: continue
            for k in range(26):
                if abs(H[k, k] - G[2, 2]) < tol and abs(H[i, k] - G[0, 2]) < tol and abs(H[j, k] - G[1, 2]) < tol: c += 1
    return c
def expect(V, order, name, n=96, m=48):
    e, G = search(n, m, V); o = group_order(G)
    return ok(o == order, "search (n,m)=(%g,%g), V=%.5f: best energy found %.6f, symmetry order %d (%s has %d)" % (n, m, V, e, o, name, order))

# ---------------------------------------------------------------- certificate for claim 5  (n = 2m, p = m/2)
# Outward rounding: IEEE + - * / are correctly rounded, so one nextafter step gives a rigorous bound. No powers, roots or logs of
# floats are used. Family parameter T = r^3, so z = kappa*(al r^2 + be/r) with kappa^3 = 1/4 (BCT) or 4/3 (SH), and z^(-p) =
# kappa^(-p) y^(-p) with kappa^(-p) rational because 3 divides p.
dn = lambda x: np.nextafter(x, -np.inf)
up_ = lambda x: np.nextafter(x, np.inf)
def f_dn(q):                                                 # largest float <= q (f_dn), smallest float >= q (f_up)
    x = float(q)
    while Fr(x) > q: x = float(np.nextafter(x, -np.inf))
    return x
def f_up(q):
    x = float(q)
    while Fr(x) < q: x = float(np.nextafter(x, np.inf))
    return x
def pw(x, p, r):                                             # x>0, p>=1, rounded in direction r
    out = x
    for _ in range(p - 1): out = r(out * x)
    return out
def c0(m):            # sum over x of (|x|/|x_1|)^(-m) <= m * int_1^inf ((2R+1)^3-1) R^(-m-1) dR
    return Fr(m) * (Fr(8, m - 3) + Fr(12, m - 2) + Fr(6, m - 1))
def classes(kind, N):
    d = {}
    for i in range(-N, N + 1):
        for j in range(-N, N + 1):
            for k in range(-N, N + 1):
                if kind == 'BCT':
                    if (i + j + k) % 2: continue
                    key = (i * i, j * j + k * k)
                else: key = (i * i, j * j + j * k + k * k)
                d[key] = d.get(key, 0) + 1
    d.pop((0, 0)); K = np.array(list(d), float); return K[:, 0], K[:, 1], np.array(list(d.values()), float) / 2
CL = {k: classes(k, 14) for k in ('BCT', 'SH')}
CRIT = {}                                                    # upper bound of y^(-3) over all r, y^3 >= 27 al be^2/4
for _k, (_a, _b, _m) in CL.items():
    CRIT[_k] = np.array([f_up(Fr(4, 27 * int(a) * int(b) ** 2)) if a and b else np.inf for a, b in zip(_a, _b)])
def lower_family(kind, r1, r2, W, p):
    """rigorous lower bound, for all r in each [r1,r2] (T=r^3), of the sum over pairs of W z^(-2p) - 2 z^(-p), W rational."""
    al, be, mult = CL[kind]; K = Fr(4) ** (p // 3) if kind == 'BCT' else Fr(3, 4) ** (p // 3)
    Kd, Ku, Wd = f_dn(K), f_up(K), f_dn(W); iWd, iWu = f_dn(1 / W), f_up(1 / W)
    a, b = r1[:, None], r2[:, None]
    ydn = lambda t: dn(dn(al * dn(t * t)) + dn(be / t))
    yup = lambda t: up_(up_(al * up_(t * t)) + up_(be / t))
    lo = np.minimum(ydn(a), ydn(b)); hi = np.maximum(yup(a), yup(b))
    xhi = up_(Ku * up_(1 / pw(lo, p, dn))); xlo = dn(Kd * dn(1 / pw(hi, p, up_)))
    # y has one critical point, r^3 = be/(2 al). If the box may contain it, use the bound that holds for every r.
    may = (al > 0) & (be > 0) & (dn(2 * al * dn(dn(a * a) * a)) <= be) & (up_(2 * al * up_(up_(b * b) * b)) >= be)
    xhi = np.where(may, np.maximum(xhi, up_(Ku * pw(CRIT[kind], p // 3, up_))), xhi)
    val = lambda x: dn(dn(Wd * dn(x * x)) - 2 * x)           # lower bound of W x^2 - 2x at the float x
    v = np.where(xhi < iWd, val(xhi), np.where(xlo > iWu, val(xlo), dn(-iWu)))
    terms = v * mult; terms = dn(terms); k = terms.shape[1]
    err = 2.0 ** -51 * k * up_(np.abs(terms).sum(1))         # above the standard bound k u sum|x| for any order of summation
    mu = np.minimum(dn(dn(1.0 / r2) * (1.0 if kind == 'BCT' else .75)), dn(r1 * r1))
    tail = up_(up_(Ku * up_(1 / pw(mu, p, dn))) * f_up(Fr(26, 14 ** (2 * p - 3) * (2 * p - 3))))
    return dn(dn(dn(terms.sum(1)) - err) - tail)
def upper_test(G, Ws, p, N=4):
    """upper bound of the same sum for the lattice with rational Gram matrix G. Omitted terms are negative (checked)."""
    g = [[Fr(x) for x in r] for r in G]
    det = (g[0][0] * (g[1][1] * g[2][2] - g[1][2] ** 2) - g[0][1] * (g[0][1] * g[2][2] - g[1][2] * g[0][2])
           + g[0][2] * (g[0][1] * g[1][2] - g[1][1] * g[0][2]))
    lam = Fr(1, 4)                                           # certify G > lam * identity by exact minors
    h = [[g[i][j] - (lam if i == j else 0) for j in range(3)] for i in range(3)]
    m2 = h[0][0] * h[1][1] - h[0][1] ** 2
    m3 = (h[0][0] * (h[1][1] * h[2][2] - h[1][2] ** 2) - h[0][1] * (h[0][1] * h[2][2] - h[1][2] * h[0][2])
          + h[0][2] * (h[0][1] * h[1][2] - h[1][1] * h[0][2]))
    if not (h[0][0] > 0 and m2 > 0 and m3 > 0): return None
    e = p // 3; D = det ** e                                 # z^(-p) = q^(-p) det^(p/3)
    qout = lam * (N + 1) ** 2
    if any(W > 2 * qout ** p / D for W in Ws): return None   # omitted: W z^(-2p) - 2 z^(-p) < 0
    out = [Fr(0)] * len(Ws)
    for v in itertools.product(range(-N, N + 1), repeat=3):
        if v <= (0, 0, 0): continue
        q = sum(g[i][j] * v[i] * v[j] for i in range(3) for j in range(3)); x = D / q ** p
        for k, W in enumerate(Ws): out[k] += W * x * x - 2 * x
    return out
def check_row(m, Va, Vb, G, max_boxes=400000):
    p = m // 2; Va, Vb = Fr(Va), Fr(Vb)
    assert p % 3 == 0 and Va < Vb
    Ws = [Va ** (-m // 3), Vb ** (-m // 3)]
    up = upper_test(G, Ws, p)
    if up is None or max(up) >= 0: return False, 0, None
    total = 0; worst = 9e9; e3 = p // 3; C0 = c0(m)
    # shortest squared length q with q^(-p) > c0 forces E > 0.  q^3 of a test vector as a function of T=r^3:
    # BCT (2,0,0): (4TV)^2, (0,1,1): 2V^2/T.   SH (0,0,1): 4V^2T^2/3, (1,0,0): 4V^2/(3T).   Exact rational tests at the ends.
    small = {'BCT': lambda T: (4 * T * Vb) ** 2, 'SH': lambda T: Fr(4, 3) * (Vb * T) ** 2}
    large = {'BCT': lambda T: 2 * Vb ** 2 / T, 'SH': lambda T: Fr(4, 3) * Vb ** 2 / T}
    rng = {}
    for kind in ('BCT', 'SH'):
        lo = hi = 1.0
        while small[kind](Fr(lo) ** 3) ** e3 * C0 >= 1: lo *= .99
        while large[kind](Fr(hi) ** 3) ** e3 * C0 >= 1: hi *= 1.01
        rng[kind] = (lo, hi)
    ups = [f_up(u) for u in up]
    for kind, (lo, hi) in rng.items():
        e = np.linspace(lo, hi, 1500); a, b = e[:-1], e[1:]   # shared end points, first = lo, last = hi
        while len(a):
            total += len(a)
            if total > max_boxes: return False, total, None
            mar = np.min([dn(lower_family(kind, a, b, W, p) - u) for W, u in zip(Ws, ups)], axis=0)
            good = mar > 0
            if good.any(): worst = min(worst, float(mar[good].min()))
            a, b = a[~good], b[~good]
            if len(a) and (b - a).min() < 1e-9: return False, total, None
            mid = (a + b) / 2; a, b = np.concatenate([a, mid]), np.concatenate([mid, b])
    return True, total, worst

def part3_constants():
    """numerical constants of proof.md Section 7, with interval arithmetic (mpmath iv)"""
    from mpmath import iv
    I = lambda x: iv.mpf(x); q = I('0.25'); r = I('0.26'); t0 = I(1) / 100; g = True
    lo = iv.exp(-q) * (iv.exp(-q) - q); lo26 = iv.exp(-r) * (iv.exp(-r) - r)
    hi = iv.exp(q) * (iv.exp(q) + q * (iv.exp(q) - 1) / q); hi26 = iv.exp(r) * (2 * iv.exp(r) - 1)
    g &= lo.a > 0.4 and lo26.a > 0.35 and hi.b < 2.1 and hi26.b < 2.3
    loc = 5 * I('1.05') / 9                                  # competitor energy / tau^2
    g &= loc.b < 0.6 and (loc * t0 ** 2).b < (1 - 2 / iv.exp(1)).a
    tmax = iv.sqrt(4 * iv.exp(1) * I('0.6')) * t0            # |t_i| after localization
    g &= tmax.b < 0.027 and (3 * tmax).b < 0.09
    g &= (iv.sqrt(loc / I('0.2')) * I('0.1')).b < 0.18       # fixed-w minimizer stays inside |t| <= 1/4
    return ok(bool(g), "constants of proof.md Section 7 recomputed with interval arithmetic")
def part3_scan():
    """floating point: g(w) = min over s of E at fixed w, V=(3/4)exp(tau/n), tau=1/100, increases with |w|"""
    good = True; lab = []
    for n, m in ((97, 96), (192, 96), (960, 96), (9600, 96), (400, 200)):
        tau = .01
        def gram(t, w):
            def G(t4):
                N = [math.exp(2 * x / n) for x in t]; A = math.exp(2 * t4 / n); S = sum(N) - A
                N0 = {1: A, 2: (S + w) / 2, 3: (S - w) / 2}
                ip = lambda i, j: (N0[6 - i - j] - N[i] - N[j]) / 2    # v_i.v_j, |v_i+v_j| = |v_0+v_k|
                return np.array([[N[1], ip(1, 2), ip(1, 3)], [ip(1, 2), N[2], ip(2, 3)], [ip(1, 3), ip(2, 3), N[3]]])
            h = lambda t4: n * (.5 * math.log(np.linalg.det(G(t4)) * 16 / 9)) - tau
            x0, x1 = 0.0, 0.1
            for _ in range(60):
                y0, y1 = h(x0), h(x1)
                if abs(y1 - y0) < 1e-15: break
                x0, x1 = x1, x1 - y1 * (x1 - x0) / (y1 - y0)
                if abs(x1 - x0) < 1e-13: break
            return G(x1), x1
        short = np.array([[-1, -1, -1], [1, 0, 0], [0, 1, 0], [0, 0, 1], [0, 1, 1]])
        rest = np.array([v for v in IDX if not any((v == e).all() or (v == -e).all() for e in short)])
        ef = lambda t: ((m * np.exp(-t) - n * np.exp(-t * m / n)) / (n - m) + 1) * n / m
        def F(t, w):
            G, t4 = gram(t, w); q = np.einsum('ij,jk,ik->i', rest, G, rest)
            return ef(np.array([*t, t4])).sum() + n / m * np.sum(m * q ** (-n / 2) - n * q ** (-m / 2)) / (n - m)
        ws = np.linspace(0, 1.2 / math.sqrt(n), 7)
        gs = [minimize(F, np.full(4, tau / 3), args=(w,), method='BFGS', options=dict(gtol=1e-7)).fun for w in ws]
        good &= all(b > a for a, b in zip(gs, gs[1:])); lab.append("(%d,%d)" % (n, m))
    return ok(good, "g(w) increases on 0<=w<=1.2/sqrt(n), V=(3/4)exp(1/(100n)), pairs %s (float)" % " ".join(lab))
def layer_highprec():
    """W(u) > W(0) with 60 digits at the layer distances of V = 1.3 and V = 3, planar side 1, where doubles do not resolve it"""
    import mpmath as mp
    mp.mp.dps = 60; good = True; least = mp.inf; R = 19
    pts = [(i, j) for i in range(-R, R + 1) for j in range(-R, R + 1) if i * i + i * j + j * j <= 16 ** 2]
    for V in ('1.3', '3'):
        H = 4 * mp.mpf(V) ** 2 / 3
        for n, m in ((96, 48), (49, 48)):
            def W(a, b):
                s = mp.mpf(0)
                for i, j in pts:
                    x, y = i + a, j + b; q = x * x + x * y + y * y + H
                    s += (m * q ** (-mp.mpf(n) / 2) - n * q ** (-m // 2)) / (n - m)
                return s
            w0 = W(mp.mpf(0), mp.mpf(0))
            for a, b in ((mp.mpf(1) / 10, 0), (mp.mpf(1) / 2, 0), (mp.mpf(1) / 3, mp.mpf(1) / 3)):
                r = (W(a, mp.mpf(b)) - w0) / abs(w0); good &= r > 0; least = min(least, r)
    return ok(good, "layer lemma with 60 digits at V=1.3 and V=3: W(u)>W(0) in 12 cases, least relative gap %s" % mp.nstr(least, 3))

def main():
    print("== exact contact combinatorics (used by claims 1 to 4) ==")
    comb = combinatorics()

    print("== claim 1: FCC for every V <= 1/sqrt2 ==")
    g = comb
    x = sp.Symbol('x', positive=True)
    g &= ok(all(sp.Rational(1, sp.factorial(k - 1)) - sp.Rational(1, sp.factorial(k)) >= 0 for k in range(2, 40)),
            "series of e^x(x-1)+1-x^2/2 has nonnegative coefficients (well bound)")
    g &= expect(0.70, 48, 'FCC') & expect(1 / math.sqrt(2), 48, 'FCC')
    results[1] = g

    print("== claim 2: BCO between 1/sqrt2 and 3/4, BCT just above 3/4 ==")
    a, w, s = sp.symbols('a w s'); g = comb
    g &= ok(sp.expand((sp.Rational(3, 2) - w / 2) * (sp.Rational(3, 2) + w / 2) - (9 - w ** 2) / 4) == 0,
            "at five unit contacts V^2 = (9-w^2)/16, w = N02-N03, so ln(V/(3/4)) = -w^2/18+O(w^4)")
    S = sp.symbols('s0:4'); s4 = sp.Symbol('s4')
    sol = sp.solve([norm(str(i)) - sp.exp(2 * S[i]) for i in range(4)] + [norm('01') - sp.exp(2 * s4), norm('02') - norm('03') - w],
                   list(P.values()), dict=True)[0]
    L = sp.log(DET.subs(sol)) / 2; z = {**{t: 0 for t in S}, s4: 0, w: 0}
    grad = [sp.simplify(sp.diff(L, t).subs(z)) for t in (*S, s4, w)]
    g &= ok(grad == [sp.Rational(2, 3)] * 4 + [sp.Rational(1, 3), 0], "gradient of ln V at the tetragonal point: %s" % grad)
    g &= ok(sp.simplify(sp.diff(L, w, 2).subs(z)) == -sp.Rational(1, 9), "second w-derivative of ln V is -1/9")
    g &= expect(0.72, 48, 'FCC, inside the window near 1/sqrt2 at this pair,')
    g &= part3_constants() & part3_scan()
    g &= expect(0.74, 8, 'BCO') & expect(0.75 * math.exp(.01 / 96), 16, 'BCT') & expect(0.76, 16, 'BCT')
    results[2] = g

    print("== claim 3: base-centred monoclinic between 3/4 and sqrt3/2 ==")
    D, V2 = sp.symbols('D V2'); g = comb
    g &= ok(sp.expand(sp.Rational(3, 4) * (1 - (2 - D) ** 2 / 4) - 3 * D * (4 - D) / 16) == 0,
            "D = 2-2|u|, h^2 = 1-|u|^2, V^2 = 3h^2/4 give 16 V^2 = 3 D (4-D)")
    g &= ok(sp.expand(3 * D * (4 - D) - D * (4 - D) ** 2 - D * (4 - D) * (D - 1)) == 0,
            "16V^2 - D(4-D)^2 = D(4-D)(D-1) > 0 for 1<D<4, so the zero-sum quadruple has a longer fifth length")
    g &= expect(0.80, 4, 'mC') & expect(0.84, 4, 'mC')
    results[3] = g

    print("== claim 4: SH for all V >= sqrt3/2 + eps ==")
    y = sp.Symbol('y'); g = comb
    g &= ok(sp.expand(2 * (1 - y) - sp.Rational(4, 3) * (1 - y ** 2) - sp.Rational(4, 3) * (1 - y) * (sp.Rational(1, 2) - y)) == 0,
            "2-2y - (4/3)(1-y^2) = (4/3)(1-y)(1/2-y) > 0 for 0<=y<1/2")
    g &= ok(sp.expand(81 - (9 - y) ** 2 - y * (18 - y)) == 0, "81-(9-D)^2 = D(18-D), so D(9-D)^2/81 < D for 0<D<18")
    # layer lemma, spot check: W(u) > W(0) for steep pairs, many heights
    A2 = np.array([[1, 0], [.5, math.sqrt(3) / 2]]); r = np.arange(-40, 41); X, Y = np.meshgrid(r, r)
    pts = X.reshape(-1, 1) * A2[0] + Y.reshape(-1, 1) * A2[1]; good = True
    for n, m in ((48, 24), (100, 24), (24.5, 24)):
        for h in (1.2, 1.5, 2.0, 3.0):
            f = lambda q: (m * q ** (-n / 2) - n * q ** (-m / 2)) / (n - m)
            W = lambda u: f(((pts + u) ** 2).sum(1) + h * h).sum() * h ** m
            good &= all(W(np.array(u)) > W(np.zeros(2)) for u in ((.1, 0), (.3, .1), (.5, 0), (.5, 1 / math.sqrt(12))))
    g &= ok(good, "layer lemma spot check (floating point)")
    g &= layer_highprec()
    g &= expect(0.90, 24, 'SH') & expect(1.1, 24, 'SH')
    results[4] = g

    print("== claim 5: certified intervals where no FCC, BCT or SH lattice is a minimizer ==")
    cert = json.load(open(os.path.join(HERE, 'certificate.json'))); g = True
    for item in cert:
        n, m = item['n'], item['m']; rows = item['rows']; assert n == 2 * m
        cover = all(rows[i]['V'][1] == rows[i + 1]['V'][0] for i in range(len(rows) - 1))
        cover &= rows[0]['V'][0] == item['V'][0] and rows[-1]['V'][1] == item['V'][1]
        args = [(m, *row['V'], row['gram']) for row in rows]
        if JOBS > 1:
            with Pool(JOBS) as pool: out = pool.starmap(check_row, args)
        else: out = [check_row(*a) for a in args]
        tot = sum(o[1] for o in out); allok = all(o[0] for o in out)
        g &= ok(cover and allok, "(n,m)=(%d,%d), V in [%s,%s]: %d subintervals, %d boxes" % (n, m, *item['V'], len(rows), tot))
    row = cert[0]['rows'][-1]                                # controls get 9000 boxes, a true row needs about 3000
    bad, _, _ = check_row(12, '9/10', '901/1000', row['gram'], 9000)
    g &= ok(not bad, "negative control: the same test at V in [0.900,0.901] fails, as it must (SH wins there)")
    bad2, _, _ = check_row(12, '88/100', '881/1000', [['1', '0', '0'], ['0', '1', '0'], ['0', '0', '1']], 9000)
    g &= ok(not bad2, "negative control: the simple cubic lattice is rejected as a competitor")
    results[5] = g

    print("== claim 6: BCT on [1.069,1.071] for all (n,m) near (12,6) ==")
    lo, hi = Fr(1069, 1000), Fr(1071, 1000)
    g = ok(Fr(2267, 1000) <= 2 * lo ** 2 and 2 * hi ** 2 <= Fr(579, 250), "2V^2 stays in the window [2.267, 2.316] of Luo and Wei, Lemma 5.5")
    g &= ok(1.0648235669 < lo and hi < 1.07599061, "the interval lies strictly between the two (12,6) thresholds")
    for n, m in ((12, 6), (12.2, 6), (12, 6.1), (11.8, 5.9)):
        g &= tetra_local(n, m, 1.07)
    results[6] = g

    print()
    txt = {1: "steep pairs: FCC unique for all V <= 1/sqrt2 (proof.md, Theorem A(i))",
           2: "steep pairs: BCO on compacts of (1/sqrt2,3/4), BCT at V=(3/4)exp(t/n) (Theorem A(ii),(iii))",
           3: "steep pairs: base-centred monoclinic on compacts of (3/4,sqrt3/2) (Theorem A(iv))",
           4: "steep pairs: SH for all V >= sqrt3/2+eps (Theorem A(v))",
           5: "certified: no FCC, BCT, SH minimizer at (24,12) and (48,24) on explicit V intervals (Theorem B)",
           6: "BCT unique on one common V interval for all pairs near (12,6) (Theorem C, uses Luo and Wei)"}
    for k in range(1, 7): print("CLAIM %d: %s  %s" % (k, "PASS" if results[k] else "FAIL", txt[k]))
    print("time %.0f s" % (time.time() - T0))
    return 0 if all(results.values()) else 1

def tetra_local(n, m, V):
    """float illustration: Hessian of E at the best BCT lattice is positive in the five shape directions"""
    g_ = np.arange(-14, 15); I = np.array(np.meshgrid(g_, g_, g_)).reshape(3, -1).T.astype(float)
    I = I[(I.sum(1) % 2 == 0) & (np.abs(I).sum(1) > 0)]
    def E(M): q = ((I @ M) ** 2).sum(1); return .5 * np.sum(m * q ** (-n / 2) - n * q ** (-m / 2)) / (n - m)
    base = lambda X: V ** (1 / 3) * (4 * X) ** (-1 / 6) * np.diag([math.sqrt(X), 1, 1])
    r = minimize(lambda t: E(base(math.exp(t[0]))), [math.log(.3)], method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-13))
    X = math.exp(r.x[0]); B = base(X)
    Q = [np.diag([2, -1, -1]) / 6 ** .5, np.diag([0, 1, -1]) / 2 ** .5]
    for i, j in ((0, 1), (0, 2), (1, 2)):
        A = np.zeros((3, 3)); A[i, j] = A[j, i] = 2 ** -.5; Q.append(A)
    def F(c):
        A = sum(t * q for t, q in zip(c, Q)); w, U = np.linalg.eigh(A); return E(B @ (U * np.exp(w)) @ U.T)
    h = 2e-3; H = np.zeros((5, 5)); e = np.eye(5) * h
    for i in range(5):
        for j in range(5): H[i, j] = (F(e[i] + e[j]) - F(e[i] - e[j]) - F(e[j] - e[i]) + F(-e[i] - e[j])) / (4 * h * h)
    w = np.linalg.eigvalsh(H)
    return ok(w[0] > 0.05 and .2 < X < .4, "(n,m)=(%g,%g), V=%.3f: BCT with X=%.4f, smallest shape Hessian eigenvalue %.3f (float)" % (n, m, V, X, w[0]))

if __name__ == '__main__':
    sys.exit(main())
