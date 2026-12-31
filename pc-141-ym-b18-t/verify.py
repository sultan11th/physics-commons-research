"""Checker for the explicit string tension of 3D U(1) lattice gauge theory.  Run: python3 -I verify.py
Interval parts: numpy with outward rounding, mpmath.iv, and exact Bessel series bounds.  Box tests: floating point, labelled as tests."""
import sys, math, time, itertools
import numpy as np
import mpmath as mp
from mpmath import iv
from scipy.special import ive, i0e
iv.dps = 40
mp.mp.dps = 50
T0 = time.time()
FAILED = []
def claim(k, ok, text):
    print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)
    if not ok: FAILED.append(k)
def note(ok, text):
    print(f"   [{'ok' if ok else 'BAD'}] {text}", flush=True)
    return bool(ok)
lo = lambda x: mp.mpf(x.a)
hi = lambda x: mp.mpf(x.b)
PI = iv.pi

# ---------------------------------------------------------------- v(0), upper and lower bound from the heat kernel
def v0_bounds():
    # v(0) = int_0^inf p(t) dt, p(t) = (exp(-2t) I_0(2t))^3 is completely monotone, so convex and decreasing.
    # trapezoid sum >= integral over the grid, midpoint sum <= integral.
    # tail: exp(-s)I_0(s) <= sqrt(pi/(8 s)) from 1-cos x >= 2x^2/pi^2, so int_T^inf p <= (pi/16)^1.5 * 2/sqrt(T).
    t = np.concatenate([[0.0], np.geomspace(1e-4, 1e14, 120001)])
    pad = 1e-13                                   # relative allowance for i0e, products and sums (tested below)
    p = i0e(2 * t) ** 3
    d = np.diff(t)
    up = math.fsum(0.5 * (p[1:] + p[:-1]) * d) * (1 + pad)
    m = 0.5 * (t[1:] + t[:-1])
    dn = math.fsum(i0e(2 * m) ** 3 * d) * (1 - pad)
    tail = (math.pi / 16) ** 1.5 * 2 / math.sqrt(1e14) * (1 + 1e-12)
    rng = np.random.default_rng(1); worst = 0
    for s in list(10 ** rng.uniform(-4, 14, 60)) + [2e-4, 2e14, 7.99, 8.0, 8.01]:
        ex = mp.besseli(0, mp.mpf(float(s))) * mp.exp(-mp.mpf(float(s))) if s < 1e4 else mp.hyp2f0(.5, .5, 1 / (2 * mp.mpf(float(s)))) / mp.sqrt(2 * mp.pi * mp.mpf(float(s)))
        worst = max(worst, abs(float(mp.mpf(float(i0e(s))) / ex - 1)))
    return dn, up + tail, worst

dn, up, wi = v0_bounds()
closed = mp.sqrt(6) / (192 * mp.pi ** 3) * mp.gamma(mp.mpf(1) / 24) * mp.gamma(mp.mpf(5) / 24) * mp.gamma(mp.mpf(7) / 24) * mp.gamma(mp.mpf(11) / 24)
print(f"v(0): heat kernel bounds {dn:.9f} .. {up:.9f}, closed form {mp.nstr(closed, 13)}, worst relative error of i0e {wi:.1e}")
OKV = note(up <= 0.252732 and dn >= 0.25273 and dn <= closed <= up and wi < 2e-14, "v(0) <= 0.252732")
V0 = iv.mpf(['0.25273', '0.252732'])

# ---------------------------------------------------------------- numpy intervals with outward rounding
dnx = lambda x: np.nextafter(x, -np.inf)
upx = lambda x: np.nextafter(x, np.inf)
def imul(a, b):
    c = np.stack([a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]); return dnx(c.min(0)), upx(c.max(0))
def iadd(a, b): return dnx(a[0] + b[0]), upx(a[1] + b[1])
def isub(a, b): return dnx(a[0] - b[1]), upx(a[1] - b[0])
def iinv(a):
    assert (a[0] > 0).all(); return dnx(1 / a[1]), upx(1 / a[0])
