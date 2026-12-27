#!/usr/bin/env python3
"""Checks for the critical limit Phi(c) of the finite-branch conversion problem.
Run:  python3 -I verify.py          (all claims, one core)
      python3 -I verify.py 2 5      (only the listed claims)
Exact rationals, multiprecision intervals (mpmath.iv) and outward-rounded float intervals are used for every
inequality that enters the proof."""
import sys, os, json, time, random
from fractions import Fraction as Fr
import numpy as np
from mpmath import mp, iv, mpf, findroot
HERE = os.path.dirname(os.path.abspath(__file__))
mp.dps = 160; iv.dps = 160

# ---------------------------------------------------------------- exact polynomials (lists of Fractions)
def pad(p, q): n = max(len(p), len(q)); return p+[Fr(0)]*(n-len(p)), q+[Fr(0)]*(n-len(q))
def add(p, q): p, q = pad(p, q); return [a+b for a, b in zip(p, q)]
def scl(c, p): return [Fr(c)*a for a in p]
def mul(p, q):
    r = [Fr(0)]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q): r[i+j] += a*b
    return r
def der(p): return [i*a for i, a in enumerate(p)][1:] or [Fr(0)]
def integ(p): return [Fr(0)]+[a/(i+1) for i, a in enumerate(p)]
def ev(p, x):
    r = Fr(0)
    for a in reversed(p): r = r*x+a
    return r
def power(p, n):
    r = [Fr(1)]
    for _ in range(n): r = mul(r, p)
    return r
def compose(p, q):
    r = [Fr(0)]
    for a in reversed(p): r = add(mul(r, q), [a])
    return r
def bern(p, l, r):
    """Bernstein coefficients of p on [l,r]: their range encloses the range of p"""
    q = compose(p, [Fr(l), Fr(r)-Fr(l)]); n = len(q)-1
    from math import comb
    return [sum(Fr(comb(i, j), comb(n, j))*q[j] for j in range(i+1)) for i in range(n+1)]
def positive(p, l, r, depth=0):
    b = bern(p, l, r)
    if min(b) > 0: return True
    if depth > 14 or b[0] <= 0 or b[-1] <= 0: return False
    m = (Fr(l)+Fr(r))/2
    return positive(p, l, m, depth+1) and positive(p, m, r, depth+1)

F = lambda *a: [Fr(x) for x in a]
Dpoly = scl(Fr(1, 210), mul(power(F(0, 1), 4), F(175, 217, 77, 11)))     # D(x)
Wp = F(1, 2, 1); Pp = F(0, 2, 1)

# ---------------------------------------------------------------- outward-rounded float intervals (numpy)
class I:
    """interval arrays. Every operation is widened by 2e-15 relative plus 1e-300, more than its rounding error"""
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, float); s.hi = np.asarray(lo if hi is None else hi, float)
    @staticmethod
    def out(lo, hi):
        return I(lo-np.abs(lo)*2e-15-1e-300, hi+np.abs(hi)*2e-15+1e-300)
    @staticmethod
    def c(o): return o if isinstance(o, I) else I.out(np.asarray(o, float), np.asarray(o, float))
    def __add__(s, o): o = I.c(o); return I.out(s.lo+o.lo, s.hi+o.hi)
    __radd__ = __add__
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o): return s+(-I.c(o))
    def __rsub__(s, o): return I.c(o)+(-s)
    def __mul__(s, o):
        o = I.c(o); a = [s.lo*o.lo, s.lo*o.hi, s.hi*o.lo, s.hi*o.hi]
        return I.out(np.minimum.reduce(a), np.maximum.reduce(a))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = I.c(o); assert np.all(o.lo > 0); return s*I.out(1/o.hi, 1/o.lo)
    def pw(s, e):
        """real power of a nonnegative interval, e a float exponent that is exact or whose error is below 1e-16"""
        assert np.all(s.lo > -1e-290) and np.all(s.hi < 1e100) and abs(e) <= 2.5
        # outward: ends below 1e-120 become 0 (lower) or 1e-120 (upper), so no power can underflow or overflow
        s = I(np.where(s.lo < 1e-120, 0., s.lo), np.maximum(s.hi, 1e-120))
        assert e > 0 or np.all(s.lo > 0)          # negative powers need an argument of at least 1e-120
        a, b = s.lo**e, s.hi**e
        lo, hi = (a, b) if e > 0 else (b, a)
        return I(lo*(1-1e-13), hi*(1+1e-13))
