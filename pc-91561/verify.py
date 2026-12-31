#!/usr/bin/env python3
"""Exact checks for the counterexample family Psi_p on A=C^4, B=C^2, E=C^4.

Run: python3 -I verify.py      (needs sympy, a few seconds)

All arithmetic is exact. Part of it runs in the field Q(sqrt2, i) (class Z below),
the identities with free parameters run in sympy. No floating point is used.

Bases. A: e0=|00>, e1=psi+=(|01>+|10>)/sqrt2, e2=|11>, e3=flag.
       E: g0,g1 = basis of E1,  g2,g3 = basis of E2.   B: |0>,|1>.
"""
import random
import sys
from fractions import Fraction as Fr
import sympy as sp

# ---------------------------------------------------------------- field Q(sqrt2,i)


class Z:
    """(a + b sqrt2) + i (c + d sqrt2) with rational a,b,c,d."""
    __slots__ = ("a", "b", "c", "d")

    def __init__(s, a=0, b=0, c=0, d=0):
        s.a, s.b, s.c, s.d = a, b, c, d

    def __add__(s, o):
        return Z(s.a + o.a, s.b + o.b, s.c + o.c, s.d + o.d)

    def __sub__(s, o):
        return Z(s.a - o.a, s.b - o.b, s.c - o.c, s.d - o.d)

    def __mul__(s, o):
        def m(x, y, u, v):
            return x * u + 2 * y * v, x * v + y * u
        r1, r2 = m(s.a, s.b, o.a, o.b)
        t1, t2 = m(s.c, s.d, o.c, o.d)
        i1, i2 = m(s.a, s.b, o.c, o.d)
        j1, j2 = m(s.c, s.d, o.a, o.b)
        return Z(r1 - t1, r2 - t2, i1 + j1, i2 + j2)

    def conj(s):
        return Z(s.a, s.b, -s.c, -s.d)

    def zero(s):
        return s.a == 0 and s.b == 0 and s.c == 0 and s.d == 0

    def real(s):
        return s.c == 0 and s.d == 0

    def sign(s):
        """exact sign of a real element a + b sqrt2"""
        assert s.real()
        a, b = s.a, s.b
        if a == 0 and b == 0:
            return 0
        if a >= 0 and b >= 0:
            return 1
        if a <= 0 and b <= 0:
            return -1
        big = a * a - 2 * b * b          # never 0 here, sqrt2 is irrational
        return (1 if big > 0 else -1) if a > 0 else (1 if big < 0 else -1)

    def inv(s):
        """inverse of a nonzero real element"""
        assert s.real() and not s.zero()
        n = Fr(s.a * s.a - 2 * s.b * s.b)
        return Z(s.a / n, -s.b / n)


O, ONE = Z(), Z(Fr(1))
R2 = Z(0, Fr(1, 2))                      # 1/sqrt2


def q(x):
    return Z(Fr(x))


def zeros(n, m=None):
    return [[O] * (m or n) for _ in range(n)]


def eye(n):
    return [[ONE if i == j else O for j in range(n)] for i in range(n)]


def add(*Ms):
    out = Ms[0]
    for M in Ms[1:]:
        out = [[x + y for x, y in zip(r, s)] for r, s in zip(out, M)]
    return out


def sc(c, M):
    c = c if isinstance(c, Z) else q(c)
    return [[c * x for x in r] for r in M]


def sub(M, N):
    return add(M, sc(-1, N))


def mul(M, N):
    out = zeros(len(M), len(N[0]))
    for i, r in enumerate(M):
        for k, x in enumerate(r):
            if not x.zero():
                for j, y in enumerate(N[k]):
                    if not y.zero():
                        out[i][j] = out[i][j] + x * y
    return out


def tr(M):
    t = O
    for i in range(len(M)):
        t = t + M[i][i]
    return t


