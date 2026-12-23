"""Checks for: the third coefficient of the modified two-neighbour bootstrap model.
Standard library only.  Run: python3 -I verify.py   (from this directory)
Exact arithmetic (integers, fractions, rational intervals) is used where a check says 'exact'.
Checks marked 'float' are numerical tests of lemmas whose proofs are in proof.md."""
import itertools, math, random, sys, time
from collections import defaultdict
from fractions import Fraction as Fr
T0 = time.time()
random.seed(20261223)
OK = {}
def report(n, parts):
    good = all(v for _, v in parts)
    for name, v in parts: print("   [%s] %s" % ("ok" if v else "BAD", name))
    print("CLAIM %d: %s" % (n, "PASS" if good else "FAIL"), "(%.0f s)" % (time.time() - T0), flush=True)
    OK[n] = good
A = math.sqrt(2 + math.sqrt(2)); LAM3 = A * (2 * math.log(2) + 1 - math.log(A))

# ---------------------------------------------------------------- rational interval arithmetic
SC = 10 ** 45
def dn(x): return Fr(math.floor(x * SC), SC)
def up(x): return Fr(math.ceil(x * SC), SC)
class Iv:
    def __init__(s, lo, hi=None): s.lo = Fr(lo); s.hi = Fr(lo if hi is None else hi); assert s.lo <= s.hi
    def __add__(s, o): o = iv(o); return Iv(dn(s.lo + o.lo), up(s.hi + o.hi))
    __radd__ = __add__
    def __neg__(s): return Iv(-s.hi, -s.lo)
    def __sub__(s, o): return s + (-iv(o))
    def __rsub__(s, o): return iv(o) - s
    def __mul__(s, o):
        o = iv(o); c = [s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi]; return Iv(dn(min(c)), up(max(c)))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = iv(o); assert o.lo > 0 or o.hi < 0
        return s * Iv(dn(1 / o.hi), up(1 / o.lo))
    def __rtruediv__(s, o): return iv(o) / s
def iv(x): return x if isinstance(x, Iv) else Iv(x)
def isq(x):
    x = iv(x); f = lambda q: Fr(math.isqrt(math.floor(q * SC * SC)), SC)
    return Iv(f(x.lo), f(x.hi) + Fr(1, SC))
def log1(x):
    k = 0; x = Fr(x)
    while x > Fr(4, 3): x /= 2; k += 1
    while x < Fr(2, 3): x *= 2; k -= 1
    def at(y):                       # log y = 2 atanh z
        z = (y - 1) / (y + 1); s = Iv(0); t = Iv(z); n = 1
        while n < 90: s = s + t / n; t = t * Iv(z) * Iv(z); n += 2
        r = up(2 * abs(z) ** n)      # tail: |z|<=1/5, sum_{j>=n}|z|^j/j <= 2|z|^n
        return 2 * (s + Iv(-r, r))
    return at(x) + (k * at(Fr(4, 3)) * 1 + k * at(Fr(3, 2)) if k else Iv(0))   # log 2 = log(4/3)+log(3/2)
def ilog(x): x = iv(x); return Iv(log1(x.lo).lo, log1(x.hi).hi)

# ---------------------------------------------------------------- the curve u(x)
def J_of(t):                         # smaller root of t(1-J) = J(1-2J)
    return 2 * t / ((1 + t) + math.sqrt(max(0.0, (1 + t) ** 2 - 8 * t)))
def u_of(x):
    psi = lambda u: u - A * u * math.sqrt(J_of(1 / u / u)) - x
    lo, hi = 1 + math.sqrt(2), x + 1 + math.sqrt(2) + 1e-12
    for _ in range(80):
        mid = (lo + hi) / 2
        if psi(mid) > 0: hi = mid
        else: lo = mid
    return (lo + hi) / 2
