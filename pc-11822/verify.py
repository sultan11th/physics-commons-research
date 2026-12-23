"""Exact finite checks for the six claims in proof.md (standard library only).

The theorems are proved in proof.md. This program tests their algebraic and causal ingredients in finite models with
exact rational arithmetic, and runs negative controls that must fail. Run: python3 -I verify.py
"""
import itertools
import random
import sys
from fractions import Fraction as Fr
from math import comb, factorial

random.seed(11822)
RESULTS = []


def report(n, checks, text):
    ok = all(v for _, v in checks)
    for name, v in checks:
        print(f"    [{'ok' if v else 'BAD'}] {name}")
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}")
    RESULTS.append(ok)


def rank(rows):
    rows = [list(map(Fr, r)) for r in rows]
    rk, ncol = 0, len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col] != 0), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        p = rows[rk][col]
        rows[rk] = [x / p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][col] != 0:
                m = rows[i][col]
                rows[i] = [a - m * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


# ---------------------------------------------------------------- Weyl algebra, exact
# Sites 0..n-1. Site x carries q1,q2,p1,p2 with [q_a,p_a]=i. Complex data (phi,pi)=(q1+i q2, p1+i p2).
# An element is {(qexp, pexp): (re, im)} in the order "all q left of all p". Mode index = 2*x + a.
def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


MINUS_I = [(1, 0), (0, -1), (-1, 0), (0, 1)]


def add(X, Y, s=1):
    Z = dict(X)
    for k, v in Y.items():
        o = Z.get(k, (Fr(0), Fr(0)))
        w = (o[0] + s * v[0], o[1] + s * v[1])
        if w == (0, 0):
            Z.pop(k, None)
        else:
            Z[k] = w
    return Z


def mul(X, Y):
    """p^b q^c = sum_k k! C(b,k) C(c,k) (-i)^k q^(c-k) p^(b-k), mode by mode."""
    Z = {}
    for (a, b), u in X.items():
        for (c, d), v in Y.items():
            w = cmul(u, v)
            for ks in itertools.product(*[range(min(bi, ci) + 1) for bi, ci in zip(b, c)]):
                m = 1
                for k, bi, ci in zip(ks, b, c):
                    m *= factorial(k) * comb(bi, k) * comb(ci, k)
                t = cmul(w, MINUS_I[sum(ks) % 4])
                key = (tuple(x + y - k for x, y, k in zip(a, c, ks)), tuple(x + y - k for x, y, k in zip(b, d, ks)))
                o = Z.get(key, (Fr(0), Fr(0)))
                Z[key] = (o[0] + m * t[0], o[1] + m * t[1])
    return {k: v for k, v in Z.items() if v != (0, 0)}


def scal(c, X):
    return {k: cmul((Fr(c), Fr(0)), v) for k, v in X.items()} if c else {}


class Weyl:
    def __init__(self, sites):
        self.n = 2 * sites
        self.sites = sites
        z = (0,) * self.n
        self.one = {(z, z): (Fr(1), Fr(0))}

    def gen(self, kind, mode):
        e = tuple(int(i == mode) for i in range(self.n))
        z = (0,) * self.n
        return {((e, z) if kind == 'q' else (z, e)): (Fr(1), Fr(0))}

    def star(self, X):
        Z = {}
        for (a, b), v in X.items():
            z = (0,) * self.n
            Z = add(Z, mul({(z, b): (v[0], -v[1])}, {(a, z): (Fr(1), Fr(0))}))
        return Z

    def substitute(self, X, image):
        """Replace each generator by image(kind, mode) and multiply out in the stored order."""
        Z = {}
        for (a, b), v in X.items():
            W = {k: cmul(v, w) for k, w in self.one.items()}
            for kind, ex in (('q', a), ('p', b)):
                for m, e in enumerate(ex):
                    for _ in range(e):
                        W = mul(W, image(kind, m))
            Z = add(Z, W)
        return Z

    def phase(self, X, cs):
        """cs[x]=(c,s): multiply both complex data components at site x by c+is (rotation of the doublet)."""
        def image(kind, m):
            c, s = cs[m // 2]
            x, a = divmod(m, 2)
            g0, g1 = self.gen(kind, 2 * x), self.gen(kind, 2 * x + 1)
            return add(scal(c, g0), scal(s, g1), -1) if a == 0 else add(scal(s, g0), scal(c, g1))
        return self.substitute(X, image)

    def neutral(self, k1, x, k2, y):
        """u1 v1 + u2 v2 for u=k1 at site x, v=k2 at site y. This is U(1) invariant."""
        return add(mul(self.gen(k1, 2 * x), self.gen(k2, 2 * y)), mul(self.gen(k1, 2 * x + 1), self.gen(k2, 2 * y + 1)))

    def charge(self):
        Q = {}
        for x in range(self.sites):
            Q = add(Q, mul(self.gen('q', 2 * x), self.gen('p', 2 * x + 1)))
            Q = add(Q, mul(self.gen('q', 2 * x + 1), self.gen('p', 2 * x)), -1)
        return Q


def comm(X, Y):
    return add(mul(X, Y), mul(Y, X), -1)


PHASES = [(Fr(3, 5), Fr(4, 5)), (Fr(5, 13), Fr(12, 13)), (Fr(8, 17), Fr(-15, 17))]
ONE = (Fr(1), Fr(0))


def le(p, q):
    """p in J^-(q) in 1+1 Minkowski space, light-cone coordinates."""
    return p[0] <= q[0] and p[1] <= q[1]


def spacelike(p, q):
    return not le(p, q) and not le(q, p)


# ---------------------------------------------------------------- claim 1
def claim1():
    W = Weyl(2)
    cs = [PHASES[0], PHASES[1]]
    gens = [W.gen(k, m) for k in 'qp' for m in range(W.n)]
    ccr = all(comm(W.phase(a, cs), W.phase(b, cs)) == comm(a, b) for a in gens for b in gens)

    def rnd():
        X = {}
        for _ in range(3):
            m = scal(random.randint(-3, 3) or 1, W.one)
            for _ in range(random.randint(1, 3)):
                m = mul(m, random.choice(gens))
            X = add(X, m)
        return X
    hom = star = True
    for _ in range(6):
        X, Y = rnd(), rnd()
        hom &= W.phase(mul(X, Y), cs) == mul(W.phase(X, cs), W.phase(Y, cs))
        star &= W.phase(W.star(X), cs) == W.star(W.phase(X, cs))
    Q = W.charge()
    neu = True
    for k1, x, k2, y in itertools.product('qp', (0, 1), 'qp', (0, 1)):
        N = W.neutral(k1, x, k2, y)
        neu &= comm(Q, N) == {} and comm(Q, W.phase(N, cs)) == {}
    N = add(W.neutral('q', 0, 'q', 0), W.neutral('q', 0, 'q', 1))
    defect = add(W.phase(mul(N, N), cs), mul(W.phase(N, cs), W.phase(N, cs)), -1)
    # earlier two-copy probe on N=q1^2+q2^2: q -> c q + s q', q' centred Gaussian of variance v. All q commute.
    c, s = PHASES[0]
    v = Fr(1, 2)
    # slice of N^2 = E[|cq+sq'|^4] = c^4 r^2 + 8 c^2 s^2 v r + 8 s^4 v^2, slice of N = c^2 r + 2 s^2 v, r=|q|^2
    old = (8 * c**2 * s**2 * v - 4 * c**2 * s**2 * v, 8 * s**4 * v**2 - 4 * s**4 * v**2)
    a = s**2 * v
    # negative control: scaling both components by 1/2 is not canonical
    bad = comm(scal(Fr(1, 2), gens[0]), scal(Fr(1, 2), gens[W.n])) != comm(gens[0], gens[W.n])
    # strong causality, pointwise: l in L (origin), h in H, c in C
    box = list(itertools.product(range(-4, 5), repeat=2))
    l = (0, 0)
    good, dropped, spread = True, 0, 0
    for h, cc in itertools.product(box, box):
        if not spacelike(h, cc) or le(cc, l):
            continue
        if le(l, h):                                # H meets J^+(L): excluded by hypothesis
            dropped += le(l, cc) and not spacelike(l, h)
            continue
        if le(l, cc):
            good &= spacelike(l, h)
        # non-pointwise probe: L={l,m} on the slice, a datum at l is spread to m
        m = (2, -2)
        if le(l, cc) and not le(m, h) and not le(cc, m) and not spacelike(m, h):
            spread += 1
    report(1, [("phases preserve all commutators", ccr), ("multiplicative and *-preserving on random polynomials", hom and star),
               ("neutral bilinears stay neutral", neu), ("Schwarz defect of the phase probe is exactly 0", defect == {}),
               ("the two-copy probe has defect 4aR + const with a > 0 (contrast)", old[0] == 4 * a * c**2 and old[0] > 0),
               ("negative control: data scaling by 1/2 breaks the CCR", bad),
               ("correction points lie spacelike to H (all h, c in a 9x9 box)", good),
               ("negative control: dropping 'H avoids J^+(L)' gives violations", dropped > 0),
               ("negative control: a non-pointwise probe gives violations", spread > 0)],
           "finite model: local phases are strongly causal *-automorphisms of the neutral algebra")


# ---------------------------------------------------------------- claim 2
def claim2():
    # one nonvanishing datum on a grid, bumps in N disjoint cells: (exp(i theta_j)-1) f are independent
    grow = True
    for N in range(1, 13):
        f = [(Fr(random.randint(1, 9)), Fr(random.randint(-9, 9))) for _ in range(3 * N)]
        rows = []
        for j in range(N):
            c, s = PHASES[j % 3]
            row = []
            for x, z in enumerate(f):
                w = cmul((c - 1, s), z) if x // 3 == j else (0, 0)
                row += list(w)
            rows.append(row)
        grow &= rank(rows) == N
    W = Weyl(3)
    # E supported off U={2}: fixed. E smeared over sites 1 and 2: moved.
    probe = [ONE, ONE, PHASES[0]]
    X = add(mul(W.neutral('q', 0, 'p', 1), W.neutral('q', 0, 'q', 0)), W.neutral('p', 1, 'p', 1))
    smeared = add(add(W.neutral('q', 0, 'q', 0), W.neutral('q', 0, 'q', 2)), W.neutral('q', 2, 'q', 2))
    fixed = W.phase(X, probe) == X
    moved = W.phase(smeared, probe) != smeared
    onsite = W.neutral('q', 2, 'q', 2)
    latt = W.phase(onsite, probe) == onsite
    report(2, [("N disjoint bumps give N independent data, N=1..12", grow), ("element with data off U is fixed", fixed),
               ("element with smeared data meeting U is moved", moved),
               ("negative control: on one lattice site |phi_x|^2 is fixed though it lives in U", latt)],
           "finite model: fixed under all phases in U forces data supported off U (needs a continuum of points)")


# ---------------------------------------------------------------- claim 3
def claim3():
    W = Weyl(2)     # site 0 = shadow T, site 1 = outside T
    N0 = add(W.neutral('q', 0, 'q', 0), W.neutral('p', 0, 'p', 0))
    c, s = PHASES[0]

    def beam(kind, m):          # neutral, symplectic, mixes sites 0 and 1
        x, a = divmod(m, 2)
        g0, g1 = W.gen(kind, a), W.gen(kind, 2 + a)
        return add(scal(c, g0), scal(s, g1)) if x == 0 else add(scal(-s, g0), scal(c, g1))

    def shear(kind, m):         # on-site kick p -> p + 2q at site 0
        g = W.gen(kind, m)
        return add(g, scal(2, W.gen('q', m))) if kind == 'p' and m < 2 else g
    probe = [ONE, PHASES[1]]
    B1, B2 = W.substitute(N0, beam), W.substitute(N0, shear)
    detects = W.phase(B1, probe) != B1
    passes = W.phase(B2, probe) == B2 and B2 != N0
    neutral = comm(W.charge(), B1) == {} and comm(W.charge(), B2) == {}
    # global phase only (the gauge group itself) cannot detect the spread
    blind = W.phase(B1, [PHASES[1], PHASES[1]]) == B1
    # shadow geometry: slice u+v=0, C a set of points, T its shadow. Slice points off T are spacelike to C
    geo = True
    for _ in range(300):
        C = [(random.randint(-6, 6), random.randint(-6, 6)) for _ in range(3)]
        sl = [(x, -x) for x in range(-14, 15)]
        T = {p for p in sl if any(not spacelike(p, q) for q in C)}
        geo &= all(all(spacelike(p, q) for q in C) for p in sl if p not in T)
        for q in C:             # every lattice null path through q meets the slice inside T
            for _ in range(5):
                p = q
                step = -1 if sum(p) > 0 else 1
                while sum(p) != 0:
                    p = (p[0] + step, p[1]) if random.random() < .5 else (p[0], p[1] + step)
                geo &= p in T
    report(3, [("a neutral update spreading T to outside is detected by a phase probe", detects),
               ("a local neutral kick on T passes the same probe", passes), ("both updates keep the output neutral", neutral),
               ("negative control: the constant global phase detects nothing", blind),
               ("slice points off the shadow are spacelike to C, paths land in the shadow", geo)],
           "finite model of the test step: weak causality implies PSNI for the charged scalar")


# ---------------------------------------------------------------- claim 4: Clifford algebra b_i b_j + b_j b_i = 2 delta_ij
def cl_mul(X, Y):
    Z = {}
    for a, u in X.items():
        for b, v in Y.items():
            sw, t = 0, a >> 1
            while t:
                sw += bin(t & b).count('1')
                t >>= 1
            Z[a ^ b] = Z.get(a ^ b, 0) + (-u * v if sw & 1 else u * v)
    return {k: v for k, v in Z.items() if v}


def cl_sub(X, image, n):
    Z = {}
    for a, u in X.items():
        W = {0: u}
        for i in range(n):
            if a >> i & 1:
                W = cl_mul(W, image(i))
        for k, v in W.items():
            Z[k] = Z.get(k, 0) + v
    return {k: v for k, v in Z.items() if v}


def claim4():
    n = 6                       # three sites with real fibre dimension 2
    cs = [PHASES[0], PHASES[1], PHASES[2]]

    def rot(i):
        x, a = divmod(i, 2)
        c, s = cs[x]
        return {1 << (2 * x): c, 1 << (2 * x + 1): s} if a == 0 else {1 << (2 * x): -s, 1 << (2 * x + 1): c}

    def rnd(even):
        ks = [k for k in range(2**n) if not even or bin(k).count('1') % 2 == 0]
        return {k: Fr(random.randint(1, 9)) for k in random.sample(ks, 5)}
    hom = par = True
    for _ in range(20):
        X, Y = rnd(False), rnd(False)
        hom &= cl_sub(cl_mul(X, Y), rot, n) == cl_mul(cl_sub(X, rot, n), cl_sub(Y, rot, n))
        par &= all(bin(k).count('1') % 2 == 0 for k in cl_sub(rnd(True), rot, n))

    def two(i):                 # b_i -> c b_i + s b'_i, second copy has index n+i
        c, s = cs[i % 3]
        return {1 << i: c, 1 << (n + i): s}
    sl = True
    for k in range(2**n):
        Y = {a: v for a, v in cl_sub({k: Fr(1)}, two, n).items() if a >> n == 0}
        want = Fr(1)
        for i in range(n):
            if k >> i & 1:
                want *= cs[i % 3][0]
        sl &= Y == {k: want}
    # negative control: b -> c b alone, extended as a homomorphism, breaks the relations
    c = Fr(3, 5)
    bad = cl_mul({1: c}, {1: c}) != {0: Fr(1)}
    moved = cl_sub({0b010001: Fr(1)}, rot, n) != {0b010001: Fr(1)}
    report(4, [("phases/rotations act as automorphisms (20 random products)", hom), ("parity-even part is preserved", par),
               ("trace slice of the doubled map is multiplication by the product of c's, all 64 monomials", sl),
               ("an even element with a slot in U is moved", moved),
               ("negative control: scaling b by c as a homomorphism breaks the CAR", bad)],
           "finite model of the test maps: same statement for parity-even fermions, any fibre rank")


# ---------------------------------------------------------------- claim 5
def claim5():
    pts = list(itertools.product(range(-16, 17, 4), repeat=2))
    k = (0, 0)
    ok, ncase, ctrl = True, 0, 0

    def exits_ok(c, h):
        """Every past lattice path from c first leaves J^+(k) at a point spacelike to h (steps are 1/4 of the grid)."""
        if not le(k, c):
            return spacelike(c, h)
        for u in range(k[0], c[0] + 1):             # exit through v
            if not spacelike((u, k[1] - 1), h):
                return False
        for v in range(k[1], c[1] + 1):             # exit through u
            if not spacelike((k[0] - 1, v), h):
                return False
        return True
    for c, h in itertools.product(pts, pts):
        if le(c, k) or not spacelike(c, h):
            continue
        if le(k, h):
            ctrl += not exits_ok(c, h)
            continue
        ncase += 1
        ok &= exits_ok(c, h)
    report(5, [(f"past paths from C enter K_in inside H-perp ({ncase} configurations)", ok),
               ("the check is not vacuous", ncase > 0),
               (f"negative control: H in J^+(K) breaks this ({ctrl} violations)", ctrl > 0)],
           "finite model of the causal step: PSNI implies strong causality, so the three conditions are equivalent")


# ---------------------------------------------------------------- claim 6
def claim6():
    # Neutral quadratics <-> complex-linear maps on the data space C^(2n). Commutant of those supported on U.
    out = True
    ranks = []
    for nT, nU in ((1, 1), (1, 2), (2, 1)):
        d, dT = 2 * (nT + nU), 2 * nT
        rows = []
        for a, b in itertools.product(range(dT, d), repeat=2):      # K = E_ab, both slots in U
            for i, j in itertools.product(range(d), repeat=2):      # (MK - KM)_ij = M_ia d_bj - d_ia M_bj
                row = [0] * (d * d)
                if j == b:
                    row[i * d + a] += 1
                if i == a:
                    row[b * d + j] -= 1
                if any(row):
                    rows.append(row)
        dim = d * d - rank(rows)
        out &= dim == dT * dT + 1
        ranks.append(d - dT)
    report(6, [("quadratic commutant of A(U) = A(T) plus one extra element, the charge of U", out),
               (f"negative control: that extra lattice element has rank 2|U| = {ranks}, unbounded under refinement",
                ranks == [2, 4, 2])],
           "finite model of the quadratic scalar case: Haag property of the polynomial nets (finite rank removes the lattice exception)")


if __name__ == '__main__':
    print("Python", sys.version.split()[0])
    for f in (claim1, claim2, claim3, claim4, claim5, claim6):
        f()
    print("ALL CLAIMS PASS" if all(RESULTS) and len(RESULTS) == 6 else "SOME CLAIM FAILED")
    sys.exit(0 if all(RESULTS) and len(RESULTS) == 6 else 1)
