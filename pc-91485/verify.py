"""Checks for 'The first correction to the fastest exact transfer time converges'.

Theorems 1 and 2 (claims 1 and 2) rest on the written proof in proof.md.  The program
tests the explicit inequalities and constructions that the proof is made of.  Each line
says what was tested, and claims 1 and 2 are reported as PROOF ONLY.  Run: python3 -I verify.py   (numpy and mpmath, about a minute)
"""
import sys
from fractions import Fraction
import numpy as np
import mpmath as mp

mp.mp.dps = 50
RNG = np.random.default_rng(20261230)
results, notes = {}, []


def say(text):
    print(text, flush=True)


# ---------------------------------------------------------------- profile (Section 3)
def q_of(z, k=15.0):
    """Solve q - k/sqrt(q) = z by Newton's method."""
    z = np.asarray(z, float)
    q = np.maximum(z, 1.0) + 1.0
    for _ in range(60):
        q = np.maximum(q - (q - k / np.sqrt(q) - z) / (1 + 0.5 * k * q**-1.5), 0.3)
    return q


def log_phi(z, z1, k=15.0, edge=6):
    """Logarithm of the profile without the normalisation 1/Z."""
    q = q_of(z, k)
    return edge * np.log((z1 - z) / (z1 + 15)) + edge * np.log(z + 15) - k * np.log(q) - 4 / 3 * q**1.5


def R_of(z, z1, k=15.0):
    """R = a' + a^2/4 - z with a = (log phi)', from the derivatives, not from the expanded form."""
    q = q_of(z, k)
    dq = 1 / (1 + 0.5 * k * q**-1.5)
    a = 6 / (z + 15) - 6 / (z1 - z) - 2 * np.sqrt(q)
    da = -6 / (z + 15)**2 - 6 / (z1 - z)**2 - dq / np.sqrt(q)
    return da + a * a / 4 - z, q


def grid(z1, n=60000):
    e = np.geomspace(1e-7, 1, 3000)
    return np.concatenate([-15 + e, np.linspace(-13.999, min(z1 - 1.001, 200), n),
                           np.geomspace(min(z1 - 1.001, 200), z1 - 1.0005, n), z1 - e[::-1]])


def check_profile():
    ok, worst = True, np.inf
    for z1 in (64.0, 65.0, 80.0, 200.0, 1e3, 1e4, 1e6):
        r, q = R_of(grid(z1), z1)
        worst = min(worst, float(np.min(r * np.sqrt(q))))
    ok &= worst >= 5
    # the logarithmic derivative of the closed form, by differences in 50 digits
    dev = 0
    for z0 in (-14.5, -3, 0, 5, 40, 63):
        z0, z1 = mp.mpf(z0), mp.mpf(64)
        def lp(x):
            qq = mp.findroot(lambda t: t - 15 / mp.sqrt(t) - x, mp.mpf(float(q_of(float(x)))))
            return 6 * mp.log((z1 - x) / (z1 + 15)) + 6 * mp.log(x + 15) - 15 * mp.log(qq) - mp.mpf(4) / 3 * qq**1.5
        e = mp.mpf(10)**-15
        d = (lp(z0 + e) - lp(z0 - e)) / (2 * e)
        qq = mp.findroot(lambda t: t - 15 / mp.sqrt(t) - z0, mp.mpf(float(q_of(float(z0)))))
        dev = max(dev, abs(d - (6 / (z0 + 15) - 6 / (z1 - z0) - 2 * mp.sqrt(qq))))
    ok &= dev < mp.mpf(10)**-20
    # negative control: without the term 15/sqrt(q) the inequality fails
    r, _ = R_of(grid(1e3), 1e3, k=1e-9)
    neg = float(np.min(r)) < 0
    say(f"  profile: smallest sampled R*sqrt(q) = {worst:.3f} (needed 5), derivative error {mp.nstr(dev, 2)}")
    say(f"  negative control, profile without the 15/sqrt(q) term violates the inequality: {neg}")
    return ok and neg