def trmul(M, N):
    t = O
    for i, r in enumerate(M):
        for k, x in enumerate(r):
            if not x.zero() and not N[k][i].zero():
                t = t + x * N[k][i]
    return t


def outer(v, w=None):
    w = v if w is None else w
    return [[x * y.conj() for y in w] for x in v]


def kron(M, N):
    return [[x * y for x in r for y in s] for r in M for s in N]


def dsum(M, N):
    n, m = len(M), len(N)
    out = zeros(n + m)
    for i in range(n):
        for j in range(n):
            out[i][j] = M[i][j]
    for i in range(m):
        for j in range(m):
            out[n + i][n + j] = N[i][j]
    return out


def is0(M):
    return all(x.zero() for r in M for x in r)


def eq(M, N):
    return is0(sub(M, N))


def psd(M):
    """exact test of positive semidefiniteness by symmetric elimination"""
    n = len(M)
    M = [list(r) for r in M]
    for i in range(n):
        for j in range(n):
            if not (M[i][j] - M[j][i].conj()).zero():
                return False
    for k in range(n):
        s = M[k][k].sign()
        if s < 0:
            return False
        if s == 0:
            if any(not M[k][j].zero() for j in range(k, n)):
                return False
            continue
        iv = M[k][k].inv()
        for i in range(k + 1, n):
            if M[i][k].zero():
                continue
            f = M[i][k] * iv
            for j in range(k + 1, n):
                M[i][j] = M[i][j] - f * M[k][j]
    return True


def rank_one_pieces(F):
    """2x2 psd F = sum of |w><w|/d with w over the field: list of (1/d, w)"""
    out = []
    a, b, c, d = F[0][0], F[0][1], F[1][0], F[1][1]
    if a.sign() > 0:
        out.append((a.inv(), [a, c]))
        d = d - c * b * a.inv()
    if d.sign() > 0:
        out.append((d.inv(), [O, d]))
    return out


# ---------------------------------------------------------------- the model

def state34():
    """the vector Psi_{3/4}, indexed [a][e][b]. Entries in Q(sqrt2)."""
    P = [[[O, O] for _ in range(4)] for _ in range(4)]
    h, s = q(Fr(1, 2)), Z(0, Fr(1, 4))   # 1/2 and 1/sqrt8 = sqrt2/4
    m = q(-1)
    P[0][1][0] = h                       # |00>|1>|0>
    P[1][0][0] = m * s                   # psi+ |0>|0>
    P[1][1][1] = s                       # psi+ |1>|1>
    P[2][0][1] = m * h                   # |11>|0>|1>
    P[3][2][0] = s                       # flag, E2 copy of B
    P[3][3][1] = s
    return P


def marginals(P):
    """rho_AB (order A,B) and rho_EB (order E,B) of a real or complex array P[a][e][b]"""
    rab, reb = zeros(8), zeros(8)
    for a in range(4):
        for b in range(2):
            for a2 in range(4):
                for b2 in range(2):
                    t = O
                    for e in range(4):
                        t = t + P[a][e][b] * P[a2][e][b2].conj()
                    rab[2 * a + b][2 * a2 + b2] = t
    for e in range(4):
        for b in range(2):
            for e2 in range(4):
                for b2 in range(2):
                    t = O
                    for a in range(4):
                        t = t + P[a][e][b] * P[a][e2][b2].conj()
                    reb[2 * e + b][2 * e2 + b2] = t
    return rab, reb


def branch_marginals():
    """marginals of the two unit branch vectors, so that rho(p) = p rho1 + (1-p) rho2"""
    P = state34()
    P1 = [[[x if a < 3 else O for x in P[a][e]] for e in range(4)] for a in range(4)]
    P2 = [[[x if a == 3 else O for x in P[a][e]] for e in range(4)] for a in range(4)]
    a1, e1 = marginals(P1)
    a2, e2 = marginals(P2)
    return (sc(Fr(4, 3), a1), sc(4, a2)), (sc(Fr(4, 3), e1), sc(4, e2))


