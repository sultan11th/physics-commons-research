#!/usr/bin/env python3
"""Checks for "s_c = (sqrt3-1)/sqrt2". Run: python3 -I verify.py   (needs numpy, sympy, mpmath)
Exact parts use integers and fractions. Inverse distances are enclosed as [W, W+1]/S with W an integer.
Parts marked (float) are independent numerical tests and are not used in the proof."""
import itertools, random, sys, time
from fractions import Fraction as Fr
from math import isqrt, comb
import numpy as np
import sympy as sp
import mpmath as mp

T0 = time.time()
print("""SCOPE. The general theorems are proved in proof.md, not by this program. The program checks the identities and constants
used there, exact finite chains, and random samples. A PASS line means that all checks listed for that claim succeeded.
No chain with slope below the old bound 0.519355 is certified numerically here: the two Coulomb chains have slopes 0.566 and 0.647.
""")
RES = {}
def check(claim, name, ok, info=""):
    RES.setdefault(claim, []).append(bool(ok))
    print(f"  [{'ok' if ok else 'BAD'}] {claim}: {name} {info}", flush=True)

S = 10**60                      # scale of the weight enclosures
rnd = random.Random(20261227)
rng = np.random.default_rng(20261227)
S0 = (3**.5 - 1) / 2**.5