def ivf(x):
    """float interval that contains an mpmath interval or number"""
    a, b = (mpf(x.a), mpf(x.b)) if hasattr(x, 'a') else (mpf(x), mpf(x))
    return I(np.nextafter(float(a), -np.inf), np.nextafter(float(b), np.inf))

def Gfl(s):
    """G(s)=[D(x)/(1+x)^3]/[D(8)/729], x=s^2-1, for s inside [sqrt2,sqrt10]. All coefficients positive in x."""
    x = s*s-1.0
    d = x*x*x*x*(x*(x*(11.0*x+77.0)+217.0)+175.0)
    g = d/((s*s)*(s*s)*(s*s))
    return g*(729.0/(8**4*(11*512+77*64+217*8+175.0)))
SQ2 = ivf(iv.sqrt(2))

# ---------------------------------------------------------------- half-cells
def mk(a, b): return iv.mpf([a, b])
def bracket(f, x, r):
    """zero of a decreasing function with interval data"""
    while True:
        if f(iv.mpf(x-r)).a > 0 and f(iv.mpf(x+r)).b < 0: return mk(x-r, x+r)
        r *= 2
        if r > 1e-3: raise ValueError('no bracket')
def halfcells(M):
    """enclosures (a(m), v_m, kappa_m, t_{m+1}, w_{m+1}, J_{m+1}) for m=0..M"""
    v, k, out, r0 = iv.mpf(1), iv.mpf(16), [], mpf(10)**-145
    third = mpf(1)/3
    dd = lambda w: findroot(lambda d: 2-4*w*d**3-2*d**4, (1/(2*w))**third*mpf('.95'))
    def coef(w, v, k, d):
        r = w-v; g = 24*w*d+8*d*d
        return (g+k+48*v*r+24*r*r)/2, k*r+24*v*r*r+8*r**3, k*r*r/2+8*v*r**3+2*r**4-2
    for m in range(M+1):
        vm, km = mpf(v.mid), mpf(k.mid)
        e0 = findroot(lambda r: 2-(km*r*r/2+8*vm*r**3+2*r**4), (1/(4*vm))**third*mpf('.9'))
        E = bracket(lambda r: 2-(k*r*r/2+8*v*r**3+2*r**4), e0, r0)
        def disc(w):
            al, be, ga = coef(w, vm, km, dd(w)); return be*be-4*al*ga
        w0 = findroot(disc, vm+e0+(1/vm)**third*mpf('.1') if m else mpf('1.6'))
        rr = r0
        while True:
            ok = True
            for sg in (-1, 1):
                w = w0+sg*rr
                d = bracket(lambda d: 2-4*iv.mpf(w)*d**3-2*d**4, dd(w), r0)
                al, be, ga = coef(iv.mpf(w), v, k, d); q = be*be-4*al*ga
                ok = ok and ((q.a > 0) if sg < 0 else (q.b < 0))
            if ok: break
            rr *= 2
            if rr > 1e-3: raise ValueError('tangency not bracketed')
        w = mk(w0-rr, w0+rr); d = bracket(lambda d: 2-4*w*d**3-2*d**4, dd(w0), r0)
        al, be, ga = coef(w, v, k, d); t = w-be/(2*al)
        if not (t.a > v.b and t.b < w.a and al.a > 0): raise ValueError('knot outside the rise')
        out.append((v+E, v, k, t, w, 2*al))
        v = w+d; k = 24*w*d+16*d*d
    return out
