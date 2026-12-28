#!/usr/bin/env python3
"""Checker for the four-copy endpoint result. Run inside this folder: python3 -I verify.py
(about 4 minutes on one core, or python3 -I verify.py --jobs 8 for the same test with 8 processes).
Needs numpy. Reads cert.npz and lower_bound.json. Exits 0 only if every claim and every control passes.
Notation and all lemmas are in proof.md. All parts use integers or fractions, except the two
singular value bounds of claim 1. These use double precision with the error bounds of proof.md, section 9."""
import sys, json, time, itertools, os, multiprocessing
from fractions import Fraction as Fr
from math import comb, gcd, isqrt, factorial
from functools import reduce
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
U = 2.0 ** -53
def gam(n): return 1.01 * n * U            # upper bound of n u/(1-n u) for n < 10^12

# ------------------------------------------------------------------ 1. dimension of the function space
def partitions(n, m=None):
    m = n if m is None else m
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for r in partitions(n - k, k): yield (k,) + r
def conj(l): return tuple(sum(1 for x in l if x > i) for i in range(l[0])) if l else ()
def zee(r):
    z = 1
    for k in set(r): z *= k ** r.count(k) * factorial(r.count(k))
    return z
HP = {n: {r: Fr(1, zee(r)) for r in partitions(n)} for n in range(6)}      # h_n in power sums
def pmul(a, b):
    o = {}
    for x, u in a.items():
        for y, v in b.items():
            k = tuple(sorted(x + y, reverse=True)); o[k] = o.get(k, 0) + u * v
    return {k: v for k, v in o.items() if v}
def pdet(M):
    if not M: return {(): Fr(1)}
    o = {}
    for j, e in enumerate(M[0]):
        if e:
            for k, v in pmul(e, pdet([r[:j] + r[j + 1:] for r in M[1:]])).items(): o[k] = o.get(k, 0) + (-1) ** j * v
    return {k: v for k, v in o.items() if v}
def skew(l, m):                                                         # s_{l/m} in power sums (Jacobi-Trudi)
    n = len(l); m = tuple(m) + (0,) * (n - len(m))
    if len(m) > n or any(m[i] > l[i] for i in range(n)): return {}
    return pdet([[HP[l[i] - m[j] - i + j] if l[i] - m[j] - i + j >= 0 else {} for j in range(n)] for i in range(n)])
def mixed(l):                                                           # character of [l;l] as sum of p_mu(g) p_nu(g^-1)
    o = {}
    for d in range(sum(l) + 1):
        for nu in partitions(d):
            a, b = skew(l, nu), skew(l, conj(nu))
            for x, u in a.items():
                for y, v in b.items(): o[(x, y)] = o.get((x, y), 0) + (-1) ** d * u * v
    return o
def su2(ms):                                                            # integral over SU(2) of prod_m tr(u^m)
    a = {0: 1}
    for m in ms:
        b = {}
        for e, c in a.items(): b[e + m] = b.get(e + m, 0) + c; b[e - m] = b.get(e - m, 0) + c
        a = b
    return a.get(0, 0) - a.get(2, 0)
