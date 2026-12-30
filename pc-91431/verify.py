"""Checks for: the limit of cosh(pi D/2) R(D) exists.   Run: python3 -I verify.py   (from inside out/)
Claims 4 and 5 are rigorous statements about the limit problem (exact rationals, outward rounded fixed point). Claims 1, 2, 3 rest on proof.md.
Their lines report tests of the ingredients, not a proof."""
import json, math, os, random, sys, time
from fractions import Fraction as Fr
from math import isqrt
import numpy as np
from scipy.special import i1e
from scipy.interpolate import CubicSpline
import mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__)); T0 = time.time(); RES = {}
def claim(n, ok, text):
    RES[n] = bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'} ({text})", flush=True)
def info(s): print("  " + s, flush=True)

# ---------- outward rounded interval arithmetic, integers scaled by 2^P ----------
P = 150; ONE = 1 << P
def fdiv(a, b): return a // b
def cdiv(a, b): return -((-a) // b)
class I:
    __slots__ = ("lo", "hi")
    def __init__(s, lo, hi): assert lo <= hi; s.lo, s.hi = lo, hi
    @staticmethod
    def q(x): x = Fr(x); return I(fdiv(x.numerator * ONE, x.denominator), cdiv(x.numerator * ONE, x.denominator))
    def __add__(s, o): o = iv(o); return I(s.lo + o.lo, s.hi + o.hi)
    __radd__ = __add__
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o): return s + (-iv(o))
    def __rsub__(s, o): return iv(o) - s
    def __mul__(s, o):
        o = iv(o); c = [s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi]
        return I(min(c) >> P, -((-max(c)) >> P))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = iv(o); assert o.lo > 0; c = [(a, b) for a in (s.lo, s.hi) for b in (o.lo, o.hi)]
        return I(min(fdiv(a * ONE, b) for a, b in c), max(cdiv(a * ONE, b) for a, b in c))
    def __rtruediv__(s, o): return iv(o) / s
    def flo(s): return s.lo / ONE
def iv(x): return x if isinstance(x, I) else I.q(x)
def isq(x): assert x.lo >= 0; return I(isqrt(x.lo * ONE), isqrt(x.hi * ONE) + 1)
def _atan_small(t):                      # 0 <= t <= 0.3, alternating series, both partial sums kept
    s = iv(0); pw = t; t2 = t * t; k = 0
    while True:
        term = pw / (2 * k + 1); new = s + term if k % 2 == 0 else s - term
        if term.hi < 1 << 8: return I(min(s.lo, new.lo), max(s.hi, new.hi))
        s = new; pw = pw * t2; k += 1
def iatan(t):                            # t >= 0
    m = 0
    while t.hi > ONE * 3 // 10: t = t / (1 + isq(1 + t * t)); m += 1
    r = _atan_small(t); return I(r.lo << m, r.hi << m)
PI = 16 * _atan_small(iv(Fr(1, 5))) - 4 * _atan_small(iv(Fr(1, 239)))
def _log_mono(x, up):                    # log of a positive integer/2^P, one sided use of an enclosure
    e = x.bit_length() - 1 - P; m = Fr(x, 1 << (P + e)) if P + e >= 0 else Fr(x << -(P + e))
    def core(m):
        t = iv((m - 1) / (m + 1)); s = iv(0); pw = t; t2 = t * t; k = 0
        while pw.hi > 1 << 8: s = s + pw / (2 * k + 1); pw = pw * t2; k += 1
        return 2 * (s + I(0, 2 * pw.hi + 2))     # tail <= pw/(1-t^2) <= 9/8 pw, since t <= 1/3
    r = core(m) + e * core(Fr(2)); return r.hi if up else r.lo
def ilog(x): assert x.lo > 0; return I(_log_mono(x.lo, 0), _log_mono(x.hi, 1))
def iexp(x):                             # |x| <= 4
    y = I(x.lo >> 8, -((-x.hi) >> 8)); s = iv(1); term = iv(1)
    for k in range(1, 40): term = term * y / k; s = s + term
    s = s + I(-(1 << 8), 1 << 8)
    for _ in range(8): s = s * s
    return s