_H = {}
def HC(M):
    if not any(k >= M for k in _H): _H[M] = halfcells(M)
    return _H[max(_H)][:M+1]

# ---------------------------------------------------------------- claims
def claim1():
    """polynomial identities and the plateau functional"""
    ok = True; rnd = random.Random(1)
    # kernels as polynomials in x for fixed rational z
    dA = lambda z: ev(integ(mul(Wp, power(F(z, -1), 2))), Fr(z))
    dB = lambda z: ev(integ(mul(Wp, mul(power(F(z, -1), 2), add(Pp, power(F(z, -1), 2))))), Fr(z))
    for z in range(1, 13):     # both sides are polynomials of degree at most 7 in z
        ok &= dB(z)+z*(z+2)*dA(z) == ev(Dpoly, Fr(z))
    for z in (Fr(rnd.randint(8, 96), 8) for _ in range(30)):
        # unit B atom at z: s^2(P(x)+s^2) = s^2 P(z) - 6 int_x^z (t-x)^2 (z+1-4(z-t)) dt
        for x in (Fr(rnd.randint(0, 8), 8)*z for _ in range(4)):
            s = z-x
            rhs = s*s*z*(z+2)-6*ev(integ(mul(power(F(0, 1), 2), F(1-3*z+4*x, 4))), s)   # t-x is the variable
            ok &= s*s*(x*(x+2)+s*s) == rhs
        # antineutrino density of a unit B atom with its compensating density: d/dy(2 y^3 J)+rest zero
        for y in (Fr(rnd.randint(0, 8), 8)*z for _ in range(4)):
            s = z-y; wt = lambda a: (1+a)**2
            direct = y*y*wt(s)*(s*(s+2)+y*y-z*(z+2))
            comp = 6*y*y*ev(integ(mul(Wp, F(y+s+1-4*s, 4))), s)
            ok &= direct+comp == -2*y**3+6*y*y*s      # S=1, J=s
    # functional a=(1-1/sqrt3)/2 : kills quadratics, 1/(6 sqrt3) on x^3
    r3 = iv.sqrt(3); a = (1-1/r3)/2
    val = lambda n: a**n-(1-a)**n+(1-(1 if n == 0 else 0))/r3
    ok &= all(abs(mpf(val(n).mid)) < 1e-150 and 0 in val(n) for n in (0, 1, 2))
    ok &= abs(mpf((val(3)-1/(6*r3)).mid)) < 1e-150
    # negative control: a wrong D must fail
    bad = add(Dpoly, F(0, 0, 0, 0, Fr(1, 210)))
    neg = all(dB(z)+z*(z+2)*dA(z) == ev(bad, Fr(z)) for z in range(1, 13))
    return ok and not neg, 'spectral identities exact, control with altered D rejected: %s' % (not neg)

MH, Q0 = 110, 50
def table_ok():
    h = HC(MH); ok = True
    inc = [h[m+1][0]-h[m][0] for m in range(MH)]
    ok &= all((inc[m]-inc[m+1]).a > 0 for m in range(MH-1))
    delta = (4/h[MH][1])**(iv.mpf(1)/3)          # piece length bound beyond the last tabulated half-cell
    ok &= (inc[Q0]-delta).a > 0
    return ok, h, inc

