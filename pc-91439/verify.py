"""Checker for: unit coupling stabilizes every synchronous critical cycle of two aging-law sliders.

Run from this folder:  python3 -I verify.py
Three kinds of checks are kept apart in the output.
  EXACT    symbolic identities (sympy) or rational arithmetic (fractions). These are steps of the proof.
  SAMPLED  numerical tests of a proved statement at finitely many points. They support the proof, they do not replace it.
  CONTROL  a wrong input that has to be rejected.
PASS on a claim line means that the listed checks passed. For claims 2, 5 and 6 these are sampled tests and controls only.
The theorem for all parameters rests on proof.md, which has to be read.
"""
import sys
import math
import random
from fractions import Fraction as Fr

import numpy as np
import sympy as sp
import mpmath as mp
from scipy.integrate import solve_ivp

mp.mp.dps = 50
results = {}


def item(claim, kind, text, ok):
    ok = bool(ok)
    results.setdefault(claim, []).append(ok)
    print("  [%s] %-8s %s" % ("ok" if ok else "FAILED", kind, text), flush=True)


def close(claim, text):
    ok = all(results[claim])
    print("CLAIM %d: %s  %s" % (claim, "PASS" if ok else "FAIL", text), flush=True)
    print()


def zero(expr):
    return sp.simplify(sp.expand(expr)) == 0


# ---------------------------------------------------------------- direct integration (no use of the proof)
def peak_log(a, E):
    """log M with F(M) = a E, M > 1, by bisection."""
    t = a * E
    lo, hi = 0.0, math.log(2 * t + 10) + math.sqrt(2 * t) + 1
    for _ in range(200):
        c = 0.5 * (lo + hi)
        # e^c - 1 - c without cancellation for small c
        val = c * c / 2 + c ** 3 / 6 + c ** 4 / 24 + c ** 5 / 120 + c ** 6 / 720 if c < 1e-2 else math.expm1(c) - c
        if val < t:
            lo = c
        else:
            hi = c
    return 0.5 * (lo + hi)


CAP = 60.0


def direct(a, logM, K=1.0, b=None):
    """Return T, tr P, int 1/Y for d'=-rXd+bv, v'=-Xd-v along the orbit from (M,1)."""
    r = 2 * K - 1
    b = 1 + a if b is None else b

    def f(s, z):
        # trial stages of rejected steps can overshoot, accepted states are checked below to stay under the cap
        x, y = min(z[0], CAP), min(max(z[1], -CAP), CAP)
        X, Y = math.exp(x), math.exp(y)
        return [a * math.expm1(y), -math.expm1(x),
                -r * X * z[2] + b * z[3], -X * z[2] - z[3],
                -r * X * z[4] + b * z[5], -X * z[4] - z[5], 1 / Y]

    def up(s, z):
        return z[1]
    up.direction, up.terminal = 1, True

    def down(s, z):
        return z[1]
    down.direction, down.terminal = -1, True
    amp = max(1e-300, min(1.0, logM))
    atol = [1e-13 * amp, 1e-13 * amp / math.sqrt(max(a, 1)), 1e-14, 1e-14, 1e-14, 1e-14, 1e-14]
    opt = dict(method="DOP853", rtol=1e-12, atol=atol)
    s1 = solve_ivp(f, (0, 1e5), [logM, 0, 1, 0, 0, 1, 0], events=[up], **opt)
    s2 = solve_ivp(f, (s1.t[-1], 1e5), s1.y[:, -1], events=[down], **opt)
    z = s2.y[:, -1]
    if s1.status != 1 or s2.status != 1 or abs(z[0] - logM) > 1e-7 * amp:
        raise RuntimeError("orbit not closed")
    if max(s1.y[0].max(), s2.y[0].max(), abs(s1.y[1]).max(), abs(s2.y[1]).max()) > CAP - 5:
        raise RuntimeError("cap reached")
    return s2.t[-1], z[2] + z[5], z[6]


# ---------------------------------------------------------------- the well of Section 5
def well(th):
    """h, W, G, G', kappa, delta, g from the closed formulas at 50 digits (more for small th)."""
    with mp.workdps(50 + (0 if th > 1 else int(-8 * mp.log10(th)) + 10)):
        m = th * mp.coth(th) - 1
        h = m - mp.log(th / mp.sinh(th))
        g = 2 * th / (th ** 2 - m ** 2)
        de = 2 * m / (th ** 2 - m ** 2)
        ka = 2 * de - mp.mpf(3) / 2 * de ** 2
        W = h * g * g
        W1 = W * (1 - W / 2 + h * ka) / h
        G = mp.sqrt(W)
        return h, W, G, W1 / (2 * G), ka, de, g, m