# ---------------------------------------------------------------- lattice facts (Sections 1, 2, 4)
def polymul(a, b):
    c = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def check_edge_polynomial():
    from math import comb
    A = [Fraction(0)] * 8
    B = [Fraction(0)] * 8
    for i in range(8):
        A[i] -= comb(7, i) * (-1)**(7 - i)
        B[i] += comb(7, i)
    A[7] += 1
    B[7] -= 1
    c = polymul(A, B)
    want = {12: 49, 10: 49, 8: 49, 6: -35, 4: 21, 2: -7, 0: 1}
    ok = all(c[i] == want.get(i, 0) for i in range(len(c)))
    ok &= Fraction(2**7 - 1, 49) > 2
    say(f"  edge polynomial of Lemma 10(c), exact coefficients: {ok}")
    return ok


def strip(l, t):
    """First site, probabilities and inner currents of the strip protocol with integer width l."""
    th = np.pi / l
    v = np.sin(2 * th) / th
    a = int(np.floor(v * t)) + 1
    j = np.arange(a, a + l)
    b = np.sin(th * (j - v * t))**2
    return a, 8 / (3 * l) * b**2, 16 / (3 * l) * (b[:-1] * b[1:] - b[0] * b[-1]), v


def check_strip():
    ok = True
    for l in (3, 4, 5, 7, 12, 40):
        for t in RNG.uniform(0, 20, 200):
            a, p, F, v = strip(l, t)
            ok &= abs(p.sum() - 1) < 1e-12 and F.min() > -1e-14
            ok &= bool(np.all(F <= 2 * np.sqrt(p[:-1] * p[1:]) + 1e-14))
            e = 1e-6
            if np.floor(v * (t - e)) == np.floor(v * (t + e)):
                dp = (strip(l, t + e)[1] - strip(l, t - e)[1]) / (2 * e)
                G = np.concatenate([[0], F, [0]])
                ok &= np.max(np.abs(dp - (G[:-1] - G[1:]))) < 1e-7
    for N in [1, 2, 3, 5, 8, 9, 27, 28, 10**3, 10**4, 10**6, 10**9]:
        l = next(m for m in range(int(N**(1 / 3)) - 1, 10**7) if m >= 1 and m**3 >= N) + 2
        th = np.pi / l
        ok &= (N + l) * th / np.sin(2 * th) <= N / 2 + 11 * (N**(1 / 3) + 1)
    return ok


def amplitude_run(N, l):
    """Integrate the amplitude equation with the controls obtained from the collected strip path."""
    v = strip(l, 0.0)[3]
    T = (N + l) / v
    shift = l            # site j of the chain is site j + l of the strip run

    def controls(t):
        a, p, F, _ = strip(l, t)
        P, J = np.zeros(N + 1), np.zeros(N)
        for i in range(l):
            P[min(max(a + i - shift, 0), N)] += p[i]
        for i in range(l - 1):
            s = a + i - shift
            if 0 <= s < N:
                J[s] = F[i]
        d = 2 * np.sqrt(P[:-1] * P[1:])
        return np.divide(J, d, out=np.zeros(N), where=d > 0)

    def rhs(u, x):
        y = np.zeros(N + 1)
        y[1:] += u * x[:-1]
        y[:-1] -= u * x[1:]
        return y
    x = np.zeros(N + 1)
    x[0] = 1
    cuts = [k / v for k in range(0, N + l + 1)]
    lo, hi = 1.0, 0.0
    for t0, t1 in zip(cuts[:-1], cuts[1:]):
        m = 60
        dt = (t1 - t0) / m
        for i in range(m):
            t = t0 + i * dt
            ua, ub, uc = controls(t + 1e-12), controls(t + dt / 2), controls(t + dt - 1e-12)
            lo, hi = min(lo, ub.min()), max(hi, ub.max())
            k1 = rhs(ua, x)
            k2 = rhs(ub, x + dt / 2 * k1)
            k3 = rhs(ub, x + dt / 2 * k2)
            k4 = rhs(uc, x + dt * k3)
            x = x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return x[-1]**2, lo, hi, T


