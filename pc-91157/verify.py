"""Checks for the claims in README.md. Run: python3 -I verify.py   (needs mpmath, numpy)
Claims 4 and 5 are proved in proof.md, and the program tests their lemmas.
Exact parts use fractions, constants of the proof use mpmath interval arithmetic, the rest is a high precision test."""
import sys, time, random
from fractions import Fraction as F
import mpmath as mp
import numpy as np
from mpmath import iv
mp.mp.dps = 50; iv.dps = 40
T0 = time.time(); random.seed(1); results = {}; bad = []

def check(claim, name, ok):
    ok = bool(ok); results.setdefault(claim, []).append(ok)
    if not ok: bad.append((claim, name))
    print(f"  [{claim}] {'ok  ' if ok else 'FAIL'} {name}", flush=True)
I = iv.mpf
def Q(a, b=1): return I(a) / I(b)

# ---------------------------------------------------------------- construction
def sigma(M):
    out = []
    for j in range(1, M + 1):
        p = F(1)
        for i in range(1, M + 1):
            if i != j: p *= F(i**4, i**4 - j**4)
        out.append(p)
    return out
def rhos(M, shift=None):
    """atoms of the positive and negative part. shift = optional perturbation of one node (negative control)."""
    lam = [4 + 4 * mp.log(mp.mpf(M) / j) for j in range(1, M + 1)]
    L = 4 + 4 * mp.log(M); s = 1 / (95 * L * L); at = []
    if shift: lam[0] += shift
    for sg, l in zip(sigma(M), lam):
        x = s * mp.mpf(sg.numerator) / sg.denominator
        at += [(x, l), (-2 * x, l + L), (x, l + 2 * L)]
    return L, s, [(w, l) for w, l in at if w > 0], [(-w, l) for w, l in at if w < 0]
def Chat(rho):
    r0 = mp.fsum(w for w, l in rho); r1 = mp.fsum(w * l for w, l in rho)
    al = 1 + r0; be = al - r1
    f = lambda z: (al * z + be) / (z * z + z + 1) - mp.fsum(w / (z + l) for w, l in rho)
    df = lambda z: al / (z*z + z + 1) - (al*z + be) * (2*z + 1) / (z*z + z + 1)**2 + mp.fsum(w / (z + l)**2 for w, l in rho)
    return f, df, 1 + r0 - r1 + mp.fsum(w * l * l for w, l in rho)
def kernel(rho):
    """weights and rates of K from sign changes of Chat, one per interval between consecutive poles."""
    f, df, K0 = Chat(rho); ls = sorted(l for w, l in rho)
    ivs = [(-ls[0], mp.mpf(0))] + [(-ls[k+1], -ls[k]) for k in range(len(ls)-1)] + [(-ls[-1] - 50, -ls[-1])]
    ker = []; signs = True; eps = mp.mpf(10)**(-46)
    for lo, hi in ivs:
        a, c = lo + eps * (lo != ivs[-1][0]), hi - eps * (hi != 0)
        signs &= f(a) < 0 < f(c)
        for _ in range(170):
            m = (a + c) / 2
            if f(m) < 0: a = m
            else: c = m
        ker.append((1 / df((a + c) / 2), -(a + c) / 2))
    return ker, K0, 1 / f(mp.mpf(0)), signs
def l2(d): return mp.sqrt(mp.fsum(a * b / (l + m) for a, l in d for b, m in d))
def cov_from_kernel(ker, nmax):
    """C_K(0..nmax) from K alone, by the exponential of the Markov embedding y_k' = C - kappa_k y_k, C' = -sum w_k y_k."""
    n = len(ker) + 1; A = mp.zeros(n)
    for k, (w, l) in enumerate(ker): A[0, k+1] = -w; A[k+1, 0] = 1; A[k+1, k+1] = -l
    E = mp.expm(A, method='taylor'); v = mp.zeros(n, 1); v[0] = 1; out = [v[0]]
    for _ in range(nmax): v = E * v; out.append(v[0])
    return out

print("Claim 1: the pair of kernels")
ok = True
for M in range(1, 41):
    s = sigma(M)
    ok &= sum(s) == 1 and all(sum(x * F(j)**(4*n) for j, x in enumerate(s, 1)) == 0 for n in range(1, M))
    ok &= 1 <= s[0] <= F(112, 100) and all(abs(x) <= F(8, 5) / 2**j for j, x in enumerate(s, 1) if j >= 2)