def G_of(h):
    """G and G' at h, double precision, by Newton iteration for theta."""
    if h < 1e-4:
        # power series of G: sqrt(2)(1 + h/6 + h^2/216 + O(h^3))
        return math.sqrt(2) * (1 + h / 6 + h * h / 216), math.sqrt(2) * (1 / 6 + h / 108)
    th = math.sqrt(2 * h) if h < 2 else (h + 1) / 2 + 0.5 * math.log(h + 1)
    for _ in range(80):
        m = th / math.tanh(th) - 1
        ls = th + math.log1p(-math.exp(-2 * th)) - math.log(2)
        st = (m - math.log(th) + ls - h) * th / (th * th - m * m)
        th = max(th - st, th / 3)
        if abs(st) < 1e-15 * th:
            break
    m = th / math.tanh(th) - 1
    q = th * th - m * m
    g, de = 2 * th / q, 2 * m / q
    W = h * g * g
    ka = 2 * de - 1.5 * de * de
    return math.sqrt(W), W * (1 - W / 2 + h * ka) / h / (2 * math.sqrt(W))


def period(a, E, n=400):
    """T and T'(E) from formula (13) by the Gauss-Chebyshev rule."""
    T = dT = 0.0
    for k in range(n):
        t = 0.5 * (1 + math.cos((2 * k + 1) * math.pi / (2 * n)))
        g1, d1 = G_of(E * t)
        g2, d2 = G_of(a * E * (1 - t))
        T += g1 * g2
        dT += t * d1 * g2 + a * (1 - t) * g1 * d2
    f = math.pi / n / math.sqrt(a)
    return T * f, dT * f


def rho(x):
    return 1 / (2 * max(x, 3.75))


# ================================================================ claim 1
print("Claim 1. Periodic string, exact eigenvalue a, slope identity, energy identity for a <= 2.")
a, X, Y, xi, eta, p, q, d, v, lam, u, r = sp.symbols("a X Y xi eta p q d v lam u r")
dX, dY = a * X * (Y - 1), Y * (1 - X)


def ddt(e, extra=()):
    s = sp.diff(e, X) * dX + sp.diff(e, Y) * dY
    for var, val in extra:
        s += sp.diff(e, var) * val
    return s


b = 1 + a
# d = e^{-s}p, v = e^{-s}q  gives p' = d-part + p, q' = v-part + q
pp, qp = -X * p + b * q + p, -X * p - q + q
item(1, "EXACT", "with p = Y u the system is u' = b q/Y, q' = -XY u",
     zero(ddt(p / Y, [(p, pp)]) - b * q / Y) and zero(qp.subs(p, Y * u) + X * Y * u))
Kc = sp.Symbol("K")
# half differences: theta-equation gives v_t = -v/Y - (X/Y) d, stress equation gives (d+bv)_t = -(a+2K)(X/Y) d
vt = -v / Y - X / Y * d
dt = -(a + 2 * Kc) * X / Y * d - b * vt
item(1, "EXACT", "original pair in the clock ds = dt/Y gives d' = -(2K-1)X d + b v, v' = -X d - v",
     zero(Y * dt + (2 * Kc - 1) * X * d - b * v) and zero(Y * vt + X * d + v))
ph = (a * (1 - Y), X - 1)
item(1, "EXACT", "phi = (a(1-Y), X-1) solves the system at lambda = a",
     zero(ddt(ph[0]) - (1 - X) * ph[0] - a * ph[1]) and zero(ddt(ph[1]) + X * ph[0]))
first = sp.solve((X - 1) * xi + a * (Y - 1) * eta - a, xi)[0]   # first integral, relation (6)
item(1, "EXACT", "psi = (xi, 1+eta) solves the system at lambda = a, using (6)",
     zero(a * Y * eta - ((1 - X) * first + a * (1 + eta))))
item(1, "EXACT", "Wronskian of phi and psi is -a",
     zero((ph[0] * (1 + eta) - ph[1] * first) / Y + a))
item(1, "EXACT", "(X-1)^2/Y + a X - a/Y is an exact derivative",
     zero((X - 1) ** 2 / Y + a * X - a / Y - ddt(X / Y - 1 / Y + a / Y)))
