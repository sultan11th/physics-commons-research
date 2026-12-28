#!/usr/bin/env python3
"""Checks for: the infimum of limsup J_N/log N is at least 1/log(9/8) + 1/log 2.

Everything called exact uses Python fractions. Inequalities with logarithms use
mpmath interval arithmetic (outward rounding). The limit argument of the main
theorem, for all designs at once, is a written proof (proof.md). This program
tests its constants and its conclusion on explicit designs only.
Run: python3 -I verify.py
"""
import random
import sys
from fractions import Fraction as Fr
from mpmath import iv, mp, mpf

iv.dps = 40
mp.dps = 40
random.seed(20261228)
RATIOS = [Fr(2), Fr(3), Fr(3, 2), Fr(10), Fr(1, 2)]


def lo(x):
    return mp.make_mpf(iv.mpf(x)._mpi_[0])


def hi(x):
    return mp.make_mpf(iv.mpf(x)._mpi_[1])


def inside(x, a, b):
    """the enclosure x lies strictly between the decimal numbers a and b (given as strings)"""
    return lo(x) > hi(iv.mpf(a)) and hi(x) < lo(iv.mpf(b))


def ivq(q):
    """enclosure of a rational number"""
    return iv.mpf(q.numerator) / iv.mpf(q.denominator)


def exponents(rho):
    """enclosures of Gamma, l = |log rho| and kappa"""
    G = iv.log(ivq((1 + rho) ** 2 / (4 * rho)))
    l = iv.log(ivq(max(rho, 1 / rho)))
    return G, l, l / (l + G)