check(1, "Lemma 1 in exact rationals for M = 1..40", ok)
pairs = {}
for M in (1, 2, 3, 4, 6, 9, 13):
    L, s, rp, rm = rhos(M); (k1, K1_0, g1, s1), (k0, K0_0, g0, s0) = kernel(rp), kernel(rm); pairs[M] = (L, s, rp, rm, k1, k0)
    r2 = [mp.fsum(w * l * l for w, l in r) for r in (rp, rm)]
    ok = s1 and s0 and max(r2) <= mp.mpf(1)/5 and all(w > 0 and l > mp.mpf('0.94') for w, l in k1 + k0)
    ok &= all(abs(mp.fsum(w for w, l in k) - K) < mp.mpf(10)**-30 and K <= mp.mpf('1.2125') for k, K in ((k1, K1_0), (k0, K0_0)))
    ok &= all(abs(mp.fsum(w / l for w, l in k) - g) < mp.mpf(10)**-30 and mp.mpf('0.98') < g < mp.mpf('1.06') for k, g in ((k1, g1), (k0, g0)))
    ok &= max((1 + mp.mpf(i)/25)**2 * mp.fsum(w * mp.exp(-l * i / 25) for w, l in k) for k in (k1, k0) for i in range(0, 300, 3)) < 2
    check(1, f"M = {M}: sign pattern, positive weights, K(0), friction, envelope", ok)
for M in (1, 2, 3, 4):
    L, s, rp, rm, k1, k0 = pairs[M]; c1, c0 = cov_from_kernel(k1, 7), cov_from_kernel(k0, 7)
    G = lambda t: mp.fsum(mp.mpf(x.numerator)/x.denominator * mp.exp(-t*(4 + 4*mp.log(mp.mpf(M)/j))) for j, x in enumerate(sigma(M), 1))
    e = [a - b for a, b in zip(c1, c0)]
    ok = all(abs(e[n] + s * G(n) * (1 - mp.exp(-L*n))**2) < mp.mpf(10)**-30 for n in range(8))
    ok &= all(abs(e[n]) < mp.mpf(10)**-30 for n in range(M)) and all(abs(e[n]) <= 2 * s * mp.exp(-4*n) for n in range(M, 8)) and abs(e[M]) > mp.mpf(10)**-25
    check(1, f"M = {M}: autocorrelations recomputed from the kernels agree at lags 0..{M-1}, e({M}) = {mp.nstr(e[M],3)}", ok)
lag1 = lambda r: mp.fsum(w*mp.exp(-l) for w, l in r[2]) - mp.fsum(w*mp.exp(-l) for w, l in r[3])
good, moved = abs(lag1(rhos(4))), abs(lag1(rhos(4, shift=mp.mpf('0.01'))))
check(1, f"negative control: moving the first node by 0.01 changes |e(1)| from {mp.nstr(good,2)} to {mp.nstr(moved,3)}", moved > mp.mpf(10)**40 * good)

print("Claim 2: explicit lower bound")
pi = iv.pi
check(2, "Lemma 2 constants (K(0), friction, positivity on [-0.94,0], envelope)",
      1 + F(1,80) + F(1,5) == F(12125,10000) and 1 - F(1,20) - F(1,320) > F(9468,10000) and F(1,80) / F(306,100) < F(41,10000)
      and F(6,100) - F(1,20) == F(1,100) and F(98,100) < 1 / (1 + F(1,80)) and 1 / F(9468,10000) < F(106,100)
      and (Q(12125,10000) * 4 / Q(94,100)**2 * iv.exp(Q(94,100) - 2)).b < 1.91)