EP = 4e-15
def iexp(a): return np.exp(a[0]) * (1 - EP), np.exp(a[1]) * (1 + EP)
def isqrt(a): return dnx(np.sqrt(np.maximum(a[0], 0))), upx(np.sqrt(np.maximum(a[1], 0)))

def S_excess_upper(b, c):
    """upper bound of  b c coth z + b^2 (1-c^2)/sinh^2 z - b  on boxes, y = exp(-2z) = t exp(-2bc), t = x/(1+sqrt(1-x^2))"""
    one = (np.ones_like(b[0]), np.ones_like(b[0]))
    two = (2 * one[0], 2 * one[0])
    m2b = (-2 * b[1], -2 * b[0])
    x = imul(iexp(m2b), iinv(iadd(one, b)))
    # t is increasing in x
    def t_of(xx):
        X = (xx, xx); return imul(X, iinv(iadd(one, isqrt(isub(one, imul(X, X))))))
    t = (t_of(x[0])[0], t_of(x[1])[1])
    y = imul(t, iexp(imul(m2b, c)))
    good = y[1] < 1
    y = (np.where(good, y[0], 0.), np.where(good, y[1], .5))
    r = iinv(isub(one, y))
    coth = imul(iadd(one, y), r)
    csch2 = imul((4 * y[0], 4 * y[1]), imul(r, r))
    c2 = imul(c, c)
    first = imul(imul(b, c), coth)
    sec = imul(imul(imul(b, b), (np.maximum(isub(one, c2)[0], 0), np.maximum(isub(one, c2)[1], 0))), csch2)
    e = isub(iadd(first, sec), b)
    return np.where(good, e[1], np.inf)

def test_enclosure():
    rng = np.random.default_rng(3); bad = 0
    pts = [(float(rng.uniform(.01, 4)), float(rng.uniform(-1, 1))) for _ in range(300)] + [(.01, -1.), (4., -1.), (.01, 1.), (4., 1.), (.1, -.2)]
    for b, c in pts:
        B, C = mp.mpf(b), mp.mpf(c); x = mp.exp(-2 * B) / (1 + B); z = B * C - mp.log(mp.tanh(mp.atanh(x) / 2)) / 2
        ex = B * C * mp.coth(z) + B * B * (1 - C * C) / mp.sinh(z) ** 2 - B
        u = S_excess_upper((np.array([b]),) * 2, (np.array([c]),) * 2)[0]
        bad += not (ex <= u <= ex + 1e-9)
    xs = np.concatenate([rng.uniform(-9, 9, 2000), [0., -8., 8.]]); er = max(abs(float(mp.mpf(float(np.exp(v))) / mp.exp(mp.mpf(float(v))) - 1)) for v in xs)
    return bad == 0 and er < EP / 4
def certify_S(limit):
    n = 200
    # the b grid starts below 1/100, so it meets the analytic case b <= 0.01
    be = np.concatenate([[.0099], np.geomspace(.0099, 4, n + 1)[1:-1], [4.]]); ce = np.linspace(-1, 1, n + 1)
    b0, c0 = [a.ravel() for a in np.meshgrid(be[:-1], ce[:-1], indexing='ij')]; b1, c1 = [a.ravel() for a in np.meshgrid(be[1:], ce[1:], indexing='ij')]
    tot = 0; worst = -9.
    for depth in range(14):
        e = S_excess_upper((b0, b1), (c0, c1)); tot += len(e); ok = e <= limit
        if ok.any(): worst = max(worst, e[ok].max())
        b0, b1, c0, c1 = [a[~ok] for a in (b0, b1, c0, c1)]
        if len(b0) == 0: return True, tot, worst
        if len(b0) > 400000: return False, tot, worst
        bm, cm = (b0 + b1) / 2, (c0 + c1) / 2
        b0, b1, c0, c1 = (np.concatenate(q) for q in ([b0, b0, bm, bm], [bm, bm, b1, b1], [c0, cm, c0, cm], [cm, c1, cm, c1]))
    return False, tot, worst