def positions(factor, J, burst=1):
    """Positions of J+1 changes, exact integers. Growth by the rational factor per change on average.
    With burst b, b-1 changes follow at distance 1 and then one long run makes up for them."""
    x = [1]
    f = factor ** burst
    while len(x) < J + 1:
        start = x[-1]
        x += [start + i for i in range(1, burst)]
        x.append(max(x[-1] + 1, -(-start * f.numerator // f.denominator)))
    return x[:J + 1]


def log10_NG(x, rho, J):
    """Certified lower bound for log10(N G_N) at N = x_(J+1), J even, from Theorem 2 and Lemma 2.
    Every cut is allowed, so it is enough to look at cuts near kappa J."""
    G, l, k = exponents(rho)
    logN, c, best = iv.log(iv.mpf(x[J])), int((lo(k) + hi(k)) / 2 * J), None
    for i in range(max(1, c - 30), min(J, c + 31)):
        m = G * i + 2 * iv.log(iv.mpf(2)) * ivq(Fr(x[i - 1] - x[0], x[i] - x[i - 1]))
        base = logN + iv.log(iv.pi / 4) - iv.log(2 * (m + 1))
        v = min(lo(base - m - 1), lo(base - l * (J - i)))
        best = v if best is None else max(best, v)
    return lo(iv.mpf(best) / iv.log(iv.mpf(10))), J / logN


def designs(cases):
    """each case (rho, factor, burst, J): J/log N is below the constant and N G_N is above 10^6"""
    ok, vals = True, []
    for rho, f, b, J in cases:
        G, l, _ = exponents(rho)
        v, coef = log10_NG(positions(f, J, b), rho, J)
        ok &= hi(coef) < lo(1 / G + 1 / l) and v > mpf('6.001')
        vals.append(float(v))
    return ok, vals


# ---------- polynomials in z with rational coefficients (lists, low degree first)
def padd(p, q, c=1):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + c * (q[i] if i < len(q) else 0) for i in range(n)]


def pmul(p, q):
    out = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                out[i + j] += a * b
    return out


def shift(p, n):
    return [Fr(0)] * n + list(p)


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def refl(rho):
    """signed reflection number of the change 1 -> rho in the wave basis"""
    return (rho - 1) / (rho + 1)


def column(gaps, sign, r):
    """First column (a, c) of B_n D(g_{n-1}) ... D(g_1) B_1 without the factor g0^n.
    B_i = [[1, s_i r], [s_i r, 1]], s_1 = sign, signs alternate, D(g) = diag(1, z^g)."""
    a, c, s = [Fr(1)], [sign * r], sign
    for g in gaps:
        s = -s
        zc = shift(c, g)
        a, c = padd(a, zc, s * r), padd(zc, a, s * r)
    return trim(a), trim(c)


def row(gaps, sign, r):
    """First row (alpha, beta) of the same kind of product, without g0^n."""
    n = len(gaps) + 1
    s = sign * (-1) ** (n - 1)
    al, be = [Fr(1)], [s * r]
    for g in reversed(gaps):
        s = -s
        zb = shift(be, g)
        al, be = padd(al, zb, s * r), padd(zb, al, s * r)
    return trim(al), trim(be)


def mean_inverse_square(A):
    """Exact circle mean of 1/|A|^2 for A(0)=1 zero-free on the closed disk.
    Step-down recursion. Raises ValueError if A has a zero in the closed disk."""
    A = trim(A)
    if A[0] != 1:
        raise ValueError("A(0) != 1")
    v = Fr(1)
    while len(A) > 1:
        k = A[-1]
        if abs(k) >= 1:
            raise ValueError("zero in the closed disk")
        d = 1 - k * k
        v *= d
        A = [(x - k * y) / d for x, y in zip(A[:-1], A[:0:-1])]
    return 1 / v


# ---------- complex rational numbers as pairs
def cmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def cabs2(x):
    return x[0] * x[0] + x[1] * x[1]


def peval(p, z):
    v = (Fr(0), Fr(0))
    for c in reversed(p):
        v = cmul(v, z)
        v = (v[0] + c, v[1])
    return v


def direct_T(cells, co, si):
    """T_N from the definition in the problem, exact."""
    P = [[Fr(1), Fr(0)], [Fr(0), Fr(1)]]
    for a in cells:
        M = [[co, si / a], [-a * si, co]]
        P = [[sum(M[i][k] * P[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    return Fr(4) / (2 + sum(x * x for R in P for x in R))


def word_from_cells(cells, rho):
    """positions of the changes in 1, a_1..a_N, 1 (cells passed)"""
    full = [Fr(1)] + list(cells) + [Fr(1)]
    return [i for i in range(len(full) - 1) if full[i] != full[i + 1]]


def random_cells(rho, nmax):
    n = random.randint(2, nmax)
    kind = random.randrange(4)
    if kind == 0:
        return [random.choice([Fr(1), rho]) for _ in range(n)]
    cells, cur = [], random.choice([Fr(1), rho])
    k = 0
    while len(cells) < n:
        g = {1: random.choice([1, 1, 1, 2, 9]), 2: 2, 3: 17 ** k // 10 ** k + random.randint(0, 1)}[kind]
        cells += [cur] * max(g, 1)
        cur = rho if cur == 1 else Fr(1)
        k += 1
    return cells[:n]


def report(n, ok, text):
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)
    return ok


def control(ok, text):
    print(f"  negative control {'rejected as it should be' if ok else 'NOT REJECTED'}: {text}")
    return ok


# ---------- claim 1: constants of the main theorem
def claim1():
    G, l2 = iv.log(iv.mpf(9) / 8), iv.log(iv.mpf(2))
    old, new = 1 / G, 1 / G + 1 / l2
    kap = l2 / (l2 + G)
    ok = inside(old, '8.490187', '8.490188') and inside(new, '9.932882', '9.932883')
    ok &= inside(new - old, '1.442695', '1.442696') and inside(kap, '0.854755', '0.854756')
    # the two exponents balance at kappa, and 1/(kappa Gamma) is the new constant
    ok &= 0 in ((1 - kap) * l2 - kap * G) and 0 in (1 / (kap * G) - new)
    ok &= inside((1 - kap) * l2 - kap * G, '-1e-30', '1e-30') and inside(1 / (kap * G) - new, '-1e-30', '1e-30')
    bad = control(not lo(new) > mpf('9.932883'), "constant above 9.932883")
    good, vals = designs([(Fr(2), Fr(9, 8), 1, 4000), (Fr(2), Fr(19, 17), 1, 6000), (Fr(2), Fr(10, 9), 1, 16000),
                          (Fr(2), Fr(10, 9), 7, 16000), (Fr(2), Fr(19, 17), 25, 8000)])
    ok &= good
    above, _ = log10_NG(positions(Fr(11, 10), 8000), Fr(2), 8000)
    bad &= control(above < 0, "exclusion of a design with coefficient about 10.49, above the constant (the estimate gives nothing there)")
    return report(1, ok and bad, f"{len(vals)} explicit designs with J/log N below the constant have N G_N > 10^6 at an explicit N. Constants: 8.490187 < 1/log(9/8) < 8.490188, new constant in "
                  "(9.932882, 9.932883), gap in (1.442695, 1.442696). The limit argument for all designs rests on proof.md")


# ---------- claim 2: split identity at rational phases, against the definition
def claim2():
    ok, cases, cuts, wrong = True, 0, 0, 0
    for rho in RATIOS:
        r = refl(rho)
        g2 = 1 / (1 - r * r)                       # g0^2
        ok &= g2 == (1 + rho) ** 2 / (4 * rho) and g2 * (1 + abs(r)) ** 2 == max(rho, 1 / rho)
        for _ in range(24):
            cells = random_cells(rho, 22)
            x = word_from_cells(cells, rho)
            if len(x) < 2:
                continue
            p, q = random.randint(1, 30), random.randint(1, 30)
            co, si = Fr(p * p - q * q, p * p + q * q), Fr(2 * p * q, p * p + q * q)
            z = cmul((co, -si), (co, -si))
            T = direct_T(cells, co, si)
            J = len(x)
            gaps = [x[i + 1] - x[i] for i in range(J - 1)]
            A, _ = column(gaps, 1, r)
            ok &= T == 1 / (g2 ** J * cabs2(peval(A, z)))
            cases += 1
            for j1 in range(1, J):
                j2, L = J - j1, gaps[j1 - 1]
                a, c = (peval(p_, z) for p_ in column(gaps[:j1 - 1], 1, r))
                al, be = (peval(p_, z) for p_ in row(gaps[j1:], (-1) ** j1, r))
                TU, TV = 1 / (g2 ** j1 * cabs2(a)), 1 / (g2 ** j2 * cabs2(al))
                zL = (Fr(1), Fr(0))
                for _ in range(L):
                    zL = cmul(zL, z)
                top, bot = cmul(cmul(be, c), zL), cmul(al, a)
                h2 = cabs2(top) / cabs2(bot)
                onep = cabs2((bot[0] + top[0], bot[1] + top[1])) / cabs2(bot)
                W = (1 - h2) / onep
                ok &= h2 == (1 - TU) * (1 - TV) and W > 0
                ok &= T == TU * TV / onep == W / (1 / TU + (1 - TV) / TV)
                ok &= TV >= max(rho, 1 / rho) ** (-j2) and 2 * T >= W * min(TU, TV)
                wrong += T != TU * TV
                cuts += 1
    bad = control(wrong > 0, f"T = T_U T_V without the interference factor (fails at {wrong} of {cuts} cuts)")
    return report(2, ok and bad, f"exact on {cases} samples and {cuts} cuts, against the transfer matrices of the statement")


# ---------- claim 3: the density has no modes 1..L-1
def claim3():
    ok, n, sharp = True, 0, 0
    for rho in RATIOS:
        r = refl(rho)
        for _ in range(24):
            u = [random.randint(1, 6) for _ in range(random.randint(0, 6))]
            v = [random.randint(1, 6) for _ in range(random.randint(0, 6))]
            L = random.randint(1, 12)
            a, c = column(u, 1, r)
            al, be = row(v, (-1) ** (len(u) + 1), r)
            den0, num = pmul(al, a), shift(pmul(be, c), L)
            # zero-free on the closed disk (raises otherwise)
            for poly in (a, al, padd(den0, num)):
                mean_inverse_square(poly)
            # H = (den0 - num)/(den0 + num) as a power series up to z^L
            N, D = padd(den0, num, -1), padd(den0, num)
            H = []
            for k in range(L + 1):
                t = N[k] if k < len(N) else Fr(0)
                t -= sum(D[i] * H[k - i] for i in range(1, min(k, len(D) - 1) + 1))
                H.append(t / D[0])
            ok &= H[0] == 1 and all(x == 0 for x in H[1:L])
            sharp += H[L] != 0
            n += 1
    bad = control(sharp > 0, f"the mode L vanishes too (it does not in {sharp} of {n} words)")
    return report(3, ok and bad, f"exact on {n} words: mean 1, modes 1..L-1 zero, polynomials zero-free on the closed disk")


# ---------- claim 4: kernel minorant of degree L-1
def minorant(s, L, kfac=1):
    """Divide z^L (1-s^2)(1-k(2+z^L+z^-L)) by z|1-sz|^2 = (1-sz)(z-s).
    Returns (coefficients of z^(L-1) m, remainder is zero)."""
    k = kfac * s ** L / (1 + s ** L) ** 2
    num = [Fr(0)] * (2 * L + 1)
    num[0] = num[2 * L] = -k * (1 - s * s)
    num[L] += (1 - 2 * k) * (1 - s * s)
    den = [-s, 1 + s * s, -s]
    quo = [Fr(0)] * (2 * L - 1)
    for i in range(2 * L - 2, -1, -1):
        quo[i] = num[i + 2] / den[2]
        for j in range(3):
            num[i + j] -= quo[i] * den[j]
    return quo, all(x == 0 for x in num)


def claim4():
    ok, n = True, 0
    svals = [Fr(1, 1000), Fr(1, 3), Fr(1, 2), Fr(9, 10), Fr(999, 1000)] + \
            [Fr(random.randint(1, 98), 99) for _ in range(5)]
    for L in list(range(1, 13)) + [25]:
        for s in svals:
            m, exact = minorant(s, L)
            ok &= exact and m == m[::-1] and m[L - 1] == 1 - 2 * s ** L / (1 + s ** L)
            n += 1
    # The two integrals over t in (0,1) used in the proof, enclosed by step sums with a proved error.
    n_int, wrong = 0, 0
    for w in (Fr(1, 3), Fr(2, 3), Fr(19, 20)):
        for L in (1, 2, 5, 12):
            # f(t) = 2 (tw)^L / (1+(tw)^L) / t is monotone (decreasing for L = 1, increasing for L >= 2)
            f = [2 * w * (t * w) ** (L - 1) / (1 + (t * w) ** L) for t in (Fr(i, 400) for i in range(401))]
            left, right = sum(map(ivq, f[:-1])) / 400, sum(map(ivq, f[1:])) / 400
            low, high = min(lo(left), lo(right)), max(hi(left), hi(right))
            val = iv.log(1 + ivq(w ** L)) * 2 / L
            ok &= low <= hi(val) and lo(val) <= high and high - low < mpf(1) / 100
            half = val / 2
            wrong += hi(half) < low
            n_int += 1
    for w in (Fr(1, 3), Fr(2, 3)):
        for p, q in ((1, 0), (0, 1), (2, 1), (3, 5)):
            x = Fr(p * p - q * q, p * p + q * q)       # real part of zeta, |zeta| = 1
            # g(t) = (P_(tw)(zeta) - 1)/t, |g'| <= 2 w^2/(1-w)^2, midpoint error at most max|g'|/(4 n)
            tot = iv.mpf(0)
            for i in range(400):
                t = Fr(2 * i + 1, 800)
                u = t * w
                tot += ivq(((1 - u * u) / (1 - 2 * u * x + u * u) - 1) / t)
            err = ivq(2 * w * w / (1 - w) ** 2 / 1600)
            diff = tot / 400 + iv.log(ivq(1 - 2 * w * x + w * w))
            ok &= lo(diff) <= hi(err) and hi(diff) >= -hi(err) and hi(err) < mpf(1) / 100
            n_int += 1
    _, exact = minorant(Fr(1, 2), 4, kfac=2)
    bad = control(not exact, "doubled correction factor (the quotient is no longer a polynomial)")
    bad &= control(wrong > 0, f"closed form of the integral with half the constant (outside the enclosure in {wrong} of 12 cases)")
    return report(4, ok and bad, f"exact polynomial division for {n} pairs (s, L): degree at most L-1 and the stated mean. "
                  f"The closed forms of the two integrals lie within 0.01 of rigorous step sums in {n_int} cases. The general statement rests on proof.md")


# ---------- claim 5: lower bound on the mean transmission
def bound(j1, j2, deg, L, rho):
    """upper bound for min(e^(-m-1), max(rho,1/rho)^(-j2)) / (2(m+1)), rounded up"""
    lam = max(rho, 1 / rho)
    G = iv.log(iv.mpf(((1 + rho) ** 2 / (4 * rho)).numerator) / ((1 + rho) ** 2 / (4 * rho)).denominator)
    m = G * j1 + 2 * iv.log(iv.mpf(2)) * deg / L
    p = (iv.mpf(lam.denominator) / lam.numerator) ** j2
    return min(hi(iv.exp(-m - 1) / (2 * (m + 1))), hi(p / (2 * (m + 1))))


def claim5():
    ok, n, cuts, best, wrong, longest = True, 0, 0, None, 0, 0
    for rho in RATIOS:
        r = refl(rho)
        g2 = 1 / (1 - r * r)
        words = [[1], [1, 1], [1] * 12, [2] * 10, [1, 2, 4, 8, 16], [16, 8, 4, 2, 1], [30], [1, 30, 1], [1] * 6 + [24] + [1] * 6]
        words += [[random.choice([1, 1, 2, 3, 5, 8]) for _ in range(random.randint(2, 10))] for _ in range(16)]
        words += [[random.choice([1, 1, 1, 2, 4]) for _ in range(random.randint(25, 45))] for _ in range(3)]
        words += [[1] * 15 + [40] + [1] * 5, [1, 1, 2, 2, 3, 4, 5, 7, 9, 12, 16, 21]]
        for gaps in words:
            J = len(gaps) + 1
            A, _ = column(gaps, 1, r)
            ET = mean_inverse_square(A) / g2 ** J      # exact mean of T
            ok &= ET >= 1 / g2 ** J                     # mean of the logarithm (Jensen)
            lowET = lo(iv.mpf(ET.numerator) / ET.denominator)
            n += 1
            longest = max(longest, J)
            for j1 in range(1, J):
                deg, L = sum(gaps[:j1 - 1]), gaps[j1 - 1]
                b = bound(j1, J - j1, deg, L, rho)
                ok &= lowET > b
                best = lowET / b if best is None else min(best, lowET / b)
                wrong += lowET <= mpf(1) / 2
                cuts += 1
    # wrong version: drop the cost of U altogether, E T >= 1/2 min(1, ...)
    bad = control(wrong > 0, f"E T > 1/2 for all words (fails at {wrong} of {cuts} cuts)")
    try:
        mean_inverse_square([Fr(1), Fr(2)])
        z = False
    except ValueError:
        z = True
    bad &= control(z, "mean of 1/|1+2z|^2 by the step-down recursion (zero inside the disk)")
    return report(5, ok and bad, f"exact mean transmission of {n} words with up to {longest} changes against the bound at {cuts} cuts, "
                  f"smallest ratio about {float(best):.3f} (display only)")


# ---------- claim 6: general impedance ratio
def claim6():
    ok = True
    for rho in RATIOS + [Fr(101, 100), Fr(1000)]:
        r = abs(refl(rho))
        ok &= (1 + r) / (1 - r) == max(rho, 1 / rho) and 1 / (1 - r * r) == (1 + rho) ** 2 / (4 * rho)
        G, l, k = exponents(rho)
        ok &= lo(G) > 0 and inside((1 - k) * l - k * G, '-1e-30', '1e-30') and inside(1 / (k * G) - 1 / G - 1 / l, '-1e-30', '1e-30')
    good, vals = designs([(Fr(3), Fr(9, 7), 1, 2000), (Fr(3, 2), Fr(26, 25), 1, 40000), (Fr(10), Fr(5, 2), 1, 500),
                          (Fr(1, 2), Fr(10, 9), 1, 16000)])
    ok &= good
    r = Fr(1, 3)
    bad = control((1 + r) / (1 - r) != 3, "jump norm squared equal to 3 for ratio 2")
    return report(6, ok and bad, f"constants for 7 ratios, and {len(vals)} explicit designs below the constant (ratios 3, 3/2, 10, 1/2) have "
                  "N G_N > 10^6 at an explicit N. Claims 2, 3 and 5 were run for ratios 2, 3, 3/2, 10, 1/2. "
                  "The limit argument for all designs rests on proof.md")


if __name__ == "__main__":
    res = [claim1(), claim2(), claim3(), claim4(), claim5(), claim6()]
    print("ALL CLAIMS PASS" if all(res) else "SOME CLAIM FAILED")
    sys.exit(0 if all(res) else 1)