def iasin_inv(y):                        # arcsin(1/y), rational y >= 1
    y = Fr(y); return PI / 2 if y == 1 else iatan(1 / isq(iv(y * y - 1)))

def test_intervals():
    mp.mp.dps = 60; rnd = random.Random(1); bad = 0; wid = 0
    def chk(r, v):
        nonlocal bad, wid
        lo, hi = mp.mpf(r.lo) / ONE, mp.mpf(r.hi) / ONE; bad += not (lo <= v <= hi); wid = max(wid, hi - lo)
    chk(PI, mp.pi)
    for i in range(300):
        q = Fr(rnd.randint(1, 10**9), rnd.randint(1, 10**9)) if i % 3 else Fr(1, 10**rnd.randint(1, 12)) + Fr(rnd.randint(0, 1))
        v = mp.mpf(q.numerator) / q.denominator
        chk(ilog(iv(q)), mp.log(v)) if q > Fr(1, 10**9) else None
        if q < 10**6: chk(iatan(iv(q)), mp.atan(v))
        if q < 10**6: chk(iasin_inv(1 + q), mp.asin(1 / (1 + v)))
        e = Fr(rnd.randint(-4 * 10**6, 4 * 10**6), 10**6); chk(iexp(iv(e)), mp.exp(mp.mpf(e.numerator) / e.denominator))
    return bad == 0, float(wid)

# ---------- claim 4: certificate ----------
KAP = Fr(8660255, 10**7)                 # upper bound of sqrt(3)/2 = max |sin t + sin(3t)/6|
def cert_constraint(C, breakit=False):
    """Exact maximum over x >= 1 of the left side of (6.2)."""
    y = [Fr(s) for s in C["y"]]; D = C["den"]; a = [Fr(v, D) for v in C["a"]]; b = [Fr(v, D) for v in C["b"]]; T = Fr(C["T"], D); Y = y[-1]
    if breakit: b = [2 * v for v in b]
    assert KAP * KAP >= Fr(3, 4) and y[0] == 1 and all(p < q for p, q in zip(y, y[1:])) and min(a) >= 0 and min(b) >= 0 and T > 0
    assert all(bb == 0 or yy * yy >= Fr(10, 9) for yy, bb in zip(y, b))
    N1 = int(Y); xs = {q / n for q in y for n in range(1, N1 + 1, 2)} | {3 * q / n for q in y for n in range(1, 3 * N1 + 1, 2)}
    xs = sorted(x for x in xs if x >= 1)      # contains 3Y. Everything except the tail term is constant between them
    import bisect
    best = Fr(0)
    for x in xs:
        s = Fr(0); n = 1; n0 = None
        while n * x < 3 * Y or n0 is None:
            v = n * x
            if v < Y:
                c = bisect.bisect_right(y, v) - 1; s += (a[c] + KAP * b[c]) / n
            elif n0 is None: n0 = n
            if n % 3 and 3 <= v < 3 * Y:
                c = bisect.bisect_right(y, v / 3) - 1; s += b[c] / (2 * n)
            n += 2
        # sum over odd n >= n0 of 1/n^2 is at most 1/(2(n0-1)), and pi^2/8 < 1.2338 when n0 = 1
        # inside the cell n0 can only fall, at a breakpoint Y/n, so n0 at the left end is valid on [x, next)
        s += T * Y / x * (Fr(12338, 10**4) if n0 == 1 else Fr(1, 2 * (n0 - 1)))
        best = max(best, s)
    return best, len(xs)
def cert_logmean(C):
    """Lower bound of the integral of log w against dz/(pi(1+z^2))."""
    y = [Fr(s) for s in C["y"]]; D = C["den"]; Y = y[-1]; T = Fr(C["T"], D); s = iv(0); al = [iasin_inv(q) for q in y]
    for i in range(len(y) - 1):
        s = s + (al[i] - al[i + 1]) * ilog(iv(Fr(C["a"][i] + C["b"][i], D)))
    A = al[-1]
    s = s + A * (ilog(A * (T * Y)) - 1) - A * A * A / 15
    return s * 2 / PI