item(1, "EXACT", "energy identity for a <= 2",
     zero(ddt(d ** 2 + b / X * v ** 2, [(d, -X * d + b * v), (v, -X * d - v)])
          + 2 * X * d ** 2 + b / X * (2 - a + a * Y) * v ** 2))
w1 = w2 = 0.0
sign_ok = True
for (aa, EE) in [(0.5, 1.0), (2.0, 0.3), (3.0, 2.0), (6.0, 1.0), (20.0, 0.5), (60.0, 1.5)]:
    lm = peak_log(aa, EE)
    T, tr, P1 = direct(aa, lm, b=aa)
    w1 = max(w1, abs(tr * math.exp(T) - 2) / math.exp(T))
    e = 1e-4 * aa
    slope = (direct(aa, lm, b=aa + e)[1] - direct(aa, lm, b=aa - e)[1]) * math.exp(T) / (2 * e)
    w2 = max(w2, abs(slope / (period(aa, EE)[1] * (P1 - T)) - 1))
    for j in range(1, 20):
        sign_ok &= direct(aa, lm, b=aa * j / 20)[1] * math.exp(T) < 2
item(1, "SAMPLED", "D(a) = 2 at 6 orbits, error/e^T %.1e" % w1, w1 < 1e-9)
item(1, "SAMPLED", "D'(a) = T'(E)(int 1/Y - T) at 6 orbits, relative error %.1e" % w2, w2 < 1e-4)
item(1, "SAMPLED", "D < 2 at 19 points of (0,a) for each of the 6 orbits (a is the first positive zero)", sign_ok)
close(1, "identities EXACT. Slope and position of the eigenvalue SAMPLED only. Proof: Lemmas 1, 2, 3, 7, 10")

# ================================================================ direct table used by claims 2, 4, 5, 6
table = []
for aa in [0.05, 0.3, 1.0, 1.7, 2.0, 2.2, 2.7, 3.5, 5.0, 8.0, 13.0, 25.0, 60.0, 200.0, 1000.0, 1e4, 1e5]:
    for ae in [1e-4, 1e-2, 0.3, 1.0, 2.5, 3.75, 6.0, 12.0, 30.0, 100.0, 400.0]:
        EE = ae / aa
        if EE > 40:
            continue
        table.append((aa, EE) + direct(aa, peak_log(aa, EE)))
    if aa >= 200:
        for EE in [1.0, 1.875, 3.75, 8.0]:
            if aa * EE < 3e5:
                table.append((aa, EE) + direct(aa, peak_log(aa, EE)))
random.seed(20261229)
for _ in range(150):
    aa = 10 ** random.uniform(-1, 4)
    EE = min(30.0, 10 ** random.uniform(-3, 3) / aa)
    table.append((aa, EE) + direct(aa, peak_log(aa, EE)))
print("Direct integration of %d orbits done, %d of them with a >= 2." % (len(table), sum(t[0] >= 2 for t in table)))
print()

# ================================================================ claim 2
print("Claim 2. T int 1/Y < 4 sinh^2(T/2) on every orbit.")
worst = max(T * P1 / (4 * math.sinh(T / 2) ** 2) for (_, _, T, _, P1) in table)
item(2, "SAMPLED", "largest ratio on the table %.8f (tends to 1 for short periods)" % worst, worst < 1)
for eps in [1e-2, 0.5, 2.0]:
    # the extreme case of the proof, y with one jump: int e^y int e^-y = 4 sinh^2(T/2) exactly
    T = mp.mpf(eps)
    val = mp.quad(mp.exp, [0, T]) * mp.quad(lambda s: mp.exp(-s), [0, T])
    item(2, "SAMPLED", "extreme one-jump profile gives equality at T = %g" % eps, abs(val / (4 * mp.sinh(T / 2) ** 2) - 1) < mp.mpf(10) ** -30)
item(2, "CONTROL", "the same bound with factor 0.9 is rejected", worst > 0.9)
close(2, "SAMPLED TEST ONLY, on %d orbits. The program does not prove the claim for all orbits. Proof: Lemma 4" % len(table))

# ================================================================ claim 3
print("Claim 3. Bounds of the well function W = h g^2 and of G = sqrt(W).")
al, be, h, Z, g, W = sp.symbols("alpha beta h Z g W")
de = be - al
gg = al + be
item(3, "EXACT", "2 g g' = -(g^2/2)(g^2 + 3 delta^2 - 4 delta)",
     zero(2 * gg * (-(al ** 3 + al ** 2) - (be ** 3 - be ** 2)) + gg ** 2 / 2 * (gg ** 2 + 3 * de ** 2 - 4 * de)))
