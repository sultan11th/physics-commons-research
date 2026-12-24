#!/usr/bin/env python3
"""Checks for the localization length theorem.  Run: python3 -I verify.py   (numpy and mpmath needed)
Claims 2 and 3 are checked in exact rational arithmetic over Q(i).  Claims 1, 4, 5, 6 use floating point or
50-digit arithmetic.  The proofs are in proof.md.  This program checks the formulas and the constants."""
import sys, math, random, time
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp

T0 = time.time()
RESULTS = {}

def report(n, ok, text):
    RESULTS[n] = RESULTS.get(n, True) and bool(ok)
    print(f"  [{'ok' if ok else 'BAD'}] {text}", flush=True)

# ------------------------------------------------------------------ exact complex rationals
class Q:
    __slots__ = ("a", "b")
    def __init__(s, a=0, b=0): s.a = Fr(a); s.b = Fr(b)
    def __add__(s, o): return Q(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return Q(s.a - o.a, s.b - o.b)
    def __mul__(s, o): return Q(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    def __neg__(s): return Q(-s.a, -s.b)
    def conj(s): return Q(s.a, -s.b)
    def inv(s):
        d = s.a * s.a + s.b * s.b
        return Q(s.a / d, -s.b / d)
    def abs2(s): return s.a * s.a + s.b * s.b
    def zero(s): return s.a == 0 and s.b == 0
O, ONE, I_ = Q(0), Q(1), Q(0, 1)

def mm(A, B):
    out = []
    for row in A:
        nz = [(k, v) for k, v in enumerate(row) if not v.zero()]
        r = []
        for j in range(len(B[0])):
            s = O
            for k, v in nz:
                if not B[k][j].zero(): s = s + v * B[k][j]
            r.append(s)
        out.append(r)
    return out
def madd(A, B): return [[x + y for x, y in zip(r, t)] for r, t in zip(A, B)]
def msub(A, B): return [[x - y for x, y in zip(r, t)] for r, t in zip(A, B)]
def mscale(A, c): return [[x * c for x in r] for r in A]
def mH(A): return [[A[i][j].conj() for i in range(len(A))] for j in range(len(A[0]))]
def eye(n): return [[ONE if i == j else O for j in range(n)] for i in range(n)]
def zeros(n, m): return [[O] * m for _ in range(n)]
def minv(A):
    n = len(A); M = [list(r) + e for r, e in zip(A, eye(n))]
    for c in range(n):
        p = next(r for r in range(c, n) if not M[r][c].zero())
        M[c], M[p] = M[p], M[c]
        iv = M[c][c].inv(); M[c] = [x * iv for x in M[c]]
        for r in range(n):
            if r != c and not M[r][c].zero():
                f = M[r][c]; M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [r[n:] for r in M]
def cayley(n, rng):
    H = zeros(n, n)
    for i in range(n):
        H[i][i] = Q(0, Fr(rng.randint(-3, 3), 2))
        for j in range(i):
            z = Q(Fr(rng.randint(-2, 2), 2), Fr(rng.randint(-2, 2), 2)); H[i][j] = z; H[j][i] = -z.conj()
    return mm(minv(madd(eye(n), H)), msub(eye(n), H))

# matrices that are polynomials in t, cut after t^2: lists [A0, A1, A2]
def jm(A, B):
    return [mm(A[0], B[0]), madd(mm(A[0], B[1]), mm(A[1], B[0])),
            madd(madd(mm(A[0], B[2]), mm(A[1], B[1])), mm(A[2], B[0]))]
def jH(A): return [mH(x) for x in A]
def jsub(A, B): return [msub(x, y) for x, y in zip(A, B)]
def jinv(A):
    i0 = minv(A[0]); m1 = mscale(mm(mm(i0, A[1]), i0), Q(-1))
    m2 = mscale(madd(mm(mm(i0, A[1]), m1), mm(mm(i0, A[2]), i0)), Q(-1))
    return [i0, m1, m2]
def jabs2(z):       # |z|^2 for a scalar jet
    z0, z1, z2 = z
    return (z0.abs2(), 2 * (z0.conj() * z1).a, z1.abs2() + 2 * (z0.conj() * z2).a)
def jdiv(p, q):     # quotient of real scalar jets
    c0 = p[0] / q[0]; c1 = (p[1] - c0 * q[1]) / q[0]; c2 = (p[2] - c0 * q[2] - c1 * q[1]) / q[0]
    return (c0, c1, c2)
def logdet2(G):     # t and t^2 coefficients of log det G(t)
    i0 = minv(G[0]); a = mm(i0, G[1]); b = mm(i0, G[2]); n = len(a)
    a2 = mm(a, a); tr = lambda M: sum((M[i][i].a for i in range(n)), Fr(0))
    return tr(a), tr(b) - tr(a2) / 2

def noises(N, beta, x):
    """independent real directions of the averaged increment Y = [[a, b], [b^*, a']] with their variances"""
    out = []
    def Y(entries):
        M = zeros(2 * N, 2 * N)
        for i, j, z in entries: M[i][j] = M[i][j] + z
        return M
    for m in range(N):
        for n in range(N):
            var = x[m] * x[n] / (2 * N)
            for z in (ONE, I_):
                if beta == 2:
                    out.append((var, Y([(m, N + n, z), (N + n, m, z.conj())])))
                    if m < n:
                        out.append((var, Y([(m, n, z), (n, m, -z.conj())])))
                        out.append((var, Y([(N + m, N + n, z), (N + n, N + m, -z.conj())])))
                elif m <= n:
                    e = [(m, N + n, z), (N + n, m, z.conj())]
                    if m < n: e += [(n, N + m, z), (N + m, n, z.conj())]
                    out.append((var, Y(e)))
                    if m < n:
                        out.append((var, Y([(m, n, z), (n, m, -z.conj()),
                                            (N + m, N + n, z.conj()), (N + n, N + m, -z)])))
    e = []
    for m in range(N): e += [(m, m, Q(0, x[m])), (N + m, N + m, Q(0, -x[m]))]
    out.append((Fr(1, N), Y(e)))
    return out

def flag_jet(Y, g1, g2):
    """jets of R, p, p' and of log |Lambda^k| for k = N, N-1 along exp(tY) F.  No formula of the proof is used."""
    N = len(g1); B = [list(r) for r in g1] + [list(r) for r in g2]
    E = [eye(2 * N), Y, mscale(mm(Y, Y), Q(Fr(1, 2)))]
    Bt = [mm(e, B) for e in E]
    top = [M[:N] for M in Bt]; bot = [M[N:] for M in Bt]
    w = jm(top, jinv(bot))
    R = [[jabs2((w[0][i][j], w[1][i][j], w[2][i][j])) for j in range(N)] for i in range(N)]
    C = [[r[:N - 1] for r in M] for M in Bt]; v = [[r[N - 1:] for r in M] for M in Bt]
    GC = jm(jH(C), C); GB = jm(jH(Bt), Bt)
    psi = jsub(v, jm(C, jm(jinv(GC), jm(jH(C), v))))
    a = [jabs2((psi[0][i][0], psi[1][i][0], psi[2][i][0])) for i in range(2 * N)]
    st = tuple(sum(a[i][k] for i in range(N)) for k in range(3))
    sb = tuple(sum(a[N + i][k] for i in range(N)) for k in range(3))
    p = [jdiv(a[i], st) for i in range(N)]; pp = [jdiv(a[N + i], sb) for i in range(N)]
    return R, p, pp, logdet2(GB), logdet2(GC), st[1] == sb[1] and st[2] == sb[2]

def exact_case(N, beta, rng):
    g1 = cayley(N, rng); g2 = [[z.conj() for z in r] for r in g1] if beta == 1 else cayley(N, rng)
    x = [Fr(rng.randint(2, 9), rng.randint(2, 5)) for _ in range(N)]
    ns = noises(N, beta, x)
    LR = [[Fr(0)] * N for _ in range(N)]; Lp = [Fr(0)] * N; Lpp = [Fr(0)] * N; SN = Fr(0); SN1 = Fr(0)
    T = [[Fr(rng.randint(-4, 4), 4) for _ in range(N)] for _ in range(N)]; f = [Fr(rng.randint(-4, 4), 4) for _ in range(N)]
    GM = Fr(0); Gp = Fr(0); iso = True; sumsq = Fr(0)
    for var, Y in ns:
        R, p, pp, lN, lN1, ok = flag_jet(Y, g1, g2); iso = iso and ok
        for i in range(N):
            Lp[i] += var * p[i][2]; Lpp[i] += var * pp[i][2]
            sumsq += var * (2 * p[i][0] * p[i][2] + p[i][1] ** 2)
            for j in range(N): LR[i][j] += var * R[i][j][2]
        SN += var * lN[1] / 2; SN1 += var * lN1[1] / 2
        GM += var * sum(T[i][j] * R[i][j][1] for i in range(N) for j in range(N)) ** 2 / N ** 2
        Gp += var * sum(f[i] * p[i][1] for i in range(N)) ** 2
    w = mm(g1, mH(g2)); R0 = [[z.abs2() for z in r] for r in w]
    p0 = [g1[i][N - 1].abs2() for i in range(N)]; pp0 = [g2[i][N - 1].abs2() for i in range(N)]
    tau = sum(x) / N; r = [sum(R0[m][n] * x[n] for n in range(N)) for m in range(N)]
    rp = [sum(R0[m][n] * x[m] for m in range(N)) for n in range(N)]
    q = sum(a * b for a, b in zip(x, p0)); qp = sum(a * b for a, b in zip(x, pp0))
    dx = [[Q(x[i]) if i == j else O for j in range(N)] for i in range(N)]; h = mm(mm(w, dx), mH(w))
    # exponent formula
    f2 = q * qp / 2 if beta == 2 else q * q - sum((x[m] * p0[m]) ** 2 for m in range(N)) / 2
    okS = N * (SN - SN1) == f2
    # reflection equation
    okR = True; eM = Fr(0)
    for m in range(N):
        for n in range(N):
            lead = -2 * tau * (x[m] + x[n]) * R0[m][n] + (x[m] + r[m]) * (x[n] + rp[n]) / N
            ex = Fr(0)
            if beta == 1:
                ex = (h[m][n].abs2() - sum(x[k] ** 2 * R0[m][k] * R0[k][n] for k in range(N))) / N
                ex += (2 * x[m] * (r[m] - x[m] * R0[m][m]) if m == n else -2 * x[m] * x[n] * R0[m][n]) / N
            okR = okR and LR[m][n] == lead + ex; eM += abs(LR[m][n] - lead) / N
    e1 = sum(abs(Lp[m] + 2 * tau * x[m] * p0[m] - q * (x[m] + r[m]) / N) for m in range(N))
    e2 = sum(abs(Lpp[m] + 2 * tau * x[m] * pp0[m] - qp * (x[m] + rp[m]) / N) for m in range(N))
    X2 = max(x) ** 2; th = 2 // beta; Tm = max(abs(t) for r_ in T for t in r_); osc = max(f) - min(f)
    aM, ap = (6, 10) if beta == 1 else (0, 4)
    bounds = [eM <= aM * X2 / N, e1 <= ap * X2 / N, e2 <= ap * X2 / N, GM <= 16 * th * X2 * Tm ** 2 / N ** 2,
              Gp <= (4 + 2 * th) * X2 * osc ** 2 / N, sum(Lp) == 0, sum(Lpp) == 0,
              sumsq <= -4 * tau * sum(x[m] * p0[m] ** 2 for m in range(N)) + 56 * X2 / N]
    wrong = N * (SN - SN1) == tau * tau / beta        # negative control: the random phase value
    return okS, okR, bounds, iso, wrong

def float_case(N, beta, rs):
    """the same checks in floating point for larger N.  Jets of the flag along every noise direction, no formula of the proof used"""
    def haar(): return np.linalg.qr(rs.normal(size=(N, N)) + 1j * rs.normal(size=(N, N)))[0]
    g1 = haar(); g2 = g1.conj() if beta == 1 else haar(); x = rs.uniform(0.4, 1.0, N); B = np.vstack([g1, g2]); H = lambda A: [a.conj().T for a in A]
    mul = lambda A, C: [A[0] @ C[0], A[0] @ C[1] + A[1] @ C[0], A[0] @ C[2] + A[1] @ C[1] + A[2] @ C[0]]
    def inv(A):
        i = np.linalg.inv(A[0]); a = -i @ A[1] @ i; return [i, a, -(i @ A[1] @ a + i @ A[2] @ i)]
    ab2 = lambda z: (np.abs(z[0]) ** 2, 2 * (z[0].conj() * z[1]).real, np.abs(z[1]) ** 2 + 2 * (z[0].conj() * z[2]).real)
    def ld(G): i = np.linalg.inv(G[0]); a = i @ G[1]; return (np.trace(i @ G[2]) - np.trace(a @ a) / 2).real
    def dirs():
        for m in range(N):
            for n in range(N):
                for z in (1.0, 1j):
                    var = x[m] * x[n] / (2 * N); zb = np.conj(z)
                    if beta == 2: L = [[(m, N + n, z), (N + n, m, zb)]] + ([[(m, n, z), (n, m, -zb)], [(N + m, N + n, z), (N + n, N + m, -zb)]] if m < n else [])
                    elif m < n: L = [[(m, N + n, z), (N + n, m, zb), (n, N + m, z), (N + m, n, zb)], [(m, n, z), (n, m, -zb), (N + m, N + n, zb), (N + n, N + m, -z)]]
                    elif m == n: L = [[(m, N + n, z), (N + n, m, zb)]]
                    else: L = []
                    for e in L:
                        Y = np.zeros((2 * N, 2 * N), complex)
                        for i, j, c in e: Y[i, j] = c
                        yield var, Y
        yield 1 / N, np.diag(1j * np.concatenate([x, -x]))
    LR = 0; Lp = 0; Lpp = 0; S = 0; GM = 0; Gp = 0; Ls = 0; T = rs.uniform(-1, 1, (N, N)); f = rs.uniform(-1, 1, N)
    for var, Y in dirs():
        Bt = [B, Y @ B, Y @ (Y @ B) / 2]; w = mul([b[:N] for b in Bt], inv([b[N:] for b in Bt])); R = ab2(w)
        C = [b[:, :N - 1] for b in Bt]; v = [b[:, N - 1:] for b in Bt]; GC = mul(H(C), C)
        psi = [a - b for a, b in zip(v, mul(C, mul(inv(GC), mul(H(C), v))))]; a = [t[:, 0] for t in ab2(psi)]; pr = []
        for sl in (slice(0, N), slice(N, 2 * N)):
            q = [t[sl] for t in a]; s = [t.sum() for t in q]; c0 = q[0] / s[0]; c1 = (q[1] - c0 * s[1]) / s[0]; pr.append((c0, c1, (q[2] - c0 * s[2] - c1 * s[1]) / s[0]))
        (p, p1, p2), (pp, pp1, pp2) = pr; LR = LR + var * R[2]; Lp = Lp + var * p2; Lpp = Lpp + var * pp2
        S += var * (ld(mul(H(Bt), Bt)) - ld(GC)) / 2; GM += var * (T * R[1]).sum() ** 2 / N ** 2; Gp += var * (f @ p1) ** 2; Ls += var * (2 * p @ p2 + p1 @ p1)
    w = g1 @ g2.conj().T; R = np.abs(w) ** 2; p = np.abs(g1[:, -1]) ** 2; pp = np.abs(g2[:, -1]) ** 2; t = x.mean(); r = R @ x; rp = R.T @ x; q = x @ p; qp = x @ pp
    form = q * qp / 2 if beta == 2 else q * q - ((x * p) ** 2).sum() / 2; err2 = abs(N * S - form)
    lead = -2 * t * (x[:, None] + x) * R + np.outer(x + r, x + rp) / N; ex = 0
    if beta == 1:
        h = np.abs((w * x) @ w.conj().T) ** 2; ex = (h - (R * x ** 2) @ R - 2 * np.outer(x, x) * R) / N; ex[np.diag_indices(N)] += 2 * x * r / N
    err3 = np.abs(LR - lead - ex).max(); X2 = x.max() ** 2; th = 2 // beta; aM, ap = (6, 10) if beta == 1 else (0, 4)
    e = [np.abs(Lp + 2 * t * x * p - q * (x + r) / N).sum(), np.abs(Lpp + 2 * t * x * pp - qp * (x + rp) / N).sum()]
    ok = np.abs(LR - lead).sum() / N <= aM * X2 / N + 1e-9 and max(e) <= ap * X2 / N and GM <= 16 * th * X2 * np.abs(T).max() ** 2 / N ** 2
    ok = ok and Gp <= (4 + 2 * th) * X2 * np.ptp(f) ** 2 / N and Ls <= -4 * t * (x @ p ** 2) + 56 * X2 / N
    return err2, err3, ok, abs(form - t * t / beta)

def claims_2_3():
    print("Exact one-step expansion on random rational flags (claims 2 and 3)")
    rng = random.Random(20261224)
    for beta in (1, 2):
        for N, reps in ((2, 6), (3, 4), (4, 1)):
            a = b = c = d = True; w = False
            for _ in range(reps):
                s, r, bd, iso, wr = exact_case(N, beta, rng); a &= s; b &= r; c &= all(bd); d &= iso; w |= wr
            report(2, a and d and not w, f"beta {beta} N {N}: exponent formula exact on {reps} flags, random phase value rejected")
            report(3, b and c, f"beta {beta} N {N}: reflection equation exact, vector equations and all error bounds hold")

def claims_2_3_large():
    print("The same expansion in floating point for larger N (claims 2 and 3)"); rs = np.random.default_rng(8)
    for beta in (1, 2):
        for N in (8, 12, 16):
            e2, e3, ok, far = float_case(N, beta, rs)
            report(2, e2 < 1e-10, f"beta {beta} N {N}: exponent formula, deviation {e2:.1e}")
            report(3, e3 < 1e-10 and ok, f"beta {beta} N {N}: reflection equation, deviation {e3:.1e}, all error bounds hold")

# ------------------------------------------------------------------ claim 1: the lattice model
def wave(E, h1, h2, N, beta, M=mp):
    g = M.mpf(0) if beta == 1 else M.pi / (2 * N); out = []
    for n in range(N):
        th = g + 2 * M.pi * n / N
        re, im = 2 + 2 * h2 * M.cos(th), 2 * h2 * M.sin(th); rad = M.sqrt(re * re + im * im)
        de = M.atan(im / re); ka = M.acos((E - 2 * h1 * M.cos(th)) / rad)
        out.append((th, de + ka, de - ka, rad * M.sin(ka)))
    return out

def claim_1():
    print("Lattice transfer matrices (claim 1)")
    mp.mp.dps = 50; E, h1, h2 = mp.mpf("0.3137"), mp.mpf("0.4111"), mp.mpf("0.2345"); rng = random.Random(5)
    for beta in (1, 2):
        for N in (2, 3, 4, 5):
            W = wave(E, h1, h2, N, beta); g = mp.mpf(0) if beta == 1 else mp.pi / (2 * N); e = mp.expj(g)
            A = mp.eye(N); H = mp.zeros(N)
            for z in range(N):
                A[z, (z - 1) % N] += h2 / e; H[z, (z + 1) % N] += h1 * e; H[z, (z - 1) % N] += h1 / e
            lam = mp.mpf("0.37"); V = [mp.mpf(rng.uniform(-1.7, 1.7)) for _ in range(N)]
            Ai = A ** -1; tl = Ai * (E * mp.eye(N) - H - lam * mp.diag(V)); tr = -Ai * A.H
            T = mp.zeros(2 * N)
            for i in range(N):
                T[N + i, i] = 1
                for j in range(N): T[i, j] = tl[i, j]; T[i, N + j] = tr[i, j]
            Phi = mp.zeros(2 * N); K = mp.zeros(2 * N); U = mp.zeros(2 * N); S = mp.zeros(2 * N)
            chi = lambda n, z: mp.expj(2 * mp.pi * n * z / N) / mp.sqrt(N)
            for n in range(N):
                for s in (0, 1):
                    k = W[n][1 + s]; c = n + s * N; U[c, c] = mp.expj(k); S[c, c] = 1 - 2 * s
                    for z in range(N):
                        Phi[z, c] = chi(n, z) / mp.sqrt(W[n][3]); Phi[N + z, c] = Phi[z, c] * mp.expj(-k)
                    for m in range(N):
                        vh = sum(mp.conj(chi(n, z)) * V[z] * chi(m, z) for z in range(N)) / mp.sqrt(W[n][3] * W[m][3])
                        K[c, m] = K[c, m + N] = vh
            X = 1j * S * K; err = mp.norm(T * Phi - Phi * U * (mp.eye(2 * N) + lam * X), 1)
            nil = mp.norm(X * X, 1); bad = mp.norm(T * Phi - Phi * U * (mp.eye(2 * N) - lam * X), 1)
            # averaged covariance: brute force over all index quadruples against the noise list used in claims 2 and 3
            k = [W[n][1] for n in range(N)] + [W[n][2] for n in range(N)]; kf = [float(t) for t in k]
            x = [1 / W[n][3] for n in range(N)]; ok = True; lab = lambda a: a if a < N or beta == 2 else N + (-(a - N)) % N
            xf = [Fr(int(mp.nint(t * 10 ** 12)), 10 ** 12) for t in x]
            if beta == 1: xf = [xf[min(n, (N - n) % N)] for n in range(N)]
            cov = {}
            for var, Y in noises(N, beta, xf):
                nz = [(a, b, Y[a][b]) for a in range(2 * N) for b in range(2 * N) if not Y[a][b].zero()]
                for a, b, y in nz:
                    for c, d, z in nz: cov[a, b, c, d] = cov.get((a, b, c, d), O) + y * z * Q(var)
            cnt = 0
            for a in range(2 * N):
                for b in range(2 * N):
                    for c in range(2 * N):
                        for d in range(2 * N):
                            na, nb, nc, nd = (t % N for t in (a, b, c, d)); val = Fr(0)
                            ph = kf[a] - kf[b] + kf[c] - kf[d]; ph -= 2 * math.pi * round(ph / (2 * math.pi))
                            if (na - nb + nc - nd) % N == 0 and abs(ph) < 1e-10:
                                sg = (1 if a < N else -1) * (1 if c < N else -1)
                                # x_n enters through d_a d_b d_c d_d with d^2 = x, all surviving terms pair up
                                pr = float(xf[na] * xf[nb] * xf[nc] * xf[nd]) ** 0.5; val = -sg * pr / N; cnt += 1
                            y = cov.get((lab(a), lab(b), lab(c), lab(d)), O)
                            ok = ok and abs(float(y.a) - float(val)) < 1e-9 and y.b == 0
            report(1, err < mp.mpf(10) ** -40 and nil < mp.mpf(10) ** -40 and bad > 1e-3 and ok,
                   f"beta {beta} N {N}: T = U(1 + lam X), X^2 = 0 (residual {mp.nstr(err, 2)}), averaged covariance matches ({cnt} resonant index quadruples)")

# ------------------------------------------------------------------ claim 4: the limiting flow
def field(M, p, pp, x):
    N = len(x); t = x.mean(); X = x / N + M @ x; Xp = x / N + M.T @ x
    return (-2 * t * (x[:, None] + x[None]) * M + np.outer(X, Xp), -2 * t * x * p + (x @ p) * X, -2 * t * x * pp + (x @ pp) * Xp)
def flow(M, p, pp, x, s, dt):
    n = max(1, int(math.ceil(s / dt))); h = s / n; z = (M, p, pp)
    for _ in range(n):
        k1 = field(*z, x); k2 = field(*[a + h / 2 * b for a, b in zip(z, k1)], x); k3 = field(*[a + h / 2 * b for a, b in zip(z, k2)], x)
        k4 = field(*[a + h * b for a, b in zip(z, k3)], x)
        z = tuple(a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(z, k1, k2, k3, k4))
    return z
def coupling(N, rs):
    M = np.zeros((N, N)); w = rs.dirichlet(np.ones(4))
    for c in w: M[np.arange(N), rs.permutation(N)] += c / N
    return M

def claim_4():
    print("Contraction of the large-N flow and the constant (claim 4)")
    rs = np.random.default_rng(3)
    for N, spread in ((2, 1.0), (5, 2.0), (12, 1.5), (30, 0.7)):
        x = np.exp(spread * rs.uniform(-1, 1, N)); t = x.mean(); c = 2 * t * x.min(); dt = 0.02 / (t * x.max())
        a = (coupling(N, rs), rs.dirichlet(np.ones(N)), rs.dirichlet(np.ones(N))); b = (coupling(N, rs), rs.dirichlet(np.ones(N)), rs.dirichlet(np.ones(N)))
        d0 = np.abs(a[0] - b[0]).sum(); ok = True; s = 0.0
        for _ in range(4):
            a = flow(*a, x, 0.5 / c, dt); b = flow(*b, x, 0.5 / c, dt); s += 0.5 / c
            ok = ok and np.abs(a[0] - b[0]).sum() <= math.exp(-2 * c * s) * d0 * (1 + 1e-6) + 1e-12
        a = flow(*a, x, 30 / c, dt); qq = (x @ a[1]) * (x @ a[2]); D = x.mean() / (1 / x).mean()
        marg = abs(a[0].sum(0) - 1 / N).max() + abs(a[0].sum(1) - 1 / N).max(); res = max(np.abs(f).sum() for f in field(*a, x))
        wrong = abs(qq - t * t) > 1e-3 * t * t
        report(4, ok and abs(qq / D - 1) < 1e-9 and marg < 1e-10 and res < 1e-9 * t * t and wrong,
               f"N {N}: contraction rate holds, fixed point gives q q' = {qq:.10f}, 1/C = {D:.10f}, random phase value {t*t:.6f} rejected")

def variation_check():
    """first and second variation of q_s (formula in proof.md, Lemma 12) against central differences of the flow"""
    rs = np.random.default_rng(1); N = 5; x = np.exp(rs.uniform(-1, 1, N)); t = x.mean(); c = 2 * t * x.min(); D = x.max() - x.min()
    M = coupling(N, rs) / 2 + 0.5 / N ** 2; p = rs.dirichlet(np.ones(N)) / 2 + 0.5 / N
    dM = rs.normal(size=(N, N)); dM -= dM.mean(0); dM -= dM.mean(1)[:, None]; dM *= 0.002; dp = rs.normal(size=N); dp -= dp.mean(); dp *= 0.01
    S = 1.2 / c; n = 400; h = S / n; Z = [(M, p, p)]
    for _ in range(n): Z.append(flow(*Z[-1], x, h, h))
    def props(tr):
        P = [np.eye(N)]
        for i in range(n):
            X = [x / N + (z[0].T if tr else z[0]) @ x for z in Z[i:i + 2]]; g = -2 * t * np.diag(x) + np.outer((X[0] + X[1]) / 2, x)
            P.append(np.linalg.solve(np.eye(N) - h / 2 * g, (np.eye(N) + h / 2 * g) @ P[-1]))
        return P
    P, Pp = props(False), props(True); g0 = np.array([x @ a for a in P]); f0 = np.array([x @ a for a in Pp]); q = np.array([x @ z[1] for z in Z])
    trap = lambda a: h * (a.sum() - (a[0] + a[-1]) / 2) if len(a) > 1 else 0.0
    J = g0 @ dM @ f0.T; H = J[-1]
    dq = np.array([g0[u] @ dp + trap(q[:u + 1] * J[u, :u + 1]) for u in range(n + 1)])
    d2 = trap(2 * dq * H + q * np.array([trap(2 * H[:u + 1] * J[:u + 1, u]) for u in range(n + 1)]))
    F = [x @ flow(M + e * dM, p + e * dp, p, x, S, h)[1] for e in (1, 0, -1)]
    a1, a2 = (F[0] - F[2]) / 2, F[0] - 2 * F[1] + F[2]
    ok = abs(dq[-1] / a1 - 1) < 1e-3 and abs(d2 / a2 - 1) < 1e-3 and np.ptp(g0[-1]) <= D * math.exp(-c * S)
    report(4, ok, f"variation formulas: first {dq[-1]:.6e} against {a1:.6e}, second {d2:.6e} against {a2:.6e}")

# ------------------------------------------------------------------ claim 5: explicit bound, and the lattice product itself
def bound(xm, xp, tau, N, beta, sqrt=math.sqrt):
    """right side of the theorem: |c - 1/(beta C_{D,N})| <= bound"""
    th = 2 // beta; aM, ap = (6, 10) if beta == 1 else (0, 4); bM = sqrt(16 * th); bp = sqrt(4 + 2 * th)
    c = 2 * tau * xm; D = xp - xm; A = xp * D * (bp + bM * xp * D / (4 * c))
    k = xp ** 3 * D / c * (ap + aM * xp * D / (2 * c)) + A * A / (2 * c) + A * bM * xp ** 2 * D ** 2 / (4 * c * c) + bM ** 2 * xp ** 4 * D ** 4 / (16 * c ** 3)
    return (k / 2 if beta == 2 else k + 7 * xp ** 3 / tau) / N

def lattice(beta, N, lam, par, reps, burn, steps, seed):
    """products of the transfer matrices exactly as displayed in the question, QR of an (N-1, N) flag"""
    E, h1, h2 = par; rs = np.random.default_rng(seed); g = 0.0 if beta == 1 else math.pi / (2 * N); e = np.exp(1j * g)
    A = np.eye(N, dtype=complex); H = np.zeros((N, N), complex)
    for z in range(N): A[z, (z - 1) % N] += h2 / e; H[z, (z + 1) % N] += h1 * e; H[z, (z - 1) % N] += h1 / e
    Ai = np.linalg.inv(A); T0 = np.zeros((2 * N, 2 * N), complex); T0[:N, :N] = Ai @ (E * np.eye(N) - H); T0[:N, N:] = -Ai @ A.conj().T; T0[N:, :N] = np.eye(N)
    W = wave(E, h1, h2, N, beta, M=mp.fp); v = np.array([t[3] for t in W]); x = 1 / v
    Phi = np.zeros((2 * N, 2 * N), complex); zz = np.arange(N)
    for n in range(N):
        for s in (0, 1): Phi[:N, n + s * N] = np.exp(2j * np.pi * n * zz / N) / math.sqrt(N * v[n]); Phi[N:, n + s * N] = Phi[:N, n + s * N] * np.exp(-1j * W[n][1 + s])
    Pi = np.linalg.inv(Phi)
    G = np.linalg.qr(rs.normal(size=(reps, N, N)) + 1j * rs.normal(size=(reps, N, N)))[0]
    G2 = np.linalg.qr(rs.normal(size=(reps, N, N)) + 1j * rs.normal(size=(reps, N, N)))[0] if beta == 2 else G.conj()[:, (-zz) % N, :]
    B = np.concatenate([G, G2], 1) / math.sqrt(2); lg = np.zeros(reps); cv = np.zeros(reps); fl = np.zeros(reps); C0 = Pi @ T0 @ Phi; C1 = -Pi[:, :N] @ Ai
    for it in range(burn + steps):
        V = rs.uniform(-math.sqrt(3), math.sqrt(3), size=(reps, N))
        Bo = C0 @ B; dB = lam * (C1 @ (V[:, :, None] * (Phi[:N] @ B))); B = Bo + dB
        lin = (Bo[:, :, N - 1].conj() * dB[:, :, N - 1]).sum(1).real       # lam Re <psi, X psi>, mean zero given the past
        B, r = np.linalg.qr(B)
        if it >= burn:
            g_ = np.log(np.abs(r[:, N - 1, N - 1])); lg += g_; cv += g_ - lin; P = 2 * np.abs(B[:, :, N - 1]) ** 2; q = P[:, :N] @ x; qp = P[:, N:] @ x
            fl += q * qp / 2 if beta == 2 else q * qp - (P[:, :N] ** 2 @ x ** 2) / 2
    lg *= N / (lam ** 2 * steps); cv *= N / (lam ** 2 * steps); fl /= steps; se = lambda a: a.std(ddof=1) / math.sqrt(reps)
    return lg.mean(), se(lg), cv.mean(), se(cv), fl.mean(), se(fl), (cv - fl).mean(), se(cv - fl), x

def certified_K():
    """interval upper bound of K_beta for ALL N >= 2 at (0.3137, 0.4111, 0.2345), following Lemma 13 of proof.md"""
    iv = mp.iv; iv.dps = 25; E, h1, h2 = iv.mpf("0.3137"), iv.mpf("0.4111"), iv.mpf("0.2345")
    B = 8 * h2 + 4 * E * h1; W = lambda s: 4 + 4 * h2 ** 2 - E ** 2 + B * s - 4 * h1 ** 2 * s ** 2
    x = lambda beta, N, j: 1 / iv.sqrt(W(iv.cos((iv.mpf(0) if beta == 1 else iv.pi / (2 * N)) + 2 * iv.pi * j / N)))
    # enclosure test against 50 digits
    mp.mp.dps = 50; rng = random.Random(4); good = True
    for _ in range(200):
        beta, N = rng.choice((1, 2)), rng.randint(2, 500); j = rng.randrange(N); y = x(beta, N, j)
        th = (0 if beta == 1 else mp.pi / (2 * N)) + 2 * mp.pi * j / N; e_, a, b = mp.mpf("0.3137"), mp.mpf("0.4111"), mp.mpf("0.2345")
        z = 1 / mp.sqrt(4 + 8 * b * mp.cos(th) + 4 * b * b - (e_ - 2 * a * mp.cos(th)) ** 2); good = good and mp.mpf(y.a) <= z <= mp.mpf(y.b)
    Wm = W(iv.mpf(-1)); eps = iv.mpf("0.137"); vertex = B / (8 * h1 ** 2)
    good = good and Wm.b < W(iv.mpf(1)).a and vertex.a > 1 and (B * eps + 4 * h1 ** 2 * eps * (2 + eps)).b <= (Wm / 2).a
    err = lambda N: 2 * iv.sqrt(2 / Wm) / ((1 + eps) ** N - 1); xp, xm = 1 / iv.sqrt(Wm), 1 / iv.sqrt(W(iv.mpf(1)))
    N0 = 100; tail = sum((x(1, 400, j) for j in range(400)), iv.mpf(0)) / 400 - err(400) - err(N0 + 1); out = []
    for beta in (1, 2):
        best = bound(xm, xp, tail, 1, beta, iv.sqrt).b
        for N in range(2, N0 + 1):
            v = [x(beta, N, j) for j in range(N)]; lo = iv.mpf(min(t.a for t in v)); hi = iv.mpf(max(t.b for t in v))
            best = max(best, bound(lo, hi, sum(v, iv.mpf(0)) / N, 1, beta, iv.sqrt).b)
        out.append(best)
    return good, out

def claim_5():
    print("The bound of the theorem and the lattice product (claim 5)")
    par = (0.3137, 0.4111, 0.2345)
    for beta in (1, 2):
        for N, reps, steps in ((4, 300, 6000), (8, 200, 6000)):
            lg, sl, cv, sc, fl, sf, df, sd, x = lattice(beta, N, 0.12, par, reps, 2500, steps, 100 * beta + N)
            D = x.mean() / (1 / x).mean() / beta; b = bound(x.min(), x.max(), x.mean(), N, beta)
            lo = x.min() ** 2 / 2; hi = x.max() ** 2 / beta
            ok = abs(lg - fl) < 4.5 * math.hypot(sl, sf) and abs(df) < 4.5 * sd and sd < 0.02 * fl and lo <= fl <= hi and abs(fl - D) <= b
            report(5, ok, f"beta {beta} N {N} lam 0.12: growth rate {lg:.4f} +- {sl:.4f}, with the mean-zero term removed {cv:.4f} +- {sc:.4f}, flag formula {fl:.4f} +- {sf:.4f}, difference {df:.4f} +- {sd:.4f}, Drude {D:.4f}, proved bound on the gap {b:.3f}")
    # wide spread of velocities, larger N, limits agree with the integral
    for E, h1, h2 in (par, (0.05, 0.02, 0.01), (0.5, 0.5, 0.2)):
        f = lambda th: math.sqrt(4 + 8 * h2 * math.cos(th) + 4 * h2 ** 2 - (E - 2 * h1 * math.cos(th)) ** 2)
        g = [f(2 * math.pi * j / 4096) for j in range(4096)]; CD = sum(g) / sum(1 / t for t in g); ok = True; row = []
        for beta in (1, 2):
            for N in (10 ** 3, 10 ** 5, 10 ** 7):
                M = min(N, 4096); v = [f((0 if beta == 1 else math.pi / (2 * M)) + 2 * math.pi * j / M) for j in range(M)]; x = [1 / t for t in v]
                gap = abs(sum(x) / sum(v) - 1 / CD) / beta + bound(min(x), max(x), sum(x) / M, N, beta); row.append(gap)
        ok = row[2] < 1e-3 and row[5] < 1e-3 and row[0] > row[1] > row[2]
        report(5, ok, f"(E,h1,h2) = {(E, h1, h2)}: 1/C_D = {1/CD:.6f}, gap to the limit at N = 10^7 at most {row[2]:.1e} (beta 1), {row[5]:.1e} (beta 2)")
    good, (K1, K2) = certified_K()
    report(5, good and K1 < mp.mpf("38.2") and K2 < mp.mpf("5.9"), f"interval arithmetic, all N >= 2 at {par}: K_1 <= {mp.nstr(mp.mpf(K1), 8)} < 38.2, K_2 <= {mp.nstr(mp.mpf(K2), 8)} < 5.9")
    report(5, 38.2 / 126 < 0.30544 and 5.9 / 39 < 0.30544 / 2, "K_1/N is below the limit value from N = 126 on, K_2/N from N = 39 on")

# ------------------------------------------------------------------ claim 6: non-degeneracy
def nd_gap(par, N, beta):
    """smallest distance to 2 pi Z of a signed four-term sum that is not an allowed relation, and the count of zero sums"""
    W = wave(*par, N, beta, M=mp.fp); k = [W[n][1] for n in range(N)] + [W[n][2] for n in range(N)]; tw = 2 * math.pi
    items = [(s, i) for s in (1, -1) for i in range(2 * N)]
    bar = lambda i: (-i) % N + (N if i < N else 0)
    def allowed(q):
        cnt = {}
        for s, i in q: cnt[i] = cnt.get(i, 0) + s
        if all(v == 0 for v in cnt.values()): return True
        return beta == 1 and all(cnt.get(i, 0) == cnt.get(bar(i), 0) for i in range(2 * N))
    prs = [((s * k[i] + t * k[j]) % tw, (s, i), (t, j)) for a, (s, i) in enumerate(items) for (t, j) in items[a:]]
    vals = np.array([p[0] for p in prs]); order = np.argsort(vals); sv = vals[order]; best = 9.0; zero = 0
    for idx, (val, a, b) in enumerate(prs):
        tgt = (-val) % tw
        for shift in (0, tw, -tw):
            lo = np.searchsorted(sv, tgt + shift - 1e-3); hi = np.searchsorted(sv, tgt + shift + 1e-3)
            for j in range(lo, hi):
                o = prs[order[j]]; d = abs(sv[j] - tgt - shift)
                if allowed((a, b, o[1], o[2])):
                    zero += 1
                    if d > 1e-11: return -1.0, zero
                else: best = min(best, d)
    return best, zero

def claim_6():
    print("Non-degeneracy (claim 6)")
    par = (0.3137, 0.4111, 0.2345)
    for beta in (1, 2):
        g = [nd_gap(par, N, beta) for N in range(2, 9)]
        report(6, all(a > 1e-9 for a, _ in g), f"beta {beta}: no forbidden relation at {par} for N = 2..8, smallest gap {min(a for a, _ in g):.2e}")
    report(6, all((1 + 4 * n + 1 + 4 * m) % (4 * N) for N in range(2, 80) for n in range(N) for m in range(n, N)), "beta 2: no two angles are opposite, N = 2..79 (integers)")
    for N in (6,):
        report(6, nd_gap((0.5, 0.5, 0.2), N, 1)[0] < 1e-12, "negative control: (1/2,1/2,1/5) has a forbidden relation at beta 1, N 6")

if __name__ == "__main__":
    claim_1(); claims_2_3(); claims_2_3_large(); claim_4(); variation_check(); claim_5(); claim_6()
    names = {1: "weak-disorder reduction: T = U exp(lam X), X^2 = 0, averaged covariance",
             2: "exponent formula on isotropic flags, both classes (exact)",
             3: "closed equations with O(1/N) errors, both classes (exact)",
             4: "contraction on couplings, unique fixed point, q q' = 1/C_{D,N}",
             5: "explicit bound K/N, lattice products consistent with it",
             6: "non-degeneracy off a null set, checked at one triple, control fails as it must"}
    for n in sorted(names): print(f"CLAIM {n}: {'PASS' if RESULTS.get(n) else 'FAIL'}  {names[n]}")
    print(f"time {time.time() - T0:.0f} s"); sys.exit(0 if all(RESULTS.get(n) for n in names) else 1)