def claim4():
    C = json.load(open(os.path.join(HERE, "certificate.json")))
    g, nx = cert_constraint(C); m = cert_logmean(C)
    val = 4 / PI * iv(g) / iexp(m)
    info(f"certificate: {len(C['a'])} cells, {nx} intervals of x, exact max of the constraint about {float(g):.6f}, log mean about {m.flo():.7f}")
    info(f"upper bound for the limit: about {val.hi / ONE:.6f}, tested against 2.153")
    g2, _ = cert_constraint(C, breakit=True); neg = (4 / PI * iv(g2) / iexp(m)).hi > iv(Fr(2153, 1000)).lo
    info(f"negative control: doubled correction term gives constraint {float(g2):.4f}, rejected: {neg}")
    ok = m.lo > iv(Fr(-525277, 10**6)).hi and val.hi < iv(Fr(2152951, 10**6)).lo and g <= 1
    info(f"printed digits: constraint <= 1, log mean >= -0.525277, value <= 2.152951: {ok}")
    return ok and val.hi < iv(Fr(2153, 1000)).lo and neg

# ---------- claim 5: closed form ----------
def claim5():
    N = 2001; S = iv(0); al = {n: iasin_inv(n) for n in range(1, N + 1, 2)}; prev = None; mono = True
    for n in range(1, N, 2):
        p = (al[n] - al[n + 2]) * 2 / PI; np_ = n * p; S = S + p * ilog(np_)
        mono &= prev is None or np_.hi < prev.lo; prev = np_
    A = al[N]; L0 = A * (1 - ilog(A)); q = A * 2 / PI                       # tail, see proof.md Section 7
    lo = q * ilog(PI / 4) + L0 * 2 / PI + q * ilog(iv(1 - Fr(1, N * N))) / 2
    hi = q * ilog(PI / 4) + (L0 + A * A * A / 15) * 2 / PI + q * Fr(2, N)
    mS = -S + I(lo.lo, hi.hi); v = 4 / PI * iexp(mS)
    info(f"closed form about {v.lo / ONE:.6f} to {v.hi / ONE:.6f}, n p_n decreasing for n < {N}: {mono}")
    return mono and v.lo > iv(Fr(237550, 10**5)).lo and v.hi < iv(Fr(237551, 10**5)).lo

# ---------- claim 2: averaging over tiles, exact ----------
def claim2():
    rnd = random.Random(5); pr = (3, 5, 7); L = 6; M = 4
    B = [(i, j, k) for i in range(L) for j in range(L) for k in range(L)]; Bs = set(B); nB = len(B)
    sub = lambda u, v: tuple(a - b for a, b in zip(u, v)); add = lambda u, v: tuple(a + b for a, b in zip(u, v))
    val = lambda u: Fr(1) * Fr(3)**u[0] * Fr(5)**u[1] * Fr(7)**u[2]
    odd = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0), (1, 1, 0), (1, 0, 1)]     # 1 3 5 7 9 15 21
    def w(k, hs):                        # weight of the frequency k (dict label -> integer) for tiles h^-1 B, h in hs
        s = Fr(0)
        for h in hs:
            if all(add(r, h) in Bs for r in k):
                t = Fr(1)
                for c in k.values(): t *= max(Fr(0), 1 - Fr(abs(c), M))
                s += t
        return s / nB
    ok = w({(0, 0, 0): 1}, B) == 1 - Fr(1, M); worst = Fr(0)
    for n in odd:
        shifted = [sub(h, n) for h in B]; dev = Fr(len(set(shifted) ^ Bs), nB)
        ok &= dev <= Fr(2 * sum(n), L)
        for _ in range(60):
            k = {tuple(rnd.randint(-2, 2) for _ in pr): rnd.choice([-3, -2, -1, 1, 2, 3]) for _ in range(rnd.randint(1, 3))}
            kn = {add(r, n): c for r, c in k.items()}          # the same frequency seen from the base point x
            ok &= w(k, B) == w(kn, shifted)                    # identity (4.3)
            d = abs(w(k, B) - w(kn, B)); ok &= d <= dev; worst = max(worst, d)
    single = lambda r: 1 - Fr(1, M) if r in Bs else Fr(0)      # one tile only: the edge label n x may leave the tile
    neg = single((L, 0, 0)) == 0
    mn = min((np.array([(1 + .3 * np.log1p(n * x))**-2 * (1 - n / 4000) for n in range(1, 4000)]) @ np.cos(np.outer(np.arange(1, 4000), np.linspace(0, np.pi, 301)))).min() * 2 + 1 for x in (1., 2.7, 10.))
    info(f"tile weights exact for {len(odd)} odd integers, largest change {float(worst):.4f}. Smallest Fejer mean of the multiplier kernel {mn:.4f}")
    info(f"negative control: a single tile loses the edge coefficient: {neg}")
    return repair_test() and ok and neg and mn > 0