ok1 = OKV & note(test_enclosure(), "enclosure of S(b)-b tested against mpmath with 50 digits")
r = certify_S(0.125)
ok1 &= note(r[0], f"S(b) - b <= 1/8 on [0.0099,4] x [-1,1], {r[1]} rectangles (the cases b < 0.01 and b > 4 are in proof.md, Lemma 5)")
rn = certify_S(0.11)
ok1 &= note(not rn[0], "negative control: the same program does not certify the false bound S(b) - b <= 0.11")
ex1 = 2 + PI ** 2 * V0
pre = iv.exp(-PI ** 2 * V0 / 8)
ok1 &= note(hi(ex1) < mp.mpf('4.4944') and lo(pre) >= mp.mpf('0.73'), f"2+pi^2 v(0) <= {mp.nstr(hi(ex1), 9)} < 4.4944 and exp(-pi^2 v(0)/8) >= {mp.nstr(lo(pre), 6)} >= 0.73")
# constants in the two analytic cases of Lemma 5
b = iv.mpf('0.01')
q1 = iv.sqrt(iv.mpf('1.5') / iv.mpf('1.03')); c1 = 1 / iv.mpf('1.106') * iv.mpf('0.1') + b / iv.mpf('1.106') ** 2
q2 = (iv.mpf('2.01') + iv.mpf('4.01') * 4) * iv.exp(-8)
q3 = 4 * iv.mpf('0.5001') * 2 / iv.mpf('0.8999') ** 2 / (2 * iv.e)
ok1 &= note(lo(q1) >= mp.mpf('1.206') and hi(c1) < mp.mpf('0.0987') and hi(q2) < mp.mpf('0.0061') and hi(q3) <= mp.mpf('0.91'), "constants of the cases b < 0.01 and b > 4")
# Schur bound of Lemma 3 against the exact finite section
def parity_norm(b, n=60):
    a = [mp.mpf(2 * b) ** (2 * k) / mp.factorial(2 * k) for k in range(2 * n)]
    N = np.array([[float(sum(a[k] * mp.binomial(k, i) * mp.binomial(k, j) for k in range(max(i, j), 2 * n)) / mp.sqrt(a[i] * a[j])) for j in range(n)] for i in range(n)])
    return np.linalg.eigvalsh(N)[-1]
pn = [(b, parity_norm(b, 20)) for b in (.1, .5, 1., 2.)]
ok1 &= note(all(math.exp(2 * b) * .999 <= x <= (1 + b) * math.exp(2 * b) for b, x in pn), "test of Lemma 3: norm of the parity matrix " + ", ".join(f"{x:.3f} at b={b}" for b, x in pn) + " between exp(2b) and (1+b)exp(2b)")

# ---------------------------------------------------------------- Theorem 2 constants
ok2 = OKV
lam = 1 - PI ** 2 / 12 + PI ** 2 * V0
ok2 &= note(hi(lam) < mp.mpf('2.6720'), f"lambda <= {mp.nstr(hi(lam), 9)} < 2.6720")
th = iv.mpf('0.16') * iv.e + iv.mpf('0.432'); sinh = lambda x: (iv.exp(x) - iv.exp(-x)) / 2
ok2 &= note(hi(sinh(th)) < 1, f"sinh(theta) <= {mp.nstr(hi(sinh(th)), 6)} < 1")
t0 = iv.mpf('0.02') * iv.e + iv.mpf('0.09'); t1 = iv.mpf('0.02') * iv.e + iv.mpf('0.0225'); den = 1 - sinh(t0)
dl = (t1 * iv.exp(t0) / den) ** 2 + (t1 + t0 + t1 ** 2) * iv.exp(t0) / den
ok2 &= note(hi(dl) <= mp.mpf('0.32'), f"delta <= {mp.nstr(hi(dl), 6)} <= 0.32")
cc = 4 * iv.sqrt(iv.mpf('0.02')) * iv.mpf('0.15') / 7 * iv.exp(-iv.mpf('0.32') * PI ** 2 * V0 - PI ** 2 / 12 * (1 / PI + iv.mpf('0.32')))
ok2 &= note(lo(cc) >= mp.mpf('0.003'), f"prefactor >= {mp.nstr(lo(cc), 6)} >= 0.003")
s1 = iv.sqrt(PI / iv.mpf('0.71')); g7 = iv.sqrt(49 - iv.mpf('6.6087') ** 2)
ok2 &= note(lo(4 - PI ** 2 / 3) >= mp.mpf('0.71') and hi(s1) <= mp.mpf('2.1036') and hi(PI * iv.mpf('2.1036')) <= mp.mpf('6.6087') and lo(g7) > mp.mpf('2.30') and hi((1 + 4 * PI) ** 2) < 245, "constants of the sum of the E_k")

