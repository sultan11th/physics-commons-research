#!/usr/bin/env python3
"""Checks for the uniform second-order edge law of the discrete ring inversion.
Run: python3 -I verify.py   (numpy, scipy, mpmath, one core, a few minutes at most)
The solves of the original linear system share no code or formula with the proof."""
import os, sys, time
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")
from fractions import Fraction as Fr
import numpy as np, mpmath as mp
from scipy.linalg import solve
mp.mp.dps = 30
pi = np.pi
OK = {}
T0 = time.time()

def note(*a): print("   ", *a, flush=True)
def claim(k, good, text):
    OK[k] = bool(good)
    print("CLAIM %d: %s  %s  [%.0f s]" % (k, "PASS" if good else "FAIL", text, time.time() - T0), flush=True)

# ---------- the constant Lambda and the function B ----------
def lam_enclosure(K=20000):
    """Interval for log(8 pi)+gamma-1+sum log(1+1/k)/(2k+1), outward rounded."""
    iv = mp.iv; iv.dps = 25
    one = iv.mpf(1)
    # gamma: H_m - log m - 1/(2m) + 1/(12m^2) - 1/(120 m^4) < gamma < the same without the last term
    m = 1000
    h = iv.mpf(0)
    for k in range(1, m + 1): h += one / k
    base = h - iv.log(iv.mpf(m)) - one / (2 * m) + one / (12 * m * m)
    low = base - one / (120 * iv.mpf(m)**4)
    gam = iv.mpf([low.a, base.b])
    s = iv.mpf(0)
    for k in range(1, K + 1): s += iv.log(one + one / k) / (2 * k + 1)
    # tail: 2/(2k+1) <= log(1+1/k) <= 1/sqrt(k(k+1)), so terms lie in [ (1/2)(k+1/2)^-2 , (1/2)/(k(k+1)) ],
    # because 1/((2k+1) sqrt(k(k+1))) <= 1/(2k(k+1)); and (k+1/2)^-2 >= 1/((k+1/2)(k+3/2)) telescopes
    lo = one / (2 * K + 3); hi = one / (2 * K + 2)
    tail = iv.mpf([lo.a, hi.b])
    return iv.log(8 * iv.pi) + gam - 1 + s + tail

A = lambda d: 2 * np.arcsin(np.sqrt(d)) / (pi**3 * np.sqrt(d))
def B(d, lam):
    return A(d) * (lam - np.log(d)) - 2 / pi**3 * np.sqrt(1 - d) * np.log((1 - d) / d)
def Cfun(d):
    """C(d) from the power series of sqrt(1-dt), exact Beta integrals (|d|<=1/2)."""
    s, c, k = 0.0, 1.0, 0
    while k < 80:
        s += c * d**k / (k + 1.5); c *= (k - 0.5) / (k + 1); k += 1
    return 2 / pi * s
def tri(p): return -0.5 * (-1.0)**np.floor(p) * np.abs(p - np.round(p))

# ---------- direct solves of the stated system ----------
def dual_left(N):
    """left half of u, H u = 1, by the odd reduction"""
    n = N // 2; j = np.arange(n, dtype=float)
    a = j[:, None] - j[None, :]; np.fill_diagonal(a, np.inf)
    M = 1 / a - 1 / (j[:, None] + j[None, :] - (N - 1.0))
    return solve(M, np.ones(n), overwrite_a=True, check_finite=False)
