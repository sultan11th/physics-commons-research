#!/usr/bin/env python3
"""Checks for the tail law of the critical fiber bundle lifetime. Run: python3 -I verify.py
A PASS line covers exactly what its text says. The limit theorem itself rests on proof.md."""
import sys, math, random
from fractions import Fraction as F
import numpy as np, sympy as sp, mpmath as mp
from scipy.special import gammaln
mp.mp.dps = 50
ok_all = True
def claim(k, ok, text):
    global ok_all
    ok_all &= bool(ok)
    print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)

# ---------------------------------------------------------------- claim 1: constants
def constants(rate=F(1, 6)):
    e, l, n, b = sp.symbols('e lambda n b', positive=True)
    E = sp.symbols('E', real=True)
    up = sp.integrate((1 - E**2)/2, (E, -1, 1))/4          # sum of w over ranks, in units of N
    cost = sp.integrate((1 + E**2)/2, (E, -1, 1))/4        # lower bound cost, in units of N
    rounds = sp.integrate(sp.Integer(1), (E, -1, 1))/4     # rounds, in units of N/lambda
    N = sp.sqrt(2*b/n)**3*n
    law = sp.Rational(2, 3)*sp.sqrt(2)*b**sp.Rational(3, 2)/sp.sqrt(n)
    return (up == sp.Rational(rate.numerator, rate.denominator) and cost == sp.Rational(1, 3)
            and rounds == sp.Rational(1, 2) and sp.Rational(1, 2) - up == cost
            and sp.simplify(N/3 - law) == 0 and sp.simplify(sp.sqrt(2*b/n)*b - N/2) == 0
            and F(64, 70) > F(1, 3))

# ---------------------------------------------------------------- claim 2: exact finite law
def exact_law(n, restart=True):
    """P(T_n=t), exact rationals, from the finite path formula (proof.md, Section 9)."""
    W = [dict(), dict()]           # W[f][(p,k)] = {t: weight}
    fin = {}
    fact = [math.factorial(i) for i in range(n + 1)]
    def put(d, key, t, w):
        d.setdefault(key, {}); d[key][t] = d[key].get(t, F(0)) + w
    def finish(p, k, t, w):        # integral over c of the last round
        x = F(p - k, p)
        I = sum(math.comb(n - 1, i)*x**i*(1 - x)**(n - 1 - i) for i in range(k, n))
        fin[t] = fin.get(t, F(0)) + w*fact[n - k - 1]*F(p)**(n - k)*I
    def step(f, p, k, tw, S):
        ell = F(1, k) - (F(1, p) if p else 0)
        for d in range(0, k):
            g = ell**d/fact[d]
            for t, w in tw.items():
                if d == 0:
                    if f == 0: S[t] = S.get(t, F(0)) + w*g
                else: put(W[f], (k, k - d), t + 1, w*g)
    for k in range(n, 0, -1):
        S = {}
        if k == n: step(0, 0, n, {0: F(1)}, S)
        for f in (0, 1):
            for p in range(k + 1, n + 1):
                tw = W[f].pop((p, k), None)
                if tw is None: continue
                step(f, p, k, tw, S)
                if f == 1:
                    for t, w in tw.items(): finish(p, k, t + 1, w)
        for t, w in S.items():     # the maximum sits at rank k
            g = w*(F(1, k) if restart else 1)
            if k == 1: finish(1, 0, t + 1, g)
            else: put(W[1], (k, k - 1), t + 1, g)
    return [fin.get(t, F(0)) for t in range(1, n + 1)]
# values from the exact table published with the problem (pmf.json of the proposers' note)
TABLE = {3: "0 2/9 7/9", 4: "0 1/32 161/288 59/144", 5: "0 2/625 35731/120000 12797/24000 199/1200",
         6: "0 1/3888 236737/1620000 4769363/9720000 199541/648000 11/200"}
def lifetime(U):                   # U decreasing, exact numbers, right limit of the load
    n = len(U); C = max((i + 1)*u for i, u in enumerate(U)); k = n; t = 0
    while k: k = sum(1 for u in U if u*k > C); t += 1
    return t
def check2():
    ok = all(exact_law(n) == [F(x) for x in s.split()] for n, s in TABLE.items())
    ok &= all(sum(exact_law(n)) == 1 for n in range(1, 13))
    law = [float(x) for x in exact_law(12)]
    rng = random.Random(5); m = 40000; cnt = [0]*13
    for _ in range(m): cnt[lifetime(sorted((rng.getrandbits(60) for _ in range(12)), reverse=True))] += 1
    chi = max(abs(cnt[t] - m*law[t - 1])/math.sqrt(m*law[t - 1] + 1) for t in range(1, 13))
    return ok and chi < 5, chi