def claim2():
    ok, h, inc = table_ok()
    names = ' '.join('a(%d)=%s' % (m, mp.nstr(mpf(h[m][0].mid), 10)) for m in range(6))
    ok &= abs(mpf((h[0][0]-iv.sqrt(2)).mid)) < 1e-140 and 0 in h[0][0]-iv.sqrt(2) and max(mpf(x[0].delta) for x in h) < 1e-30
    # sign-change lemma on random competitors: f* - g has at most 2m+3 sign changes, f* alternates 5+2m times
    rnd = np.random.default_rng(3); worst = -9
    fl = [[float(mpf(q.mid)) for q in x] for x in h[:4]]
    def half(m, u):
        y = 2*u**4-4*u**2+1
        for i in range(m): y = y-fl[i][5]/2*np.maximum(u-fl[i][3], 0)**2
        return y
    for m1 in range(4):
        for m2 in range(4):
            L, R = -fl[m2][0], fl[m1][0]; u = np.linspace(L, R, 20001)
            fs = np.where(u >= 0, half(m1, np.abs(u)), half(m2, np.abs(u)))
            # alternation of f*
            pts = sorted([-fl[i][1] for i in range(m2+1)]+[-fl[i][4] for i in range(m2)]+[0.]+[fl[i][1] for i in range(m1+1)]
                         +[fl[i][4] for i in range(m1)]+[L, R])
            va = np.array([half(m1, p) if p >= 0 else half(m2, -p) for p in pts])
            ok &= len(pts) == 5+2*(m1+m2) and np.allclose(va, [(-1)**i for i in range(len(pts))], atol=1e-9)
            ok &= np.max(np.abs(fs)) < 1+1e-9
            for _ in range(150):
                shift = rnd.normal()*0.7; m = m1+m2
                g = 2*(u-shift)**4+np.polyval(rnd.normal(size=3)*[3, 3, 1], u)
                for _ in range(m1): g = g-abs(rnd.normal())*20*np.maximum(u-rnd.uniform(L, R), 0)**2
                for _ in range(m2): g = g+abs(rnd.normal())*20*np.maximum(u-rnd.uniform(L, R), 0)**2
                d = np.sign(fs-g); d = d[d != 0]; worst = max(worst, int(np.sum(d[1:] != d[:-1]))-(2*m+3))
    ok &= worst <= 0
    # negative control: a(1) must not be compatible with 2.51
    neg = (h[1][0]-iv.mpf('2.51')).a <= 0 <= (h[1][0]-iv.mpf('2.51')).b
    return ok and not neg, names+', increments decrease up to m=%d, control a(1)=2.51 rejected: %s' % (MH, not neg)

EPS = Fr(729, 1000)/Fr(512, 729)-1
def gconvex():
    X = F(0, 1); Y = F(-1, 1)
    N = mul(power(Y, 4), compose(F(175, 217, 77, 11), Y)); N1 = der(N); N2 = der(N1)
    # G=N/X^3 with X=s^2. Condition G G'' - (3/5) G'^2 > 0 multiplied by X^7
    GX = add(mul(N1, X), scl(-3, N))                                   # G_X X^4
    GXX = add(add(mul(N2, power(X, 2)), scl(-6, mul(N1, X))), scl(12, N))  # G_XX X^5
    lhs = add(mul(N, add(scl(2, GX), scl(4, GXX))), scl(Fr(-12, 5), power(GX, 2)))
    return positive(lhs, Fr(2), Fr(10)) and positive(GX, Fr(2), Fr(13))   # G increasing on 1<=x<=12

