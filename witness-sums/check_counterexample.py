#!/usr/bin/env python3
"""Exact checker for a claimed counterexample to the lowest-eigenvalue question for positive trace-preserving maps.

Question: Phi: M_m -> M_n positive and trace preserving, psi = sum_i s_i e_i x e_i, W = (id x Phi)(psi psi*).
Is the sum of the k lowest eigenvalues of W at least -R_k, R_k = sum of the k largest products s_i s_j (i < j)?

Usage: python3 check_counterexample.py FILE.json      (or --selftest)
All numbers are rational strings "p/q", or pairs ["p/q","p/q"] for real and imaginary part. Nothing is rounded.
FILE.json has the keys
  m, n, k, s      s = list of m nonnegative rationals (the normalisation of psi does not matter, both sides scale alike)
  C               mn x mn matrix, C = sum_ij E_ij x Phi(E_ij), row index i*n+p
  V               mn x k matrix whose columns span the trial subspace (they need not be orthonormal)
  r               number of copies of the second factor in the positivity certificate (r = 1 covers decomposable maps)
  certificate     list of [cut, Q]: Q a positive semidefinite matrix on C^m x (C^n)^r, cut = list of transposed factors
                  (0 = first factor, 1..r = copies of the second one). The checker verifies that sum_cut Q^(T_cut) and
                  C x 1^(r-1) have the same compression to C^m x Sym^r(C^n). Then <xy|C|xy> >= 0 for all x, y.
Exit code 0 only if Phi is certified positive and trace preserving and the trial subspace violates the inequality."""
import sys, json, itertools
from fractions import Fraction as F