item(3, "EXACT", "d/dg [g^2(3g^2-8g+6)] = 12 g (g-1)^2 and value 1 at g = 1",
     zero(sp.diff(g ** 2 * (3 * g ** 2 - 8 * g + 6), g) - 12 * g * (g - 1) ** 2) and Fr(16, 9) * Fr(2, 3) > 1)
item(3, "EXACT", "h - [W(1+h-W/2) - h^2/2] = -Z + Z^2/2 for W = 2+h-Z",
     zero(h - ((2 + h - Z) * (1 + h - (2 + h - Z) / 2) - h ** 2 / 2) + Z - Z ** 2 / 2))
item(3, "EXACT", "series coefficients (k/2-1)/(2k)! + [k=1]/4 are 0, 0 and positive for k = 3..60",
     [Fr(k - 2, 2) / math.factorial(2 * k) + (Fr(1, 4) if k == 1 else 0) for k in (1, 2)] == [0, 0]
     and all(Fr(k - 2, 2) / math.factorial(2 * k) > 0 for k in range(3, 61)))
item(3, "EXACT", "bracket 1+2h/3-W/2 at W = 2+h/2 is 5h/12, and 25/192 < 32/225",
     zero(1 + 2 * h / 3 - (2 + h / 2) / 2 - 5 * h / 12) and Fr(25, 192) < Fr(32, 225))
bad = 0
top = mp.mpf(0)
pts = [mp.mpf(10) ** (mp.mpf(i) / 40) for i in range(-240, 161)]
for th in pts:
    hh, WW, GG, G1, ka, dl, gv, mm = well(th)
    lowb, two = 2 + hh / 2, mp.mpf(2)
    tests = [two / 3 < dl < 1, mp.mpf(1) / 2 < ka < two / 3, ka <= 1 - hh / (2 * WW), lowb < WW < 2 + hh,
             G1 > 0, G1 * hh / GG < mp.mpf(1) / 2, G1 < mp.mpf(5) / 24 * mp.sqrt(lowb),
             G1 < (1 + 1 / (2 * hh)) / (2 * mp.sqrt(lowb)), G1 < mp.mpf(4) / 15 * mp.sqrt(2)]
    bad += not all(tests)
    top = max(top, G1 / mp.sqrt(2))
item(3, "SAMPLED", "all bounds of Lemmas 5 and 6 at %d points, theta from 1e-6 to 1e4 (failures %d)" % (len(pts), bad), bad == 0)
item(3, "SAMPLED", "largest sampled G'/sqrt(2) is %s, below 4/15" % mp.nstr(top, 6), top < mp.mpf(4) / 15)
dev = 0
for th in [mp.mpf("0.01"), mp.mpf("0.7"), mp.mpf(3), mp.mpf(40)]:
    # independent value of G' from numerical differentiation in theta
    f = lambda t: mp.sqrt(4 * (t * mp.coth(t) - 1 - mp.log(t / mp.sinh(t)))) / mp.diff(lambda s: s * mp.coth(s) - 1 - mp.log(s / mp.sinh(s)), t)
    num = mp.diff(f, th) / mp.diff(lambda s: s * mp.coth(s) - 1 - mp.log(s / mp.sinh(s)), th)
    dev = max(dev, abs(num / well(th)[3] - 1))
item(3, "SAMPLED", "equation (9) against numerical differentiation, relative error %s" % mp.nstr(dev, 2), dev < mp.mpf(10) ** -12)
hh, WW = well(mp.mpf(50))[:2]
item(3, "CONTROL", "the false bound W <= 2 + 0.9 h is rejected at theta = 50", not WW <= 2 + mp.mpf("0.9") * hh)
close(3, "algebra EXACT. Inequalities SAMPLED only. Proof: Lemmas 5 and 6")

# ================================================================ claim 4
print("Claim 4. Period bounds and (1+1/a)(T'/T)(1-T^2/(4 sinh^2(T/2))) < 9/10 for a >= 2.")
PI2 = Fr(987, 100)


def arctan_partial(x, n):
    """Partial sum of the alternating arctan series with n terms (above the value for odd n, below for even n)."""
    return sum(Fr((-1) ** j, 2 * j + 1) * x ** (2 * j + 1) for j in range(n))


def gauss_mul(s, t):
    return s[0] * t[0] - s[1] * t[1], s[0] * t[1] + s[1] * t[0]