S4 = [((1, 1, 1, 1), 1), ((2, 1, 1), 6), ((2, 2), 3), ((3, 1), 8), ((4,), 6)]
def mean_G(x, y):                                                       # Haar mean over SU(2)^4 x| S_4 of p_x(g) p_y(g^-1)
    s = Fr(0)
    for ct, size in S4:
        q = 1
        for L in ct: q *= su2([k // gcd(k, L) for k in x + y for _ in range(gcd(k, L))])
        s += Fr(size * q, 24)
    return s
def dim_bound(rank=3, deg=5):
    memo = {}; tot = Fr(0)
    for k in range(deg + 1):
        for l in partitions(k):
            if len(l) > rank: continue
            for (x, y), c in mixed(l).items():
                if (x, y) not in memo: memo[(x, y)] = mean_G(x, y)
                tot += c * memo[(x, y)]
    return tot
def bialternant_test(prime=2 ** 61 - 1):
    """the character formula against Weyl's determinant formula for U(16) at one pseudo-random point, modulo a prime"""
    n = 16; x = [pow(3, 1000 + 77 * i * i + i, prime) for i in range(n)]
    def det(M):
        M = [r[:] for r in M]; d = 1
        for i in range(n):
            p = next((r for r in range(i, n) if M[r][i]), None)
            if p is None: return 0
            if p != i: M[i], M[p] = M[p], M[i]; d = -d
            d = d * M[i][i] % prime; iv = pow(M[i][i], -1, prime)
            for r in range(i + 1, n):
                f = M[r][i] * iv % prime
                if f: M[r] = [(a - f * b) % prime for a, b in zip(M[r], M[i])]
        return d % prime
    P = {k: sum(pow(t, k, prime) for t in x) % prime for k in range(1, 6)}; Q = {k: sum(pow(t, -k, prime) for t in x) % prime for k in range(1, 6)}
    den = det([[pow(t, n - 1 - j, prime) for j in range(n)] for t in x])
    for k in range(6):
        for l in partitions(k):
            if len(l) > 3: continue
            w = list(l) + [0] * (n - 2 * len(l)) + [-a for a in reversed(l)]
            lhs = det([[pow(t, w[j] + n - 1 - j, prime) for j in range(n)] for t in x]) * pow(den, -1, prime) % prime
            rhs = 0
            for (a, b), c in mixed(l).items():
                t = c.numerator * pow(c.denominator, -1, prime)
                for m in a: t = t * P[m] % prime
                for m in b: t = t * Q[m] % prime
                rhs = (rhs + t) % prime
            if lhs != rhs: return False
    return True

# ------------------------------------------------------------------ 2. exact evaluation of the Gram matrices
def lower(v, n):
    r = np.zeros_like(v)
    for q in range(n):
        b = 1 << (n - 1 - q)
        for i in range(2 ** n):
            if not i & b: r[i | b] += v[i]
    return r
def highest_weight(n):
    cur = {1: [np.array([1, 0], dtype=object)]}
    for m in range(1, n):
        new = {}
        for j in sorted(cur):
            for u in cur[j]:
                up = np.zeros(2 ** (m + 1), dtype=object); up[0::2] = u; new.setdefault(j + 1, []).append(up)
                if j >= 1:
                    dn = np.zeros(2 ** (m + 1), dtype=object); dn[1::2] = j * u; dn[0::2] = -lower(u, m)
                    g = reduce(gcd, [int(x) for x in dn]); new.setdefault(j - 1, []).append(np.array([x // g for x in dn], dtype=object))
        cur = new
    return cur
HW = highest_weight(5); SP = (1, 3, 5); MU = {j: len(HW[j]) for j in SP}   # SP holds 2*spin
OFF = {}; _rows = []
for j in SP:
    OFF[j] = len(_rows)
    for u in HW[j]:
        w = u
        for k in range(j + 1):
            _rows.append([int(x) for x in w])                              # w_{s,k} = F^k u_s / k!
            if k < j:
                w = lower(w, 5); assert all(x % (k + 1) == 0 for x in w); w = np.array([x // (k + 1) for x in w], dtype=object)
TT = np.array(_rows, dtype=np.int64); TF = TT.astype(float)
LC = {1: 1, 3: 3, 5: 10}
WT = {j: np.array([LC[j] // comb(j, k) for k in range(j + 1)], float) for j in SP}
assert all(LC[j] % comb(j, k) == 0 for j in SP for k in range(j + 1))
J4 = reduce(np.kron, [np.array([[0, 1], [-1, 0]])] * 4)
TYPES = list(itertools.combinations_with_replacement(SP, 4)); PERM = list(itertools.permutations(range(4)))
SIZE = [int(np.prod([MU[j] for j in t])) for t in TYPES]
_AX = [i for q in range(4) for i in (q, 4 + q, 8 + q, 12 + q, 16 + q)]
SYMIX = {}
for _t in TYPES:
    m = [MU[j] for j in _t]; L = []
    for pi in PERM:
        tp = tuple(_t[p] for p in pi); L.append((tp, np.arange(int(np.prod(m))).reshape([MU[j] for j in tp]).transpose(np.argsort(pi)).ravel()))
    SYMIX[_t] = L
def gram(V, P, imag=True):
    """V (16x3), P (16x16) Gaussian integers (complex arrays), scaled by 2^v and 2^p. Returns for each sorted type the
    matrices (Re, Im) summed over the 24 qubit permutations (Im is left zero if imag is False). All numbers are integers below 2^53, so every operation is exact."""
    R = P @ J4.T; rr = np.multiply.outer(R, R).reshape(-1); Hs = []
    for a in range(3):
        h = np.multiply.outer(V[:, a], rr).reshape((2,) * 20).transpose(_AX).reshape(32, -1)
        for x in (h.real, h.imag):
            for q in range(4): x = (TF @ x.reshape(32, -1)).T
            Hs.append(x.reshape(32, 32, 32, 32))
    out = {}; top = 0.
    for t in itertools.product(SP, repeat=4):
        sl = tuple(slice(OFF[j], OFF[j] + MU[j] * (j + 1)) for j in t); w = np.tile(reduce(np.multiply.outer, [WT[j] for j in t]).ravel(), 3)
        S = int(np.prod([MU[j] for j in t])); sh = [y for j in t for y in (MU[j], j + 1)]
        X = [H[sl].reshape(sh).transpose(0, 2, 4, 6, 1, 3, 5, 7).reshape(S, -1) for H in Hs]
        re, im = np.hstack(X[0::2]), np.hstack(X[1::2]); A, C = re * w, im * w; k = C @ re.T if imag else None
        out[t] = (A @ re.T + C @ im.T, k - k.T if imag else None); top = max(top, out[t][0].diagonal().max())
    assert top * 48 < 2. ** 53
    res = []
    for t, S in zip(TYPES, SIZE):
        re = np.zeros((S, S)); im = np.zeros((S, S))
        for tp, ix in SYMIX[t]: g = np.ix_(ix, ix); re += out[tp][0][g]; im += out[tp][1][g] if imag else 0
        res.append((re, im))
    return res
assert 2. ** 11 * float(np.abs(TT).sum(1).max()) ** 4 < 2. ** 50            # partial sums inside the qubit transforms
SIG = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
WORDS = np.array([reduce(np.kron, w) for w in itertools.product(SIG, repeat=4)])
WGT = np.array([sum(a > 0 for a in w) for w in itertools.product(range(4), repeat=4)])
def invariants(P):
    """P scaled Gaussian integers. A_j = sum |Tr P W|^2, K_jk = Tr P D_j D_k with D_j = sum_{wt j} Tr(PW) W. Exact integers."""
    r = np.rint((WORDS.conj().reshape(256, 256) @ P.reshape(-1)).real); Wf = WORDS.reshape(256, 256)
    D = np.array([((r * (WGT == j)) @ Wf).reshape(16, 16) for j in range(5)]); PD = P @ D
    K = np.einsum('jab,kba->jk', PD, D).real
    assert np.abs(K).max() < 2. ** 45 and np.all(K == np.rint(K))
    return [int(np.sum(r[WGT == j] ** 2)) for j in range(5)], [[int(x) for x in y] for y in K]
def h_value(A, K, p, c, lam):
    """h(P) = c.A + 16 lam (Tr P C^2 - (Tr P C)^2/3), C = (1/16) sum_j c_j D_j, exact fraction"""
    s = 2 ** p; cA = sum(x * a for x, a in zip(c, A)) / Fr(s ** 2)
    q = sum(c[j] * c[k] * K[j][k] for j in range(5) for k in range(5)) / Fr(256 * s ** 3)
    return cA + 16 * lam * (q - (cA / 16) ** 2 / 3)

# ------------------------------------------------------------------ 3. exact integer linear algebra by limbs
def limbs(A, bits):
    """signed limbs of an object array of Python integers: A = sum_k L_k 2^(bits k), |L_k| <= 2^(bits-1)"""
    out = []; A = A.copy(); h = 1 << (bits - 1)
    while True:
        lo = ((A + h) & ((1 << bits) - 1)) - h; out.append(lo.astype(np.int64)); A = (A - lo) >> bits
        if not np.any(A): return out
def emul(A, B):
    """exact product of object integer matrices, by double precision products of 20 bit limbs"""
    b = 20; assert 2 * (b - 1) + np.log2(A.shape[1]) < 52
    o = 0
    LB = [x.astype(float) for x in limbs(B, b)]
    for i, x in enumerate(limbs(A, b)):
        for k, y in enumerate(LB): o = o + (np.rint(x.astype(float) @ y).astype(np.int64).astype(object) << (b * (i + k)))
    return o
def positive_definite_exact(A):
    """A symmetric object matrix of Python integers. Fraction-free (Bareiss) elimination: the pivots are the leading principal
    minors, and all of them are positive if and only if A is positive definite. No rounding."""
    A = A.copy(); prev = 1
    for k in range(len(A)):
        p = A[k, k]
        if p <= 0: return False
        if k + 1 < len(A): A[k + 1:, k + 1:] = (A[k + 1:, k + 1:] * p - np.multiply.outer(A[k + 1:, k], A[k, k + 1:])) // prev
        prev = p
    return True
def cholesky_runs(B):
    """textbook Cholesky by elementwise operations (one product, one subtraction, one division or square root at a time)"""
    B = B.copy(); n = len(B)
    for k in range(n):
        if not B[k, k] > 0: return False
        d = np.sqrt(B[k, k]); x = B[k, k + 1:] / d; B[k + 1:, k + 1:] -= np.multiply.outer(x, x)
    return True
def cholesky_floor(A, s):
    """certified lower bound of lambda_min(A), or None. proof.md, Lemma 9. 1e-290 covers underflow"""
    n = len(A); B = A.copy(); B[np.diag_indices(n)] -= s
    if not cholesky_runs(B): return None
    tr = float(np.abs(np.diag(B)).sum()) * 1.001
    return s - 1.01 * gam(n + 1) * tr - 2 * U * (float(np.abs(np.diag(A)).max()) + s) - 1e-290

# ------------------------------------------------------------------ 4. certificate
class Cert:
    def __init__(self, path):
        z = np.load(path, allow_pickle=False)
        self.c = [Fr(int(x), 10 ** 4) for x in z['c']]; self.lam = Fr(int(z['lam']), 10 ** 4); self.gamma = Fr(int(z['gamma']), 10 ** 10)
        self.V = z['Vr'].astype(float) + 1j * z['Vi'].astype(float); self.v = [int(x) for x in z['v']]
        self.odd = [int(x) for x in z['odd']]; self.type = [int(x) for x in z['type']]; self.be = [int(x) for x in z['bexp']]; self.qe = int(z['qexp'])
        self.B = []; self.Q = []; o = q = 0
        for t, n in zip(self.type, [int(x) for x in z['n']]):
            S = SIZE[t]; self.B.append(z['B'][o:o + S * n].reshape(S, n).astype(np.int64)); o += S * n
            M = np.zeros((n, n), dtype=np.int64); iu = np.triu_indices(n); k = len(iu[0]); M[iu] = z['Q'][q:q + k]; q += k; self.Q.append(M + np.triu(M, 1).T)
        assert o == len(z['B']) and q == len(z['Q'])
        assert all(np.abs(b).max() < 2 ** 53 for b in self.B + self.Q)      # so the conversions in Bf and Qf are exact
    def Bf(self): return [b.astype(float) * 2. ** -e for b, e in zip(self.B, self.be)]     # exact dyadic
    def Qf(self): return [q.astype(float) * 2. ** -self.qe for q in self.Q]                # exact dyadic
    def Z(self):
        """exact integer matrices Z_t with sum_b <Q_b, B_b^T N_t B_b> = sum_t <Z_t, N_t> 2^-E"""
        E = self.qe + 2 * max(self.be); out = [np.zeros((s, s), dtype=object) for s in SIZE]
        for t, b, e, q in zip(self.type, self.B, self.be, self.Q):
            bo = b.astype(object); out[t] = out[t] + (emul(emul(bo, q.astype(object)), bo.T) << (2 * (max(self.be) - e)))
        return out, E
def projector(V, v):
    """exact check that V/2^v has orthonormal columns. returns P (scaled 2^p, smallest p)"""
    G = V.conj().T @ V
    if not np.array_equal(G, np.eye(3) * 4 ** v): return None
    P = V @ V.conj().T; p = 2 * v
    while p > 0 and np.all(P.real % 2 == 0) and np.all(P.imag % 2 == 0): P = P / 2; p -= 1
    return P, p
def norm_t(t): return 24 * int(np.prod([LC[j] for j in TYPES[t]]))          # N_t = (integer matrix)/(norm_t 2^(2v+4p))
def sos_exact(Zl, E, N, v, p):
    """exact value of sum_t <Z_t, N_t>, from limbs. each dot product stays below 2^63"""
    tot = Fr(0)
    for t, S in enumerate(SIZE):
        M = N[t][0].ravel().astype(np.int64); m0 = ((M + 2 ** 23) & (2 ** 24 - 1)) - 2 ** 23; m1 = (M - m0) >> 24; assert np.abs(m1).max() <= 2 ** 29
        s = 0
        for k, z in enumerate(Zl[t]): s += (int(np.dot(z, m0)) + (int(np.dot(z, m1)) << 24)) << (12 * k)
        tot += Fr(s, norm_t(t))
    return tot / 2 ** (E + 2 * v + 4 * p)
def zlimbs(Z): return [limbs(z.ravel(), 12) for z in Z]                     # |limb| <= 2^11, 2^11*2^29*390625 < 2^63
def project(cert_type, Bf, N, v, p):
    re, im, err = [], [], 0.
    s = 2. ** -(2 * v + 4 * p)
    for t, B in zip(cert_type, Bf):
        f = s / norm_t(t); re.append((B.T @ N[t][0] @ B * f).ravel()); im.append((B.T @ N[t][1] @ B * f).ravel())
        err += gam(2 * SIZE[t] + 8) * float(np.linalg.norm(B)) ** 2 * float(np.hypot(np.linalg.norm(N[t][0]), np.linalg.norm(N[t][1]))) * f * 1.01
    return np.concatenate(re), np.concatenate(im), err

# ------------------------------------------------------------------ 5. rational intervals for F_B = 3^(1/4)/2
class Iv:
    def __init__(s, a, b=None): s.a = Fr(a); s.b = Fr(a if b is None else b)
    def __add__(s, o): o = o if isinstance(o, Iv) else Iv(o); return Iv(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return Iv(-s.b, -s.a)
    def __sub__(s, o): return s + (-(o if isinstance(o, Iv) else Iv(o)))
    def __rsub__(s, o): return Iv(o) - s
    def __mul__(s, o):
        o = o if isinstance(o, Iv) else Iv(o); q = [s.a * o.a, s.a * o.b, s.b * o.a, s.b * o.b]; return Iv(min(q), max(q))
    __rmul__ = __mul__
    def __pow__(s, n):
        r = Iv(1)
        for _ in range(n): r = r * s
        return r
def F_bell(d=50):
    n = isqrt(isqrt(3 * 10 ** (4 * d))); assert n ** 4 <= 3 * 10 ** (4 * d) < (n + 1) ** 4; return Iv(Fr(n, 2 * 10 ** d), Fr(n + 1, 2 * 10 ** d))
def profile(F): return [48 * comb(4, j) * F ** (4 - j) * (1 - F) ** j for j in range(5)]
def dot(c, T): return sum((x * t for x, t in zip(c[1:], T[1:])), c[0] * T[0])
def excess(F, c, lam, gamma):
    """c.T(F)/48 - (1-eta) gamma/48 - eta (1/lam + max c), 1-eta = 16 F^4/3. positive means: F is not feasible"""
    k = Fr(16, 3) * F ** 4; return dot(c, profile(F)) * Fr(1, 48) - k * (gamma / 48) - (1 - k) * (1 / lam + max(c))

# ------------------------------------------------------------------ 6. lower bound
def gauss_solve(M, b):
    n = len(b); M = [list(r) + [x] for r, x in zip(M, b)]
    for i in range(n):
        p = next(r for r in range(i, n) if M[r][i] != 0); M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i and M[r][i] != 0: f = M[r][i] / M[i][i]; M[r] = [a - f * x for a, x in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]
def seed_profile(L, R):
    """L, R : 16x3 Gaussian integers. exact b_j = sum_{wt j} |Tr X W|^2/16 for X = L R^+"""
    X = [[(sum(a[0] * b[0] + a[1] * b[1] for a, b in zip(l, r)), sum(a[1] * b[0] - a[0] * b[1] for a, b in zip(l, r))) for r in R] for l in L]
    b = [0] * 5
    for w, k in zip(WORDS, WGT):
        re = im = 0
        for i, j in zip(*np.nonzero(w)):
            x, y = X[i][j]; e = w[j][i]; p, q = int(e.real), int(e.imag); re += x * p - y * q; im += x * q + y * p
        b[k] += re * re + im * im
    return [Fr(x, 16) for x in b]

# ------------------------------------------------------------------ main
SHARED = {}
def one_point(i):
    C, Bf, Zl, E = (SHARED[k] for k in ('C', 'Bf', 'Zl', 'E')); v = C.v[i]; q = projector(C.V[i], v)
    if q is None or v > 3 or q[1] > 4: return None
    P, p = q; N = gram(C.V[i], P, i in C.odd); a, b, e = project(C.type, Bf, N, v, p); A, K = invariants(P)
    assert A[0] == 9 * 4 ** p and sum(A) == 48 * 4 ** p
    return a, b, e, C.gamma - h_value(A, K, p, C.c, C.lam) - sos_exact(Zl, E, N, v, p)
def main():
    ok = {}
    def say(k, good, text): ok[k] = bool(good); print(f"CLAIM {k}: {'PASS' if good else 'FAIL'}  {text}", flush=True)
    C = Cert(os.path.join(HERE, 'cert.npz')); n = len(C.V); Bf = C.Bf()
    # evaluation of all points
    Z, E = C.Z(); Zl = zlimbs(Z); X = []; Y = []; r = []; eps2 = 0.; good_points = True
    jobs = int(sys.argv[sys.argv.index('--jobs') + 1]) if '--jobs' in sys.argv else 1
    SHARED.update(C=C, Bf=Bf, Zl=Zl, E=E)
    pool = multiprocessing.get_context('fork').Pool(jobs) if jobs > 1 else None
    for i, q in enumerate(pool.imap(one_point, range(n)) if pool else map(one_point, range(n))):
        if q is None: good_points = False; break
        X.append(q[0]); eps2 += q[2] ** 2; r.append(q[3])
        if i in C.odd: Y.append(q[1])
        if i % 100 == 0: print(f"  point {i}/{n}, {time.time() - T0:.0f} s", flush=True)
    if pool: pool.terminate()
    assert good_points, 'a stored point is not an exact rank-3 projector with small denominators'
    X = np.array(X); Y = np.array(Y); eps = 1.01 * eps2 ** .5
    def sigma_floor(X, s):
        G = X @ X.T; f = cholesky_floor((G + G.T) / 2, s)
        if f is None: return 0.
        f -= gam(X.shape[1] + 2) * float(np.sum(X * X)) * 1.01
        return max(0., (max(f, 0.) ** .5) * (1 - 1e-12) - eps)
    even, odd = sigma_floor(X, 0.006), sigma_floor(Y, 0.003)
    D = dim_bound(); formula = bialternant_test()
    distinct = len(set(C.odd)) == len(C.odd) == len(Y)
    say(1, D == 884 and formula and distinct and even > 0.07 and odd > 0.05 and n + len(Y) == D,
        f"dim W <= {D}, {n} even and {len(Y)} odd functions independent (smallest singular values > 0.07 and > 0.05), so the {n} points determine every even function")
    # positivity and residual
    shift = -((-2 * 2 ** C.qe) // 10 ** 8)                                  # smallest integer >= 2e-8 2^qe
    psd = all(positive_definite_exact(q.astype(object) - shift * np.eye(len(q), dtype=int).astype(object)) for q in C.Q)
    rn = Fr(0)
    for x in r: rn += x * x
    corr = Fr(rn) / (Fr(even) ** 2 if even else Fr(1, 10 ** 30)); cert_ok = ok[1] and psd and corr < Fr(1, 10 ** 11) ** 2
    say(2, cert_ok, f"h(P) <= gamma = {float(C.gamma):.10f} for all rank-3 projectors: Q0 >= 2e-8 (exact integer minors), exact residual about {float(rn) ** .5:.1e}, correction of Q0 below 1e-11")
    FB = F_bell(); m = dot(C.c, profile(FB)) - C.gamma
    two = profile2()
    say(3, ok[2] and C.lam > 0 and m.a > Fr(54, 10 ** 4) and two, f"at F_B the target exceeds gamma by more than 0.0054, and the two-copy rank-2 profiles match at F = 1/sqrt2 > F_B. With proof.md, sections 2 and 8: Schmidt number exactly 4")
    Fu = Fr(6580366801, 10 ** 10); x = excess(Fu, C.c, C.lam, C.gamma); gap = FB - Fu
    say(4, ok[2] and C.lam > 0 and x > 0 and gap.a > Fr(3263, 10 ** 10), f"F = 0.6580366801 violates the necessary condition of proof.md, Lemma 10 (excess about {float(x):.1e}), so F* < 0.6580366801 < F_B - 3.263e-7")
    L = json.load(open(os.path.join(HERE, 'lower_bound.json'))); Fl = Fr(L['F']); M = [seed_profile(a, b) for a, b in L['seeds']]
    tau = [t / 48 for t in profile(Fl)]; w = gauss_solve([[M[k][j] for k in range(5)] for j in range(5)], tau)
    fine = all(len(a) == len(b) == 16 and all(len(y) == 3 for y in a + b) for a, b in L['seeds'])
    say(5, fine and len(M) == 5 and min(w) > 0 and all(sum(w[k] * M[k][j] for k in range(5)) == tau[j] for j in range(5)) and Fl == Fr('0.658036656'),
        f"exact rank-3 decomposition at F = {L['F']} with 5 seeds, relative weights {[f'{float(x * sum(M[k])):.3g}' for k, x in enumerate(w)]}, so F* >= {L['F']}")
    # controls
    P, p = projector(C.V[0], C.v[0]); N = gram(C.V[0], P); bad = [z.copy() for z in Z]; bad[0][0, 0] += 1 << (E - 20)
    r_bad = r[0] + sos_exact(Zl, E, N, C.v[0], p) - sos_exact(zlimbs(bad), E, N, C.v[0], p)
    c1 = r_bad ** 2 >= Fr(even) ** 2 * Fr(1, 10 ** 11) ** 2
    c2 = not excess(Fr(6580366790, 10 ** 10), C.c, C.lam, C.gamma) > 0
    big = -((-4 * 2 ** C.qe) // 10 ** 8)
    c3 = not all(positive_definite_exact(q.astype(object) - big * np.eye(len(q), dtype=int).astype(object)) for q in C.Q)
    Fp = Fr(65803700447, 10 ** 11); kp = Fr(16, 3) * Fp ** 4; v0 = (max(C.c) - min(C.c)) / 2
    lp = dot(C.c, profile(Fp)) / 48 - kp * C.gamma / 48 - (1 - kp) * max(C.c); c6 = (FB - Fp).a > 0 and (Fr(2, 10 ** 9) - (FB - Fp)).b > -Fr(1, 10 ** 11) and (lp <= 0 or lp ** 2 < 4 * v0 ** 2 * kp * (1 - kp))
    w2 = gauss_solve([[M[k][j] for k in range(5)] for j in range(5)], [t / 48 for t in profile(Fu)]); c4 = min(w2) < 0
    rng = np.random.default_rng(12345); worst = 0.
    for _ in range(3):                                                    # identity at fresh random projectors, plain floating point
        V = np.linalg.qr(rng.normal(size=(16, 3)) + 1j * rng.normal(size=(16, 3)))[0]; worst = max(worst, abs(fresh(V, C, Bf)))
    c5 = worst < 1e-9
    print(f"CONTROL a changed certificate entry is rejected: {'PASS' if c1 else 'FAIL'}")
    print(f"CONTROL the exclusion test does not fire at F = 0.6580366790: {'PASS' if c2 else 'FAIL'}")
    print(f"CONTROL the exact positivity test rejects the too large floor 4e-8: {'PASS' if c3 else 'FAIL'}")
    print(f"CONTROL the five seeds do not give the excluded F: {'PASS' if c4 else 'FAIL'}")
    print(f"CONTROL identity at 3 fresh random projectors, floating point, error {worst:.1e}: {'PASS' if c5 else 'FAIL'}")
    print(f"REMARK after Lemma 10: the plain stability bound does not exclude F = 0.65803700447, which is 2.0e-9 below F_B: {'PASS' if c6 else 'FAIL'}")
    good = all(ok.values()) and c1 and c2 and c3 and c4 and c5 and c6
    print('ALL PASS' if good else 'SOMETHING FAILED', f"{time.time() - T0:.0f} s"); sys.exit(0 if good else 1)
def profile2():
    """two copies at F_B: 8*(F^2, 2F(1-F), (1-F)^2) = a (4,4,0) + b (4,0,4) with a, b >= 0, a+b = 1 needs 8F^2 <= 4. The surplus uses F <= 1/sqrt2.
    Checked: the feasible fidelity 1/sqrt2 dominates F_B, and the weights at 1/sqrt2 are 2 sqrt2 - 2 and 3 - 2 sqrt2 (in Q(sqrt2))."""
    # F = s/2 with s = sqrt2, numbers (x, y) = x + y s
    mul = lambda a, b: (a[0] * b[0] + 2 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])
    F = (Fr(0), Fr(1, 2)); G = (Fr(1), Fr(-1, 2)); A = [tuple(8 * k * x for x in q) for k, q in ((1, mul(F, F)), (2, mul(F, G)), (1, mul(G, G)))]
    a, b = (Fr(-2), Fr(2)), (Fr(3), Fr(-2)); pos = lambda q: float(q[0]) + float(q[1]) * 2 ** .5 > 0.1
    same = A[0] == (4, 0) and A[1] == tuple(4 * x for x in a) and A[2] == tuple(4 * x for x in b)
    def prof(P): r = [abs(np.trace(P @ np.kron(x, y))) ** 2 for x in SIG for y in SIG]; g = [int(i > 0) + int(j > 0) for i in range(4) for j in range(4)]; return [sum(x for x, k in zip(r, g) if k == j) for j in range(3)]
    P1 = np.diag([1., 1, 0, 0]); P2 = (np.eye(4) + np.kron(SIG[1], SIG[1])) / 2
    return same and pos(a) and pos(b) and prof(P1) == [4, 4, 0] and prof(P2) == [4, 0, 4] and F_bell().b ** 2 < Fr(1, 2)
def fresh(V, C, Bf):
    P = V @ V.conj().T; N = gram(V, P); a = project(C.type, Bf, N, 0, 0)[0]
    r = (WORDS.conj().reshape(256, 256) @ P.reshape(-1)).real; c = np.array([float(x) for x in C.c]); D = ((r * c[WGT]) @ WORDS.reshape(256, 256)).reshape(16, 16) / 16
    t = np.trace(P @ D).real; h = 16 * t + 16 * float(C.lam) * (np.trace(P @ D @ D).real - t * t / 3)
    return float(C.gamma) - h - float(a @ np.concatenate([q.ravel() for q in C.Qf()]))
if __name__ == '__main__': main()