BR_A, BR_E = branch_marginals()


def rho(p):
    p = Fr(p)
    return (add(sc(p, BR_A[0]), sc(1 - p, BR_A[1])),
            add(sc(p, BR_E[0]), sc(1 - p, BR_E[1])))


def cond(M, r):
    """Tr_X[(M x I_B) r_XB], a 2x2 matrix on B"""
    out = zeros(2)
    for b in range(2):
        for b2 in range(2):
            t = O
            for x in range(4):
                for y in range(4):
                    if not M[x][y].zero():
                        t = t + M[x][y] * r[2 * y + b][2 * x + b2]
            out[b][b2] = t
    return out


SIG = [[[O, ONE], [ONE, O]],
       [[O, Z(0, 0, Fr(-1))], [Z(0, 0, Fr(1)), O]],
       [[ONE, O], [O, q(-1)]]]
JJ = [[[O, R2, O], [R2, O, R2], [O, R2, O]],
      [[O, Z(0, 0, 0, Fr(-1, 2)), O], [Z(0, 0, 0, Fr(1, 2)), O, Z(0, 0, 0, Fr(-1, 2))],
       [O, Z(0, 0, 0, Fr(1, 2)), O]],
      [[ONE, O, O], [O, O, O], [O, O, q(-1)]]]


def sq(w):
    """w x w in the basis |00>, psi+, |11> (unnormalised w allowed)"""
    return [w[0] * w[0], Z(0, Fr(1)) * w[0] * w[1], w[1] * w[1]]


def norm2(w):
    return w[0] * w[0].conj() + w[1] * w[1].conj()


def simulator(F, p, kappa=None):
    """the simulator of the proof, applied to a list F of 4x4 psd matrices"""
    p = Fr(p)
    k = 3 * (1 - p) / (2 * p) if kappa is None else kappa
    Sx = []
    for f in F:
        S = zeros(3)
        for c, w in rank_one_pieces([r[2:] for r in f[2:]]):
            S = add(S, sc(c * norm2(w).inv(), outer(sq(w))))
        Sx.append(S)
    S = add(*Sx)
    out = []
    for f, s in zip(F, Sx):
        f1 = [r[:2] for r in f[:2]]
        half = tr(f1) * q(Fr(1, 2))
        X = add(sc(k, s), sc(half, sub(eye(3), sc(k, S))))
        for sg, j in zip(SIG, JJ):
            X = add(X, sc(trmul(f1, sg) * q(Fr(-1, 4)), j))
        out.append(dsum(X, [[half]]))
    return out, S


def rnd_psd(rng, n, rank):
    M = zeros(n)
    for _ in range(rank):
        v = [Z(Fr(rng.randint(-4, 4)), 0, Fr(rng.randint(-4, 4))) for _ in range(n)]
        M = add(M, outer(v))
    return M


def rnd_povm(rng, m, kind):
    """exact rational POVM on C^4 with m outcomes, sum exactly the identity"""
    G = []
    for x in range(m - 1):
        if kind == "block":
            z = zeros(2)
            r = rnd_psd(rng, 2, 1)
            G.append(dsum(r, z) if x % 2 else dsum(z, r))
        else:
            G.append(rnd_psd(rng, 4, rng.randint(1, 2)))
    t = tr(add(*G)).a + 1                 # trace bounds the largest eigenvalue
    G = [sc(1 / Fr(t), g) for g in G]
    return G + [sub(eye(4), add(*G))]


def good_simulation(F, M, p):
    ra, re = rho(p)
    return (eq(add(*M), eye(4)), all(psd(m) for m in M),
            all(eq(cond(m, ra), cond(f, re)) for f, m in zip(F, M)))