check(2, "Lemma 2 spectral constant", (2 * (Q(95,100) / (1 - pi**2 + pi**4) - Q(1,320))).a > 0.0152)
check(2, "Lemma 4 constant", (iv.sqrt(I(20)) * 100 / 95 * (1 - Q(8,5) * (iv.exp(Q(3,10)*iv.log(I(2))) - 1)) / 858).a >= 0.00345)
s2 = 8 / (1 - iv.exp(I(-8))) / I(1520)**2; fro = iv.sqrt(s2) / Q(152,10000)
tv = iv.sqrt(fro**2 / 4)
check(2, "Section 4 constants (relative perturbation below 1/2, total variation below 0.062)", fro.b < 0.5 and tv.b < 0.062)
check(2, "final constants 0.0016 and 1/2000", (Q(345,100000) / 2 * Q(938,1000)).a > 0.0016 and (Q(16,10000) / iv.sqrt(I(8))).a > 1/2000)
for M in pairs:
    L, s, rp, rm, k1, k0 = pairs[M]; gap = l2(k1 + [(-w, l) for w, l in k0])
    check(2, f"M = {M}: exact L2 gap * sqrt(Lambda) = {mp.nstr(gap*mp.sqrt(L),5)} >= 0.00345", gap * mp.sqrt(L) >= mp.mpf('0.00345'))
for N, M in ((3, 1), (40, 1), (60, 1)):        # exact divergence, M = ceil(log N / 8) as in the theorem
    assert M == mp.ceil(mp.log(N) / 8)
    L, s, rp, rm, k1, k0 = pairs[M]; c1, c0 = cov_from_kernel(k1, N), cov_from_kernel(k0, N)
    S1 = mp.matrix(N, N); S0 = mp.matrix(N, N)
    for i in range(N):
        for j in range(N): S1[i, j] = c1[abs(i-j)]; S0[i, j] = c0[abs(i-j)]
    def chol(S):
        C = mp.cholesky(S); return C, 2 * mp.fsum(mp.log(C[i, i]) for i in range(N))
    (C1, d1), (C0, d0) = chol(S1), chol(S0); inv = mp.inverse(S0)
    kl = (mp.fsum(inv[i, j] * S1[j, i] for i in range(N) for j in range(N)) - N - d1 + d0) / 2
    mineig = min(np.linalg.eigvalsh(np.array(S0.tolist(), dtype=float)))
    check(2, f"N = {N}, M = {M}: exact divergence {mp.nstr(kl,4)} < 0.0076, smallest eigenvalue {mineig:.3f} >= 0.0152", 0 <= kl < 0.0076 and mineig >= 0.0152)
N, M = 2981, 2                                 # the first N with M = 2. The value is about 3e-12, too small for double precision determinants, so use its expansion with an error bound
assert M == mp.ceil(mp.log(N) / 8) and mp.ceil(mp.log(N - 1) / 8) == 1
L, s, rp, rm, k1, k0 = pairs[M]; c1, c0 = cov_from_kernel(k1, 200), cov_from_kernel(k0, 200)     # both are below 1e-30 beyond lag 200
idx = np.abs(np.subtract.outer(np.arange(N), np.arange(N))); pad = np.zeros(N - 201)
S0 = np.concatenate([[float(x) for x in c0], pad])[idx]; De = np.concatenate([[float(a - b) for a, b in zip(c1, c0)], pad])[idx]
X = np.linalg.solve(S0, De); tr2 = float((X * X.T).sum()); x = tr2**0.5; rem = x**3 / (6 * (1 - x))   # tr X^2 = sum of x_i^2 over eigenvalues x_i
check(2, f"N = {N}, M = {M}: divergence {tr2/4:.3e} up to {rem:.0e} (second order expansion with remainder bound) < 0.0076", abs(c1[200]) + abs(c0[200]) < 1e-30 and 0 < tr2/4 + rem < 0.0076)

print("Claim 3: the answer is No")
ok = True
for C in (1, 10, 10**3, 10**6):
    logN = iv.mpf((2000 * C + 1)**2)           # a sample size that defeats the constant C
    M = int(mp.ceil(mp.mpf(logN.b) / 8)); Lam = 4 + 4 * iv.log(I(M))
    ok &= (Q(16, 10000) / iv.sqrt(Lam)).a > (C / logN).b and (1 / (2000 * iv.sqrt(iv.log(logN)))).a > (C / logN).b
check(3, "for C = 1, 10, 10^3, 10^6 the bound at log N = (2000 C + 1)^2 exceeds C / log N", ok)
check(3, "Lambda <= 8 log log N for log N from e to 10^9", all(4 + 4*mp.log(mp.ceil(x/8)) <= 8*mp.log(x) for x in [mp.e*mp.mpf(10)**(mp.mpf(k)/20) for k in range(180)]))