def fock_norm2(b, be, K):
    a = [mp.mpf(2 * b) ** k / mp.factorial(k) for k in range(K)]; c, s = mp.cos(be), mp.sin(be); R = np.zeros((K, K))
    for k in range(K):
        row = {}
        for j in range(k // 2 + 1):
            co = mp.binomial(k, 2 * j) * c ** (k - 2 * j) * s ** (2 * j)
            for i in range(j + 1): row[k - 2 * j + 2 * i] = row.get(k - 2 * j + 2 * i, 0) + co * mp.binomial(j, i) * (-1) ** i
        for l, x in row.items(): R[k, l] = float(mp.sqrt(a[k] / a[l]) * x)
    return np.linalg.norm(R, 2) ** 2
Cq = lambda b, q: math.exp(2 * b * q) * (1 + (1 + 2 * math.sqrt(2 * b)) * q)
fn = [(b, be, fock_norm2(b, be, int(20 + 10 * b))) for b in (.05, .5, 1.5, 3.) for be in (.05, .4, 1., math.pi / 2)]
ok2 &= note(all(x <= Cq(b, math.sin(be)) for b, be, x in fn), f"test of Lemma 6: finite sections of the operator, largest ratio to C_beta {max(x / Cq(b, math.sin(be)) for b, be, x in fn):.3f}")
ok2 &= note(fn[-1][2] > math.exp(6.), "negative control: at beta=pi/2, b=3 the norm is above exp(2b), so the factor beyond exp(2b sin beta) cannot be dropped")

def params(b, M=None, g=.02, K=None):
    M = M or max(1, math.ceil(math.pi * b)); K = K or .09 / (1 + 2 * b) ** 2
    s = (np.arange(1, M + 1) - .5) / M; sn = np.sin(math.pi * s); q0 = math.sin(math.pi / 2 / M)
    E = b * (sn - math.pi ** 2 / 3 * s * (1 - s)); w = np.exp(E - E.max()); w /= w.sum(); kap = K * w * np.exp(-2 * b * sn)
    th = 2 * g * Cq(b, q0) + 2 * sum(k * Cq(b, x) for k, x in zip(kap, sn))
    tau = [g * (2 * b * q0) ** i * math.exp(2 * b * q0) + float((K * w * (2 * b * sn) ** i).sum()) for i in range(3)]
    h = 1 - math.sinh(tau[0]); e = math.exp(tau[0]); S = b + (tau[1] * e / h) ** 2 + (tau[1] + tau[2] + tau[1] ** 2) * e / h
    lm = lambda x: -S * math.pi ** 2 / 2 * (.252732 - x * (1 - x) / 3)
    L = np.array([-math.log(K * w[k]) + 2 * b * sn[k] - 2 * lm(k / M) - 2 * lm((k + 1) / M) for k in range(M)])
    lI = L.max() + math.log(np.exp(L - L.max()).sum())
    return dict(M=M, g=g, s=s, kap=kap, th=th, S=S, lm=lm, ls=math.log(4) + .5 * (math.log(g) - lI))
ls2 = lambda b: math.log(.003) - 1.5 * math.log(1 + b) - 2.6720 * b
grid = np.concatenate([np.geomspace(1e-3, 60, 400), np.arange(1, 60) / math.pi, np.arange(1, 60) / math.pi + 1e-9])
pr = [(b, params(b)) for b in grid]
ok2 &= note(all(p['th'] < .868 and p['S'] <= b + .32 and p['ls'] >= ls2(b) for b, p in pr), "test of step (iv): formula (5.3) with the stated parameters is above the closed form at 518 values of b")

# ---------------------------------------------------------------- small boxes, exact transfer matrices, floating point
def box(A, B, H, cut, wv, J, z0):
    """returns Z and, for each vertical bond, a function giving <cos(pi h_below + phi n)> and <cos(alpha n)>"""
    st = np.array(list(itertools.product(range(-cut, cut + 1), repeat=A * B))); V = A * B; z = int(np.where((st == 0).all(1))[0][0]); ix = lambda i, j: i * B + j
    tab = np.asarray(wv(np.arange(2 * cut + 2)), float); wv = lambda n: tab[np.abs(n)]    # table of the even bond weight
    q = np.ones(len(st))
    for i in range(A):
        for j in range(B):
            x = ix(i, j)
            if i + 1 < A: q = q * wv(st[:, x] - st[:, ix(i + 1, j)])
            if j + 1 < B: q = q * wv(st[:, x] - st[:, ix(i, j + 1)])
            q = q * wv(st[:, x]) ** ((i == 0) + (i == A - 1) + (j == 0) + (j == B - 1))
    N = [[st[None, :, x] - st[:, None, x] + (J[x] if k == z0 else 0) for x in range(V)] for k in range(H + 1)]
    T = [np.prod([wv(n) for n in Nk], axis=0) for Nk in N]
    e0 = np.zeros(len(st)); e0[z] = 1; L = [e0]; R = [e0]
    for k in range(H): L.append((L[-1] @ T[k]) * q)
    for k in range(H, 0, -1): R.insert(0, q * (T[k] @ R[0]))
    Z = float(L[0] @ T[0] @ R[0])
    span = 2 * cut + 1; law = {}
    ns = np.arange(-span, span + 1)
    def joint(k, x):      # joint law of (parity of the height below, n) on the bond, computed once
        if (k, x) not in law:
            P = L[k][:, None] * T[k] * R[k][None, :] / Z
            idx = (N[k][x] + span) + (2 * span + 1) * (st[:, x] % 2)[:, None]
            law[k, x] = np.bincount(idx.ravel(), P.ravel(), 2 * (2 * span + 1)).reshape(2, -1)
        return law[k, x]
    def mean(k, x, phi, alpha=None):
        p = joint(k, x)
        if alpha is not None: return float(((p[0] + p[1]) * np.cos(alpha * ns)).sum())
        return float(((p[0] - p[1]) * np.cos(phi * ns)).sum()) * (-1 if (J[x] and k > z0) else 1)
    return Z, mean
tol = 1e-11
def bess(b, extra=None):
    def w(n):
        n = np.abs(n); x = ive(n, b) / ive(0, b); return x * np.exp(extra(n)) if extra else x
    return w
def test_thm1(A, B, H, cut, b, z0, K=None):
    V = A * B; J = [1] * V; K0 = .5 * math.atanh(math.exp(-2 * b) / (1 + b)); th = np.linspace(0, math.pi, 4001)
    tt = math.tanh(K0); zz = b * np.cos(th) - .5 * math.log(tt); S = (b * np.cos(th) / np.tanh(zz) + (b * np.sin(th) / np.sinh(zz)) ** 2).max()
    mu = math.exp(-math.pi ** 2 * .25273 * S / 2); ok = True; F = {}; cs = 9
    for k in ((-K0, 0.) if K is None else (K,)):
        w = bess(b, lambda n: k * (1. - 2 * (n % 2))); Z0, m0 = box(A, B, H, cut, w, [0] * V, z0); Z1, m1 = box(A, B, H, cut, w, J, z0); F[k] = -math.log(Z1 / Z0) if Z1 > 0 else -9
        tot = 0
        for x in range(V):
            for j in range(H + 1):
                a0, a1, c0, c1 = m0(j, x, 0), m0(j, x, math.pi), m1(j, x, 0), m1(j, x, math.pi); N = m0(j, x, 0, math.pi) - m1(j, x, 0, math.pi); tot += N
                cs = min(cs, N - abs(c0 * a1 - a0 * c1)); ok &= min(a0, a1) >= mu
        ok &= tot >= 2 * mu * mu * V - tol
    ok &= cs >= -tol and min(F.values()) >= -tol
    if K is None: ok &= F[0.] >= 2 * K0 * mu * mu * V
    return ok, F, cs
def test_thm2(A, B, H, cut, b, z0, M):
    p = params(b, M, .02, .09 / (1 + 2 * b) ** 2)  # the choice of step (iv) in Section 5
    if math.sinh(p['th']) > 1: return None
    V = A * B; J = [1] * V; ok = True; F = {}
    for lam in (0., .5, 1.):
        w = bess(b, lambda n: -(1 - lam) * (p['g'] * np.cos(math.pi * n / M) + sum(k * np.cos(2 * math.pi * s * n) for k, s in zip(p['kap'], p['s']))))
        Z0, m0 = box(A, B, H, cut, w, [0] * V, z0); Z1, m1 = box(A, B, H, cut, w, J, z0); F[lam] = -math.log(Z1 / Z0); der = 0
        for x in range(V):
            for j in range(H + 1):
                a = [m0(j, x, math.pi * k / M) for k in range(M + 1)]; c = [m1(j, x, math.pi * k / M) for k in range(M + 1)]
                ok &= all(a[k] >= math.exp(p['lm'](k / M)) for k in range(M + 1)); d = m0(j, x, 0, math.pi / M) - m1(j, x, 0, math.pi / M); der += p['g'] * d
                for k in range(M):
                    N = m0(j, x, 0, 2 * math.pi * p['s'][k]) - m1(j, x, 0, 2 * math.pi * p['s'][k]); der += p['kap'][k] * N
                    ok &= N >= -tol and d >= -tol and (N + tol) * (d + tol) >= max(abs(c[k] * a[k + 1] - a[k] * c[k + 1]) - tol, 0) ** 2
        ok &= der >= math.exp(p['ls']) * V
    return ok and F[0.] >= -tol and F[1.] >= math.exp(p['ls']) * V, F, p
def gauge_two_cubes(b, n=256):   # no heights: integral over the shared face angle of two stacked cubes, group convolution by FFT
    t = 2 * np.pi * np.arange(n) / n; f = np.exp(b * (np.cos(t) - 1)); g = np.fft.ifft(np.fft.fft(f) ** 5).real
    return float((np.cos(t) * f * g * g).sum() / (f * g * g).sum())
gz = []
for b in (.3, 1., 4., 8.):
    w = bess(b); gz.append(abs(box(1, 1, 2, 26, w, [1], 1)[0] / box(1, 1, 2, 26, w, [0], 1)[0] / gauge_two_cubes(b) - 1))
ok1 &= note(max(gz) < 1e-9, f"heights against a direct integral over the angles, box 1x1x2, b = 0.3 to 8: largest relative difference {max(gz):.1e}")
def random_lemma2(seed=7, H=3, c=9):   # one column of 3 cubes, all bonds, random couplings, random real charges
    rng = np.random.default_rng(seed); h = np.array(list(itertools.product(range(-c, c + 1), repeat=H))); z = np.zeros((len(h), 1), int); hh = np.hstack([z, h, z]); w3 = [9., 9., 9.]
    for _ in range(60):
        b = 10 ** rng.uniform(-.7, .5); be = b * rng.uniform(.05, 1, 5 * H + 1); n0 = np.hstack([np.diff(hh, axis=1)] + [h] * 4); n1 = n0.copy(); n1[:, rng.integers(0, H + 1)] += 1
        W = [np.prod([ive(np.arange(2 * c + 3), be[e])[np.abs(n[:, e])] for e in range(n.shape[1])], axis=0) for n in (n0, n1)]; W = [x / x.sum() for x in W]
        m = lambda xi, s: float((np.cos((n0, n1)[s] @ xi) * W[s]).sum()); N = lambda xi: m(xi, 0) - m(xi, 1)
        for _ in range(25):
            x = rng.normal(size=5 * H + 1) * rng.choice([.3, 1, 3]) * (rng.random(5 * H + 1) < rng.choice([.2, .6, 1])); y = x + rng.normal(size=len(x)) * rng.choice([.01, .3, 3])
            w3[0] = min(w3[0], N(x)); w3[1] = min(w3[1], math.sqrt(max(N(x + y) * N(x - y), 0)) - abs(m(x, 1) * m(y, 0) - m(x, 0) * m(y, 1)))
            w3[2] = min(w3[2], float((np.cos(n0 @ x) * np.cos(n0 @ y) * W[0]).sum()) - m(x, 0) * m(y, 0))
    return w3
w3 = random_lemma2()
ok1 &= note(min(w3) > -tol, "test of Lemma 2 (a), (c), (b) with 1500 random real charges and random couplings: least margins " + ", ".join(f"{x:.1e}" for x in w3))
print("small boxes (floating point tests of all inequalities, not part of the proof)")
B1 = [(1, 1, 5, 12, .5, 2), (1, 1, 5, 14, 2., 0), (1, 1, 8, 18, 4., 4), (2, 1, 3, 7, 1., 1), (2, 1, 2, 8, 2., 2), (2, 2, 1, 3, .7, 0)]
r1 = [test_thm1(*a) for a in B1]
for a, r in zip(B1, r1): print(f"   box {a[0]}x{a[1]}x{a[2]} b={a[4]} sheet at {a[5]}: -log W = {r[1][0.]:.6f}, at -K0 {r[1][min(r[1])]:.6f}, least margin of Lemma 2(c) {r[2]:.1e}, {'ok' if r[0] else 'BAD'}")
ok1 &= all(r[0] for r in r1)
nc = test_thm1(1, 1, 5, 12, 2., 2, K=-.3)
ok1 &= note(not nc[0], f"negative control: at parity coupling -0.3 and b=2, outside the range of Lemma 3, the inequalities fail (margin {nc[2]:.2f})")
claim(1, ok1, "constants and Lemma 5 for b in [0.01,4] certified, box tests hold. The theorem W <= exp(-sigma_1 RT) itself is proved in proof.md")
B2 = [(1, 1, 5, 12, .5, 2, 2), (1, 1, 5, 14, 2., 1, 7), (1, 1, 8, 18, 4., 4, 13), (2, 1, 3, 7, 1., 1, 4), (2, 1, 2, 8, 2., 2, 7), (2, 2, 1, 3, .7, 0, 3)]
r2 = [test_thm2(*a) for a in B2]
for a, r in zip(B2, r2): print(f"   box {a[0]}x{a[1]}x{a[2]} b={a[4]} sheet at {a[5]} M={a[6]}: " + ("parameters not allowed" if r is None else f"theta={r[2]['th']:.3f}, -log W = {r[1][1.]:.6f}, bound per plaquette {math.exp(r[2]['ls']):.3e}, {'ok' if r[0] else 'BAD'}"))
ok2 &= all(r is not None and r[0] for r in r2)
claim(2, ok2, "constants of Theorem 2 certified with intervals, Lemma 6 and all steps tested. The theorem itself is proved in proof.md")

# ---------------------------------------------------------------- Corollary 3: Lemma 8 on one cube and on two cubes
def two_cubes(J, d, b=None):
    # heights h1,h2 of two stacked cubes, 11 faces, loop = common face (index 0)
    R = range(-14, 15); I = [np.array([ive(abs(n), x) * np.exp(x) for n in range(-30, 31)]) * np.exp(1j * np.arange(-30, 31) * y) for x, y in zip(J, d)]
    out = []
    for s in (0, 1): out.append(sum(I[0][30 + h2 - h1 + s] * np.prod([I[f][30 + h1] for f in range(1, 6)]) * np.prod([I[f][30 + h2] for f in range(6, 11)]) for h1 in R for h2 in R))
    return out[1] / out[0]
rng = np.random.default_rng(5); ok3 = True; mx = 0
for _ in range(40):
    b = float(rng.uniform(.2, 3)); ref = two_cubes([b] * 11, [0] * 11).real; x = abs(two_cubes(rng.uniform(.0, 1, 11) ** .3 * b, rng.uniform(-3.1, 3.1, 11))); mx = max(mx, x / ref); ok3 &= x <= ref + 1e-12
ok3 &= note(ok3, f"40 random couplings J_p <= b with random phases on two cubes: largest ratio to the reference {mx:.4f} <= 1")
bigger = abs(two_cubes([1.5] * 11, [0] * 11)) > two_cubes([1.] * 11, [0] * 11).real
ok3 &= note(bigger, "negative control: with J_p > b the inequality fails")
claim(3, ok3, "Lemma 8 (Ginibre with phases) holds in the tests. Corollary 3 is proved in proof.md from Lemma 8 and Theorems 1 and 2")

# ---------------------------------------------------------------- Theorem 4
kap = iv.mpf('0.391'); ph = iv.mpf('2.146'); J = 1 - iv.cos(ph) - kap * ph ** 2 / 2; g2 = PI ** 2 * kap / 12
ok4 = note(lo(J) >= mp.mpf('0.6434') and lo(g2) >= mp.mpf('0.3215') and lo(J / 2) >= mp.mpf('0.3215') and hi(J) < 2, f"J >= {mp.nstr(lo(J), 7)}, J/2 and pi^2 kappa/12 >= {mp.nstr(min(lo(J / 2), lo(g2)), 7)} >= 0.3215")
alt = 1 - 2 * iv.exp(-iv.mpf(1) / 2) + 2 * iv.exp(-iv.mpf(2)) - 2 * iv.exp(-iv.mpf(9) / 2) + 2 * iv.exp(-iv.mpf(8)) - 2 * iv.exp(-iv.mpf(25) / 2)   # partial sum that ends with a negative term: a lower bound
ok4 &= note(lo(alt) >= mp.mpf('0.036'), f"alternating theta sum at tau=1 is >= {mp.nstr(lo(alt), 6)} >= 0.036")
def villain(m, beta):   # one column of 2l=m cubes, sheet in the middle
    w = lambda n: np.exp(-np.asarray(n, float) ** 2 / (2 * beta)); Z0, _ = box(1, 1, m, 30, w, [0], m // 2); Z1, _ = box(1, 1, m, 30, w, [1], m // 2)
    q = math.exp(-math.pi ** 2 * beta / 6); th = [1 + 2 * sum(q ** (k * k) * s ** k for k in range(1, 40)) for s in (1, -1)]
    return Z1 / Z0, math.exp(-(1 / (m + 1) + 4 * m) / (2 * beta)) * (th[1] / th[0]) ** m
vt = [(m, be) + villain(m, be) for m in (2, 4, 6) for be in (.5, 1., 2., 5.)]
ok4 &= note(all(x[2] >= x[3] for x in vt), f"test of step 4: Villain loop above its lower bound in {len(vt)} slabs with r=1")
def hw(b, a):   # tail of the mixing law through its bound, compared with the moments I_n/I_0 <= P(tau<=a) + exp(-n^2 a/2)
    J = max(1 - math.cos(p) - .391 * p * p / 2 for p in np.linspace(0, 3.14, 2000)); I0e = float(i0e(b))
    return math.exp(-J * b) / (math.sqrt(2 * math.pi) * I0e) + math.exp(-2 * b) / (.036 * I0e)
mom = all(1 - ive(1, b) / ive(0, b) <= (1 - math.exp(-1 / (2 * .391 * b))) + hw(b, 1 / (.391 * b)) for b in (4., 8., 16., 32., 64.))
ok4 &= note(mom, "test of step 3: the tail bound is consistent with I_1/I_0 at b = 4 to 64")
claim(4, ok4, "constants of Theorem 4 certified with intervals. The bracket 0.3215 <= -log(sigma)/b <= 2.6720 as b tends to infinity is proved in proof.md")

print("table: b, sigma_1 with S(b)=b+1/8, best of a few parameters in (5.3), closed form of Theorem 2")
for b in (.5, 1., 2., 3., 4., 8., 16., 32.):
    s1 = math.log(math.atanh(math.exp(-2 * b) / (1 + b))) - math.pi ** 2 * .252732 * (b + .125)
    best = max((p['ls'] for M in {max(1, int(f * math.pi * b)) for f in (.6, .8, 1., 1.3)} for g in (.015, .02, .03, .04) for K in (.03, .06, .1, .2, .3, .5) for p in [params(b, M, g, K / (1 + 2 * b) ** 2)] if p['th'] < .88), default=-1e9)
    print(f"   {b:5.1f}  {math.exp(s1):.3e}  {math.exp(best):.3e}  {math.exp(ls2(b)):.3e}")
print(f"time {time.time() - T0:.0f} s"); print("ALL CLAIMS PASS" if not FAILED else f"FAILED: {FAILED}")
sys.exit(1 if FAILED else 0)