def check_exchange():
    ok = True
    for _ in range(200):
        n = 30
        p = RNG.dirichlet(np.full(n, 0.3))
        # q: move random parts of p to the left
        q = np.zeros(n)
        for i in range(n):
            w = RNG.dirichlet(np.full(i + 1, 0.3))
            q[:i + 1] += p[i] * w
        i, k, left = n - 1, n - 1, True
        pp, qq = p.copy(), q.copy()
        while i >= 0 and k >= 0:            # monotone coupling from the right
            m = min(pp[i], qq[k])
            if m > 1e-13:
                left &= k <= i
            pp[i] -= m
            qq[k] -= m
            if pp[i] <= qq[k]:
                i -= 1
            else:
                k -= 1
        ok &= left
    return ok


def check_coarse():
    """Lemma 5 at fixed time: (d_s G - M(rho)) / (eta^2 rho) stays bounded as eta decreases."""
    sup = {}
    y = np.linspace(-3, 3, 121)

    def k(x):
        return 0.5 / np.cosh(x)**2
    for eta in (0.4, 0.2, 0.1, 0.05):
        worst = -np.inf
        for trial in range(40):
            z = np.arange(-40, 40, eta) if trial % 4 == 3 else np.arange(-4, 4, eta)
            if trial % 4 == 0:
                p = np.exp(-z**2 / RNG.uniform(0.1, 4))
            elif trial % 4 == 1:
                p = RNG.random(z.size)**RNG.integers(1, 12)
            elif trial % 4 == 2:
                p = np.where(RNG.random(z.size) < 0.2, RNG.random(z.size), 0) + 1e-9
            else:
                p = np.exp(RNG.uniform(-1, 1) * z)      # nearly saturates the inequality
            p = p / p.sum()
            u = 1.0 if trial % 2 else RNG.uniform(-1, 1, z.size - 1)
            F = 2 * u * np.sqrt(p[:-1] * p[1:])
            Y = y[:, None] - z[None, :]
            th = np.tanh(Y)
            s2 = 1 / np.cosh(Y)**2
            rho = (k(Y) * p).sum(1)
            r1 = (-s2 * th * p).sum(1)
            r2 = ((2 * s2 * th**2 - s2 * s2) * p).sum(1)
            # difference of tanh in product form, without loss of digits
            kap = 0.5 * np.sinh(eta) / (np.cosh(Y[:, :-1]) * np.cosh(Y[:, 1:]))
            Gs = ((kap * F).sum(1) - 2 * eta * rho) / eta**3
            M = r2 / 3 - r1**2 / (4 * rho)
            worst = max(worst, float(np.max((Gs - M) / (eta**2 * rho))))
        sup[eta] = worst
    ok = 0 < max(sup.values()) < 1.0
    say("  coarse graining: largest (d_s G - M)/(eta^2 rho) for eta = 0.4, 0.2, 0.1, 0.05: "
        + ", ".join(f"{v:.3f}" for v in sup.values()))
    return ok


# ---------------------------------------------------------------- packet on a lattice (Corollary 11)
GX, GW = np.polynomial.legendre.leggauss(12)


def packet_margin(S, z1, rel_h, off, edge=6, k=15.0):
    """Smallest (2 sqrt(P-P+) - F)/(2 h U) over all cuts inside the support, and the smallest F."""
    h = rel_h * S**(1 / 3)
    c = (np.arange(int(np.floor(-15 / rel_h)) - 2, int(np.ceil(z1 / rel_h)) + 2) + off) * rel_h
    c = c[(c > -15) & (c < z1)]
    l0 = log_phi(c, z1, k, edge)

    def mass(lo, hi):
        lo, hi = np.maximum(lo, -15), np.minimum(hi, z1)
        x = (hi + lo)[:, None] / 2 + (hi - lo)[:, None] / 2 * GX
        x = np.clip(x, -15 + 1e-14, z1 - 1e-12)      # nodes of cells beyond the ends have weight zero
        return ((hi - lo)[:, None] / 2 * GW * np.exp(log_phi(x, z1, k, edge) - l0[:, None])).sum(1) / rel_h
    root = np.sqrt(mass(c - rel_h, c) * mass(c, c + rel_h))
    cur = 1 + h**2 * c / (6 * S**(2 / 3))
    return float(np.min(root - cur)), float(np.min(cur))


