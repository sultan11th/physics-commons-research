#!/usr/bin/env python3
"""Checker for the endpoint constant Xi. Run: python3 -I verify.py   (inside out/)
Rigorous part: exact integers and fractions, and mpmath interval arithmetic (outward rounding).
Floating-point part: labelled TEST, never part of a proof."""
import json, os, sys, time
from fractions import Fraction as Fr
from math import comb, lcm
import numpy as np
from numpy.polynomial import legendre as Leg
import mpmath
from mpmath import iv
iv.prec = 1400
HERE = os.path.dirname(os.path.abspath(__file__))
CERT = json.load(open(os.path.join(HERE, 'certificate.json')))
t0 = time.time()

# ---------- intervals ----------
def I(q):
    if isinstance(q, Fr): return iv.mpf(q.numerator) / iv.mpf(q.denominator)
    return iv.mpf(q)
def up(x): return iv.mpf(x.b)
def pos(x):                     # enclosure of a quantity known to be >= 0
    return iv.mpf([0 if x.a < 0 else x.a, x.b])
def sq(x): return iv.sqrt(pos(x))
def frac(e):                    # exact value of an endpoint
    sg, man, ex, _ = e._mpi_[0]; q = Fr(int(man)) * Fr(2)**int(ex); return -q if sg else q
