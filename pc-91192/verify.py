#!/usr/bin/env python3
"""Checker for: at p = 3/2 no Hertz pulse of the stated class has a limit of p^(-x) log(1/u(x)).

Standard library only (mpmath is used, if present, only as an extra cross-check of the exponential).
Run: python3 -I verify.py        Exit code 0 only if every claim passes.
All certified numbers are exact fractions or integer balls with outward error bounds.
Sections quoted below are sections of proof.md.
"""
import sys, random
from fractions import Fraction as Fr
from bisect import bisect_right

BITS = 220
ONE = 1 << BITS

# ---------------------------------------------------------------- ball arithmetic
# A real ball is a pair (m, e) of integers. It means every real y with |y*2^BITS - m| <= e.
def ball(q):
    q = Fr(q)
    return ((q.numerator << BITS) // q.denominator, 1)
def badd(a, b): return (a[0] + b[0], a[1] + b[1])
def bneg(a): return (-a[0], a[1])
def bmul(a, b):
    err = abs(a[0]) * b[1] + abs(b[0]) * a[1] + a[1] * b[1]
    return ((a[0] * b[0]) >> BITS, (err >> BITS) + 2)
def bscale(a, q):
    """ball times an exact fraction"""
    q = Fr(q)
    return (a[0] * q.numerator // q.denominator, a[1] * abs(q.numerator) // q.denominator + 2)
def bup(a): return Fr(abs(a[0]) + a[1], ONE)          # upper bound of |y|
def blow(a): return Fr(max(abs(a[0]) - a[1], 0), ONE)  # lower bound of |y|

def cexp(re, im):
    """balls for the real and imaginary part of exp(re + i im), re and im exact fractions"""
    re, im = Fr(re), Fr(im)
    k = 0
    while (abs(re) + abs(im)) / 2**k > Fr(1, 2):
        k += 1
    k += 6
    x, y = ball(re / 2**k), ball(im / 2**k)            # |x|+|y| <= 1/128
    sr, si = (ONE, 0), (0, 0)
    tr, ti = (ONE, 0), (0, 0)
    n = 0
    while n < 40:
        n += 1
        tr, ti = (badd(bmul(tr, x), bneg(bmul(ti, y))), badd(bmul(tr, y), bmul(ti, x)))
        tr, ti = bscale(tr, Fr(1, n)), bscale(ti, Fr(1, n))
        sr, si = badd(sr, tr), badd(si, ti)
    # remainder of the Taylor series: at most 2*(1/128)^41/41! < 2^-287-160 < 2^-BITS
    sr, si = (sr[0], sr[1] + 1), (si[0], si[1] + 1)
    for _ in range(k):
        sr, si = badd(bmul(sr, sr), bneg(bmul(si, si))), bscale(bmul(sr, si), 2)
    return sr, si
def exp_up(q):
    r, _ = cexp(q, 0)
    return Fr(r[0] + r[1], ONE)
def exp_low(q):
    r, _ = cexp(q, 0)
    return Fr(r[0] - r[1], ONE)

def dec(q, n, up):
    """decimal string of the fraction q, rounded up or down in the last of n digits"""
    s = Fr(q) * 10**n
    k = -((-s.numerator) // s.denominator) if up else s.numerator // s.denominator
    sg = "-" if k < 0 else ""
    k = abs(k)
    return f"{sg}{k // 10**n}.{k % 10**n:0{n}d}"

# ---------------------------------------------------------------- the limiting Dirichlet series, p = 3/2
P32 = Fr(3, 2)
PP = P32**6                       # P = p^(2p/(p-1)) = p^6
G1 = P32**2 - P32                 # 3/4
G2 = P32**3 - P32                 # 15/8

def exponents(L):
    """all exponents <= L of the smallest additive semigroup with 0 closed under
       x -> p x, p x + 3/4, p^2 x + 15/8"""
    S = {Fr(0)}; todo = [Fr(0)]
    while todo:
        x = todo.pop()
        new = [P32 * x, P32 * x + G1, P32**2 * x + G2] + [x + y for y in S]
        for n in new:
            if n <= L and n not in S:
                S.add(n); todo.append(n)
    return sorted(S)

def series(L):
    """exact coefficients: H = sum b e^{-lam w}, h = H^(2/3) = sum a e^{-lam w}, from equation (12)"""
    ex = exponents(L)
    a, b = {Fr(0): Fr(1)}, {Fr(0): Fr(1)}
    for mu in ex[1:]:
        v = Fr(0)
        t = mu / P32
        if t in a: v += a[t] * (1 + t)**2
        t = (mu - G1) / P32
        if t in b: v += 2 * PP * b[t]
        t = (mu - G2) / P32**2
        if t in b: v -= PP**2 * b[t]
        b[mu] = v
        # H h' = (2/3) H' h  gives  mu a_mu = sum_{0<nu<=mu} ((2/3) nu - (mu-nu)) b_nu a_{mu-nu}
        s = Fr(0)
        for nu in ex[1:bisect_right(ex, mu)]:
            d = mu - nu
            if d in a and b[nu]:
                s += (Fr(2, 3) * nu - d) * b[nu] * a[d]
        a[mu] = s / mu
    return ex, a, b

def cube_root_low(q):
    """a fraction r with r^3 <= q, for q > 0"""
    n = int(q * 2**180); lo, hi = 0, 1 << 100
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m**3 <= n: lo = m
        else: hi = m
    return Fr(lo, 2**60)

def majorant_step(sigma, beta):
    """upper bound of the right side of (14) at beta"""
    q = Fr(49, 16) * exp_up(-Fr(3, 8) * sigma)           # (1+lam)^2 e^{-(p-1) lam sigma} at lam = 3/4
    mono = sigma / 2 >= Fr(8, 7)                         # this function of lam decreases for lam >= 3/4
    A = 1 - cube_root_low((1 - beta)**2)                 # 1-(1-beta)^(2/3)
    t1 = 2 * PP * exp_up(-G1 * sigma) * (1 + exp_up(-Fr(3, 8) * sigma) * beta)
    t2 = PP**2 * exp_up(-G2 * sigma) * (1 + exp_up(-Fr(15, 16) * sigma) * beta)
    return q * A + t1 + t2, A, mono

SIGMA0, BETA = Fr(27, 5), Fr(7, 10)
W0 = (Fr(40795753826, 10**10), Fr(38224233671, 10**10))
RHO = Fr(1, 20)

def zero_certificate(ser, center, rho, A0, B0):
    """Bounds for H, H', H'' near center from equation (12), then Rouche with the linear part.
       Returns (ok, |H(center)| upper, |H'(center)| lower, sup|H''| upper)."""
    ex, a, b = ser
    L = ex[-1]
    cr, ci = center
    terms = {}                                           # exponent -> exact coefficient
    def put(m, c):
        if c: terms[m] = terms.get(m, 0) + c
    for lam in ex:
        put(P32 * lam, a[lam] * (1 + lam)**2)
        put(P32 * lam + G1, 2 * PP * b[lam])
        put(P32**2 * lam + G2, -PP**2 * b[lam])
    hr = hi = dr = di = (0, 0)
    second = Fr(0)
    s = cr - rho
    for m, c in terms.items():
        er, ei = cexp(-m * cr, -m * ci)
        er, ei = bscale(er, c), bscale(ei, c)
        hr, hi = badd(hr, er), badd(hi, ei)
        dr, di = badd(dr, bscale(er, -m)), badd(di, bscale(ei, -m))
        second += abs(c) * m * m * exp_up(-m * s)
    # tails: all exponents lam > LL not in the list. LL = L is allowed since the list has every exponent <= L.
    # sum_{lam>L} |a| (1+lam)^2 (p lam)^k e^{-p lam s} <= A0 * sup_{lam>=L} (1+lam)^2 (p lam)^k e^{-lam (p s - sigma0)}
    gap = P32 * s - SIGMA0
    ok = gap > 0 and L * gap >= 4 * 1 + 0                # then every sup below is attained at lam = L
    e = exp_up(-L * gap)
    ta = [A0 * (1 + L)**2 * (P32 * L)**k * e for k in range(3)]
    gb = P32 * s - SIGMA0
    tb = [2 * PP * exp_up(-G1 * s) * B0 * (P32 * L + G1)**k * exp_up(-L * gb) for k in range(3)]
    gc = P32**2 * s - SIGMA0
    tc = [PP**2 * exp_up(-G2 * s) * B0 * (P32**2 * L + G2)**k * exp_up(-L * gc) for k in range(3)]
    tail = [ta[k] + tb[k] + tc[k] for k in range(3)]
    h0 = bup(hr) + bup(hi) + tail[0]
    d_lo = max(blow(dr), blow(di)) - tail[1]
    d2 = second + tail[2]
    good = ok and h0 + d2 * rho**2 / 2 < d_lo * rho
    return good, h0, d_lo, d2

# ---------------------------------------------------------------- Puiseux series for the singularity lemma
def p_mul(f, g, cut):
    r = {}
    for x, c in f.items():
        for y, d in g.items():
            if x + y <= cut: r[x + y] = r.get(x + y, 0) + c * d
    return {k: v for k, v in r.items() if v}
def p_pow_unit(f, q, cut):
    """(1+g)^q for g with positive exponents, exact, truncated"""
    g = {k: v for k, v in f.items() if k}
    out, t, m = {Fr(0): Fr(1)}, {Fr(0): Fr(1)}, 0
    while t:
        m += 1
        t = {k: v * (q - m + 1) / m for k, v in p_mul(t, g, cut).items()}
        t = {k: v for k, v in t.items() if v}
        for k, v in t.items(): out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}
def isbad(e): return e < 0 or e.denominator != 1
def nu(f): return min((k for k in f if isbad(k)), default=None)
def chain_test(num, den, m, steps, rng, cut0, special=None):
    """exact Puiseux continuation F_{n+1} = u_n'' + 2F_n - F_{n-1}, u = F^{den/num}. The leading coefficient of
       each F is scaled to one before the power is taken (only exponents and nonvanishing matter, so a nonzero
       constant factor of u is replaced by one). Returns the list of nu(F_n)."""
    q = Fr(den, num)
    Fm = {Fr(k): Fr(rng.randint(-5, 5)) for k in range(0, 4)}
    F = {Fr(m): Fr(1)}
    for k in range(1, 3): F[Fr(m + k)] = Fr(rng.randint(-5, 5))
    Fm = {k: v for k, v in Fm.items() if v}; F = {k: v for k, v in F.items() if v}
    if special == "cancel":                              # make the regular part of F_1 vanish to high order
        Fm = {k: 2 * v for k, v in F.items()}
    out = []
    width = Fr(cut0)
    for _ in range(steps):
        e = min(F); lead = F[e]
        unit = {k - e: v / lead for k, v in F.items() if k - e <= width}
        U = {k + q * e: v for k, v in p_pow_unit(unit, q, width).items()}
        U2 = {k - 2: v * k * (k - 1) for k, v in U.items() if k * (k - 1)}
        G = dict(U2)
        top = q * e + width - 2                          # exponents above top are not reliable any more
        for k, v in F.items(): G[k] = G.get(k, 0) + 2 * v
        for k, v in Fm.items(): G[k] = G.get(k, 0) - v
        G = {k: v for k, v in G.items() if v and k <= top}
        if not G: return out
        width = min(width, top - min(G))
        out.append(nu(G))
        Fm, F = F, G
    return out

# ----------------------------------------------------------------
def main():
    rng = random.Random(20261227)
    allok = True
    def line(s): print(s, flush=True)

    # self-test of the exponential
    st = True
    for _ in range(60):
        x, y = Fr(rng.randint(-10**6, 10**4), 10**4), Fr(rng.randint(-10**6, 10**6), 10**4)
        r, i = cexp(x, y)
        # e^{z} e^{-z/2} e^{-z/2} = 1 and |e^z| = e^x, tested with balls
        r2, i2 = cexp(-x / 2, -y / 2)
        a1, a2 = badd(bmul(r2, r2), bneg(bmul(i2, i2))), bscale(bmul(r2, i2), 2)
        one, zer = badd(bmul(r, a1), bneg(bmul(i, a2))), badd(bmul(r, a2), bmul(i, a1))
        st &= abs(one[0] - ONE) <= one[1] and abs(zer[0]) <= zer[1]
    try:
        import mpmath
        mpmath.mp.dps = 50
        for _ in range(60):
            x, y = Fr(rng.randint(-10**6, 10**4), 10**4), Fr(rng.randint(-10**6, 10**6), 10**4)
            r, i = cexp(x, y)
            z = mpmath.exp(mpmath.mpc(mpmath.mpf(x.numerator) / x.denominator, mpmath.mpf(y.numerator) / y.denominator))
            tol = mpmath.mpf(10)**(-45) * abs(z)
            st &= abs(mpmath.mpf(r[0]) / ONE - z.real) <= mpmath.mpf(r[1]) / ONE + tol
            st &= abs(mpmath.mpf(i[0]) / ONE - z.imag) <= mpmath.mpf(i[1]) / ONE + tol
        note = "with mpmath at 50 digits"
    except ImportError:
        note = "without mpmath"
    line(f"self-test of the ball exponential ({note}): {'ok' if st else 'BAD'}")
    allok &= st

    # ---- claim 2: the equation in the variable w, exact test on w^(4-j) e^{-(1+lam) w}
    ok2 = True
    for alpha in (Fr(4), Fr(4, 3), Fr(1), Fr(7, 5)):
        for j in range(5):
            for lam in (Fr(0), Fr(3, 4), Fr(15, 8), Fr(-2, 7)):
                # (w d/dw)^2 of w^s e^{-t w} is (s^2 w^s - (2s+1) t w^{s+1} + t^2 w^{s+2}) e^{-t w}
                s, t = alpha - j, 1 + lam
                lhs = {s: s * s, s + 1: -(2 * s + 1) * t, s + 2: t * t}
                # right side of (7): w^(alpha+2)[h-2h'+h''+(2alpha+1)(h'-h)/w+alpha^2 h/w^2], h = w^-j e^{-lam w}
                h = {-j: Fr(1)}
                h1 = {-j: -lam, -j - 1: Fr(-j)}
                h2 = {-j: lam * lam, -j - 1: 2 * lam * j, -j - 2: Fr(j * (j + 1))}
                rhs = {}
                def acc(f, c, sh):
                    for k, v in f.items():
                        kk = k + sh + alpha + 2
                        rhs[kk] = rhs.get(kk, 0) + c * v
                acc(h, 1, 0); acc(h1, -2, 0); acc(h2, 1, 0)
                acc(h1, 2 * alpha + 1, -1); acc(h, -(2 * alpha + 1), -1); acc(h, alpha**2, -2)
                ks = set(lhs) | set(rhs)
                ok2 &= all(lhs.get(k, 0) == rhs.get(k, 0) for k in ks)
    # phases: the exponents 3/4 and 15/8 times (3/2)^j T with T = 2 pi 2^N are multiples of 2 pi for N >= j+3
    ph = all((g * P32**j * 2**(j + 3)).denominator == 1 for g in (G1, G2) for j in range(60))
    bad = (G2 * P32**5 * 2**4).denominator == 1          # negative control: N = 4 is too small for j = 5
    ok2 = ok2 and ph and not bad
    line(f"CLAIM 2: {'PASS' if ok2 else 'FAIL'}  algebra of the rigid tail equation (7) and of the phases in Section 8 "
         "(exact). The analytic part, Sections 2 to 6, is a written proof")
    allok &= ok2

    # ---- claim 3: singularity lemma, exact tests
    ok3, cases, mins = True, 0, 0
    for num, den in ((3, 2), (5, 2), (4, 3), (2, 1), (3, 1)):
        p = Fr(num, den)
        for m in range(1, 9):
            if m % num == 0: continue
            for special in (None, "cancel"):
                nus = chain_test(num, den, m, 4, rng, 5, special)
                prev = Fr(m) / p                         # nu(u_0)
                ok3 &= len(nus) >= 2 and nus[0] == prev - 2
                for n in range(1, len(nus)):
                    if nus[n] is None: ok3 = False; break
                    if nus[n - 1] < 0: ok3 &= nus[n] == nus[n - 1] / p - 2 and -2 * p / (p - 1) < nus[n] < nus[n - 1]
                    else: ok3 &= nus[n] <= nus[n - 1] - 2
                cases += 1; mins += len(nus)
    ctrl = chain_test(3, 2, 3, 3, rng, 5)                # negative control: order 3 at p = 3/2 is harmless
    ok3 = ok3 and all(x is None for x in ctrl) and len(ctrl) == 3
    line(f"CLAIM 3: {'PASS' if ok3 else 'FAIL'}  exponent rule of Lemma 7 on {cases} exact Puiseux chains ({mins} steps), "
         "and a zero of order 3 stays harmless (control). The lemma itself is a written proof")
    allok &= ok3

    # ---- claim 4: majorant and the simple zero
    val, A0, mono = majorant_step(SIGMA0, BETA)
    csig = exp_up(G1 * SIGMA0) * A0                      # C_sigma of Section 9
    okm = val <= Fr(6619, 10**4) <= BETA and mono and csig <= Fr(317, 10)
    v2, _, _ = majorant_step(Fr(4), BETA)
    okm = okm and v2 > BETA                              # negative control
    ser = series(Fr(20))
    ex, a, b = ser
    s1 = sum(abs(b[x]) * exp_up(-x * SIGMA0) for x in ex[1:])
    s2 = sum(abs(a[x]) * exp_up(-x * SIGMA0) for x in ex[1:])
    okm = okm and s1 <= BETA and s2 <= A0                # consistency of the partial sums
    line(f"  majorant at sigma0={dec(SIGMA0,1,True)}: right side of (14) <= {dec(val,4,True)} <= 0.7. "
         f"Partial sums {dec(s1,4,True)} and {dec(s2,4,True)} over {len(ex)-1} exponents. C_sigma0 <= {dec(csig,1,True)}. At sigma=4 the test fails as it must")
    good, h0, d1, d2 = zero_certificate(ser, W0, RHO, A0, BETA)
    line(f"  at w0=4.0795753826+3.8224233671i: |G|<={dec(h0,5,True)}, |G'|>={dec(d1,4,False)}, |G''|<={dec(d2,3,True)} on |w-w0|<=0.05 (the first is mostly the tail bound)")
    good2, *_ = zero_certificate(ser, (W0[0] + Fr(1, 5), W0[1]), RHO, A0, BETA)
    ok4 = okm and good and not good2 and h0 <= Fr(63, 10**5) and d1 >= Fr(6095, 10**4) and d2 <= Fr(3993, 1000)
    line(f"CLAIM 4: {'PASS' if ok4 else 'FAIL'}  the limit function G has exactly one zero in |w-w0|<0.05 and it is simple "
         "(certified). The shifted centre w0+0.2 is refused (control)")
    allok &= ok4

    # ---- claim 5: the constants in Section 10, p >= 5/2
    # S(5/2) = 2 (5/2)^(10/3) >= 42, i.e. (5/2)^10 >= 21^3
    c = [Fr(5, 2)**10 >= Fr(21)**3]
    # powers of 28: rational upper bounds r with r^4 >= 28^(-k), k integer
    def up28(k):                                         # upper bound of 28^(-k/4)
        n = int(Fr(2**240) / Fr(28)**k) + 1
        lo, hi = 0, 1 << 61
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if mid**4 >= n: hi = mid
            else: lo = mid
        assert hi**4 >= n
        return Fr(hi, 2**60)
    r34, r32 = up28(3), up28(6)
    q = Fr(5, 2)**4 * up28(10)                           # 28^(-2.5) >= 28^(-2.625)
    c.append(q <= Fr(1, 100))
    c.append(q * Fr(1, 5) + Fr(3, 2) * r34 * Fr(6, 5) + Fr(9, 16) * Fr(6, 5) * up28(16) <= Fr(1, 5))
    c.append((Fr(9, 5) + Fr(27, 40) * up28(12)) / (1 - q / 2) <= Fr(37, 20))
    R = Fr(5, 4) * Fr(37, 20) * Fr(5, 2)**3 * r32 + Fr(3, 2) * r34 * Fr(1, 5) + Fr(27, 40) * r32
    c.append(R <= Fr(2731, 10**4) < Fr(1, 2))
    lnlow = 3 if exp_up(3) <= 28 else 0                  # log 28 >= 3
    c.append(lnlow * Fr(3, 4) >= 2 and lnlow > Fr(6, 5))
    ok5 = all(c)
    line(f"CLAIM 5: {'PASS' if ok5 else 'FAIL'}  constants of Section 10 for p >= 5/2 (exact): remainder <= {dec(R,4,True)} < 1/2. "
         "The reduction to these constants is a written proof")
    allok &= ok5

    ok1 = st and ok2 and ok3 and ok4
    line(f"CLAIM 1: {'PASS' if ok1 else 'FAIL'}  COMPUTER PART ONLY of the main theorem at p = 3/2 (claims 2 to 4 hold). "
         "The theorem itself is not verified by this program. It rests on the written proof in proof.md")
    allok &= ok1
    line("ALL PASS (computer parts)" if allok else "SOME CHECK FAILED")
    return 0 if allok else 1

if __name__ == "__main__":
    sys.exit(main())