def check_packet():
    ok, worst = True, np.inf
    # the S-derivative of the right mass, by differences, against zeta U/(3 S^(2/3)), unnormalised
    def mass(S, y, z1=64.0):
        e = np.linspace(y / S**(1 / 3), z1, 400)
        x = (e[1:] + e[:-1])[:, None] / 2 + (e[1:] - e[:-1])[:, None] / 2 * GX
        return float(((e[1:] - e[:-1])[:, None] / 2 * GW * np.exp(log_phi(x, z1))).sum())
    for S, y in ((0.02, 0.5), (0.3, 2.0), (1.0, -3.0)):
        e, z = 1e-5 * S, y / S**(1 / 3)
        num = (mass(S + e, y) - mass(S - e, y)) / (2 * e)
        ok &= abs(num / (z * np.exp(float(log_phi(z, 64.0))) * S**(-1 / 3) / (3 * S**(2 / 3))) - 1) < 1e-6
    say(f"  formula for the time derivative of the right mass of the packet: {ok}")
    for z1 in (64.0, 150.0):
        for S in (1e-4, 0.03, 1.0):
            for rel_h in (1 / 200, 1 / 400):
                for off in (0.0, 0.03, 0.31, 0.5, 0.97):
                    m, f = packet_margin(S, z1, rel_h, off)
                    worst = min(worst, m)
                    ok &= m > 0 and f > 0
    neg = packet_margin(1.0, 64.0, 1 / 400, 0.31, edge=3)[0] < 0
    say(f"  packet on the lattice: smallest margin over all cuts {worst:.2e} (must be positive)")
    say(f"  negative control, the same packet with cubic ends violates the current bound: {neg}")
    return ok and neg


# ---------------------------------------------------------------- start comparison (Lemma 14, (6.2))
def compare(s0, R0, lam, shift=1.0):
    """Logarithms of the three ratios in Lemma 14 and (6.2).  shift=0 removes the delay delta."""
    z1, l3 = lam**2 + 10, s0**(1 / 3)
    g = np.concatenate([np.linspace(-15 + 1e-9, 30, 20001), np.geomspace(30.001, z1 - 1e-6, 500001)])
    lp = log_phi(g, z1)
    # lower sums for the packet that has to dominate, trapezoid for the normalisation
    dl = np.log(np.diff(g))
    low = np.minimum(lp[1:], lp[:-1]) + dl
    lG = np.append(np.logaddexp.accumulate(low[::-1])[::-1], -np.inf)
    up = np.maximum(lp[1:], lp[:-1]) + dl
    lZ = np.logaddexp.reduce(up)
    uG = np.append(np.logaddexp.accumulate(up[::-1])[::-1], -np.inf) - np.logaddexp.reduce(low)
    delta = R0 * l3
    S2 = (delta / z1)**3
    lA = lambda y: np.interp(y / (s0 + S2)**(1 / 3), g, lG - lZ, left=(lG - lZ)[0])
    yR, lk = lam**2 * s0 / 4, -lam**3 * s0 / 6 - lam * delta / 2
    y = np.linspace(-15 * (s0 + S2)**(1 / 3), yR, 40001)
    x = np.maximum(y / l3, 1.0)
    mu = np.minimum(2 * np.sqrt(x) / l3, lam)
    m1 = np.max(np.log(2) - mu * (y + shift * delta) + mu**3 * s0 / 12 - lA(y))
    y = yR + np.linspace(0, 4 / lam, 101)
    m1 = max(m1, np.max(np.log(2) - lam * (yR + shift * delta) + lam**3 * s0 / 12 - lA(y)))
    v = np.linspace(0, (z1 - 1e-6) / lam, 40001)
    m2 = max(np.max(lk + np.interp(v * lam, g, uG) - lA(yR + v)), lk - lA(np.array([yR]))[0])
    m3 = np.inf
    for sig in np.geomspace(lam**-3, 1, 300):
        yc = yR + lam**2 * sig / 4 + np.linspace(0, 4 / lam, 9)
        lU = lk - np.log(sig) / 3 + log_phi((yc - yR) / sig**(1 / 3), z1) - lZ
        lE = -lam**3 * s0 / 6 - shift * lam * delta - lam**3 * sig / 6
        m3 = min(m3, float(np.min(lU - lE)) - 4 * np.log(lam))
    return float(m1), float(m2), float(m3)


