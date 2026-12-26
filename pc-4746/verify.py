#!/usr/bin/env python3
"""Checks for the density theorem (one-body potentials make every discrete level simple).

Run:  python3 -I verify.py        (from inside out/, one core, under one minute)

The theorem is proved in proof.md.  This program checks the exact identities that the
proof uses (symbolically or in rational arithmetic) and tests every analytic lemma on
concrete interacting systems with a direct discretisation that does not use the proof.
Floating point results are tests, not parts of the proof.
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
import sys, time, random, itertools
from fractions import Fraction as Fr
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla
from scipy.optimize import brentq
import sympy as sy

T0 = time.time()
OK = {}


def sub(claim, name, good, info=""):
    OK.setdefault(claim, []).append(bool(good))
    print("  [%d] %-66s %s %s" % (claim, name, "ok" if good else "FAILED", info), flush=True)


def tau(lam):
    return (1 - lam ** 2) ** 1.5 / (1 + lam ** 2 / 2)


# ------------------------------------------------------------------ discretisation
def lap1(n, h):
    """-d^2/dx^2 with Dirichlet conditions on n interior points."""
    return sp.diags([-np.ones(n - 1), 2 * np.ones(n), -np.ones(n - 1)], [-1, 0, 1]) / h ** 2


def antisym(n):
    """Isometry from pairs i<j to antisymmetric grid functions on n x n."""
    i, j = np.triu_indices(n, 1)
    m = len(i)
    c = np.arange(m)
    d = np.full(m, 1 / np.sqrt(2))
    return sp.csr_matrix((np.r_[d, -d], (np.r_[i * n + j, j * n + i], np.r_[c, c])), shape=(n * n, m))


class Two:
    """Two spinless fermions on (0,1): kin*T + v(x1)+v(x2) + amp*w(x1-x2)."""

    def __init__(self, n):
        self.n, self.h = n, 1.0 / (n + 1)
        self.x = self.h * np.arange(1, n + 1)
        self.S = antisym(n)
        I = sp.identity(n)
        K = lap1(n, self.h)
        self.K = (self.S.T @ (sp.kron(K, I) + sp.kron(I, K)) @ self.S).tocsc()
        i, j = np.triu_indices(n, 1)
        self.i, self.j = i, j
        r = np.abs(self.x[i] - self.x[j])
        self.w = np.exp(-r) / np.sqrt(r)          # singular, in L^1, not bounded

    def ham(self, kin, v, amp):
        return (kin * self.K + sp.diags(v[self.i] + v[self.j] + amp * self.w)).tocsc()

    def eig(self, kin, v, amp, k, sigma):
        e, f = sla.eigsh(self.ham(kin, v, amp), k=k, sigma=sigma, which="LM")
        o = np.argsort(e)
        return e[o], f[:, o]

    def density(self, a, b):
        """transition density int a(x,y) b(x,y) dy (grid weights, sums to 2<a,b>)"""
        r = np.zeros(self.n)
        np.add.at(r, self.i, a * b)
        np.add.at(r, self.j, a * b)
        return r


def osc(x, h, eps, lam):
    """Oscillating potential phi''/phi for phi = 1 + lam cos(2 pi x/eps), second difference
    instead of second derivative so that phi is an exact zero mode on the grid."""
    p = lambda y: 1 + lam * np.cos(2 * np.pi * y / eps)
    return (p(x + h) - 2 * p(x) + p(x - h)) / h ** 2 / p(x)


# ================================================================== claim 2
def claim2():
    print("Claim 2: effective kinetic energy from bounded oscillating potentials")
    y, L, xi = sy.symbols("y lambda xi", real=True)
    # exact integrals over one period, by the residue-free route: series in lambda compared with closed form
    order = 12
    ser = sum((-1) ** k * (k + 1) * L ** k * (sy.binomial(k, k // 2) / sy.Integer(2) ** k if k % 2 == 0 else 0)
              for k in range(order + 1))          # mean of (1+L cos)^(-2)
    closed = sy.series((1 - L ** 2) ** sy.Rational(-3, 2), L, 0, order + 1).removeO()
    sub(2, "mean of (1+lam cos)^-2 equals (1-lam^2)^(-3/2) (series to order 12)", sy.expand(ser - closed) == 0)
    t = np.arange(4096) / 4096
    bad = 0.0
    for lam in (0.1, 0.5, 0.8, 0.9):
        p = (1 + lam * np.cos(2 * np.pi * t)) / np.sqrt(1 + lam ** 2 / 2)
        bad = max(bad, abs((p ** 2).mean() - 1), abs((p ** -2).mean() * tau(lam) - 1))
    sub(2, "normalisation 1 and harmonic mean tau(lam) by quadrature", bad < 1e-12, "max error %.1e" % bad)
    # ground state substitution: |(p f)'|^2 + (p''/p)(p f)^2 = p^2 f'^2 + (p p' f^2)'
    p, f = sy.Function("p")(y), sy.Function("f")(y)
    e = sy.diff(p * f, y) ** 2 + sy.diff(p, y, 2) / p * (p * f) ** 2 - p ** 2 * sy.diff(f, y) ** 2 \
        - sy.diff(p * sy.diff(p, y) * f ** 2, y)
    sub(2, "ground state substitution identity (symbolic)", sy.simplify(e) == 0)
    # corrector: p^2 (1+chi')^2 has mean tau, and p^2 (1+chi') is the constant tau
    kap = sy.Symbol("tau") / p ** 2
    sub(2, "flux p^2*(tau/p^2) is constant (symbolic)", sy.diff(sy.simplify(p ** 2 * kap), y) == 0)

    # interacting test, N = 2, singular w, plain Schroedinger operator with the oscillating potential
    amp, lam = 6.0, 0.6
    res = {}
    for m in (8, 16, 32):                          # eps = 1/m, 16 grid steps per period
        S = Two(16 * m - 1)
        v = 30 * np.sin(2 * np.pi * S.x) + 20 * S.x
        en, _ = S.eig(1.0, v + osc(S.x, S.h, 1.0 / m, lam), amp, 4, 0.0)
        ref, _ = S.eig(tau(lam), v, amp, 4, 0.0)
        base, _ = S.eig(1.0, v, amp, 4, 0.0)
        # tau of the discrete cell problem (harmonic mean of products on edges)
        z = np.arange(16) / 16
        q = lambda s: 1 + lam * np.cos(2 * np.pi * s)
        td = 1 / np.mean(1 / (q(z) * q(z + 1 / 16))) / np.mean(q(z) ** 2)
        refd, _ = S.eig(td, v, amp, 4, 0.0)
        res[m] = (np.max(np.abs(en - refd) / np.abs(refd)), np.max(np.abs(en - ref) / np.abs(ref)),
                  np.min(np.abs(en - base) / np.abs(base)))
        print("      eps=1/%-3d relative error of E_0..E_3 against tau*T+v+W: %.2e (cell tau %.5f), %.2e (tau %.5f)"
              % (m, res[m][0], td, res[m][1], tau(lam)))
    sub(2, "E_j -> E_j(tau T+v+W), N=2, singular w", res[32][0] < 0.01 and res[8][0] > 3 * res[16][0] > 9 * res[32][0])
    sub(2, "negative control: tau=1 (no effective mass) is rejected", res[32][2] > 0.1, "misfit %.2f" % res[32][2])

    # d = 2, N = 1: the effective matrix is tau times the identity
    m, k = 16, 16
    n = m * k - 1
    h = 1.0 / (n + 1)
    x = h * np.arange(1, n + 1)
    I, K = sp.identity(n), lap1(n, h)
    X, Y = np.meshgrid(x, x, indexing="ij")
    V = 40 * (np.sin(3 * X + 5 * X * Y) + X * Y).ravel()
    u = osc(x, h, 1.0 / m, lam)
    U = np.add.outer(u, u).ravel()
    K2 = sp.kron(K, I) + sp.kron(I, K)
    z = np.arange(k) / k
    q = lambda s: 1 + lam * np.cos(2 * np.pi * s)
    td = 1 / np.mean(1 / (q(z) * q(z + 1 / k))) / np.mean(q(z) ** 2)
    a = np.sort(sla.eigsh((K2 + sp.diags(V + U)).tocsc(), k=4, sigma=0, which="LM")[0])
    b = np.sort(sla.eigsh((td * K2 + sp.diags(V)).tocsc(), k=4, sigma=0, which="LM")[0])
    err = np.max(np.abs(a - b) / np.abs(b))
    sub(2, "E_j -> E_j(tau T+v), d=2, N=1", err < 0.03, "relative error %.1e" % err)


# ================================================================== claim 4
def claim4():
    print("Claim 4: rational independence type statement for one-body levels")
    x, X, lam = sy.symbols("x xi lambda", real=True)
    v, b = sy.Function("v")(x), sy.Function("b")(x)
    A = lambda g: -sy.diff(g, x, 2) + (v - lam) * g
    B = [b]
    B.append(2 * sy.I * sy.diff(B[0], x))
    for _ in range(3):
        B.append(sy.expand(2 * sy.I * sy.diff(B[-1], x) - A(B[-2])))
    tot = sum(B[k] * X ** (-2 - k) for k in range(5))
    r = sy.expand(X ** 2 * tot - 2 * sy.I * X * sy.diff(tot, x) + A(tot) - b)
    powers = [sy.simplify(r.coeff(X, -k)) for k in range(0, 5)]
    sub(4, "expansion of the resolvent on exp(i xi x) b: residual O(|xi|^-5)", all(p == 0 for p in powers))
    chi, f = sy.Function("chi")(x), sy.Function("f")(x)
    f2 = (v - lam) * f
    e = (-sy.diff(chi * f, x, 2) + (v - lam) * chi * f).subs(sy.diff(f, x, 2), f2)
    e = sy.simplify(chi * f * e - sy.diff(chi, x) ** 2 * f ** 2 + sy.diff(chi * sy.diff(chi, x) * f ** 2, x))
    sub(4, "chi f (h-lam)(chi f) = |chi'|^2 f^2 + divergence", sy.simplify(e) == 0)
    e = sy.diff(f ** 2, x, 2) / 2 - sy.diff(f, x) ** 2 - f * sy.diff(f, x, 2)
    sub(4, "half Laplacian of f^2 = |f'|^2 + (v-lam) f^2", sy.simplify(e) == 0)
    # exact Vandermonde step
    rnd = random.Random(5)
    good = True
    for _ in range(50):
        n = rnd.randint(2, 6)
        nodes = rnd.sample([Fr(a, b) for a in range(-20, 21) for b in (1, 3, 7)], n)
        nodes = list(dict.fromkeys(nodes))
        M = sy.Matrix(len(nodes), len(nodes), lambda i, j: sy.Rational(nodes[j].numerator, nodes[j].denominator) ** i)
        good &= M.det() != 0
    M = sy.Matrix(3, 3, lambda i, j: sy.Integer([2, 5, 2][j]) ** i)
    sub(4, "Vandermonde invertible for distinct levels, singular for repeated ones", good and M.det() == 0)

    # numerical second variation on (0,1) in a sine basis
    P, nq = 500, 6000
    xx = (np.arange(nq) + 0.5) / nq
    Phi = np.sqrt(2) * np.sin(np.pi * np.outer(np.arange(1, P + 1), xx))
    vf = 40 * np.sin(4 * xx) + 25 * np.cos(9 * xx ** 2)
    H = np.diag((np.pi * np.arange(1, P + 1)) ** 2) + (Phi * vf) @ Phi.T / nq
    E, C = np.linalg.eigh(H)
    t = np.clip((xx - 0.2) / 0.55, 1e-9, 1 - 1e-9)
    ch = np.exp(4 - 1 / (t * (1 - t))) * ((xx > 0.2) & (xx < 0.75))
    dch = np.gradient(ch, xx)
    worst = []
    for i in (0, 2, 4):
        fi = C[:, i] @ Phi
        g = ch * fi
        dg = np.gradient(g, xx)
        for q in (60 * np.pi, 120 * np.pi):
            c = C.T @ (Phi @ (np.cos(q * xx) * g) / nq)
            d = E - E[i]
            d[i] = np.inf
            Q = np.sum(c ** 2 / d)
            lead = 0.5 * np.mean(g ** 2) / q ** 2
            nxt = 0.5 * (4 * np.mean(dg ** 2) - np.mean((dch * fi) ** 2)) / q ** 4
            worst.append(((Q - lead) / nxt, q))
    r1 = max(abs(a - 1) for a, q in worst if q < 200)
    r2 = max(abs(a - 1) for a, q in worst if q > 200)
    sub(4, "second variation: order |xi|^-4 term 4|(chi f)'|^2-|chi' f|^2", r2 < 0.03 and r2 < 0.5 * r1,
        "ratio-1: %.3f, %.3f" % (r1, r2))
    # N-subset sums: degenerate for v=0 (1^2+8^2=4^2+7^2), distinct after a small smooth potential
    sq = [k * k for k in range(1, 13)]
    s0 = sorted(a + b for a, b in itertools.combinations(sq, 2))
    dup = sum(1 for a, b in zip(s0, s0[1:]) if a == b)
    H1 = np.diag((np.pi * np.arange(1, P + 1)) ** 2) + (Phi * (0.01 * vf)) @ Phi.T / nq
    e1 = np.linalg.eigvalsh(H1)[:12]
    s1 = sorted(a + b for a, b in itertools.combinations(e1, 2))
    gap = min(b - a for a, b in zip(s1, s1[1:]))
    sub(4, "two-body sums coincide for v=0 and separate for a small v", dup > 0 and gap > 1e-6,
        "%d coincidences, then min gap %.1e" % (dup, gap))


# ================================================================== claims 1, 3, 5
def charpoly_disc(A):
    z = sy.Symbol("z")
    return sy.discriminant(A.charpoly(z).as_expr(), z)


def claim135():
    print("Claims 1, 3, 5: an interacting degenerate level, tested directly (d=1, N=2, singular w)")
    S = Two(383)
    x = S.x
    # reflection sectors (the sign below is a label, equal to minus the reflection parity)
    n = S.n
    idx = -np.ones((n, n), int)
    idx[S.i, S.j] = np.arange(len(S.i))
    refl = idx[n - 1 - S.j, n - 1 - S.i]
    amp = 6.0

    def gap(c, full=False):
        e, f = S.eig(1.0, c * np.cos(2 * np.pi * x), amp, 9, 60.0)
        ov = np.array([np.dot(f[:, a], f[refl, a]) for a in range(9)])
        return (e, f, np.sign(ov), abs(ov)) if full else (e, np.sign(ov))

    def signed(c):                                 # difference of the levels 5 and 6, by reflection sector
        e, par = gap(c)
        p = {par[a]: e[a] for a in (5, 6)}
        return p[1.0] - p[-1.0]
    cc = brentq(signed, 10.0, 35.0, xtol=1e-10, rtol=1e-13)
    v0 = cc * np.cos(2 * np.pi * x)
    e, f, par, ov = gap(cc, True)
    sub(1, "w=6 exp(-r)/sqrt(r), v0=c cos(2 pi x): found c with E_5=E_6",
        abs(e[6] - e[5]) < 1e-7 and e[5] - e[4] > 1 and e[7] - e[6] > 1,
        "c=%.6f, E_5=%.5f, gap %.1e" % (cc, e[5], e[6] - e[5]))
    # Claim 1: a potential of small norm makes the level simple
    small = 1e-2 * np.cos(3 * x)
    e1, _ = S.eig(1.0, v0 + small, amp, 9, 60.0)
    sub(1, "a potential of sup norm 0.01 makes E_5 and E_6 simple", e1[6] - e1[5] > 1e-5 and e1[5] - e1[4] > 1,
        "gap %.2e" % (e1[6] - e1[5]))
    # Claim 3: variable coupling through the effective mass
    lam, mis, g2 = 0.3, [], 0.0
    q = lambda s: 1 + lam * np.cos(2 * np.pi * s)
    for m in (12, 24, 48):
        k = 384 // m                               # grid steps per period
        z = np.arange(k) / k
        td = 1 / np.mean(1 / (q(z) * q(z + 1 / k))) / np.mean(q(z) ** 2)
        eo, _ = S.eig(1.0, v0 + osc(x, S.h, 1.0 / m, lam), amp, 9, 40.0)
        et, _ = S.eig(td, v0, amp, 9, 40.0)
        g1, g2 = eo[6] - eo[5], et[6] - et[5]
        mis.append(abs(g1 - g2))
        print("      eps=1/%d: gap %.4f with the oscillating potential, %.4f predicted by tau T + V + W" % (m, g1, g2))
    es, _ = S.eig(1.0, v0 / td, amp / td, 9, 60.0)
    sub(3, "tau T + V + W = tau (T + V/tau + W/tau): levels agree", np.max(np.abs(et[:7] - td * es[:7])) < 1e-6)
    sub(3, "oscillating potential splits the pair, gap tends to the prediction like eps^2",
        g2 > 0.1 and mis[2] < 0.15 * g2 and mis[0] > 3 * mis[1] > 9 * mis[2],
        "misfits %.3f %.3f %.3f" % tuple(mis))
    # Claim 3: persistence of exact degeneracy along analytic paths, exact arithmetic
    t = sy.Symbol("t")
    rnd = random.Random(11)
    R = lambda: rnd.randint(-3, 3)
    p, r, s = [R() + R() * t for _ in range(3)]
    A2 = sy.Matrix([[p, r], [r, s]])
    M = sy.diag(A2, A2)                            # exactly doubled spectrum on the whole path
    M2 = sy.diag(A2, A2 + sy.Matrix([[t ** 3, 0], [0, 0]]))   # doubled only at t=0
    d1, d2 = charpoly_disc(M), sy.expand(charpoly_disc(M2))
    sub(3, "discriminant: identically 0 for a persistent pair, nonzero polynomial otherwise",
        sy.expand(d1) == 0 and d2 != 0 and d2.subs(t, 0) == 0)
    # Claim 5: order at which the degeneracy is broken along a line
    A, B = f[:, 5], f[:, 6]
    if par[5] == par[6] or min(ov[5], ov[6]) < 0.999:      # rotate to reflection sectors
        s_ = A[refl]
        o1 = A + s_
        o2 = A - s_
        A, B = o1 / np.linalg.norm(o1), o2 / np.linalg.norm(o2)
    dr = S.density(A, A) - S.density(B, B)
    even = lambda g: (g(x) + g(1 - x)) / 2
    u1, u2 = even(lambda y: np.cos(3 * y)), even(lambda y: np.cos(8 * y))
    u = u1 * np.dot(dr, u2) - u2 * np.dot(dr, u1)
    u /= np.max(np.abs(u))
    first = abs(np.dot(dr, u))
    gs = []
    for tt in (2.0, 4.0):
        ee, ff = S.eig(1.0, v0 + tt * u, amp, 9, 60.0)
        gs.append(ee[6] - ee[5])
    rate = np.log2(gs[1] / gs[0])
    sub(5, "a direction with zero first-order splitting splits at second order", first < 1e-8 and abs(rate - 2) < 0.3
        and gs[0] > 1e-5, "first order %.0e, gaps %.2e %.2e, exponent %.2f" % (first, gs[0], gs[1], rate))
    gl = []
    for tt in (0.05, 0.1):
        ee, _ = S.eig(1.0, v0 + tt * np.cos(3 * x), amp, 9, 60.0)
        gl.append(ee[6] - ee[5])
    # Corollary 4: cut the perturbation off at distance R (well on a long interval, two bound levels)
    S3, L = Two(299), 30.0
    y3 = L * (S3.x - 0.5)
    r3 = L * np.abs(S3.x[S3.i] - S3.x[S3.j])
    W3 = np.exp(-r3) / np.sqrt(r3)
    well, b3 = -9 / np.cosh(y3 / 1.5) ** 2, 0.2 * np.cos(2 * y3)

    def low(pot):
        A3 = (S3.K / L ** 2 + sp.diags(pot[S3.i] + pot[S3.j] + W3)).tocsc()
        return np.sort(sla.eigsh(A3, k=3, sigma=-25.0, which="LM")[0])
    full = low(well + b3)
    err = [np.max(np.abs(low(well + b3 * (np.abs(y3) < R)) - full)[:2]) for R in (0, 2, 4, 8)]
    h1 = np.linalg.eigvalsh((lap1(S3.n, S3.h) / L ** 2 + sp.diags(well)).toarray())[0]
    sub(5, "cutting b off at |x|=R: discrete levels converge as R grows", full[1] < h1 - 0.5 and err[0] > 1e-2
        and err[2] < 0.1 * err[0] and err[3] < 1e-4, "errors " + " ".join("%.1e" % a for a in err))
    sub(5, "a generic direction splits at first order", abs(np.log2(gl[1] / gl[0]) - 1) < 0.1, "exponent %.2f" % np.log2(gl[1] / gl[0]))


def main():
    claim2()
    claim4()
    claim135()
    text = {
        1: "density theorem, proved in proof.md Sections 1 to 6. Here only a finite test on an interacting pair",
        2: "effective kinetic energy lemma, proved in Section 2. Here exact identities and finite tests of the limit",
        3: "transfer to the non-interacting operator, proved in Sections 4 and 5. Here only finite tests of the mechanism",
        4: "one-body lemma, proved in Section 3. Here exact identities and finite tests",
        5: "corollaries, proved in Section 7. Here only finite tests",
    }
    print()
    print("NOTE: PASS below means that exact identities and finite tests of the lemmas succeeded.")
    print("NOTE: this is not a machine proof of the theorem. The proof is in proof.md.")
    bad = False
    for c in sorted(text):
        good = bool(OK.get(c)) and all(OK[c])
        bad |= not good
        print("CLAIM %d: %s  (%s)" % (c, "PASS" if good else "FAIL", text[c]))
    print("time %.0f s" % (time.time() - T0))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