class Z:  # Gaussian rationals
    __slots__ = ("a", "b")
    def __init__(s, a, b=0): s.a, s.b = F(a), F(b)
    def __add__(s, o): return Z(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return Z(s.a - o.a, s.b - o.b)
    def __mul__(s, o): return Z(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    def conj(s): return Z(s.a, -s.b)
    def inv(s):
        d = s.a ** 2 + s.b ** 2
        return Z(s.a / d, -s.b / d)
    def zero(s): return s.a == 0 and s.b == 0

def num(x): return Z(x[0], x[1]) if isinstance(x, (list, tuple)) else Z(x)
def mat(A): return [[num(x) for x in r] for r in A]
def hermitian(A): return all((A[i][j] - A[j][i].conj()).zero() for i in range(len(A)) for j in range(i + 1))

def psd(A):
    """Exact LDL* elimination: a zero pivot needs a zero row."""
    A = [r[:] for r in A]; d = len(A)
    for i in range(d):
        p = A[i][i].a
        if p < 0: return False
        if p == 0:
            if any(not A[i][j].zero() for j in range(i, d)): return False
            continue
        for j in range(i + 1, d):
            if A[j][i].zero(): continue
            f = A[j][i] * Z(1 / p)
            for l in range(i, d): A[j][l] = A[j][l] - f * A[i][l]
    return True

def positive(C, m, n, r, cert):
    dims = [m] + [n] * r; idx = list(itertools.product(*map(range, dims))); pos = {t: i for i, t in enumerate(idx)}
    D = len(idx); R = [[Z(0)] * D for _ in range(D)]
    for x, a in enumerate(idx):          # R = C x 1^(r-1) - sum Q^(T_cut)
        for y, b in enumerate(idx):
            if a[2:] == b[2:]: R[x][y] = C[a[0] * n + a[1]][b[0] * n + b[1]]
    for cut, Q in cert:
        Q = mat(Q)
        if len(Q) != D or any(len(q) != D for q in Q) or not hermitian(Q) or not psd(Q): return False
        for x, a in enumerate(idx):
            for y, b in enumerate(idx):
                u, v = list(a), list(b)
                for c in cut: u[c], v[c] = v[c], u[c]
                R[x][y] = R[x][y] - Q[pos[tuple(u)]][pos[tuple(v)]]
    acc = {}                              # compression to the symmetric subspace: sum over permutations on both sides
    for x, a in enumerate(idx):
        for y, b in enumerate(idx):
            if R[x][y].zero(): continue
            key = (a[0], tuple(sorted(a[1:])), b[0], tuple(sorted(b[1:])))
            acc[key] = acc.get(key, Z(0)) + R[x][y]
    return all(v.zero() for v in acc.values())

def trial_value(C, m, n, s, V):
    """-Tr PW for the projector P on the column span of V."""
    d, k = m * n, len(V[0])
    W = [[C[a][b] * Z(s[a // n] * s[b // n]) for b in range(d)] for a in range(d)]
    form = lambda M: [[sum_((V[a][i].conj() * M(a, b) * V[b][j] for a in range(d) for b in range(d) if not M(a, b).zero())) for j in range(k)] for i in range(k)]
    G = form(lambda a, b: Z(1 if a == b else 0)); H = form(lambda a, b: W[a][b])
    for i in range(k):                    # solve G X = H, the value is -Tr X
        p = next((j for j in range(i, k) if not G[j][i].zero()), None)
        if p is None: return None
        G[i], G[p], H[i], H[p] = G[p], G[i], H[p], H[i]
        f = G[i][i].inv(); G[i] = [f * x for x in G[i]]; H[i] = [f * x for x in H[i]]
        for j in range(k):
            if j != i and not G[j][i].zero():
                f = G[j][i]; G[j] = [x - f * y for x, y in zip(G[j], G[i])]; H[j] = [x - f * y for x, y in zip(H[j], H[i])]
    return -sum(H[i][i].a for i in range(k))

def sum_(it):
    t = Z(0)
    for x in it: t = t + x
    return t

def check(d):
    m, n, k, r = d["m"], d["n"], d["k"], d.get("r", 1); s = [F(x) for x in d["s"]]; C, V = mat(d["C"]), mat(d["V"])
    if not (m >= 2 and n >= 2 and 1 <= k <= min(m * (m - 1) // 2, m * n) and r >= 1): return False, "sizes out of range"
    if len(s) != m or min(s) < 0 or max(s) == 0: return False, "bad Schmidt coefficients"
    if len(C) != m * n or any(len(q) != m * n for q in C) or not hermitian(C): return False, "C is not a Hermitian mn x mn matrix"
    if len(V) != m * n or any(len(q) != k for q in V): return False, "V is not an mn x k matrix"
    for i in range(m):
        for j in range(m):
            if not (sum_(C[i * n + p][j * n + p] for p in range(n)) - Z(int(i == j))).zero(): return False, "the map is not trace preserving"
    if not positive(C, m, n, r, d["certificate"]): return False, "the positivity certificate is not valid"
    val = trial_value(C, m, n, s, V)
    if val is None: return False, "the columns of V are linearly dependent"
    R = sum(sorted((s[i] * s[j] for i in range(m) for j in range(i)), reverse=True)[:k])
    return val > R, "minus the trial value %s, bound R_k %s, difference %.3e" % (val, R, float(val - R))

def selftest():
    m = n = 3; d = 9; E = lambda f: [[str(F(f(a, b))) for b in range(d)] for a in range(d)]
    swap = lambda a, b: int(a // n == b % n and a % n == b // n)
    omega = lambda a, b: int(a // n == a % n and b // n == b % n)
    col = lambda pairs: [[str((1 if a == i * n + j else 0) - (1 if a == j * n + i else 0)) for i, j in pairs] for a in range(d)]
    T = dict(m=m, n=n, k=2, s=["3/5", "2/5", "1/5"], C=E(swap), V=col([(0, 1), (0, 2)]), r=1, certificate=[[[0], E(omega)]])
    ok, msg = check(T); print("transposition:", ok, msg)
    good = not ok and msg.endswith("0.000e+00")                       # equality, so not a counterexample
    two = lambda f: [[str(F(f(a // n, b // n)) if a % n == b % n else 0) for b in range(27)] for a in range(27)]
    ok, msg = check(dict(T, r=2, certificate=[[[0], two(omega)]])); print("two copies:", ok, msg); good &= not ok and msg.endswith("0.000e+00")
    ok, msg = check(dict(T, certificate=[[[], E(swap)]])); print("false certificate:", ok, msg); good &= not ok and "certificate" in msg
    ok, msg = check(dict(T, C=E(lambda a, b: 2 * swap(a, b)))); print("wrong trace:", ok, msg); good &= not ok and "trace" in msg
    bad = lambda a, b: F(6, 5) * swap(a, b) - F(1, 15) * (a == b)      # trace preserving, not positive, would violate the bound
    ok, msg = check(dict(T, C=E(bad), certificate=[[[0], E(lambda a, b: F(6, 5) * omega(a, b) - F(1, 15) * (a == b))]]))
    print("non-positive map:", ok, msg); good &= not ok and "certificate" in msg
    v = trial_value(mat(E(bad)), m, n, [F(3, 5), F(2, 5), F(1, 5)], mat(T["V"])); print("its trial value would be", v, "against", F(9, 25)); good &= v > F(9, 25)
    print("SELFTEST", "PASS" if good else "FAIL"); return good

if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]: sys.exit(0 if selftest() else 1)
    ok, msg = check(json.load(open(sys.argv[1]))); print("COUNTEREXAMPLE VERIFIED" if ok else "NOT VERIFIED", "-", msg); sys.exit(0 if ok else 1)