print("Claim 4: stability estimate (tests of the lemmas on random kernels)")
def rand_kernel():
    while True:
        n = random.randint(1, 5); w = np.random.default_rng(random.getrandbits(32)).random(n); l = np.array([10**random.uniform(-0.5, 2.5) for _ in range(n)])
        w = w / w.sum() * random.uniform(0.3, 2); t = np.linspace(0, 60, 1500)
        if 0.5 <= (w / l).sum() <= 2 and all(((1 + t)**2 * (np.exp(-np.outer(t, l)) @ w)) <= 2): return [(mp.mpf(float(a)), mp.mpf(float(b))) for a, b in zip(w, l)]
def modes(ker):
    n = len(ker) + 1; A = np.zeros((n, n))
    for k, (w, l) in enumerate(ker): A[0, k+1] = -float(w); A[k+1, 0] = 1; A[k+1, k+1] = -float(l)
    ev = np.linalg.eigvals(A); f = lambda z: 1 - sum(float(w) / (z + float(l))**2 for w, l in ker)
    return ev, np.array([1 / f(z) for z in ev])     # C(t) = sum res exp(z t)
ks = [rand_kernel() for _ in range(300)]; okC = okh = True; worst = 0
for ker in ks:
    ev, res = modes(ker); okC &= abs(res.sum() - 1) < 1e-6
    for _ in range(40):
        t = complex(random.uniform(0, 4), random.uniform(-6, 6)); E = np.exp(t.real + 1.5 * abs(t.imag))
        for p in (0, 1, 2): worst = max(worst, abs((res * ev**p * np.exp(ev * t)).sum()) / E)
check(4, f"Lemma 5: |C|,|C'|,|C''| <= 20 E on 300 random kernels, largest ratio {worst:.3f}", okC and worst <= 20)
for a, b in zip(ks[:60:2], ks[1:60:2]):
    (z1, r1), (z0, r0) = modes(a), modes(b)
    for x in (0.7, 3.0, 11.0):                  # Laplace transform of formula (3)
        eh = (r1 / (x - z1)).sum() - (r0 / (x - z0)).sum(); Ka = sum(float(w)/(x+float(l)) for w, l in a); Kb = sum(float(w)/(x+float(l)) for w, l in b)
        okh &= abs(-(x*x*eh + x*(Ka+Kb)*eh + Ka*Kb*eh) - (Ka - Kb)) < 1e-8 * (1 + x)**2
check(4, "formula (3) for K1 - K0 in Laplace form", okh)
y = np.linspace(1e-6, 60, 200001)
check(4, "|B(iy)| >= exp(pi|y|)/9", (np.sqrt(1 + y*y) * (1 - np.exp(-2*np.pi*y)) / (2*np.pi*y)).min() >= 1/9)
c = pi - Q(3, 2)
check(4, "constants of the Poisson step", (8*c/(13*pi)).a > 0.321 and (2*c).b < 3.2832 and ((1 - Q(250,321))*24).a > 5.3 and iv.log(Q(32832,10000)*28).b < 4.53 and (1 - 250/321) > 1/28)
ok = True
for _ in range(25):
    ell = mp.mpf(random.uniform(24, 80)); x = mp.mpf(random.uniform(0.01, float(ell))); eta = mp.mpf(random.uniform(-2, 2)); cc = mp.pi - 1.5; YY = mp.exp(ell) / (2*cc)
    P = lambda a: x / (x*x + a*a) / mp.pi       # the integral is exact in closed form, piecewise
    prim = lambda y, e: (x*mp.log(x*x + (y-e)**2)/2 + e*mp.atan((y-e)/x)) / mp.pi
    v = mp.fsum(cc * (prim(YY, e) - prim(mp.mpf(0), e)) + cc*YY * (mp.pi/2 - mp.atan((YY-e)/x)) / mp.pi for e in (eta, -eta))
    ok &= v >= x*ell/4
check(4, "Poisson integral v >= x l / 4 at 25 random points (closed form)", ok)
ph = np.linspace(-1.57, 1.57, 1001); yy = np.linspace(-0.999, 0.999, 1001); W = lambda z: -2*np.log(np.abs(1 + z*z)/2)
check(4, "barrier W equals 2 log(1/x) on the arc, is positive on the axis, at most 2 log 2 on (0,1)",
      np.allclose(W(np.exp(1j*ph)), -2*np.log(np.cos(ph)), atol=1e-6) and W(1j*yy).min() > 0 and W(np.linspace(0, 1, 999)).max() <= 2*np.log(2) + 1e-12)