# Machin: (5+i)^4 (239-i) is a positive multiple of 1+i, and 4 arctan(1/5) - arctan(1/239) lies in (0, 1)
mach = (1, 0)
for fac in [(5, 1)] * 4 + [(239, -1)]:
    mach = gauss_mul(mach, fac)
pi_up = 16 * arctan_partial(Fr(1, 5), 7) - 4 * arctan_partial(Fr(1, 239), 2)
item(4, "EXACT", "pi < 3.1416 from Machin's formula and alternating partial sums, in fractions",
     mach[0] == mach[1] > 0 and 0 < Fr(4, 5) - Fr(1, 239) < 1 and pi_up < Fr(31416, 10000))
item(4, "EXACT", "pi^2 < 9.87 (from pi < 3.1416) and (31/6)*9.87 < 51 < 54",
     Fr(31416, 10000) ** 2 < PI2 and Fr(31, 6) * PI2 < 51)


def bernstein_positive(coeffs, lo, hi):
    """Exact positivity of sum c_i t^i on [lo,hi] from Bernstein coefficients, with subdivision."""
    n = len(coeffs) - 1
    c = [Fr(0)] * (n + 1)
    for i, ci in enumerate(coeffs):                       # substitute t = lo + (hi-lo) s
        for j in range(i + 1):
            c[j] += Fr(ci) * math.comb(i, j) * Fr(lo) ** (i - j) * (Fr(hi) - Fr(lo)) ** j
    bern = [sum(Fr(math.comb(k, j), math.comb(n, j)) * c[j] for j in range(k + 1)) for k in range(n + 1)]

    def rec(B, depth):
        if min(B) > 0:
            return True
        if B[0] <= 0 or B[-1] <= 0 or depth == 0:
            return False
        L, R, C = [B[0]], [B[-1]], B
        while len(C) > 1:
            C = [(x + y) / 2 for x, y in zip(C, C[1:])]
            L.append(C[0])
            R.append(C[-1])
        return rec(L, depth - 1) and rec(R[::-1], depth - 1)
    return rec(bern, 30)


def final_polys(theta, x0=Fr(15, 4)):
    """60 theta - S(5x - 3 theta) in cases 1 and 2 of Lemma 9, as polynomials with pi^2 replaced by 9.87."""
    z, e = sp.symbols("z e")
    R = lambda f: sp.Rational(f.numerator, f.denominator)
    t, y0, P = R(theta), R(x0), R(PI2)
    B0 = 1 / (2 * y0)
    c1 = 60 * t - sp.expand(P * z * (2 + y0 * z / 2) * (2 + y0 / 2) * (5 * B0 * (1 + z) ** 2 / z - 3 * t))
    c2 = 60 * t - sp.expand(P * (2 + e / 2) * (2 * e / y0 + e / 2) * (5 * (1 + e / y0) * (B0 + 1 / (2 * e)) - 3 * t))
    out = []
    for c, var in ((c1, z), (c2, e)):
        cf = [Fr(int(k.p), int(k.q)) for k in sp.Poly(sp.expand(c), var).all_coeffs()[::-1]]
        out.append(cf)
    return out


c1, c2 = final_polys(Fr(9, 10))
item(4, "EXACT", "case 1 polynomial positive on 0 <= 1/a <= 1/2 (Bernstein, fractions)", bernstein_positive(c1, 0, Fr(1, 2)))
item(4, "EXACT", "case 2 polynomial positive on 0 <= E <= 15/8 (Bernstein, fractions)", bernstein_positive(c2, 0, Fr(15, 8)))
item(4, "EXACT", "cases 3 and 4: (3/2)(2/15+4/15) = 3/5 and (3/2)(4/15) = 2/5 are below 9/10",
     Fr(3, 2) * (Fr(2, 15) + Fr(4, 15)) == Fr(3, 5) < Fr(9, 10) and Fr(3, 2) * Fr(4, 15) == Fr(2, 5))
item(4, "EXACT", "ratios 1/((2j+5)(2j+6)) of Lemma 8 are at most 1/30 for j = 0..200",
     all(Fr(1, (2 * j + 5) * (2 * j + 6)) <= Fr(1, 30) for j in range(201)))
item(4, "CONTROL", "the same certificate for the false target 1/2 is rejected",
     not all(bernstein_positive(cc, 0, hi) for cc, hi in zip(final_polys(Fr(1, 2)), (Fr(1, 2), Fr(15, 8)))))