def claim3():
    ok = gconvex()
    e = float(EPS); G9 = Gfl(ivf(iv.sqrt(10))); g9 = G9.pw(.4); gmin = Gfl(SQ2).pw(.4)
    G2 = Gfl(SQ2)
    # case B on boxes t in [0.01,1], g1 in [gmin,1]
    def caseB(g9lo, nt=1500, ng=500):
        t = np.linspace(.01, 1, nt+1); g = np.linspace(float(gmin.lo)*(1-1e-12), 1, ng+1)
        T = I(t[:-1, None]*(1-1e-15), np.minimum(t[1:, None]*(1+1e-15), 1.0)); g1 = I(g[None, :-1], g[None, 1:])
        om = I(np.maximum((1.0-T).lo, 0), np.maximum((1.0-T).hi, 0))
        P = (T.pw(.6)*g9lo+om.pw(.6)*g1).pw(2.5)
        z = (1.0+e*T); lam = (om/z).pw(.25)
        Gp = (1.0-lam*(1.0-I(g1.lo))).hi, (1.0-lam*(1.0-I(g1.hi))).hi
        Gp = I(np.maximum(*Gp)).pw(2.5)
        lhs = P-z.pw(1.5)*Gp; rhs = (z.pw(1.5)-1.0)*I(np.maximum(P.hi, 1)).pw(.6)
        return bool(np.all(lhs.lo > rhs.hi))
    ok &= caseB(g9)
    neg = caseB(I(0.9))                     # control: a cheaper site 9 would break the comparison
    # constants of the hand argument for t<=0.01
    ok &= gmin.lo > .0592 and g9.lo > 1.18 and g9.hi < 1.187 and .0592**1.5*2.125*.01**-.4 > .135
    # case C
    e1 = I(1+e).pw(1.5)-1.0; ok &= (2.0*(1.0+e1)).hi < (G9+1.0).lo
    q4 = I(1+e).pw(-.25); s10 = ivf(iv.sqrt(10))
    s = np.linspace(1.55, 3, 4001); sb = I(s[:-1], s[1:]); sp = 3.0-q4*(s10-sb)
    sp = I(np.maximum(sp.lo, 1.414), np.maximum(sp.hi, SQ2.hi))
    use = s[1:] > 1.5625                     # every box that meets [1.5625,3], the one containing 1.5625 included
    ok &= bool(s[:-1][use][0] <= 1.5625) and bool(np.all((I(1+e).pw(.6)*Gfl(sp).pw(.4)).hi[use] < Gfl(sb).pw(.4).lo[use]))
    ok &= (3.0-q4*(s10-I(1.5625))).hi < 1.4155 and (I(1+e).pw(1.5)*Gfl(I(1.4155))).hi < .00093
    ok &= (e1*G2*(G9/G2).pw(.6)).hi < (G9-1.0-e1).lo and .00093*float(((G9/G2).pw(.6)).hi) < float((G9-1.0-e1).lo)
    return ok and not neg, 'g convex and increasing, cases B and C dominated, control with cheap site 9 rejected: %s' % (not neg)

# C, K, k0, G'(3)
def consts():
    C = (6*iv.sqrt(3))**(iv.mpf(1)/3); D8 = iv.mpf(8513536)/35
    K = 1024*C/(9*(2*D8)**(iv.mpf(2)/3)); return C, K, 729*K/1024
def G1at3():
    X = Fr(9); N = mul(power(F(-1, 1), 4), compose(F(175, 217, 77, 11), F(-1, 1)))
    return 6*(ev(der(N), X)/ev(N, X)-Fr(3)/X)      # dG/ds=2s G_X with G(3)=1