def six():
    """the six axis states as (n, -n), each a unit vector over Q(sqrt2,i)"""
    i2 = Z(0, 0, 0, Fr(1, 2))
    mi2 = Z(0, 0, 0, Fr(-1, 2))
    mr = Z(0, Fr(-1, 2))
    pairs = [([ONE, O], [O, ONE]), ([R2, R2], [R2, mr]), ([R2, i2], [R2, mi2])]
    return pairs + [(b, a) for a, b in pairs]


# ---------------------------------------------------------------- symbolic model
p, a = sp.symbols("p a", positive=True)
HALF = sp.Rational(1, 2)
sJ = [sp.Matrix([[0, 1, 0], [1, 0, 1], [0, 1, 0]]) / sp.sqrt(2),
      sp.Matrix([[0, -sp.I, 0], [sp.I, 0, -sp.I], [0, sp.I, 0]]) / sp.sqrt(2),
      sp.diag(1, 0, -1)]
sS = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1)]


def Kraus():
    """V|t> as 4x4 arrays V[t][a,e]"""
    V = [sp.zeros(4, 4), sp.zeros(4, 4)]
    V[0][0, 1] = sp.sqrt(p * sp.Rational(2, 3))
    V[0][1, 0] = -sp.sqrt(p / 3)
    V[0][3, 2] = sp.sqrt(1 - p)
    V[1][1, 1] = sp.sqrt(p / 3)
    V[1][2, 0] = -sp.sqrt(p * sp.Rational(2, 3))
    V[1][3, 3] = sp.sqrt(1 - p)
    return V


SV = Kraus()


def NAs(X):               # the entries of V are real for 0<p<1
    """adjoint of N_A: entries <s| V^*(X x I_E) V |t>"""
    return sp.Matrix(2, 2, lambda s, t: sp.expand((SV[s].T * X * SV[t]).trace()))


def NEs(F):
    return sp.Matrix(2, 2, lambda s, t: sp.expand((SV[s] * F * SV[t].T).trace()))


def ds(X, y):
    return sp.diag(X, y)


def z0(M):
    return all(sp.simplify(sp.expand(x)) == 0 for x in M)


# ---------------------------------------------------------------- the claims

def claim1():
    P = state34()
    ra, re = rho(Fr(3, 4))
    ra2, re2 = marginals(P)
    ok = eq(ra, ra2) and eq(re, re2) and tr(ra).a == 1 and tr(ra).b == 0
    rb = cond(eye(4), ra)
    ok &= eq(rb, sc(Fr(1, 2), eye(2)))
    # the symbolic isometry gives the same marginals for every p (as identities in p)
    for (r, N) in ((0, "A"), (1, "E")):
        for x in range(4):
            for y in range(4):
                U = sp.zeros(4, 4)
                U[y, x] = 1              # tr[U .] picks the entry (x,y)
                L = NAs(U) if N == "A" else NEs(U)
                for s in range(2):
                    for t in range(2):
                        br = (BR_A, BR_E)[r]
                        c = [br[k][2 * x + t][2 * y + s] for k in (0, 1)]
                        val = sum(w * (sp.Rational(u.a) + sp.sqrt(2) * sp.Rational(u.b)
                                       + sp.I * (sp.Rational(u.c) + sp.sqrt(2) * sp.Rational(u.d)))
                                  for w, u in zip((p, 1 - p), c))
                        ok &= sp.simplify(sp.expand(L[s, t] / 2 - val)) == 0
    # adjoint formulas for all p
    ok &= z0(NAs(ds(sp.eye(3), 0)) - p * sp.eye(2))
    ok &= z0(NAs(ds(sp.zeros(3), 1)) - (1 - p) * sp.eye(2))
    for j, s in zip(sJ, sS):
        ok &= z0(NAs(ds(j, 0)) - p * sp.Rational(2, 3) * s)
    f = sp.Matrix(4, 4, sp.symbols("f:16"))
    f1, f2 = f[:2, :2], f[2:, 2:]
    want = p * (f1.trace() * HALF * sp.eye(2)
                - sum(((f1 * s).trace() * s for s in sS), sp.zeros(2)) / 6) + (1 - p) * f2
    ok &= z0(NEs(f) - want)
    return bool(ok), "Psi_p has the stated marginals, rho_B=I/2, adjoint maps N_A*, N_E* as in Lemma 1"


