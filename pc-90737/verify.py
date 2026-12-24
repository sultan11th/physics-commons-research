#!/usr/bin/env python3
"""Checker for: condensation of 3D hard-core lattice bosons at every filling and low temperature.
Run as  python3 -I verify.py  from inside this folder. Needs numpy and mpmath. One core, under one minute.
Claims 4 to 6 are parts of the proof (exact rationals and outward-rounded floats).
Claims 1 to 3 are proved in proof.md. Here claim 1 is checked exactly and claims 2, 3 are tested by exact diagonalization
in one and two dimensions, and on the 3 x 3 x 3 torus for dilute states."""
import json, sys, time, random, itertools
from fractions import Fraction as Q
from math import isqrt
import numpy as np
import mpmath as mp

T0 = time.time(); RES = {}
def dec(q, n, up):                                   # decimal string of a rational, rounded up or down to n places
    k = -((-q.numerator * 10 ** n) // q.denominator) if up else (q.numerator * 10 ** n) // q.denominator
    return f"{k // 10 ** n}.{k % 10 ** n:0{n}d}"
def report(n, ok, text):
    RES[n] = bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'} {text}", flush=True)
def control(ok, text):
    RES['control ' + text] = bool(ok); print(f"  control {'ok' if ok else 'BROKEN'}: {text}", flush=True)

# ---------------------------------------------------------------- claim 1: folding, exact Gaussian integers
def claim1():
    # copy basis 00,10,01,11 (first digit = copy 1). Columns: e, sqrt2 c, sqrt2 s, d
    b1 = np.zeros((4, 4), complex); b1[0, 1] = 1; b1[2, 3] = 1
    b2 = np.zeros((4, 4), complex); b2[0, 2] = 1; b2[1, 3] = 1
    U = np.array([[1, 0, 0, 0], [0, 1, 1j, 0], [0, 1, -1j, 0], [0, 0, 0, 1]], complex)
    nrm = np.diag([1, 2, 2, 1])                      # U^* U
    ok = np.array_equal(U.conj().T @ U, nrm)
    # with u = U N^{-1/2}: u^* A u = N^{-1/2} (U^* A U) N^{-1/2}. Entries e-c, c-d carry one factor sqrt2.
    A, B = U.conj().T @ (b1 + b2) @ U, U.conj().T @ (b1 - b2) @ U
    Pc = np.zeros((4, 4)); Pc[0, 1] = Pc[1, 3] = 1
    Ps = np.zeros((4, 4)); Ps[0, 2] = Ps[2, 3] = 1
    ok &= np.array_equal(A, 2 * Pc) and np.array_equal(B, 2j * Ps)      # so b1+b2 = sqrt2 Pc, b1-b2 = i sqrt2 Ps
    n1, n2 = b1.conj().T @ b1, b2.conj().T @ b2
    ok &= np.array_equal(U.conj().T @ (n1 + n2) @ U, np.diag([0, 2, 2, 2]))   # diagonal, eigenvalues 0,1,1,2
    E, I = U.conj().T @ (n1 - n2) @ U, U.conj().T @ (1j * (b1.conj().T @ b2 - b2.conj().T @ b1)) @ U
    for sg in (1, -1):                               # I_x I_y +- (n1-n2)_x (n1-n2)_y is entrywise nonnegative
        K = np.kron(I, I) + sg * np.kron(E, E); ok &= np.all(K.imag == 0) and np.all(K.real >= 0)
    bad = np.kron(E, E); control(not np.all(bad.real >= 0), "the product of density differences alone is not entrywise nonnegative")
    return ok

# ---------------------------------------------------------------- claims 2, 3: exact diagonalization on small tori
class Torus:
    def __init__(s, dims):
        s.dims, s.d = dims, len(dims); s.sites = list(itertools.product(*map(range, dims))); s.V = len(s.sites)
        idx = {x: i for i, x in enumerate(s.sites)}; n = s.V; N = 1 << n; st = np.arange(N)
        s.nb = [[idx[tuple((x[c] + (c == a)) % dims[c] for c in range(s.d))] for x in s.sites] for a in range(s.d)]
        s.b = []
        for i in range(n):
            m = np.zeros((N, N)); o = st[(st >> i) & 1 == 1]; m[o ^ (1 << i), o] = 1; s.b.append(m)
        s.num = np.array([(st >> i) & 1 for i in range(n)], float); s.K = np.zeros((N, N))
        for a in range(s.d):
            for i in range(n):
                h = s.b[i].T @ s.b[s.nb[a][i]]; s.K -= h + h.T
        s.mom = np.array([[2 * np.pi * k / L for k, L in zip(kk, dims)] for kk in itertools.product(*map(range, dims))])
        s.pos = np.array(s.sites, float); s.w = (np.sin(s.mom) ** 2).sum(1); s.gam = np.cos(s.mom).mean(1)
    def solve(s, u):
        s.u = u; e, W = np.linalg.eigh(s.K + np.diag(u * s.num.sum(0))); s.e = e - e[0]; s.W = W
        s.B2 = []                                    # |<m|b_p|n>|^2
        wb = [W.T @ b @ W for b in s.b]
        for p in s.mom:
            ph = np.exp(1j * s.pos @ p) / np.sqrt(s.V); s.B2.append(np.abs(sum(c * m for c, m in zip(ph, wb))) ** 2)
    def state(s, beta):
        P = np.exp(-beta * s.e); P /= P.sum(); E = s.e; o = {}
        dE = E[None, :] - E[:, None]                 # E_n - E_m
        a = np.array([(P[None, :] * X).sum() for X in s.B2]); c = np.array([(P[:, None] * X).sum() for X in s.B2])
        em = np.array([-(P[None, :] * dE * X).sum() for X in s.B2]); ep = np.array([(P[:, None] * dE * X).sum() for X in s.B2])
        R = s.W @ np.diag(P) @ s.W.T; rho = float(np.diag(R) @ s.num[0]); j = s.nb[0][0]
        G = float(np.sum(R * (s.b[0].T @ s.b[j]).T)); z = float(np.diag(R) @ ((1 - 2 * s.num[0]) * (1 - 2 * s.num[j])))
        # integral over [0,beta] of g_p(s) h_p(s), h_p(s)=g_p(beta-s), by Gauss-Legendre on pieces
        x, wt = np.polynomial.legendre.leggauss(24); ts = np.concatenate([(k + (x + 1) / 2) * beta / 4 for k in range(4)]); tw = np.tile(wt * beta / 8, 4)
        Zl = np.exp(-beta * E).sum(); L = np.exp(-np.outer(ts, E)); Lb = np.exp(-np.outer(beta - ts, E))
        I = np.array([(tw * np.einsum('tm,mn,tn->t', L, X, Lb) / Zl * np.einsum('tm,mn,tn->t', Lb, X, L) / Zl).sum() for X in s.B2])
        return dict(a=a, c=c, em=em, ep=ep, rho=rho, G=G, z=z, I=I, tau=1 / beta)
def theta_plus(ka, g): return np.maximum(1 - ka * (1 - g), 0)
def claims23():
    ok2 = ok3 = True; worst = [0, 0, 0]; wrong = False; n = 0; rng = random.Random(7)
    for dims in ((5,), (6,), (7,), (3, 3)):
        t = Torus(dims); d = t.d; V = t.V
        for u in (0., 1.1 * d, 1.8 * d):
            t.solve(u)
            for beta in (.3, 1., 3., 12.):
                o = t.state(beta); a, c, G, rho, z, tau = o['a'], o['c'], o['G'], o['rho'], o['z'], o['tau']; D = 1 - 2 * rho; n += 1; tol = 1e-9
                for al in range(d):
                    lhs = (np.sin(t.mom[:, al]) ** 2 * o['I']).mean(); worst[0] = max(worst[0], lhs / (G / 2)); wrong |= lhs > G / 4 * (1 + 1e-6)
                M = 4 * d * G + u * D - 2 * d * z * t.gam
                lhs = (t.w * a * a * (a + D) / (M + 2 * a * tau)).mean(); worst[1] = max(worst[1], lhs / (d * G / 4))
                ok2 &= worst[0] <= 1 + tol and worst[1] <= 1 + tol
                l2 = np.log(2); dh = G - rho * (1 - rho) + tau * l2 / (2 * d); Gh = rho * (1 - rho) + dh
                ok3 &= np.allclose(c, a + D, atol=tol) and np.allclose(o['em'] + o['ep'], M, atol=1e-8) and abs((t.gam * a).mean() - G) < tol
                ok3 &= abs(z - D * D) <= 4 * G * G + tol and o['ep'].min() >= -tol and G <= rho + tol and dh >= -tol and D >= -tol
                ok3 &= (u - 2 * d * D) ** 2 <= 16 * d * d * dh + 1e-8 and np.all(a <= a[0] + tol)
                Mh = 2 * d * D * D * (1 - t.gam) + 4 * d * Gh + 4 * d * D * np.sqrt(max(dh, 0)) + 8 * d * Gh ** 2 * np.abs(t.gam)
                ok3 &= np.all(M <= Mh + 1e-8)
                Z = t.w < 1e-12
                for _ in range(20):                  # the main finite-volume inequality with random multipliers
                    ka, la = rng.uniform(0, 4), np.exp(rng.uniform(-3, 1)); th = theta_plus(ka, t.gam)
                    q = th[~Z] * Mh[~Z] / (la * t.w[~Z]); x = q / (D + np.sqrt(D * D + 3 * q) + 1e-300)
                    s0 = th[~Z] * x - la * t.w[~Z] / Mh[~Z] * x * x * (x + D)
                    F = (s0 + tau * th[~Z] ** 2 / (2 * la * t.w[~Z])).sum() / V + ka * (rho - G) + d * la * G / 4
                    ok3 &= th[Z].sum() * a[0] / V >= rho - F - tol
    control(wrong, "the infrared bound with G/4 in place of G/2 is violated")
    return ok2, ok3, worst, n

def trace_comparison():
    """Direct test of the comparison in Lemma 2 on two copies of a ring: Tr exp(-beta H_theta) <= Tr exp(-beta H),
    and its second derivative against the single-copy functions g, h."""
    ok = True; big = 0.; dev = 0.
    for n in (3, 4):
        t = Torus((n,)); one = np.eye(1 << n); hop = [(t.b[i], t.b[t.nb[0][i]]) for i in range(n)]
        T = sum(np.kron(x.T @ y, one) + np.kron(one, x.T @ y) for x, y in hop); T = T + T.T
        X = sum(np.kron(x.T, y) + np.kron(y, x.T) for x, y in hop); X = X - X.T
        num = t.num.sum(0); diag = np.add.outer(num, num).ravel()
        for u in (0., .7):
            t.solve(u)
            for beta in (.5, 2.):
                Z = lambda th, sg=1: np.exp(-beta * np.linalg.eigvalsh(sg * -(np.cos(th) * T + 1j * np.sin(th) * X) + np.diag(u * diag))).sum()
                Z0 = Z(0.); big = max(big, max(Z(th) / Z0 for th in (.01, .3, 1., 2., np.pi))); o = t.state(beta)
                pred = beta * (8 * (np.sin(t.mom[:, 0]) ** 2 * o['I']).sum() - 4 * n * o['G'])     # Z''(0)/Z(0) in the proof
                dev = max(dev, abs((Z(1e-3) + Z(-1e-3) - 2 * Z0) / 1e-6 / Z0 - pred) / abs(pred))
                if n == 3 and u == 0 and beta == 2: frus = Z(np.pi / 3, -1) > Z(0., -1) * (1 + 1e-6)
    ok = big <= 1 + 1e-12 and dev < 1e-3
    control(frus, "with the opposite sign of the hopping on a triangle the trace comparison fails")
    return ok, big, dev

def cubic_torus():
    """3 x 3 x 3 torus, all sectors with at most 3 particles, at chemical potentials where 4 or more particles have
    negligible weight. Lemmas 2 to 5 hold for every real u with rho <= 1/2. The truncation error is proportional to the
    weight p3 of the 3-particle sector, which must be below 2e-6 here. The tolerance is 1e-4."""
    sites = list(itertools.product(range(3), repeat=3)); ix = {x: i for i, x in enumerate(sites)}; V = 27
    nb = [[ix[tuple((x[c] + s * (c == a)) % 3 for c in range(3))] for a in range(3) for s in (1, -1)] for x in sites]
    sec = [list(itertools.combinations(range(V), n)) for n in range(4)]; pos = [{c: i for i, c in enumerate(q)} for q in sec]; eig = []
    for n in range(4):
        H = np.zeros((len(sec[n]),) * 2)
        for c, i in pos[n].items():
            for x in c:
                for y in nb[x]:
                    if y not in c: H[pos[n][tuple(sorted(set(c) - {x} | {y}))], i] -= 1
        eig.append(np.linalg.eigh(H))
    kvec = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)]; mult = np.array([1, 6, 12, 8]) / 27     # momentum classes
    w = np.array([.75 * sum(k) for k in kvec]); gam = np.array([1 - .5 * sum(k) for k in kvec]); X = []
    for k in kvec:
        ph = np.exp(2j * np.pi * (np.array(sites) @ np.array(k)) / 3) / np.sqrt(V); X.append([])
        for n in (1, 2, 3):
            B = np.zeros((len(sec[n - 1]), len(sec[n])), complex)
            for c, i in pos[n].items():
                for x in c: B[pos[n - 1][tuple(y for y in c if y != x)], i] = ph[x]
            W0, W1 = eig[n - 1][1], eig[n][1]; X[-1].append(((W0.T @ B.real) @ W1) ** 2 + ((W0.T @ B.imag) @ W1) ** 2)
    ok = True; ratio = [0., 0.]; rng = random.Random(11); xg, wg = np.polynomial.legendre.leggauss(40); p3 = 0.
    for beta, u in ((.05, 160.), (.3, 26.), (.6, 14.), (1., 11.), (3., 7.6)):
        E = [e + u * n for n, (e, _) in enumerate(eig)]; Z = sum(np.exp(-beta * e).sum() for e in E); P = [np.exp(-beta * e) / Z for e in E]
        p3 = max(p3, P[3].sum()); tau = 1 / beta; a = []; c = []; M2 = []; I = []
        for q in X:
            a.append(sum((q[n] @ P[n + 1]).sum() for n in range(3))); c.append(sum((P[n] @ q[n]).sum() for n in range(3)))
            dE = [E[n + 1][None, :] - E[n][:, None] for n in range(3)]
            M2.append(sum(-(q[n] * dE[n] @ P[n + 1]).sum() + (P[n] @ (q[n] * dE[n])).sum() for n in range(3)))
            f = lambda s: sum(np.exp(-s * E[n]) @ q[n] @ np.exp(-(beta - s) * E[n + 1]) for n in range(3)) / Z
            I.append(sum(wt * beta / 2 * f((x + 1) * beta / 2) * f(beta - (x + 1) * beta / 2) for x, wt in zip(xg, wg)))
        a, c, M2, I = map(np.array, (a, c, M2, I)); rho = (mult * a).sum(); G = (mult * gam * a).sum(); D = 1 - 2 * rho; nn = 0.
        for n in (2, 3):
            d = (eig[n][1] ** 2) @ P[n]; nn += sum(v * sum(y in s for x in s for y in nb[x]) for s, v in zip(sec[n], d)) / (6 * V)
        z = 1 - 4 * rho + 4 * nn; M = 12 * G + u * D - 6 * z * gam; tol = 1e-4
        ratio[0] = max(ratio[0], (mult * w * I).sum() / (1.5 * G)); ratio[1] = max(ratio[1], (mult * w * a * a * (a + D) / (M + 2 * a * tau)).sum() / (.75 * G))
        ok &= max(ratio) <= 1 + tol and np.allclose(c, a + D, atol=tol) and np.allclose(M2, M, rtol=tol) and abs(nn - rho ** 2) <= G * G * (1 + tol)
        ok &= 0 < G <= rho and np.all(a <= a[0] * (1 + 1e-12))
        for _ in range(100):                         # Lemma 7 with M itself in place of its upper bound
            ka, la = rng.uniform(0, 4), np.exp(rng.uniform(-3, 1)); th = theta_plus(ka, gam)[1:]; q = th * M[1:] / (la * w[1:])
            x = q / (D + np.sqrt(D * D + 3 * q)); s0 = th * x - la * w[1:] / M[1:] * x * x * (x + D)
            ok &= a[0] / V >= rho - (mult[1:] * (s0 + tau * th ** 2 / (2 * la * w[1:]))).sum() - ka * (rho - G) - .75 * la * G - tol * rho
    return ok and p3 < 2e-6, ratio, p3