def upper(rho, tauc, smax, a_up, ns=1200, nq=900, rounds=7):
    """True if rho^{3/2}(n1^{-3/2}+G n2^{-3/2})>2 on s in [sqrt2,smax], r2=q r1, q>=1, r1>=tau/(sqrt2+ahat(q-1)), tau=tauc(3-s)"""
    r32 = I.c(rho).pw(1.5)
    def cost(sl, sh, ql, qh, tail=False):
        tau = I(np.maximum((tauc*(3.0-I(sh))).lo, 0)); G = I(np.maximum(Gfl(I(np.maximum(sl, SQ2.lo))).lo, 0))
        den = SQ2+I(np.interp(np.asarray(qh)-1, np.arange(Q0+1), a_up)*(1+1e-14))
        if tail:
            r1 = I(np.zeros_like(sl)); r2 = I(np.maximum((I(ql)*tau/den).lo, 0))
        else:
            r1 = I((tau/den).lo); r2 = I((I(ql)*r1).lo)
        bad = (r1.lo >= 1) | (r2.lo >= 1)
        n1 = I(np.where(bad, .5, 1-r1.lo)*(1+1e-15)); n2 = I(np.where(bad, .5, 1-r2.lo)*(1+1e-15))
        c = r32*(n1.pw(-1.5)+G*n2.pw(-1.5))
        return np.where(bad, 9., c.lo)
    s = np.linspace(float(SQ2.lo), smax, ns+1)
    # q>=Q0: q/(sqrt2+ahat(q-1)) increases with q
    if not np.all(cost(s[:-1], s[1:], np.full(ns, float(Q0)), np.full(ns, float(Q0)), True) > 2): return False
    q = np.concatenate([np.linspace(1, 12, nq//2+1), np.geomspace(12, Q0, nq//2+1)[1:]]); q[-1] = Q0
    A, B = [z.ravel() for z in np.meshgrid(s[:-1], q[:-1])]; A2, B2 = [z.ravel() for z in np.meshgrid(s[1:], q[1:])]
    for _ in range(rounds):
        f = cost(A, A2, B, B2) <= 2
        if not f.any(): return True
        if f.sum() > 4e5: return False
        A, A2, B, B2 = A[f], A2[f], B[f], B2[f]; m, n = (A+A2)/2, (B+B2)/2
        A, A2, B, B2 = [np.concatenate(z) for z in ((A, m, A, m), (m, A2, m, A2), (B, B, n, n), (n, n, B2, B2))]
    return False

def a_upper(h): return np.array([float(ivf(h[m][0]).hi) for m in range(Q0+1)])

def claim4():
    ok, h, inc = table_ok(); C, K, k0 = consts(); g1 = G1at3()
    kap = iv.sqrt(2)/3*iv.mpf(g1.numerator)/g1.denominator
    cstar = (3*k0)**(iv.mpf(3)/2)/kap**6
    ok &= mpf(cstar.a) > mpf('0.00573307') and mpf(cstar.b) < mpf('0.00573308')
    # near s=3: (1+G)(x/2+5x^2/24)-(1-G) = (3-s)^2 * positive, G=N(s)/s^6, exact
    s2 = F(0, 0, 1); N = mul(power(add(s2, F(-1)), 4), compose(F(175, 217, 77, 11), add(s2, F(-1))))
    N = scl(Fr(729)/ev(N, Fr(3)), N); s6 = power(F(0, 1), 6)
    def near(g1, sa):
        x = scl(g1, F(3, -1)); br = add(scl(Fr(1, 2), x), scl(Fr(5, 24), mul(x, x)))
        p = add(mul(add(s6, N), br), scl(-1, add(s6, scl(-1, N))))
        for _ in range(2):                         # divide by (s-3)
            if ev(p, Fr(3)) != 0: return False
            q = [Fr(0)]*(len(p)-1); r = Fr(0)
            for i in range(len(p)-1, 0, -1): r = p[i]+3*r; q[i-1] = r
            p = q
        return positive(p, sa, Fr(3))
    sa = Fr(71, 25)
    ratio = inc[0]/(2*iv.sqrt(2)-inc[0]); Ga = ev(N, sa)/ev(s6, sa)
    ok &= near(g1, sa) and (iv.mpf(Ga.numerator)/Ga.denominator-ratio).a > 0
    # rest of the range: cost>2 at rho=1 with the load constant 2 kappa*
    smax = float(np.nextafter(float(sa), 4)); ok &= Fr(smax) >= sa      # the boxes overlap the exact test at 71/25
    far = upper(1.0, ivf(2*kap), smax, a_upper(h)); ok &= far
    neg = upper(1.0, ivf(2*kap)*I(.8), 2.9, a_upper(h))      # control: a load below the threshold must fail
    # limit c->infinity
    G2 = Fr(729)*Fr(16, 7)/8/Fr(8513536, 35); lim = (2/(1+iv.mpf(G2.numerator)/G2.denominator))**(iv.mpf(2)/3)
    ok &= mpf(lim.a) > mpf('1.586495') and mpf(lim.b) < mpf('1.586496')
    return ok and not neg, 'c* in [0.00573307,0.00573308], Phi=K up to c*, limit ratio %s, control with 0.8 load rejected: %s' % (mp.nstr(mpf(lim.mid), 9), not neg)

def claim5():
    ok, h, inc = table_ok(); C, K, k0 = consts(); out = []; au = a_upper(h)
    for c, lo, hi, s, r1, q in json.load(open(os.path.join(HERE, 'table.json'))):
        ci = iv.mpf(c); load = lambda rho: 2*(3*k0*iv.mpf(rho))**(iv.mpf(1)/4)*ci**(-iv.mpf(1)/6)
        # feasible point
        S, R1, Q = iv.mpf(s), iv.mpf(r1), iv.mpf(q); mu = Q-1; j = int(mpf(q)-1); th = mu-j
        psi = R1*(iv.sqrt(2)+(1-th)*h[j][0]+th*h[j+1][0])
        x = S*S-1; G = x**4*(11*x**3+77*x**2+217*x+175)/S**6*729/(8**4*iv.mpf(11*512+77*64+217*8+175))
        cost = iv.mpf(lo)**(iv.mpf(3)/2)*((1-R1)**(-iv.mpf(3)/2)+G*(1-Q*R1)**(-iv.mpf(3)/2))
        fea = (psi-load(lo)*(3-S)).a >= 0 and (2-cost).a >= 0 and mpf(s)**2 >= 2 and mpf(q) >= 1 and (1-Q*R1).a > 0
        up = upper(ivf(iv.mpf(hi)), ivf(load(hi)), 3.0, au)
        ok &= fea and up; out.append('c=%s:[%s,%s]' % (c, lo, hi))
    neg = upper(1.30, ivf(2*(3*k0*iv.mpf('1.30'))**(iv.mpf(1)/4)*iv.mpf(10)**(-iv.mpf(1)/6)), 3.0, au)
    return ok and not neg, 'Phi/K in '+' '.join(out)+', control 1.30 at c=10 rejected: %s' % (not neg)

def claim6():
    """a finite pair of nonnegative unit-yield fits, checked exactly from the defining spectra"""
    d = json.load(open(os.path.join(HERE, 'pair.json'))); q = 1 << d['bits']
    def test(scale_a=0):
        at = [(Fr(int(x), q), Fr(int(a), q*q), Fr(int(b), q*q)) for x, a, b in d['atoms']]
        if scale_a: i = len(at)//2; at[i] = (at[i][0], at[i][1]*(1+Fr(1, scale_a)), at[i][2])
        dA = lambda z: z**3*(z*z+5*z+10)/30
        dB = lambda z: ev(Dpoly, z)-z*(z+2)*dA(z)
        good = all(1 <= x <= 12 for x, _, _ in at) and all(at[i][0] < at[i+1][0] for i in range(len(at)-1))
        # split by sign. The missing yield is supplied by allowed atoms at 12 in both fits
        y1 = sum(max(a, 0)*dA(x)+max(b, 0)*dB(x) for x, a, b in at); y2 = sum(max(-a, 0)*dA(x)+max(-b, 0)*dB(x) for x, a, b in at)
        t1, t2 = (1-y1)/dA(Fr(12)), (1-y2)/dA(Fr(12)); good &= t1 > 0 and t2 > 0
        n1 = sum(a > 0 or b > 0 for _, a, b in at)+1; n2 = sum(a < 0 or b < 0 for _, a, b in at)+1
        at = at+[(Fr(12), t1-t2, Fr(0))]; good &= max(n1, n2) <= d['N']
        # E-E~ on each gap as a polynomial, enclosed by Bernstein coefficients
        eps = Fr(d['eps_num'], 10**30); body = [Fr(0)]*5
        xs = [Fr(0)]+[x for x, _, _ in at]
        for i in range(len(at), 0, -1):
            z, a, b = at[i-1]; sq = [z*z, -2*z, Fr(1)]
            ker = add(scl(a, sq), scl(b, mul(sq, [z*z, 2-2*z, Fr(2)])))      # (z-x)^2 (a+b(P(x)+(z-x)^2))
            body = add(body, ker); l, r = xs[i-1], xs[i]
            if r > l:
                cs = compose(mul(Wp, body), [l, r-l]); cs = [Fr(int(v*2**200), 2**200) for v in cs]   # total coefficient error below 7*2^-200
                stack = [(Fr(0), Fr(1), 0)]
                while stack:                          # bisect until the Bernstein bound is below eps
                    u, w, dep = stack.pop(); m = max(abs(v) for v in bern(cs, u, w))
                    if m <= eps-Fr(7, 2**200): continue
                    if dep > 9 or abs(ev(cs, (u+w)/2)) > eps: return False, 0, n1, n2
                    stack += [(u, (u+w)/2, dep+1), ((u+w)/2, w, dep+1)]
        dY = Fr(0)
        for z, a, b in at:
            if z > 8:
                w = power([1+z, Fr(-1)], 2); pz = mul([z, Fr(-1)], [z+2, Fr(-1)])
                f = integ(mul(mul(F(0, 0, 1), w), add([a], scl(b, add(pz, F(0, 0, 1))))))
                dY += ev(f, min(z, Fr(9)))-ev(f, Fr(8))
        return good, abs(dY), n1, n2
    good, dY, n1, n2 = test(); need = Fr(d['dY_num'], 10**30); good &= dY >= need
    neg = test(50)[0]
    eps = d['eps_num']/1e30; r = float(dY)/(eps**(1/3)*d['N'])
    return bool(good) and not neg, 'N=%d lists %d,%d eps<=%.6e |Y-Y~|>=%.6e ratio/K=%.4f at c=%.3f, control with one weight changed by 2 percent rejected: %s' % (
        d['N'], n1, n2, eps, float(need), r/.0401402544, eps*d['N']**4.5, not neg)

def selftest():
    """interval helpers against 50-digit values"""
    rnd = random.Random(5); ok = True
    with mp.workdps(50):
        for _ in range(1500):
            x = rnd.choice([rnd.uniform(1e-12, 1e-6), rnd.uniform(.001, 40)]); y = rnd.uniform(-5, 5); e = rnd.choice([.6, .4, 2.5, 1.5, -1.5, .25, -.25])
            for J, t in ((I(x).pw(e), mpf(x)**mpf(repr(e))), (I(y)*I(x)-I(y), mpf(y)*mpf(x)-mpf(y)), (I(y)/I(x), mpf(y)/mpf(x))):
                ok &= mpf(float(J.lo)) <= t <= mpf(float(J.hi))
            for z in (0., 1e-300, 1e-150, 1e-121, 1e-120, 1e-119, 1e99):       # extremes of the power function
                for f in (.6, .4, 1.5, 2.5, .25, -1.5, -.25):
                    if f < 0 and z < 1e-120:
                        try: I(z).pw(f); ok = False                # must be refused
                        except AssertionError: pass
                        continue
                    J = I(z).pw(f); t = mpf(z)**mpf(repr(f)); ok &= mpf(float(J.lo)) <= t <= mpf(float(J.hi)) and np.isfinite(J.hi)
            s = rnd.uniform(1.4143, 3.1622); X = mpf(s)**2-1; J = Gfl(I(s))
            t = X**4*(11*X**3+77*X**2+217*X+175)/mpf(s)**6*729/(8**4*mpf(12479)); t = t*12479/(11*512+77*64+217*8+175)
            ok &= mpf(float(J.lo)) <= t <= mpf(float(J.hi))
    return ok

if __name__ == '__main__':
    which = [int(v) for v in sys.argv[1:]] or [1, 2, 3, 4, 5, 6]
    good = selftest(); print('interval self-test:', 'ok' if good else 'FAILED')
    for i in which:
        t0 = time.time()
        try: r, msg = globals()['claim%d' % i]()
        except Exception as ex: r, msg = False, 'error %r' % ex
        good &= bool(r)
        print('CLAIM %d: %s  %s  (%.0f s)' % (i, 'PASS' if r else 'FAIL', msg, time.time()-t0), flush=True)
    sys.exit(0 if good else 1)