def claim2():
    ok = True
    # identities used by the proof, free parameters symbolic (c = conjugate of w)
    w0, w1, c0, c1 = sp.symbols("w0 w1 c0 c1")
    ww = sp.Matrix([w0**2, sp.sqrt(2) * w0 * w1, w1**2])
    cc = sp.Matrix([[c0**2, sp.sqrt(2) * c0 * c1, c1**2]])
    n2 = w0 * c0 + w1 * c1
    P1 = sp.Matrix([w0, w1]) * sp.Matrix([[c0, c1]])
    ok &= z0(NAs(ds(ww * cc, 0)) - sp.Rational(2, 3) * p * n2 * P1)
    J2 = sp.Matrix([[1, 0, 0], [0, 1 / sp.sqrt(2), 0], [0, 1 / sp.sqrt(2), 0], [0, 0, 1]])
    perp = sp.Matrix([-c1, c0]) * sp.Matrix([[-w1, w0]])
    kr = sp.kronecker_product
    ok &= z0(n2 * kr(P1, sp.eye(2)) - J2 * ww * cc * J2.T - kr(P1, perp))
    m = sp.symbols("m1:4", real=True)
    lam = sp.symbols("lam")
    mj = sum((mi * j for mi, j in zip(m, sJ)), sp.zeros(3))
    ok &= sp.simplify(sp.expand((lam * sp.eye(3) - mj).det()
                                - lam * (lam**2 - sum(x * x for x in m)))) == 0
    # matching identity, F1 = (t + tm.sigma)/2, F2 = |w><w| (linear in the pieces)
    t = sp.symbols("t")
    kap = 3 * (1 - p) / (2 * p)
    F1 = (t * sp.eye(2) + sum((mi * s for mi, s in zip(m, sS)), sp.zeros(2))) / 2
    left = (NAs(ds(kap * ww * cc / n2 + t / 2 * sp.eye(3) - mj / 4, t / 2))
            - t / 2 * kap * p * sp.Rational(2, 3) * sp.eye(2))
    ok &= z0(left - NEs(sp.diag(F1, P1)))
    ok_sym = bool(ok)
    # exact random POVMs, tested on the marginals themselves
    rng = random.Random(91561)
    cnt = 0
    for pv in (Fr(3, 4), Fr(4, 5), Fr(9, 10), Fr(99, 100)):
        for kind in ("generic", "block"):
            for m_ in (2, 4, 7, 16):
                F = rnd_povm(rng, m_, kind)
                assert all(psd(x) for x in F) and eq(add(*F), eye(4))
                M, S = simulator(F, pv)
                ok &= all(good_simulation(F, M, pv)) and psd(sub(eye(3), S))
                cnt += 1
    F = four()
    M, S = simulator(F, Fr(3, 4))
    ok &= all(good_simulation(F, M, Fr(3, 4)))
    return bool(ok), ("the identities behind the simulator hold for all p and F (symbolic: %s), and it is "
                      "exact on %d rational POVMs with p>=3/4 (all POVMs: proof.md, Theorem 1)"
                      % (ok_sym, cnt + 1))


def four():
    """the POVM |0><0| and |1><1| on E2, |0><0| and |1><1| on E1"""
    u = [outer([ONE, O]), outer([O, ONE])]
    z = zeros(2)
    return [dsum(z, u[0]), dsum(z, u[1]), dsum(u[0], z), dsum(u[1], z)]