def simpson(f, p, q, n):
    h = (q - p) / n
    return h / 3 * (f(p) + f(q) + 4 * sum(f(p + (2 * k + 1) * h) for k in range(n // 2)) + 2 * sum(f(p + 2 * k * h) for k in range(1, n // 2)))
def gap_integral(X=None):
    g = lambda x: math.log1p((u_of(x) - x - A) / (x + A))
    top = 100.0 if X is None else X
    v = simpson(lambda s: g(s * s) * 2 * s, 0, 1, 400) + simpson(lambda s: g(math.exp(s)) * math.exp(s), 0, math.log(top), 1000)
    return v + (A / 4 / (top + A) ** 2 if X is None else 0)   # u-x-a = a/(2u^2)+..., tail a/(4u^2)

def claim1():
    a = isq(2 + isq(2)); r2 = isq(2)
    lam3 = a * (2 * ilog(2) + 1 - ilog(a))
    c = a * (1 + 3 * ilog(2) - ilog(1 + r2) / r2 + ilog((a - r2) / (a + r2)) / 2 - ilog((a - 1) / (a + 1)) / (2 * r2))
    print("   c in [%.15f, %.15f], width < 1e-35: %s" % (float(c.lo), float(c.hi), c.hi - c.lo < Fr(1, 10 ** 35)))
    print("   lambda_3 = %.15f, c - lambda_3 = %.15f" % (float(lam3.lo), float((c - lam3).lo)))
    gi = gap_integral(); print("   quadrature of int log(u/(x+a)) = %.9f" % gi)
    wrong = float((c - lam3).lo) + A * math.log(2)
    return [("exact: 3.4655987255 < c < 3.4655987256", Fr("3.4655987255") < c.lo and c.hi < Fr("3.4655987256")),
            ("exact: c - lambda_3 > 0.190776", (c - lam3).lo > Fr("0.190776")),
            ("float: closed form equals the integral up to 1e-7", abs(gi - float((c - lam3).lo)) < 1e-7),
            ("negative control: closed form with 4 log 2 in place of 3 log 2 is refuted", abs(gi - wrong) > 1e-5)]

# ---------------------------------------------------------------- closures and crossings
def merge(rects):
    ch = True
    while ch:
        ch = False
        for i in range(len(rects)):
            for j in range(i):
                a, b = rects[i], rects[j]
                dx = max(a[0] - b[2], b[0] - a[2], 0); dy = max(a[1] - b[3], b[1] - a[3], 0)
                if dx * dx + dy * dy <= 2:
                    r = (min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3]))
                    rects = [rects[t] for t in range(len(rects)) if t != i and t != j] + [r]; ch = True; break
            if ch: break
    return rects
def grow_local(S, sites):
    r = S; ch = True
    while ch:
        ch = False
        for x, y in sites:
            dx = max(x - r[2], r[0] - x, 0); dy = max(y - r[3], r[1] - y, 0)
            if 0 < dx * dx + dy * dy <= 2: r = (min(r[0], x), min(r[1], y), max(r[2], x), max(r[3], y)); ch = True
    return r
def types(kl, kr, ld, lu, local):
    k = kl + kr; l = ld + lu; L = 8 * (k + l + 2); cnt = defaultdict(int)
    cols = [-1 - i for i in range(kl)] + [L + i for i in range(kr)]
    rows = [-1 - i for i in range(ld)] + [L + i for i in range(lu)]
    S = (0, 0, L - 1, L - 1); box = (-kl, -ld, L - 1 + kr, L - 1 + lu)
    for m in range(min(k, l) + 1):
        for cs in itertools.combinations(range(k), m):
            for rs in itertools.permutations(range(l), m):
                fr = [r for r in range(l) if r not in rs]; fc = [c for c in range(k) if c not in cs]
                s = [(cols[c], rows[r]) for c, r in zip(cs, rs)] + [(6 * (i + 1), rows[r]) for i, r in enumerate(fr)] + [(cols[c], 6 * (i + 1)) for i, c in enumerate(fc)]
                full = grow_local(S, s) == box if local else merge([S] + [(x, y, x, y) for x, y in s]) == [box]
                if full: cnt[(len(fr), len(fc))] += 1
    return cnt
def series_J(n):                     # J = t + J^2/(1-J), coefficients by iteration
    J = [0] * (n + 1)
    for _ in range(n + 1):
        geo = [0] * (n + 1); pw = J[:]
        for _ in range(n):
            pw = [sum(pw[i] * J[d - i] for i in range(d + 1)) for d in range(n + 1)]
            geo = [x + y for x, y in zip(geo, pw)]
        J = [(1 if d == 1 else 0) + geo[d] for d in range(n + 1)]
    return J
def gf(K, M, c):                     # 1/(m^2-4mJ+2J^2) in alpha,beta,x,y
    def mul(p, q):
        r = defaultdict(int)
        for s, v in p.items():
            for t, w in q.items():
                z = tuple(i + j for i, j in zip(s, t))
                if z[0] <= K and z[1] <= M: r[z] += v * w
        return r
    m = mul({(0, 0, 0, 0): 1, (0, 1, 1, 0): -1}, {(0, 0, 0, 0): 1, (1, 0, 0, 1): -1}); J = {(n, n, 0, 0): c[n] for n in range(1, min(K, M) + 1)}
    den = defaultdict(int)
    for f, p, q in ((1, m, m), (-4, m, J), (2, J, J)):
        for t, v in mul(p, q).items(): den[t] += f * v
    neg = {t: -v for t, v in den.items() if any(t) and v}; tot = defaultdict(int); cur = {(0, 0, 0, 0): 1}
    while cur:
        for t, v in cur.items(): tot[t] += v
        cur = {t: v for t, v in mul(cur, neg).items() if v}
    return tot
PAIRS = [(k, l) for k in range(5) for l in range(k + 1) if 0 < k + l <= 6]
def compare(local, g):
    res = {}
    for k, l in PAIRS:
        tot = defaultdict(int)
        for kl in range(k + 1):
            for ld in range(l + 1):
                for t, v in types(kl, k - kl, ld, l - ld, local).items(): tot[t] += v
        want = {(i, j): g[(k, l, i, j)] for i in range(l + 1) for j in range(k + 1) if g.get((k, l, i, j))}
        res[(k, l)] = dict(tot) == want
    return res
JS = series_J(8); G_NL = gf(4, 4, JS); G_LOC = gf(4, 4, [0, 1, 0, 0, 0])
def claim2():
    r = compare(False, G_NL); bad = compare(False, G_LOC)
    # growth rate of the coefficients along the diagonal: ratio -> u(x)
    dev = []
    c = series_J(30)
    for x in (Fr(1, 2), Fr(1), Fr(2)):
        n = 60; J = [Fr(0)] * (n + 1)
        for i in range(1, 31): J[2 * i] = Fr(c[i])
        m = [Fr(1), -2 * x, x * x] + [Fr(0)] * (n - 2)
        mul = lambda p, q: [sum(p[i] * q[d - i] for i in range(d + 1)) for d in range(n + 1)]
        den = [s - 4 * t + 2 * w for s, t, w in zip(mul(m, m), mul(m, J), mul(J, J))]
        q = [Fr(1)]
        for d in range(1, n + 1): q.append(-sum(den[i] * q[d - i] for i in range(1, d + 1)))
        dev.append(abs(float(q[n] / q[n - 1]) - u_of(float(x))))
    print("   shapes (k,l) compared:", len(PAIRS), " deviation of coefficient ratio from u(x) at x=1/2,1,2:", ["%.1e" % d for d in dev])
    return [("exact: generic crossings by strips and blocks = coefficients of 1/(m^2-4mJ+2J^2), k+l<=6", all(r.values())),
            ("float: ratio of diagonal coefficients at order 60 equals u(x) up to 1e-3", max(dev) < 1e-3),
            ("negative control: the one-point-block series fails for (2,2),(3,2),(3,3),(4,2)", not any(bad[z] for z in ((2, 2), (3, 2), (3, 3), (4, 2))))]

# ---------------------------------------------------------------- counting bound
def claim3():
    s = []
    for n in range(1, 8):
        s.append(sum(1 for pi in itertools.permutations(range(n)) if merge([(i, y, i, y) for i, y in enumerate(pi)]) == [(0, 0, n - 1, n - 1)]))
    sig = [0] * 8                    # sigma = J/(1-J)
    pw = JS[:8]
    for _ in range(8):
        sig = [a + b for a, b in zip(sig, pw)]; pw = [sum(pw[i] * JS[d - i] for i in range(d + 1)) for d in range(8)]
    print("   perfect filling sets n=1..7:", s)
    g = {}; fill = {}
    for a in range(1, 5):
        for b in range(a, 5):
            cells = [(x, y) for x in range(a) for y in range(b)]; m = a * b; F = bytearray(1 << m); g[a, b] = defaultdict(int); fill[a, b] = [0] * (m + 1)
            need = [sum(1 << i for i, z in enumerate(cells) if z[0] == x) for x in range(a)] + [sum(1 << i for i, z in enumerate(cells) if z[1] == y) for y in range(b)]
            for M in range(1, 1 << m):
                if any(not M & t for t in need): continue
                if any(M >> i & 1 and F[M ^ (1 << i)] for i in range(m)): F[M] = 1; fill[a, b][bin(M).count("1")] += 1; continue
                if merge([(x, y, x, y) for i, (x, y) in enumerate(cells) if M >> i & 1]) == [(0, 0, a - 1, b - 1)]:
                    F[M] = 1; n = bin(M).count("1"); g[a, b][n] += 1; fill[a, b][n] += 1
            g[b, a] = g[a, b]; fill[b, a] = fill[a, b]
    tl = Fr(17157287, 10 ** 8)       # lower bound for t_* = 3 - sqrt 8
    s1 = Fr(41421357, 10 ** 8)       # upper bound for sqrt2 - 1
    okc = (3 - tl) ** 2 > 8 and (1 + s1) ** 2 > 2
    good = True; worst = 0; negc = False
    for y1, y2 in ((Fr(1, 100), Fr(1, 100)), (Fr(1, 80), Fr(1, 80)), (Fr(1, 60), Fr(1, 200)), (Fr(1, 1000), Fr(1, 50))):
        D = ((2 / (1 - y1) + 4 * y1) * (2 / (1 - y2) + 4 * y2) - 4) / 2; x0 = tl - D; assert x0 > 0
        for (a, b), d in g.items():
            v = sum(cnt * x0 ** n * y1 ** (n - a) * y2 ** (n - b) for n, cnt in d.items()); good &= v <= s1; worst = max(worst, float(v))
            if sum(cnt * n ** n * tl ** n for n, cnt in d.items()) > s1: negc = True
    lem42 = True
    for N in (800, 2000, 10 ** 5):
        B = Fr(7); y = B / N; D = ((2 / (1 - y) + 4 * y) ** 2 - 4) / 2; x0 = tl - D
        if x0 * B * B < 2: lem42 = False
        p = Fr(1, N * N)
        for (a, b), f in fill.items():
            if a <= b:
                Z = N ** (a + b) * sum(c * p ** n * (1 - p) ** (a * b - n) for n, c in enumerate(f)); lem42 &= Z <= x0 ** (-a) * (x0 * B) ** (a - b)
    print("   minimal filling sets of the 4x4 box by size:", dict(g[4, 4]), " largest weighted sum %.4f <= 0.4142" % worst)
    return [("exact: perfect sets counted by sigma = J/(1-J), n<=7", s == sig[1:]), ("exact: constants t_*, sqrt2-1 rounded in the safe direction", okc),
            ("exact: Lemma 4.1 on all boxes up to 4x4, four choices of (y1,y2)", good), ("exact: Lemma 4.2 for the true filling probability, boxes up to 4x4", lem42),
            ("negative control: the bound fails for inflated counts", negc)]

# ---------------------------------------------------------------- potential
GX, GW = [], []
def gauss(n):
    for i in range(n):
        z = math.cos(math.pi * (i + .75) / (n + .5))
        for _ in range(50):
            p0, p1 = 1.0, z
            for k in range(2, n + 1): p0, p1 = p1, ((2 * k - 1) * z * p1 - (k - 1) * p0) / k
            dp = n * (z * p1 - p0) / (z * z - 1); z -= p1 / dp
        GX.append(z); GW.append(2 / ((1 - z * z) * dp * dp))
gauss(24)
def L_of(x): return sum(w * math.log(u_of((s * (z + 1) / 2) ** 2)) * (z + 1) * s * s / 2 for z, w in zip(GX, GW)) if (s := math.sqrt(x)) else 0.0
xl = lambda t: t * math.log(t) if t > 0 else 0.0
def PHI(x, y): m = (x + y) / 2; return 2 * L_of(m) + 2 * xl(m) - xl(x) - xl(y)
def claim4():
    e1 = e2 = e3 = e4 = 0; adm = True; neg = False; k0 = math.log((1 + math.sqrt(2)) / 2)
    for _ in range(250):
        x, y = (10 ** random.uniform(-2.5, 1) for _ in range(2)); m = (x + y) / 2; h = 1e-4 * min(x, y)
        a = math.log(m * u_of(m) / x); b = math.log(m * u_of(m) / y)
        e1 = max(e1, abs((PHI(x + h, y) - PHI(x - h, y)) / 2 / h - a), abs((PHI(x, y + h) - PHI(x, y - h)) / 2 / h - b))
        al, be = math.exp(-a), math.exp(-b); mm = (1 - x * be) * (1 - y * al)
        adm &= x * be < 1 and al * be <= 3 - math.sqrt(8) + 1e-12 and mm - (2 + math.sqrt(2)) * J_of(al * be) >= -1e-9 and min(a, b) >= k0 - 1e-12
        x2, y2 = (10 ** random.uniform(-2.5, 1) for _ in range(2))
        e2 = max(e2, PHI(x, y) + PHI(x2, y2) - PHI(x + x2, y + y2)); e3 = max(e3, min(x, y) * math.log(3 + math.sqrt(8)) + k0 * abs(x - y) - PHI(x, y))
        ul = x + A; t = 1 / ul / ul               # local rate at a square of side x
        if t > 3 - math.sqrt(8) or (1 - x / ul) ** 2 < (2 + math.sqrt(2)) * J_of(t) - 1e-9: neg = True
    print("   gradient error %.1e, superadditivity excess %.1e, lower bound excess %.1e" % (e1, e2, e3))
    return [("float: gradient formula of Lemma 3.2(1)", e1 < 1e-5), ("float: admissibility, Lemma 3.2(2),(3)", adm), ("float: superadditivity and lower bound, Lemma 3.2(4)", e2 < 1e-7 and e3 < 1e-7),
            ("negative control: the local rate x+a is not admissible for the full model", neg)]

# ---------------------------------------------------------------- Lemmas 9.2a, 9.2b: double-local growth, rules (8), (11) for opposite corners of a 4-cycle
def cells(r): return {(x, y) for x in range(r[0], r[2] + 1) for y in range(r[1], r[3] + 1)}
NB = ((1, 0), (-1, 0), (0, 1), (0, -1))
D5 = [(i, j) for i in range(-2, 3) for j in range(-2, 3) if i * i + j * j <= 5]
def close2(X, A):                    # germs started from all of the full rectangle X (M2), infections A
    germ = set(X); inf = set(A) | germ
    while True:
        new = {z for z in inf - germ if any((z[0] + i, z[1] + j) in germ for i, j in NB)}
        add = set()
        for w in germ:
            near = [(w[0] + i, w[1] + j) for i, j in D5 if (w[0] + i, w[1] + j) in inf]
            for u, z in itertools.combinations(near, 2):
                if abs(u[0] - z[0]) == 1 == abs(u[1] - z[1]): add |= {(u[0], z[1]), (z[0], u[1])}
        add -= inf
        if not new and not add: return germ
        germ |= new; inf |= add
def hullr(rs): return (min(r[0] for r in rs), min(r[1] for r in rs), max(r[2] for r in rs), max(r[3] for r in rs))
def wd(r): return r[2] - r[0] + 1
def ht(r): return r[3] - r[1] + 1
def rnd_min(w, h):                   # a random minimal filling set of the w x h box at the origin
    while True:
        A = {(x, y) for x in range(w) for y in range(h) if random.random() < .4}
        if A and merge([(x, y, x, y) for x, y in A]) == [(0, 0, w - 1, h - 1)]: break
    for z in random.sample(sorted(A), len(A)):
        B = A - {z}
        if B and merge([(x, y, x, y) for x, y in B]) == [(0, 0, w - 1, h - 1)]: A = B
    return A
def touch(a, b): return max(a[0] - b[2], b[0] - a[2], 0) ** 2 + max(a[1] - b[3], b[1] - a[3], 0) ** 2 <= 2
def dlocal(S, T, Q):                 # Definition 4.4 of arXiv:2612.27602
    sh = lambda r: min(wd(r), ht(r)); lg = lambda r: max(wd(r), ht(r))
    return sh(S) == 1 or sh(T) == 1 or lg(S) == 2 or lg(T) == 2 or sh(Q) == max(sh(S), sh(T)) or lg(Q) == max(lg(S), lg(T))
def split_test():
    ok = True; nont = pairs = 0; done = set()
    for trial in range(1500):
        if trial % 4 == 0: A = rnd_min(random.randint(3, 5), random.randint(3, 5))
        else:                        # two blocks that touch at a corner or overlap, half of them of antidiagonal type
            w1, h1, w2, h2 = (random.randint(2, 4) for _ in range(4))
            if trial % 2: w1 = h1 = random.randint(3, 4); w2 = h2 = 3; A1 = {(i, h1 - 1 - i) for i in range(w1)}; A2 = {(i, h2 - 1 - i) for i in range(w2)}
            else: A1 = rnd_min(w1, h1); A2 = rnd_min(w2, h2)
            dx = random.choice((w1, w1, w1 - 1, -w2)); dy = random.choice((h1, h1, h1 - 1)); A = A1 | {(x + dx, y + dy) for x, y in A2}
            if random.random() < .3: A = A | {(w1 + dx * 0 + w2, random.randint(0, h1 + h2 - 1))}
        if len(A) > 9: continue
        rs = merge([(x, y, x, y) for x, y in A])
        if len(rs) != 1: continue
        R = rs[0]; best = None
        if any(close2({z}, A) == cells(R) for z in A): continue      # filled from a single site: the double-local case
        if (seen := (R, frozenset(A))) in done: continue
        done.add(seen)
        for x0 in range(R[0], R[2] + 1):
            for x1 in range(x0, R[2] + 1):
                for y0 in range(R[1], R[3] + 1):
                    for y1 in range(y0, R[3] + 1):
                        Q = (x0, y0, x1, y1); s = wd(Q) + ht(Q)
                        if best and s >= best[0]: continue
                        I = [z for z in A if x0 <= z[0] <= x1 and y0 <= z[1] <= y1]
                        if I and merge([(x, y, x, y) for x, y in I]) == [Q] and close2(cells(Q), A) == cells(R): best = (s, Q, I)
        s, Q, I = best
        if s == 2: continue          # a single site, the double-local case
        nont += 1; n = len(I); cl = {}
        for M in range(1, 1 << n):
            c = merge([(x, y, x, y) for i, (x, y) in enumerate(I) if M >> i & 1])
            if len(c) == 1 and c[0] != Q: cl[M] = c[0]
        for M, S in cl.items():
            for K, T in cl.items():
                if M < K and not M & K and touch(S, T) and hullr((S, T)) == Q:
                    pairs += 1
                    ok &= max(wd(S), wd(T)) < wd(Q) and max(ht(S), ht(T)) < ht(Q) and min(wd(S), ht(S), wd(T), ht(T)) >= 2 and min(max(wd(S), ht(S)), max(wd(T), ht(T))) >= 3 and not dlocal(S, T, Q)
    return ok, nont, pairs
def inclusion_test():
    ok = True; hit = 0
    for _ in range(6000):
        S = (0, 0, random.randint(1, 3), random.randint(1, 3)); w, h = wd(S), ht(S); s, t = random.choice(((2, 3), (3, 2), (3, 3)))
        ox, oy = random.randint(0, min(s, w) - 1), random.randint(0, min(t, h) - 1); T = (w - ox, h - oy, w - ox + s - 1, h - oy + t - 1); Q = hullr((S, T))
        if wd(Q) <= max(w, s) or ht(Q) <= max(h, t): continue
        ex, ey = random.randint(0, ox), random.randint(0, oy); SpT = (Q[0] - ex, Q[1] - ey, Q[0] - ex + w + s - 1, Q[1] - ey + h + t - 1)
        g = lambda r, k: (r[0] - random.randint(0, k), r[1] - random.randint(0, k), r[2] + random.randint(0, k), r[3] + random.randint(0, k))
        R = g(Q, 1); S2 = g(S, 1); W = hullr((S2, SpT, R)); A = {z for z in cells(W) if random.random() < .33}
        bx, by = random.randint(S2[0], S2[2]), random.randint(S2[1], S2[3]); B = {(bx, by)}
        ins = lambda r: {z for z in A if r[0] <= z[0] <= r[2] and r[1] <= z[1] <= r[3]}
        if not B <= A or close2(B, ins(S2)) != cells(S2) or close2(cells(S), ins(SpT)) != cells(SpT) or close2(cells(Q), ins(R)) != cells(R): continue
        hit += 1; a, b = wd(R), ht(R)
        ok &= close2(B, A) == cells(W) and R[0] - a <= W[0] and W[2] <= R[2] + a and R[1] - b <= W[1] and W[3] <= R[3] + b
    return ok, hit
def strange_test():                  # min over s of max(C2 s/2, 1/(2C1)) f(s) >= C1 when C2 = 2 C1 exp(2C1^2+C1), and failure for C2 = 2 C1
    f = lambda z: -math.log(-math.expm1(-z)); good = True; bad = False
    for C1 in (1.0, 2.0, 3.0, 5.0):
        grid = [C1 * 10 ** (-k / 50) for k in range(0, 1700)]
        good &= all(max(C1 * math.exp(2 * C1 ** 2 + C1) * s, 1 / (2 * C1)) * f(s) >= C1 for s in grid)
        bad |= any(max(C1 * s, 1 / (2 * C1)) * f(s) < C1 for s in grid)
    return good, bad

# ---------------------------------------------------------------- large scales
f = lambda z: -math.log(-math.expm1(-z))
def G_inf(p):                        # int_0^infty h_p
    P = A * math.sqrt(p); g = lambda z: math.log1p(P / (2 * math.sinh(z / 2)))
    lo = math.log(P) - 25                         # z = e^s, the part below contributes < 1e-9 P
    return simpson(lambda s: g(math.exp(s)) * math.exp(s), lo, math.log(60), 20000)
def claim5():
    rows = [(p, G_inf(p) / math.sqrt(p) - A / 2 * math.log(1 / p)) for p in (1e-6, 1e-8, 1e-10, 1e-12)]
    print("   N^-1 G(inf) - (a/2)log(1/p) at p=1e-6..1e-12:", ["%.6f" % r[1] for r in rows], "lambda_3 = %.6f" % LAM3)
    conv = abs(rows[-1][1] - LAM3) < 1e-4 and abs(rows[-1][1] - LAM3) < abs(rows[0][1] - LAM3)
    ded = 0; ident = 0; noD = 0
    h = lambda z: A / (2 * math.sinh(z / 2))
    for _ in range(40000):
        q = 10 ** random.uniform(-10, -4); p = -math.expm1(-q); X = 10 ** random.uniform(math.log10(math.sqrt(q)), 1.3); Y = X * 10 ** random.choice((random.uniform(0, 1), random.uniform(0, .01) , 3 * math.sqrt(q) * random.random() / X if X > 3 * math.sqrt(q) else 0))
        Y = min(Y, 300.0); M = (X + Y) / 2; D = f(X) + f(Y) - 2 * f(M); lhs = math.sqrt(q) * h(X) - math.log1p(math.sqrt(p) * h(M)); rhs = q * (X ** -2 + math.log(1 / q))
        ded = max(ded, (lhs - D) / rhs); noD = max(noD, lhs / rhs)
    print("   largest ratio in (7.2): %.3f, without the convexity term D: %.1f" % (ded, noD))
    # the elementary step, exact form of the sum over the 17 next rectangles
    el = 0; C2 = 2.0e5
    for _ in range(4000):
        q = 10 ** random.uniform(-12, -8); N = q ** -.5; y = 10 ** random.uniform(math.log10(50 * N), math.log10(.02 / q)); x = max(1.0, y / C2 * 10 ** random.uniform(-3, 0)); 
        if y < C2 * x: continue
        pr = {(1, 0): q * y, (0, 1): q * x, (1, 1): q * q * x * y + q, (2, 2): 20 * (q * q * x * y + q) ** 2}
        w = {}
        for (i, j) in pr:
            I = sum(2 * f(q * (x + y) / 2) - f(q * (x + t + .0)) for t in range(i)) + sum(2 * f(q * (x + y) / 2) - f(q * (y + t)) for t in range(j)); w[i, j] = math.exp(I)
        el = max(el, 2 * pr[1, 0] * w[1, 0] + 2 * pr[0, 1] * w[0, 1] + 4 * pr[1, 1] * w[1, 1] + 9 * pr[2, 2] * w[2, 2])
    print("   elementary step sum, largest value %.4f" % el)
    # the chain sum (9.2): exact recursion against 16 L^{1/4} theta^{-1/4} N + O(l^2)
    chain = True; ratios = []
    for p, L, th in ((.02, 1.0, 1.0), (.01, 4.0, 1.0), (.005, 16.0, 2.0)):
        n = 90; c1 = d1 = math.ceil(math.sqrt(th / p)); S = {(c1, d1): 1.0}
        for a in range(c1 + 1, n):
            for b in range(d1 + 1, n):
                S[a, b] = sum((a - c) * (b - d) * L / (p * c * d) ** 3 * v for (c, d), v in S.items() if c < a and d < b)
        r = math.log(max(S.values())) / (L ** .25 * th ** -.25 * p ** -.5); ratios.append(r); chain &= r <= 16
    print("   log of chain sum / (L^{1/4} theta^{-1/4} N):", ["%.2f" % r for r in ratios], "(bound 16)")
    sp, nont, pairs = split_test(); inc, hit = inclusion_test(); st, stbad = strange_test()
    print("   Lemma 9.2a: %d configurations with a non-local core, %d disjoint splits checked. Lemma 9.2b: %d configurations" % (nont, pairs, hit))
    ex = ((0, 0, 9, 4), (0, 5, 7, 11)); exq = hullr(ex)
    return [("exact: Lemma 9.2a, minimal cores split strictly and not double-locally", sp), ("coverage: at least 20 different non-local configurations", nont >= 20), ("exact: Lemma 9.2b, the inclusion on random configurations", inc and hit >= 50),
            ("negative control: Definition 4.4 alone does not give strict sides (10x5 below 8x7)", not dlocal(*ex, exq) and wd(ex[0]) == wd(exq)),
            ("float: strange rectangles, lng f(q sh) >= C_1/q when C_2 = 2 C_1 exp(2C_1^2+C_1)", st), ("negative control: that bound fails for C_2 = 2 C_1", stbad),
            ("float: G(infinity) has third coefficient lambda_3, Lemma 7.1(a)", conv), ("float: inequality (7.2) with constant 10 on 40000 random points", ded < 10),
            ("float: elementary steps sum to at most 1, Lemma 9.5", el <= 1), ("float: chain sums obey (9.2)", chain),
            ("negative control: (7.2) without the convexity term fails", noD > 10)]

def claim6():
    r = compare(True, G_LOC); bad = compare(True, G_NL)
    sq = max(abs((x + A - x) ** 2 - (2 + math.sqrt(2))) for x in (0., 1., 7.))
    mn = min(math.log(m * (m + A) / x) for x, m in ((x, (x + y) / 2) for x, y in ((10 ** random.uniform(-3, 1), 10 ** random.uniform(-6, 1)) for _ in range(5000))))
    print("   smallest gradient entry of the local potential: %.4f (bound -0.1)" % mn)
    return [("exact: local generic crossings = coefficients of 1/(m^2-4mt+2t^2), k+l<=6", all(r.values())), ("float: u_loc = x+a solves the local equation", sq < 1e-12), ("float: gradient of the local potential is at least -0.1", mn >= -.1),
            ("negative control: the full series fails for the local model at (2,2)", not bad[2, 2])]

for i, fn in enumerate((claim1, claim2, claim3, claim4, claim5, claim6), 1): report(i, fn())
print("ALL PASS" if all(OK.values()) else "SOME CHECK FAILED"); sys.exit(0 if all(OK.values()) else 1)
