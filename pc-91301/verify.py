#!/usr/bin/env python3
"""Exact checker for: spin-9/2 states and anticoherence of order 3.

Run from this folder:  python3 -I verify.py        (standard library only)
All arithmetic is exact (integers, fractions, and numbers a + b*sqrt(42) with rational a, b).
Notation follows proof.md.  A polynomial in x_0..x_9 (form f) and y_0..y_9 (form g) is a dict
{packed exponents: integer}.  Three bits per variable, f first, g from bit 30 on.
"""
import json, os, sys, time
from fractions import Fraction as Fr
from math import comb, lcm, isqrt

HERE = os.path.dirname(os.path.abspath(__file__))
CERT = json.load(open(os.path.join(HERE, "certificate.json")))
T0 = time.time()
MASK = (1 << 30) - 1


# ---------------------------------------------------------------- numbers a + b*sqrt(42)
class Q42:
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = Fr(a), Fr(b)

    def __add__(self, o):
        o = o if isinstance(o, Q42) else Q42(o)
        return Q42(self.a + o.a, self.b + o.b)
    __radd__ = __add__

    def __neg__(self):
        return Q42(-self.a, -self.b)

    def __sub__(self, o):
        return self + (-(o if isinstance(o, Q42) else Q42(o)))

    def __mul__(self, o):
        o = o if isinstance(o, Q42) else Q42(o)
        return Q42(self.a * o.a + 42 * self.b * o.b, self.a * o.b + self.b * o.a)
    __rmul__ = __mul__

    def inv(self):
        d = self.a ** 2 - 42 * self.b ** 2
        return Q42(self.a / d, -self.b / d)

    def __eq__(self, o):
        o = o if isinstance(o, Q42) else Q42(o)
        return self.a == o.a and self.b == o.b

    def sign(self):
        """exact sign of a + b*sqrt(42)"""
        a, b = self.a, self.b
        if a >= 0 and b >= 0:
            return int(a > 0 or b > 0)
        if a <= 0 and b <= 0:
            return -1
        big = a * a - 42 * b * b          # never 0 for rational a, b not both 0
        return (1 if big > 0 else -1) * (1 if a > 0 else -1)


def sgn(x):
    return x.sign() if isinstance(x, Q42) else (x > 0) - (x < 0)


def positive_definite(M):
    """exact symmetric elimination: symmetric and all pivots > 0"""
    n = len(M)
    if any(not (M[i][j] == M[j][i]) for i in range(n) for j in range(i)):
        return False
    M = [list(r) for r in M]
    for c in range(n):
        if sgn(M[c][c]) <= 0:
            return False
        iv = M[c][c].inv() if isinstance(M[c][c], Q42) else 1 / Fr(M[c][c])
        for i in range(c + 1, n):
            f = M[i][c] * iv
            for j in range(c, n):
                M[i][j] = M[i][j] - f * M[c][j]
    return True


# ---------------------------------------------------------------- transvectants
def tv_coeff(m, k, r):
    """tv(F,G,r)_w = sum_p K[w][p] F[p] G[w+r-p]"""
    M, K = m - r, k - r
    out = []
    for w in range(M + K + 1):
        row = {}
        for p in range(max(0, w + r - k), min(m, w + r) + 1):
            c = sum((-1) ** s * comb(r, s) * comb(M, p - s) * comb(K, w - p + s)
                    for s in range(r + 1) if 0 <= p - s <= M and 0 <= w - p + s <= K)
            if c:
                row[p] = Fr(c, comb(M + K, w))
        out.append(row)
    return out


def tvn(F, G, r):
    """transvectant of two lists of numbers"""
    out = []
    for w, row in enumerate(tv_coeff(len(F) - 1, len(G) - 1, r)):
        s = 0
        for p, c in row.items():
            s = s + F[p] * G[w + r - p] * c
        out.append(s)
    return out


def addmul(acc, P, R, c):
    if len(P) > len(R):
        P, R = R, P
    get = acc.get
    for k1, v1 in P.items():
        v1 = v1 * c
        for k2, v2 in R.items():
            k = k1 + k2
            acc[k] = get(k, 0) + v1 * v2


class Form:
    """binary form with polynomial coefficients comp[i]/den"""

    def __init__(self, comp, den=1):
        self.comp, self.den = comp, den