w = lambda t: np.sin(np.pi * t)
check(4, "negative control: sin(pi t) has type pi, vanishes at all integers and is 1 at t = 1/2, so type below pi is needed", abs(w(np.arange(1, 50))).max() < 1e-12 and w(0.5) > 0.99)

print("Claim 5: upper bound and exact order")
eps = Q(1, 44); ReK = Q(1, 4) * eps**2 / (eps**2 + 4); Fc = float((1 / (pi * ReK)).b)
check(5, f"Lemma 9: mass of nu above 1/44 is at least 1/4, F = {Fc:.0f}", (Q(1,2) - 4*iv.exp(I(1))*eps).a > 0.25)
okF = okS = True; om = np.linspace(0, 40, 4001)
for ker in ks:
    ev, res = modes(ker); D = 1j*om + sum(float(a) / (1j*om + float(b)) for a, b in ker); f = (1/D).real / np.pi
    okF &= f.max() <= Fc and f.min() > 0; n = np.arange(0, 400); cn = (np.exp(np.outer(n, ev)) @ res).real
    okS &= 2*(cn**2).sum() - 1 <= 8*np.pi*f.max()*1.001
check(5, "spectral density bound and sum of squared autocorrelations on 300 random kernels", okF and okS)
ok = True
for logN in (120.0, 400.0, 1e4, 1e8):           # Chebyshev step: log of m * 16/delta^2 * 32 pi F / N with delta = N^(-1/4)
    ok &= np.log(logN / 8 * 16 * 32 * np.pi * Fc) - logN / 2 < -np.log(np.log(logN))
check(5, "failure probability of the covariance step is negligible for log N >= 120", ok)
A1 = 1136 * iv.exp(2 * pi); A4 = (16384 + 128 * Q(287, 10) + 128 * 1024**2 * Q(1202, 10000)) * A1**2; A2 = iv.sqrt(A4 + Q(4, 3))
A5 = 64 * pi * 9862; ll = 24 + iv.log(I(4)); logN0 = 4 * iv.exp(I(24))
check(5, f"explicit constants: A_1 = {float(A1.b):.4g} < 6.1e5, A_2 = {float(A2.b):.4g} < 2.5e9, F <= 9862, A = 2.6e9",
      500 < A1.a and A1.b < 6.1e5 and (576 * iv.exp(I(-3))).b < 28.7 and iv.exp(-Q(2,3) * iv.log(I(24))).b < 0.1202 and A2.b < 2.5e9 and Fc <= 9862
      and (Q(25*10**8) * iv.sqrt(ll / 24) + 1).b < 2.6e9 and (iv.log(4 * A5) + iv.log(logN0) + iv.log(ll) / 2 - logN0 / 2).b < 0 and (2 * iv.sqrt(ll)).b < 11)
viol = 0
for M in pairs:                                 # the lower-bound pairs respect the shape of the stability estimate
    L, s, rp, rm, k1, k0 = pairs[M]; gap = l2(k1 + [(-w_, l) for w_, l in k0]); viol = max(viol, gap * mp.sqrt(L))
check(5, f"for the pairs of Claim 1 gap * sqrt(Lambda) stays bounded, maximum {mp.nstr(viol,4)}", viol < 0.01)

print()
what = {1: "two kernels in the class with equal autocorrelations at lags 0..M-1 and rates up to 3(4+4 log M)",
        2: "R_N >= 0.0016 (4+4 log ceil(log N/8))^(-1/2) for N >= 3, so R_N >= (log log N)^(-1/2)/2000 for N >= 16",
        3: "no C gives R_N <= C/log N, the answer is No",
        4: "stability: precision exp(-L) at lags 1..L/2 gives kernel error O((log L)^(-1/2)) (proved in proof.md, lemmas tested by the program)",
        5: "R_N = O((log log N)^(-1/2)), so the exact order is (log log N)^(-1/2) (proved in proof.md, lemmas tested by the program)"}
for k in sorted(what): print(f"CLAIM {k}: {'PASS' if all(results[k]) else 'FAIL'}  {what[k]}")
print("failed checks:", bad if bad else "none"); print(f"time {time.time()-T0:.0f} s")
sys.exit(0 if not bad else 1)