def claim3():
    """identities that force kappa <= 1/2 for the four-outcome POVM"""
    kap = 3 * (1 - p) / (2 * p)
    x = sp.Matrix(4, 4, sp.symbols("x:16"))
    N = NAs(x)
    ok = sp.simplify(sp.expand(N[1, 1] - p * (2 * x[2, 2] + x[1, 1]) / 3 - (1 - p) * x[3, 3])) == 0
    ok &= sp.simplify(sp.expand(N[0, 0] - p * (2 * x[0, 0] + x[1, 1]) / 3 - (1 - p) * x[3, 3])) == 0
    E = lambda i: sp.diag(*[1 if j == i else 0 for j in range(4)])
    ok &= z0(NEs(E(2)) - (1 - p) * sp.diag(1, 0)) and z0(NEs(E(3)) - (1 - p) * sp.diag(0, 1))
    D = NEs(E(0))
    ok &= sp.simplify(D[0, 0] - D[1, 1] + p / 3) == 0
    # M1 = kappa e0, M2 = kappa e2, so M3 has (e2,e2) entry minus (e0,e0) entry = 1/2
    ok &= sp.simplify(p * sp.Rational(2, 3) * kap - (1 - p)) == 0
    ok &= sp.simplify(kap - HALF - (3 - 4 * p) / (2 * p)) == 0
    return bool(ok), ("the entries of M1, M2, M3 forced by the four-outcome POVM give kappa<=1/2, "
                      "that is p>=3/4 (deduction: proof.md, Theorem 2)")


def phi_parts():
    f = [O] * 8
    f[4] = R2                            # E2 index 2, B 0
    f[7] = R2                            # E2 index 3, B 1
    P2 = zeros(8)
    for i in range(4, 8):
        P2[i][i] = ONE
    return outer(f), P2


def claim4():
    Phi, P2 = phi_parts()
    K = sub(sc(Fr(3, 4), P2), Phi)
    ok = True
    z = zeros(2)
    # both sides are affine in p, so p=0 and p=1 prove the identity for every p.
    # Q = X -> tr[|u><v| X] |e><f| runs over a basis of all linear maps L(A)->L(E).
    for pv in (Fr(0), Fr(1)):
        ra, _ = rho(pv)
        dirs = []
        for n, nm in six():
            s = add(sc(pv, dsum(outer(sq(nm)), [[O]])),
                    sc(1 - pv, dsum(zeros(3), [[ONE]])))
            dirs.append((s, dsum(z, outer(n))))
        for u in range(4):
            for v in range(4):
                U = zeros(4)
                U[u][v] = ONE
                cB = cond(U, ra)
                val = [trmul(U, s) for s, _ in dirs]
                for e in range(4):
                    for f in range(4):
                        W = zeros(4)
                        W[e][f] = ONE
                        lhs = trmul(kron(W, cB), K)
                        rhs = O
                        for c, (_, n) in zip(val, dirs):
                            rhs = rhs + c * n[f][e]
                        ok &= (lhs - rhs * q(Fr(1, 6))).zero()
    # rho_EB violates the inequality by (1-p)/4, checked at two p (affine in p)
    for pv in (Fr(0), Fr(1)):
        _, re = rho(pv)
        ok &= (trmul(re, K) - q(-(1 - pv) / 4)).zero()
    # spectrum: 0 <= Phi - (3/4)P2 + 3/4 <= 1
    T = sub(sc(Fr(3, 4), eye(8)), K)
    ok &= psd(T) and psd(sub(eye(8), T))
    return bool(ok), ("exact identity 3/4 tr(omega P)-<Phi|omega|Phi> = average of six terms tr[n Q(s_n)] for every "
                      "linear Q, and rho_EB gives -(1-p)/4 (so no PTP map, distance >= (1-p)/4: proof.md, Theorem 3)")


