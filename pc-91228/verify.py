#!/usr/bin/env python3
"""Checks for the uniform sup-norm bound of the Gaussian QEq response matrix.

Run:  python3 -I verify.py      (numpy, scipy, sympy, mpmath, one core, under a minute)

What is rigorous here: CLAIM 2 (interval arithmetic) and the symbolic part of CLAIM 4.
Everything else is a floating-point TEST of statements whose proofs are in proof.md.
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
import sys, time
import numpy as np
import sympy as sp
from mpmath import iv, mp
from scipy.integrate import solve_ivp, quad
from scipy.special import erf

T0 = time.time()
RNG = np.random.default_rng(20261227)
RESULT = {}


def report(n, ok, text):
    RESULT[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)


# ---------------------------------------------------------------- model
def coulomb(pos, sig):
    d = np.sqrt(((pos[:, None, :] - pos[None, :, :]) ** 2).sum(-1))
    gam = np.sqrt(sig[:, None] ** 2 + sig[None, :] ** 2)
    np.fill_diagonal(d, 1.0)
    J = erf(d / (np.sqrt(2) * gam)) / d
    np.fill_diagonal(J, 1 / (sig * np.sqrt(np.pi)))
    np.fill_diagonal(d, np.inf)
    return J, d.min()


def response(pos, sig, eta):
    J, dmin = coulomb(pos, sig)
    A = J + np.diag(eta)
    Ai = np.linalg.inv(A)
    Ai = (Ai + Ai.T) / 2
    a = Ai.sum(1)
    G = Ai - np.outer(a, a) / a.sum()
    return A, Ai, G, dmin


def supnorm(M):
    return np.abs(M).sum(1).max()


def A_theta(rmin, smin, smax, emin):
    rho = min(rmin / 2, smin)
    return max(1.0, 4.05 * smax ** 5 / (emin * smin ** 3 * rho ** 3))


def C_theta(rmin, smin, smax, emin):
    return 1 / emin + 540 * np.sqrt(smax / emin) * A_theta(rmin, smin, smax, emin) ** 1.25


def C_local(pos, sig, eta):
    """Constant of the Remark in Section 8, with sup V replaced by the largest V at the atoms.
    That value is at most sup V, so testing against it is stricter than the Remark."""
    d2 = ((pos[:, None, :] - pos[None, :, :]) ** 2).sum(-1)
    V = 4 * np.pi * (np.exp(-d2 / (2 * sig ** 2)) / ((2 * np.pi * sig ** 2) ** 1.5 * eta)).sum(1).max()
    a = max(1.0, sig.max() ** 2 * V)
    return 1 / eta.min() + 540 * np.sqrt(sig.max() / eta.min()) * a ** 1.25


# ---------------------------------------------------------------- configurations
def ball(a, m):
    g = np.arange(-m, m + 1)
    p = np.array(np.meshgrid(g, g, g)).reshape(3, -1).T.astype(float)
    return a * p[(p ** 2).sum(1) <= m * m + 1e-9]


def random_hardcore(n, rmin, box):
    pts = []
    while len(pts) < n:
        x = RNG.uniform(0, box, 3)
        if all(((x - y) ** 2).sum() >= rmin ** 2 for y in pts):
            pts.append(x)
    return np.array(pts)


def families():
    one = np.ones
    b = ball(1.5, 4)
    yield "cubic ball a=s=1.5 eta=.05", b, 1.5 * one(len(b)), .05 * one(len(b))
    b = ball(1.5, 6)
    yield "cubic ball a=s=1.5 eta=.05", b, 1.5 * one(len(b)), .05 * one(len(b))
    b = ball(1.5, 8)
    yield "cubic ball a=s=1.5 eta=.05", b, 1.5 * one(len(b)), .05 * one(len(b))
    b = ball(2.5, 6)
    yield "cubic ball a=2.5 s=1 eta=.5", b, one(len(b)), .5 * one(len(b))
    b = ball(1.5, 6)
    r = np.sqrt((b ** 2).sum(1)) / 1.5
    b = b[(np.floor(r) % 3) == 0]
    yield "nested shells", b, 1.5 * one(len(b)), .05 * one(len(b))
    b = ball(1.5, 7)
    b = b[RNG.random(len(b)) < .3]
    yield "random dilution", b, 1.5 * one(len(b)), .05 * one(len(b))
    c = ball(1.5, 2)
    b = np.vstack([c + np.array([12.0 * 2 ** k, 0, 0]) for k in range(12)])
    yield "dyadic clusters", b, 1.5 * one(len(b)), .05 * one(len(b))
    g = np.arange(20)
    b = np.array(np.meshgrid(g, g, [0])).reshape(3, -1).T * 1.2
    yield "square sheet, eta=.01", b, one(len(b)), .01 * one(len(b))
    b = np.zeros((400, 3)); b[:, 0] = np.arange(400)
    yield "chain, s in {.2,3}", b, np.where(np.arange(400) % 2, .2, 3.0), .05 * one(400)
    for t in range(3):
        n = 300
        b = random_hardcore(n, 1.0, 14.0)
        yield f"random mixed {t}", b, RNG.uniform(.5, 1.5, n), 10 ** RNG.uniform(-2, 1, n)
    n = 300
    b = random_hardcore(n, 1.0, 14.0)
    yield "eta from .1 to 1e6", b, RNG.uniform(.5, 1.0, n), 10 ** RNG.uniform(-1, 6, n)
    b = ball(1.0, 3)
    yield "tiny eta 1e-4", b, .7 * one(len(b)), 1e-4 * one(len(b))
    yield "two far atoms", np.array([[0, 0, 0], [1e4, 0, 0.]]), one(2), .1 * one(2)
    yield "two close atoms", np.array([[0, 0, 0], [1e-2, 0, 0.]]), one(2), .1 * one(2)


def claim1_and_6():
    worst = worstA = worstL = 0.0
    ok = okA = okp = True
    two_over_eta_violated = False
    for name, p, s, e in families():
        A, Ai, G, dmin = response(p, s, e)
        N = len(p)
        ng, na = supnorm(G), supnorm(Ai)
        C = C_theta(dmin, s.min(), s.max(), e.min())
        ok &= ng <= C
        okA &= na <= C
        worst, worstA = max(worst, ng / C), max(worstA, na / C)
        worstL = max(worstL, ng / C_local(p, s, e))
        if ng > 2 / e.min():
            two_over_eta_violated = True
        if N <= 400:
            P = np.eye(N) - 1 / N
            M = P @ A @ P
            # Penrose identities, relative residuals
            r1 = np.abs(M @ G - P).max()
            r2 = np.abs(G.sum(1)).max() / ng
            okp &= r1 < 1e-7 and r2 < 1e-7
        print(f"    {name:28s} N={N:5d}  ||G||={ng:11.4f} ||A^-1||={na:11.4f}  C(theta)={C:.3e}")
    # random instances with extreme parameters, theta taken from the configuration itself
    wr = 0.0
    for t in range(1500):
        n = int(RNG.integers(2, 40))
        p = RNG.normal(size=(n, 3)) * 10 ** RNG.uniform(-1, 2) * (1, 1, RNG.choice([0, 1]))
        s = 10 ** RNG.uniform(-1, 1) * 10 ** (RNG.random(n) * RNG.choice([0, 1]))
        e = 10 ** RNG.uniform(-3, 3) * 10 ** (3 * RNG.random(n) * RNG.choice([0, 1]))
        _, Ai, G, dmin = response(p, s, e)
        C = C_theta(dmin, s.min(), s.max(), e.min())
        ok &= supnorm(G) <= C
        okA &= supnorm(Ai) <= C
        wr = max(wr, supnorm(G) / C)
        worstL = max(worstL, supnorm(G) / C_local(p, s, e))
    print(f"    1500 random instances with extreme parameters: max ||G||/C(theta) = {wr:.1e}")
    ok &= worstL <= 1
    print(f"    constant of the Remark (sup V in place of Lemma 1), stricter test: max ratio {worstL:.1e}")
    ok &= worst <= 4e-4 and wr <= 2e-3        # the two ratios quoted in proof.md and README.md
    report(1, ok and okp, "TEST of the theorem (proof in proof.md): ||G|| <= C(theta) in all "
           f"families and random instances, ratios at most 0.0004 (families) and 0.002 (random). (PAP)G = P and G1 = 0 hold.")
    print(f"    negative control, bound 2/eta_min instead of C(theta): "
          f"{'violated, as it must be' if two_over_eta_violated else 'NOT violated'}")
    RESULT["nc1"] = two_over_eta_violated
    # A^-1 as a limit of G with far atoms, and the pair formula
    n = 40
    p = random_hardcore(n, 1.2, 8.0); s = RNG.uniform(.6, 1.2, n); e = RNG.uniform(.05, 1, n)
    _, Ai, _, _ = response(p, s, e)
    errs = []
    for M in (20, 80, 320):
        far = np.zeros((M, 3)); far[:, 0] = 1e9 * (1 + np.arange(M))
        _, _, G, _ = response(np.vstack([p, far]), np.r_[s, .6 * np.ones(M)], np.r_[e, .05 * np.ones(M)])
        errs.append(np.abs(G[:n, :n] - Ai).max())
    lim_ok = errs[0] > errs[1] > errs[2] and errs[2] < .2 * errs[0]
    pair_ok, best = True, 0
    for r in (1e-3, .1, 1.0, 5.0):
        _, _, G, _ = response(np.array([[0, 0, 0], [r, 0, 0.]]), np.ones(2), .1 * np.ones(2))
        exact = 1 / (.1 + 1 / np.sqrt(np.pi) - erf(r / 2) / r)
        pair_ok &= abs(supnorm(G) / exact - 1) < 1e-9
        best = max(best, .1 * supnorm(G))
    pair_ok &= best > 1 - 1e-5
    report(6, okA and lim_ok and pair_ok, "TEST of the corollaries: ||A^-1|| <= C(theta) in all families, "
           f"G with M far atoms tends to A^-1 (errors {errs[0]:.1e}, {errs[1]:.1e}, {errs[2]:.1e}). "
           f"The pair formula holds and eta*||G|| reaches {best:.6f}.")


# ---------------------------------------------------------------- claim 2, interval arithmetic
def constants(c_num, c_den, verbose=False):
    """All scalar inequalities of proof.md, Section 7, with outward rounded intervals.
    c = c_num/c_den is the value of L*sigma_max*sqrt(A). Returns (ok, dictionary)."""
    iv.dps = 40
    q = lambda a, b=1: iv.mpf(a) / iv.mpf(b)
    c = q(c_num, c_den)
    out, ok = {}, True
    # gradient constant: 9 sinh(2/3)/(2/3) <= 9.7
    x = q(2, 3)
    Lm = 9 * (iv.exp(x) - iv.exp(-x)) / 2 / x
    out["L/m"] = Lm; ok &= bool(Lm.b <= q(97, 10).a)
    y = c * c                                       # largest value of (L sigma_i)^2
    ech = lambda t: (1 + t) * iv.exp(t / 2)         # E cosh(sqrt(t)|n|), n standard normal in R^3
    tau2 = 2 * ech(y) - 4 * ech(y / 4) + 2
    out["tau^2"] = tau2
    if not tau2.b < 1:
        return False, out
    den = iv.sqrt(1 - tau2) - c / 2
    if not den.a > 0:
        return False, out
    ok &= bool(tau2.b <= q(1441, 10000).a) and bool(den.a >= q(77, 100).b)
    out["denominator of p"] = den
    p = 1 / den
    ok &= bool(p.b <= q(12901, 10000).a)
    out["p"] = p
    delta = iv.exp(iv.sqrt(3) * c / 2) * iv.sqrt(2 * ech(y) - 2) * p
    out["delta"] = delta; ok &= bool(delta.b <= q(89, 100).a)
    ms2 = (c / q(97, 10)) ** 2                      # (m sigma_max)^2 for A = 1
    small = ms2 * p * p                             # kappa <= ms2 <= ms2 p^2 as p >= 1
    ok &= bool(p.a >= 1)
    out["small"] = small; ok &= bool(small.b <= q(2, 1000).a)
    coer = 1 - q(89, 200) - q(2, 1000)              # 1 - 0.89/2 - 0.002
    ratio = iv.sqrt(1 + q(89, 100) ** 2) / coer
    out["sqrt(E)/(F sqrt(W))"] = ratio; ok &= bool(ratio.b <= q(243, 100).a)
    jens = 1 + 2 * ms2                              # (1+3 mu^2 sigma^2), mu^2 = 2 m^2/3
    ok &= bool(jens.b <= q(1002, 1000).a)
    out["1+3mu^2 sigma^2"] = jens
    mu = iv.sqrt(q(2, 3)) * c / q(97, 10)           # mu sigma_max sqrt(A)
    final = q(243, 100) * q(1002, 1000) * iv.sqrt(iv.pi / 4) / (mu * iv.sqrt(mu))
    out["final"] = final; ok &= bool(final.b <= iv.mpf(540).a)
    # density constant: 3 exp(3/10) <= 4.05
    dens = 3 * iv.exp(q(3, 10))
    out["3 exp(0.3)"] = dens; ok &= bool(dens.b <= q(405, 100).a)
    if verbose:
        for k, v in out.items():
            print(f"    {k:22s} in [{mp.nstr(mp.mpf(v.a), 12)}, {mp.nstr(mp.mpf(v.b), 12)}]")
    return ok, out


def claim2():
    ok, _ = constants(3, 10, True)
    bad, _ = constants(1, 2)
    small, _ = constants(1, 5)
    # series used for E cosh: compare with direct quadrature
    ser = True
    for t in (.01, .09, 1.0, 4.0):
        val = quad(lambda r: np.sqrt(2 / np.pi) * r * r * np.exp(-r * r / 2) * np.cosh(np.sqrt(t) * r), 0, 40)[0]
        ser &= abs(val / ((1 + t) * np.exp(t / 2)) - 1) < 1e-9
    print(f"    negative controls: c = 1/2 {'fails' if not bad else 'PASSES'}, c = 1/5 {'fails' if not small else 'PASSES'}")
    RESULT["nc2"] = (not bad) and (not small)
    report(2, ok and ser, "RIGOROUS (interval arithmetic): all scalar inequalities of Section 7, "
           "L <= 9.7 m, tau^2 <= 0.1441, denominator of p >= 0.77, p <= 1.2901, delta <= 0.89, small <= 0.002, ratio <= 2.43, final factor <= 540, 3exp(0.3) <= 4.05.")


# ---------------------------------------------------------------- claim 3
def claim3():
    worst, ok = 0.0, True
    for t in range(60):
        rmin = 10 ** RNG.uniform(-.7, .7)
        smin = 10 ** RNG.uniform(-.5, .5)
        smax = smin * (1 if t % 2 else RNG.uniform(1, 3))
        m = int(min(6, max(2, np.ceil(3 * smax / rmin))))
        g = np.arange(-m, m + 1)
        if t % 3 == 0:                      # fcc, densest packing
            q = np.array(np.meshgrid(*[np.arange(-m, m + 1)] * 3)).reshape(3, -1).T
            p = q[q.sum(1) % 2 == 0] * rmin / np.sqrt(2)
        else:
            p = np.array(np.meshgrid(g, g, g)).reshape(3, -1).T * rmin
        s = np.full(len(p), smax) if t % 2 else RNG.choice([smin, smax], len(p))
        x = np.vstack([p[:50], RNG.uniform(-rmin, rmin, (200, 3)), np.zeros((1, 3))])
        d2 = ((x[:, None] - p[None]) ** 2).sum(-1)
        V = 4 * np.pi * (np.exp(-d2 / (2 * s ** 2)) / (2 * np.pi * s ** 2) ** 1.5).sum(1).max()
        rho = min(rmin / 2, smin)
        bound = 4.05 * (smax / smin) ** 3 / rho ** 3
        worst = max(worst, V / bound)
        ok &= V <= bound
    report(3, ok, f"TEST of Lemma 1: V <= 4.05 (smax/smin)^3/(eta_min rho^3) on 60 lattices, max ratio {worst:.3f}.")


# ---------------------------------------------------------------- claim 4
def claim4():
    # symbolic: s = V* v - Lap v / kappa = V* v (1 + 8 h(mu^2 r^2)), mu^2 = 2 kappa V*/3, and int v
    r, k, Vs, t = sp.symbols("r kappa V t", positive=True)
    mu2 = 2 * k * Vs / 3
    v = (1 + mu2 * r ** 2) ** -2
    lap = sp.diff(r ** 2 * sp.diff(v, r), r) / r ** 2
    h = (1 - mu2 * r ** 2) / (1 + mu2 * r ** 2) ** 2
    sym = sp.simplify(Vs * v - lap / k - Vs * v * (1 + 8 * h)) == 0
    ht = (1 - t) / (1 + t) ** 2
    sym &= sp.simplify(ht + sp.Rational(1, 8) - (t - 3) ** 2 / (8 * (1 + t) ** 2)) == 0
    sym &= sp.simplify(1 - ht - t * (t + 3) / (1 + t) ** 2) == 0
    sym &= sp.integrate(4 * sp.pi * r ** 2 / (1 + r ** 2) ** 2, (r, 0, sp.oo)) == sp.pi ** 2
    # radial weights in all of R^3
    ok, worst_key, worst_grad, nc = True, 0, 0, True
    pots = [lambda r: 8 * np.exp(-r * r / 2), lambda r: 5 * np.exp(-r * r / 2) + 7 * np.exp(-(r - 6) ** 2 / 2),
            lambda r: 6 * np.exp(-(r - 5) ** 2)]
    for V in pots:
        for kap in (.5, .05, .005):
            Vst = 8.0
            m = np.sqrt(kap * Vst); mu = np.sqrt(2 / 3) * m
            vf = lambda r: (1 + (mu * r) ** 2) ** -2
            dv = lambda r: -4 * mu ** 2 * r * (1 + (mu * r) ** 2) ** -3
            sf = lambda r: Vst * vf(r) * (1 + 8 * (1 - (mu * r) ** 2) / (1 + (mu * r) ** 2) ** 2)
            R = 16.0
            rhs = lambda r, y: [y[1], kap * (V(r) * y[0] - sf(r) * r), y[3], kap * V(r) * y[2]]
            sol = solve_ivp(rhs, (0, R), [0, 0, 0, 1.0], method="DOP853", rtol=1e-12, atol=1e-13, dense_output=True)
            part = lambda r: (sol.sol(r)[0] / r, (r * sol.sol(r)[1] - sol.sol(r)[0]) / r ** 2)
            hom = lambda r: (sol.sol(r)[2] / r, (r * sol.sol(r)[3] - sol.sol(r)[2]) / r ** 2)
            tail = Vst * quad(lambda r: vf(r) * r * r, R, np.inf)[0] + R * R * dv(R) / kap   # int_R^oo s r^2 dr
            a = (kap * tail / R ** 2 - part(R)[1]) / hom(R)[1]
            Gam = lambda r: part(r)[0] + a * hom(r)[0]
            dGam = lambda r: part(r)[1] + a * hom(r)[1]
            VG = 4 * np.pi * quad(lambda r: V(r) * Gam(r) * r * r, 1e-9, R, limit=400, epsabs=1e-12)[0]
            S = Vst * np.pi ** 2 / mu ** 3
            rr = np.linspace(1e-3, R, 2000)
            lower = (Gam(rr) - vf(rr)).min()
            grad = (np.abs(dGam(rr)) / Gam(rr)).max() / m
            worst_key = max(worst_key, abs(VG / S - 1)); worst_grad = max(worst_grad, grad)
            ok &= abs(VG / S - 1) < 1e-6 and lower > -1e-8 and grad <= 9.7
            # negative control: decaying weight (Gamma -> 0): beyond R match to B/r + tail of s
            # with zero limit the flux is not zero and the identity fails
            pot = quad(lambda r: sf(r) * r, R, np.inf)[0]     # int_R^oo s r dr
            # Gamma(R) + R Gamma'(R) = kappa int_R^oo s r dr for the decaying solution
            a0 = (kap * pot - part(R)[0] - R * part(R)[1]) / (hom(R)[0] + R * hom(R)[1])
            VG0 = 4 * np.pi * quad(lambda r: V(r) * (part(r)[0] + a0 * hom(r)[0]) * r * r, 1e-9, R, limit=400)[0]
            nc &= VG0 < .999 * S
    RESULT["nc4"] = nc
    print(f"    negative control, decaying weight instead of zero flux: int V Gamma = int s "
          f"{'fails, as it must' if nc else 'HOLDS'}")
    report(4, sym and ok, "symbolic identities for v and s (exact). TEST of the weight lemma on 9 radial cases in R^3: "
           f"|int V Gamma/int s - 1| <= {worst_key:.0e}, Gamma >= v, |grad Gamma|/(m Gamma) <= {worst_grad:.2f} <= 9.7.")


# ---------------------------------------------------------------- claim 5
def lemma_factors(y):
    """p and epsilon/sigma of the weighted Poincare lemma for (L sigma)^2 = y (floating point)."""
    ech = lambda t: (1 + t) * np.exp(t / 2)
    tau2 = 2 * ech(y) - 4 * ech(y / 4) + 2
    den = np.sqrt(1 - tau2) - np.sqrt(y) / 2 if tau2 < 1 else -1
    if den <= 0:
        return None
    p = 1 / den
    return p, np.exp(np.sqrt(3 * y) / 2) * np.sqrt(2 * ech(y) - 2) * p


def lemma_quadrature():
    x, w = np.polynomial.hermite_e.hermegauss(30)
    X = np.array(np.meshgrid(x, x, x, indexing="ij")).reshape(3, -1)
    W = np.einsum("i,j,k->ijk", w, w, w).ravel(); W /= W.sum()
    worst1 = worst2 = 0
    for t in range(200):
        l = RNG.choice([.02, .1, .2, .3])
        d = RNG.normal(size=3); d /= np.linalg.norm(d)
        lip = [X.T @ d, np.sin(X.T @ d), np.sqrt(1 + (X ** 2).sum(0)), -np.sqrt(1 + (X ** 2).sum(0))][t % 4]
        Gam = np.exp(l * lip)
        c1, Q, c3 = RNG.normal(size=3), RNG.normal(size=(3, 3)), RNG.normal() * (t % 3 == 0)
        Q = Q * (t % 5 != 0)
        lin = X.T @ c1
        f = lin + np.einsum("ia,ij,ja->a", X, Q, X) + c3 * lin ** 3
        g = c1[:, None] * (1 + 3 * c3 * lin ** 2) + (Q + Q.T) @ X
        f = f - W @ f
        D = W @ (Gam * (g ** 2).sum(0)); Gb = W @ Gam
        p, eps = lemma_factors(l * l)
        worst1 = max(worst1, (W @ (Gam * f * f)) / (p * p * D))
        worst2 = max(worst2, abs(W @ (Gam * f)) / (eps * np.sqrt(Gb * D)))
    return worst1, worst2


def torus_case(n, box, natom, rmin, kap=None):
    pos = random_hardcore(natom, rmin, box)       # nonperiodic hard core is enough for the identities
    sig = RNG.uniform(.9, 1.2, natom); eta = 10 ** RNG.uniform(-1, .5, natom)
    k1 = 2 * np.pi * np.fft.fftfreq(n, 1 / n) / box
    K = np.array(np.meshgrid(k1, k1, k1, indexing="ij"))
    k2 = (K ** 2).sum(0); ik2 = np.where(k2 > 0, 1 / np.where(k2 > 0, k2, 1), 0)
    dV = (box / n) ** 3
    F = lambda u: np.fft.fftn(u); Fi = lambda u: np.fft.ifftn(u).real
    g = np.empty((natom, n, n, n))
    for i in range(natom):
        g[i] = Fi(np.exp(-sig[i] ** 2 * k2 / 2 - 1j * np.tensordot(pos[i], K, 1))) / dV
    fl = g.reshape(natom, -1)
    phi = np.array([Fi(4 * np.pi * ik2 * F(gi)) for gi in g]).reshape(natom, -1)
    J = fl @ phi.T * dV
    f = RNG.choice([-1.0, 1.0], natom)
    M = np.block([[J + np.diag(eta), np.ones((natom, 1))], [np.ones((1, natom)), np.zeros((1, 1))]])
    x = np.linalg.solve(M, np.r_[f, 0]); q, lam = x[:-1], x[-1]
    psi = (lam + q @ phi).reshape(n, n, n)
    V = 4 * np.pi * np.tensordot(1 / eta, g, 1)
    A = max(1.0, V.max() * sig.max() ** 2)
    if kap is None:                               # the value used in the proof, with V* = A/sigma_max^2
        kap = (.3 / 9.7) ** 2 / A ** 2
    ax = 2 * np.pi * np.arange(n) / n
    X = np.array(np.meshgrid(ax, ax, ax, indexing="ij"))
    s = V.max() * np.exp(np.cos(X - 1).sum(0) - 3)
    # conjugate gradients for -Lap Gamma + kap V Gamma = kap s
    op = lambda u: Fi(k2 * F(u)) + kap * V * u
    pre = lambda u: Fi(F(u) / (k2 + kap * V.mean()))
    G = np.full_like(s, s.mean() / V.mean()); r = kap * s - op(G); z = pre(r); d = z.copy(); rz = (r * z).sum()
    for _ in range(400):
        Ad = op(d); al = rz / (d * Ad).sum(); G += al * d; r -= al * Ad
        if np.abs(r).max() < 1e-13 * np.abs(kap * s).max():
            break
        z = pre(r); rn = (r * z).sum(); d = z + rn / rz * d; rz = rn
    grad = lambda u: np.array([Fi(1j * K[a] * F(u)) for a in range(3)])
    gp2 = (grad(psi) ** 2).sum(0); gG = np.sqrt((grad(G) ** 2).sum(0))
    I = lambda u: u.sum() * dV
    pb = fl @ psi.ravel() * dV
    D = I(G * gp2)
    lhs = D + kap / 2 * I(s * psi ** 2) + 4 * np.pi * sum(pb[i] / eta[i] * I(g[i] * G * psi) for i in range(natom))
    rhs = kap / 2 * I(V * G * psi ** 2) + 4 * np.pi * sum(f[i] / eta[i] * I(g[i] * G * psi) for i in range(natom))
    ident = abs(lhs - rhs) / (D + abs(lhs))
    # negative control: the same identity with V replaced by 1.01 V must fail visibly
    control = abs(lhs - rhs - .01 * kap / 2 * I(V * G * psi ** 2)) / (D + abs(lhs))
    E = D + 4 * np.pi * sum(pb[i] ** 2 / eta[i] * I(g[i] * G) for i in range(natom))
    energy = np.sqrt(E / I(s))                    # to be compared with 2.43 F, F = 1
    key = abs(I(V * G) / I(s) - 1)
    L = (gG / G).max()
    # gradient lemma with the measured bounds of U = Lap Gamma / Gamma
    U = kap * V - kap * s / G
    up, u0 = max(U.max(), 1e-12), np.abs(U).max()
    best = min(np.sinh(np.sqrt(up) * R) / (np.sqrt(up) * R) * (3 / R + .75 * u0 * R) for R in np.geomspace(.05, 50, 400) if np.sqrt(up) * R < 50)
    grad_ok = G.min() > 0 and L <= best
    w1 = w2 = 0; used = 0
    for i in range(natom):
        fac = lemma_factors((L * sig[i]) ** 2)
        if fac is None:
            continue
        used += 1
        ph = psi - pb[i]; Di = I(g[i] * G * gp2)
        w1 = max(w1, I(g[i] * G * ph ** 2) / (fac[0] ** 2 * sig[i] ** 2 * Di))
        w2 = max(w2, abs(I(g[i] * G * ph)) / (fac[1] * sig[i] * np.sqrt(I(g[i] * G) * Di)))
    return ident, key, grad_ok, w1, w2, used, L, control, energy, L * sig.max() * np.sqrt(A)


def claim5():
    a, b = lemma_quadrature()
    ok = a <= 1 + 1e-9 and b <= 1 + 1e-9
    print(f"    weighted Poincare lemma by quadrature, 200 cases: largest left/right ratios {a:.4f} and {b:.4f}")
    nc = True
    for natom, kap in ((40, .1), (40, .001), (8, None), (40, None), (90, None)):
        ident, key, gok, w1, w2, used, L, control, energy, c = torus_case(40, 12.0, natom, 1.3, kap)
        print(f"    torus N={natom:3d} kappa={'proof' if kap is None else kap}  identity {ident:.1e}  flux identity {key:.1e}  "
              f"L={L:.3f}  gradient lemma {gok}  lemma ratios {w1:.3f} {w2:.3f} on {used} atoms"
              f"  sqrt(E/W)/F={energy:.3f}  control {control:.1e}")
        if kap == .1:
            nc &= control > 1e-5
        if kap is None:                           # hypothesis L sigma_max sqrt(A) <= 0.3 of the energy bound
            ok &= c <= .3 and energy <= 2.43
        ok &= ident < 1e-8 and key < 1e-8 and gok and w1 <= 1 + 1e-6 and w2 <= 1 + 1e-6
    RESULT["nc5"] = nc
    print(f"    negative control, identity with 1.01 V (kappa = 0.1): {'fails, as it must' if nc else 'HOLDS'}")
    report(5, ok, "TEST of the weighted energy identity, the gradient lemma and the weighted Poincare lemma "
           "(periodic analogue in 3D, and Gauss-Hermite quadrature).")


if __name__ == "__main__":
    claim1_and_6()
    claim2()
    claim3()
    claim4()
    claim5()
    good = all(RESULT.values()) and all(n in RESULT for n in range(1, 7))
    print("ALL CLAIMS PASS" if good else "SOME CHECK FAILED")
    print(f"time {time.time() - T0:.0f} s", file=sys.stderr)
    sys.exit(0 if good else 1)