# ---------------------------------------------------------------- the chain, exactly
class Chain:
    """p = cos(2 theta) = pn/pd, eps from (al+2)p^2 + 2(al+1) eps p = 1. Vectors are a*v + k*eps*u, a,k integers."""
    def __init__(s, pn, pd, al=1, centre=2):
        s.al, s.p, s.centre = al, Fr(pn, pd), centre
        s.eps = (1 - (al + 2) * s.p**2) / (2 * (al + 1) * s.p)
        assert 0 < s.p < 1 and s.eps > 0
        e2, ep = s.eps**2, 2 * s.eps * s.p
        s.L = e2.denominator * ep.denominator
        s.c2, s.c1 = int(e2 * s.L), int(ep * s.L)
    def R(s, a, k):             # L * |a v + k eps u|^2, an integer
        return a * a * s.L + k * k * s.c2 + a * k * s.c1
    def w(s, a, k):             # floor(S / |a v + k eps u|^al), true value in [W, W+1]
        r = s.R(a, k)
        return isqrt(S * S * s.L**s.al // r**s.al)
    def slope2(s): return (1 - s.p) / (1 + s.p)          # tan(theta)^2
    def coords(s, N):           # integer pairs (a,k) of the 4N+2 sites, centre bond from -v to v (doubled if centre=1)
        out = []; a, k = 1, 0
        for j in range(N):
            out.append((a, k)); k += 1; out.append((a, k)); a += 1
        out.append((a, k))
        sh = 2 - s.centre       # length of the centre bond is s.centre
        left = [(-x, -y) for x, y in reversed(out)]
        return [(x + sh, y) for x, y in left] + out

def second(ch, a, k):           # enclosure of f(D-eps u)+f(D+eps u)-2f(D), D = a v + k eps u, in units 1/S
    x = ch.w(a, k - 1) + ch.w(a, k + 1) - 2 * ch.w(a, k)
    return x - 2, x + 2

def criterion(ch, N):
    """Enclosures of the numbers J, X-, X+, Y, a_II of the proof for the chain with N periods per side (units 1/S)."""
    Alo = min(second(ch, n, n)[0] for n in range(1, N)) if N > 1 else S
    A1 = second(ch, 1, 1)[0] if N > 1 else S
    J = min(A1, S - ch.w(1, 1) - 1)
    Xmlo = Xmhi = Xphi = Yhi = 0; kk = ch.centre - 1       # cross separation (centre-1) v + n omega
    for n in range(1, 2 * N):
        m = min(n, 2 * N - n); lo, hi = second(ch, kk + n, n)
        Xmlo += m * min(lo, 0); Xmhi += m * min(hi, 0); Xphi += m * max(hi, 0); Yhi += m * (n - 1) * max(-lo, 0)
    mono = ch.w(ch.centre + 2 * N, 2 * N) + 1
    for k in range(1, N + 1):
        a, b = ch.centre + N + k - 1, N + k - 1
        mono += 2 * (ch.w(a, b) - ch.w(a, b + 1) + 1)
    if ch.al == 1:              # a_II >= 1/eps - 2, rounded down
        aII = int(S / ch.eps) - 2 * S
    else:
        aII = ch.w(0, 1) - 2 * S
    return dict(Amin=Alo, J=J, Xmlo=Xmlo, Xmhi=Xmhi, Xp=Xphi + mono, Y=Yhi, aII=aII)

def certified(c):               # the four sufficient conditions, returns (ok, lower bound for the gap of E)
    alt = -4 * (c['Xmhi'] + c['Xp']); one = 4 * (c['J'] - c['Xp'])
    two = 4 * (c['aII'] - 3 * c['Y'] - c['Xp'])
    return c['Amin'] > 0 and min(alt, one, two) > 0, Fr(min(alt, one, two), S)

def heights(sig): return np.concatenate([[0], np.cumsum(sig)])
def reference(M):               # spins of the reference state, from its heights
    mid = M // 2
    h = [0 if (l - mid) % 2 == 0 else (1 if l > mid else -1) for l in range(M + 1)]
    return [h[l + 1] - h[l] for l in range(M)]

def coeffs(W, M):               # double differences for all pairs of bonds l' - l >= 2, W a function of sites with zero padding
    g = lambda i, j: W(i, j) if 0 <= i and j < M else 0
    return {(l, r): g(l, r - 1) - g(l - 1, r - 1) - g(l, r) + g(l - 1, r) for l in range(M + 1) for r in range(l + 2, M + 1)}

# ================================================================ CLAIM 1
print("CLAIM 1 checks: slopes <= s0 give Delta_k >= 1/|P_end - P_0|")
A, B = sp.symbols('A B', real=True); al = sp.symbols('alpha', positive=True)
expr = (al + 2) * sp.cos(A) * sp.cos(B) - sp.cos(A - B) - sp.cos(A) * sp.cos(B) * (al + 1 - sp.tan(A) * sp.tan(B))
check(1, "kernel (al+2)cosA cosB - cos(A-B) = cosA cosB (al+1 - tanA tanB)", sp.simplify(sp.expand_trig(expr)) == 0)
t = (sp.sqrt(3) - 1) / sp.sqrt(2)
check(1, "tan(2 arctan s0) = sqrt2", sp.simplify(2 * t / (1 - t**2) - sp.sqrt(2)) == 0)

def random_chain(M, slope, spread=1.5):
    dx = 10**rng.uniform(-spread, spread, M - 1)
    dy = dx * slope * np.where(rng.random(M - 1) < .8, rng.choice([-1, 1], M - 1), rng.uniform(-1, 1, M - 1))
    return np.vstack([[0, 0], np.cumsum(np.c_[dx, dy], 0)])
def rational_chain(M, top):     # exact slopes +- top or smaller
    x = y = Fr(0); P = [(x, y)]
    for _ in range(M - 1):
        d = Fr(rnd.randint(1, 1000), 10**rnd.randint(0, 3)); x += d; y += d * top * rnd.choice([-1, 1, 1, -1, Fr(rnd.randint(-9, 9), 10)]); P.append((x, y))
    return P
def frac_w(P):
    def W(i, j):
        r = (P[i][0] - P[j][0])**2 + (P[i][1] - P[j][1])**2
        return isqrt(S * S * r.denominator // r.numerator)
    return W
low = Fr(5176380902, 10**10)    # below s0 = 0.51763809020...
bad = tot = 0
for _ in range(60):
    P = rational_chain(12, low); a = coeffs(frac_w(P), 12); tot += len(a); bad += sum(x < -4 for x in a.values())
check(1, "all interval coefficients nonnegative at slope 0.5176380902, exact enclosures", bad == 0, f"({tot} coefficients)")
# pointwise height inequality, exact, with arbitrary nonnegative coefficients
ok = True
for _ in range(3000):
    M = rnd.randint(2, 9); k = rnd.randint(1, M - 1)
    a = {(l, r): rnd.randint(0, 9) for l in range(M + 1) for r in range(l + 2, M + 1)}
    def path(n):
        occ = set(rnd.sample(range(M), n)); h = [0]
        for i in range(M): h.append(h[-1] + (i in occ))
        return h
    D = lambda h: sum(c * comb(h[r] - h[l], 2) for (l, r), c in a.items())
    h, q = path(k - 1), path(k + 1)
    u = [min(x + 1, y) for x, y in zip(h, q)]; v = [max(x, y - 1) for x, y in zip(h, q)]
    good = all(z[0] == 0 and z[-1] == k and all(z[i + 1] - z[i] in (0, 1) for i in range(M)) for z in (u, v))
    ok &= good and D(h) + D(q) >= D(u) + D(v) + a[(0, M)]
check(1, "D(h)+D(q) >= D(u)+D(v)+w_{0,M-1} on 3000 random integer instances", ok)

def spectrum(P, alpha, v, tt):  # (float) sector ground energies by exact diagonalisation
    M = len(P); d = np.sqrt(((P[:, None] - P[None])**2).sum(-1)) + np.eye(M); W = d**-alpha; np.fill_diagonal(W, 0)
    if v is None: v = -W.sum(1) / 2
    E = [0.]
    for k in range(1, M + 1):
        st = [sum(1 << i for i in c) for c in itertools.combinations(range(M), k)]; ix = {x: i for i, x in enumerate(st)}
        occ = np.array([[(x >> i) & 1 for i in range(M)] for x in st], float); H = np.diag(((occ @ W) * occ).sum(1) / 2 + occ @ v)
        for x in st:
            for i in range(M - 1):
                if ((x >> i) & 1) != ((x >> (i + 1)) & 1): H[ix[x], ix[x ^ (3 << i)]] = -tt[i]
        E.append(np.linalg.eigvalsh(H)[0])
    return np.array(E), W[0, -1]
for alpha in (1, .5, 3):
    sl = np.tan(np.arctan(np.sqrt(alpha + 1)) / 2); mn = 9
    for _ in range(40):
        P = random_chain(8, sl, .8); v = None if rng.random() < .6 else rng.normal(size=8)
        E, w = spectrum(P, alpha, v, 10**rng.uniform(-3, 1, 7)); mn = min(mn, ((E[:-2] + E[2:] - 2 * E[1:-1]) / w).min())
    check(1 if alpha == 1 else 6, f"(float) 40 random 8-site quantum chains, exponent {alpha}, slope {sl:.4f}: min Delta_k/w_end >= 1", mn > 1 - 1e-7, f"({mn:.4f})")
# control: above s0 the coefficients do not stay nonnegative
P = [(Fr(0), Fr(0))]
for dx, sg in ((Fr(1, 100), -1), (Fr(1), 1), (Fr(1, 100), -1)): P.append((P[-1][0] + dx, P[-1][1] + sg * dx * Fr(53, 100)))
check(1, "negative control: slope 0.53 has a negative coefficient", min(coeffs(frac_w(P), 4).values()) < -4)

# ================================================================ CLAIM 2
print("CLAIM 2 checks: exact structure of the chain")
ok = True
for _ in range(200):
    M = 2 * rnd.randint(1, 6); W = [[0] * M for _ in range(M)]
    for i in range(M):
        for j in range(i + 1, M): W[i][j] = rnd.randint(-50, 50)
    a = coeffs(lambda i, j: W[i][j], M); s = [rnd.choice([-1, 1]) for _ in range(M)]; h = [0]
    for x in s: h.append(h[-1] + x)
    lhs = 2 * sum(W[i][j] * s[i] * s[j] for i in range(M) for j in range(i + 1, M))
    ok &= lhs == sum(c * ((h[r] - h[l])**2 - (r - l)) for (l, r), c in a.items())
check(2, "2 sum w s s' = sum a (h-h')^2 - const, random integer weights", ok)
e, p, n = sp.symbols('epsilon p n', positive=True)
def dot(x, y): return sp.expand(x[0] * y[0] + x[1] * y[1] + p * (x[0] * y[1] + x[1] * y[0]))   # basis v, u
u_, om = (0, 1), (1, e)
rel = sp.solve((al + 2) * p**2 + 2 * (al + 1) * e * p - 1, al)[0]
def G(D): return (al + 2) * dot(u_, D)**2 - dot(D, D)
g1 = G((n, n * e)) - (al + 1) * e**2 * n**2
g2 = G((1 + n, n * e)) - (al + 1) * (e**2 * n**2 - 2 * e * p * (n + 1))
check(2, "G(n omega) = (al+1) eps^2 n^2 and G(v+n omega) = (al+1)(eps^2 n^2 - 2 eps p (n+1))",
      sp.simplify(g1.subs(al, rel)) == 0 and sp.simplify(g2.subs(al, rel)) == 0)
x, d = sp.symbols('x d')
ser = sp.series((1 - 2 * x * d + d**2)**(-sp.Rational(1, 2)), d, 0, 5).removeO()
check(2, "Legendre: second difference = 2(P2 d^2 + P4 d^4 + ...), min P4 = -3/7",
      sp.expand(ser + ser.subs(d, -d) - 2 - 2 * (sp.legendre(2, x) * d**2 + sp.legendre(4, x) * d**4)) == 0
      and sp.simplify(sp.legendre(4, x).subs(x, sp.sqrt(sp.Rational(3, 7)))) == -sp.Rational(3, 7)
      and sp.expand(sp.legendre(4, x) + sp.Rational(3, 7) - sp.Rational(35, 8) * (x**2 - sp.Rational(3, 7))**2) == 0)
def signs(ch, N):
    P = ch.coords(N); M = len(P); a = coeffs(lambda i, j: ch.w(P[j][0] - P[i][0], P[j][1] - P[i][1]), M)
    mid = M // 2; good = True; aII = None
    for (l, r), c in a.items():
        act = ((l - mid) % 2 != 0, (r - mid) % 2 != 0); cross = l < mid < r and all(act)
        if not cross or l == 0 or r == M: good &= c > 4
        if not any(act) and r - l == 2: aII = c if aII is None else min(aII, c)
        if cross and 0 < l and r < M:
            nn = (mid - l + 1) // 2 + (r - mid + 1) // 2 - 1; lo, hi = second(ch, 1 + nn, nn); good &= lo - 4 <= c <= hi + 4
        if all(act) and not (l < mid < r) and 0 < l and r < M:
            nn = (r - l) // 2; lo, hi = second(ch, nn, nn); good &= lo - 4 <= c <= hi + 4
    good &= aII >= int(S / ch.eps) - 2 * S - 4
    return good
good = all(signs(Chain(pn, 1000), N) for pn, N in ((574, 9), (560, 9), (540, 8), (5146 // 10, 10), (450, 8), (410, 9)))
check(2, "every coefficient outside the active cross pairs is positive, a_II >= 1/eps-2, translation formulas (6 chains, exact)", good)
mp.mp.dps = 90; ok = True
for _ in range(600):
    ch = Chain(rnd.randint(200, 353), 1000, rnd.choice([1, 2, 6])) if rnd.random() < .5 else Chain(rnd.randint(51460000, 57735026), 10**8)
    if ch.al == 1: a_, k = rnd.choice([(0, 1), (1, 0), (1, 1), (rnd.randint(1, 10**6), rnd.randint(0, 10**6)), (rnd.randint(1, 99), rnd.randint(0, 99))])
    else: a_, k = rnd.randint(1, 50), rnd.randint(0, 50)
    ep, pp = mp.mpf(ch.eps.numerator) / ch.eps.denominator, mp.mpf(ch.p.numerator) / ch.p.denominator
    val = mp.mpf(S) * (a_**2 + (k * ep)**2 + 2 * a_ * k * ep * pp)**(-mp.mpf(ch.al) / 2)
    ok &= ch.w(a_, k) <= val + mp.mpf(10)**-15 and val <= ch.w(a_, k) + 1 + mp.mpf(10)**-15
check(2, "weight enclosures [W, W+1]/10^60 against mpmath with 90 digits", ok)
sl = Chain(5146, 10000); P = sl.coords(3); th = np.arccos(float(sl.p)) / 2
XY = np.array([[(a_ + k * float(sl.eps)) * np.cos(th), (a_ - k * float(sl.eps)) * np.sin(th)] for a_, k in P]); dd = np.diff(XY, axis=0)
check(2, "(float) coordinates: increasing x, all slopes +-tan(theta), M = 4N+2",
      len(P) == 14 and (dd[:, 0] > 0).all() and np.allclose(abs(dd[:, 1] / dd[:, 0]), float(sl.slope2())**.5))

# ================================================================ CLAIM 3
print("CLAIM 3 checks: uniform constants for 0 < eps <= 1/10 and N+1 >= 2/eps^4")
E = Fr(1, 10); plo, phi = Fr(5145, 10000), Fr(57736, 100000)
check(3, "0.5145 < p < 0.57736 (p decreases from 1/sqrt3 to its value at eps = 1/10)", 3 * plo**2 + 4 * plo * E < 1 and 3 * phi**2 > 1)
om2 = 1 + 2 * E * phi + E**2
check(3, "|omega|^2 <= 1.1255 and |omega|^5 <= 1.344", om2 <= Fr(11255, 10000) and Fr(11255, 10000)**5 <= Fr(1344, 1000)**2)
ca = (Fr(8, 7) - 2 * E**2 / (1 - E**2)) / Fr(1344, 1000)
check(3, "A(n) >= 0.83 eps^4/n^3", ca >= Fr(83, 100), f"({float(ca):.4f})")
check(3, "half-line coupling 1-1/|omega| >= 0.48 eps >= 0.83 eps^4", plo / (1 + E * phi) >= Fr(48, 100) and Fr(48, 100) >= Fr(83, 100) * E**3)
rn = 1 + (E**2 / 4) / (1 - E**2 / 4)
check(3, "|r_n| <= 1.003 eps", rn <= Fr(1003, 1000))
b1 = 2 * (4 * plo - (1 + Fr(1003, 1000)) * E) / (32 * Fr(1344, 1000))
check(3, "B(1) <= -0.086 eps^3", b1 >= Fr(86, 1000), f"({float(b1):.5f})")
xp = 2 / (2 * plo - E / 2)
check(3, "X+ (inner) <= 2.05 eps^5", xp <= Fr(205, 100), f"({float(xp):.4f})")
check(3, "half-line cross terms <= 0.7/(N+1) <= 0.35 eps^4", Fr(1, 2) + 2 * E <= Fr(7, 10))
XP = Fr(205, 100) * E + Fr(35, 100)
gaps = (4 * (Fr(86, 1000) / E - XP), 4 * (Fr(83, 100) - XP))
Yc = 2 * (2 * phi + Fr(1003, 1000) * E / 2) * Fr(645, 1000)
g3 = 4 * (1 / E - 2 - 3 * Yc * E**3 - XP * E**4)
check(3, "all three gaps of E are >= 1.1 eps^4", min(gaps) >= Fr(11, 10) and g3 >= Fr(11, 10) * E**4, f"({float(gaps[0]):.3f} eps^4, {float(gaps[1]):.3f} eps^4, {float(g3):.3f})")
# sampled test of the bounds with exact enclosures
ok = True; cnt = 0
for _ in range(400):
    pn = rnd.randint(51460000, 57734000); ch = Chain(pn, 10**8); ep = ch.eps
    if ep > E: continue
    n_ = rnd.choice([1, 2, 3, rnd.randint(1, 50), rnd.randint(1, 5000)]); cnt += 1
    ok &= Fr(second(ch, n_, n_)[0], S) >= Fr(83, 100) * ep**4 / n_**3
    lo, hi = second(ch, n_ + 1, n_)
    ok &= Fr(second(ch, 2, 1)[1], S) <= -Fr(86, 1000) * ep**3 and Fr(-lo, S) <= Fr(242, 100) * ep**3 / (n_ + 1)**4
    ok &= n_ * Fr(hi, S) <= 2 * ep**4 / (n_ + 1)**2 + Fr(n_, 10**50) and (hi <= 4 or (n_ + 1) * ep > 2 * ch.p)
check(3, "bounds for A(n), B(n) at random eps, n (exact enclosures)", ok and cnt > 300, f"({cnt} samples)")

# ================================================================ CLAIM 4
print("CLAIM 4 checks: explicit finite chains")
for pn, pd, N in ((5146, 10000, 20113), (41, 100, 800)):
    ch = Chain(pn, pd); c = criterion(ch, N); okc, gap = certified(c); f = lambda z: float(Fr(z, S))
    check(4, f"p={pn}/{pd}, eps={float(ch.eps):.5f}, N={N}, M={4*N+2}, slope {float(ch.slope2())**.5:.5f}: criterion", okc,
          f"(J={f(c['J']):.3e}, X- in [{f(c['Xmlo']):.3e},{f(c['Xmhi']):.3e}], X+<={f(c['Xp']):.3e}, 3Y<={3*f(c['Y']):.3e}, a_II>={f(c['aII']):.2f}, gap of E >= {float(gap):.3e})")
    if N > 5000: check(4, "this N satisfies N+1 >= 2/eps^4 and eps <= 1/10, slope < 0.5662", (N + 1) * ch.eps**4 >= 2 and ch.eps <= E and ch.slope2() < Fr(5662, 10000)**2)
# (float) independent direct test on the 3202-site chain, from coordinates
def direct(ch, N, tries):
    P = ch.coords(N); M = len(P); th = np.arccos(float(ch.p)) / 2; ee = float(ch.eps)
    XY = np.array([[(a_ + k * ee) * np.cos(th), (a_ - k * ee) * np.sin(th)] for a_, k in P])
    W = np.sqrt((XY[:, None, 0] - XY[None, :, 0])**2 + (XY[:, None, 1] - XY[None, :, 1])**2); np.fill_diagonal(W, 1); W = 1 / W; np.fill_diagonal(W, 0)
    en = lambda s: s @ (W @ s) / 2
    ref = np.array(reference(M), float); assert ref.sum() == 2; Er = en(ref); best = 1e9
    mid = M // 2; act = (np.arange(M + 1) - mid) % 2 != 0
    def dom(cuts):              # active heights +-1 with sign changes at the cuts, equal at both ends
        tau = np.where(act, 1, 0)
        for c_ in cuts: tau[c_:] *= -1
        return np.diff(tau).astype(float)
    cand = [dom([])] + [dom([mid - i, mid]) for i in (1, 3, 5, 9, 41, 401)] + [dom([mid - i, mid + j]) for i in (1, 3, 9, 101) for j in (1, 3, 9, 101)]
    cand += [dom(sorted(rng.integers(1, M, 2))) for _ in range(tries)]
    for t_ in range(tries):     # random balanced states and random local damage of good states
        s = np.ones(M); s[rng.permutation(M)[:M // 2]] = -1; cand.append(s)
        s = dom([]); q = rng.permutation(M); up = q[s[q] > 0][:3]; dn = q[s[q] < 0][:3]; s[up] = -1; s[dn] = 1; cand.append(s)
    for s in cand:
        assert s.sum() == 0; f = W @ s
        for it in range(3000):  # steepest descent by exchanges: best single pair and all neighbour pairs
            ip, im = np.where(s > 0)[0], np.where(s < 0)[0]; i, j = ip[np.argmax(f[ip])], im[np.argmin(f[im])]
            k = np.where(s[:-1] * s[1:] < 0)[0]; a_ = np.where(s[k] > 0, k, k + 1); b_ = 2 * k + 1 - a_
            a_, b_ = np.append(a_, i), np.append(b_, j); de = -2 * f[a_] + 2 * f[b_] - 4 * W[a_, b_]; m = np.argmin(de)
            if de[m] > -1e-10: break
            i, j = a_[m], b_[m]; f += 2 * (W[j] - W[i]); s[i], s[j] = -1, 1
        best = min(best, en(s) - Er)
    return best, en(dom([])) - Er
best, alt = direct(Chain(41, 100), 800, 12)
check(4, "(float) descent over balanced states of the 3202-site chain stays above the reference", best > 1e-5, f"(best {best:.3e}, alternating state {alt:.3e})")
check(4, "negative control: same chain with centre bond of length 1 fails the criterion", not certified(criterion(Chain(41, 100, centre=1), 800))[0])
check(4, "negative control: 10 periods per side fail the criterion", not certified(criterion(Chain(41, 100), 10))[0])

# ================================================================ CLAIM 5
print("CLAIM 5 checks: slopes tend to s0")
z = sp.symbols('z', positive=True)
check(5, "tan(theta)^2 = (1-p)/(1+p) equals s0^2 at p = 1/sqrt3", sp.simplify((1 - 1 / sp.sqrt(3)) / (1 + 1 / sp.sqrt(3)) - t**2) == 0)
q_ = 1 / sp.sqrt(3)
check(5, "(2/3) / ((1+p) sqrt(1-p^2)) = s0 at p = 1/sqrt3, and (1+p)^3 (1-p) decreases for p > 1/2",
      sp.simplify(sp.Rational(4, 9) / ((1 + q_)**2 * (1 - q_**2)) - t**2) == 0
      and sp.simplify(sp.diff((1 + z)**3 * (1 - z), z) - 2 * (1 + z)**2 * (1 - 2 * z)) == 0)
s0hi = Fr(51763809021, 10**11); s0lo = Fr(51763809020, 10**11)      # s0^2 = 2 - sqrt3
in_ = lambda q: (2 - q * q)**2 - 3                                  # decreasing in q near s0, zero at s0
check(5, "0.51763809020 < s0 < 0.51763809021", in_(s0lo) > 0 > in_(s0hi))
okk = True
for q in (10, 20, 50, 100, 302, 1000, 10**5):
    ep = Fr(1, q); r = isqrt((3 + 4 * ep**2).numerator * 10**60 // (3 + 4 * ep**2).denominator)
    p_lo = (Fr(r, 10**30) - 2 * ep) / 3; okk &= (1 - p_lo) / (1 + p_lo) < (s0lo * (1 + ep))**2
    if q == 302: rec = (1 - p_lo) / (1 + p_lo) < Fr(519353, 10**6)**2; Mrec = 4 * (2 * q**4) - 2
check(5, "slope < s0 (1+eps) at eps = 1/10 ... 1/100000", okk)
check(5, "eps = 1/302 gives slope < 0.519353 < 0.519355", rec, f"(M = {Mrec} sites suffice)")
check(5, "sites: 8/eps^4 + 2 with eps = delta/s0 is at most 0.58/delta^4 + 2", 8 * s0hi**4 <= Fr(58, 100))

# ================================================================ CLAIM 6
print("CLAIM 6 checks: repulsion r^(-alpha), threshold tan(arctan(sqrt(1+alpha))/2)")
mu = al / 2; c_ = 1 / sp.sqrt(al + 2)
C4 = sp.Rational(2, 3) * mu * (mu + 1) * (mu + 2) * (mu + 3) * x**4 - 2 * mu * (mu + 1) * (mu + 2) * x**2 + mu * (mu + 1) / 2
ser = sp.series((1 - 2 * x * d + d**2)**(-mu), d, 0, 5).removeO()
check(6, "Gegenbauer coefficients C2, C4", sp.simplify(sp.expand(ser.coeff(d, 4) - C4)) == 0 and sp.simplify(sp.expand(ser.coeff(d, 2) - mu * ((al + 2) * x**2 - 1))) == 0)
check(6, "limit of A(1)/eps^4 = al(al+1)(5al+6)/(6(al+2)) > 0", sp.simplify(al * (al + 1) + 2 * C4.subs(x, c_) - al * (al + 1) * (5 * al + 6) / (6 * (al + 2))) == 0)
check(6, "tan^2(2 theta) = 1+al at cos(2 theta) = 1/sqrt(al+2)", sp.simplify((1 - c_**2) / c_**2 - 1 - al) == 0)
for a_, pn, pd, N in ((2, 43, 100, 400), (6, 31, 100, 6)):
    ch = Chain(pn, pd, a_); okc, gap = certified(criterion(ch, N))
    check(6, f"exponent {a_}, eps={float(ch.eps):.4f}, M={4*N+2}, slope {float(ch.slope2())**.5:.4f} (threshold {np.tan(np.arctan((1+a_)**.5)/2):.4f}): criterion", okc, f"(gap of E >= {float(gap):.2e})")
def brute(ch, N, ref_only=False):  # exact enumeration of all balanced states, integer weights
    P = ch.coords(N); M = len(P); m = M // 2; W = [[0] * M for _ in range(M)]
    for i in range(M):
        for j in range(i + 1, M): W[i][j] = W[j][i] = ch.w(P[j][0] - P[i][0], P[j][1] - P[i][1])
    ref = reference(M); Er = sum(W[i][j] * ref[i] * ref[j] for i in range(M) for j in range(i))
    half = lambda off: [(s, sum(W[off + i][off + j] * s[i] * s[j] for i in range(m) for j in range(i))) for s in itertools.product((1, -1), repeat=m)]
    Rt = {}
    for s, en in half(m): Rt.setdefault(sum(s), []).append((s, en))
    best = None; cnt = 0
    for s, en in half(0):
        if s[0] < 0: continue      # global flip symmetry
        F = [sum(W[i][m + j] * s[i] for i in range(m)) for j in range(m)]
        for s2, e2 in Rt.get(-sum(s), ()):
            v_ = en + e2 + sum(map(int.__mul__, F, s2)); cnt += 1
            if best is None or v_ < best: best = v_
    return best - Er, cnt, M
g, cnt, M = brute(Chain(31, 100, 6), 4)
check(6, f"exponent 6: exact enumeration of all balanced states, M={M}, minimum above the reference", g > M * M, f"(difference {float(Fr(g, S)):.3e}, {cnt} states up to a flip)")
g2, _, _ = brute(Chain(31, 100, 6, centre=1), 4)
check(6, "negative control: centre bond of length 1, a balanced state is below the reference", g2 < -M * M, f"({float(Fr(g2, S)):.3e})")

print(f"time {time.time()-T0:.1f} s")
allok = True
TXT = {1: "[proof: Section 1. checked: identities, samples] slopes <= s0 imply Delta_k >= 1/|P_end-P_0| > 0", 2: "[proof: Sections 3, 4. checked: identities, 6 chains exactly] height form and signs of the couplings",
       3: "[proof: Sections 3 to 5. checked: all constants, samples] Delta_{M/2} < 0 for every eps <= 1/10 and N+1 >= 2/eps^4", 4: "[checked: criterion (5.1) in integer arithmetic] the chains with 80454 and 3202 sites have Delta_{M/2} < 0 for small hopping",
       5: "[proof: Lemma 2.1, Section 5. checked: slope bound] slopes tend to s0, so with claims 1 and 3 s_c = (sqrt3-1)/sqrt2", 6: "[asymptotic theorem, proof: Section 6. checked: identities, finite chains for alpha = 2, 6] threshold tan(arctan(sqrt(1+alpha))/2) for r^(-alpha)"}
for c in sorted(TXT):
    okc = c in RES and all(RES[c]); allok &= okc; print(f"CLAIM {c}: {'PASS' if okc else 'FAIL'}  {TXT[c]}")
sys.exit(0 if allok else 1)