def tv(F, G, r, only=None):
    K = tv_coeff(len(F.comp) - 1, len(G.comp) - 1, r)
    d = lcm(*[c.denominator for row in K for c in row.values()])
    comp = []
    for w, row in enumerate(K):
        acc = {}
        for p, c in row.items():
            addmul(acc, F.comp[p], G.comp[w + r - p], int(c * d))
        comp.append({k: v for k, v in acc.items() if v})
    return Form(comp, F.den * G.den * d)


def swap(P):
    """exchange f and g"""
    return {(k >> 30) | ((k & MASK) << 30): v for k, v in P.items()}


def swapform(F):
    return Form([swap(p) for p in F.comp], F.den)


def pmul(P, R):
    acc = {}
    addmul(acc, P, R, 1)
    return acc


class Total:
    """rational linear combination of integer polynomials, collected over a common denominator"""

    def __init__(self):
        self.parts = []

    def add(self, P, c):
        if c:
            self.parts.append((P, Fr(c)))

    def collect(self):
        d = lcm(*[c.denominator for _, c in self.parts])
        acc = {}
        for P, c in self.parts:
            m = c.numerator * (d // c.denominator)
            for k, v in P.items():
                acc[k] = acc.get(k, 0) + m * v
        return {k: v for k, v in acc.items() if v}, d


f = Form([{1 << (3 * i): 1} for i in range(10)])
g = Form([{1 << (30 + 3 * i): 1} for i in range(10)])
N = tv(f, g, 9)                                    # N = -|psi|^2 when g = f*
TL = {L: tv(f, g, 9 - L) for L in (1, 2, 3)}
QA = {a: tv(f, f, a) for a in (0, 2, 4, 6, 8)}     # orders 18, 14, 10, 6, 2
QB = {a: swapform(F) for a, F in QA.items()}
QORD = {a: 18 - 2 * a for a in QA}
CUB = [tv(QA[a], f, c) for a, c in CERT["cubics"]]
CUBG = [swapform(F) for F in CUB]
N2 = pmul(N.comp[0], N.comp[0])
N4 = pmul(N2, N2)
N4den = N.den ** 4


def tnorm(L):
    """t_L = (-1)^L tv(T_L,T_L,2L), equal to sum binom(2L,s)|T_{L,s}|^2 when g = f*"""
    F = tv(TL[L], TL[L], 2 * L)
    return {k: (-1) ** L * v for k, v in F.comp[0].items()}, F.den


def ideal_part(terms, tot):
    """subtract sum u * ( tv(T_L, tv(A_i(f), A_j(g), c), 2L) + the same with f and g exchanged )"""
    for L in (1, 2, 3):
        use = [t for t in terms if t[0] == L]
        if not use:
            continue
        acc = [Total() for _ in range(2 * L + 1)]
        for _, i, j, u in use:
            oi, oj = len(CUB[i].comp) - 1, len(CUB[j].comp) - 1
            F = tv(CUB[i], CUBG[j], (oi + oj - 2 * L) // 2)
            assert len(F.comp) == 2 * L + 1
            for q in range(2 * L + 1):
                acc[q].add(F.comp[q], Fr(u) / F.den)
        res, dens = zip(*[a.collect() for a in acc])
        d = lcm(*dens)
        R = Form([{k: v * (d // e) for k, v in P.items()} for P, e in zip(res, dens)], d)
        W = tv(TL[L], R, 2 * L)
        tot.add(W.comp[0], Fr(-1, W.den))
        tot.add(swap(W.comp[0]), Fr(-1, W.den))


def block_forms(J, sign, pairs):
    """H_ab = tv(Q_a(f),Q_b(g),r) + sigma (-1)^r tv(Q_b(f),Q_a(g),r), order J, sigma = +1 (S) or -1 (D)"""
    assert J % 2 == 0 and sign in "SD"
    out = []
    for a, b in pairs:
        r = (QORD[a] + QORD[b] - J) // 2
        e = (-1) ** r * (1 if sign == "S" else -1)
        X, Y = tv(QA[a], QB[b], r), tv(QA[b], QB[a], r)
        d = lcm(X.den, Y.den)
        comp = []
        for p, q in zip(X.comp, Y.comp):
            acc = {k: v * (d // X.den) for k, v in p.items()}
            for k, v in q.items():
                acc[k] = acc.get(k, 0) + e * v * (d // Y.den)
            comp.append({k: v for k, v in acc.items() if v})
        assert len(comp) == J + 1
        out.append(Form(comp, d))
    return out


def gram_part(J, sign, H, X, tots, parts):
    """subtract sum_ij X_ij sigma tv(H_i,H_j,J).  parts(x) gives the rational parts of the entry x, one per total"""
    sig = 1 if sign == "S" else -1
    n = len(H)
    d = lcm(*[F.den for F in H])
    comps = [[{k: v * (d // F.den) for k, v in p.items()} for p in F.comp] for F in H]
    for z, tot in enumerate(tots):
        W = [[parts(X[i][j])[z] for j in range(n)] for i in range(n)]
        dw = lcm(*[x.denominator for r in W for x in r])
        acc = {}
        for i in range(n):
            for s in range(J // 2 + 1):            # terms s and J-s agree because X is symmetric and J is even
                Y = {}
                for j in range(n):
                    c = int(W[i][j] * dw)
                    if c:
                        for k, v in comps[j][J - s].items():
                            Y[k] = Y.get(k, 0) + c * v
                addmul(acc, comps[i][s], Y, (-1) ** s * comb(J, s) * (1 if 2 * s == J else 2))
        tot.add(acc, Fr(-sig, dw * d * d))


# ---------------------------------------------------------------- states
def star(F):
    return [F[len(F) - 1 - k] * (-1) ** k for k in range(len(F))]     # real coefficients only


def rho3(x):
    """R_ab = sum_l binom(6,l) x_{a+l} x_{b+l} for real x"""
    return [[sum((x[a + l] * x[b + l] * comb(6, l) for l in range(7)), 0) for b in range(4)] for a in range(4)]


def purity(R, norm):
    s = 0
    for a in range(4):
        for b in range(4):
            s = s + R[a][b] * R[a][b] * (comb(3, a) * comb(3, b))
    iv = norm.inv() if isinstance(norm, Q42) else 1 / Fr(norm)
    return s * iv * iv


def rank(rows):
    rows = [[Fr(v) for v in r] for r in rows]
    r = 0
    for c in range(len(rows[0])):
        q = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if q is None:
            continue
        rows[r], rows[q] = rows[q], rows[r]
        for i in range(r + 1, len(rows)):
            if rows[i][c]:
                m = rows[i][c] / rows[r][c]
                rows[i] = [u - m * v for u, v in zip(rows[i], rows[r])]
        r += 1
        if r == len(rows):
            break
    return r


def linear_vector(P, den):
    """a linear form in conj(x_i) x_j as a vector of length 100 (index 10*i+j), using g_q = (-1)^q conj(x_{9-q})"""
    v = [Fr(0)] * 100
    for k, c in P.items():
        j = next(i for i in range(10) if (k >> (3 * i)) & 7)
        q = next(i for i in range(10) if (k >> (30 + 3 * i)) & 7)
        v[10 * (9 - q) + j] += Fr(c * (-1) ** q, den)
    return v


# ---------------------------------------------------------------- claims
def claim1():
    """order 3  <=>  T_1=T_2=T_3=0  <=>  the 4x4 system, and the purity formula"""
    Tv = {L: [linear_vector(p, TL[L].den) for p in TL[L].comp] for L in TL}
    Nv = linear_vector(N.comp[0], N.den)
    ok = Nv == [Fr(-comb(9, i)) if i == j else Fr(0) for i in range(10) for j in range(10)]
    # (a) moments.  In the coordinates x the operators J+, J-, Jz are rational, the metric is binom(9,k)
    def moments(p, q, z):
        A = [[Fr(0)] * 10 for _ in range(10)]
        for k in range(10):
            A[k][k] += z * (Fr(9, 2) - k)
            if k > 0:
                A[k - 1][k] += q * Fr(10 - k) / 2           # n_- J+ / 2
            if k < 9:
                A[k + 1][k] += p * Fr(k + 1) / 2            # n_+ J- / 2
        P, res = A, []
        for _ in range(3):
            res.append([comb(9, i) * P[i][j] for i in range(10) for j in range(10)])
            P = [[sum(P[i][l] * A[l][j] for l in range(10) if A[l][j]) for j in range(10)] for i in range(10)]
        return res
    pts = []
    for a in range(-4, 5):
        for b in (1, 2, 3, -5):
            z = Fr(a, 3)
            pts.append((Fr(b), (1 - z * z) / b, z))         # n_+ n_- + z^2 = 1
    mono = [[p ** a * q ** b * z ** c for a in range(4) for b in range(4 - a) for c in range(4 - a - b)] for p, q, z in pts]
    ok &= rank(mono) == 16                                  # the points determine degree <= 3 on the quadric
    F = [moments(*n) for n in pts]
    for t in (1, 2, 3):
        diff = [[u - v for u, v in zip(F[i][k], F[0][k])] for k in range(t) for i in range(1, len(pts))]
        T = [v for L in range(1, t + 1) for v in Tv[L]]
        d = t * (t + 2)
        ok &= rank(T) == d and rank(diff) == d and rank(T + diff) == d
    # (b) the finite system: R_ab - delta_ab |psi|^2/(4 binom(3,a))
    S = []
    for a in range(4):
        for b in range(4):
            v = [Fr(0)] * 100
            for l in range(7):
                v[10 * (b + l) + a + l] += comb(6, l)
            if a == b:
                v = [u + w / (4 * comb(3, a)) for u, w in zip(v, Nv)]
            S.append(v)
    T = [v for L in (1, 2, 3) for v in Tv[L]]
    ok &= rank(S) == 15 and rank(S + T) == 15
    # (c) purity: sum binom(3,a)binom(3,b) R_ab R_ba = N^2/4 + (9/10) t_1 + (3/2) t_2 + t_3
    tot = Total()
    for a in range(4):
        for b in range(4):
            def R(a, b):
                return {(1 << (3 * (a + l))) + (1 << (30 + 3 * (9 - b - l))): -comb(6, l) * (-1) ** (b + l) for l in range(7)}
            tot.add(pmul(R(a, b), R(b, a)), comb(3, a) * comb(3, b))
    tot.add(N2, Fr(-1, 4 * N.den ** 2))
    for L, c in PUR.items():
        P, d = tnorm(L)
        tot.add(P, -c / d)
    ok &= not tot.collect()[0]
    return ok


PUR = {1: Fr(9, 10), 2: Fr(3, 2), 3: Fr(1)}


def identityA(terms, form):
    s = QA[0]
    h1, h2 = tv(s, QA[2], 11), tv(s, QA[4], 9)
    k1, k2 = swapform(h1), swapform(h2)
    tot = Total()
    tot.add(N4, Fr(1, N4den))
    for (x, y), c in (((h1, k1), form[0]), ((h1, k2), form[1]), ((h2, k1), form[1]), ((h2, k2), form[2])):
        W = tv(x, y, 10)
        tot.add(W.comp[0], -c / W.den)
    ideal_part(terms, tot)
    return tot


def claim2():
    """|psi|^8 = negative definite form in (h1,h2), modulo T_1,T_2,T_3"""
    A = CERT["A"]
    p, q, l = [Fr(v) for v in A["quadratic_form"]]
    neg = positive_definite([[-p, -q], [-q, -l]])
    tot = identityA(A["terms"], (p, q, l))
    ok = not tot.collect()[0]
    # negative control: a changed multiplier must break the identity
    bad = [list(t) for t in A["terms"]]
    bad[0][3] = str(Fr(bad[0][3]) + 1)
    ctrl = bool(identityA(bad, (p, q, l)).collect()[0])
    print(f"  quadratic form negative definite: {neg}, identity exact: {ok}, changed multiplier rejected: {ctrl}")
    return neg and ok and ctrl


LAM2 = Q42(Fr(71, 3969), Fr(-10, 3969))
A3MAX2 = Q42(Fr(11623, 11907), Fr(40, 11907))


def claim3():
    """order 2 implies t_3 >= LAM2 N^2, equality for Psi_-"""
    B = CERT["B"]
    lam = Q42(*B["lambda_"])
    ok = lam == LAM2
    ta, tb = Total(), Total()
    t3, d3 = tnorm(3)
    ta.add(pmul(t3, N2), Fr(1, d3 * N.den ** 2))
    ta.add(N4, -lam.a / N4den)
    tb.add(N4, -lam.b / N4den)
    pd = True
    for b in B["blocks"]:
        V = [[Q42(*x) for x in v] for v in b["V"]]
        n, m = len(V), len(b["pairs"])
        Z = [[None] * n for _ in range(n)]
        for i, j, x, y in b["Z"]:
            Z[i][j] = Z[j][i] = Q42(x, y)
        pd &= positive_definite(Z)
        ZV = [[sum((Z[i][k] * V[k][j] for k in range(n)), Q42(0)) for j in range(m)] for i in range(n)]
        X = [[sum((V[k][i] * ZV[k][j] for k in range(n)), Q42(0)) for j in range(m)] for i in range(m)]
        gram_part(b["J"], b["sign"], block_forms(b["J"], b["sign"], b["pairs"]), X, (ta, tb), lambda x: (x.a, x.b))
    assert all(t[0] in (1, 2) for t in B["terms"])
    ideal_part([t[:4] for t in B["terms"]], ta)
    ideal_part([t[:3] + [t[4]] for t in B["terms"]], tb)
    ra, rb = ta.collect()[0], tb.collect()[0]
    ident = not ra and not rb
    # the extremal state Psi_-: x_0 = x_9 = 1, x_3 = x_6 = -1/sqrt(42)  (norm^2 = 6)
    x = [Q42(0)] * 10
    x[0] = x[9] = Q42(1)
    x[3] = x[6] = Q42(0, Fr(-1, 42))
    y = star(x)
    zero = all(v == 0 for L in (1, 2) for v in tvn(x, y, 9 - L))
    notthree = any(not (v == 0) for v in tvn(x, y, 6))
    pur = purity(rho3(x), Q42(6))
    A3 = (Q42(1) - pur) * Fr(4, 3)
    att = A3 == A3MAX2 and (Q42(1) - lam * Fr(4, 3)) == A3MAX2
    print(f"  multipliers positive definite: {pd}, identity exact: {ident}, Psi_- has order 2: {zero}, "
          f"order 3 rejected: {notthree}, value attained: {att}")
    return ok and pd and ident and zero and notthree and att


LAM3 = Fr(251436, 10 ** 6)


def claim4():
    """Tr rho_3^2 >= 0.251436 for every normalised state, and a state with A_3 > 0.99808495"""
    C = CERT["C"]
    E = 1 << C["den_log2"]
    tot = Total()
    tot.add(N4, (Fr(1, 4) - LAM3) / N4den)
    for L, c in PUR.items():
        P, d = tnorm(L)
        tot.add(pmul(P, N2), c / (d * N.den ** 2))
    pd = True
    for b in C["blocks"]:
        n = len(b["pairs"])
        it = iter(b["X"])
        X = [[None] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                X[i][j] = X[j][i] = Fr(int(next(it)), E)
        pd &= positive_definite(X)
        gram_part(b["J"], b["sign"], block_forms(b["J"], b["sign"], b["pairs"]), X, (tot,), lambda x: (x,))
    # what is left is slack*N^4 + tiny.  Choose slack = rational, bound the tiny rest by the sum of |coefficients|
    rest, d = tot.collect()
    key = max(N4, key=lambda k: abs(N4[k]))
    slack = Fr(rest.get(key, 0), d) / Fr(N4[key], N4den)
    slack = Fr(int(slack * 10 ** 60), 10 ** 60)
    tot2 = Total()
    tot2.add(rest, Fr(1, d))
    tot2.add(N4, -slack / N4den)
    tiny, d2 = tot2.collect()
    err = Fr(sum(abs(v) for v in tiny.values()), d2)
    good = pd and slack > err and err < Fr(1, 10 ** 29)
    # negative control: 0.2515 is above the true minimum, the same data must not prove it
    good &= slack - (Fr(2515, 10 ** 4) - LAM3) < 0
    # a rational state in the same family: x_0 = x_9 = 1, x_3 = x_6 = -c
    c = Fr(149536, 10 ** 6)
    x = [Fr(0)] * 10
    x[0] = x[9] = Fr(1)
    x[3] = x[6] = -c
    pur = purity(rho3(x), 2 + 168 * c * c)
    A3 = Fr(4, 3) * (1 - pur)
    low = A3 > Fr(99808495, 10 ** 8)
    up = Fr(4, 3) * (1 - LAM3) < Fr(99808534, 10 ** 8)
    print(f"  multipliers positive definite: {pd}, slack {float(slack):.3e} > remainder bound {float(err):.3e}: {slack > err}, "
          f"upper value < 0.99808534: {up}, attained > 0.99808495: {low} ({float(A3):.12f})")
    return good and low and up


def claim5():
    """the published states: Eq. (65) of arXiv:1909.08355 and Psi_+"""
    # Eq. (65): weights 13/64 at m=-9/2, 15/32 at m=-1/2, 21/64 at m=7/2.  Levels differ by 4, so R is diagonal
    w = {9: Fr(13, 64), 5: Fr(15, 32), 1: Fr(21, 64)}
    X2 = {k: v / comb(9, k) for k, v in w.items()}
    diag = [sum(comb(6, l) * X2.get(a + l, 0) for l in range(7)) for a in range(4)]
    A3 = Fr(4, 3) * (1 - sum((comb(3, a) * diag[a]) ** 2 for a in range(4)))
    # T_1, T_2 are linear in conj(x_i) x_j with |i-j| <= 2, and here such products vanish unless i = j
    order2 = True
    for L in (1, 2):
        for P in TL[L].comp:
            v = linear_vector(P, TL[L].den)
            order2 &= all(abs(n // 10 - n % 10) <= 2 for n in range(100) if v[n])
            order2 &= sum(v[11 * i] * X2.get(i, 0) for i in range(10)) == 0
    order2 &= sum(w.values()) == 1
    less = (A3MAX2 - Q42(A3)).sign() > 0
    x = [Q42(0)] * 10
    x[0] = x[9] = Q42(1)
    x[3] = x[6] = Q42(0, Fr(1, 42))
    y = star(x)
    plus2 = all(v == 0 for L in (1, 2) for v in tvn(x, y, 9 - L))
    Aplus = (Q42(1) - purity(rho3(x), Q42(6))) * Fr(4, 3)
    print(f"  Eq. (65) state: order 2 {order2}, A_3 = {A3}, below the maximum: {less}. Psi_+: order 2 {plus2}, "
          f"below: {(A3MAX2 - Aplus).sign() > 0}")
    return order2 and A3 == Fr(2347, 2352) and less and plus2 and (A3MAX2 - Aplus).sign() > 0


def controls():
    # spin 3 octahedron state u^5 v - u v^5: order 3 exists there, and the same transvectant test finds it
    x = [Fr(0)] * 7
    x[1], x[5] = Fr(1), Fr(-1)
    y = star(x)
    a = all(v == 0 for L in (1, 2, 3) for v in tvn(x, y, 6 - L)) and tvn(x, y, 6)[0] != 0
    b = any(v != 0 for v in tvn(x, y, 2))                   # and it does not have order 4
    c = not positive_definite([[Fr(1), Fr(2)], [Fr(2), Fr(1)]])
    d = not positive_definite([[Q42(-6, 1), Q42(0)], [Q42(0), Q42(6, -1)]])   # 6 - sqrt(42) < 0
    print(f"CONTROLS: spin-3 order-3 state recognised {a}, its order 4 rejected {b}, indefinite matrices rejected {c and d}")
    return a and b and c and d


if __name__ == "__main__":
    TEXT = {
        1: "order 3 is equivalent to T_1=T_2=T_3=0 and to the 4x4 system, purity formula exact",
        2: "exact identity: |psi|^8 is a negative definite form modulo T_1,T_2,T_3 (no order-3 state)",
        3: "order-2 states satisfy A_3 <= (11623+40 sqrt(42))/11907 < 1, attained by Psi_-",
        4: "every state satisfies A_3 < 0.99808534, and some state has A_3 > 0.99808495",
        5: "the state of Eq. (65) in arXiv:1909.08355 has A_3 = 2347/2352, below the maximum of claim 3",
    }
    res = [controls()]
    for i, fn in enumerate((claim1, claim2, claim3, claim4, claim5), 1):
        ok = bool(fn())
        res.append(ok)
        print(f"CLAIM {i}: {'PASS' if ok else 'FAIL'}  {TEXT[i]}", flush=True)
        print(f"  [{time.time() - T0:.0f} s]", file=sys.stderr, flush=True)
    print("ALL PASS" if all(res) else "FAILED")
    sys.exit(0 if all(res) else 1)