# ---------------------------------------------------------------- claim 3: pathwise lemmas
def pathwise(trials=400, broken=False):
    rng = random.Random(11)
    for tr in range(trials):
        n = rng.randint(2, 60)
        E = [rng.randint(1, 10**9) if rng.random() < .8 else rng.randint(1, 10**7) for _ in range(n)]
        H = [0]*(n + 2)
        for k in range(n, 0, -1): H[k] = H[k + 1] + E[k - 1]
        C = max(k*H[k] for k in range(1, n + 1)); r = max(range(1, n + 1), key=lambda k: k*H[k])
        f = [0] + [sum(1 for j in range(1, n + 1) if H[j]*k > C) for k in range(1, n + 1)]
        X = [None] + [F(C, H[k]) - k for k in range(1, n + 1)]
        def nu(a, b):
            i = 0
            while a > b: a = f[a]; i += 1
            return i
        T = nu(n, 0)
        if T != lifetime([H[k] for k in range(1, n + 1)]) or f[r] != r - 1: return False
        for k in range(1, n + 1):
            j = f[k]
            if j >= k or not X[j + 1] >= k - j - 1 or (j >= 1 and not k - j > X[j]): return False
        for _ in range(20):
            a, b, c = sorted((rng.randint(0, n) for _ in range(3)), reverse=True)
            s = nu(a, b) + nu(b, c)
            if nu(a, c) > s or (nu(a, c) < s - (0 if broken else 1)): return False
        M = rng.randint(r, n); k = r; u = 0     # up chain
        while True:
            k = C//H[k] + 1
            if k > M: break
            u += 1
            if k > n: break
        if nu(M, r - 1) > u + 1: return False
        c = C + rng.randint(1, C)                 # larger load, fewer rounds
        k = n; t = 0
        while k: k = sum(1 for j in range(1, n + 1) if H[j]*k > c); t += 1
        if t > T: return False
    return True

# ---------------------------------------------------------------- claim 4: one step inequalities
def down_step(lams=('1e-3', '1e-4', '1e-6'), tilt=1):
    """e^lam E[H']<=H e^{D w}: separate inequalities for F1=D e^{-alpha(p)D} and F2=1-e^{-50 lam D}."""
    for ls in lams:
        lam = mp.mpf(ls); n = 1000/lam**3
        for i in range(-34, 35):
            eh = lam*i/2; k = n/2; kap = k*mp.exp(eh/2); al = tilt*lam + eh
            for D in [1, 2, 3, 4, 7, 20, 100, 10**3, 10**4, 10**5, 10**6, 10**8]:
                p = k + D; mu = kap**2/(p*k); alp = tilt*lam + 2*mp.log(kap/p)
                lr = lam + mp.log(mu) - al + D*(alp - mu*(1 - mp.exp(-al)))
                if lr > D*((lam**2 - eh**2)/2 + 1000*lam**3): return False
                s = 50*lam; new = 1 - mp.exp(-mu*D*(1 - mp.exp(-s))); old = 1 - mp.exp(-s*D)
                if mp.exp(lam)*new > old*(1 if lam*D <= mp.mpf('0.01') else 1 + 2*lam): return False
    return True
XG, WG = np.polynomial.legendre.leggauss(300)
def gint(m, fun):
    lo = max(0., m - 12*math.sqrt(m) - 5); hi = m + 12*math.sqrt(m) + 45
    x = lo + (hi - lo)*(XG + 1)/2
    return (hi - lo)/2*np.sum(WG*np.exp(-x + (m - 1)*np.log(x) - gammaln(m))*fun(x))
def walk(Q, eps, k):
    """alive walk over D steps: law of the Poisson count at the last time, end time, E[min(D,T)]"""
    c = (k*math.exp(-eps/2))**2; D = int(k*k*Q/(c - k*Q)) + 1
    p = np.zeros(D + 1); p[0] = 1.; t = -Q; tp = 0.; ET = 0.; J = np.arange(D + 1)
    for i in range(1, D + 1):
        ET += p.sum(); l = k + i - 1.; t += c/(l*(l + 1))
        if t > tp:
            p = np.convolve(p, np.exp(-(t - tp) + J*math.log(t - tp) - gammaln(J + 1.)))[:D + 1]; tp = t; p[i:] = 0
    return p, max(-t, 0.), D, ET
QS = (0, .01, .3, .7, .99, 1.01, 1.5, 1.99, 2.5, 2.99, 3.9, 5.95, 7.9, 10.95, 15.9, 30.9, 60.9, 120.9, 250.9)
def up_step(lam=1e-3, delta=.1, B=160., sig=60., es=(-17, -10, -3, -1, -.3, 0, .3, 1, 3, 10, 17)):
    k = int(5e3/lam**3); minr = 9.
    for e in es:
        eps = e*lam; a = (1 + delta)*lam + eps
        F1 = lambda q: (q + 2 + B*lam*np.sqrt(q + 2))*np.exp(-a*q)
        F2 = lambda q: 1 - np.exp(-sig*lam*(q + 2))
        for Q in QS:
            p, off, D, ET = walk(Q, eps, k); minr = min(minr, ET/(Q + 2))
            s1 = s2 = 0.
            for N in range(D):
                if p[N] > 1e-18: s1 += p[N]*gint(D - N, lambda g: F1(g + off)); s2 += p[N]*gint(D - N, lambda g: F2(g + off))
            w = max(0, lam**2 - eps**2)/2 + 2*delta*lam**2
            if math.exp(lam)*s1 > F1(Q)*math.exp(D*w)*(1 + 1e-11): return False, minr
            lim = 1. if lam*(Q + 2) <= 1/(2*sig) else 1 + 2*lam
            if math.exp(lam)*s2 > F2(Q)*lim*(1 + 1e-11): return False, minr
    return True, minr