def claim5():
    a0 = (1 - p) / (2 * p)
    f = sp.Matrix(4, 4, sp.symbols("f:16"))

    def Qs(F, a_):
        F1, F2 = F[:2, :2], F[2:, 2:]
        X = (a_ * F2.trace() + (HALF - a_) * F1.trace()) * sp.eye(3)
        for s, j in zip(sS, sJ):
            X += (a_ * (F2 * s).trace() - (F1 * s).trace() / 4) * j
        return ds(X, F1.trace() / 2)

    ok = z0(Qs(sp.eye(4), a) - sp.eye(4))
    F1, F2 = f[:2, :2], f[2:, 2:]
    # output: exact on E1, shrunk Bloch vector (factor 2/3) on E2
    sh = (F2.trace() * sp.eye(2)
          + sp.Rational(2, 3) * sum(((F2 * s).trace() * s for s in sS), sp.zeros(2))) / 2
    ok &= z0(NAs(Qs(f, a0)) - NEs(sp.diag(F1, sp.zeros(2))) - (1 - p) * sh)
    # difference on E2 x B at weight one: (P2-Phi)/12 - Phi/4, orthogonal positive parts
    Phi, P2 = phi_parts()
    om = zeros(8)
    for e in range(2):
        for g in range(2):
            W = sp.zeros(2)
            W[g, e] = 1
            H = (W.trace() * sp.eye(2)
                 + sp.Rational(2, 3) * sum(((W * s).trace() * s for s in sS), sp.zeros(2))) / 2
            H = H.applyfunc(sp.expand)
            for b in range(2):
                for b2 in range(2):      # <s|H|t> = tr[W N(|t><s|)], factor 1/2 from rho_B
                    x = H[b2, b] / 2
                    re_, im_ = x.as_real_imag()
                    om[4 + 2 * e + b][4 + 2 * g + b2] = Z(Fr(int(re_.p), int(re_.q)), 0,
                                                         Fr(int(im_.p), int(im_.q)))
    dlt = sub(om, Phi)
    pos, neg = sc(Fr(1, 12), sub(P2, Phi)), sc(Fr(1, 4), Phi)
    ok &= eq(dlt, sub(pos, neg)) and is0(mul(pos, neg)) and psd(pos) and psd(neg)
    ok &= (tr(pos) - q(Fr(1, 4))).zero() and (tr(neg) - q(Fr(1, 4))).zero()
    # positivity margin (1/2-a0)-1/4 is nonnegative exactly for p >= 2/3
    ok &= sp.simplify(HALF - a0 - sp.Rational(1, 4) - (3 * p - 2) / (4 * p)) == 0
    return bool(ok), ("the explicit map Q0 is unital in the adjoint and misses rho_EB by trace distance exactly "
                      "(1-p)/4 (positivity for p>=2/3: proof.md, Theorem 4)")


def controls():
    """wrong inputs that must fail"""
    res = []
    F = four()
    M, _ = simulator(F, Fr(7, 10))
    g = good_simulation(F, M, Fr(7, 10))
    res.append(("simulator at p=7/10 loses positivity", g[0] and g[2] and not g[1]))
    M, _ = simulator(F, Fr(4, 5), kappa=Fr(1, 3))     # right value is 3/8
    res.append(("wrong kappa breaks the matching", not good_simulation(F, M, Fr(4, 5))[2]))
    M, _ = simulator(F, Fr(4, 5))
    M[0], M[1] = M[1], M[0]
    res.append(("swapped outcomes break the matching", not good_simulation(F, M, Fr(4, 5))[2]))
    res.append(("psd test rejects an indefinite matrix",
                not psd([[ONE, Z(0, Fr(1))], [Z(0, Fr(1)), ONE]])))
    return res


def main():
    good = True
    for i, c in enumerate((claim1, claim2, claim3, claim4, claim5), 1):
        ok, text = c()
        good &= ok
        print("CLAIM %d: %s  %s" % (i, "PASS" if ok else "FAIL", text), flush=True)
    for text, ok in controls():
        good &= ok
        print("CONTROL: %s  %s" % ("PASS" if ok else "FAIL", text))
    print("ALL PASS" if good else "SOME CHECK FAILED")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