def repair_test():
    """Step 5 of proof.md Section 4: word distance, slowly varying cut-off, Poisson measure of small sets."""
    rnd = random.Random(9); J = 4; steps = (3, 5, 7, 9); E1 = [(Fr(3, 2), Fr(3, 2) + Fr(1, 500)), (Fr(4), Fr(4) + Fr(1, 200))]
    level = {Fr(1): 0}; front = [Fr(1)]
    for j in range(1, J + 1):
        new = []
        for r in front:
            for n in steps:
                for q in (r * n, r / n):
                    if q not in level: level[q] = j; new.append(q)
        front = new
    inE = lambda v: any(a < v < b for a, b in E1)
    def f(v): return Fr(min([J] + [l for r, l in level.items() if l < J and inE(v * r)]), J)
    ball = list(level); jump = Fr(0); seen = set(); ok = True
    for _ in range(400):
        a, b = rnd.choice(E1); v = (a + (b - a) * Fr(rnd.randint(1, 99), 100)) * rnd.choice(ball); fv = f(v); seen.add(fv)
        for n in steps: jump = max(jump, abs(f(n * v) - fv))
    ok &= jump <= Fr(1, J) and len(seen) == J + 1 and f(E1[0][0] + Fr(1, 1000)) == 0
    for _ in range(300):               # Poisson measure of a set of small logarithmic length
        c = np.sort(1 + np.random.default_rng(rnd.randint(0, 10**9)).exponential(rnd.choice([1e-3, .1, 2]), 8)); lo, hi = c[::2], c[1::2]
        t = np.log(hi / lo).sum(); ok &= (2 / np.pi) * (np.arccos(1 / hi) - np.arccos(1 / lo)).sum() <= (2 / np.pi) * np.arccos(np.exp(-t)) + 1e-12
    neg = max(abs(int(inE(v)) - int(inE(n * v))) for v in [(E1[0][0] + E1[0][1]) / 2] for n in steps) == 1
    info(f"repair function: largest change under one step {jump}, allowed 1/{J}, {len(level)} words. Negative control, a sharp cut changes by 1: {neg}")
    return ok and neg

# ---------- a smooth profile and real schedules ----------
def smoothstep(t):
    t = np.clip(t, 1e-9, 1 - 1e-9); f = np.exp(-1 / t); g = np.exp(-1 / (1 - t)); return f / (f + g)
