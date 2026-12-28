#!/usr/bin/env python3
"""Checks for the C^1 density theorem on the realizable 1-jet domain X32+.

Run: python3 -I verify.py      (about 20 seconds, needs numpy)
Exact parts use fractions.Fraction or arithmetic modulo a prime.
Coordinates of X (32 reals):
  0..3   rho_11, rho_22, Re rho_12, Im rho_12
  4+8k.. X_k entries 11,12,21,22 as (Re, Im) pairs, k = 0,1,2
  28..31 tau_11, tau_22, Re tau_12, Im tau_12
Every PASS line says what the program tests. The theorem itself rests on proof.md.
"""
import itertools
import random
import sys
from fractions import Fraction as F

import numpy as np

random.seed(20261228)
NV = 32
OK = {}


def record(k, cond, what):
    OK.setdefault(k, True)
    if not cond:
        OK[k] = False
        print("   FAILED:", what)


# ---------------------------------------------------------------- dual numbers
class Dual:
    """value and gradient, over any field"""
    __slots__ = ("v", "g")

    def __init__(self, v, g):
        self.v, self.g = v, g

    def __add__(s, o):
        if isinstance(o, Dual):
            return Dual(s.v + o.v, [a + b for a, b in zip(s.g, o.g)])
        return Dual(s.v + o, s.g)
    __radd__ = __add__

    def __neg__(s):
        return Dual(-s.v, [-a for a in s.g])

    def __sub__(s, o):
        return s + (-o)

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if isinstance(o, Dual):
            a, b = s.v, o.v
            return Dual(a * b, [(a * y if y else 0) + (b * x if x else 0) for x, y in zip(s.g, o.g)])
        return Dual(s.v * o, [a * o for a in s.g])
    __rmul__ = __mul__

    def inv(s):
        w = 1 / s.v
        return Dual(w, [-w * w * a for a in s.g])


def inv(x):
    return x.inv() if isinstance(x, Dual) else 1 / x


def seed(vals):
    k = len(vals)
    return [Dual(v, [1 if i == j else 0 for j in range(k)]) for i, v in enumerate(vals)]