# ---------------------------------------------------------------- outward rounding tools
S = 10 ** 40
PI_LO = Q(31415926535897932384626433832795028841971, 10 ** 40); PI_HI = PI_LO + Q(1, 10 ** 40)
LOG2_HI = Q(69314718056, 10 ** 11)
def U(x): return np.nextafter(x, np.inf)
def L(x): return np.nextafter(x, -np.inf)
def f_hi(q):
    f = float(q)
    while Q(f) < q: f = float(U(f))
    return f
def f_lo(q): return -f_hi(-q)
def fl(q): return Q((q.numerator * S) // q.denominator, S)          # round down to 40 decimals
def cl(q): return -fl(-q)
def cos_small(t, upper):                             # cos(pi t) for 0<t<1/2, alternating Taylor series, remainder below 1e-28
    y = fl((PI_LO * t) ** 2) if upper else cl((PI_HI * t) ** 2)
    s, term = Q(1), Q(1)
    for k in range(1, 20): term = fl(term * y / ((2 * k - 1) * (2 * k))); s += (-1) ** k * term
    return s + Q(1, 10 ** 28) if upper else s - Q(1, 10 ** 28)
def cos_pi(t):
    if t > Q(1, 2): lo, hi = cos_pi(1 - t); return -hi, -lo
    if t == Q(1, 2): return Q(0), Q(0)
    if t == 0: return Q(1), Q(1)
    return cos_small(t, False), min(Q(1), cos_small(t, True))
def sq_hi(q): return Q(isqrt((q.numerator * S * S) // q.denominator) + 1, S)
def sq_lo(q): return Q(isqrt((q.numerator * S * S) // q.denominator), S)

def sup_hi(th, r, D):
    """Upper bound of sup_{a>=0} th*a - r*a^2*(a+D), arrays th>=0, r>0, number D>=0.
    For b>=0 convexity gives r a^3 >= r(3b^2 a-2b^3), r D a^2 >= r D(2ab-b^2). If 3rb^2+2rDb >= th then the sup is <= 2rb^3+rDb^2."""
    q = th / r; b = np.where(th > 0, q / (D + np.sqrt(D * D + 3 * q) + 1e-300), 0.) * (1 + 1e-12)
    slope = L(b * L(r * L(L(3 * b) + 2 * D)))        # lower bound of 3rb^2+2rDb (2*D is exact)
    if not np.all((slope >= th) | (th == 0)):   # th = 0: b = 0 and the sup is 0
        raise ArithmeticError("tangent point too small")
    return U(U(b * b) * U(r * U(U(2 * b) + D)))

def cell_bound(cell, t):
    """Upper bound of F/rho and lower bound of (1-F/rho)/Theta on rho in [r0,r1], f in [f0,f1], tau <= t rho^2."""
    r0, r1, f0, f1, ka, la, N = cell
    if not (0 < r0 < r1 <= Q(1, 2) and 0 <= f0 < f1 and ka > 0 and la > 0 and N >= 4): raise ValueError("bad cell")
    Dhi, Dlo, G = 1 - 2 * r0, 1 - 2 * r1, r1 * (1 - r1) + f1 * r1 * r1
    m0, m1, m2 = f_hi(6 * Dhi ** 2), f_hi(12 * G + 12 * Dhi * r1 * sq_hi(f1)), f_hi(24 * G * G)
    box = Q(1)                                       # theta_+ vanishes when one coordinate p_i >= pi*box
    if 3 / ka < 2:
        box = next(Q(n, 256) for n in range(1, 257) if n == 256 or cos_pi(Q(n, 256))[1] <= 1 - 3 / ka)
    h = box / N; c = [cos_pi(h * i) for i in range(N + 1)]
    chi = np.array([f_hi(x[1]) for x in c]); clo = np.array([f_lo(x[0]) for x in c])
    s2 = [max(Q(0), 1 - max(x[0] ** 2, x[1] ** 2)) for x in c]
    s2lo = np.array([f_lo(min(s2[i], s2[i + 1])) for i in range(N)])   # sin is concave on [0,pi]
    if min(s2lo) < 0: raise ArithmeticError
    klo, llo, Df = f_lo(ka), f_lo(la), f_lo(Dlo); I = J = Q(0)
    sinh = sq_lo(1 - max(x * x for x in c[1])); ratio = PI_HI * h / sinh       # sup of x/sin x on (0, pi h]
    kI = f_hi(Q(38491, 100000) * Q(3, 4) * h * h * ratio / h ** 3); kJ = f_hi(Q(86603, 50000) * h / (2 * PI_LO) * ratio ** 2 / h ** 3)
    jj, kk = np.triu_indices(N)
    for i in range(N):                               # cells i <= j <= k with multiplicity
        m = jj >= i; j, k = jj[m], kk[m]
        mult = np.where((j == i) & (k == i), 1., np.where((j == i) | (j == k), 3., 6.))
        gu = np.minimum(U(U(U(chi[i] + chi[j]) + chi[k]) / 3), 1.); gl = L(L(L(clo[i + 1] + clo[j + 1]) + clo[k + 1]) / 3)
        th = np.maximum(U(1 - np.maximum(L(klo * np.maximum(L(1 - gu), 0)), 0)), 0)
        p = th > 0; j, k, mult, gu, gl, th = (x[p] for x in (j, k, mult, gu, gl, th))
        if len(j) == 0: continue
        Mg = lambda g: U(U(U(m0 * np.maximum(U(1 - g), 0)) + m1) + U(m2 * np.abs(g)))          # convex in gamma: maximum at an end
        M = np.maximum(Mg(gu), Mg(gl)); w = L(L(s2lo[i] + s2lo[j]) + s2lo[k])
        ends = lambda x: (x == 0) | (x == N - 1)
        cor = (s2lo[i] == 0) & (s2lo[j] == 0) & (s2lo[k] == 0)
        if not np.all(~cor | (ends(i) & ends(j) & ends(k))) or not np.all(w[~cor] > 0): raise ArithmeticError
        vI, vJ, r = np.empty(len(j)), np.empty(len(j)), ~cor
        vI[r] = sup_hi(th[r], L(L(llo * w[r]) / M[r]), Df); vJ[r] = U(U(th[r] * th[r]) / w[r])
        vI[cor] = U(kI * U(U(th[cor] * U(np.sqrt(th[cor]))) * U(np.sqrt(U(M[cor] / llo))))); vJ[cor] = U(kJ * U(th[cor] * th[cor]))
        grow = 1 + Q(len(j) + 2, 2 ** 52)            # relative error of a float sum of len(j) nonnegative terms
        I += Q(float(np.sum(U(vI * mult)))) * grow; J += Q(float(np.sum(U(vJ * mult)))) * grow
    I *= h ** 3; J *= h ** 3; pos = lambda x: max(Q(0), x)
    F = I / r0 + ka * r1 * pos(1 - f0) + ka * t * r1 * LOG2_HI / 6 + t * r1 * J / (2 * la)
    F += Q(3, 4) * la * max(1 - r0 * (1 - f1), 1 - r1 * (1 - f1))              # G <= rho(1-rho(1-f))
    Th = 1 + 3 * pos(1 - Q(2, 3) * ka) + 3 * pos(1 - Q(4, 3) * ka) + pos(1 - 2 * ka)
    return F, (1 - F) / Th
def coverage(cells, rmin, fmax):
    strips = {}
    for c in cells: strips.setdefault((c[0], c[1]), []).append((c[2], c[3]))
    edge = Q(1, 2)
    for (r0, r1), fs in sorted(strips.items(), key=lambda x: -x[0][1]):
        if r1 != edge: return False
        edge = r0; g = Q(0)
        for f0, f1 in sorted(fs):
            if f0 != g: return False
            g = f1
        if g < fmax: return False
    return edge <= rmin

def selftest():
    mp.mp.dps = 50; rng = random.Random(3); ok = True
    for t in [Q(1, 10 ** 6), Q(499999, 10 ** 6), Q(500001, 10 ** 6), Q(1)] + [Q(rng.randrange(1, 10 ** 6), 10 ** 6) for _ in range(400)]:
        lo, hi = cos_pi(t); v = mp.cos(mp.pi * t.numerator / t.denominator); f = lambda q: mp.mpf(q.numerator) / q.denominator
        ok &= f(lo) <= v <= f(hi) and hi - lo < Q(1, 10 ** 20)
    ok &= mp.mpf(PI_LO.numerator) / PI_LO.denominator < mp.pi < mp.mpf(PI_HI.numerator) / PI_HI.denominator and mp.log(2) < mp.mpf(69314718056) / 10 ** 11
    ok &= mp.mpf(38491) / 100000 > 2 / (3 * mp.sqrt(3)) and mp.mpf(86603) / 50000 > mp.sqrt(3)
    for _ in range(1500):
        th, r, D = rng.choice([0., 1e-15, rng.random()]), 10 ** rng.uniform(-9, 6), rng.choice([0., 1., 1e-9, rng.random()])
        v = float(sup_hi(np.array([th]), np.array([r]), D)[0]); q = mp.mpf(th) / mp.mpf(r); a = q / (D + mp.sqrt(mp.mpf(D) ** 2 + 3 * q)) if th else mp.mpf(0)
        e = th * a - mp.mpf(r) * a * a * (a + D); ok &= e <= v <= e * (1 + mp.mpf(10) ** -10) + mp.mpf(10) ** -300
    return ok

# ---------------------------------------------------------------- claim 4: small filling, exact rationals
def claim4(rho1=Q(1, 200), t=Q(1, 10)):
    """kappa = 1/(4 rho), lambda = 1/4. Constants of Lemma 8 at rho = rho1 (each is monotone in rho)."""
    eta = 4 * rho1; ok = 3 * eta <= Q(6, 100)
    P2 = Q(1213, 10000)                              # p_i^2 <= P2 on the support: 1-x^2/2+x^4/24 >= cos x at x^2=P2
    ok &= 1 - P2 / 2 + P2 ** 2 / 24 <= 1 - 3 * eta
    q = Q(1, 2) * (1 - P2 / 12); R2 = 3 * eta / q    # 1-cos x >= q x^2, |p|^2 <= R2 on the support
    wq = (2 - 3 * eta) * q                           # w >= wq |p|^2
    g = 1 + rho1 / 50; D = 1 - 2 * rho1               # Ghat <= g*rho because delta <= 1.02 rho^2
    M = 24 + 12 * g + 12 * Q(101, 100) + 24 * rho1 * g * g      # Mhat <= M*rho, sqrt(1.02) <= 1.01
    pi2 = PI_LO ** 2; rad = Q(8, 15) * sq_hi(R2) / (2 * pi2)
    I = M / (4 * Q(1, 4) * D * wq) * rad             # avg s_0 / rho
    J = rad / wq
    F = I + Q(1, 4) + Q(1, 4) * t * LOG2_HI / 6 + Q(3, 16) * g + t * rho1 * J * 2
    return ok and F <= Q(49, 50), F

def main():
    ok = selftest(); RES['selftest'] = ok; print("enclosure self-test against mpmath (50 digits):", "ok" if ok else "FAILED", flush=True)
    report(1, claim1(), "folding identities and entrywise signs (exact)")
    o2, o3, worst, n = claims23(); tc, big, dev = trace_comparison(); o3d, r3, p3 = cubic_torus()
    report(2, o2 and tc and o3d, f"thermal infrared bound and its occupation form, tested on {n} small Gibbs states, largest ratios {worst[0]:.6f} and {worst[1]:.4f}")
    print(f"  trace comparison on two copies of rings: largest Z(theta)/Z(0) {big:.9f}, relative error of the second derivative {dev:.1e}")
    print(f"  3x3x3 torus, 5 dilute Gibbs states, sectors up to 3 particles (weight of 3 particles at most {p3:.1e}): largest ratios {r3[0]:.6f} and {r3[1]:.4f}")
    report(3, o3 and o3d, f"sum rules, density correlation bound, trial-state bound, main finite-volume inequality, tested on the same {n} states and on the 3x3x3 torus")
    o4, F = claim4(); report(4, o4, f"small filling rho <= 1/200: F/rho <= {dec(F, 5, True)} <= 49/50 (exact)")
    control(not claim4(Q(1, 60))[0], "the small-filling estimate does not pass at rho = 1/60")
    C = json.load(open('certificate.json')); t, tar, rmin, fmax = (Q(C[k]) for k in ('t', 'target', 'rho_min', 'f_max'))
    cells = [tuple(map(Q, c[:6])) + (int(c[6]),) for c in C['cells']]
    base = t == Q(1, 10) and tar == Q(1, 50) and rmin == Q(1, 200) and fmax >= 1 + t * LOG2_HI / 6
    cov = coverage(cells, rmin, 1 + t * LOG2_HI / 6); worstc = Q(1); fmaxv = Q(0); good = True
    for c in cells:
        F, cc = cell_bound(c, t); good &= F < 1 and cc >= tar; worstc = min(worstc, cc); fmaxv = max(fmaxv, F)
    report(5, base and cov and good, f"certificate: {len(cells)} cells cover [1/200,1/2], F/rho <= {dec(fmaxv, 5, True)}, (1-F/rho)/Theta >= {dec(worstc, 5, False)} >= 1/50")
    control(not coverage(cells[:10] + cells[11:], rmin, fmax), "a certificate with one cell removed is rejected")
    c = cells[0]; control(cell_bound(c[:5] + (c[5] * 3,) + c[6:], t)[1] < tar, "a wrong multiplier (lambda times 3) is rejected")
    # claim 6: beta0 = 6000/m^2, m = 6-|mu| in (0,6]: rho >= x m with x = 1/24 - log2/6000
    x = Q(1, 24) - LOG2_HI / 6000
    report(6, 6000 * x * x >= 10 and x / 50 >= Q(1, 1250), f"constants: rho >= {dec(x, 6, False)} m, beta rho^2 >= {dec(6000 * x * x, 4, False)} >= 10, rho/50 >= m/1250 (exact)")
    allok = all(RES.values()); print("ALL PASS" if allok else "SOME CHECK FAILED"); print(f"time {time.time()-T0:.0f} s", file=sys.stderr)
    return 0 if allok else 1
if __name__ == '__main__': sys.exit(main())