def R_of(u, N, p):
    t = np.arange(N // 2) + 0.5; d = p / N
    S = 2 / (np.sqrt(N) * p**1.5) * np.dot(np.maximum(p - t, 0), u)
    return p * (S - Cfun(d)) - A(d) * np.log(p)
def exact_sum(N, d):
    """sum rho_j of the stated system, Gauss elimination over the rationals"""
    pos = lambda z: z if z > 0 else Fr(0)
    x = [Fr(2 * j + 1, 2 * N) for j in range(N)]
    M = [[Fr(0) if j == k else Fr(1, j - k) for k in range(N)] + [(pos(x[j] - 1 + d) - pos(d - x[j])) / d**2] for j in range(N)]
    for c in range(N):
        r = next(i for i in range(c, N) if M[i][c] != 0); M[c], M[r] = M[r], M[c]
        iv = 1 / M[c][c]; M[c] = [v * iv for v in M[c]]
        for i in range(N):
            if i != c and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return sum(M[i][N] for i in range(N))

# ---------- half-line solution ----------
def d_coeffs(J):
    """d_m = (1/m) int_0^inf e^{-m l}/(pi^2+l^2) dl = (-1)^m (pi/2 - Si(pi m))/(pi m)"""
    f = np.empty(J)
    for m in range(1, J + 1):
        x = pi * m
        if m <= 12: f[m - 1] = float((-1)**m * (mp.pi / 2 - mp.si(mp.pi * m)))
        else:
            s, t = 0.0, 1 / x
            for k in range(12): s += t; t *= -(2 * k + 1) * (2 * k + 2) / x**2
            f[m - 1] = s
    return f / (pi * np.arange(1, J + 1))
def W_coeffs(J):
    d = d_coeffs(J)
    D0 = -(1 / mp.pi) * mp.quad(lambda l: mp.atan(l / mp.pi) / mp.expm1(l), [0, 1, 5, 20, 80])
    W = np.empty(J); W[0] = float(mp.exp(-D0) / mp.sqrt(mp.pi))
    i = np.arange(J); g = 0.5 - (-1.0)**i - (i + 1) * d
    for k in range(1, J): W[k] = np.dot(g[:k], W[k - 1::-1]) / k
    return W
def Sfun(t, lam): return (t**-0.5 - t**-1.5 * (lam + np.log(t)) / (2 * pi**2)) / (2 * pi)
def trial(N, W, lam):
    j = np.arange(N); t = j + 0.5; x = t / N; r = np.sqrt(x * (1 - x)); alt = (-1.0)**j
    c = -(lam + np.log(N)) / (2 * pi**2)
    Ws = W[:N] - 0.5 * alt
    U = -(x - 0.5) / (pi * r) + (np.log((1 - x) / x) / (4 * pi**3) - c / pi * (x - 0.5)) / r**3 / N
    return np.sqrt(N) * (Ws - Ws[::-1] + 0.5 * alt) + U - np.sqrt(N) * (Sfun(t, lam) - Sfun(N - t, lam))
def H_apply_left(v):
    N = len(v); n = N // 2
    a = np.arange(n, dtype=float)[:, None] - np.arange(N)[None, :]; a[np.arange(n), np.arange(n)] = np.inf
    return (1 / a) @ v

def main():
    E = lam_enclosure(); lam = float(E.mid)
    # ---- claim 1: main theorem against direct solves ----
    good = True
    for N in (4, 6, 8, 10):
        for d in (Fr(1, 2), Fr(1, 3), Fr(3, 10), Fr(5, 2 * N)):
            if d > Fr(1, 2): continue
            s = exact_sum(N, d); p = float(N * d)
            lhs = float(s) * np.sqrt(float(d)) / N
            rhs = 2 / (np.sqrt(N) * p**1.5) * np.dot(np.maximum(p - np.arange(N // 2) - 0.5, 0), dual_left(N))
            good &= abs(lhs - rhs) < 1e-12 * max(1, abs(lhs))
    note("rational elimination of the stated system agrees with the one-solve formula:", good)
    US = {N: dual_left(N) for N in (256, 512, 1024, 2048, 4096, 8192, 16384)}
    rng = np.random.default_rng(9978)
    samples = []
    for N, u in US.items():
        ps = list(np.exp(rng.uniform(np.log(4), np.log(N / 2), 250))) + [N * d for d in (.5, .4, .3, .2, .1, .05)]
        ps += [k + 0.5 for k in range(4, min(N // 2, 200), 7)] + [float(k) for k in range(4, min(N // 2, 200), 7)]
        samples += [(N, p, R_of(u, N, p)) for p in ps if 4 <= p <= N / 2]
    Ns, P, R = (np.array(z) for z in zip(*samples)); D = P / Ns
    def worst(Bvals):
        e = np.abs(R - Bvals); return max(e * np.sqrt(P)), max(e[P > 1000])
    w = worst(B(D, lam)); note("samples %d, sup |remainder-B| sqrt(p) = %.4f, sup over p>1000 = %.5f" % (len(P), *w))
    test = lambda z: z[0] < 0.30 and z[1] < 0.009
    bad1 = worst(B(D, lam + 0.1)); bad2 = worst(A(D) * (lam - np.log(D)) - 2 / pi**3 * np.log((1 - D) / D))
    bad3 = worst(B(D, lam) * 0 + B(1e-12, lam))
    note("negative controls (must be rejected): Lambda+0.1 -> %.3f %.4f, missing sqrt(1-d) -> %.3f %.4f, constant B(0) -> %.3f %.4f" % (*bad1, *bad2, *bad3))
    claim(1, good and test(w) and not test(bad1) and not test(bad2) and not test(bad3),
          "p[S_N-C]-A log p = B + o(1): direct solves up to N=16384, integral and nonintegral p")
    # ---- claim 2: constant ----
    a = lambda v: mp.atan(mp.log1p(v) / mp.pi)
    with mp.workdps(60):   # extra digits: the integrand on (0,1] has a cancellation at 0
        I1 = mp.quad(lambda v: (a(v) - v / mp.pi) / v**2, [0, .1, .4, 1], method='gauss-legendre')
    I = I1 + mp.quad(lambda l: mp.atan(l / mp.pi) * mp.exp(l) / mp.expm1(l)**2, [mp.log(2), 2, 5, 20, 80])
    lam2 = mp.pi**2 / 4 + mp.pi * I - mp.digamma(1.5)
    iv = mp.iv; B0 = 2 * E / iv.pi**3
    B12 = (E + iv.log(iv.mpf(2))) / (iv.pi**2 * iv.sqrt(iv.mpf(2)))   # A(1/2)=1/(sqrt2 pi^2), second term vanishes
    note("Lambda in", E); note("B(0) in", B0); note("B(1/2) in", B12); note("Lambda from the integral definition", mp.nstr(lam2, 20))
    ref = mp.log(8 * mp.pi) + mp.euler - 1 + mp.nsum(lambda k: mp.log(1 + 1 / k) / (2 * k + 1), [1, mp.inf])
    note("series summed to 30 digits by extrapolation", mp.nstr(ref, 20)); inside = E.a < ref < E.b
    g2 = inside and (mp.mpf('3.279200879') < E.a and E.b < mp.mpf('3.279200882') and mp.mpf('0.21151851') < B0.a and B0.b < mp.mpf('0.21151853')
          and mp.mpf('0.28459846') < B12.a and B12.b < mp.mpf('0.28459847') and E.a < lam2 < E.b and abs(lam2 - ref) < mp.mpf(10)**-18
          and abs(B(0.5, lam) - float(B12.mid)) < 1e-12)
    cont = [abs(B(10.0**-k, lam) - B0.mid) for k in (2, 4, 6, 8)]
    g2 &= all(x > y for x, y in zip(cont, cont[1:])) and cont[-1] < 1e-7
    claim(2, g2, "series for Lambda equals its integral definition, enclosures of B(0) and B(1/2), continuity at 0")
    # ---- claim 3: half-line solution ----
    J = 16384; W = W_coeffs(J); j = np.arange(J); t = j + 0.5
    res = []
    for jj in (0, 1, 2, 7, 30):
        k = j[j != jj]; s = np.cumsum(W[k] / (jj - k))
        T = float(J); tail = -(2 * T**-0.5 - (lam * 2 / 3 * T**-1.5 + (2 / 3 * np.log(T) + 4 / 9) * T**-1.5) / (2 * pi**2) + (jj + .5) * 2 / 3 * T**-1.5) / (2 * pi)
        res.append(abs((s[-1] + s[-2]) / 2 + tail))
    err = np.abs(W - 0.5 * (-1.0)**j - Sfun(t, lam)) * t**2.5 / np.log(2 + t)**2
    err2 = np.abs(W - 0.5 * (-1.0)**j - Sfun(t, lam + 0.05)) * t**2.5 / np.log(2 + t)**2
    ints = np.arange(1, 3000)
    cW, cT = np.concatenate([[0], np.cumsum(W)]), np.concatenate([[0], np.cumsum(W * t)])
    def Pf(p): return ((4 / 3) * p**1.5 + 2 / pi**2 * np.sqrt(p) * (lam + np.log(p))) / (2 * pi)
    eQ = np.abs(ints * cW[ints] - cT[ints] - Pf(ints)) * np.sqrt(ints) / np.log(2 + ints)**2
    note("half-line equation residuals", " ".join("%.1e" % r for r in res), " asymptotic error ratio sup %.4f (control %.1f)" % (err.max(), err2.max()), " ramp-sum ratio sup %.4f" % eQ.max())
    claim(3, max(res) < 2e-6 and err.max() < 0.02 and err2.max() > 5 * err.max() and eQ.max() < 0.1, "explicit half-line solution, its expansion and its ramp sums")
    note("claims 4 to 6 are numerical tests of bounds that are proved in proof.md, whose error constants are not computed")
    # ---- claim 4: stability ----
    r1 = []; e4 = 0
    mp.mp.dps = 20
    for l in range(3):
        for r in range(3):
            q = mp.quad(lambda f: (2 / mp.pi) * (mp.pi / 2 - f) * 4 * mp.sin((2 * l + 1) * f) * mp.cos((2 * r + 1) * f), [0, mp.pi / 4, mp.pi / 2])
            e4 = max(e4, abs(q - (mp.mpf(1) / (r + l + 1) + (mp.mpf(1) / (l - r) if l != r else 0))))
    mp.mp.dps = 30
    for N in (16, 64, 256, 1024, 2048):
        n = N // 2; jj = np.arange(n, dtype=float); a_ = jj[:, None] - jj[None, :]; np.fill_diagonal(a_, np.inf)
        M = 1 / a_ - 1 / (jj[:, None] + jj[None, :] - (N - 1.0))
        ps = np.unique(np.concatenate([np.linspace(1, n, 12), [1.5, 2.5, n - .5]]))
        hh = np.maximum(ps[None, :] - jj[:, None] - 0.5, 0)
        y = solve(M.T, hh)                       # sum h_j v_j = y.(Hv), so max|y| is the best l1 constant
        best = 2 / np.sqrt(N * ps) * np.abs(y).max(axis=0)
        r1.append((best / np.sqrt(ps * np.log(2 * ps) / N * np.log(np.e * N))).max())
    note("moment identity error %.1e, best stability constants for N=16..2048:" % e4, " ".join("%.3f" % x for x in r1))
    claim(4, e4 < 1e-15 and max(r1) < 1.5 and r1[-1] <= r1[0], "stability of the mass functional: |L_p(v)| <= C sqrt(p log(2p) log(eN)/N) ||Hv||_1")
    # ---- claim 5: residual of the explicit trial vector ----
    rat = []; ratbad = []
    for N in (64, 256, 1024, 4096):
        for l_, out in ((lam, rat), (lam + 20, ratbad)):
            q = H_apply_left(trial(N, W, l_)) - 1; out.append(np.abs(q).sum() * np.sqrt(N) / np.log(np.e * N)**2)
    note("||H ut - 1||_1 sqrt(N)/log(eN)^2:", " ".join("%.4f" % x for x in rat), " control with a wrong constant:", " ".join("%.4f" % x for x in ratbad))
    claim(5, max(rat) < 0.05 and ratbad[-1] > 0.05 and rat[-1] < rat[0] and ratbad[-1] > ratbad[0], "explicit trial vector solves the system up to an l1 error C log(eN)^2/sqrt(N)")
    # ---- claim 6: refined remainder ----
    e = R - B(D, lam); L = np.log(np.e * Ns)
    bound = np.log(2 * P)**2 / P + np.sqrt(P) * L**3 / Ns
    r6 = np.max(np.abs(e - tri(P) / np.sqrt(P)) / bound); r6b = np.max(np.abs(e) / bound)
    N = 8192; amp = [np.sqrt(k + s) * (R_of(US[N], N, k + s) - B((k + s) / N, lam)) for k in (40, 60, 80) for s in (0, .5, 1, 1.5)]
    note("sup |rem-B-tri/sqrt(p)|/bound = %.4f (without tri: %.4f)" % (r6, r6b)); note("sqrt(p)(rem-B) at p=k+0,1/2,1,3/2:", " ".join("%.3f" % x for x in amp))
    sw = all(abs(amp[i + 1] + .25) < .05 and abs(amp[i + 3] - .25) < .05 and abs(amp[i]) < .05 and abs(amp[i + 2]) < .05 for i in (0, 4, 8))
    claim(6, r6 < 0.05 and r6b > r6 and sw, "remainder = tri(p)/sqrt(p) + O(log(2p)^2/p + sqrt(p) log(eN)^3/N), rate p^{-1/2} is sharp")
    allok = len(OK) == 6 and all(OK.values())
    print("ALL CLAIMS PASS" if allok else "SOME CLAIM FAILED"); return 0 if allok else 1
if __name__ == "__main__":
    sys.exit(main())