# ------------------------------------------------------- 2x2 complex matrices
# a matrix is ((a,b),(c,d)) with entries (re, im)
def cm(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def ca(a, b):
    return (a[0] + b[0], a[1] + b[1])


def mm(A, B):
    return [[ca(cm(A[i][0], B[0][j]), cm(A[i][1], B[1][j])) for j in range(2)] for i in range(2)]


def ma(A, B):
    return [[ca(A[i][j], B[i][j]) for j in range(2)] for i in range(2)]


def ms(c, A):
    return [[(c * A[i][j][0], c * A[i][j][1]) for j in range(2)] for i in range(2)]


def mi(A):   # i*A
    return [[(-A[i][j][1], A[i][j][0]) for j in range(2)] for i in range(2)]


def dag(A):
    return [[(A[j][i][0], -A[j][i][1]) for j in range(2)] for i in range(2)]


def adj(A):
    return [[A[1][1], (-A[0][1][0], -A[0][1][1])], [(-A[1][0][0], -A[1][0][1]), A[0][0]]]


def tr(A):
    return ca(A[0][0], A[1][1])


def herm(a, c, br, bi):
    return [[(a, 0), (br, bi)], [(br, -bi), (c, 0)]]


def pauli(H):   # H = (h0 + h.sigma)/2
    return H[0][0][0] + H[1][1][0], [2 * H[0][1][0], -2 * H[0][1][1], H[0][0][0] - H[1][1][0]]


def unpack(x):
    rho = herm(*x[0:4])
    X = []
    for k in range(3):
        y = x[4 + 8 * k: 12 + 8 * k]
        X.append([[(y[0], y[1]), (y[2], y[3])], [(y[4], y[5]), (y[6], y[7])]])
    return rho, X, herm(*x[28:32])


def pack(rho, X, tau):
    def h(H):
        return [H[0][0][0], H[1][1][0], H[0][1][0], H[0][1][1]]
    out = h(rho)
    for M in X:
        for i in range(2):
            for j in range(2):
                out += [M[i][j][0], M[i][j][1]]
    return out + h(tau)


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def det3(a, b, c):
    return dot(a, cross(b, c))


# ------------------------------------------------------------------- features
HALF, QUART = F(1, 2), F(1, 4)


def core(x):
    """n, det, grad n, d, L_nu, S, A, G from the 32 coordinates"""
    rho, X, tau = unpack(x)
    n = rho[0][0][0] + rho[1][1][0]
    detr = rho[0][0][0] * rho[1][1][0] - (rho[0][1][0] * rho[0][1][0] + rho[0][1][1] * rho[0][1][1])
    ar = adj(rho)
    gn = [2 * tr(M)[0] for M in X]
    d = [2 * tr(mm(ar, M))[0] for M in X]
    L = [ma(mm(rho, M), dag(mm(rho, M))) for M in X]
    S = ms(detr, tau)
    B = tr(mm(rho, tau))[0]
    for M in X:
        S = ma(S, ms(-HALF, mm(mm(M, ar), dag(M))))
        B = B + HALF * tr(mm(M, M))[0]
    ni = inv(n)
    A = (B - QUART * dot(gn, gn)) * ni
    return dict(n=n, det=detr, gn=gn, d=d, L=L, S=S, A=A, G=dot(gn, d), ni=ni, gn2=dot(gn, gn))


def wpoint(c, rho):
    """coordinates of W: n, m, l0 (orbital vector), M (rows orbital, columns spin), s0, s"""
    n, m = pauli(rho)
    lp = [pauli(L) for L in c["L"]]
    s0, s = pauli(c["S"])
    return n, m, [q[0] for q in lp], [q[1] for q in lp], s0, s


def cayley(w):
    """the 257 generators of R[W]^{SO(3)orb x SO(3)spin}: list of (value) in a fixed order"""
    n, m, l0, M, s0, s = w
    col = [[M[i][a] for i in range(3)] for a in range(3)]
    y = [dot(l0, col[a]) for a in range(3)]
    C = [[dot(col[a], col[b]) for b in range(3)] for a in range(3)]
    detM = det3(*col)
    c = [det3(l0, col[1], col[2]), det3(l0, col[2], col[0]), det3(l0, col[0], col[1])]

    def ap(v):
        return [dot(C[a], v) for a in range(3)]
    vec = []
    for v in (m, s, y, c):
        v1 = ap(v)
        vec.append([v, v1, ap(v1)])
    C2 = [ap([C[a][b] for a in range(3)]) for b in range(3)]
    out = [n, s0, dot(l0, l0), C[0][0] + C[1][1] + C[2][2], C2[0][0] + C2[1][1] + C2[2][2],
           dot(C2[0], C[0]) + dot(C2[1], C[1]) + dot(C2[2], C[2]), detM]
    for i in range(4):
        for j in range(i, 4):
            for k in range(3):
                out.append(dot(vec[i][0], vec[j][k]))
    flat = [vec[i][k] for i in range(4) for k in range(3)]
    for a, b in itertools.combinations(range(12), 2):
        cr = cross(flat[a], flat[b])
        for e in range(b + 1, 12):
            out.append(dot(cr, flat[e]))
    return out


def gen_meta():
    """names, parity under time reversal, degree in W, kind"""
    vn, vp, vd = ["m", "s", "y", "c"], [1, 1, 1, 0], [1, 1, 2, 3]
    meta = [("n", 0, 1, "s"), ("s0", 0, 1, "s"), ("|l0|^2", 0, 2, "s"), ("trC", 0, 2, "s"), ("trC^2", 0, 4, "s"),
            ("trC^3", 0, 6, "s"), ("detM", 1, 3, "s")]
    for i in range(4):
        for j in range(i, 4):
            for k in range(3):
                meta.append((f"{vn[i]}.C^{k}{vn[j]}", (vp[i] + vp[j]) % 2, vd[i] + vd[j] + 2 * k, "dot"))
    fl = [(f"C^{k}{vn[i]}", vp[i], vd[i] + 2 * k) for i in range(4) for k in range(3)]
    for a, b, e in itertools.combinations(range(12), 3):
        t = (fl[a], fl[b], fl[e])
        meta.append(("det[" + ",".join(z[0] for z in t) + "]", sum(z[1] for z in t) % 2, sum(z[2] for z in t), "det"))
    return meta


META = gen_meta()


def final_list():
    """T-even generators: even ones, and products of two odd ones that are not both triple products"""
    lst = [(i,) for i, q in enumerate(META) if q[1] == 0]
    odd = [i for i, q in enumerate(META) if q[1] == 1]
    for a in range(len(odd)):
        for b in range(a, len(odd)):
            if not (META[odd[a]][3] == "det" and META[odd[b]][3] == "det"):
                lst.append((odd[a], odd[b]))
    return lst


FINAL = final_list()

# --------------------------------------------------------------- group action


def rq(k=5):
    return F(random.randint(-9 * k, 9 * k), random.randint(1, k))


def unit_quat():
    while True:
        q = [F(random.randint(-4, 4)) for _ in range(4)]
        N = sum(a * a for a in q)
        if N:
            break
    a, b, c, d = q     # the square of q divided by |q|^2 is a rational unit quaternion
    return [(a * a - b * b - c * c - d * d) / N, 2 * a * b / N, 2 * a * c / N, 2 * a * d / N]


def su2(q):
    a, b, c, d = q
    return [[(a, b), (c, d)], [(-c, d), (a, -b)]]


def rot(q):
    a, b, c, d = q
    return [[a * a + b * b - c * c - d * d, 2 * (b * c - a * d), 2 * (b * d + a * c)],
            [2 * (b * c + a * d), a * a - b * b + c * c - d * d, 2 * (c * d - a * b)],
            [2 * (b * d - a * c), 2 * (c * d + a * b), a * a - b * b - c * c + d * d]]


def act(x, U, g, R):
    """rotate the index nu by R, shift by g_nu, conjugate by U"""
    rho, X, tau = unpack(x)
    X = [ma(ma(ms(R[i][0], X[0]), ms(R[i][1], X[1])), ms(R[i][2], X[2])) for i in range(3)]
    t = tau
    Y = []
    for M, h in zip(X, g):
        t = ma(t, ms(HALF, ma(ma(mi(mm(h, dag(M))), ms(-1, mi(mm(M, h)))), mm(mm(h, rho), h))))
        Y.append(ma(M, mi(mm(h, rho))))
    Ud = dag(U)
    return pack(mm(mm(U, rho), Ud), [mm(mm(U, M), Ud) for M in Y], mm(mm(U, t), Ud))


def treverse(x):
    sy = [[(0, 0), (0, -1)], [(0, 1), (0, 0)]]

    def T(H):
        cc = [[(H[i][j][0], -H[i][j][1]) for j in range(2)] for i in range(2)]
        return mm(mm(sy, cc), sy)
    rho, X, tau = unpack(x)
    return pack(T(rho), [T(M) for M in X], T(tau))


def random_g():
    return [herm(rq(), rq(), rq(), rq()) for _ in range(3)]


def all_values(x):
    c = core(x)
    rho = unpack(x)[0]
    return [c["ni"], c["A"], c["gn2"], c["G"]] + cayley(wpoint(c, rho)), c


# =================================================================== CLAIM 1
def claim1():
    for trial in range(6):
        x = [rq() for _ in range(NV)]
        if x[0] + x[1] == 0:
            continue
        v, c = all_values(x)
        qU, qR, g = unit_quat(), unit_quat(), random_g()
        x2 = act(x, su2(qU), g, rot(qR))
        v2, c2 = all_values(x2)
        record(1, v == v2, "generators change under gauge and rotation")
        # shift alone leaves L, S-conjugation, grad n and d fixed as matrices
        one = [[F(int(i == j)) for j in range(3)] for i in range(3)]
        x3 = act(x, su2([F(1), F(0), F(0), F(0)]), g, one)
        c3 = core(x3)
        record(1, c3["L"] == c["L"] and c3["gn"] == c["gn"] and c3["d"] == c["d"] and c3["S"] == c["S"], "shift")
        v4, _ = all_values(treverse(x))
        record(1, v4[:4] == v[:4], "time reversal, first four")
        record(1, all(b == (-a if q[1] else a) for a, b, q in zip(v[4:], v4[4:], META)), "time reversal parity")
    # negative control: sum Tr X^+X is not gauge invariant
    x = [rq() for _ in range(NV)]
    x2 = act(x, su2(unit_quat()), random_g(), rot(unit_quat()))
    bad = [sum(a * a for a in z[4:28]) for z in (x, x2)]
    record(1, bad[0] != bad[1], "negative control: Tr X^+X passed as invariant")
    print(f"   {len(META)} generators before time reversal, {len(FINAL)} after it, D = {len(FINAL) + 4}")
    print("   negative control: sum Tr X^+X changes under the gauge group, as it must")


# =================================================================== CLAIM 2
P = 1048573


def invariant_dims(dmax):
    """dimension of T-even SO(3)xSO(3) invariants in Sym^d(W), by characters"""
    def add(a, b, s=1):
        r = dict(a)
        for k, v in b.items():
            r[k] = r.get(k, 0) + s * v
        return r

    def mul(a, b):
        r = {}
        for (i, j), v in a.items():
            for (k, l), w in b.items():
                r[(i + k, j + l)] = r.get((i + k, j + l), 0) + v * w
        return r

    def ch(k, eps):
        e = eps ** k
        r = {(0, 0): 2}
        for j in (-k, 0, k):
            r = add(r, {(0, j): 2 * e})            # m, s
            r = add(r, {(j, 0): 1})                # l0
            for i in (-k, 0, k):
                r = add(r, {(i, j): e})            # M
        return r
    tot = []
    for eps in (1, -1):
        h = [{(0, 0): F(1)}]
        for d in range(1, dmax + 1):
            r = {}
            for k in range(1, d + 1):
                r = add(r, mul(h[d - k], ch(k, eps)))
            h.append({k: v / d for k, v in r.items()})
        # Weyl integration: multiplicity of the trivial representation
        tot.append([q.get((0, 0), 0) - q.get((1, 0), 0) - q.get((0, 1), 0) + q.get((1, 1), 0) for q in h])
    return [int((a + b) / 2) for a, b in zip(*tot)]


def rank_mod(Mx):
    Mx = Mx.copy() % P
    r = 0
    for c in range(Mx.shape[1]):
        piv = np.nonzero(Mx[r:, c])[0]
        if len(piv) == 0:
            continue
        p = r + piv[0]
        if p != r:
            Mx[[r, p]] = Mx[[p, r]]
        Mx[r] = Mx[r] * pow(int(Mx[r, c]), -1, P) % P
        rows = np.nonzero(Mx[r + 1:, c])[0] + r + 1
        Mx[rows] = (Mx[rows] - Mx[rows, c][:, None] * Mx[r]) % P
        r += 1
        if r == Mx.shape[0]:
            break
    return r


class ModArr:
    """vectorised arithmetic modulo P"""
    __slots__ = ("a",)

    def __init__(self, a):
        self.a = a % P

    def __add__(s, o):
        return ModArr(s.a + (o.a if isinstance(o, ModArr) else o))
    __radd__ = __add__

    def __mul__(s, o):
        return ModArr(s.a * (o.a if isinstance(o, ModArr) else o))
    __rmul__ = __mul__

    def __neg__(s):
        return ModArr(-s.a)

    def __sub__(s, o):
        return s + (-o)


def claim2(dmax=6):
    dims = invariant_dims(dmax)
    npts = max(dims) + 12
    rng = np.random.default_rng(5)
    w = [ModArr(rng.integers(0, P, npts)) for _ in range(20)]
    pt = (w[0], w[1:4], w[4:7], [w[7:10], w[10:13], w[13:16]], w[16], w[17:20])
    val = cayley(pt)
    gens = []
    for t in FINAL:
        deg = sum(META[i][2] for i in t)
        if deg <= dmax:
            a = val[t[0]].a
            for i in t[1:]:
                a = a * val[i].a % P
            gens.append((deg, a))
    gens.sort(key=lambda q: q[0])
    got = []
    for d in range(1, dmax + 1):
        proj = np.zeros((npts, npts), dtype=np.int64)     # random projection of the monomial columns
        count = 0

        def rec(i, left, cur):
            nonlocal count
            if left == 0:
                count += 1
                proj[:] = (proj + cur[:, None] * rng.integers(0, P, npts)[None, :]) % P
                return
            for j in range(i, len(gens)):
                if gens[j][0] > left:
                    break
                rec(j, left - gens[j][0], cur * gens[j][1] % P)
        rec(0, d, np.ones(npts, dtype=np.int64))
        rk = rank_mod(proj)
        got.append(rk)
        record(2, rk == dims[d], f"degree {d}: rank {rk}, dimension {dims[d]}")
    print("   dimensions of the invariants of degree 1..%d by characters: %s" % (dmax, dims[1:]))
    print("   ranks of the products of the listed generators:            %s" % got)
    # negative control: without the pairing m.s the list must fall short in degree 2
    drop = [g for g, t in zip([sum(META[i][2] for i in t) for t in FINAL], FINAL) if g == 2 and META[t[0]][0] != "m.C^0s"]
    n2 = 3 + len(drop)       # n^2, n s0, s0^2 and the remaining quadratic generators
    record(2, n2 < dims[2], "negative control")
    print(f"   negative control: without m.s only {n2} of {dims[2]} quadratic invariants are reached")


# =================================================================== CLAIM 3
def slice_point(N, x0, a, w, c):
    """boundary point rho = diag(N,0), X = x0 e1e1^+, T = [[a,w],[w*,c]]"""
    z = [F(0)] * NV
    z[0] = N
    for k in range(3):
        z[4 + 8 * k] = x0[k]
    z[28] = a + dot(x0, x0) / (2 * N)
    z[29], z[30], z[31] = c, w[0], w[1]
    return z


def normal_jet(D, N, x0):
    """split a gradient at a slice point: (list that must vanish, Re beta, r)"""
    zero = [D[0]] + D[28:32]
    beta = []
    s12 = [F(0), F(0)]
    for k in range(3):
        g = D[4 + 8 * k: 12 + 8 * k]
        zero += [g[0], g[1], g[2], g[3], g[4], g[5], g[7]]
        beta.append(g[6])
    zero += D[2:4] + s12
    zero += cross(beta, x0)
    return zero, beta, D[1]


def claim3():
    npt = 0
    for trial in range(2):
        N = F(random.randint(1, 5), random.randint(1, 3))
        x0 = [rq(2) for _ in range(3)] if trial else [F(0)] * 3
        a = F(random.randint(1, 5), 2)
        # E_h and its gradient in (N, x0, a): differentiate h along Y(N,x,a)
        p = seed([N] + x0 + [a])
        zero = Dual(F(0), [0] * 5)
        y = [zero] * NV
        y[0] = p[0]
        for k in range(3):
            y[4 + 8 * k] = p[1 + k]
        y[28] = p[4] + HALF * dot(p[1:4], p[1:4]) * p[0].inv()
        Eh, _ = all_values(y)
        jets = []
        # (w, c) with a c >= |w|^2, several w and c
        wc = [((F(0), F(0)), F(0)), ((F(0), F(0)), F(1)), ((a / 2, F(0)), F(1)), ((F(0), a / 3), F(2)),
              ((a / 2, -a / 2), a / 2 + 1)]
        for w, c in wc:
            npt += 1
            assert a * c >= w[0] ** 2 + w[1] ** 2
            X = seed(slice_point(N, x0, a, w, c))
            h, cr = all_values(X)
            arg = [cr["n"]] + [HALF * g for g in cr["gn"]] + [cr["A"]]
            row = []
            record(3, [q.v for q in arg] == [N] + x0 + [a], "A or grad n has the wrong boundary value")
            for hh, E in zip(h, Eh):
                record(3, hh.v == E.v, "value depends on w or c")
                D = list(hh.g)
                for e_i, q in zip(E.g, arg):
                    if e_i:
                        D = [u - e_i * v for u, v in zip(D, q.g)]
                z, beta, r = normal_jet(D, N, x0)
                record(3, all(t == 0 for t in z), "a forbidden gradient component is not zero")
                row.append((beta, r))
            jets.append(row)
        for i in range(len(Eh)):
            r0 = jets[0][i][1]
            r1 = jets[1][i][1] - r0
            for (w, c), row in zip(wc, jets):
                record(3, row[i][0] == jets[0][i][0], "beta depends on w or c")
                record(3, row[i][1] == r0 + r1 * c, "r is not affine in T_dd or depends on T_ud")
    print(f"   {len(Eh)} features (257 generators and 1/n, A, |grad n|^2, G), {npt} exact boundary points, all gradients have the form of Theorem B")
    # negative control: tau_22^2 (not invariant) and the profile c^2 of det*Tr T^2
    X = seed(slice_point(F(1), [F(1), F(0), F(0)], F(1), (F(0), F(0)), F(1)))
    z, _, _ = normal_jet((X[29] * X[29]).g, F(1), [F(1), F(0), F(0)])
    record(3, any(t != 0 for t in z), "negative control 1")
    # det*Tr(T^2) = Tr(S^2)/det is invariant and continuous but not C^1. Near the boundary (rho_22 = 10^-6) its
    # rho_22-derivative is not affine in T_22, while the one of det*Tr T = Tr S is.
    second = []
    for fn in (lambda q: tr(mm(q["S"], q["S"]))[0] * inv(q["det"]), lambda q: tr(q["S"])[0]):
        r = []
        for c in (0, 1, 2):
            z = slice_point(F(1), [F(0)] * 3, F(1), (F(0), F(0)), F(c))
            z[1] = F(1, 10 ** 6)
            r.append(fn(core(seed(z))).g[1])
        second.append(r[2] - 2 * r[1] + r[0])
    record(3, abs(second[0]) > 1 and second[1] == 0, "negative control 2")
    print("   negative controls: tau_22^2 is rejected, det*Tr(T^2), which is not C^1, fails the affine test")


# =================================================================== CLAIM 4
def claim4():
    for trial in range(20):
        N, a, c = [F(random.randint(1, 9), random.randint(1, 4)) for _ in range(3)]
        x0 = [rq(3) for _ in range(3)]
        w = (F(0), F(0)) if trial % 2 else (a * F(1, 3), F(0))
        if a * c < w[0] ** 2:
            w = (F(0), F(0))
        x = seed(slice_point(N, x0, a, w, c))
        q = core(x)
        trS = tr(q["S"])[0]
        x2 = dot(x0, x0)
        e22 = [F(int(i == 1)) for i in range(NV)]
        rx = [F(0)] * NV
        for k in range(3):
            rx[4 + 8 * k + 6] = x0[k]
        record(4, q["det"].v == 0 and trS.v == 0 and q["G"].v == 0, "values")
        record(4, q["det"].g == [N * t for t in e22], "D det")
        record(4, trS.g == [N * (a + c) * t for t in e22], "D Tr S")
        record(4, q["G"].g == [4 * N * u + 4 * x2 * t for u, t in zip(rx, e22)], "D G")
        # prescribed jet (r0 + r1 c, b x0)
        r0, r1, b = rq(), rq(), rq()
        ni = q["ni"]
        Pp = (b * QUART) * ni * q["G"] + (r0 - r1 * a - b * x2 / N) * ni * q["det"] + r1 * ni * trS
        record(4, Pp.g == [b * u + (r0 + r1 * c) * t for u, t in zip(rx, e22)], "matching")
        wrong = (b * QUART) * ni * q["G"] + (r0 - r1 * a) * ni * q["det"] + r1 * ni * trS
        if b * x2 != 0:
            record(4, wrong.g != [b * u + (r0 + r1 * c) * t for u, t in zip(rx, e22)], "negative control")
    print("   20 exact boundary points. Negative control: dropping the correction |x0|^2 b/N breaks the match")


# =================================================================== CLAIM 5
def omega2(q, rho):
    m = pauli(rho)[1]
    r = q["det"] * q["det"] + dot(q["d"], q["d"])
    for L in q["L"]:
        z = cross(m, pauli(L)[1])
        r = r + dot(z, z)
    return r


def claim5():
    for trial in range(200):
        N = F(random.randint(2, 9), random.randint(1, 4))
        t = F(random.randint(1, 60), 100) * min(N, 1)
        if t * t > N / 4:
            t = N / (4 * max(N, 1))
        x0, p, u, v = [[rq(3) / 9 for _ in range(3)] for _ in range(4)]
        k1, k2, k3 = [rq(3) / 9 for _ in range(3)]
        T = [k1 * k1 + 1, k2 * k2 + k3 * k3, (k1 * k2), (k1 * k3)]     # positive semidefinite
        s = [rq(3) for _ in range(3)]

        def point(th, s):
            """rho = diag(N, th t^2), X = [[x0, th t q1],[0, th(t p + i t s)]], tau as at th = 1"""
            z = [F(0)] * NV
            z[0], z[1] = N, th * t * t
            for k in range(3):
                z[4 + 8 * k] = x0[k]
                z[6 + 8 * k], z[7 + 8 * k] = th * t * u[k], th * t * v[k]
                z[10 + 8 * k], z[11 + 8 * k] = th * t * p[k], th * t * s[k]
            z[28] = T[0] + dot(x0, x0) / (2 * N) + (dot(u, u) + dot(v, v)) / 2
            z[29] = T[1] + (dot(p, p) + dot(s, s)) / 2
            z[30] = T[2] + (dot(u, p) + dot(v, s)) / 2      # q1 (p - i s)/2
            z[31] = T[3] + (dot(v, p) - dot(u, s)) / 2
            return z
        nul = [F(0)] * 3
        full, sl = point(F(1), s), point(F(1), nul)
        g = [herm(F(0), -s[k] / t, F(0), F(0)) for k in range(3)]
        one = [[F(int(i == j)) for j in range(3)] for i in range(3)]
        record(5, act(full, su2([F(1), F(0), F(0), F(0)]), g, one) == sl, "gauge move to the slice s = 0")
        q = core(sl)
        w1 = omega2(q, unpack(sl)[0])
        # exact slice formulas
        q12 = dot(u, u) + dot(v, v)
        dd = [2 * (t * t * x0[k] + N * t * p[k]) for k in range(3)]
        record(5, w1 == (N * t * t) ** 2 + dot(dd, dd) + 4 * N * N * (N - t * t) ** 2 * t * t * q12, "omega formula")
        # length of the segment against omega:  t^2 = det/N, |tp| <= |d|/2N + t^2|x0|/N, |t q1| = .../(2N(N-t^2))
        len2 = t ** 4 + t * t * (dot(p, p) + q12)
        bound = w1 * (F(1) / N ** 2 + 2 * (F(1) / (4 * N * N) + dot(x0, x0) / N ** 4) + F(1) / (4 * N * N * (N - t * t) ** 2))
        record(5, len2 <= bound, "segment longer than C omega")
        for th in (F(1, 3), F(1, 50)):
            z = point(th, nul)
            z[28:32] = sl[28:32]
            q2 = core(z)
            # S/det - theta-dependence: T_theta = T + (1-theta) q q^+/2 must be >= 0
            S = q2["S"]
            dt = q2["det"]
            Tt = [S[0][0][0] / dt, S[1][1][0] / dt, S[0][1][0] / dt, S[0][1][1] / dt]
            want = [T[0] + (1 - th) * q12 / 2, T[1] + (1 - th) * dot(p, p) / 2,
                    T[2] + (1 - th) * dot(u, p) / 2, T[3] + (1 - th) * dot(v, p) / 2]
            record(5, Tt == want, "T along the segment")
            record(5, want[0] >= 0 and want[0] * want[1] >= want[2] ** 2 + want[3] ** 2, "segment leaves the domain")
            record(5, omega2(q2, unpack(z)[0]) <= w1 * F(16, 9), "omega^2 grows by more than (4/3)^2 along the segment")
    print("   200 exact random slices: gauge move, omega formula, realizable segment, length bound")


# =================================================================== CLAIM 6
def sample(rng, tmin):
    """float point of a compact set in X32+, with det rho down to about tmin^2"""
    n = rng.uniform(0.6, 1.4)
    t = 10 ** rng.uniform(np.log10(tmin), np.log10(0.7))
    Pm = np.zeros((2, 4), complex)
    Pm[0, 0], Pm[1, 1] = 1, t
    Pm *= np.sqrt(n / (1 + t * t))
    Q = rng.normal(size=(3, 2, 4)) + 1j * rng.normal(size=(3, 2, 4))
    Q *= np.sqrt(2 * rng.uniform(0.1, 1.0) / np.sum(abs(Q) ** 2))
    H = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    U = np.linalg.qr(H)[0]
    Pm, Q = U @ Pm, U @ Q
    r = Pm @ Pm.conj().T
    X = [Q[k] @ Pm.conj().T for k in range(3)]
    ta = sum(Q[k] @ Q[k].conj().T for k in range(3)) / 2
    out = [r[0, 0].real, r[1, 1].real, r[0, 1].real, r[0, 1].imag]
    for M in X:
        for i in range(2):
            for j in range(2):
                out += [M[i, j].real, M[i, j].imag]
    return [float(q) for q in out + [ta[0, 0].real, ta[1, 1].real, ta[0, 1].real, ta[0, 1].imag]]


def claim6():
    global HALF, QUART
    HALF, QUART = 0.5, 0.25
    rng = np.random.default_rng(11)

    def table(num, tmin):
        rows = []
        for _ in range(num):
            x = seed(sample(rng, tmin))
            q = core(x)
            S = tr(q["S"])[0]
            om = omega2(q, unpack(x)[0])
            J = np.array([q["det"].g, S.g, q["A"].g], float)
            rows.append((q["det"].v, S.v, q["A"].v, J, om.v, np.array(om.g, float)))
        return rows
    # target: u^{3/2} cos(v/u) + u sin 2A, with u = det rho, v = Tr S. It is C^1 and not C^2 at u = 0.

    def target(u, v, a):
        th = v / u
        return (u ** 1.5 * np.cos(th) + u * np.sin(2 * a),
                np.array([1.5 * u ** .5 * np.cos(th) + u ** .5 * th * np.sin(th) + np.sin(2 * a),
                          -u ** .5 * np.sin(th), 2 * u * np.cos(2 * a)]))
    # Explicit approximants: Chebyshev interpolation of (u^2+h^2)^{3/4} cos(v/(u^2+h^2)^{1/2}) in (u,v) and of sin 2A.
    # On the sampled compact set n <= 1.4 and tau <= 1, so 0 <= u, v <= 1/2 and -5 <= A <= 2.
    ch = np.polynomial.chebyshev
    test = table(4000, 1e-4)
    record(6, all(0 <= q[0] <= .5 and 0 <= q[1] <= .5 and -5 <= q[2] <= 2 for q in test), "ranges")

    def cheb2(f, m):
        nd = ch.chebpts1(m + 1)
        V = np.linalg.inv(ch.chebvander(nd, m))
        return V @ f((nd[:, None] + 1) / 4, (nd[None, :] + 1) / 4) @ V.T
    U, Vv, Aa = (np.array([q[i] for q in test]) for i in range(3))
    Js = np.array([q[3] for q in test])
    tv, tg = target(U, Vv, Aa)
    errs = []
    for h, m in ((.3, 6), (.1, 14), (.03, 40), (.01, 120), (.003, 400)):
        cf = cheb2(lambda u, v: (u * u + h * h) ** .75 * np.cos(v / np.sqrt(u * u + h * h)), m)
        sa = ch.chebinterpolate(lambda z: np.sin(2 * (3.5 * z - 1.5)), m)
        a1, b1, c1 = 4 * U - 1, 4 * Vv - 1, (Aa + 1.5) / 3.5
        pa, dpa = ch.chebval(c1, sa), ch.chebval(c1, ch.chebder(sa)) / 3.5
        val = ch.chebval2d(a1, b1, cf) + U * pa
        g = np.array([4 * ch.chebval2d(a1, b1, ch.chebder(cf, axis=0)) + pa,
                      4 * ch.chebval2d(a1, b1, ch.chebder(cf, axis=1)), U * dpa])
        err = abs(val - tv) + np.linalg.norm(np.einsum("ip,pij->pj", g - tg, Js), axis=1)
        errs.append((2 * m, float(np.max(err))))
    print("   degree of the explicit polynomial and largest C^1 error on 4000 points:", ", ".join(f"{d}: {e:.3f}" for d, e in errs))
    record(6, all(b[1] < a[1] for a, b in zip(errs, errs[1:])) and errs[-1][1] < .04, "error does not fall below 0.04")
    # cutoff: R = u^{3/2} cos(v/u) vanishes with its gradient on the boundary. sup |D(R chi)| must fall with delta.
    sup = []
    pts = table(3000, 1e-5)
    for dl in (1e-1, 1e-2, 1e-3, 1e-4):
        best = 0.0
        for u, v, a, J, om, dom in pts:
            z = om / dl ** 2
            if z >= 1:
                continue
            chi, dchi = (1.0, 0.0) if z < .25 else (lambda y: (1 - 3 * y * y + 2 * y ** 3, (-6 * y + 6 * y * y) / .75))((z - .25) / .75)
            th = v / u
            R = u ** 1.5 * np.cos(th)
            g = np.array([1.5 * u ** .5 * np.cos(th) + u ** .5 * th * np.sin(th), -u ** .5 * np.sin(th)])
            best = max(best, float(np.linalg.norm(chi * (g @ J[:2]) + R * dchi * dom / dl ** 2)))
        sup.append(best)
    print("   sup |D(R chi)| for cutoff 1e-1, 1e-2, 1e-3, 1e-4:", ", ".join(f"{q:.4f}" for q in sup))
    record(6, all(b < a for a, b in zip(sup, sup[1:])) and sup[-1] < .001, "cutoff error does not fall below 0.001")


TEXT = {
    1: "the listed features are G_tot-invariant (exact test at random rational points and group elements)",
    2: "the listed generators span all K_cpt-invariants of W up to degree 6 (ranks modulo a prime, all degrees by proof.md and Weyl's classical theorem)",
    3: "boundary values and gradients of the 257 generators and the 4 extra features have the form of Theorem B (exact, general case by proof.md)",
    4: "det, Tr S and G realize every boundary jet of Theorem B (exact test of the formulas)",
    5: "slice, segment and omega estimates of the cutoff lemma (exact test on random slices, general case by proof.md)",
    6: "numerical illustration of the density theorem only. The theorem itself (answer YES) is proved in proof.md",
}

if __name__ == "__main__":
    for k, fn in enumerate((claim1, claim2, claim3, claim4, claim5, claim6), 1):
        OK.setdefault(k, True)
        fn()
        print(f"CLAIM {k}: {'PASS' if OK[k] else 'FAIL'} - {TEXT[k]}", flush=True)
    sys.exit(0 if all(OK.values()) else 1)