class Profile:
    def __init__(s, sig=0.06, lo=1.09, hi=1.40, blaschke=False):
        C = json.load(open(os.path.join(HERE, "certificate.json"))); y = np.array([float(Fr(v)) for v in C["y"]]); a = np.array(C["a"]) / C["den"]; b = np.array(C["b"]) / C["den"]
        c = C["T"] / C["den"] * y[-1]; A0 = 3.0; n = 1 << 19; dz = 0.01; z = (np.arange(n) - n // 2) * dz; yy = np.sqrt(1 + z * z)
        i = np.clip(np.searchsorted(y, yy, side="right") - 1, 0, len(a) - 1); tail = yy >= y[-1]
        ur = np.where(tail, np.log(c / yy), np.log((a + b)[i])) - np.log(c / np.hypot(A0, z)); fr = np.where(tail, 0, (b / (a + b))[i])
        fq = 2 * np.pi * np.fft.fftfreq(n, dz); ga = np.exp(-(fq * sig)**2 / 2)
        uh = np.fft.fft(np.fft.ifftshift(ur)) * ga; fr = np.fft.fftshift(np.fft.ifft(np.fft.fft(np.fft.ifftshift(fr)) * ga).real)
        uh[fq > 0] = 0; uh[fq < 0] *= 2; U = np.fft.fftshift(np.fft.ifft(uh))
        ref = c / (A0 + 1j * z); phi = ref * np.exp(U)
        if blaschke: phi = phi * (z + 2j) / (z - 2j) * -1        # inner factor with a zero at z = -2i
        kr = np.fft.ifftshift(phi - ref)
        kr = np.fft.ifft(kr) * n * dz / (2 * np.pi); dv = 2 * np.pi / (n * dz)
        s.v = np.arange(n // 2) * dv; s.dv = dv; s.imag = np.abs(kr.imag).max()
        s.neg = np.abs(kr[-(n // 4):]).max(); s.k = kr.real[:n // 2] + c * np.exp(-A0 * s.v); s.k[0] = kr.real[0] + c
        m = np.abs(z) < 400; s.spl = CubicSpline(z[m], phi[m]); s.frs = CubicSpline(z[m], fr[m]); s.c = c; s.lo, s.hi = lo, hi
        s.phi_mi = (s.trap(s.k * np.exp(-s.v))); s.sig = sig
    def trap(s, f): return (f.sum() - f[0] / 2) * s.dv
    def phi(s, z): return np.where(z < 390, s.spl(np.minimum(z, 390)), s.c / (3 + 1j * z))
    def amp(s, y):                        # plain part and corrected part of the amplitude
        z = np.sqrt(np.maximum(y * y - 1, 0)); w = np.abs(s.phi(z)); f = np.where(z < 390, s.frs(np.minimum(z, 390)), 0) * smoothstep((y - s.lo) / (s.hi - s.lo)) * (y < 14)
        f = np.clip(f, 0, 1); return w * (1 - f), w * f
    def h(s, y, tau):                     # extra term B(y/3)/2 cos(phase of the label 1/3)
        q = y / 3; ok = q > 1.0001; q = np.where(ok, q, 2.); z = np.sqrt(q * q - 1); p = s.phi(z)
        return np.where(ok, s.amp(q)[1] / 2 * np.real(np.exp(1j * tau * z) * p / np.abs(p)), 0)
    def H(s, y, tau): z = np.sqrt(np.maximum(y * y - 1, 0)); return np.real(np.exp(1j * tau * z) * s.phi(z)) + s.h(y, tau)
    def limit_cost(s, nmax=1201):         # sup over x of the phase-free bound, for this smooth profile
        x = np.r_[np.linspace(1, 6, 2001), np.linspace(6, 60, 500)]; t = np.zeros_like(x)
        for n in range(1, nmax + 1, 2):
            A, B = s.amp(n * x); t += (A + .8660255 * B) / n
            if n % 3: q = n * x / 3; t += np.where(q > 1, s.amp(np.maximum(q, 1))[1], 0) / (2 * n)
        return 4 / np.pi * (t.max() + s.c / (2 * nmax))
def spectrum(s, tau):
    dz = min(0.02, 0.5 / tau); n = 1 << int(np.ceil(np.log2(120 / dz))); z = (np.arange(n) - n // 2) * dz
    hh = np.fft.fft(np.fft.ifftshift(s.h(np.sqrt(1 + z * z), tau))).real * dz; f = 2 * np.pi * np.arange(n // 2) / (n * dz)
    return f, hh[:n // 2] / np.pi        # h(z) = int_0^inf a(v) cos(vz) dv
def lg1(x): return np.log(i1e(np.maximum(x, 1e-9)) / np.maximum(x, 1e-9)) + x
def density_ratio(s, tau, ws, f, a):
    out = []; vv = s.v; cut = 0.97 * tau
    for w in ws:
        m = vv < tau - w; v = vv[m]; L = lg1(np.sqrt(tau * tau - w * w)) + np.log(tau / 2)
        r = np.exp(lg1(np.sqrt(np.maximum((tau - v)**2 - w * w, 0))) + np.log((tau - v) / 2) - L)
        d = s.trap(s.k[m] * r) + .5 * np.interp(tau - w, vv, s.k) * np.exp(-L)
        j = (f > w) & (f < cut)
        if j.any(): d += (a[j] * np.exp(lg1(np.sqrt(f[j]**2 - w * w)) + np.log(f[j] / 2) - L)).sum() * (f[1] - f[0]) + .5 * np.interp(w, f, a) * np.exp(-L)
        lam = tau / math.sqrt(tau * tau - w * w); out.append(d * lam)     # scaled so that both ends stay of order one
    return np.array(out)
def claim3(S):
    ok = True; mp.mp.dps = 30
    for v, x in ((5, 1.3), (12, 2.1), (3, 0.4)):
        lhs = mp.cos(v * mp.sqrt(mp.mpc(x)**2 - 1)).real
        rhs = mp.cos(x * v) + mp.quad(lambda w: mp.cos(x * w) * v / 2 * mp.besseli(1, mp.sqrt(v * v - w * w)) / mp.sqrt(v * v - w * w), [-v, 0, v])
        ok &= abs(lhs - rhs) < 1e-12
    info(f"kernel identity (5.1) holds at 3 points: {bool(ok)}. phi(-i) = {S.phi_mi:.6f}, support of k on v >= 0 up to {S.neg:.1e}")
    ok &= S.neg < 1e-4; lim = S.limit_cost() / S.phi_mi; info(f"phase-free bound of this smooth profile: {lim:.4f}")
    rng = np.random.default_rng(3); th = np.linspace(0, np.pi / 2, 181); ns = np.arange(1, 1202, 2); SN = np.sin(np.outer(ns, th)) / ns[:, None]
    for tau in (150., 237.3, 400.):
        f, a = spectrum(S, tau); out = np.abs(a[f > .97 * tau]).sum() * (f[1] - f[0])
        ws = tau * np.r_[np.linspace(0, .99, 60), 1 - np.geomspace(1e-2, 1e-6, 25)]; d = density_ratio(S, tau, ws, f, a)
        x = np.r_[1., rng.uniform(1, 1.1, 1500), rng.uniform(1.1, 5, 2500), rng.uniform(5, 40, 300)]
        H = np.array([S.H(n * x, tau) for n in ns]); pk = 4 / np.pi * np.abs(H.T @ SN).max() / S.phi_mi
        good = out < 1e-3 and d.min() > 0 and pk < lim + .01; ok &= good
        info(f"tau={tau}: spectral mass beyond the window {out:.1e}, smallest scaled density {d.min():.4f}, sampled peak {pk:.4f} <= {lim:.4f}: {good}")
    X = Profile(blaschke=True); f, a = spectrum(S, 150.); d = density_ratio(X, 150., 150 * np.linspace(0, .99, 60), f, 0 * a)
    neg1 = d.min() < 0 < d.max(); Z = Profile(lo=1.0005, hi=1.002); f, a = spectrum(Z, 400.); o2 = np.abs(a[f > 400.]).sum() * (f[1] - f[0]); neg2 = o2 > 1e-2
    info(f"negative controls: an inner factor makes the density change sign: {neg1}. A correction outside (A1) leaves the window ({o2:.1e}): {neg2}")
    return ok and neg1 and neg2

# ---------- claim 1: consistency of the model and of the limit extraction ----------
def rotation_test():
    """Label rotation keeps the residual, including base points where some labels r x < 1 are absent."""
    rnd = random.Random(4); labs = [Fr(1), Fr(1, 3), Fr(5, 3), Fr(1, 5), Fr(3), Fr(7, 5)]; ks = [{l: rnd.choice([-2, -1, 1, 2]) for l in rnd.sample(labs, 2)} for _ in range(8)] + [{Fr(1): 1}]
    beta = lambda v: math.sin(2.7 * float(v)) + float(v)**.5; amp = lambda i, v: math.cos(1.3 * i + float(v)) / (1 + float(v))
    def term(i, k, n, x, ang, rot):    # frequency k of the function at the point n x, label r there is label n r at x
        if any(r * n * x < 1 for r in k): return 0.
        return amp(i, n * x) * math.cos(sum(c * (ang[n * r] + (beta(r * n * x) if rot else 0)) for r, c in k.items()))
    worst = 0; absent = 0; wrong = 0
    for _ in range(40):
        x = 1 + Fr(rnd.randint(1, 400), 100); keys = {n * r for n in range(1, 16, 2) for r in labs}; ang = {l: rnd.uniform(0, 6.28) for l in keys}
        shifted = {l: a + (beta(l * x) if l * x >= 1 else 0) for l, a in ang.items()}; bad = {l: a + beta(x) for l, a in ang.items()}; th = rnd.uniform(0, 3.14)
        P = lambda an, rot: sum(term(i, k, n, x, an, rot) * math.sin(n * th) / n for n in range(1, 16, 2) for i, k in enumerate(ks))
        absent += any(l * x < 1 for l in keys); worst = max(worst, abs(P(ang, True) - P(shifted, False))); wrong = max(wrong, abs(P(ang, True) - P(bad, False)))
    info(f"label rotation: residual unchanged up to {worst:.1e} at 40 base points, {absent} of them with absent labels. Negative control, one common shift fails by {wrong:.2f}")
    return worst < 1e-11 and absent > 10 and wrong > .01
def claim1(S):
    rng = np.random.default_rng(8); ok = True; D = 3.0; u = rng.uniform(0, D, 6); u = np.r_[u, D - u]; m = rng.dirichlet(np.ones(6)) / 2; m = np.r_[m, m]
    ns = np.arange(1, 400001, 2); err = 0
    for T in (0.37, 0.81, 1.0):
        for b in rng.uniform(D, D + 2 * T, 3):
            direct = (m * (-1.)**np.floor((b - u) / T)).sum(); w = np.pi * (u - D / 2)
            F = sum(mm * np.cos(ns / T * ww) for mm, ww in zip(m, w)); four = 4 / np.pi * (F / ns * np.sin(ns * np.pi * (b - D / 2) / T)).sum(); err = max(err, abs(direct - four))
    ok &= err < 2e-3; info(f"square-wave definition against the Fourier form: largest difference {err:.1e}")
    tau = 4.0e4; z = np.linspace(3.6, 4.4, 4000001); y = np.sqrt(1 + z * z); a = np.sin(np.pi * (z - 3.6) / .8)**4; a /= a.sum(); H = S.H(y, tau)
    lab = lambda r: np.sqrt(r * r * y * y - 1); ph = np.array
    p1 = S.phi(z); q = y / 3; zq = np.sqrt(q * q - 1); pq = S.phi(zq); c13 = S.amp(q)[1] / 4 * pq / np.abs(pq)
    tests = {"1": (lab(1.), p1 / 2), "1/3": (lab(1 / 3), c13), "3": (lab(3.), 0), "5/3": (lab(5 / 3), 0), "1 and 1/3 (sum)": (lab(1.) + lab(1 / 3), 0), "1 minus 3": (lab(1.) - lab(3.), 0)}
    worst = 0
    for name, (ph, c) in tests.items():
        e = abs((a * H * np.exp(-1j * tau * ph)).sum() - (a * c).sum()); worst = max(worst, e)
    ok &= worst < 5e-3; info(f"phase coefficients recovered from a schedule at tau = {tau:.0f}: largest error {worst:.1e} over {len(tests)} frequencies")
    wrong = abs((a * H * np.exp(-1j * tau * lab(1 / 3))).sum()); neg = wrong > .02
    info(f"negative control: assuming no correlation at label 1/3 is wrong by {wrong:.3f}: {neg}")
    return rotation_test() and ok and neg

if __name__ == "__main__":
    ok, wid = test_intervals(); info(f"interval functions against mpmath with 60 digits: {ok}, largest width {wid:.1e}")
    S = Profile()
    claim(1, claim1(S), "tests of ingredients only: model, phase recovery, label rotation. Existence of the limit rests on the written proof, proof.md Sections 1 to 5")
    claim(2, claim2(), "tests of ingredients only: tile weights, multiplier, repair function. The reduction rests on the written proof, proof.md Section 4")
    claim(3, claim3(S), "tests of ingredients only: schedules at three durations. The construction rests on the written proof, proof.md Section 5")
    claim(4, ok and claim4(), "rigorous: value of the limit problem < 2.153. With Theorem 1 of proof.md this gives limit < 2.153")
    claim(5, ok and claim5(), "rigorous: closed form lies in (2.37550, 2.37551), above the bound of claim 4")
    print(f"time {time.time() - T0:.0f} s"); sys.exit(0 if len(RES) == 5 and all(RES.values()) else 1)
