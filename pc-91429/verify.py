#!/usr/bin/env python3
"""Checks for: S_m(eps)^(1/m)/eps -> (1+s)/2 (7/10 for s=2/5) along every joint limit.  Run: python3 -I verify.py
Each claim line says what the program tests and what rests on the written proof (proof.md)."""
import sys, random, platform
from fractions import Fraction as Q
from math import comb, factorial
import numpy as np
import mpmath
from mpmath import mp, mpf, mpc, iv
mp.dps = 60; iv.dps = 40
random.seed(20261229)
RES = {}
def report(n, ok, tested, proof):
    RES[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  tested: {tested}  [written proof: {proof}]", flush=True)

# ---------------------------------------------------------------- the transform T and its Cauchy data
def fb(a, n):                                   # generalized binomial, exact for Fraction input
    r = Q(1)
    for i in range(n): r = r*(a-i)/(i+1)
    return r
SER = {}
def ser(k, N):                                  # cos(k psi) and cos(k psi)/cos(psi) as series in sin(psi)^2, exact
    if (k, N) not in SER:
        e = [Q(1)]
        for n in range(N): e.append(e[-1]*Q((2*n)**2-k*k, (2*n+1)*(2*n+2)))
        h = [fb(Q(-1, 2), n)*(-1)**n for n in range(N+1)]
        SER[k, N] = e, [sum(e[i]*h[n-i] for i in range(n+1)) for n in range(N+1)]
    return SER[k, N]
def data(j, k, N):
    """T[mu^j e^{ik phi}] at z=0 is e^{ik th} rho^|k| sum f_l u^l, its z-derivative is -i e^{ik th} rho^|k| sum g_l u^l. Exact f,g to order N."""
    k = abs(k); e, c = ser(k, N+1); f = [Q(0)]*(N+1); g = [Q(0)]*(N+1); h = Q(1, 2)
    for n in range(N+1):
        if j+n <= N:
            a = (-h)**j*c[n]*fb(j-h, j+n)*Q(-2)**(j+n)
            for p in range(N-j-n+1): f[j+n+p] += a*fb(-n-h-Q(k, 2), p)*2**p
        if 1 <= j+n <= N+1:
            a = (2*j-1)*(-h)**j*e[n]*fb(j-3*h, j-1+n)*Q(-2)**(j-1+n)
            for p in range(N-j-n+2): g[j-1+n+p] += a*fb(-n-Q(k, 2), p)*2**p
    return f, g
def lap(g, k):                                  # planar Laplacian of (x+iy)^k g(u), k>=0, u=(rho^2-1)/2
    n = len(g); d = [(i+1)*g[i+1] for i in range(n-1)]+[0]; dd = [(i+1)*d[i+1] for i in range(n-1)]+[0]
    return [2*(k+1)*d[i]+dd[i]+(2*dd[i-1] if i else 0) for i in range(n)]
def table(F, G, k):                             # harmonic extension: list of (power of z, coefficients in u)
    out = []; n = 0
    while any(F) or any(G):
        out.append((2*n, [(-1)**n*x/factorial(2*n) for x in F])); out.append((2*n+1, [(-1)**n*x/factorial(2*n+1) for x in G]))
        F, G = lap(F, abs(k)), lap(G, abs(k)); n += 1
    return out
def ext(F, G, k, rho, th, z):
    u = (rho*rho-1)/2
    return sum(z**n*mpmath.polyval(c[::-1], u) for n, c in table(F, G, k))*rho**abs(k)*mpmath.expj(k*th)
def contour(fun, rho, th, z, M=300):            # definition of T on the circle |psi|=1
    t = mpc(0)
    for i in range(M):
        p = mpmath.expjpi(mpf(2*i)/M); ze = rho*mpmath.cos(p)+1j*z; sp = mpmath.sin(p)
        t += fun((ze**2-1)/2, th+p)/(sp*mpmath.sqrt((1-ze**2)/sp**2))*p
    return t/M
def segment(fun, rho, th, z, M=120):            # collapsed formula, t w runs over the segment [0,w]
    w = rho-1+1j*z; t = mpc(0)
    for i in range(M):
        x = mpmath.cos(mp.pi*(i+mpf(1)/2)/M); ps = 2*mpmath.asin(x*mpmath.sqrt(w/2/rho)); q = 1-x*x
        t += fun(q*w+q*q*w*w/2, th+ps)/mpmath.sqrt(rho)/mpmath.cos(ps/2)/mpmath.sqrt(1+q*w/2)
    return t/M
def quad_O(f, x, y, z, n):                      # z E f(x+i z xi, y+i z eta), exact for polynomials of degree < 2n
    nodes, wts = GL[n]; M = 2*n+1; t = mpc(0)
    for a, wa in zip(nodes, wts):
        q = mpmath.sqrt(1-a*a)
        for i in range(M):
            c = mpmath.expjpi(mpf(2*i)/M); t += wa*f(x+1j*z*q*c.real, y+1j*z*q*c.imag)
    return z*t/2/M
def gl(n):
    xs = []; ws = []
    for i in range(n):
        x = mpmath.cos(mp.pi*(i+mpf(3)/4)/(n+mpf(1)/2))
        for _ in range(8):
            p0, p1 = mpf(1), x
            for l in range(2, n+1): p0, p1 = p1, ((2*l-1)*x*p1-(l-1)*p0)/l
            dp = n*(x*p1-p0)/(x*x-1); x -= p1/dp
        xs.append(x); ws.append(2/((1-x*x)*dp*dp))
    return xs, ws
GL = {n: gl(n) for n in (8, 12)}

def claim1():
    worst = mpf(0)
    for j, k in ((0, 0), (1, 0), (0, 3), (3, 2), (4, -5), (2, 7), (6, 1)):
        rho, th, z = 1+mpf(random.uniform(-.01, .01)), mpf(random.uniform(-3, 3)), mpf(random.uniform(.002, .008))
        f, g = data(j, k, 26); F = [mpf(x.numerator)/x.denominator for x in f]; G = [-1j*mpf(x.numerator)/x.denominator for x in g]
        fun = lambda mu, ph: mu**j*mpmath.expj(k*ph)
        a, b, c = ext(F, G, k, rho, th, z), contour(fun, rho, th, z), segment(fun, rho, th, z)
        worst = max(worst, abs(a/b-1), abs(c/b-1))
    w2 = mpf(0)
    for m in range(1, 8):                        # Im T[mu^m] = g_m O[u^(m-1)]
        gm = (2*m-1)*fb(Q(2*m-3, 2), m-1)/2
        rho, th, z = 1+mpf(random.uniform(-.03, .03)), mpf(random.uniform(-3, 3)), mpf(random.uniform(.002, .03))
        lhs = contour(lambda mu, ph: mu**m, rho, th, z).imag
        rhs = mpf(gm.numerator)/gm.denominator*quad_O(lambda X, Y: ((X*X+Y*Y-1)/2)**(m-1), rho*mpmath.cos(th), rho*mpmath.sin(th), z, 8)
        w2 = max(w2, abs(rhs-lhs)/abs(lhs))
    # negative control: reflecting the cone (z -> -z) must break the agreement
    bad = abs(segment(lambda mu, ph: mu**3*mpmath.expj(2*ph), mpf('1.01'), mpf('.3'), mpf('-.007'))/contour(lambda mu, ph: mu**3*mpmath.expj(2*ph), mpf('1.01'), mpf('.3'), mpf('.007'))-1)
    ok = worst < mpf(10)**-30 and w2 < mpf(10)**-40 and bad > .1
    print(f"  T by contour, by segment and by harmonic extension of exact Cauchy data: max relative gap {mpmath.nstr(worst,3)}. Im T[mu^m] against g_m O[u^(m-1)], m=1..7: {mpmath.nstr(w2,3)}. Wrong cone gap {mpmath.nstr(bad,3)}")
    report(1, ok, "agreement of three formulas for T to 1e-30 in 60-digit arithmetic at random points, and the polynomial identity for m<=7", "Lemmas 2 to 4")

# ---------------------------------------------------------------- removed part q
def Rn(n):                                      # coefficients of omega^(n-2p) L^p in alpha^n+beta^n
    a, b = {0: 2}, {0: 1}
    if n == 0: return a
    for _ in range(n-1):
        c = dict(b)
        for p, v in a.items(): c[p+1] = c.get(p+1, 0)-v
        a, b = b, c
    return b
def power_sum(m, lo, hi):                       # sum_{lo<=r<hi} binom(m,r) L^r R_{m-2r}, middle term with weight 1/2; dict: power of L -> coeff
    acc = {}
    for r in range(lo, min(hi, m//2+1)):
        for p, v in Rn(m-2*r).items(): acc[r+p] = acc.get(r+p, 0)+Q(comb(m, r)*v, 2 if 2*r == m else 1)
    return {p: v for p, v in acc.items() if v}
def claim2():
    ok = True; big = 0
    for m in range(1, 41):
        ok &= power_sum(m, 0, m) == {0: 1}
        for r0 in range(1, m//2+1):
            q = power_sum(m, r0, m); ok &= min(q) >= r0 and max(q) <= m//2
            # l1 norm of the Fourier coefficients of L is at most 1/2, so sum |q_jk| <= sum |coeff| 2^-p
            t = sum(abs(v)*Q(1, 2**p) for p, v in q.items())/2**m; big = max(big, t); ok &= t <= 2
    n_out = 0; worst = -1.
    for _ in range(20000):
        s = random.uniform(.01, 1); c = (1-s*s)**.5; e = 10**random.uniform(-14, -4); a = random.uniform(0, 7); b = random.uniform(0, 7); t = random.random()
        W = np.cos(a)*np.cos(b)+(c*np.sin(a)+1j*s)*np.sin(b); L = (c+1j*s*np.sin(a))**2/4
        A = (np.cos(a)+s-1j*c*np.sin(a))/2; B = (np.cos(a)-s+1j*c*np.sin(a))/2
        ok &= abs(A*B-L) < 1e-14 and abs(abs(A)-(1+s*np.cos(a))/2) < 1e-14 and abs(abs(B)-(1-s*np.cos(a))/2) < 1e-14
        om = t*W+2*e*np.exp(1j*random.uniform(0, 7)); L2 = (c+1j*s*np.sin(a+1.6*e**.5*np.exp(1j*random.uniform(0, 7))))**2/4
        worst = max(worst, max(abs(np.roots([1, -om, L2])))-(1+s)/2-e**.25)
    ok &= worst <= 1e-9
    # negative control: with s replaced by a smaller value in the bound the test must fail
    s = .4; W = 1.; bad = max(abs(np.roots([1, -W, (1-s*s)/4])))-(1+.3)/2
    ok &= bad > 0
    print(f"  omega^m identity exact for m<=40. max sum|q|/2^m = {float(big):.4f} (allowed 2). Roots minus ((1+s)/2+eps^(1/4)): max {worst:.2e}. Wrong constant fails by {bad:.3f}")
    report(2, ok, "exact identity, degree, frequency and coefficient sum for m<=40, and 20000 random perturbed roots", "Lemmas 5 and 6")

# ---------------------------------------------------------------- explicit upper bound: constants and instances
def constants():
    I = iv.mpf; e1 = iv.exp(1); ch = (e1+1/e1)/2; sh = (e1-1/e1)/2; r = I(1)/20; eps = iv.exp(-24); ok = True
    def le(name, a, b):
        nonlocal ok
        good = a.b <= I(b).a if hasattr(I(b), 'a') else False
        ok &= bool(good); print(f"    {name}: {mpmath.nstr(mpf(a.b),8)} <= {b}  {'ok' if good else 'BAD'}")
    dz = r*(ch+1)*(2*ch+r*(ch+1)); lowS = (2-sh)**2-dz
    le("|E| on |psi|=1", dz/(2-sh)**2, '0.61'); le("1/|S|", 1/iv.sqrt(lowS), '1.93'); le("|mu|", (sh**2+dz)/2, '0.9')
    le("e/sqrt(0.92)", e1/iv.sqrt(I('0.92')), '3'); le("|rho-1| for |u|<=1/25", I('0.08')/(1+iv.sqrt(I('0.92'))), '0.05')
    le("200 e^-6", 200*iv.exp(-6), '0.5'); le("coefficient base x+1/(2x), x=(1+sqrt3)/2", (1+iv.sqrt(I(3)))/2+1/(1+iv.sqrt(I(3))), '2')
    le("|w|+|w|^2 terms /eps", 1+(1+eps)**2/2, '1.6'); le("psi/sqrt(eps)", 2*iv.sqrt(I('0.51'))*I('1.01'), '1.5')
    le("root perturbation/sqrt(eps)", I('2.5')*iv.sqrt(eps)+I('0.83'), '1')
    le("prefactor", 1/(iv.sqrt(1-eps)*iv.sqrt(1-eps)*iv.sqrt(1-eps)), '1.001')
    le("4 m^1.5 (50 e^-12)^m at m=4", 32*(50*iv.exp(-12))**4, '0.01'); le("total constant", 5*(I('2.002')+164), '840')
    # numerical extremes of the contour bounds, independent of the estimates
    m1 = 9; m2 = 0
    for _ in range(20000):
        p = np.exp(1j*random.uniform(0, 7)); x, y = [.05*np.exp(1j*random.uniform(0, 7)) for _ in 'ab']; v = 1-((1+x)*np.cos(p)+1j*y)**2
        m1 = min(m1, abs(v)); m2 = max(m2, abs(v))
    ok &= m1 >= 1/1.93**2 and m2 <= 1.8
    print(f"    sampled |1-zeta^2| on the polydisc: [{m1:.4f}, {m2:.4f}] inside [{1/1.93**2:.4f}, 1.8]")
    return ok
def exact(v):                                   # the binary number stored in an mpf, as a Fraction
    sg, man, ex, _ = mpf(v)._mpf_; r = Q(int(man))*(Q(2)**ex); return -r if sg else r
def build(m, r0, s, eps):
    """The polynomial p of Section 4 for rational s, eps. Its Cauchy coefficients are rounded once to 60 digits and are exact rational
    numbers from then on, so p is an exact admissible polynomial and Lemma 1 applies to it whatever the rounding was.
    Returns for each k an exact table {(n,l): value} with p = Im sum_k (x+-iy)^|k| sum_(n,l) i^(n mod 2) C[n,l] (z/eps)^n (u/eps)^l, and p(pole)."""
    sm, em = mpf(s.numerator)/s.denominator, mpf(eps.numerator)/eps.denominator
    c = mpmath.sqrt(1-sm*sm); e = {-1: -sm/4, 0: c/2, 1: sm/4}      # sqrt(L) = (c + i s sin)/2
    def conv(a, b):
        d = {}
        for x, v in a.items():
            for y, w in b.items(): d[x+y] = d.get(x+y, 0)+v*w
        return d
    ell1 = conv(e, e); ell = {0: {0: mpf(1)}}
    for p in range(1, m//2+1): ell[p] = conv(ell[p-1], ell1)
    FG = {0: [[mpf(0)]*(m+1), [mpf(0)]*(m+1)]}                       # H-data F, z-derivative data i*G, both real
    for p, v in power_sum(m, r0, m).items():
        j = m-2*p
        for ak in range(0, 2*p+1):
            f, g = data(j, ak, m)
            for k in {ak, -ak}:
                cf = mpf(v.numerator)/v.denominator*ell[p].get(k, 0)*em**(-j)
                FG.setdefault(k, [[mpf(0)]*(m+1), [mpf(0)]*(m+1)])
                for l in range(m+1):
                    if 2*l+ak <= 2*m-1: FG[k][0][l] -= cf*mpf(f[l].numerator)/f[l].denominator
                    if 2*l+ak <= 2*m-2: FG[k][1][l] += cf*mpf(g[l].numerator)/g[l].denominator
    gm = (2*m-1)*fb(Q(2*m-3, 2), m-1)/2; FG[0][1][m-1] += mpf(gm.numerator)/gm.denominator*em**(-m)
    out = {}; pole = Q(0)
    for k, (F, G) in FG.items():
        T = {}
        for n, co in table([exact(v) for v in F], [exact(v) for v in G], k):
            for l, v in enumerate(co):
                if v:
                    assert 2*l+n+abs(k) <= 2*m-1                     # total degree at most 2m-1
                    T[n, l] = v*eps**(n+l)
                    if k == 0 and n % 2: pole += v*Q(-1, 2)**l       # u=-1/2, z=1. Real terms (n even) drop out of Im
        out[k] = T
    return out, abs(pole)

# Midpoint-radius arithmetic on arrays of doubles. A pair (mid, rad) contains every exact value within rad of mid.
# UL = 2^-53. Each rounded operation has error at most UL*|result| (times 4 for a complex product) or below TINY. The radius itself is
# computed in doubles, and the factor INF covers the rounding of these few nonnegative operations.
UL = 2.**-53; TINY = 1e-290; INF = 1+1e-10
def b_add(a, b): m = a[0]+b[0]; return m, (a[1]+b[1]+UL*abs(m)+TINY)*INF
def b_mul(a, b):
    m = a[0]*b[0]; return m, (abs(a[0])*b[1]+a[1]*abs(b[0])+a[1]*b[1]+4*UL*abs(a[0])*abs(b[0])+TINY)*INF
def b_iv(v):                                    # enclosure of an interval, or list of intervals
    v = v if isinstance(v, list) else [v]; mid = [float(mpf(x.mid)) for x in v]
    rad = [float(max(abs(mpf(x.b)-mm), abs(mpf(x.a)-mm)))*INF+TINY for x, mm in zip(v, mid)]
    return np.array(mid), np.array(rad)
def iq(q): return iv.mpf(q.numerator)/q.denominator
def b_powers(a, n):                             # columns a^0 .. a^n
    P = [(np.ones_like(a[0]), np.zeros(a[0].shape))]
    for _ in range(n): P.append(b_mul(P[-1], a))
    return np.stack([p[0] for p in P], 1), np.stack([p[1] for p in P], 1)
def surface(C, m, s, eps, ca, sa, cb, sb):
    """Enclosure (mid, rad) of p at surface points, from enclosures of cos a, sin a, cos b, sin b."""
    c = b_iv(iv.sqrt(1-iq(s)**2)); S = b_iv(iq(s)); e = b_iv(iq(eps)); half = (np.array([.5]), np.array([0.]))
    x = b_add(ca, b_mul(e, cb)); csb = b_mul(c, sb); y = b_add(sa, b_mul(e, csb)); Z = b_mul(S, sb)
    U = b_add(b_add(b_mul(ca, cb), b_mul(sa, csb)), b_mul(b_mul(e, half), b_add(b_mul(cb, cb), b_mul(csb, csb))))
    Up, Ur = b_powers(U, m); Zp = b_powers(Z, 2*m-1)
    w = (x[0]+1j*y[0], (x[1]+y[1])*INF); R = [(np.ones_like(w[0]), np.zeros(w[1].shape))]
    for _ in range(2*m-1): R.append(b_mul(R[-1], w))
    tot = (np.zeros(ca[0].shape), np.zeros(ca[0].shape))
    for k, T in C.items():
        nz = max((n for n, l in T), default=-1)+1; nl = max((l for n, l in T), default=0)+1
        if not nz: continue
        M = np.zeros((nl, nz))
        for (n, l), v in T.items(): M[l, n] = float(v)                # correctly rounded, or below TINY in modulus
        aM = abs(M); g = (nl+4)*UL*1.01                               # dot product of length nl, any order of summation, and the rounding of M
        H0 = Up[:, :nl]@M; H1 = ((Ur[:, :nl]@aM+g*(abs(Up[:, :nl])@aM))*INF+1e-280)*INF
        part = [None, None]
        for n in range(nz):
            q = b_mul((H0[:, n], H1[:, n]), (Zp[0][:, n], Zp[1][:, n])); part[n % 2] = q if part[n % 2] is None else b_add(part[n % 2], q)
        r = R[abs(k)]; re = (r[0].real, r[1]); im = (r[0].imag if k >= 0 else -r[0].imag, r[1])
        if part[0] is not None: tot = b_add(tot, b_mul(part[0], im))  # Im(r*(E+iO)) = Im r * E + Re r * O
        if part[1] is not None: tot = b_add(tot, b_mul(part[1], re))
    return tot
def trig_iv(xs): return b_iv([iv.cos(x) for x in xs]), b_iv([iv.sin(x) for x in xs])
def grid_max(C, m, s, eps):                     # upper bound for |p| on the grid of 8N x 8N points, N=2m-1
    M = 8*(2*m-1); (c, cr), (sn, sr) = trig_iv([2*iv.pi*i/M for i in range(M)]); best = 0.
    for i in range(0, M, 16):
        sl = slice(i, min(i+16, M)); q = sl.stop-i; rep = lambda v: np.repeat(v[sl], M); til = lambda v: np.tile(v, q)
        v, r = surface(C, m, s, eps, (rep(c), rep(cr)), (rep(sn), rep(sr)), (til(c), til(cr)), (til(sn), til(sr)))
        best = max(best, float((abs(v)+r).max()*INF))
    return best
COS2 = Q(85355, 100000)                         # lower bound for cos^2(pi/8) = (2+sqrt 2)/4
assert (4*COS2-2)**2 < 2
def certified_rate(m, r0, s, eps):
    """Exact rational upper bound for S_m(eps)/eps^m: enclosed grid maximum over cos^2(pi/8), divided by the exact pole value."""
    C, pole = build(m, r0, s, eps); return Q(grid_max(C, m, s, eps))/COS2/(pole*eps**m), C, pole
def mp_value(C, s, eps, a, b):                  # the same polynomial at one point, reference for the enclosures. Call with 160 digits: u loses log10(1/eps) digits
    f = lambda q: mpf(q.numerator)/q.denominator; sm, em = f(s), f(eps); c = mpmath.sqrt(1-sm*sm)
    x, y, z = mpmath.cos(a)+em*mpmath.cos(b), mpmath.sin(a)+em*c*mpmath.sin(b), sm*mpmath.sin(b); u = (x*x+y*y-1)/2/em
    return mpmath.fsum((mpc(x, y if k >= 0 else -y)**abs(k)*(1j if n % 2 else 1)*f(v)*z**n*u**l).imag for k, T in C.items() for (n, l), v in T.items())
def H(x): return -x*mpmath.log(x)-(1-x)*mpmath.log(1-x)
def theorem_rate(m, s, l):                      # m-th root of the bound in Theorem 1, eps = e^-l, divided by eps
    return ((1+mpf(s))/2+mpmath.exp(-mpf(l)/4))*mpmath.exp(H(mpf(6)/l))*(840*mpmath.sqrt(m))**(mpf(1)/m)
def theorem_rate_iv(m, s, l):                   # the same in outward-rounded intervals, upper end
    m, l, x = iv.mpf(m), iv.mpf(l), iv.mpf(6)/l; h = -x*iv.log(x)-(1-x)*iv.log(1-x)
    return mpf((((1+iq(s))/2+iv.exp(-l/4))*iv.exp(h+iv.log(840*iv.sqrt(m))/m)).b)
def ceil6(m, eps): return int(mpmath.ceil(6*m/mpmath.log(1/mpf(eps))))
INST = [(4, '2/5', '1e-11'), (8, '2/5', '1e-22'), (10, '2/5', '1e-14'), (12, '2/5', '1e-32'), (12, '1/10', '1e-16'), (12, '9/10', '1e-16'), (14, '1', '1e-19'), (16, '2/5', '1e-14')]
def claim3():
    ok = constants()
    for m, s, e in INST:
        r0 = ceil6(m, e); sv = mpf(Q(s).numerator)/Q(s).denominator; R, C, pole = certified_rate(m, r0, Q(s), Q(e)); eps = mpf(e)
        R = mpf(R.numerator)/R.denominator; pole = mpf(pole.numerator)/pole.denominator
        bound = theorem_rate(m, sv, mpmath.log(1/eps))**m
        sharp = 5*mpmath.sqrt(m)*(mpf('2.002')*((1+sv)/2+eps**(mpf(1)/4))**m*sum(comb(m, r) for r in range(r0))+164*mpf(200)**m*eps**r0)
        # independent evaluation: Im T[omega^m - q] by the segment formula, compared with p
        c = mpmath.sqrt(1-sv*sv); q = power_sum(m, 0, r0); a, b = mpf(random.uniform(0, 6)), mpf(random.uniform(0, 6))
        x, y, z = mpmath.cos(a)+eps*mpmath.cos(b), mpmath.sin(a)+eps*c*mpmath.sin(b), eps*sv*mpmath.sin(b)
        fun = lambda mu, ph: sum(mpf(v.numerator)/v.denominator*((c+1j*sv*mpmath.sin(ph))**2/4)**p*(mu/eps)**(m-2*p) for p, v in q.items())
        ref = segment(fun, mpmath.sqrt(x*x+y*y), mpmath.atan2(y, x), z, 60).imag
        (ca, sa), (cb, sb) = trig_iv([iv.mpf(a)]), trig_iv([iv.mpf(b)]); v, er = surface(C, m, Q(s), Q(e), ca, sa, cb, sb); gap = abs(v[0]-ref); allow = 164*mpf(200)**m*eps**r0+er[0]
        good = R <= sharp <= bound and 2*r0 <= m and gap <= allow and pole*eps**m >= 1/(5*mpmath.sqrt(m)); ok &= bool(good)
        print(f"    m={m} s={s} eps={e} r0={r0}: certified rate {mpmath.nstr(R**(mpf(1)/m),6)}, bound (4.6) allows {mpmath.nstr(sharp**(mpf(1)/m),6)}, Theorem 1 allows {mpmath.nstr(bound**(mpf(1)/m),6)}, |p-Im T| {mpmath.nstr(gap,2)} <= {mpmath.nstr(allow,2)} {'ok' if good else 'BAD'}")
    report(3, ok, "the 13 constants listed above in outward-rounded intervals, and the bounds (4.6) and Theorem 1 on 8 constructed polynomials", "Theorem 1 for all m>=4, eps<=e^-24, 0<s<=1")

# ---------------------------------------------------------------- lower bound ingredients
def claim4():
    ok = True
    for p in range(0, 13):
        for q in range(0, 13):                  # extraction identity (5.3)
            t = sum(Q((-1)**j*comb(p, j)*comb(q, j), comb(p+q-1, j)) for j in range(1, min(p, q)+1))+1
            ok &= t == (0 if p and q else 1)
    for p in range(1, 9):                       # reconstruction identity (5.4): the terms satisfy 4 U_wv = -U_YY
        for j in range(1, 9):
            mult = lambda i: Q((-1)**i*factorial(p), 4**i*factorial(i)*factorial(p+i))
            ok &= 4*(p+j)*j*mult(j) == -mult(j-1)
            ok &= mult(j) == Q((-1)**j, 4**j*factorial(j)*factorial(j-1))*Q(factorial(p)*factorial(j-1), factorial(p+j))
    # tube lemma: scaled points of (1-d)E x [-h/sqrt(eps), h/sqrt(eps)] lie in the region bounded by the surface
    worst = -9.; bad = -9.
    for _ in range(20000):
        s = random.choice((.1, .4, .9, 1.)); c = max(0, 1-s*s)**.5; d = .05; h = d*s/20; e = mpf(10)**random.uniform(-14, -8); a = random.uniform(-h, h); t = random.uniform(0, 6.3)
        for fac in (1-d, 1+d):
            X, Z = fac*np.cos(t), fac*s*np.sin(t); Y = random.uniform(-1, 1)*h/mpmath.sqrt(e); ca, sa = mpmath.cos(a), mpmath.sin(a)
            x1 = ca*(1+e*X)-e*Y*sa; x2 = sa*(1+e*X)+e*Y*ca; y2 = x2-c*e*Z/s
            val = float(((x1-mpmath.sqrt(1-y2*y2))/e)**2+(mpf(Z)/s)**2-1)
            if fac < 1: worst = max(worst, val)
            else: bad = max(bad, val)
    ok &= worst < 0 < bad
    # the limit of S_m/eps^m at fixed m is C_m, so an upper bound at tiny eps must not fall below it
    m = 10; R, _, _ = certified_rate(m, 1, Q(2, 5), Q('1e-30')); R = mpf(R.numerator)/R.denominator; D = mpmath.quad(lambda t: (2-t*t)**(m-1), [0, 1]); Cm = (mpf('1.4')**m-mpf('.6')**m)/(2*m*D)
    ratio = R/Cm; ok &= ratio >= 1
    print(f"  identities (5.3), (5.4) exact for p,q<=12 and p,j<=8. Tube test: max {worst:.3f} < 0, enlarged ellipse (control) reaches {bad:.3f} > 0. Certified upper bound over the fixed-m value C_m at m=10, eps=1e-30: {mpmath.nstr(ratio,6)} (must be at least 1)")
    report(4, ok, "the two exact identities, the tube inclusion on 20000 random points, consistency with the fixed-m value", "Theorem 2, the lower bound (1+s)/2 along every joint sequence")

def claim5():
    ok = True; rows = []
    # printed digits are upper bounds, tested exactly as printed
    for name, m, l, dig in PRINTED5:
        v = theorem_rate_iv(m, Q(2, 5), l); good = v <= mpf(dig); ok &= bool(good); rows.append(f"{name} m={m} log(1/eps)={l}: {mpmath.nstr(v,9)} <= {dig}")
    print("  "+"\n  ".join(rows))
    # negative control: H_0 alone (nothing removed) has pattern Im W^m with |W|=1 reached, rate 1
    a = np.pi/2; m = 41; b = np.linspace(0, 2*np.pi, 4001); W = np.cos(a)*np.cos(b)+(np.sqrt(.84)*np.sin(a)+.4j)*np.sin(b)
    raw = np.abs((W**m).imag).max()**(1/m); ok &= raw > .9; print(f"  control: without the removal step the leading pattern has rate {raw:.4f} > 0.9")
    report(5, ok, "upper bound of Theorem 1 at s=2/5, in outward-rounded intervals, in four regimes of m against log(1/eps)", "the limit is exactly 7/10 (Theorems 1 and 2)")
PRINTED5 = [("slow m", 10**4, 10**8, "0.700820"), ("balanced", 10**6, 10**6, "0.700073"), ("fast m", 10**12, 10**5, "0.700452"), ("both large", 10**9, 10**9, "0.700001")]
PRINTED6 = [(8, 1, '1e-22', "0.65"), (12, 1, '1e-32', "0.66"), (16, 1, '1e-40', "0.67"), (20, 1, '1e-50', "0.68")]
def claim6():
    ok = True; worst = 0.; rel = 0.
    for m, r0, e, dig in PRINTED6:
        R, C, _ = certified_rate(m, r0, Q(2, 5), Q(e)); good = R <= Q(dig)**m; ok &= good       # exact comparison of rational numbers
        bad = R <= (Q(dig)-Q(1, 50))**m; ok &= not bad                                          # control: a bound 0.02 smaller must fail
        v = (mpf(R.numerator)/R.denominator)**(mpf(1)/m)
        print(f"  S_{m}({e}) <= ({dig} eps)^{m}: rate bound {mpmath.nstr(v,7)} {'ok' if good else 'BAD'}, control ({float(Q(dig)-Q(1,50)):.2f} eps)^{m} {'wrongly accepted' if bad else 'rejected'}")
        pts = [(mpf(0), mpf(0)), (mpf(0), mp.pi/2), (mp.pi/2, mpf(0)), (mp.pi/2, mp.pi/2), (mp.pi, mp.pi)]+[(mpf(random.uniform(0, 6.3)), mpf(random.uniform(0, 6.3))) for _ in range(10)]
        cc = lambda f, i: b_iv([f(iv.mpf(q[i])) for q in pts])
        mid, rad = surface(C, m, Q(2, 5), Q(e), cc(iv.cos, 0), cc(iv.sin, 0), cc(iv.cos, 1), cc(iv.sin, 1))
        for q, mm, rr in zip(pts, mid, rad):
            with mp.workdps(160): d = abs(mp_value(C, Q(2, 5), Q(e), *q)-mpf(float(mm)))
            worst = max(worst, float(d/mpf(float(rr)))); rel = max(rel, float(rr))
    ok &= worst <= 1
    print(f"  enclosures against 160-digit values at 60 points (extreme phases included): largest error/radius {worst:.3f} (must be at most 1), largest radius {rel:.1e}")
    report(6, ok, "finite instances: exact rational polynomials, enclosed grid maximum, exact comparison with the printed bound", "the reduction to harmonic polynomials (Lemma 1) and the grid inequality of M. Riesz")

if __name__ == '__main__':
    print("Python", platform.python_version(), "numpy", np.__version__, "mpmath", mpmath.__version__)
    for f in (claim1, claim2, claim3, claim4, claim5, claim6): f()
    print("ALL PASS" if all(RES.get(i) for i in range(1, 7)) else "SOME CLAIM FAILED"); sys.exit(0 if all(RES.get(i) for i in range(1, 7)) else 1)