ok8 = all(1 - T ** 2 / (4 * mp.sinh(T / 2) ** 2) < 5 * T ** 2 / (60 + 3 * T ** 2)
          for T in [mp.mpf(10) ** (mp.mpf(i) / 20) for i in range(-80, 61)])
item(4, "SAMPLED", "Lemma 8 at 141 values of T from 1e-4 to 1e3", ok8)
eT = eB = eS = 0.0
big = -1.0
for (aa, EE, T, tr, P1) in table:
    if EE > 40 or aa * EE > 3e4:
        continue
    T2, dT = period(aa, EE)
    eT = max(eT, abs(T2 / T - 1))
    eB = max(eB, dT / T2 / (rho(EE) + aa * rho(aa * EE)))
    eS = max(eS, T * T / (math.pi ** 2 / aa * (2 + EE / 2) * (2 + aa * EE / 2)))
    if aa >= 2:
        big = max(big, (1 + 1 / aa) * dT / T2 * (1 - T * T / (4 * math.sinh(T / 2) ** 2)))
item(4, "SAMPLED", "period formula (13) against direct integration, relative error %.1e" % eT, eT < 1e-7)
item(4, "SAMPLED", "largest (T'/T)/bound %.4f, largest T^2/S %.6f" % (eB, eS), eB < 1 and eS < 1)
item(4, "SAMPLED", "largest value of the product for a >= 2 is %.4f, below 0.356" % big, big < 0.356)
close(4, "final inequality EXACT. Period bounds SAMPLED only. Proof: Lemmas 7, 8, 9")

# ================================================================ claim 5
print("Claim 5. |tr P - 2 e^{-T}| < (9/10)(1-e^{-T})^2 for every a >= 2, M > 1.")
rat = [((tr - 2 * math.exp(-T)) / math.expm1(-T) ** 2, aa, EE) for (aa, EE, T, tr, P1) in table if aa >= 2]
lo, hi = min(rat), max(rat)
item(5, "SAMPLED", "%d orbits, ratio from %.4f (a=%.4g, E=%.4g) to %.4f (a=%.4g, E=%.4g)" % ((len(rat),) + lo + hi),
     -0.9 < lo[0] and hi[0] < 0.9)
item(5, "SAMPLED", "all sampled ratios lie in (-0.025, 0.332)", -0.025 < lo[0] and hi[0] < 0.332)
T, tr, _ = direct(20.0, math.log(35.0), K=2.0)
item(5, "CONTROL", "K = 2, a = 20, M = 35 breaks the bound (trace %.6f)" % tr, abs(tr - 2 * math.exp(-T)) > 0.9 * math.expm1(-T) ** 2)
close(5, "SAMPLED TEST ONLY, on %d orbits. The program does not prove the claim for all a, M. Proof: Sections 2 to 8" % len(rat))

# ================================================================ claim 6
print("Claim 6. |tr P| < 1 + e^{-2T} at K = 1 for every a > 0, M > 1.")
gap = min((1 + math.exp(-2 * T) - abs(tr)) / math.expm1(-T) ** 2 for (_, _, T, tr, _) in table)
item(6, "SAMPLED", "%d orbits, a from 0.05 to 1e5, smallest gap/(1-e^{-T})^2 is %.4f, above 0.668" % (len(table), gap), gap > 0.668)
T, tr, _ = direct(20.0, math.log(35.0))
item(6, "SAMPLED", "published enclosure (0.22418, 0.22419) at a = 20, M = 35 reproduced: %.7f" % tr, 0.22418 < tr < 0.22419)
T, tr, _ = direct(20.0, math.log(35.0), K=2.0)
item(6, "CONTROL", "K = 2, a = 20, M = 35 is unstable: trace %.6f in (-1.12288, -1.12287)" % tr,
     -1.12288 < tr < -1.12287 and abs(tr) > 1 + math.exp(-4 * T))
T, tr, _ = direct(4.0, math.log(12.0), K=0.525)
item(6, "CONTROL", "K = 0.525, a = 4, M = 12 is unstable: trace %.6f" % tr, tr > 1 + math.exp(-1.05 * T))
close(6, "SAMPLED TEST ONLY, on %d orbits. The program does not prove the claim for all a, M. Proof: Lemma 1 and claim 5" % len(table))

allok = all(all(x) for x in results.values()) and sorted(results) == [1, 2, 3, 4, 5, 6]
print("ALL CLAIMS PASS" if allok else "SOME CLAIM FAILED")
sys.exit(0 if allok else 1)
