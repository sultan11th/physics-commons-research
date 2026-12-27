"""Checks for the two-term sloshing count in prismatic tanks.  Run: python3 -I verify.py
Each claim prints one line 'CLAIM n: PASS' or 'CLAIM n: FAIL'.  Exit code 0 only if all pass.
The proof is in proof.md.  This program tests its formulas on independent computations."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys, time
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
import mpmath as mp

pi = np.pi
t00 = time.time()
rng = np.random.default_rng(20261227)
ok = {}


def say(*a):
    print(*a, flush=True)


def composite(lo, hi, cells, n=20):
    x, w = leggauss(n)
    e = np.linspace(lo, hi, cells + 1)
    h = np.diff(e)[:, None] / 2
    m = (e[1:] + e[:-1])[:, None] / 2
    return (m + h * x).ravel(), (h * w).ravel()


# ---------------------------------------------------------------- formulas of the proof
def is_special(a):
    q = pi / (2 * a)
    return abs(q - round(q)) < 1e-12, int(round(q))


def n_edge(a):
    """number of n >= 0 with (2n+1)a < pi/2, and the threshold flag"""
    s, q = is_special(a)
    if s:
        return q // 2, q % 2 == 1
    return int(np.floor(pi / (4 * a) + 0.5)), False


XI, WX = composite(1e-14, 1.0, 4, 24)
_x2, _w2 = composite(1.0, 121.0, 120, 24)
XI = np.concatenate([XI, _x2])
WX = np.concatenate([WX, _w2])


def kernel(a):
    # tanh(pi xi/2) coth(a xi) - 1 = sinh((pi/2-a)xi)/(cosh(pi xi/2) sinh(a xi)), overflow-free form
    d = pi / 2 - a
    return 2 * np.exp(-2 * a * XI) * (-np.expm1(-2 * d * XI)) / ((1 + np.exp(-pi * XI)) * (-np.expm1(-2 * a * XI)))


def Theta(a, eta):
    """continuous argument of 1/cosh(x-iy), tending to y"""
    x, y = pi * eta / (2 * a), pi ** 2 / (4 * a)
    _, thr = n_edge(a)
    if thr:
        return y
    m = np.round(y / pi)
    return pi * m + np.arctan(np.tanh(x) * np.tan(y - pi * m))


def psi(a, eta):
    return Theta(a, eta) - 0.5 * np.sum(WX * np.sin(2 * eta * XI) / XI * kernel(a))


def logG0(a, eta, t):
    t = np.atleast_1d(np.asarray(t, complex))
    out = np.empty(len(t), complex)
    w = WX * np.cos(eta * XI) / XI * 4 / ((1 + np.exp(-pi * XI)) * (-np.expm1(-2 * a * XI)))
    dec = -(pi / 2 + a) * XI
    for s in range(0, len(t), 400):
        tt = t[s:s + 400, None]
        c = np.exp(dec) - 0.5 * np.exp(1j * tt * XI + dec) - 0.5 * np.exp(-1j * tt * XI + dec)
        small = np.abs(tt * XI) < 1e-3
        z = tt * XI
        c = np.where(small, np.exp(dec) * (z ** 2 / 2 - z ** 4 / 24), c)
        out[s:s + 400] = c @ w
    return out


class Wedge:
    """exact solution in the wedge 0 < theta < a, mu = 1, T = cosh(eta), k = sinh(eta)"""

    def __init__(s, a, eta, broken=False):
        s.a, s.eta, s.T, s.k = a, eta, np.cosh(eta), np.sinh(eta)
        s.sp, s.q = is_special(a)
        s.lt, s.lc = [], []
        s.x = None
        d = pi / 2 - a
        if s.sp:
            tj = np.array([eta - 1j * (d - 2 * a * j) for j in range(s.q)])
            c = (-1.0) ** np.arange(s.q) * np.exp(logG0(a, eta, tj))
            if broken:
                c = np.abs(c)
            s.lt = np.concatenate([tj, -tj])
            s.lc = np.concatenate([c, c])
            # c0 e^{ikr} + (-1)^{q-1} conj(c0) e^{-ikr} = amp * sin(kr + arg c0 + (pi/2 if q odd))
            s.amp = 2 * abs(c[0]) * (1 if s.q % 2 else 1j)
            s.phase = np.angle(c[0]) + (pi / 2 if s.q % 2 else 0)
        else:
            p = pi / a
            w = p * (eta - 1j * pi / 2)

            def res(P):  # residue of G at a simple pole
                D1 = lambda t: np.cosh(p * t) + np.cosh(w)
                D2 = lambda t: np.cosh(p * t) + np.cosh(np.conj(w))
                other = D2(P) if abs(D1(P)) < abs(D2(P)) else D1(P)
                return np.exp(logG0(a, eta, P))[0] * np.cosh(p * P / 2) / (p * np.sinh(p * P) * other)

            j = 0
            while 2 * a * j < d:
                A = eta + 1j * (-d + 2 * a * j)
                B = np.conj(A)
                for P, sg in ((A, 1), (-B, 1), (B, -1), (-A, -1)):
                    s.lt.append(P)
                    s.lc.append(2j * pi * sg * res(P))
                j += 1
            s.lt, s.lc = np.array(s.lt), np.array(s.lc)
            rho = s.lc[0] / (2j * pi)
            s.amp, s.phase = -4 * pi * abs(rho), np.angle(rho)
            h = 0.004
            half = np.arange(h / 2, 9 + eta, h)
            lg = logG0(a, eta, half).real      # G0 is even and real on the real line
            s.x = np.concatenate([-half[::-1], half])
            num = np.cosh(p * s.x / 2) * (1 if not broken else np.cosh(p * s.x / 2))
            s.g = h * np.exp(np.concatenate([lg[::-1], lg])) * num / np.abs(np.cosh(p * s.x) + np.cosh(w)) ** 2

    def __call__(s, r, th):
        """phi, d_theta phi, and |remainder| relative to the surface wave amplitude"""
        E = s.lc * np.exp(-r * np.cosh(s.lt - 1j * th))
        f, g = E.sum(), (E * 1j * r * np.sinh(s.lt - 1j * th)).sum()
        if s.x is not None:
            e = s.g * np.exp(-r * np.cosh(s.x - 1j * th))
            f += e.sum()
            g += (e * 1j * r * np.sinh(s.x - 1j * th)).sum()
        X, Y = r * np.cos(s.a - th), -r * np.sin(s.a - th)
        R = f / s.amp - np.sin(s.k * X + s.phase) * np.exp(s.T * Y)
        return f / s.amp, g / s.amp, abs(R)


# ---------------------------------------------------------------- CLAIM 1: the wedge solution
def claim1():
    say("[1] wedge solution: angle, eta, Robin residual, Neumann residual, phase error, remainder*exp(c r) (max)")
    good = True
    angles = [0.23, 0.4, 0.61, 0.9, 1.2, 1.5, pi / 2, pi / 4, pi / 6, pi / 8, pi / 10] + list(rng.uniform(0.2, 1.55, 6))
    for a in angles:
        for eta in (0.05, 0.7, 2.0):
            W = Wedge(a, eta)
            rob = neu = rem = 0
            rate = 0.95 * min(np.cos(a), np.sin(a), np.sin(2 * a)) if a < 1.57 else 0.0
            for r in (0.3, 1.1, 3.0):
                f, g, _ = W(r, a)
                rob = max(rob, abs(g / r - W.T * f) / (W.T * (abs(f) + 1)))
                f, g, _ = W(r, 0.0)
                neu = max(neu, abs(g / r) / (W.T * (abs(f) + 1)))
            for r in (2.0, 5.0, 10.0):
                for th in (0, a / 2, a):
                    rem = max(rem, W(r, th)[2] * np.exp(rate * r))
            dp = (W.phase - psi(a, eta)) / pi
            dp = abs(dp - round(dp)) * pi
            fine = rob < 1e-7 and neu < 1e-7 and dp < 1e-8 and rem < 1e3 / min(eta, 1) ** 2
            good &= fine
            say("   %.5f %.2f  %.1e %.1e %.1e %.1e%s" % (a, eta, rob, neu, dp, rem, "" if fine else "  <-- FAIL"))
    # edge waves: phi = sum_{|j|<=n} c_|j| exp(-mu r cos(2ja - th)), T = mu sin((2n+1)a)
    for a in (0.12, 0.2, 0.31, 0.5, 1.0):
        for n in range(n_edge(a)[0]):
            S = np.sin((2 * n + 1) * a)
            c = np.ones(n + 1)
            for j in range(1, n + 1):
                q = np.sin((2 * j - 1) * a)
                c[j] = -c[j - 1] * (S - q) / (S + q)
            js = np.arange(-n, n + 1)
            cc = c[abs(js)]
            for r in (0.5, 2.0):
                E = lambda th: cc * np.exp(-r * np.cos(2 * js * a - th))
                dE = lambda th: -E(th) * r * np.sin(2 * js * a - th)
                good &= abs(dE(a).sum() / r - S * E(a).sum()) < 1e-12 and abs(dE(0).sum()) < 1e-12
    # end values of the phase
    for a in angles:
        n, thr = n_edge(a)
        good &= abs(psi(a, 0.0) - pi * (n + 0.5 * thr)) < 1e-9
        good &= abs(psi(a, 14.0) - (pi ** 2 / (8 * a) + pi / 4)) < 1e-9
    # negative control: a wrong amplitude function must violate the Robin condition
    # Lemma 1(c), (d): explicit bounds for G0 on random arguments
    r2, worst = np.random.default_rng(11), 0.0
    for _ in range(40):
        a, eta = r2.uniform(0.2, pi / 2), r2.uniform(0, 4)
        tau = r2.uniform(0, 0.95) * (a + pi / 2)
        t = r2.uniform(-12, 12, 20) + 1j * tau * r2.uniform(-1, 1, 20)
        K0 = 8 / (-np.expm1(-2 * a) * (pi / 2 + a - tau))
        K1 = 2 * np.cosh(tau / 2) ** 2 / a
        worst = max(worst, np.max(np.abs(logG0(a, eta, t).real) / (K0 + K1 * np.abs(t))))
        x = r2.uniform(-12, 12, 20)
        worst = max(worst, np.max(logG0(a, eta, x).real - pi * np.abs(x) / (2 * a)) + 1)
    good &= worst <= 1 + 1e-9
    say("   bounds of Lemma 1(c),(d): largest quotient %.3f (must be at most 1)" % worst)
    bad = []
    for a in (0.61, pi / 6):
        W = Wedge(a, 0.7, broken=True)
        f, g, _ = W(1.1, a)
        bad.append(abs(g / 1.1 - W.T * f) / (W.T * (abs(f) + 1)))
    say("   negative control residuals (must be large):", " ".join("%.1e" % b for b in bad))
    return good and min(bad) > 1e-4


# ---------------------------------------------------------------- CLAIM 2: the coefficient
def claim2():
    mp.mp.dps = 30
    say("[2] coefficient: angle, C(angle), |edges + phase integral -+ 1/4 - C|")
    good = True
    angs = [(mp.pi / (2 * q), q) for q in (1, 2, 3, 4, 5, 6, 7)] + [(mp.mpf(float(x)), 0) for x in rng.uniform(0.12, 1.55, 12)]
    ctl = mp.mpf(9)
    for a, q in angs:
        p = mp.pi / a
        lim = [0, 0.05, 0.3, 1, 3, 10, 40]
        # near u = 0 the integrand is (p^2-1)/3 + O(u^2)
        f = lambda u: (p * mp.coth(p * u) - mp.coth(u)) / mp.sinh(u) if u > 1e-6 else (p * p - 1) / 3
        C = mp.quad(f, lim) / (2 * mp.pi)
        if q:
            edges = [(2 * n + 1) * a for n in range(q // 2)]
            thr = q % 2 == 1
        else:
            edges, n, thr = [], 0, False
            while (2 * n + 1) * a < mp.pi / 2:
                edges.append((2 * n + 1) * a)
                n += 1
        E = sum(1 / mp.sin(e) for e in edges)
        y = p * mp.pi / 4
        # Theta'(eta) = d/d eta arctan(tanh(p eta/2) tan y), zero at a threshold angle or when q is even
        dTh = (lambda e: 0) if q else (lambda e: (p / 2) * mp.sin(2 * y) / (mp.cosh(p * e) + mp.cos(2 * y)))
        I1 = mp.quad(lambda e: mp.sech(e) * dTh(e), [0, 0.02, 0.1, 0.5, 1, 3, 10, 80]) / mp.pi
        K = lambda x: mp.tanh(mp.pi * x / 2) * mp.coth(a * x) - 1 if x > 0 else mp.pi / (2 * a) - 1
        I2 = -mp.quad(lambda x: K(x) * mp.sech(mp.pi * x), [0, 0.2, 1, 3, 25]) / 2
        c = E + I1 + I2 + (mp.mpf(1) / 4 if thr else -mp.mpf(1) / 4)
        err = abs(c - C)
        good &= err < 1e-10
        # negative controls: wrong sign of the 1/4 term, and one edge wave dropped, must both break the identity
        ctl = min(ctl, abs(c - C + (-0.5 if thr else 0.5)), abs(c - 1 / mp.sin(edges[-1]) - C) if edges else 9)
        say("   %.10f %.12f %.1e" % (a, C, err))
        if q:  # closed value at pi/(2q)
            good &= abs(C - sum(mp.csc(j * mp.pi / (2 * q)) for j in range(1, 2 * q)) / 4) < 1e-10
            # published counts of trial waves at pi/(2q): arXiv 2007.15160v1, Theorems 1.5 and 1.6 with (16)
            pub = -sum(mp.quad(lambda t: mp.atan(mp.sqrt(1 - t * t) * mp.cot(j * mp.pi / (2 * q))), [0, 0.9, 0.999, 1])
                       for j in range(1, q)) / mp.pi
            good &= abs(E + pub + (mp.mpf(1) / 4 if thr else -mp.mpf(1) / 4) - C) < 1e-9
    say("   negative controls: smallest defect after a wrong sign or a dropped edge wave: %.3f" % ctl)
    return good and ctl > 0.4


# ---------------------------------------------------------------- Ritz spectra, independent of the formulas above
def dubiner(deg, X, Y):
    """polynomial basis on the reference triangle {x,y>=0, x+y<=1}: values and gradients (scaled recurrences)"""
    # P_i homogenised: L_i(s; t) = t^i P_i(s/t), s = 2x+y-1, t = 1-y
    s, t = 2 * X + Y - 1, 1 - Y
    L = [np.ones_like(X), s]
    Ls = [np.zeros_like(X), np.ones_like(X)]
    Lt = [np.zeros_like(X), np.zeros_like(X)]
    for n in range(1, deg):
        a, b = (2 * n + 1) / (n + 1), n / (n + 1)
        L.append(a * s * L[n] - b * t * t * L[n - 1])
        Ls.append(a * (L[n] + s * Ls[n]) - b * t * t * Ls[n - 1])
        Lt.append(a * s * Lt[n] - b * (2 * t * L[n - 1] + t * t * Lt[n - 1]))
    V, Vx, Vy = [], [], []
    z = 2 * Y - 1
    for i in range(deg + 1):
        al = 2 * i + 1
        J, dJ = [np.ones_like(z), (al + (al + 2) * z) / 2], [np.zeros_like(z), np.full_like(z, (al + 2) / 2)]
        for n in range(1, deg - i):
            c = 2 * n + al
            a1 = 2 * (n + 1) * (n + al + 1) * c
            a2 = (c + 1) * al * al
            a3 = c * (c + 1) * (c + 2)
            a4 = 2 * (n + al) * n * (c + 2)
            J.append(((a2 + a3 * z) * J[n] - a4 * J[n - 1]) / a1)
            dJ.append((a3 * J[n] + (a2 + a3 * z) * dJ[n] - a4 * dJ[n - 1]) / a1)
        for j in range(deg - i + 1):
            nrm = np.sqrt(2.0 * (2 * i + 1) * (i + j + 1))
            V.append(nrm * L[i] * J[j])
            Vx.append(nrm * 2 * Ls[i] * J[j])
            Vy.append(nrm * ((Ls[i] - Lt[i]) * J[j] + L[i] * 2 * dJ[j]))
    return np.array(V), np.array(Vx), np.array(Vy)


class Triangle:
    """surface from (0,0) to (L,0), angles al, be below it"""

    def __init__(s, al, be, L=1.0, deg=40):
        g, w = leggauss(deg + 2)
        g, w = (g + 1) / 2, w / 2
        U, Yq = np.meshgrid(g, g, indexing="ij")
        WW = np.outer(w, w) * (1 - Yq)
        Xq = U * (1 - Yq)
        V, Vx, Vy = dubiner(deg, Xq.ravel(), Yq.ravel())
        W = WW.ravel()
        h = L / (1 / np.tan(al) + 1 / np.tan(be))
        ax = h / np.tan(al)
        # map: (X,Y) -> (L X + ax Y, -h Y)
        gx = Vx / L
        gy = -(Vy - ax * gx) / h
        s.K = ((gx * W) @ gx.T + (gy * W) @ gy.T) * L * h
        s.M = (V * W) @ V.T * L * h
        S, _, _ = dubiner(deg, g, 0 * g)
        s.B = (S * w) @ S.T * L

    def levels(s, T):
        E = eigh(s.K - T * s.B, s.M, eigvals_only=True, subset_by_value=(-np.inf, 0.0))
        return np.sqrt(-E[E < 0])


class Trapezoid(Triangle):
    """cross-section {-h<y<0, -y cot(al) < x < L + y cot(be)}, walls straight near the shore, flat bottom"""

    def __init__(s, al, be, L=1.0, h=0.5, n=26):
        g, w = leggauss(n + 8)
        g, w = (g + 1) / 2, w / 2
        P, dP = np.zeros((n, len(g))), np.zeros((n, len(g)))
        for i in range(n):
            c = np.zeros(i + 1)
            c[i] = np.sqrt(2 * i + 1)
            P[i] = np.polynomial.legendre.legval(2 * g - 1, c)
            dP[i] = 2 * np.polynomial.legendre.legval(2 * g - 1, np.polynomial.legendre.legder(c)) if i else 0
        ca, cb = 1 / np.tan(al), 1 / np.tan(be)
        Sg, Tg = np.meshgrid(g, g, indexing="ij")
        w0 = L - h * Tg * (ca + cb)          # x = h t ca + s w0, y = -h t
        xt = h * ca - Sg * h * (ca + cb)
        V = np.einsum("ia,jb->ijab", P, P).reshape(n * n, -1)
        Vs = np.einsum("ia,jb->ijab", dP, P).reshape(n * n, -1)
        Vt = np.einsum("ia,jb->ijab", P, dP).reshape(n * n, -1)
        w0, xt = w0.ravel(), xt.ravel()
        gx = Vs / w0
        gy = -(Vt - xt * gx) / h
        W = np.outer(w, w).ravel() * w0 * h
        s.K, s.M = (gx * W) @ gx.T + (gy * W) @ gy.T, (V * W) @ V.T
        P0 = np.array([np.sqrt(2 * i + 1) * (-1) ** i for i in range(n)])
        s.B = np.kron(np.eye(n) * L, np.outer(P0, P0))


_phase = {}


def phase_table(a):
    if a not in _phase:
        e = np.linspace(0, 12, 1201)
        _phase[a] = CubicSpline(e, [psi(a, x) for x in e])
    return _phase[a]


def predicted(al, be, L, T):
    """all predicted levels mu: edge levels and k L + Psi = pi n"""
    fa, fb = phase_table(al), phase_table(be)
    (na, ta), (nb, tb) = n_edge(al), n_edge(be)
    out = [T / np.sin((2 * n + 1) * al) for n in range(na)] + [T / np.sin((2 * n + 1) * be) for n in range(nb)]
    nu0 = na + nb + 0.5 * (ta + tb)
    Xt = T * L / pi + 0.5 + pi / 8 * (1 / al + 1 / be)
    first = int(nu0) if (ta and tb) else int(np.floor(nu0)) + 1
    n = np.arange(first, int(np.ceil(Xt - 1e-12)))
    k = np.clip((pi * n - pi * nu0) / L, 0, T * (1 - 1e-12))
    for _ in range(60):
        eta = np.minimum(np.arctanh(k / T), 12.0)
        new = np.clip((pi * n - fa(eta) - fb(eta)) / L, 0, T * (1 - 1e-15))
        done = np.max(np.abs(new - k), initial=0) < 1e-12 * T
        k = new
        if done:
            break
    return np.sort(np.concatenate([out, np.sqrt((T - k) * (T + k))]))[::-1], Xt


def C_num(a):
    p = pi / a
    u, w = composite(0, 40, 800)
    f = np.where(u < 1e-5, (p * p - 1) / 3, (p / np.tanh(p * np.maximum(u, 1e-5)) - 1 / np.tanh(np.maximum(u, 1e-5))) / np.sinh(np.maximum(u, 1e-5)))
    return np.sum(w * f) / (2 * pi)


def count(mu, M):
    return int(np.sum(np.ceil(M * np.asarray(mu) / pi)))


def two_terms(al, be, L, M, T):
    return L * M / (4 * pi) * T * T + (L / (2 * pi) + M / pi * (C_num(al) + C_num(be))) * T


# ---------------------------------------------------------------- CLAIM 3: planar levels and index
def claim3():
    say("[3] planar levels of the Robin operator, Ritz against prediction")
    say("    angles, T, number Ritz, number predicted, dist(X,Z), max |mu-mu_pred| for mu>0.5T, for 0.25T<mu<0.5T")
    good = True
    cases = [(0.6, 0.95), (0.45, 1.2), (pi / 6, pi / 6), (pi / 6, 0.8), (pi / 4, 1.0), (1.3, 1.4), (0.35, 0.9)]
    for al, be in cases:
        tri = Triangle(al, be)
        hist = []
        for T in (16.0, 21.3, 26.1):
            mu = tri.levels(T)
            pr, X = predicted(al, be, 1.0, T)
            dist = abs(X - round(X))
            m = min(len(mu), len(pr))
            d = np.abs(mu[:m] - pr[:m])
            e1 = d[pr[:m] > 0.5 * T].max()
            sel = (pr[:m] <= 0.5 * T) & (pr[:m] > 0.25 * T)
            e2 = d[sel].max() if sel.any() else 0
            hist.append(e1)
            fine = len(mu) == len(pr) and e1 < 0.03 and e2 < 0.01
            good &= fine
            say("    %.4f %.4f %5.1f  %d %d  %.2f  %.1e %.1e%s" % (al, be, T, len(mu), len(pr), dist, e1, e2, "" if fine else "  <-- FAIL"))
        good &= hist[-1] < hist[0] / 5       # the error must fall as T grows
    # number of planar levels for many T, also close to the jumps of X(T)
    r3, tot, off, far = np.random.default_rng(12), 0, 0, 0
    for al, be in ((0.6, 0.95), (0.5, 1.3), (pi / 6, 0.7)):
        tri = Triangle(al, be, deg=36)
        for T in np.sort(r3.uniform(15, 27, 30)):
            n1 = len(tri.levels(T))
            pr, X = predicted(al, be, 1.0, T)
            tot += 1
            off += n1 != len(pr)
            far += n1 != len(pr) and abs(X - round(X)) > 0.05
            good &= abs(n1 - len(pr)) <= 1
    say("    number of planar levels at %d random T: %d mismatches, %d of them with dist(X,Z) > 0.05" % (tot, off, far))
    good &= far == 0
    # negative control: phase replaced by its mass-zero value at all k (no dependence on the oblique angle)
    al, be, T = 0.6, 0.95, 21.3
    mu = Triangle(al, be).levels(T)
    n0 = sum(n_edge(x)[0] for x in (al, be))
    k = pi * np.arange(n0 + 1, n0 + 4) - sum(pi ** 2 / (8 * x) + pi / 4 for x in (al, be))
    wrong = np.abs(np.sqrt(T * T - k * k) - mu[n0:n0 + 3]).max()
    right = np.abs(predicted(al, be, 1.0, T)[0][n0:n0 + 3] - mu[n0:n0 + 3]).max()
    say("    negative control: constant phase gives error %.1e, true phase %.1e" % (wrong, right))
    return good and wrong > 20 * right


# ---------------------------------------------------------------- CLAIM 4: the counting law
def claim4():
    say("[4] true counts (Ritz) N(T), predicted sum, two terms")
    good = True
    for al, be, M in ((0.6, 0.95, 1.0), (0.45, 1.2, 2.0), (pi / 6, 1.1, 1.5)):
        tri = Triangle(al, be)
        for T in (12.0, 18.0, 24.0, 28.0):
            N, Np, tw = count(tri.levels(T), M), count(predicted(al, be, 1.0, T)[0], M), two_terms(al, be, 1.0, M, T)
            fine = N == Np and abs(N - tw) < 0.5 * T ** (2 / 3)
            good &= fine
            say("    %.4f %.4f M=%.1f T=%4.1f  %d %d %.2f%s" % (al, be, M, T, N, Np, tw, "" if fine else "  <-- FAIL"))
    say("    predicted levels at large T: max |N - two terms| / T^(2/3) over [lo, 2 lo], lo = 200, 800, 3200, 12800")
    for al, be, L, M in ((0.6, 0.95, 1.0, 1.0), (0.31, 1.2, 1.3, 0.7), (1.1, 1.4, 1.0, 2.0), (pi / 6, pi / 10, 1.0, 1.0), (pi / 6, 0.5, 1.0, 1.0)):
        c1 = L / (2 * pi) + M / pi * (C_num(al) + C_num(be))
        row, ctl = [], 0
        for lo in (200, 800, 3200, 12800):
            w, mean = 0, []
            for T in lo * (1 + rng.uniform(0, 1, 60)):
                r = count(predicted(al, be, L, T)[0], M) - L * M / (4 * pi) * T * T - c1 * T
                w = max(w, abs(r) / T ** (2 / 3))
                mean.append(r / T)
                ctl = abs(r + 0.05 * T) / T ** (2 / 3)
            row.append(w)
        mean = np.mean(mean)
        fine = max(row) < 0.25 and row[-1] < row[0] and abs(mean) < 5e-4
        good &= fine and ctl > 1.0
        say("    %.4f %.4f " % (al, be), " ".join("%.3f" % v for v in row), "| mean remainder/T at the largest T: %.1e | control, coefficient off by 0.05: %.2f" % (mean, ctl), "" if fine else "  <-- FAIL")
    # Lemma 11 with its explicit constant: |sum s(F(n))| <= 16 (C l lam^(1/3) + lam^(-1/2)), F'' between lam and C lam
    r4, worst = np.random.default_rng(13), 0.0
    for _ in range(400):
        lam, ell, C = 10 ** r4.uniform(-7, 0), int(10 ** r4.uniform(0, 5)), 10 ** r4.uniform(0, 1)
        n = np.arange(ell + 1.0)
        # F'' = lam (1 + (C-1) n/l)
        F = r4.uniform() + r4.uniform() * n + lam * (n * n / 2 + (C - 1) * n ** 3 / (6 * max(ell, 1)))
        worst = max(worst, abs(np.sum(np.ceil(F) - F - 0.5)) / (16 * (C * ell * lam ** (1 / 3) + lam ** -0.5)))
    say("    Lemma 11, 400 random cases: largest quotient of sum and bound %.3f (must be at most 1)" % worst)
    good &= worst <= 1
    return good


# ---------------------------------------------------------------- CLAIM 5: general cross-sections
def claim5():
    good = True
    say("[5] rectangular tank (right angles), exact spectrum: max |N - two terms| / T^(2/3) on [lo, 2 lo]")
    L, M, H = 1.0, 1.4, 0.3
    row = []
    for lo in (50, 200, 800, 3200):
        w = 0
        for T in lo * (1 + rng.uniform(0, 1, 40)):
            kap = brentq(lambda k: k * np.tanh(k * H) - T, T, T + 5)
            j = np.arange(0, int(kap * L / pi) + 1)
            N = np.ceil(M / pi * np.sqrt(np.maximum(kap ** 2 - (pi * j / L) ** 2, 0))).sum()
            w = max(w, abs(N - two_terms(pi / 2, pi / 2, L, M, T)) / T ** (2 / 3))
        row.append(w)
    good &= max(row) < 0.3 and row[-1] < row[0]
    say("   ", " ".join("%.3f" % v for v in row))
    say("    trapezoidal and right-angled sections, depth 0.5: number Ritz, predicted, max |mu-mu_pred| for mu>0.5T, N true, two terms")
    for al, be, M in ((0.9, 1.3, 1.0), (pi / 2, 0.8, 1.0), (pi / 2, 1.1, 2.0)):
        tz = Trapezoid(al, be)
        for T in (14.0, 20.0, 25.0):
            mu = tz.levels(T)
            pr, X = predicted(al, be, 1.0, T)
            m = min(len(mu), len(pr))
            e1 = np.abs(mu[:m] - pr[:m])[pr[:m] > 0.5 * T].max()
            N, tw = count(mu, M), two_terms(al, be, 1.0, M, T)
            fine = len(mu) == len(pr) and N == count(pr, M) and e1 < 0.005 and abs(N - tw) < 0.5 * T ** (2 / 3)
            good &= fine
            say("    %.4f %.4f %4.1f  %d %d  %.1e  %d %.2f%s" % (al, be, T, len(mu), len(pr), e1, N, tw, "" if fine else "  <-- FAIL"))
    return good


if __name__ == "__main__":
    text = {1: "explicit wedge solution, phase and edge waves at every tested angle",
            2: "edge waves plus phase integral equal C(angle)",
            3: "planar levels and their number agree with the prediction",
            4: "two-term law with T^(2/3) remainder in triangular prisms",
            5: "same law for other cross-sections and right angles"}
    res = {}
    only = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5]     # optional: a subset of the claims
    for i, f in enumerate((claim1, claim2, claim3, claim4, claim5), 1):
        if i not in only:
            continue
        res[i] = bool(f())
        say("    (%.0f s)" % (time.time() - t00))
    for i in res:
        say("CLAIM %d: %s  %s" % (i, "PASS" if res[i] else "FAIL", text[i]))
    sys.exit(0 if all(res.values()) else 1)
