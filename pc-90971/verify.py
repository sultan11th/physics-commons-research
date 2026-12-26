#!/usr/bin/env python3
"""Checker for: log h(e^X) is strictly concave on the whole real line (Einstein-phonon Eliashberg eigenvalue).

Run:  python3 -I verify.py        (numpy needed, one core, a few minutes)

Arithmetic used in the proof steps
  * cells: Python integers and fractions, every division, square root and transfer rounded outward.
    Floating point only proposes trial vectors, whose quality is then measured exactly.
  * spectral bounds and the tail: sums, products, quotients and square roots of POSITIVE doubles (differences only
    between dyadic grid points, which are exact). Relative error of each result is far below 1e-9 and each result is
    multiplied by UP = 1 + 1e-9.
Section numbers refer to proof.md.
"""
import sys, math, time, random
from fractions import Fraction as Fr
from math import isqrt
import numpy as np

UP = 1 + 1e-9
X0 = 300
P = 60                      # transfers are stored as integers / 2**P
YB = 40                     # trial entries are integers of about YB bits
ONE = 1 << P

# ---------------------------------------------------------------- exact helpers
def up(q, bits=80):
    """smallest multiple of 2^-bits that is >= q"""
    return Fr(-((-q.numerator << bits) // q.denominator), 1 << bits)

def sqrt_up(q, bits=60):
    """rational >= sqrt(q), q >= 0"""
    if q <= 0:
        return Fr(0)
    n = -((-q.numerator << (2 * bits)) // q.denominator)
    return Fr(isqrt(n) + 1, 1 << bits)

def pack(c, B):
    """sum c_i 2^(B i) for signed integers |c_i| < 2^(B-1), B a multiple of 8"""
    nb = B // 8
    pos = b''.join((v if v > 0 else 0).to_bytes(nb, 'little') for v in c)
    neg = b''.join((-v if v < 0 else 0).to_bytes(nb, 'little') for v in c)
    return int.from_bytes(pos, 'little') - int.from_bytes(neg, 'little')

def polymul_window(a, b, lo, hi):
    """exact coefficients lo..hi-1 of the product of the integer polynomials a and b (Kronecker substitution)"""
    bound = max(map(abs, a)) * max(map(abs, b)) * min(len(a), len(b))
    B = (bound.bit_length() + 2 + 7) // 8 * 8
    n = len(a) + len(b) - 1
    nb = B // 8
    bias = int.from_bytes((b'\0' * (nb - 1) + b'\x80') * n, 'little')
    raw = (pack(a, B) * pack(b, B) + bias).to_bytes(nb * (n + 1), 'little')
    half = 1 << (B - 1)
    return [int.from_bytes(raw[nb * i:nb * (i + 1)], 'little') - half for i in range(lo, hi)]

def numerator(c, y):
    """Z_n = sum_m (c_|n-m| + c_(n+m+1)) y_m - 2 y_n sum_{j<=n} c_j for n < N, c_0 = 0, len(c) = 2N (exact)"""
    N = len(y)
    ext = y[::-1] + y                          # even extension, position N+n carries y_n
    ker = c[1:][::-1] + c                      # position 2N-1+j carries c_|j|
    out = polymul_window(ext, ker, 3 * N - 1, 4 * N - 1)
    s = 0
    for n in range(N):
        s += c[n]
        out[n] -= 2 * s * y[n]
    return out

# ---------------------------------------------------------------- transfers and their derivatives, rounded down
def transfers_X(t, J):
    """a = t/(t+j^2) and its first three derivatives in X = log x"""
    p, q = t.numerator, t.denominator
    C = [[0], [0], [0], [0]]
    for j in range(1, J):
        d = p + q * j * j; k = q * j * j       # a = p/d, 1-a = k/d
        C[0].append(ONE * p // d)
        C[1].append(ONE * 2 * p * k // d ** 2)
        C[2].append(ONE * 4 * p * k * (k - p) // d ** 3)
        C[3].append(ONE * 8 * p * k * (d * d - 6 * p * k) // d ** 4)
    return C

def transfers_L(t, J):
    """b = 1/(t+j^2) and its first three derivatives in t"""
    p, q = t.numerator, t.denominator
    C = [[0], [0], [0], [0]]
    for j in range(1, J):
        d = p + q * j * j
        C[0].append(ONE * q // d)
        C[1].append(-ONE * q ** 2 // d ** 2)
        C[2].append(ONE * 2 * q ** 3 // d ** 3)
        C[3].append(-ONE * 6 * q ** 4 // d ** 4)
    return C

# ---------------------------------------------------------------- floating point trial vectors (no rigour needed)
def trial(c, N):
    c = np.array(c, float) / ONE
    n = np.arange(N); w = 2.0 * n + 1
    diag = 2 * np.cumsum(c[:N])
    if N <= 200:
        M = c[np.abs(n[:, None] - n[None, :])] + c[n[:, None] + n[None, :] + 1]
        M[n, n] -= diag
        v = np.linalg.eigh(M / np.sqrt(w[:, None] * w[None, :]))[1][:, -1]
    else:
        L = 4 * N
        ker = np.zeros(L); ker[:2 * N] = c[:2 * N]; ker[-(2 * N - 1):] = c[1:2 * N][::-1]
        fk = np.fft.rfft(ker)
        x2 = c[1] / (1 - c[1])
        v = 1 / (1 + (n + .5) ** 2 / x2) / np.sqrt(w)
        for _ in range(24):
            y = v / np.sqrt(w)
            e = np.zeros(L); e[:N] = y; e[-N:] = y[::-1]
            z = np.fft.irfft(np.fft.rfft(e) * fk, L)[:N]
            v = (z - diag * y) / np.sqrt(w) + v
            v /= np.linalg.norm(v)
    y = v / np.sqrt(w)
    y *= np.sign(y[0]) / np.abs(y).max()
    return [int(round(s)) for s in (y * 2.0 ** YB).tolist()]

# ---------------------------------------------------------------- norm bounds (section 4)
def norm_X(x):
    """bound for the norm of K'(X) for every argument <= x. K'', K''', K'''' are bounded by 2, 4, 16 times it"""
    x = float(x); t = x * x; J = int(20 * x) + 100
    j = np.arange(1, J + 1.0)
    d = np.where(j <= x * UP, .5, 2 * t * j * j / (t + j * j) ** 2)
    s = 1 + (4 * j / ((2 * j - 1) * (2 * j + 1)) * d).sum() + 4 * t / (3.0 * J * J)
    return Fr(s * UP)

def norm_L(t, k):
    """bound for the norm of the k-th t-derivative of L for all arguments >= t"""
    j = np.arange(1, 2001.0)
    d = math.factorial(k) * (float(t) + j * j) ** (-(k + 1.0))
    s = 2 * d[0] + (4 * j / ((2 * j - 1) * (2 * j + 1)) * d).sum() + math.factorial(k) * 1e-6
    return Fr(s * UP)

# ---------------------------------------------------------------- second eigenvalue, small x (section 5.1)
KM = 2000
def _chat():
    out = []
    odd = np.cumsum(1 / (2 * np.arange(0, 2 * KM + 2) + 1.0))    # odd[i] = 1 + 1/3 + ... + 1/(2i+1)
    for k in range(1, KM + 1):
        w = 2 * k + 3; j = np.arange(1, k + 1.0)
        c = (8 * j * j / (w * (w - 2 * j) * (w + 2 * j))).sum() * UP                      # rows n > k
        c = max(c, odd[2 * k] * UP - 2)                                                   # row n = k
        if k >= 2:
            c = max(c, (odd[k + 1] + odd[k - 2]) * UP - 3)                                # rows 1 <= n < k
        out.append(max(c, 0.0) + 1e-12)
    return np.array(out)
CHAT = _chat()

def second_small(tlo, thi, form):
    """bound for the second eigenvalue of K (form X) or L (form L) for t in [tlo, thi]"""
    k = np.arange(1, KM + 1.0); lo = float(tlo) / UP
    f = float(thi) * UP if form == 'X' else 1.0
    s = (f * (2 * k + 1) / ((lo + k * k) * (lo + (k + 1) ** 2)) * CHAT).sum() + 2 * f / KM ** 1.5
    return Fr(s * UP)

# ---------------------------------------------------------------- box majorants for R (section 5.2, 6)
def boxes(C2, b, k):
    """C2 = 2: real axis. C2 = 1: strip |Im X| <= pi/6. Valid for every |x| >= b.
    returns bounds for ||R u||^2, for ||R|| and (C2 = 2 only) for u'Ru"""
    L, Tm = 32.0, 64.0
    m = lambda r: 1 / np.sqrt(1 + C2 * r * r + r ** 4)
    p = lambda r: r * r * m(r)
    d = 2.0 ** -k; h = 1 / b * UP
    g = np.concatenate([np.arange(0, 4, d), np.arange(4, 8, 4 * d), np.arange(8, 16, 8 * d), np.arange(16, Tm + .1, .25)])
    t0, t1 = g[:-1], g[1:]; ln = t1 - t0; ns = int(np.searchsorted(g, L))
    PI = np.cumsum(p(t1) * ln)
    def mesh(F, l):                             # unimodal majorant: integral + mesh * maximum
        i = int(F.argmax())
        G = np.concatenate([np.maximum.accumulate(F[:i + 1]), np.maximum.accumulate(F[i + 1:][::-1])[::-1]])
        return (G * l).sum() + G[i] * h
    FA = t1 * m(t0) ** 2; FH = np.minimum(t1 * m(t0), 1 / math.sqrt(C2 + 2) * UP)
    ta = 5 * (1 / (2 * Tm ** 2) + h / Tm ** 3)
    W, K, Q = [], [], []
    for i in range(ns):
        s0, s1 = g[i], g[i + 1]
        dist = np.maximum(0, np.maximum(t0 - s1, s0 - t1))
        core = np.minimum((5 + s1 * s1 + t1 * t1) * m(s0 + t0), 5.0) * m(dist)
        A = mesh(core * FA, ln) + ta; H = mesh(core * FH, ln) + 4 * ta
        D = s1 * s1 / 3 if i == 0 else min(s1 * s1 / 3, (PI[i] + h / 2 * p(s1 + h / 2)) / s0)
        K.append(p(s1) * H + D)
        if i == 0:
            W.append((A + 1 / 3) ** 2 * s1 ** 3); Q.append((A + 1 / 3) * s1)
        else:
            o = p(s1) * A + D * m(s0)
            W.append(o * o / s0); Q.append(o * m(s0) / s0)
    I = 3.6276 if C2 == 1 else 3.1416           # >= integral of m over the line
    fac = 1 + 5 / L ** 2
    aL = fac * (4 * (.61 + h / 2) + 8 * (I + h) / L) + 1
    HL = 1 + fac * (4 / L ** 2 * (.5 + math.log(L / 2) * UP + h) + 2 / L * (I + h))
    rest = 1 / (4 * L ** 4) + h / L ** 5
    return (mesh(np.array(W), ln[:ns]) + aL ** 2 * rest) * UP, max(max(K), HL) * UP, (mesh(np.array(Q), ln[:ns]) + aL * rest) * UP

# ---------------------------------------------------------------- one cell (section 3)
def tail_rows(y, N, t, form, nz):
    """bound for the norm of the rows n >= N of the operator applied to the normalised trial vector"""
    if form == 'X':
        xh = isqrt(math.ceil(t)) + 1; t2 = t * t
    else:
        xh = 1; t2 = Fr(1)
    def T(K):                                  # >= sum_{k>=K} min(1, t^2/k^4)
        if K < xh:
            return Fr(xh - K) + T(xh)
        return t2 / K ** 4 + t2 / (3 * K ** 3)
    s = Fr(0); step = max(1, N // 40)
    for m0 in range(0, N, step):
        m1 = min(N, m0 + step)
        s += sum(map(abs, y[m0:m1])) * (sqrt_up(T(N - m1 + 1)) + sqrt_up(T(N + m0 + 1)))
    return up(sqrt_up(s * s / (nz * (2 * N + 1))))

def cell(form, lo, hi, B, corrupt=False, kappa=0, full=False):
    """bounds on the closed cell [lo, hi] (x for form X, t for form L). Returns (upper bound of the test quantity, N).
    corrupt and kappa are for negative controls: a wrong trial vector, and the reparametrised family X = Y + kappa Y^2/2,
    whose logarithm has second derivative F'' + kappa F' at the centre"""
    c = (lo + hi) / 2
    if form == 'X':
        dl = up(max(hi / c - 1, c / lo - 1)); t = c * c
        N = max(100, int(14 * c)); C = transfers_X(t, 2 * N)
        M1 = norm_X(hi); M2, M3, M4 = 2 * M1, 4 * M1, 16 * M1; cf = (1, 2, 4)
    else:
        dl = (hi - lo) / 2; t = c; N = 100; C = transfers_L(t, 2 * N)
        M1, M2, M3, M4 = (norm_L(lo, k) for k in (1, 2, 3, 4)); cf = (1, 1, 2)
    if kappa:
        C[2] = [a + kappa * b for a, b in zip(C[2], C[1])]
    y = trial(C[0], N)
    if corrupt:
        y = [v if i % 2 == 0 else -v for i, v in enumerate(y)]
    nz = sum((2 * i + 1) * v * v for i, v in enumerate(y))
    eta = Fr(3 * N, ONE)
    tr = tail_rows(y, N, t, form, nz)
    ex, rs = [], []
    for k in range(4):
        Z = numerator(C[k], y)
        q = Fr(sum(a * b for a, b in zip(y, Z)), nz * ONE)
        ex.append(q)
        if k < 3:
            sq = Fr(sum(-((-a * a) // (2 * i + 1)) for i, a in enumerate(Z)), nz * ONE * ONE)
            rs.append(up(sqrt_up(up(sq - q * q) + (cf[k] * tr) ** 2) + 2 * eta))
    q, m, e, e3 = ex; r0, r1, r2 = rs
    d2 = dl * dl / 2
    s = up(dl * abs(m) + d2 * M2 + 2 * eta)
    qlo = q - s
    gap = qlo - B
    if gap <= 0:
        return Fr(10 ** 6), N
    rho = up(r0 + dl * r1 + d2 * M2)
    sg = up(rho / gap)
    lam_lo, lam_hi = qlo, up(q + s + rho * rho / gap)
    dm = up(dl * abs(e) + d2 * M3 + 2 * M1 * sg + 2 * eta)
    m_abs = max(abs(m) - dm, Fr(0))
    g = up(r1 + dl * r2 + d2 * M3 + (M1 + abs(m) + dl * abs(e)) * Fr(14143, 10000) * sg)
    sec = up(e + dl * abs(e3) + d2 * M4 + 2 * M2 * sg + 2 * eta + 2 * g * g / gap)
    if full:                                   # enclosure of the logarithmic derivative
        return (m - dm) / lam_hi, (m + dm) / lam_lo
    if form == 'X':                            # (h h'' - h'^2)/h^2, an upper bound for F''
        val = lam_hi * max(sec, Fr(0)) - m_abs ** 2
        val = val / lam_hi ** 2 if val < 0 else val
    else:                                      # l l_t + t (l l_tt - l_t^2)
        mt = m + dm
        val = (lam_lo * mt if mt < 0 else lam_hi * mt) + (hi * (lam_hi * max(sec, Fr(0))) - lo * m_abs ** 2)
    return val, N

def cover(form, start, end, first, Bfun, log):
    """cover [start, end] by certified closed cells that share endpoints. Returns (count, worst value)"""
    lo = start; w = first; n = 0; worst = -10.0
    while lo < end:
        hi = lo * (1 + w) if form == 'X' else lo + w
        hi = min(Fr(math.ceil(hi * 4096), 4096), end)
        val, N = cell(form, lo, hi, Bfun(lo, hi))
        if val >= Fr(-1, 500):                 # ask for a visible margin, else halve the cell
            w = w / 2
            if w < Fr(1, 2000):
                raise ArithmeticError('no certificate near %s' % float(lo))
            continue
        n += 1; worst = max(worst, float(val))
        log.append((form, str(lo), str(hi), N, float(val)))
        lo = hi
        w = min(w * Fr(5, 4), first)
    return n, worst

# ---------------------------------------------------------------- tail (section 7)
def tail_test(x, W, ka, B1, b):
    """True if section 7 gives h h'' < h'^2 for every argument >= x"""
    # lower bound for N(x) = sum f(r/x)^2 / r, positive terms
    r = np.arange(int(40 * x)) + .5
    mu = float((1 / ((1 + (r / x) ** 2) ** 2 * r)).sum()) / UP
    rho = .5235987755                          # < pi/6
    eB = (41 + .75 * (2.1 + math.log(2 * b))) / b ** 2
    V = W / (mu - ka); Vm = V / (mu - ka); Vmm = 2 * Vm / (mu - ka)
    n1 = 2.5 / x ** 2; n2 = 25 / x ** 2
    SX = (eB / rho + V / rho) / mu
    mp = 1 + n1 + SX
    ml = (1 - n1 - SX) / (1 + (B1 + V) / mu ** 2 + Vm / mu)
    lhs = (math.log(2 * x) + 2.4) * n2 + (2 * (B1 + V) / mu ** 2 + 2 * Vm / mu + Vmm) * mp ** 2 \
        + 2 * mp * (SX + Vm / rho) + 2 * eB / rho ** 2 + 2 * V / rho ** 2
    return lhs * UP, ml ** 2 / UP, mu

# ---------------------------------------------------------------- main
def f1(z2):
    return 1 / (1 + z2)

def check_split(rng):
    """exact check of I + K = u u' + R with R_nm = G/sqrt(r r') + delta D_n and G = s^2 t^2 (5+s^2+t^2) f f f f"""
    for _ in range(400):
        x = Fr(rng.randint(1, 400), rng.randint(1, 40)); n = rng.randint(0, 30)
        k = n if rng.random() < .3 else rng.randint(0, 30)
        a = lambda j: x * x / (x * x + j * j) if j else Fr(0)
        rn, rk = Fr(2 * n + 1, 2), Fr(2 * k + 1, 2); s, t = rn / x, rk / x
        # everything multiplied by sqrt(r_n r_m)
        K = (a(abs(n - k)) + a(n + k + 1)) / 2 - (sum(a(j) for j in range(1, n + 1)) if n == k else 0)
        G = s * s * t * t * (5 + s * s + t * t) * f1((s - t) ** 2) * f1((s + t) ** 2) * f1(s * s) * f1(t * t)
        D = sum(1 - a(j) for j in range(1, n + 1)) if n == k else 0
        if K + (rn if n == k else 0) != f1(s * s) * f1(t * t) + G + D:
            return False
    return True

def r_up(v, d=4):
    """printed upper bound, rounded up"""
    return '%.*f' % (d, math.ceil(float(v) * 10 ** d) / 10 ** d)

def r_dn(v, d=4):
    """printed lower bound, rounded down"""
    return '%.*f' % (d, math.floor(float(v) * 10 ** d) / 10 ** d)

def main():
    T0 = time.time(); ok = {}
    def claim(i, good, text):
        ok[i] = bool(good)
        print('CLAIM %d: %s  %s  [%.0f s]' % (i, 'PASS' if good else 'FAIL', text, time.time() - T0), flush=True)

    split = check_split(random.Random(1))
    r3 = boxes(2, 3.0, 7)[1]
    B3 = Fr(r3) - 1
    b0 = X0 * math.exp(-.5235987757) / UP
    W, ka, _ = boxes(1, b0, 8)
    _, _, B1 = boxes(2, float(X0), 8)
    claim(1, split and r3 < 1.24 and ka < 1.34 and W < .47 and B1 < .38,
          'exact splitting, second eigenvalue of K <= %s for x >= 3, strip bounds ||R|| <= %s, ||Ru||^2 <= %s, u\'Ru <= %s'
          % (r_up(up(B3, 20)), r_up(ka), r_up(W), r_up(B1)))

    log = []
    def cov(form, a, b, first, Bf):
        try:
            return cover(form, Fr(a), Fr(b), first, Bf, log)
        except ArithmeticError as e:
            print('  ', e); return 0, float('nan')
    n0, w0 = cov('L', 0, 1, Fr(1, 25), lambda lo, hi: second_small(lo, hi, 'L'))
    claim(2, n0 and w0 < 0, "F'' < 0 for 0 < x <= 1: %d closed cells in t = x^2, l l_t + t(l l_tt - l_t^2) <= %s" % (n0, r_up(w0) if n0 else 'nan'))
    n1, w1 = cov('X', 1, 3, Fr(1, 25), lambda lo, hi: second_small(lo * lo, hi * hi, 'X'))
    n2, w2 = cov('X', 3, X0, Fr(1, 25), lambda lo, hi: B3)
    claim(3, n1 and n2 and max(w1, w2) < -0.0019,
          "F'' < 0 for 1 <= x <= %d: %d + %d closed cells in log x, F'' <= %s" % (X0, n1, n2, r_up(max(w1, w2), 5) if n1 and n2 else 'nan'))
    joined = log and log[0][1] == '0' and all(p[2] == q[1] for p, q in zip(log, log[1:])) and log[-1][2] == str(X0)

    lhs, rhs, mu = tail_test(float(X0), W, ka, B1, b0)
    claim(4, lhs < rhs and mu > 7, "F'' < 0 for x >= %d: h h'' <= %s < %s <= h'^2 at every such x (1 + h >= %s)" % (X0, r_up(lhs), r_dn(rhs), r_dn(mu)))

    good = True; txt = []
    for s, a, b in ((Fr(1, 2), PTS[0][0], PTS[0][1]), (Fr(1), PTS[1][0], PTS[1][1]), (Fr(3, 2), PTS[2][0], PTS[2][1])):
        a, b = Fr(a), Fr(b)
        Bf = (lambda x: second_small(x * x, x * x, 'X')) if b <= 3 else (lambda x: B3)
        lo = cell('X', a, a, Bf(a), full=True)[0]; hi = cell('X', b, b, Bf(b), full=True)[1]
        good &= lo > s > hi
        txt.append('s=%s: %s < x_s < %s' % (s, float(a), float(b)))
    claim(5, good, 'location of the maximizer of h(x)/x^s: ' + ', '.join(txt))

    c1 = cell('X', Fr(3), Fr(301, 100), B3)[0] < 0
    c2 = cell('X', Fr(3), Fr(301, 100), B3, corrupt=True)[0] >= 0
    c3 = cell('X', Fr(3), Fr(301, 100), B3, kappa=1)[0] >= 0
    bb = 30 * math.exp(-.5235987757) / UP
    W3, k3, _ = boxes(1, bb, 7); q3 = tail_test(30.0, W3, k3, boxes(2, 30.0, 7)[2], bb)
    c4 = not q3[0] < q3[1]
    print('controls: true cell accepted %s, wrong trial vector rejected %s, family with positive curvature rejected %s, '
          'tail test from x = 30 rejected %s' % (c1, c2, c3, c4))
    claim(6, joined and all(ok[i] for i in (1, 2, 3, 4)) and c1 and c2 and c3 and c4,
          "F'' < 0 on the whole line: cells share endpoints from 0 to %d, tail from %d, controls behave" % (X0, X0))
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'w') as fh:
            fh.write('form lo hi modes upper_bound\n')
            for r in log:
                fh.write('%s %s %s %d %.6f\n' % r)
    sys.exit(0 if all(ok.values()) else 1)

PTS = (('3.6', '3.7'), ('1.2', '1.21'), ('0.62', '0.64'))

if __name__ == '__main__':
    main()
