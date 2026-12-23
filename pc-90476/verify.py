"""Verifier for the Ramsey timing theorem (all n, k and all pulse widths 0 < d <= 1).
Run: python3 -I verify.py      (numpy and mpmath, one core, well under a minute)

CLAIMS 3-5 are the scalar inequalities used in proof.md. They are checked in outward rounded interval
arithmetic (own sin, cos, exp enclosures, no library accuracy assumed) over the WHOLE parameter range (rate lambda in (0,inf), theta, signed length s).
CLAIMS 1-2 are the theorems. Their proof is in proof.md and rests on claims 3-5. The lines printed for them
require claims 3-5 and add independent floating point tests of the statement and of each step of the argument.
"""
import sys
import numpy as np
import mpmath as mp

UP = lambda x: np.nextafter(x, np.inf)
DN = lambda x: np.nextafter(x, -np.inf)


class I:
    """Interval arrays with outward rounding."""
    __array_priority__ = 100
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, float); s.hi = s.lo if hi is None else np.asarray(hi, float)
    def __add__(s, o): o = iv(o); return I(DN(s.lo + o.lo), UP(s.hi + o.hi))
    __radd__ = __add__
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o): return s + (-iv(o))
    def __rsub__(s, o): return iv(o) + (-s)
    def __mul__(s, o):
        o = iv(o); p = [s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi]
        return I(DN(np.minimum(np.minimum(p[0], p[1]), np.minimum(p[2], p[3]))),
                 UP(np.maximum(np.maximum(p[0], p[1]), np.maximum(p[2], p[3]))))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = iv(o); assert np.all(o.lo > 0), "division needs a positive interval"
        return s * I(DN(1 / o.hi), UP(1 / o.lo))
    def __rtruediv__(s, o): return iv(o) / s
    def __getitem__(s, k): return I(s.lo[k], s.hi[k])


def iv(x): return x if isinstance(x, I) else I(x)


# sin, cos and exp are computed here from their Taylor polynomials with interval operations only. The enclosures
# rest on correctly rounded IEEE + - * / and on the remainder bounds below, not on the accuracy of a library function.
FACT = [1]
for _k in range(1, 40): FACT.append(FACT[-1] * _k)
def recip(n): q = 1.0 / FACT[n]; return I(DN(q), UP(q))      # Python int to float division is correctly rounded