def check_compare():
    ok = True
    for s0, R0, lam in [(0.1, 25, 300), (0.01, 25, 800), (0.001, 25, 2500), (1e-6, 25, 20000)]:
        a, b, c = compare(s0, R0, lam)
        good = a < np.log(0.5) and b < np.log(0.5) and c > 0
        ok &= good
        say(f"  s0={s0:g} R0={R0} lambda={lam}: largest sampled log(H/A) {a:.2f} and log(kappa U/A) {b:.1f}, "
            f"smallest sampled log(kappa U/(lambda^4 E)) {c:.1f}: {good}")
    a, _, c = compare(0.1, 25, 300, shift=0.0)
    neg = a > 0 and c < 0
    say(f"  negative control, without the delay delta both comparisons fail: {neg}")
    return ok and neg


# ---------------------------------------------------------------- the right cut on the lattice (Section 6)
def gl_nodes(n):
    x, w = [], []
    for r in np.polynomial.legendre.leggauss(n)[0]:
        r = mp.mpf(float(r))
        for _ in range(4):          # Newton steps from the double precision node
            d = n * (r * mp.legendre(n, r) - mp.legendre(n - 1, r)) / (r * r - 1)
            r -= mp.legendre(n, r) / d
        d = n * (r * mp.legendre(n, r) - mp.legendre(n - 1, r)) / (r * r - 1)
        x.append(r)
        w.append(2 / ((1 - r * r) * d * d))
    assert abs(sum(w) - 2) < mp.mpf(10)**-40
    return x, w


def check_cut():
    """Worst admissible tail rho = lambda G, G = 2 exp(-lambda (y+delta+s0 s) + lambda^3 s/12).
    The currents are time differences of the mass to the right of a moving cut."""
    x12, w12 = gl_nodes(14)
    m = mp.mpf
    s0, R0, lam = m(1) / 10, 25, m(300)
    delta = R0 * mp.cbrt(s0)
    z1, yR = lam**2 + 10, lam**2 * s0 / 4
    kap0 = mp.exp(-lam**3 * s0 / 6 - lam * delta / 2)
    h = 1 / lam**3 / 20

    def quad(f, a, b, n=1):
        tot = m(0)
        for i in range(n):
            lo, hi = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
            tot += (hi - lo) / 2 * sum(w * f((hi + lo) / 2 + (hi - lo) / 2 * x) for x, w in zip(x12, w12))
        return tot

    def q(z):
        t = m(float(q_of(float(z))))
        for _ in range(4):
            t -= (t - 15 / mp.sqrt(t) - z) / (1 + m(15) / 2 * t**(-m(3) / 2))
        return t

    def phi0(z):
        t = q(z)
        return ((z1 - z) / (z1 + 15) * (z + 15))**6 * t**-15 * mp.exp(-m(4) / 3 * t * mp.sqrt(t))
    Z = quad(phi0, m(-15), m(0), 10) + quad(phi0, m(0), m(30), 20)
    W0 = lambda x: 1 - (35 * x**4 - 84 * x**5 + 70 * x**6 - 20 * x**7) if 0 < x < 1 else m(x <= 0)
    w0 = lambda x: 140 * x**3 * (1 - x)**3 if 0 < x < 1 else m(0)
    B = lambda s: yR + 1 / lam + lam**2 * (s - s0 + lam**-3) / 4
    G = lambda s, y: 2 * mp.exp(-lam * (y + delta + s0 * s) + lam**3 * s / 12)

    def beta(s):
        return quad(lambda x: G(s, B(s) + x / lam) * w0(x), m(0), m(1), 2)

    def g(s, y, b):
        x = lam * (y - B(s))
        return lam * G(s, y) * W0(x) + b * lam * w0(x - 1)

    def H(s, y, b):
        x = lam * (y - B(s))
        tail = m(0)
        if x < 1:            # integral of rho X_R from y, by parts
            tail = G(s, y) * W0(x) - quad(lambda t: G(s, B(s) + t / lam) * w0(t), max(x, m(0)), m(1), 2)
        return tail + b * W0(x - 1)

    def test(kap):
        worst, low = mp.inf, mp.inf
        for s in (s0, s0 + lam**-3, m('0.25'), m('0.4')):
            sig = s - s0 + lam**-3
            b, c3 = beta(s), mp.cbrt(sig)
            for i in range(17):
                y = B(s) + (-1 + m(4) * i / 16) / lam
                dt = m(10)**-12                       # in units of the time W^3 s, y moves by -2h dt
                hp = H(s + h**3 * dt, y - 2 * h * dt, beta(s + h**3 * dt))
                hm = H(s - h**3 * dt, y + 2 * h * dt, beta(s - h**3 * dt))
                Fg = (hp - hm) / (2 * dt)
                U = lambda t: phi0((t - yR) / c3) / (Z * c3)
                FU = 2 * h * U(y) * (1 + h * h * (y - yR) / c3 / (6 * c3**2))
                Pg = [quad(lambda t: g(s, t, b), y - h, y), quad(lambda t: g(s, t, b), y, y + h)]
                PU = [quad(U, y - h, y), quad(U, y, y + h)]
                P = [Pg[r] + kap * PU[r] for r in (0, 1)]
                F = Fg + kap * FU
                worst = min(worst, (2 * mp.sqrt(P[0] * P[1]) - F) / (h**3 * kap * U(y)))
                low = min(low, F)
        return worst, low
    a, low = test(kap0)
    neg = test(kap0 * mp.exp(-lam * delta))[0] < 0
    say(f"  right cut, lambda=300, 68 cuts, 50 digits: smallest margin/(h^3 kappa U) = {mp.nstr(a, 4)}, "
        f"smallest current positive: {low > 0}")
    say(f"  negative control, second packet too small: the bound fails: {neg}")
    return a > 0 and low > 0 and neg