def dec(q, d, upward):          # decimal string rounded down or up
    n = q * 10**d; k = -((-n.numerator) // n.denominator) if upward else n.numerator // n.denominator
    return ('-' if k < 0 else '') + '%d.%0*d' % (abs(k) // 10**d, d, abs(k) % 10**d)
def show(x, d=12): return '[%s, %s]' % (dec(frac(x.a), d, False), dec(frac(x.b), d, True))
def hi(x, d=6): return dec(frac(x.b), d, True)
def lo(x, d=6): return dec(frac(x.a), d, False)
def ge(x, q): return frac(x.a) >= Fr(q)          # certainly >= : lower endpoint, exact comparison
def le(x, q): return frac(x.b) <= Fr(q)          # certainly <= : upper endpoint, exact comparison

# ---------- exact polynomials: integer coefficient array times a fraction ----------
def pack(A, B):                 # evaluate sum a_k 2^(B k), signed
    nb = B // 8
    p = b''.join((int(a) if a > 0 else 0).to_bytes(nb, 'little') for a in A)
    m = b''.join((-int(a) if a < 0 else 0).to_bytes(nb, 'little') for a in A)
    return int.from_bytes(p, 'little') - int.from_bytes(m, 'little')
def unpack(v, B, n):
    nb = B // 8; sg = 1
    if v < 0: v, sg = -v, -1
    b = v.to_bytes(nb * (n + 1), 'little'); out = []; c = 0; half = 1 << (B - 1); full = 1 << B
    for k in range(n):
        d = int.from_bytes(b[k * nb:(k + 1) * nb], 'little') + c
        if d >= half: d -= full; c = 1
        else: c = 0
        out.append(sg * d)
    assert int.from_bytes(b[n * nb:], 'little') + c == 0
    return out
class P:                        # two variables x,y in [0,1]; one variable: second size 1
    def __init__(s, a, f=Fr(1)): s.a = a; s.f = Fr(f)
    def __mul__(s, o):
        if not isinstance(o, P): return P(s.a, s.f * o)
        (n, m), (k, l) = s.a.shape, o.a.shape; M = m + l - 1
        big = lambda A: max(int(abs(v)).bit_length() for v in A.ravel())
        B = big(s.a) + big(o.a) + (min(n, k) * min(m, l)).bit_length() + 2; B = 8 * (B // 8 + 1)
        def pad(A): Z = np.zeros((A.shape[0], M), dtype=object); Z[:, :A.shape[1]] = A; return Z.ravel()
        v = pack(pad(s.a), B) * pack(pad(o.a), B)
        R = np.array(unpack(v, B, (n + k) * M), dtype=object).reshape(n + k, M)[:n + k - 1]
        return P(R, s.f * o.f)
    __rmul__ = __mul__
    def __add__(s, o):
        d = lcm(s.f.denominator, o.f.denominator); p, q = int(s.f * d), int(o.f * d)
        R = np.zeros((max(s.a.shape[0], o.a.shape[0]), max(s.a.shape[1], o.a.shape[1])), dtype=object)
        R[:s.a.shape[0], :s.a.shape[1]] += s.a * p; R[:o.a.shape[0], :o.a.shape[1]] += o.a * q
        return P(R, Fr(1, d))
    def __sub__(s, o): return s + o * Fr(-1)
    def dx(s):
        if s.a.shape[0] == 1: return P(s.a * 0)
        return P(s.a[1:] * np.arange(1, s.a.shape[0]).astype(object)[:, None], s.f)
    def T(s): return P(s.a.T, s.f)
    def dy(s): return s.T().dx().T()
    def shift(s, i, j):         # times x^i y^j
        R = np.zeros((s.a.shape[0] + i, s.a.shape[1] + j), dtype=object); R[i:, j:] = s.a; return P(R, s.f)
    def atx(s, x):              # polynomial in y (stored in the first index)
        w = [Fr(x)**k for k in range(s.a.shape[0])]; d = lcm(*[q.denominator for q in w])
        return P(np.array([[sum(int(w[k] * d) * int(s.a[k, j]) for k in range(len(w)))] for j in range(s.a.shape[1])], dtype=object), s.f / d)
    def aty(s, y): return s.T().atx(y)
    def int(s, x0=Fr(0), x1=Fr(1)):   # over [x0,x1] x [0,1]
        n, m = s.a.shape; dm = lcm(*range(1, m + 1)); wy = [dm // (j + 1) for j in range(m)]
        t = Fr(0)
        rows = [sum(int(s.a[i, j]) * wy[j] for j in range(m)) for i in range(n)]
        d = lcm(*range(1, n + 1)) ; X0, X1 = Fr(x0), Fr(x1); D = lcm(X0.denominator, X1.denominator)
        A0, A1 = int(X0 * D), int(X1 * D); num = 0
        for i in range(n): num += rows[i] * (d // (i + 1)) * (A1**(i + 1) - A0**(i + 1)) * D**(n - i - 1)
        return Fr(num, d * dm * D**n) * s.f
def leg_poly(C, bits):          # coefficients in shifted Legendre products -> monomials
    C = np.array(C, dtype=object); n, m = C.shape
    def L(n): return np.array([[(-1)**(j + k) * comb(j, k) * comb(j + k, k) if k <= j else 0 for k in range(n)] for j in range(n)], dtype=object)
    return P(L(n).T.dot(C).dot(L(m)), Fr(1, 2**bits))

# ---------- Bernstein enclosures ----------
def bern_mats(n, parts):        # rows: Bernstein coefficients on [i/parts,(i+1)/parts] from monomials; common integer scale
    d = n - 1; L = lcm(*[comb(d, k) for k in range(n)]); out = []
    for i in range(parts):
        M = np.zeros((n, n), dtype=object)
        # x=(i+s)/parts, x^k = parts^-k sum_r C(k,r) i^(k-r) s^r ; s^r -> C(j,r)/C(d,r)
        for k in range(n):
            for j in range(n):
                M[j, k] = sum(comb(k, r) * i**(k - r) * comb(j, r) * (L // comb(d, r)) for r in range(min(j, k) + 1)) * parts**(d - k)
        out.append(M)
    return out, L * parts**d
def bern_range(p, parts):       # lower and upper bounds on each patch
    Mx, sx = bern_mats(p.a.shape[0], parts); My, sy = bern_mats(p.a.shape[1], parts) if p.a.shape[1] > 1 else ([np.array([[1]], dtype=object)], 1)
    f = p.f / (sx * sy); lo = {}; hi = {}
    for j, m in enumerate(My):
        A = p.a.dot(m.T)
        for i, mx in enumerate(Mx):
            B = mx.dot(A); a, b = B.min() * f, B.max() * f
            lo[i, j], hi[i, j] = (a, b)
    return lo, hi
def product_low(p, q, parts, weight=lambda k: Fr(1), sel=lambda k: True):   # lower bound of p*q*weight
    a, b = bern_range(p, parts); c, d = bern_range(q, parts); best = None
    for k in a:
        if not sel(k): continue
        v = min(a[k] * c[k], a[k] * d[k], b[k] * c[k], b[k] * d[k])
        if v < 0: v *= weight(k)
        best = v if best is None else min(best, v)
    return best

# ---------- one-dimensional layer: enclosure of l ----------
def layer_enclosure(cert, spoil=0):
    T = cert['T']; b = CERT['bits']
    z = leg_poly([[v] for v in cert['z']], b); w = leg_poly([[v] for v in cert['w']], b).shift(1, 0) * T
    if spoil: z = z + P(np.array([[1]], dtype=object), Fr(spoil))
    def J(z, w):
        pr = z * z - w * w; dz, dw = z.dx(), w.dx()
        return (dz * dz + dw * dw).int() / (4 * T) + T * (pr * pr).int() / 32 + Fr(T, 2) - (val(z, 1) + val(w, 1)) / 2
    def val(p, x): q = p.atx(x); return q.a[0, 0] * q.f
    u, v = (z + w) * Fr(1, 2), (z - w) * Fr(1, 2)
    e = J(z, w)
    # upper bound on m: make R(T)=0 by subtracting a multiple of t (this keeps the common trace at 0)
    vt = val(v, 1); lin = P(np.array([[0], [1]], dtype=object), vt); v2 = v - lin
    up_m = J(u + v2, u - v2)
    uv = u * v
    c = product_low(u, v, 20, sel=lambda k: k[0] < 4)              # uv >= c on [0,T/5]
    nu = max(Fr(0), -product_low(u, v, 20))                      # uv >= -nu on [0,T]
    assert c > 0 and T == 5
    rp = z.dx().dx() * Fr(-1, T * T) + uv * z; rq = w.dx().dx() * Fr(-1, T * T) - uv * w
    n1 = lambda r: sq(I(T * T * (r * r).int()))                   # L1 norm <= sqrt(T) L2 norm
    dz, dw = z.dx(), w.dx()
    Bp = n1(rp) + abs(I(val(dz, 1) / T - 1)) + abs(I(val(dz, 0) / T))
    Bq = iv.sqrt(I(T)) * (n1(rq) + abs(I(val(dw, 1) / T - 1)))
    s = 1 / c + T; kp = 1 - nu * T * s
    theta = T * T * uv.shift(1, 0).int() + nu * Fr(T * T, 2); kq = 1 - theta
    assert kp > 0 and kq > 0
    loss = up(Bp)**2 * I(s / (4 * kp)) + up(Bq)**2 * I(1 / (4 * kq))
    m = iv.mpf([(I(e) - loss).a, I(up_m).b]); l = -m * 3 / 2
    return l, loss, theta

# ---------- box [0,N]^2 : lower bound of inf F_N ----------
def laurent(k, lead):           # ((s^-2 - s^2)/2)^k * s^lead as {exponent: Fraction}
    return {lead - 2 * k + 4 * j: Fr((-1)**j * comb(k, j), 2**k) for j in range(k + 1)}
def integ(d, a, b):
    t = iv.mpf(0)
    for e, c in d.items():
        assert e != -1
        g = (lambda s: s**(e + 1) if e + 1 >= 0 else 1 / s**(-e - 1))
        t += I(c / (e + 1)) * (g(b) - g(a))
    return t
def box(cert, l, parts=24, spoil=0, verbose=True):
    N = cert['N']; b = CERT['bits']
    z = leg_poly(cert['z'], b).shift(0, 1) * N; w = leg_poly(cert['w'], b).shift(1, 1) * (N * N)
    if spoil: w = w + w * Fr(spoil)
    deg = max(max(z.a.shape), max(w.a.shape)) + 2
    s2 = iv.sqrt(iv.mpf(2)); mu1 = iv.sqrt(s2 - 1); q1 = iv.sqrt(1 + s2); one = iv.mpf(1); rN = iv.sqrt(I(N)); as1 = iv.log(1 + s2)
    top = [rN * integ(laurent(k, -2), mu1, one) for k in range(deg)]              # (1/l) int x^k Z_Y dX
    def right_k(k):                                                                  # (1/l) int y^k Z_X dY
        d = {}
        for e, c in laurent(k, 0).items():
            c = c * (-1)**k; d[e] = d.get(e, 0) + c; d[e - 2] = d.get(e - 2, 0) - c
        return -iv.sqrt(I(Fr(N, 2))) * integ(d, one, q1)
    right = [right_k(k) for k in range(deg)]
    lin = lambda p, mom: sum((I(p.a[k, 0] * p.f) * mom[k] for k in range(p.a.shape[0])), iv.mpf(0))
    X1 = P(np.array([[0], [1]], dtype=object), N)                                     # X=N x
    pr = z * z - w * w
    zx, zy, wx, wy = z.dx(), z.dy(), w.dx(), w.dy()
    grad = sum((g * g).int() for g in (zx, zy, wx, wy)) / 4
    inter = N * N * (pr * pr).int() / 32
    u, v = (z + w) * Fr(1, 2), (z - w) * Fr(1, 2)
    ut, ur = u.aty(1), u.atx(1)
    E = I(grad + inter - N * (X1 * ut).int() - N * (X1 * ur).int()) - l * (lin(ut, top) + lin(ur, right))   # l is factored out, so its width is not amplified
    const = 4 * l / 15 * I(N)**2 * rN - l * l * N / 2 + l * l / 2 * N * as1 + I(Fr(N**4, 3)) + N * N * l * (top[1] + right[1])
    val = E + const
    # residuals
    uvz = pr * Fr(1, 4)
    lap = lambda p: (p.dx().dx() + p.dy().dy()) * Fr(1, N * N)
    rp = uvz * z - lap(z); rq = (uvz * w + lap(w)) * Fr(-1)
    two_pi = 2 / iv.pi; cP = up(two_pi * N)
    r2 = rq * rq; xs = Fr(5, 16)
    n_rp = sq(I(N * N * (rp * rp).int()))
    n_rq = sq(I(4 * N**4 * r2.shift(2, 0).int(Fr(0), xs)) + cP**2 * I(N * N * r2.int(xs, Fr(1))))
    tp = zy.aty(1) * Fr(1, N) - X1; tq = wy.aty(1) * Fr(1, N) - X1
    zz = l * l / 4 * (as1 + iv.log(iv.mpf(2)) / 2); zzX = l * l * N / 4 * (s2 - iv.pi / 4)
    n_tp = sq(I(N * (tp * tp).int()) - 2 * l * lin(tp, top) + zz)
    n_tq = sq(iv.pi / 2 * (I(N * N * (tq * tq).shift(1, 0).int()) - 2 * N * l * lin(tq.shift(1, 0), top) + zzX))
    gp = zx.atx(1) * Fr(1, N) - X1; gq = wx.atx(1) * Fr(1, N) - X1; zr = l * l / 4 * (as1 - iv.pi / 4)
    n_gp = sq(I(N * (gp * gp).int()) - 2 * l * lin(gp, right) + zr); n_gq = sq(I(N * (gq * gq).int()) - 2 * l * lin(gq, right) + zr)
    lp = zx.atx(0) * Fr(1, N); n_lp = sq(I(N * (lp * lp).int()))
    cV = sq(cP**2 / N + cP)
    Bp = cP * n_rp + rN * n_tp + cV * (n_gp + n_lp); Bq = n_rq + n_tq + cV * n_gq
    # sign and size of uv = (y N)^2 * (u/(yN)) (v/(yN))
    uy, vy = P(u.a[:, 1:], u.f), P(v.a[:, 1:], v.f)
    nu = max(Fr(0), -product_low(uy, vy, parts, weight=lambda k: Fr(k[1] + 1, parts)**2))
    sl = uvz.shift(1, 0) * (N * N); ny = sl.a.shape[1]; dn = lcm(*range(1, sl.a.shape[0] + 1))
    prof = P(np.array([[sum(int(sl.a[i, j]) * (dn // (i + 1)) for i in range(sl.a.shape[0]))] for j in range(ny)], dtype=object), sl.f / dn)
    theta = max(bern_range(prof, 40)[1].values()) + nu * Fr(N * N, 2)
    kp = 1 - cP**2 * I(nu); kq = 1 - I(theta)
    if not (kp.a > 0 and kq.a > 0): return None
    loss = up(Bp)**2 / (4 * kp) + up(Bq)**2 / (4 * kq)
    low = iv.mpf((val - loss).a)
    if verbose:
        print('   box N=%d: trial value %s' % (N, show(val)))
        print('   residual bounds B_p <= %s, B_q <= %s, theta <= %s, nu <= %s, loss <= %s' % tuple(hi(q) for q in (Bp, Bq, I(theta), I(nu), loss)))
        print('   lower bound of the infimum: %s   (%.0f s)' % (lo(low, 8), time.time() - t0), flush=True)
    return val, low, (up(Bp), up(Bq), I(theta), I(nu), loss)
def tail(l, Y0):                # upper bound of -int_{Y0}^inf s(Y) dY
    Y = I(Y0); x0 = l / 2 / (Y * iv.sqrt(Y))
    return up(l**3 / (8 * iv.sqrt(Y)) + l**4 / (384 * Y**2) / ((1 - x0) * iv.sqrt(1 - x0)))

# ---------- claim 1: exact algebra ----------
def algebra():
    import sympy as sp
    u, v, p, q, K = sp.symbols('u v p q K'); f, g = p + q, p - q; U, V = u + f, v + g
    r0, r1 = u**2 + v**2, U**2 + V**2
    W = lambda a, b: -(a**2 + b**2) / 2 + (a**4 + b**4) / 4 + K * a**2 * b**2 / 2
    rhs = (r0 - 1) * (p**2 + q**2) + (K - 1) * u * v * (p**2 - q**2) + (r1 - r0)**2 / 4 + (K - 1) * (U * V - u * v)**2 / 2
    lhs = W(U, V) - W(u, v) - sp.diff(W(u, v), u) * f - sp.diff(W(u, v), v) * g
    a = sp.expand(lhs - rhs) == 0
    loc = U**2 * V**2 / 2 - u**2 * v**2 / 2 - u * v**2 * f - u**2 * v * g
    b = sp.expand(loc - (v * f + u * g + f * g)**2 / 2 - u * v * (p**2 - q**2)) == 0
    S, h = sp.symbols('S h')           # expansion about S used for the numerator
    k = (S + h)**4 / 4 - (S + h)**2 / 2 - S**4 / 4 + S**2 / 2 - (S**3 - S) * h
    c = sp.expand(k - (3 * S**2 - 1) * h**2 / 2 - S * h**3 - h**4 / 4) == 0
    d, cc = sp.symbols('d c', positive=True); R = sp.Rational
    r, al = d**R(2, 3) * cc**R(-1, 3), d**R(4, 3) * cc**R(1, 3)
    e = [sp.simplify(x) == 0 for x in (cc * r**2 - al, d * sp.sqrt(cc * r) - al, al**2 * r**2 / d**4 - 1, al**2 - d**R(8, 3) * cc**R(2, 3))]
    bad = sp.expand(loc - (v * f + u * g + f * g)**2 / 2 + u * v * (p**2 - q**2)) == 0     # wrong sign: must not vanish
    return a and b and c and all(e), bad

# ---------- TESTS in floating point ----------
def test_closed_forms(N=6):
    mp = mpmath.mp; mp.dps = 50; l = mp.mpf(1); q = lambda f: mp.quad(f, mp.linspace(0, N, 13)); ok = True
    R = lambda x, y: mp.sqrt(x * x + y * y)
    ZY = lambda x: N / (2 * R(x, N) * mp.sqrt(R(x, N) - x)); ZX = lambda y: -mp.sqrt(R(N, y) - N) / (2 * R(N, y))
    s2 = iv.sqrt(iv.mpf(2)); mu1 = iv.sqrt(s2 - 1); q1 = iv.sqrt(1 + s2); one = iv.mpf(1); as1 = iv.log(1 + s2); pairs = []
    for k in (0, 1, 2, 7, 23):
        pairs.append((iv.sqrt(I(N)) * integ(laurent(k, -2), mu1, one), q(lambda x: (x / N)**k * ZY(x))))
        d = {}
        for e, c in laurent(k, 0).items(): c = c * (-1)**k; d[e] = d.get(e, 0) + c; d[e - 2] = d.get(e - 2, 0) - c
        pairs.append((-iv.sqrt(I(Fr(N, 2))) * integ(d, one, q1), q(lambda y: (y / N)**k * ZX(y))))
    pairs += [((as1 + iv.log(iv.mpf(2)) / 2) / 4, q(lambda x: ZY(x)**2)), (N * (s2 - iv.pi / 4) / 4, q(lambda x: x * ZY(x)**2)),
              ((as1 - iv.pi / 4) / 4, q(lambda y: ZX(y)**2)), (2 * N * as1, q(lambda x: mp.asinh(N / x) if x else mp.mpf(0)) )]
    for a, b in pairs[:-1]: ok &= abs(mp.mpf(frac(a.a).numerator) / frac(a.a).denominator - b) < mp.mpf(10)**-25
    a, b = pairs[-1]; ok &= abs(mp.mpf(frac(a.a).numerator) / frac(a.a).denominator - b) < mp.mpf(10)**-8
    mp.dps = 15
    return bool(ok)
def slice_min(eps, l, T=9., n=1800):          # finite differences for the slice problem of proof.md, section 9
    from scipy.linalg import solve_banded
    t = np.linspace(0, T, n + 1); h = t[1]; z = np.sqrt(np.sqrt(1 + (eps * t)**2) - eps * t); s = 1 + np.diff(l * z) / h
    P = np.sqrt(.6 + (t + .35)**2); R = .9 * np.exp(-.8 * t - .4 * t * t); R[0] = P[0]; w = np.full(n + 1, h); w[0] = w[-1] = h / 2
    be = 1 - l * eps / 2
    def en(P, R): return 2 * l / 3 - l * l * eps / 2 - be * P[0] + ((np.diff(P) / h - s)**2 + (np.diff(R) / h)**2).sum() * h / 2 + (w * P * P * R * R).sum() / 2
    for it in range(60):                       # Newton, unknown order P0=R0, P1,R1,P2,R2,...
        gP = np.zeros(n + 1); f = np.diff(P) / h - s; gP[:-1] -= f; gP[1:] += f; gP += w * P * R * R; gP[0] -= be
        gR = np.zeros(n + 1); f = np.diff(R) / h; gR[:-1] -= f; gR[1:] += f; gR += w * R * P * P
        N = 2 * n + 1; ab = np.zeros((5, N)); g = np.zeros(N); g[0] = gP[0] + gR[0]; g[1::2] = gP[1:]; g[2::2] = gR[1:]
        ab[2, 0] = 2 / h + w[0] * (R[0]**2 + P[0]**2 + 4 * P[0] * R[0])
        ab[2, 1::2] = 2 / h + w[1:] * R[1:]**2; ab[2, 2::2] = 2 / h + w[1:] * P[1:]**2; ab[2, -1] -= 1 / h; ab[2, -2] -= 1 / h
        x = 2 * w[1:] * P[1:] * R[1:]; ab[1, 2::2] = x; ab[3, 1::2] = x
        ab[0, 2:] = -1 / h; ab[4, :-2] = -1 / h; ab[1, 1] = -1 / h; ab[3, 0] = -1 / h
        d = -solve_banded((2, 2), ab, g); st = 1.; e0 = en(P, R)
        while True:
            P2, R2 = P.copy(), R.copy(); P2[0] += st * d[0]; R2[0] += st * d[0]; P2[1:] += st * d[1::2]; R2[1:] += st * d[2::2]
            if en(P2, R2) <= e0 + 1e-14 or st < 1e-6: break
            st /= 2
        P, R = P2, R2
        if abs(d).max() < 1e-11: break
    return en(P, R)

# floating-point energies E_K in a box (critical pair with u>v on the upper half, see proof.md section 12), copy of src/box_energy.py
import scipy.sparse as sp, scipy.sparse.linalg as sla
def gll(p):
    c=np.zeros(p+1);c[p]=1; x=np.r_[-1,np.sort(Leg.legroots(Leg.legder(c)).real),1]; return x
def lag(xn,x):
    n=len(xn); V=Leg.legvander(xn,n-1); Vi=np.linalg.inv(V); A=Leg.legvander(x,n-1)@Vi
    D=np.zeros((len(x),n))
    for j in range(n):
        c=np.zeros(n);c[j]=1; D[:,j]=Leg.legval(x,Leg.legder(c)) if j else 0
    return A,D@Vi
def oned(br,p,q):
    xn=gll(p); g,w=Leg.leggauss(q); A,D=lag(xn,g); ne=len(br)-1; n=ne*p+1
    R=[];C=[];VA=[];VD=[];X=np.zeros(n);G=[];W=[]
    for e in range(ne):
        h=br[e+1]-br[e]; X[e*p:e*p+p+1]=br[e]+(xn+1)*h/2; G.append(br[e]+(g+1)*h/2); W.append(w*h/2)
        for i in range(q):
            for j in range(p+1): R.append(e*q+i);C.append(e*p+j);VA.append(A[i,j]);VD.append(D[i,j]*2/h)
    sh=(ne*q,n)
    d0=lag(xn,np.array([-1.]))[1][0]*2/(br[1]-br[0])
    return X,np.concatenate(G),np.concatenate(W),sp.csr_matrix((VA,(R,C)),sh),sp.csr_matrix((VD,(R,C)),sh),d0
def box_energies(L,H,p,dl,s0=None,q=1.8,l=0.6484406277000335):   # s0: smallest cell, graded to the corner because Z has a square root there
    dm=min(dl)
    s0=s0 or dm*0.1
    bx=np.r_[0,np.geomspace(s0,L,int(np.log(L/s0)/np.log(q))+2)]
    by=np.r_[0,np.geomspace(s0,H/2,int(np.log(H/2/s0)/np.log(q))+2)]
    X,gx,wx,Ax,Dx,d0=oned(bx,p,p+4); Y,gy,wy,Ay,Dy,_=oned(by,p,p+4)
    nx,ny=len(X),len(Y)
    V=sp.kron(Ax,Ay).tocsr(); W=np.kron(wx,wy); Wd=sp.diags(W)
    M=lambda A,B,w:(A.T@sp.diags(w)@B)
    K=(sp.kron(M(Dx,Dx,wx),M(Ay,Ay,wy))+sp.kron(M(Ax,Ax,wx),M(Dy,Dy,wy))).tocsr()
    I=np.arange(nx*ny).reshape(nx,ny)
    inn=I[1:-1,1:].ravel(); left=I[0,1:]; al=np.r_[left,inn]
    pot=lambda c:(V.T@sp.diags(W*c)@V)
    # S
    s=np.zeros(nx*ny); s[inn]=(0.9*np.outer(np.sin(np.pi*X/L),np.sin(np.pi*Y/H)))[1:-1,1:].ravel()
    for it in range(40):
        q=V@s; g=(K@s+V.T@(W*(q**3-q)))[inn]; J=(K+pot(3*q*q-1))[inn][:,inn]
        d=sla.spsolve(J.tocsc(),-g); s[inn]+=d
        if abs(d).max()<1e-13: break
    q=V@s; Einf=.5*s@(K@s)+W@(q**4/4-q**2/2)
    # weak a(y): int a phi(0,.) = -(K s+ (s^3-s))_left ; and pointwise derivative
    a=d0@s.reshape(nx,ny)[:len(d0)]
    ag=Ay@a; Aq=2*l/3*(wy@np.abs(ag)**1.5)
    dy0=lag(gll(p),np.array([-1.]))[1][0]*2/(by[1]-by[0]); c=dy0@a[:len(dy0)]
    # Z
    KZ=(K+pot(3*q*q-1)).tocsr(); Z=np.zeros(nx*ny); Z[left]=l*np.sqrt(np.abs(a[1:]))
    Z[inn]=sla.spsolve(KZ[inn][:,inn].tocsc(),-(KZ[inn][:,left]@Z[left])); B=.5*Z@(KZ@Z)
    XX=np.repeat(X,ny); aa=np.tile(np.sqrt(np.abs(a)),nx)
    na=len(al); ni=len(inn); out=[]
    # unknown: u on al, v on inn ; v(left)=u(left)
    P=sp.lil_matrix((nx*ny,na+ni)); Pu=sp.csr_matrix((np.ones(na),(al,np.arange(na))),(nx*ny,na+ni))
    Pv=sp.csr_matrix((np.ones(na),(np.r_[left,inn],np.r_[np.arange(len(left)),na+np.arange(ni)])),(nx*ny,na+ni))
    prev=None
    for dlt in dl:
        Kc=dlt**-4.
        if True:
            t=XX*aa/dlt; g=np.exp(-.9*t-.35*t*t)*.4
            r=dlt**(2/3)*c**(-1/3); yy=np.tile(Y,nx); ch=1-np.exp(-(yy/r)**1.0)
            u=s+dlt*Z*ch+dlt*aa*ch*g; v=dlt*aa*ch*(l+.4)*np.exp(-.7*t-.4*t*t)
            x=np.r_[u[al],v[inn]]; x[:len(left)]=.5*(u[left]+v[left])
        def en(x):
            u=V@(Pu@x);v=V@(Pv@x); return .5*(Pu@x)@(K@(Pu@x))+.5*(Pv@x)@(K@(Pv@x))+W@(-(u*u+v*v)/2+(u**4+v**4)/4+Kc/2*u*u*v*v)
        e0=en(x)
        for it in range(80):
            uu=Pu@x; vv=Pv@x; u=V@uu; v=V@vv
            G=Pu.T@(K@uu+V.T@(W*(-u+u**3+Kc*u*v*v)))+Pv.T@(K@vv+V.T@(W*(-v+v**3+Kc*v*u*u)))
            off=pot(2*Kc*u*v)
            Hh=Pu.T@(K+pot(-1+3*u*u+Kc*v*v))@Pu+Pv.T@(K+pot(-1+3*v*v+Kc*u*u))@Pv+Pu.T@off@Pv+Pv.T@off@Pu
            d=sla.spsolve(Hh.tocsc(),-G); st=1.
            if G@d>0: d=-G/abs(Hh.diagonal())
            while st>1e-5 and en(x+st*d)>e0+1e-14: st/=2
            x=x+st*d; e1=en(x); dec=abs(G@d); e0=e1
            if dec<1e-17: break
        # half box counts one end; N/(delta^(8/3) c^(2/3))
        N=e1-Einf+dlt*Aq-dlt**2*B; w=Pu@x-Pv@x
        out.append(N/(dlt**(8/3)*c**(2/3)))
    return out

# floating-point infimum of F_N for larger N, copy of src/tip_energy.py
def tip(N,p,l=0.6484406277000335):
    w0=N**-.5
    bx=np.r_[0,np.geomspace(.7*w0,N,int(np.log(N/w0/.7)/np.log(1.8))+2)]
    dn=N-np.geomspace(.35*w0,N-1.2,int(np.log((N-1.2)/w0/.35)/np.log(1.8))+2)   # graded to the top corner
    by=np.unique(np.r_[0,.6,dn,N])
    X,gx,wx,Ax,Dx,_=oned(bx,p,p+4); Y,gy,wy,Ay,Dy,_=oned(by,p,p+4); nx,ny=len(X),len(Y)
    M=lambda A,B,w:(A.T@sp.diags(w)@B)
    K=(sp.kron(M(Dx,Dx,wx),M(Ay,Ay,wy))+sp.kron(M(Ax,Ax,wx),M(Dy,Dy,wy))).tocsr(); V=sp.kron(Ax,Ay).tocsr(); W=np.kron(wx,wy)
    R=lambda x,y:np.hypot(x,y); f1=gx+l*np.sqrt(R(gx,N)+gx)/(2*R(gx,N)); f2=gy-l*np.sqrt(R(N,gy)-N)/(2*R(N,gy))
    ex=np.zeros(nx);ex[-1]=1; ey=np.zeros(ny);ey[-1]=1; b=np.kron(Ax.T@(wx*f1),ey)+np.kron(ex,Ay.T@(wy*f2))
    I=np.arange(nx*ny).reshape(nx,ny); left=I[0,1:]; inn=I[1:,1:].ravel(); al=np.r_[left,inn]; na,ni=len(al),len(inn)
    Pu=sp.csr_matrix((np.ones(na),(al,np.arange(na))),(nx*ny,na+ni))
    Pv=sp.csr_matrix((np.ones(na),(np.r_[left,inn],np.r_[np.arange(len(left)),na+np.arange(ni)])),(nx*ny,na+ni))
    XX=np.repeat(X,ny);YY=np.tile(Y,nx);s=np.sqrt(YY);t=XX*s
    u=s*np.sqrt(.6+(t+.35)**2)*(1-np.exp(-YY)); v=s*.85*np.exp(-.7*t-.4*t*t)*(1-np.exp(-YY)); x=np.r_[u[al],v[inn]]; x[:len(left)]=.5*(u[left]+v[left])
    def en(x):
        a=Pu@x;c=Pv@x; return .5*a@(K@a)+.5*c@(K@c)+.5*W@((V@a)**2*(V@c)**2)-b@a
    e0=en(x); pot=lambda c:V.T@sp.diags(W*c)@V
    for it in range(80):
        a=Pu@x;c=Pv@x;u=V@a;v=V@c
        G=Pu.T@(K@a+V.T@(W*u*v*v)-b)+Pv.T@(K@c+V.T@(W*v*u*u)); O=pot(2*u*v)
        H=Pu.T@(K+pot(v*v))@Pu+Pv.T@(K+pot(u*u))@Pv+Pu.T@O@Pv+Pv.T@O@Pu
        d=sla.spsolve(H.tocsc(),-G); st=1.
        if G@d>0: d=-G/abs(H.diagonal())
        while st>1e-6 and en(x+st*d)>e0+1e-11: st/=2
        x=x+st*d; e0=en(x)
        if abs(G@d)<1e-16*N**4: break
    # constant C_N, boundary integrals in regularised variables by Gauss on the same grid
    C=4*l/15*N**2.5-l*l*N/2+l*l*N/2*np.arcsinh(1)+N**4/3+N*(wx@(gx*(f1-gx)))+N*(wy@(gy*(f2-gy)))
    return e0+C

def main():
    res = {}; ctrl = []
    def claim(n, ok, text): res[n] = bool(ok); print('CLAIM %d: %s  %s' % (n, 'PASS' if ok else 'FAIL', text), flush=True)
    good, bad = algebra()
    ctrl.append(('identity with the wrong sign of u v (p^2-q^2) is rejected', not bad))
    # claim 2
    l, loss, th = layer_enclosure(CERT['layer'])
    a2 = ge(l, '0.64844062769985') and le(l, '0.64844062770006')
    print('   layer: l in %s, slice Hardy constant of the trial layer <= %s' % (show(l, 16), hi(I(th))))
    l2, _, _ = layer_enclosure(CERT['layer'], spoil=Fr(1, 100))
    ctrl.append(('spoiled layer does not give the enclosure of claim 2', not (ge(l2, '0.64844062769985') and le(l2, '0.64844062770006'))))
    # claim 3
    t6 = tail(l, 6); a3 = le(t6, '0.013928') and le(tail(l, 4), '0.017072')
    ctrl.append(('tail bound at height 4 exceeds the bound claimed at height 6', ge(tail(l, 4), '0.0139281')))
    lf = 0.6484406277000335; okt = True
    for e in (0.01, 0.0680413817, 0.125, 0.3, 1.0):
        m1, m2 = slice_min(e, lf, n=1500), slice_min(e, lf, n=3000); val = (4 * m2 - m1) / 3
        bd = 2 * lf / 3 - lf**2 * e / 2 - 2 * lf / 3 * (1 - lf * e / 2)**1.5; okt &= val >= bd - 1e-9
        print('   TEST slice eps=%.4f: minimum (finite differences) %.9f >= bound %.9f' % (e, val, bd))
    # claim 4
    cf = test_closed_forms()
    b4, b6 = CERT['boxes']; (v4, low4, c4), (v6, low6, c6) = box(b4, l), box(b6, l)
    a4 = ge(low6, '0.0489') and le(v6, '0.04943') and ge(low4, '0.0478') and le(v4, '0.04845')
    # the printed table of proof.md section 11, digit by digit
    a4 = a4 and ge(v4, '0.048448305') and le(v4, '0.048448306') and ge(v6, '0.049429428') and le(v6, '0.049429429')
    a4 = a4 and all(le(x, b) for x, b in zip(c4, ('0.027782', '0.031636', '0.429224', '0.000434', '0.000632')))
    a4 = a4 and all(le(x, b) for x, b in zip(c6, ('0.028658', '0.025815', '0.426348', '0.000439', '0.000498')))
    s6 = box(b6, l, spoil=Fr(1, 10), verbose=False)
    ctrl.append(('box pair with a 10 percent error in u-v does not certify 0.0489', s6 is None or not (ge(s6[1], '0.0489'))))
    # claim 5
    xi = iv.mpf((low6 - t6).a); xi4 = iv.mpf((low4 - tail(l, 4)).a); a5 = ge(xi, '0.0350') and ge(xi4, '0.0307') and ge(xi, '0.035005') and ge(xi4, '0.030745')
    # claim 1: two independent floating-point routes to Xi
    Ns = np.array([4., 6., 8., 12., 16.]); fN = np.array([tip(N, 7) for N in Ns])
    okt1 = all(abs(fN[k] - float(frac(x.a))) < 3e-6 for k, x in ((0, v4), (1, v6)))
    A = np.array([[1, N**-.5, N**-2] for N in Ns]); co = np.linalg.lstsq(A, fN, rcond=None)[0]; xt = co[0]
    print('   TEST tip problem: inf F_N at N=4,6,8,12,16: %s, fit in N^(-1/2), N^(-2): limit %.4f, largest residual %.0e   (%.0f s)' % (' '.join('%.6f' % x for x in fN), xt, abs(A @ co - fN).max(), time.time() - t0), flush=True)
    dl = [.05, .035, .025, .0175, .0125, .00875, .00625]; z = np.array(dl)**(1 / 3); A = np.array([[1, y, y**3, y**4] for y in z]); ex = []; rs = []
    for L, H in ((6., 6.), (5., 9.)):
        o = np.array(box_energies(L, H, 6, dl, 3e-4, 2.0)); co = np.linalg.lstsq(A, o, rcond=None)[0]; ex.append(co[0]); rs.append(abs(A @ co - o).max())
        print('   TEST box %gx%g: quotient %.5f at K=%.3g, %.5f at K=%.3g, fit in delta^(1/3): limit %.4f, largest residual %.0e with 7 points and 4 coefficients   (%.0f s)' % (L, H, o[0], dl[0]**-4, o[-1], dl[-1]**-4, ex[-1], rs[-1], time.time() - t0), flush=True)
    okb = okt1 and all(abs(x - xt) < 6e-4 for x in ex) and max(rs) < 1e-4
    print()
    claim(1, good and okb, 'Tested here for the limit theorem: its algebraic identities and scalings hold exactly, and in floating point the box quotients extrapolate to %.4f and %.4f, '
          'close to the value %.4f from the quarter-plane problem alone. The limit and its independence of the box are proved in proof.md, sections 1 to 8, not by this program.' % (ex[0], ex[1], xt))
    claim(2, a2, '0.64844062769985 <= l <= 0.64844062770006 (exact trial pair, residual bound of proof.md section 10).')
    claim(3, a3 and okt, 'The bound for the slices above height 6, integrated in interval arithmetic, is at least -0.013928. The slice inequality itself is proved in proof.md section 9 and only tested here in floating point.')
    claim(4, a4 and cf, 'inf F_6 lies in [0.0489, 0.04943] and inf F_4 in [0.0478, 0.04845] (exact polynomials, interval boundary integrals, residual bound of proof.md section 11).')
    claim(5, a5, 'Xi >= %s, so Xi >= 0.0350 > 0. Interval evaluation from claims 2 to 4. The inequality Xi >= inf F_N - tail(N) is proved in proof.md section 9. The smaller box alone gives Xi >= %s.' % (lo(xi), lo(xi4)))
    print()
    for t, ok in ctrl: print('NEGATIVE CONTROL: %s: %s' % (t, 'ok' if ok else 'NOT DETECTED'))
    allok = all(res.values()) and all(ok for _, ok in ctrl)
    print('ALL CLAIMS PASS' if allok else 'SOME CHECK FAILED', '(%.0f s)' % (time.time() - t0)); return 0 if allok else 1
if __name__ == '__main__': sys.exit(main())