def trig_point(x, odd):
    """enclosure of sin (odd=1) or cos (odd=0) at the doubles x, |x| <= 3.5, by the polynomial of degree <= 33."""
    assert np.all(np.abs(x) <= 3.5) and 3.5 ** 35 / FACT[35] < 5e-20 and 3.5 ** 34 / FACT[34] < 1e-18
    X = I(x); y = X * X; n = 32 + odd; acc = recip(n) * (1 if (n // 2) % 2 == 0 else -1)
    while n >= 2:
        n -= 2; acc = acc * y + recip(n) * (1 if (n // 2) % 2 == 0 else -1)
    if odd: acc = acc * X
    rem = 1e-19 if odd else 3e-18                             # above the first omitted terms 3.5^35/35! and 3.5^34/34!
    return I(DN(acc.lo - rem), UP(acc.hi + rem))


def trig(odd, x):
    x = iv(x); m = (x.lo + x.hi) / 2; r = UP(np.maximum(UP(x.hi - m), UP(m - x.lo))); v = trig_point(m, odd)
    return I(DN(v.lo - r), UP(v.hi + r))                      # sin and cos are 1-Lipschitz
def isin(x): return trig(1, x)
def icos(x): return trig(0, x)


LN2 = I(DN(0.6931471805599453), UP(0.6931471805599453))       # ln 2 = 0.69314718055994530941...
def exp_point(x):
    """enclosure of exp at the doubles x <= 1. For x < -700 it returns [0, 1e-300]."""
    assert np.all(x <= 1)
    z = np.maximum(x, -700.0); k = np.rint(z / 0.6931471805599453); q = I(z) - I(k) * LN2
    assert np.all(q.lo > -.35) and np.all(q.hi < .35)
    acc = recip(16)
    for n in range(15, -1, -1): acc = acc * q + recip(n)
    rem = 1e-22                                               # above 2*0.35^17/17!, see check below
    assert 2 * .35 ** 17 / FACT[17] < rem
    e = k.astype(int); lo = np.ldexp(DN(acc.lo - rem), e); hi = np.ldexp(UP(acc.hi + rem), e)
    far = x < -700
    return I(np.where(far, 0.0, lo), np.where(far, 1e-300, hi))


def iexp(x):
    x = iv(x); return I(exp_point(x.lo).lo, exp_point(x.hi).hi)


PI = I(DN(np.pi), UP(np.pi)); a = PI / 2          # np.pi is within one ulp of pi
half = I(0.5)


# ---- integrals over [p,q] of 1, sin(at), cos(at) against h(t) = sin at + cos at - 1 ----
def h_int(p, q):
    def F(t):
        S, C = isin(a * t), icos(a * t); s2, c2 = isin(2 * a * t), icos(2 * a * t)
        # antiderivatives of h, h sin, h cos
        return ((S - C) / a - t,
                t / 2 - s2 / (4 * a) - c2 / (4 * a) + C / a,
                -c2 / (4 * a) + t / 2 + s2 / (4 * a) - S / a)
    A, B = F(iv(p)), F(iv(q)); return [B[i] - A[i] for i in range(3)]


# ---- the same against phi_lam(t) = (cosh(lam/2)-cosh(lam(t-1/2)))/(lam sinh(lam/2)) = (coth - E)/lam ----
class Phi:
    def __init__(s, lam):
        s.l = iv(lam); e = iexp(-s.l); s.den = 1 - e; s.c = (1 + e) / s.den; s.nu = s.l * s.l + a * a
    def EO(s, t):
        x, y = iexp(-(s.l * t)), iexp(-(s.l * (1 - iv(t)))); return (x + y) / s.den, (y - x) / s.den
    def val(s, t): return (s.c - s.EO(t)[0]) / s.l
    def ints(s, p, q):
        def F(t):
            t = iv(t); E, O = s.EO(t); S, C = isin(a * t), icos(a * t)
            return ((s.c * t - O / s.l) / s.l,
                    (-(s.c * C) / a - (S * s.l * O - a * C * E) / s.nu) / s.l,
                    ((s.c * S) / a - (C * s.l * O + a * S * E) / s.nu) / s.l)
        A, B = F(p), F(q); return [B[i] - A[i] for i in range(3)]


H12 = isin(a / 2) + icos(a / 2) - 1               # h(1/2)
class HFun:                                         # same interface for h itself
    def val(s, t): t = iv(t); return isin(a * t) + icos(a * t) - 1
    def ints(s, p, q): return h_int(p, q)


def basics(f):
    """gamma[f], int h f, int f over [0,1] (f symmetric), f(1/2)."""
    one, S, C = f.ints(I(0.0), half)
    return 2 * a * (S + C), 2 * (S + C - one), 2 * one, f.val(half)


def D(f, s, t0):
    """D_s[f] = 4 int_{t0}^1 (1-sin at) W - 4 int_{t0}^s sin(a(s-t)) W,  W = f on [0,1/2], f(1/2) beyond.
    s, t0: 1-d arrays (exact doubles) with s/2 <= t0 <= s."""
    s = np.asarray(s, float); t0 = np.asarray(t0, float); M = f.val(half)
    lo = np.minimum(t0, .5); hi1 = np.full_like(s, .5); hi2 = np.minimum(np.maximum(s, lo), .5)
    ss, cs = isin(a * s), icos(a * s)
    A = f.ints(I(lo), I(hi1)); B = f.ints(I(lo), I(hi2))
    r1 = A[0] - A[1]                                   # int_{lo}^{1/2} (1 - sin)
    r2 = ss * B[2] - cs * B[1]                         # int_{lo}^{hi2} sin(a(s-t))
    u = np.maximum(t0, .5); w = np.maximum(s, u)       # region beyond 1/2
    p1 = (1 - I(u)) - icos(a * u) / a
    p2 = (1 - icos(a * (I(w) - u))) / a               # int_u^w sin(a(s-t)) dt with w=s, or 0 when s<=1/2
    return 4 * (r1 + M * p1 - r2 - M * p2)


def cut_points(s):
    """t0(s): s/2 while 2 sin(as/2) <= 1 (s <= 2/3), else the zero of 1-sin(at)-sin(a(s-t)) in (s/2,s).
    Returned with an error allowance for D (the kernel is below 1e-7 in size on the 1e-8 neighbourhood)."""
    t = s / 2; k = s > 2 / 3; an = np.pi / 2
    t = np.where(k, s / 2 + np.arccos(np.minimum(1, 1 / (2 * np.sin(an * np.maximum(s, 2 / 3) / 2)))) / an, t)
    ker = lambda x: 1 - isin(a * x) - isin(a * (I(s) - x))
    e = 1e-8
    assert np.all(ker(t + e).lo[k] > 0) and np.all(ker(np.maximum(t - e, s / 2)).hi[k] < 0)
    assert np.all(ker(t).hi[k] < 1e-7)
    return t


NC = 2500
def lam_grid():
    """increasing rates with phi(1/2)=tanh(lam/4)/lam roughly equally spaced from 1/4 down to 0,
    together with an equally spaced grid on (0,1]."""
    y = .25 * (1 - np.arange(1, NC) / NC); lo, hi = np.zeros_like(y) + 1e-9, np.zeros_like(y) + 1e6
    for _ in range(100):
        m = (lo + hi) / 2; g = np.tanh(m / 4) / m > y; lo, hi = np.where(g, m, lo), np.where(g, hi, m)
    lo = np.unique(np.concatenate([lo, np.arange(1, 251) / 250])); return lo[lo >= .004]


def cells():
    """Per cell [l0,l1] of rates: enclosing functionals at both ends, with the special cells at 0 and infinity."""
    g = lam_grid(); P = Phi(g[:, None]); return g, P


def pad(x, first, last):
    """values at cell ends: prepend the lambda->0 upper bound, append the lambda->inf value 0."""
    return I(np.concatenate([first.lo, x.lo, last]), np.concatenate([first.hi, x.hi, last]))


def endvals(x, fac):
    """x has shape (number of nodes, m) (functional of phi with nonnegative kernel). Return (at l0, at l1) for all cells.
    At l=0 use phi_0 <= fac*phi_{g[0]}. At infinity phi=0."""
    z = np.zeros((1,) + x.lo.shape[1:])
    first = x[:1] * fac
    full = I(np.concatenate([first.lo, x.lo, z]), np.concatenate([first.hi, x.hi, z]))
    return full[:-1], full[1:]


def theta_low(g):
    """lower bound of theta_inf(lam) = (a lam + a^2)/(lam + lam coth(lam/2)) on every cell."""
    lc = Phi(g).c * g                                     # lam coth(lam/2) at the nodes, increasing from 2
    l0 = np.concatenate([[0.], g[:-1]])
    t = (a * l0 + a * a) / (I(g) + lc)
    last = a / (1 + Phi(g[-1:]).c)
    return np.concatenate([t.lo, last.lo])


def off_margin(sg, sabotage=0.0, block=80):
    """min over cells, theta in {a, theta_low} and s-intervals of the lower bound of
    (1-s) t(theta)/nu + gamma(1-s) - int h v + C int v - D_s[v], v = h - theta phi_lam, on [sg[i],sg[i+1]].
    Here t is the tangent of (a-theta)^2 at the point a-theta = (a-theta_low)/10. It keeps the sum concave in theta."""
    g, P = cells(); fac = iexp(I(g[:1]) / 2); fac = (fac - 1 / fac) / g[:1]    # sinh(l/2)/(l/2)
    H = HFun(); gh, uh, oh, mh = basics(H); gp, up_, op, mp_ = basics(P)
    gp0, gp1 = endvals(gp, fac); u0, u1 = endvals(up_, fac); o0, o1 = endvals(op, fac)
    lc = (P.c * P.l); l0c = I(np.concatenate([[[2.]], lc.lo]), np.concatenate([[[2.]], lc.hi]))
    nu = P.nu; big = np.array([[np.inf]])
    nu0 = np.concatenate([(a * a).lo.reshape(1, 1), nu.lo]); nu1 = np.concatenate([nu.hi, big])
    tl = theta_low(g)[:, None]; gap = a - I(tl); gap2 = gap * gap; t_all = cut_points(sg[:-1]); worst = np.inf; arg = None
    for b in range(0, len(sg) - 1, block):
        s0 = sg[b:b + block + 1]; s1 = s0[1:]; s0 = s0[:-1]
        if len(sg) - 1 - b < block: s0 = sg[b:-1]; s1 = sg[b + 1:]
        t0 = t_all[b:b + len(s0)]
        Dh = D(H, s0, t0); Dp = D(P, s0[None], t0[None]); _, D1 = endvals(Dp, fac)
        for name, th in (("a", a), ("low", I(tl))):
            pos = gh - th * gp0                                  # lower bound of gamma[v]
            num = th * l0c - a * a                               # (lam coth) lower end
            Clo = np.where(num.lo >= 0, DN(num.lo / nu1), DN(num.lo / nu0))
            ov = np.where(Clo >= 0, (oh - th * o0).lo, (oh - th * o1).hi)
            tan = (gap2 * I(DN(.19), UP(.19))).lo if name == 'low' else -(gap2 * I(DN(.01), UP(.01))).hi
            bt = np.where(tan >= 0, DN(tan / nu1), DN(tan / nu0))
            assert np.all(pos.lo > 0)
            L = I(bt) * (1 - I((s1 if name == 'low' else s0)[None])) + pos * (1 - I(s1[None])) - (uh - th * u1) + DN(Clo * ov) - (Dh - th * D1) - 1e-14 - sabotage
            k = np.unravel_index(L.lo.argmin(), L.lo.shape)
            if L.lo[k] < worst:
                worst = L.lo[k]; arg = (name, float(np.r_[0, g][k[0]]), float(s0[k[1]]))
    return worst, arg


def on_margin(const):
    """min of 2a int_0^.3 sin(at) v'(t) dt - const*v(1/2) over cells and theta in {a, theta_low}."""
    g, P = cells(); fac = iexp(I(g[:1]) / 2); fac = (fac - 1 / fac) / g[:1]; H = HFun(); x = I(DN(.3), UP(.3))
    sn = isin(a * x)
    def parts(f): return f.val(x), f.ints(I(0.0), x)[2], f.val(half)
    hv, hc, hm = parts(H); pv, pc, pm = parts(P)
    pv0, _ = endvals(pv, fac); _, pc1 = endvals(pc, fac); _, pm1 = endvals(pm, fac)
    tl = I(theta_low(g)[:, None]); w = np.inf
    for th in (a, tl):
        L = 2 * a * (sn * (hv - th * pv0) - a * (hc - th * pc1)) - const * (hm - th * pm1); w = min(w, L.lo.min())
    return w


# ---------------- independent floating point tests --------------------------------------------------------------
def weights(n, k, d, M):
    m = np.arange(1, M + 1); w = 2 * np.pi * m / n; b = np.pi / (2 * d)
    J = lambda z: np.where(abs(z) < 1e-9, d, (np.exp(1j * z * d) - 1) / (1j * np.where(abs(z) < 1e-9, 1, z)))
    P = b / 2 * (J(b - w) + J(-b - w)); return m, w, abs((P - np.exp(-1j * w * (k + d)) * P.conj()) / (1j * w) / n) ** 2


def trial_check(n, k, d, lam, x, N=400):
    """Build pairing and trial function of proof.md for the schedule x (units of cycle/n). Return
    (Q(X)-Q(U), trial value - grid value, max defect of the identity F = sum H_i), pulse units."""
    T = 1 / d; L = n * T; x = np.sort(np.mod(x, n)) / d; an = np.pi / 2
    G = int(round(N * L)); t = (np.arange(G) + .5) * L / G; dt = L / G
    R = 3 + int(np.ceil(k / n)) + 1; idx = np.arange(-R * n, (R + 1) * n)
    A = lambda i: x[i % n] + (i // n) * L
    ai = A(idx); bi = A(idx - k) + k * T + 1; s = bi - ai
    r = lambda u: np.where((u >= 0) & (u <= 1), 1 - np.sin(an * u), 0.)
    F = np.zeros(G); f = np.zeros(G); rate = np.zeros(G)
    for p, q in zip(ai, bi): F += (t >= p) * 1. - (t >= q) - r(t - p) - r(q - t)
    for p in x:
        for j in (-2, -1, 0, 1):
            u = t - p - j * L; f += np.where((u >= 0) & (u < 1), np.sin(an * u), 0) + ((u >= 1) & (u < k * T)) \
                + np.where((u >= k * T) & (u < k * T + 1), np.cos(an * (u - k * T)), 0)
    defect = np.quantile(abs(F - (f - k)), .99)
    th_b = np.tanh(lam * (T - 1) / 2); th = (an + an ** 2 * th_b / lam) / (1 + th_b / np.tanh(lam / 2))
    nu = lam ** 2 + an ** 2; C = (th * lam / np.tanh(lam / 2) - an ** 2) / nu
    V = lambda u: (np.sin(an * u) + np.cos(an * u) - 1 - th * (np.cosh(lam / 2) - np.cosh(lam * (u - .5)))
                   / (lam * np.sinh(lam / 2))) / nu
    dist = np.zeros(G)
    for p, q in zip(ai[s >= .8], bi[s >= .8]): dist = np.maximum(dist, np.minimum(t - p, q - t))
    v = V(np.minimum(dist, .5)) * (dist > 0)
    for i in range(len(ai) - 1):
        z = ai[i + 1] - bi[i]
        if z > 0:
            m = (t > bi[i]) & (t < ai[i + 1])
            v[m] = np.minimum(v[m], -C / lam ** 2 * (1 - np.cosh(lam * (t[m] - bi[i] - z / 2)) / np.cosh(lam * z / 2)))
    dv = np.diff(np.r_[v, v[0]]) / dt
    phi = ((2 * (F - C) * v - lam ** 2 * v ** 2).sum() - (dv ** 2).sum()) * dt
    u = (np.arange(4000) + .5) / 4000; hh = np.sin(an * u) + np.cos(an * u) - 1; B = T - 1
    grid = n * (((hh - C) * V(u)).mean() + (C / lam) ** 2 * (B - 2 / lam * np.tanh(lam * B / 2)))
    m, w, c = weights(n, k, d, 400 * n); S = lambda y: abs(np.exp(-2j * np.pi * np.outer(m, y) / n).sum(1)) ** 2
    W = w * d                                             # frequency in pulse units
    dQ = 2 * L * (c * (S(x * d) - S(np.arange(n))) / (W ** 2 + lam ** 2)).sum()
    return dQ, phi - grid, defect


def main():
    ok = True; mp.mp.dps = 30
    def out(i, good, msg):
        nonlocal ok; ok &= bool(good); print("CLAIM %d: %s  %s" % (i, "PASS" if good else "FAIL", msg), flush=True)
    print("NOTE: this program proves the scalar inequalities (claims 3-5) by interval arithmetic. It does not prove the theorems by itself.")
    print("NOTE: claims 1-2 are proved in proof.md from claims 3-5. Their lines below mean: claims 3-5 hold and floating point spot checks agree.")
    rng = np.random.default_rng(7); inside = True; wid = 0.   # sanity test of the enclosures against 30 digit values
    for fi, fm, z in ((iexp, mp.exp, rng.uniform(-690, 1, 300)), (isin, mp.sin, rng.uniform(-.5, 3.4, 300)), (icos, mp.cos, rng.uniform(-.5, 3.4, 300))):
        w = fi(I(z))
        for q in range(300):
            t = fm(mp.mpf(float(z[q]))); inside &= mp.mpf(float(w.lo[q])) <= t <= mp.mpf(float(w.hi[q])); wid = max(wid, float((mp.mpf(float(w.hi[q])) - mp.mpf(float(w.lo[q]))) / max(abs(t), mp.mpf('.01') if fi is not iexp else 0)))
    print("sin, cos, exp enclosures: contain 900 reference values: %s, largest relative width %.1e" % (bool(inside), wid)); ok &= bool(inside)
    # closed forms of the functionals against midpoint quadrature (distance of the quadrature value to the interval)
    gapto = lambda J, q: max(0., float(np.ravel(J.lo)[0]) - q, q - float(np.ravel(J.hi)[0]))
    u = (np.arange(200000) + .5) / 200000; an = np.pi / 2; bad = 0.
    for lam in (.004, .7, 5., 40.):
        P = Phi(np.array([[lam]])); ph = ((1 + np.exp(-lam)) - np.exp(-lam * u) - np.exp(-lam * (1 - u))) / (lam * (1 - np.exp(-lam)))
        for f, y in ((HFun(), np.sin(an * u) + np.cos(an * u) - 1), (P, ph)):
            b = basics(f); num = [2 * an * (np.cos(an * u) * y).mean(), ((np.sin(an * u) + np.cos(an * u) - 1) * y).mean(), y.mean()]
            bad = max([bad] + [gapto(b[i], num[i]) for i in range(3)])
            W = np.where(u < .5, y, y[100000])
            for s in (0., .3, .55, .75, .8):
                t0 = cut_points(np.array([s])); q = 4 * ((1 - np.sin(an * u)) * W * (u > s)).mean() \
                    + 4 * (np.maximum(1 - np.sin(an * u) - np.sin(an * (s - u)), 0) * W * (u > s / 2) * (u <= s)).mean()
                bad = max(bad, gapto(D(f, np.array([s]), t0), q))
    print("closed forms: largest distance of a quadrature value to its interval %.1e" % bad); ok &= bad < 2e-5
    # CLAIM 3: unpaid (short) pairs
    S1 = np.arange(0, 513) * .8 / 512; S1[-1] = UP(UP(.8))
    m, arg = off_margin(S1)
    out(3, m > 0, "short pairs, 0<=s<=0.8, all rates and widths: lower bound %.3e at (theta,lam,s)=%s" % (m, arg))
    # CLAIM 4: long pairs with 0.8<=s<1
    m = on_margin(I(.4552))
    x = I(DN(.2), UP(.2)); y = a * a * x * x / 2; q = isin(a / 10) + isin(a * 7 / 10) - 1
    need = 2 * (a * a * x / 3 + (a * a / 2) * (a * a / 2) * x * x / 10 / (y + q))
    out(4, m > 0 and need.hi < .4552, "long pairs, 0.8<=s<1: margin %.3e, negative mass constant %.5f < 0.4552" % (m, need.hi))
    # CLAIM 5: elementary trigonometric facts of the convexity step
    p = np.arange(0, 201) / 2000 + .4; p0, p1 = p[:-1], p[1:]
    c1 = (4 * isin(a * (2 * I(p0) - I(DN(.3), UP(.3)))) - 3 * isin(a * p1) - isin(a * (1 - I(p0)))).lo.min()
    c2 = (a * (isin(a * I(DN(.3), UP(.3))) + icos(a * I(DN(.3), UP(.3)))) - 2).lo
    out(5, c1 > 0 and c2 > 0, "convexity step: %.4f > 0 and %.4f > 0" % (c1, c2))
    cert = ok
    # CLAIM 2: whole argument on random schedules
    worst = [9., 9.]; dm = 0; cnt = 0
    for n, k, d in ((2, 1, 1.), (3, 1, 1.), (3, 2, .8), (4, 2, 1.), (5, 2, .5), (6, 3, 1.), (6, 5, .9), (5, 1, .7)):
        for lam in (.3, 2., 12.):
            for kind in range(5):
                x0 = [rng.random(n) * n, np.arange(n) + .15 * rng.normal(size=n), np.floor(rng.random(n) * n) + .02 * rng.random(n),
                      np.zeros(n), np.arange(n) + .3 * rng.normal(size=n)][kind]
                q, tr, df = trial_check(n, k, d, lam, x0); scale = n * .414 / (lam ** 2 + 2.47)
                worst[0] = min(worst[0], (q - tr) / scale); worst[1] = min(worst[1], tr / scale); dm = max(dm, df); cnt += 1
    out(2, cert and worst[0] > -2e-3 and worst[1] > -2e-3 and dm < 1e-9,
        "claims 3-5 hold, and on %d schedules Q(X)-Q(U) >= trial bound >= 0 (scaled minima %.1e, %.1e, discretization allowance 2e-3)" % (cnt, *worst))
    # CLAIM 1: direct energies for several spectra |m|^-p
    lo = 9.; cnt = 0
    for n in range(2, 8):
        for k in range(1, n):
            for d in (1., .6, .25):
                m_, w, c = weights(n, k, d, 300 * n); Xs = rng.random((12, n)) * n; Xs[6:] = np.arange(n) + .2 * rng.normal(size=(6, n))
                SX = abs(np.exp(-2j * np.pi * m_[None, :, None] * Xs[:, None, :] / n).sum(2)) ** 2; SU = np.where(m_ % n == 0, n * n, 0)
                for pw in (.5, 1., 1.5, 2.):
                    lo = min(lo, ((SX @ (c / m_ ** pw)) / (SU * c / m_ ** pw).sum()).min()); cnt += 12
    out(1, cert and lo > 1, "claims 3-5 hold, and in %d energies with spectra |m|^-p, p in {0.5,1,1.5,2} the smallest ratio E(X)/E(U) = %.6f" % (cnt, lo))
    # negative controls
    w1, _ = off_margin(np.linspace(.86, .9, 9)); w2 = on_margin(I(.75))
    nc = w1 < 0 and w2 < 0
    print("NEGATIVE CONTROL: %s  short-pair test at s in [0.86,0.9] gives %.2e < 0, long-pair test with constant 0.75 gives %.2e < 0"
          % ("PASS (both rejected)" if nc else "FAIL", w1, w2)); ok &= nc
    print("ALL PASS" if ok else "SOME CHECK FAILED"); return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