def main():
    say("Profile (Lemma 9)")
    c3 = check_profile()
    say("Lattice lemmas (Lemmas 3, 4, 5, 10)")
    e, st, ex, co = check_edge_polynomial(), check_strip(), check_exchange(), check_coarse()
    say(f"  strip protocol currents, balance and duration bound with C1 = 11: {st}")
    say(f"  monotone coupling moves mass to the left only: {ex}")
    fid, lo, hi, T = amplitude_run(12, 4)
    run = fid > 1 - 1e-6 and lo >= -1e-12 and hi <= 1 + 1e-12
    say(f"  amplitude equation, 12 bonds, T = {T:.3f}: arrival probability 1 - {1 - fid:.1e}, "
        f"controls in [{lo:.3f}, {hi:.3f}]")
    say("Packet on the lattice (Corollary 11)")
    pk = check_packet()
    say("Start and cut comparisons (Lemma 14, inequality (6.2))")
    cp = check_compare()
    say("Middle phase at the cut (Proposition 13)")
    cut = check_cut()
    everything = c3 and e and st and ex and co and run and pk and cp and cut
    lines = [
        (1, everything, "existence, positivity and formula of the limit are proved in proof.md, not tested. All ingredients tested below passed"),
        (2, run and st and pk and cut, "controls in [0,1] and vanishing error are proved in proof.md, not tested. All constructed currents tested were nonnegative"),
        (3, c3, "profile inequality of Lemma 9(i) on dense grids for seven values of zeta_1"),
        (4, e and st and ex and co and run, "edge polynomial (exact), point transfers, exchange, coarse graining (samples)"),
        (5, cp, "start packet dominates and second packet dominates at the cut, four parameter sets (samples)"),
        (6, pk and cut, "lattice current bound for the packet at every cut and for the truncated tail at the cut (samples)"),
    ]
    for n, good, text in lines:
        # claims 1 and 2 are theorems about a limit, a program cannot pass them
        word = "FAIL (an ingredient failed)" if not good else "PROOF ONLY" if n <= 2 else "PASS"
        say(f"CLAIM {n}: {word} ({text})")
    return 0 if all(g for _, g, _ in lines) else 1


if __name__ == "__main__":
    sys.exit(main())