# ---------------------------------------------------------------- claim 5: entropy of the lower bound
def lower_identities(shift=0):
    y, E = sp.symbols('y e', positive=True)
    phi = y*sp.exp(-y); b = sp.diff(sp.log(phi), y)
    dens = 4*y**2*sp.exp(-2*y)
    ok = sp.simplify(b - (1/y - 1)) == 0 and sp.simplify(sp.diff(phi, y, 2)/phi - (1 - 2/y)) == 0
    ok &= sp.integrate(dens, (y, 0, sp.oo)) == 1 and sp.integrate(dens/y, (y, 0, sp.oo)) == 1 + shift
    ent = sp.integrate(sp.expand((b - E)**2*dens/2), (y, 0, sp.oo))
    return bool(ok and sp.simplify(ent - (1 + E**2)/2) == 0)
def crossing(z, x0, J, side):
    """side -1: P(some j<=J: G_j <= (1-z)(j-x0)).  side +1: P(some j<=J: G_j >= j(1+z)+x0). G_j=sum of j Exp(1)."""
    size = 1500
    if side < 0:                   # alive: N(t_j) <= j-1 with t_j=(1-z)(j-x0)
        p = np.zeros(size); p[0] = 1.; tp = 0.; base = 0
        g = np.arange(size)
        for j in range(1, J + 1):
            t = (1 - z)*(j - x0)
            if t <= 0: continue
            p = np.convolve(p, np.exp(-(t - tp) + g*math.log(t - tp) - gammaln(g + 1.))[:60])[:size]; tp = t
            p[max(0, j):] = 0
        return 1 - p.sum()
    p = np.zeros(size)             # s_j = barrier - G_j on a grid is avoided: use counts, alive: N(j(1+z)+x0) >= j
    t = (1 + z) + x0; g = np.arange(size)
    p = np.exp(-t + g*math.log(t) - gammaln(g + 1.)); p[:1] = 0
    ker = np.exp(-(1 + z) + g*math.log(1 + z) - gammaln(g + 1.))[:60]
    for j in range(2, J + 1):
        p = np.convolve(p, ker)[:size]; p[:min(j, size)] = 0
    return 1 - p.sum()
def check5():
    ok = lower_identities()
    for lh in (.4, .2, .1):
        J = 1000; a = crossing(lh/2, 4/lh, J, -1); b = crossing(lh/2, 1/lh, J, 1)
        ok &= a <= math.exp(-4*(1 - lh/2)) and b <= math.exp(-.5)
    return ok
def density_ratio():
    """Lemma 4: max of the Gamma(q') density over the Gamma(q) density at its mean is at most 2 when q'-1>=q/3."""
    w = 0
    for q in (30, 100, 1000, 10**5, 10**8):
        for qq in {q//3 + 2, q//2, 2*q//3, q - 1}:
            top = mp.exp((qq - 1)*mp.log(qq - 1) - (qq - 1) - mp.loggamma(qq)); bot = mp.exp((q - 1)*mp.log(q) - q - mp.loggamma(q))
            w = max(w, top/bot)
    return w <= 2, w

if __name__ == "__main__":
    claim(1, constants(), "constants of the theorem: N/6 (upper exponent), N/3 (cost), N/(2 lambda)=b, N/3=(2 sqrt2/3) b^1.5/sqrt n. The limit itself is proved in proof.md")
    r, chi = check2()
    claim(2, r, f"finite path formula: exact match with the published law for n=3..6, total mass 1 for n<=12, simulation at n=12 (largest deviation {chi:.2f} sigma)")
    claim(3, pathwise(), "round counts, the upward chain and the landing bounds on 400 exact random samples")
    d = down_step(); (u, minr) = up_step(); (dr, w) = density_ratio()
    claim(4, d and u and dr, f"one step inequalities of the two chains on grids of states, density ratio {float(w):.3f} <= 2 on test sizes. For all states, with lambda below a threshold set by delta and eta, they rest on proof.md")
    claim(5, check5(), "identities of the tilted diffusion (one round per unit, cost (1+e^2)/2), and crossing bounds at three slopes up to 1000 steps")
    neg = [not constants(F(1, 5)), sum(exact_law(5, restart=False)) != 1, not pathwise(broken=True),
           not down_step(tilt=.5), not up_step(B=0.)[0], not lower_identities(1)]
    print("NEGATIVE CONTROLS (each wrong input must fail):", neg)
    ok_all &= all(neg)
    sys.exit(0 if ok_all else 1)
