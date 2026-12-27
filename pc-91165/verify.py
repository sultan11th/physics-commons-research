#!/usr/bin/env python3
"""Checks for the exponent of the CMB dust ambiguity problem. Run: python3 -I verify.py
Needs sympy and mpmath. Exact integer intervals are used for the enclosure of the exponent.
The other checks test every identity and inequality that proof.md uses. They do not replace the proof."""
import sys, random, math
from math import isqrt
import sympy as sp
import mpmath as mp

random.seed(20261227)
RES = {}
def claim(n, ok, text):
    RES[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)
def info(t): print("   ", t, flush=True)

# ---------------------------------------------------------------- integer intervals, unit 2^-P
P = 420; ONE = 1 << P
class I:
    """interval [lo,hi]*2^-P with integers lo<=hi, every operation rounded outward"""
    def __init__(s, lo, hi=None): s.lo, s.hi = lo, lo if hi is None else hi
    @staticmethod
    def q(n, d=1): return I(n*ONE//d, -((-n*ONE)//d))
    def __add__(s, o): return I(s.lo+o.lo, s.hi+o.hi)
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o): return s+(-o)
    def __mul__(s, o):
        v = [a*b for a in (s.lo, s.hi) for b in (o.lo, o.hi)]
        return I(min(v) >> P, -((-max(v)) >> P))
    def __truediv__(s, o):
        assert o.lo > 0
        v = [(a, b) for a in (s.lo, s.hi) for b in (o.lo, o.hi)]
        return I(min((a << P)//b for a, b in v), max(-((-(a << P))//b) for a, b in v))
    def sqrt(s):
        assert s.lo >= 0
        r = isqrt(s.hi << P)
        return I(isqrt(s.lo << P), r if r*r == s.hi << P else r+1)
    def has(s, x):            # x an mpf
        return mp.mpf(s.lo)/ONE <= x <= mp.mpf(s.hi)/ONE
def atan_inv(n):              # arctan(1/n), alternating series, enclosed by consecutive partial sums
    s = I(0); j = 0
    while True:
        t = I.q(1, (2*j+1)*n**(2*j+1))
        new = s+t if j % 2 == 0 else s-t
        if t.hi <= 1: return I(min(s.lo, new.lo), max(s.hi, new.hi))
        s = new; j += 1
PI = I.q(16)*atan_inv(5)-I.q(4)*atan_inv(239)
def RF(x, y, z):
    """Carlson R_F by duplication. R_F lies between max^(-1/2) and min^(-1/2) of its arguments."""
    for _ in range(215):
        a, b, c = x.sqrt(), y.sqrt(), z.sqrt()
        l = a*b+a*c+b*c
        x, y, z = [(I(v.lo+l.lo, v.hi+l.hi)) for v in (x, y, z)]
        x, y, z = [I(v.lo >> 2, -((-v.hi) >> 2)) for v in (x, y, z)]
    lo, hi = I(min(x.lo, y.lo, z.lo)), I(max(x.hi, y.hi, z.hi))
    return I((I.q(1)/hi.sqrt()).lo, (I.q(1)/lo.sqrt()).hi)
def exponent_interval(x0, x1, b0, b1):
    """bands given as (num,den). a = F(phi,k)/K(k), see proof.md section 2"""
    x0, x1, b0, b1 = [I.q(*v) for v in (x0, x1, b0, b1)]
    p4 = I.q(4)*PI*PI
    f = lambda b, x: p4+b*b*x*x
    s2 = f(b0, x0)/f(b1, x0)
    k2 = (f(b1, x0)*f(b0, x1))/(f(b1, x1)*f(b0, x0))
    one = I.q(1)
    return s2.sqrt()*RF(one-s2, one-k2*s2, one)/RF(I(0), one-k2, one)
def dec(iv, d):               # outward decimal strings
    lo = iv.lo*10**d >> P; hi = -((-iv.hi*10**d) >> P)
    return f"0.{lo:0{d}d}", f"0.{hi:0{d}d}"

def geometry(x0, x1, b0, b1):
    p4 = 4*mp.pi**2
    return -p4/mp.mpf(b0)**2, -p4/mp.mpf(b1)**2, mp.mpf(x0)**2, mp.mpf(x1)**2
def a_quad(x0, x1, b0, b1):
    """same number straight from its definition as a ratio of integrals over the gap"""
    t1, t2, al, be = geometry(x0, x1, b0, b1)
    f = lambda v: 1/mp.sqrt((t2+(al-t2)*mp.sin(v)**2-t1)*(be-t2-(al-t2)*mp.sin(v)**2))
    v0 = mp.asin(mp.sqrt(-t2/(al-t2)))
    return mp.quad(f, [0, v0/2, v0])/mp.quad(f, [0, mp.pi/4, mp.pi/2])

# ---------------------------------------------------------------- claim 1, value of a
def claim1():
    mp.mp.dps = 50; ok = True
    ok &= PI.has(mp.pi)
    for _ in range(60):       # test of the enclosure functions against mpmath, including extremes
        v = [mp.mpf(random.randint(1, 10**9))/10**random.choice([3, 9, 15]) for _ in range(3)]
        mp.mp.dps = 200
        iv = [I(int(mp.floor(t*ONE)), int(mp.ceil(t*ONE))) for t in v]
        val = mp.elliprf(*v); q = v[0]/v[1]; r = mp.sqrt(v[2])
        ok &= RF(*iv).has(val) and (iv[0]/iv[1]).has(q) and iv[2].sqrt().has(r)
        ok &= (iv[0]*(-iv[1])).has(-v[0]*v[1])
        mp.mp.dps = 50
    mp.mp.dps = 200           # zero, tiny and huge arguments of R_F
    for n, d in (((0, 1, 1), (1, 1, 1)), ((0, 1, 1), (1, 10**30, 1)), ((1, 10**9, 3), (10**40, 1, 1)), ((0, 10**9, 1), (1, 1, 10**9))):
        ok &= RF(*[I.q(*t) for t in zip(n, d)]).has(mp.elliprf(*[mp.mpf(t[0])/t[1] for t in zip(n, d)]))
    mp.mp.dps = 50
    a = exponent_interval((1, 1), (6, 1), (1, 8), (1, 5))
    lo, hi = dec(a, 30); info(f"certified: {lo} <= a <= {hi}")
    ok &= I.q(94864023639844292136, 10**20).hi < a.lo and a.hi < I.q(94864023639844292137, 10**20).lo
    mp.mp.dps = 40
    d = abs(a_quad(1, 6, mp.mpf(1)/8, mp.mpf(1)/5)-mp.mpf(a.lo)/ONE); info(f"distance to direct quadrature of the definition: {mp.nstr(d, 3)}")
    ok &= d < mp.mpf(10)**-25
    ok &= I.q(94458, 10**5).hi < a.lo and a.hi < I.q(96172, 10**5).lo
    # negative control: exchanging the two temperatures ends must give a wrong value
    w = a_quad(1, 6, mp.mpf(1)/8, mp.mpf(1)/4); neg = not a.has(w)
    info(f"negative control: band [1/8,1/4] gives {mp.nstr(w, 10)}, rejected: {neg}")
    claim(1, ok and neg, "0.94864023639844292136 < a < 0.94864023639844292137, inside the published bracket (0.94458, 0.96172)")
    return a

# ---------------------------------------------------------------- claim 2, level sets
def q_dq(s, g):
    t1, t2, al, be = g
    def r(u, v):
        c, h = (u+v)/2, (v-u)/2; z = s-c
        return z*mp.sqrt(1-(h/z)**2)
    q = r(t1, t2)*r(al, be)
    return q, q*sum(1/(s-e) for e in g)/2
def randbands(good=True):
    while True:
        b0, b1 = sorted(random.uniform(.05, 4) for _ in 'ab'); x0, x1 = sorted(random.uniform(.05, 20) for _ in 'ab')
        if b1-b0 < .02 or x1-x0 < .02: continue
        if good == (x0*b1 < 2*math.pi and x1*b0 < 2*math.pi): return x0, x1, b0, b1
def claim2():
    mp.mp.dps = 20; ok = True
    # exact identities: Q = Q1 Q2 with Qj = zj^2-rj^2, and q' = z1 q2/q1 + z2 q1/q2
    s, t1, t2, al, be = sp.symbols('s t1 t2 al be')
    z1, z2 = s-(t1+be)/2, s-(t2+al)/2; Q1, Q2 = (s-t1)*(s-be), (s-t2)*(s-al)
    ok &= sp.expand(Q1-z1**2+((be-t1)/2)**2) == 0 and sp.expand(Q2-z2**2+((al-t2)/2)**2) == 0
    ok &= sp.expand(sp.diff(Q1*Q2, s)/2-(z1*Q2+z2*Q1)) == 0      # q q' = z1 q2^2 + z2 q1^2
    n = 0
    for _ in range(400):
        g = geometry(*randbands()); sg = max(g[0]+g[3], g[1]+g[2])/2
        for _ in range(12):
            z = mp.mpc(sg+abs(sg)*mp.mpf(10)**random.uniform(-4, 3), abs(sg)*mp.mpf(10)**random.uniform(-4, 3))
            q, dq = q_dq(z, g); n += 1; ok &= q.imag > 0 and dq.real > 0
    info(f"Im q > 0 and Re q' > 0 at {n} random points of the quadrant, 400 random admissible band pairs: {bool(ok)}")
    bad = 0
    for _ in range(200):
        g = geometry(*randbands()); sg = max(g[0]+g[3], g[1]+g[2])/2
        z = mp.mpc(min(g[0]+g[3], g[1]+g[2])/2-abs(sg)*2, abs(sg)*mp.mpf(10)**random.uniform(-3, 0))
        q, dq = q_dq(z, g); bad += not (q.imag > 0 and dq.real > 0)
    info(f"negative control: far to the left of the quadrant the signs fail at {bad} of 200 points")
    # dilation property for the bands of the problem and two other pairs, by direct integration of omega
    mp.mp.dps = 15; tested = viol = 0
    for bands in ((1, 6, 1/8, 1/5), (3, 6, .5, .9), (2, 5, .5, 2)):
        g = geometry(*bands); t1, t2, al, be = g
        N = mp.quad(lambda v: 2/mp.sqrt((t2+(al-t2)*mp.sin(v)**2-t1)*(be-t2-(al-t2)*mp.sin(v)**2)), [0, mp.pi/4, mp.pi/2])
        a = a_quad(*bands)
        def om(z): 
            z = mp.mpc(z); z = mp.mpc(z.real, abs(z.imag)); f = lambda u: -1/(N*q_dq(u, g)[0])
            return a+mp.quad(f, [mp.mpc(0, 0), mp.mpc(z.real/2, abs(z)/2+z.imag/2), z]).real
        k = 0
        while k < 40:
            z = mp.mpc(random.uniform(-.1*float(be), 1.3*float(be)), random.uniform(.01, 1.0)*float(be)); w = om(z)
            if w < a-0.01: continue
            k += 1; tested += 1
            viol += any(om(z/n**2) < min(w, a)-1e-9 for n in (2, 3, 7))
    ok &= viol == 0
    info(f"omega(s) >= c implies omega(s/n^2) >= c for c <= a: {tested} points tested by direct integration, {viol} violations")
    two_pi = I.q(2)*PI         # hypothesis (1) for the bands of the question, x0 b1 = 1/5 and x1 b0 = 6/8, against 2 pi
    ok &= I.q(1, 5).hi < two_pi.lo and I.q(6, 8).hi < two_pi.lo
    claim(2, ok and bad > 100, "level sets {omega >= c} are convex for omega(sigma*) < c < 1 and stable under s -> s/n^2 for omega(sigma*) < c <= a. Proved in proof.md section 3. Checked here: the algebra, and the signs and the dilation property on samples")

# ---------------------------------------------------------------- claims 3, 4, exact algebra of the two estimates
def exponents():
    a, c1, c2, lam = sp.symbols('a c1 c2 lam', positive=True)
    l2 = (c2-c1)/(1-c1); th = c1/c2; la = (a-c1)/(1-c1); z = lambda e: sp.simplify(e) == 0
    r = {}
    r['loop, primal: lambda2/(1-theta(1-lambda2)) = c2'] = z(l2/(1-th*(1-l2))-c2)
    r['value at 0, primal: lambda_a+(1-lambda_a)c1 = a'] = z(la+(1-la)*c1-a)
    den = 1-th*(1-la)
    r['second branch: t*-a = c1(1-a)(a/c2-1)/((1-c1) den) > 0'] = z(la/den-a-c1*(1-a)*(a/c2-1)/((1-c1)*den))
    r['loop, dual: theta lambda2/(1-theta(1-lambda2)) = c1'] = z(th*l2/(1-th*(1-l2))-c1)
    r['value at a, dual: c1(1-lambda_a)+lambda_a = a'] = z(c1*(1-la)+la-a)
    # control: a wrong interpolation weight must not close the loop
    r['control: weight c2/c1 is rejected'] = not z(l2/(1-(1/th)*(1-l2))-c2)
    return r
EXP = exponents()
def claim3():
    ok = True; mp.mp.dps = 40
    x, tau, s = sp.symbols('x tau s', positive=True)
    e = x**2*sp.diff(2*x**2/(x**2+tau), x, 2)-(4*s*tau*(tau-3*s)/(s+tau)**3).subs(s, x**2)
    ok &= sp.simplify(e) == 0; ok &= sp.series(x**2*sp.diff(sp.exp(x)/(sp.exp(x)-1)**2, x, 2)*x**2, x, 0, 1).removeO() == 6
    info(f"x^2 d^2/dx^2 of one pole term, and s G(s) -> 6 at s = 0: {bool(ok)}")
    worst = 0                 # x^2 F'' = A G + T Psi for a random three-atom mixture, F differentiated numerically
    M = 4000
    for _ in range(4):
        b = [mp.mpf(random.uniform(.125, .2)) for _ in range(3)]; m = [mp.mpf(random.uniform(-1, 1)) for _ in range(3)]
        A = mp.mpf(random.uniform(-1, 1)); X = mp.mpf(random.uniform(1, 6)); S = X*X
        F = lambda t: A*mp.exp(t)/mp.expm1(t)**2+sum(w*c*t/mp.expm1(c*t) for w, c in zip(m, b))
        lhs = S*mp.diff(F, X, 2); G = S*mp.diff(lambda t: mp.exp(t)/mp.expm1(t)**2, X, 2)
        def psi(u): return sum(4*w*u*T*(T-3*u)/(u+T)**3 for w, T in ((w, 4*mp.pi**2/c**2) for w, c in zip(m, b)))
        lead = 4*sum(w*c**2/(4*mp.pi**2) for w, c in zip(m, b))
        rhs = A*G+sum(psi(S/n**2) for n in range(1, M))+S*lead*mp.zeta(2, M)
        worst = max(worst, abs(lhs-rhs))
    ok &= worst < 1e-8; info(f"identity x^2 F'' = A G + T Psi, largest defect {mp.nstr(worst, 3)}")
    from sympy import mobius
    f = lambda u: u/(3+u)+u*u/(5+u*u); L = 60; S = mp.mpf(1)/3     # Mobius inversion, as an identity of Taylor coefficients
    co = [0]+[mp.taylor(f, 0, 12)[j] for j in range(1, 13)]
    d = max(abs(mp.zeta(2*j)*co[j]*sum(int(mobius(n))/mp.mpf(n)**(2*j) for n in range(1, 3000))-co[j]) for j in range(2, 13))
    ok &= d < 1e-9; info(f"Mobius inversion of T on Taylor coefficients of order 2 to 12, defect {mp.nstr(d, 3)}")
    for k in list(EXP)[:3]+list(EXP)[5:]: info(f"{k}: {EXP[k]}"); ok &= EXP[k]
    claim(3, ok, "supporting identities and exponent algebra checked for the upper bound Omega(eps) <= C log(1/eps)^p eps^a. The bound itself is proved in proof.md section 5")
def claim4():
    ok = True; mp.mp.dps = 40
    s, z, b, n, j, lam = sp.symbols('s z b n j lam', positive=True)
    D = lambda f: -2*z*sp.diff(f, z)
    v = D(D(s/(s-z)))-D(s/(s-z)); ok &= sp.simplify(v-2*z*s*(3*s+z)/(s-z)**3) == 0
    ok &= sp.simplify((s*b**2/(s*b**2+4*sp.pi**2*n**2)-s/(s-n**2*z)).subs(z, -4*sp.pi**2/b**2)) == 0
    ker = (1/(j-sp.Rational(1, 2))-1/j)/2; ok &= sp.simplify(ker-1/(2*j*(2*j-1))) == 0
    info(f"kernel of V, the substitution z = -4 pi^2/b^2 and the moments of kappa: {bool(ok)}")
    worst = 0
    for _ in range(4):        # b^2 h''(b)/2 = sum_n V(n^2 z), and U from V, and the contour formula for the integral of g
        X = [mp.mpf(random.uniform(1, 6)) for _ in range(3)]; w = [mp.mpf(random.uniform(-1, 1)) for _ in range(3)]
        B = mp.mpf(random.uniform(.125, .2)); Z = -4*mp.pi**2/B**2
        h = lambda t: sum(c*t*x/mp.expm1(t*x) for c, x in zip(w, X))
        V = lambda u: sum(c*2*u*x*x*(3*x*x+u)/(x*x-u)**3 for c, x in zip(w, X))
        M = 3000; lead = -2*sum(c*x*x for c, x in zip(w, X))/Z
        worst = max(worst, abs(B*B*mp.diff(h, B, 2)/2-sum(V(k*k*Z) for k in range(1, M))-lead*mp.zeta(2, M)))
        U = lambda u: sum(c*x*x/(x*x-u) for c, x in zip(w, X))
        mp.mp.dps = 20; zz = mp.mpc(-3, 2)
        I1 = mp.quad(lambda y: 2*V(zz/y**2)*(y-y*y)/2/y**3, [0, .1, .5, 1])   # lambda = y^-2
        worst = max(worst, abs(I1-U(zz)))
        g = lambda u: 1/(4*mp.sinh(mp.sqrt(u)/2)**2)
        c0, R = mp.mpf(19), mp.mpf(18.5)                                       # circle around [1,36] that leaves out 0
        K = 1500; tot = mp.mpc(0)
        for k in range(K):
            e = R*mp.expjpi(2*mp.mpf(k)/K); u = c0+e; tot += g(u)/u*U(u)*e
        worst = max(worst, abs(-tot/K-sum(c*mp.exp(x)/mp.expm1(x)**2 for c, x in zip(w, X)))); mp.mp.dps = 40
    ok &= worst < 1e-8; info(f"dual identities for random filters, largest defect {mp.nstr(worst, 3)}")
    for k in list(EXP)[3:5]: info(f"{k}: {EXP[k]}"); ok &= EXP[k]
    claim(4, ok, "supporting identities and exponent algebra checked for the lower bound Omega(eps) >= C^-1 log(1/eps)^-p eps^a. The bound itself is proved in proof.md section 6")

# ---------------------------------------------------------------- claim 5, independent numerical test of the conclusion
def nodes(N, dps):
    Z = []
    for i in range(1, N+1):
        z = mp.cos(mp.pi*(i-mp.mpf(1)/4)/(N+mp.mpf(1)/2))
        while True:
            p0, p1 = mp.mpf(1), z
            for k in range(2, N+1): p0, p1 = p1, ((2*k-1)*z*p1-(k-1)*p0)/k
            dp = N*(z*p1-p0)/(z*z-1); d = p1/dp; z -= d
            if abs(d) < mp.mpf(10)**(-dps*.6): break
        Z.append((z, 2/((1-z*z)*dp*dp)))
    return Z
def brackets(x0, x1, b0, b1, es, N):
    """For eps = 10^-e build a mixture and a filter from the regularised least-squares problem. By weak duality they
    give lower <= Omega(eps) <= upper. Suprema are taken on fine grids, so this is evidence and not a certificate."""
    mp.mp.dps = 3*max(es)+40; Z = nodes(N, mp.mp.dps)
    m = lambda a, b: [((a+b)/2+(b-a)/2*z, (b-a)/2*w) for z, w in Z]
    X, B = m(x0, x1), m(b0, b1); k = lambda u: u/mp.expm1(u); g = lambda x: mp.exp(x)/mp.expm1(x)**2
    K = [[mp.sqrt(wx*wb)*k(b*x) for b, wb in B] for x, wx in X]; G = [mp.sqrt(wx)*g(x) for x, wx in X]
    M0 = [[mp.fdot(K[i], K[j]) for j in range(i+1)] for i in range(N)]
    gx = [x0+(x1-x0)*(1-mp.cos(mp.pi*i/90))/2 for i in range(91)]; gb = [b0+(b1-b0)*(1-mp.cos(mp.pi*i/90))/2 for i in range(91)]
    KX = [[k(b*x) for b, _ in B] for x in gx]; KB = [[k(b*x) for x, _ in X] for b in gb]; Gx = [g(x) for x in gx]
    out = []
    for e in es:
        eps = mp.mpf(10)**-e; L = [r[:] for r in M0]; y = []
        for i in range(N):
            Li = L[i]; Li[i] += eps**2
            for j in range(i): Li[j] = (Li[j]-mp.fdot(Li[:j], L[j][:j]))/L[j][j]
            Li[i] = mp.sqrt(Li[i]-mp.fdot(Li[:i], Li[:i])); y.append((G[i]-mp.fdot(Li[:i], y))/Li[i])
        om2 = 1/mp.sqrt(mp.fdot(y, y))
        for i in reversed(range(N)): y[i] = (y[i]-sum(L[j][i]*y[j] for j in range(i+1, N)))/L[i][i]
        w = [mp.sqrt(wx)*v for (x, wx), v in zip(X, y)]; un = sum(c*g(x) for c, (x, _) in zip(w, X)); w = [c/un for c in w]
        up = eps*sum(map(abs, w))+max(abs(mp.fdot(r, w)) for r in KB)
        mu = [-mp.sqrt(wb)*mp.fsum(K[i][j]*y[i] for i in range(N)) for j, (b, wb) in enumerate(B)]
        T = sum(map(abs, mu)); rho = max(abs(Gx[i]+mp.fdot(KX[i], mu)) for i in range(len(gx)))
        out.append((e, *[float(mp.log10(v)) for v in (min(1/T, eps/rho), om2, up)]))
    return out
def claim5(aiv):
    ok = True; q = mp.mpf
    r = brackets(q(1), q(6), q(1)/8, q(1)/5, [6], 24)[0]; ref = math.log10(9.518901345823747476e-6)
    ok &= r[1] < ref < r[3]; info(f"eps 1e-6: bracket [{10**r[1]:.3e}, {10**r[3]:.3e}] contains the published 9.5189e-06: {r[1] < ref < r[3]}")
    rej = []
    for bands, es, N in (((q(1), q(6), q(1)/8, q(1)/5), [15, 30, 45, 60], 60), ((q(3), q(6), q(1)/2, q(9)/10), [15, 30, 45, 60], 72),
                         ((q(2), q(5), q(1)/2, q(2)), [15, 30, 45, 60], 84)):
        mp.mp.dps = 20; a = float(a_quad(*bands)); R = brackets(*bands, es, N)
        for e, lo, o2, up in R: ok &= lo <= o2 <= up and up-lo < 3
        sl = -(R[-1][2]-R[0][2])/(es[-1]-es[0]); fit = sl+math.log(es[-1]/es[0])/((es[-1]-es[0])*math.log(10))
        ok &= abs(fit-a) < .005
        # rival exponent, slit along the whole ray left of t2: limit b0 -> 0 of the closed form, computed in two ways
        p4 = 4*mp.pi**2; u0, u1 = p4+(bands[3]*bands[0])**2, p4+(bands[3]*bands[1])**2
        ray = float(mp.ellipf(mp.asin(mp.sqrt(p4/u0)), u0/u1)/mp.ellipk(u0/u1))
        ok &= abs(ray-a_quad(bands[0], bands[1], q(10)**-8, bands[3])) < 1e-9
        if len(rej) == 1: ok &= abs(fit-ray) > .02
        rej.append(ray)
        info(f"X=[{mp.nstr(bands[0],3)},{mp.nstr(bands[1],3)}] B=[{mp.nstr(bands[2],3)},{mp.nstr(bands[3],3)}]: predicted {a:.5f}, slope {sl:.5f}, "
             f"with one log factor {fit:.5f}, rival {ray:.5f}, log10 bracket at 1e-60 [{R[-1][1]:.2f}, {R[-1][3]:.2f}]")
    info("control: for the second band pair the rival exponent is more than 0.02 away from the fit and is rejected")
    info("for the bands of the question these numbers are too coarse to separate a from the rival. Only the proof decides")
    claim(5, ok and RES.get(1) and RES.get(2) and RES.get(3) and RES.get(4),
          "numerical consistency checked for: the limit exists and equals a. The statement itself is proved in proof.md sections 5 and 6. The grid brackets down to eps = 1e-60 are evidence only")

if __name__ == '__main__':
    aiv = claim1(); claim2(); claim3(); claim4(); claim5(aiv)
    good = all(RES.values()) and len(RES) == 5
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED"); sys.exit(0 if good else 1)
