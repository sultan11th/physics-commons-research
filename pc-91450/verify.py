"""Checker for: lim R_T(d) = 1 - max_{x>=d} max{G(x),H(x)} for every d>0. Run: python3 -I verify.py
Every inequality used by the proof is tested with outward rounded interval arithmetic (class I) or exact fractions.
Section and lemma numbers refer to proof.md. Assumes IEEE double arithmetic, round to nearest."""
import math, time
from fractions import Fraction as Fr
import numpy as np
INF = np.inf

# ---------------------------------------------------------------- intervals
class I:
    """Array of closed intervals [lo,hi]. Each IEEE operation is moved one float outward."""
    __slots__ = ("lo", "hi")
    def __init__(self, lo, hi=None):
        self.lo = np.asarray(lo, dtype=float)
        self.hi = self.lo if hi is None else np.asarray(hi, dtype=float)
    def __neg__(a): return I(-a.hi, -a.lo)
    def __add__(a, b):
        b = iv(b)
        return I(np.nextafter(a.lo + b.lo, -INF), np.nextafter(a.hi + b.hi, INF))
    __radd__ = __add__
    def __sub__(a, b):
        b = iv(b)
        return I(np.nextafter(a.lo - b.hi, -INF), np.nextafter(a.hi - b.lo, INF))
    def __rsub__(a, b): return iv(b) - a
    def __mul__(a, b):
        b = iv(b)
        p, q, r, t = a.lo*b.lo, a.lo*b.hi, a.hi*b.lo, a.hi*b.hi
        return I(np.nextafter(np.minimum(np.minimum(p, q), np.minimum(r, t)), -INF),
                 np.nextafter(np.maximum(np.maximum(p, q), np.maximum(r, t)), INF))
    __rmul__ = __mul__
    def inv(a):
        """1/a for intervals of positive numbers. Others return the whole line."""
        ok = a.lo > 0
        lo = np.where(ok, a.lo, 1.0); hi = np.where(ok, a.hi, 1.0)
        return I(np.where(ok, np.nextafter(1.0/hi, -INF), -INF),
                 np.where(ok, np.nextafter(1.0/lo, INF), INF))
    def __truediv__(a, b): return a * iv(b).inv()
    def __rtruediv__(a, b): return iv(b) * a.inv()
    def sq(a):
        l, h = np.abs(a.lo), np.abs(a.hi)
        mx = np.maximum(l, h)
        mn = np.where((a.lo <= 0) & (a.hi >= 0), 0.0, np.minimum(l, h))
        return I(np.maximum(np.nextafter(mn*mn, -INF), 0.0), np.nextafter(mx*mx, INF))
    def meet(a, lo, hi):
        """Intersection with [lo,hi], where the true value is known to lie."""
        return I(np.maximum(a.lo, lo), np.minimum(a.hi, hi))
    def mag(a): return np.maximum(np.abs(a.lo), np.abs(a.hi))

def iv(b):
    if isinstance(b, I): return b
    if isinstance(b, Fr): return frac(b)
    return I(b)                      # ints and floats used below are exact doubles
def frac(q):
    f = q.numerator / q.denominator  # correctly rounded
    return I(f) if Fr(f) == q else I(math.nextafter(f, -INF), math.nextafter(f, INF))
def pm(r): return I(-r, r)           # [-r,r], r an upper bound

# pi between two consecutive floats: math.pi < pi < nextafter(math.pi, inf)
PI = I(math.pi, math.nextafter(math.pi, INF))
HALFPI = I(PI.lo/2, PI.hi/2)         # exact halving

def midrad(x):
    c = 0.5*(x.lo + x.hi)
    r = np.maximum(np.nextafter(c - x.lo, INF), np.nextafter(x.hi - c, INF))
    return c, r

def horner(coef, x):
    s = I(np.zeros(np.shape(x.lo)))
    for c in reversed(coef): s = s*x + c
    return s

SINC = [frac(Fr((-1)**k, math.factorial(2*k+1))) for k in range(12)]
COSC = [frac(Fr((-1)**k, math.factorial(2*k))) for k in range(12)]
def sincos_pt(c):
    """Enclosures of sin c, cos c at floats |c|<=1000."""
    k = np.rint(c/(math.pi/2))
    r = I(c) - HALFPI*I(k)           # |r|<=0.8
    assert np.all(r.mag() <= 0.8) and np.all(np.abs(c) <= 1000)
    r2 = r.sq()
    # tails: 0.8^25/25! < 1e-27 and 0.8^24/24! < 1e-26
    s = r*horner(SINC, r2) + pm(1e-26); co = horner(COSC, r2) + pm(1e-26)
    j = np.mod(k, 4).astype(int)
    pick = lambda a, b, d, e: np.choose(j, [a, b, d, e])
    return (I(pick(s.lo, co.lo, -s.hi, -co.hi), pick(s.hi, co.hi, -s.lo, -co.lo)),
            I(pick(co.lo, -s.hi, -co.hi, s.lo), pick(co.hi, -s.lo, -co.lo, s.hi)))
def sincos(x):
    """sin and cos on intervals by Taylor's formula of order two at the centre."""
    c, r = midrad(x)
    s, co = sincos_pt(c)
    R = I(r); q = R*R*0.5
    s2 = s + co*pm(r) + pm(q.hi); c2 = co + s*pm(r) + pm(q.hi)
    return s2.meet(-1.0, 1.0), c2.meet(-1.0, 1.0)

# ---- entire functions of w=h^2, given by alternating type series sum (-1)^k w^k c_k
NT = 32                          # terms kept
def series(cf): return [frac(Fr((-1)**k)*cf(k)) for k in range(NT)]
f_ = math.factorial
FUN = {
 "C":  (series(lambda k: Fr(1, f_(2*k))),),                                 # cos h
 "S":  (series(lambda k: Fr(1, f_(2*k+1))),),                               # sin h/h
 "S1": (series(lambda k: Fr(-(k+1), f_(2*k+3))),),                          # S'
 "E":  (series(lambda k: Fr(4*4**k, f_(2*k+3))),),                          # (1-S(4w))/w
 "E1": (series(lambda k: Fr(-4*4**(k+1)*(k+1), f_(2*k+5))),),               # E'
}
D2 = {"C": Fr(1,12), "S": Fr(1,60), "S1": Fr(6,5040), "E": Fr(4*16*2,5040), "E1": Fr(4*64*6, 362880)}
WMAX = 4.0
def wfun(name, w):
    """Enclosure on intervals inside [0,4]. Tail of the series: below 1e-40 there."""
    assert np.all(w.lo >= 0) and np.all(w.hi <= WMAX)
    c, r = midrad(w); co = FUN[name][0]
    v = horner(co, I(c)) + pm(1e-40)
    # termwise derivative at the centre, then Taylor with the bound D2 of the second derivative
    d = horner([co[k]*float(k) for k in range(1, NT)], I(c)) + pm(1e-38)
    R = I(r)
    return v + d*pm(r) + pm((R*R*0.5*frac(D2[name])).hi)
def core(sn, cs, mu, h, want="v"):
    """u=(m/2)(s(m+h)+s(m-h)), v=m(s(m+h)-s(m-h))/(2h) and their w and m derivatives, w=h^2."""
    w = h.sq(); mu2 = mu.sq()
    C, S = wfun("C", w), wfun("S", w)
    dinv = (1.0 - mu2*w).inv()
    nu = sn*C - mu*(w*(cs*S)); nv = cs*S - mu*(sn*C)
    u, v = nu*dinv, nv*dinv
    if want == "v": return w, u, v
    S1 = wfun("S1", w)
    uw = (mu2*u - 0.5*(sn*S) - mu*(cs*(S + w*S1)))*dinv
    vw = (mu2*v + cs*S1 + 0.5*(mu*(sn*S)))*dinv
    if want == "w": return w, u, v, uw, vw
    dm = 2.0*(mu2*mu*w)
    um = (cs*C + mu2*(w*(cs*S)) + mu*(w*(sn*S)) - u*dm)*dinv
    vm = (mu2*(sn*C) - sn*S - mu*(cs*C) - v*dm)*dinv
    return w, u, v, uw, vw, um, vm

def same(sn, cs, mu, h, want="v"):
    """m^2 F(m+h,m-h). want: v value, w its w-derivative, B m^2 dF/dy at fixed x=m-h, y=m+h."""
    t = core(sn, cs, mu, h, want)
    w, u, v = t[:3]
    e = wfun("E", w); c1inv = (2.0 - w*e).inv(); einv = e.inv()     # 1+s(2h)=2-w e
    psi = 2.0*(u.sq()*c1inv) + 2.0*(v.sq()*einv)
    if want == "v": return psi
    uw, vw = t[3:5]; e1 = wfun("E1", w)
    cw = -(e + w*e1)
    ur, vr = u*c1inv, v*einv
    psw = 4.0*(ur*uw) - 2.0*(ur.sq()*cw) + 4.0*(vr*vw) - 2.0*(vr.sq()*e1)
    if want == "w": return psw
    um, vm = t[5:]
    return 2.0*(ur*um) + 2.0*(vr*vm) - mu*psi + h*psw

def opposite(sn, cs, mu, h, want="v"):
    """m^2 F(m+h,-(m-h)), same conventions."""
    t = core(sn, cs, mu, h, want)
    w, u, v = t[:3]
    sg = mu*(sn*cs)                                                # s(2m)
    p, q = (1.0 + sg).inv(), (1.0 - sg).inv()
    psi = 2.0*(u.sq()*p) + 2.0*(w*(v.sq()*q))
    if want == "v": return psi
    uw, vw = t[3:5]
    ur, vr = u*p, v*q
    psw = 4.0*(ur*uw) + 2.0*(vr*(v + 2.0*(w*vw)))
    if want == "w": return psw
    um, vm = t[5:]
    sgm = mu*(cs.sq() - sn.sq()) - mu.sq()*(sn*cs)
    return 2.0*(ur*um) - ur.sq()*sgm + 2.0*(w*(vr*vm)) + w*(vr.sq()*sgm) - mu*psi + h*psw
def sG(sn, cs, mu):
    """x^2 G(x) with sn=sin x, cs=cos x, mu=1/x."""
    return sn.sq() + 3.0*(cs - mu*sn).sq()
def sH(sn, cs, mu): return 2.0*sn.sq()*(1.0 + mu*(sn*cs)).inv()
def GH(x):
    sn, cs = sincos(x); mu = 1.0/x; q = mu.sq()
    return sG(sn, cs, mu)*q, sH(sn, cs, mu)*q

NT_GRID = 256
def suffix(which="GH"):
    """T[k]: lower bound of max_{t>=k/256} max(G,H)(t), from the values at the points j/256, k<=j<=256*42."""
    t = np.arange(0, NT_GRID*42 + 1)/NT_GRID
    t[0] = t[1]                                                   # T[0] is never used
    g, h = GH(I(t))
    v = np.maximum(g.lo, h.lo) if which == "GH" else (g.lo if which == "G" else h.lo)
    assert np.isfinite(v).all()
    return np.maximum.accumulate(v[::-1])[::-1]

def reach(neg):
    """Number of leading True entries in each row."""
    return np.where(neg.all(axis=1), neg.shape[1], np.argmin(neg, axis=1))

def near(fun, T, a, b, n, nh, hmax):
    """Cells x in [i/n,(i+1)/n], a<=x<=b, h in [j/nh,(j+1)/nh], h<=hmax, n=2nh.
    Returns the number of cells closed by A, B, C and the number left over."""
    assert n == 2*nh and NT_GRID % n == 0
    jn = int(hmax*nh); hl = np.arange(jn)/nh; hc = I(hl[None, :], hl[None, :] + 1/nh)
    # tool C on m-cells [k/n,(k+1)/n]
    k = np.arange(int(n*a), int(n*(b + hmax)) + 3); m = I((k/n)[:, None], ((k + 1)/n)[:, None])
    sn, cs = sincos(m); rC = reach(fun(sn, cs, 1.0/m, hc, "w").hi < 0)
    # x-cells, m=x+h
    i = np.arange(int(n*a), int(n*b)); x = I((i/n)[:, None], ((i + 1)/n)[:, None])
    m = x + hc; sn, cs = sincos(m); mu = 1.0/m
    rB = reach(fun(sn, cs, mu, hc, "B").hi < 0)
    val = (fun(sn, cs, mu, hc)*mu.sq()).hi; assert np.isfinite(val).all()
    A = val < T[(i + 1)*(NT_GRID//n)][:, None]
    j = np.arange(jn)[None, :]
    B = j < rB[:, None]
    C = np.ones_like(A)                          # m lies in the cells i+2j, i+2j+1, i+2j+2
    for q in range(3): C &= rC[i[:, None] - int(n*a) + 2*j + q] > j
    return A.size, int(A.sum()), int(B.sum()), int(C.sum()), int((~(A | B | C)).sum())

def wide(sign, T, n=64, a=1.625, b=32, z0=2.5, z1=12):
    """Tool A for y=x+z, z0<=z<=z1, pair (x,sign*y), from F=U^2/(2(1+r))+V^2/(2(1-r))."""
    i = np.arange(int(n*a), int(n*b)); x = I((i/n)[:, None], ((i + 1)/n)[:, None])
    zl = np.arange(int(z0*n), int(z1*n))/n; z = I(zl[None, :], zl[None, :] + 1/n)
    y = x + z; sx, _ = sincos(x); sy, _ = sincos(y)
    p, q = sx/x, sy/y
    d = z if sign > 0 else x + y
    sd, _ = sincos(d); r = sd/d
    F = 0.5*((p + q).sq()*(1.0 + r).inv() + (p - q).sq()*(1.0 - r).inv())
    assert np.isfinite(F.hi).all()
    ok = F.hi < T[(i + 1)*(NT_GRID//n)][:, None]
    return ok.size, int((~ok).sum())

def far(T, n=64, a=1.625, b=32, z1=12):
    """Tool A for y>=x+12 and both signs: F<=s(x)^2+(1/y+|s(x)|/z)^2/(1-1/z^2), z>=12 the separation."""
    i = np.arange(int(n*a), int(n*b)); x = I(i/n, (i + 1)/n)
    sx, _ = sincos(x); p = I((sx/x).mag()); z = I(float(z1))
    F = p.sq() + (1.0/(I(i/n) + z) + p/z).sq()/(1.0 - 1.0/z.sq())
    assert np.isfinite(F.hi).all()
    ok = F.hi < T[(i + 1)*(NT_GRID//n)]
    return ok.size, int((~ok).sum()), float((F.hi/T[(i + 1)*(NT_GRID//n)]).max())

def tail_C(X=32, N=64, nmu=4, nh=32, hmax=1.25):
    """Upper bound of d(m^2F)/dw over m>=X (phase cells of m mod pi, slices of mu=1/m in [0,1/X]), 0<=h<=hmax."""
    jn = int(hmax*nh); hl = np.arange(jn)/nh; hc = I(hl[None, :], hl[None, :] + 1/nh)
    cell = I(PI.lo/N, PI.hi/N); i = np.arange(N); top = -INF
    sn, cs = sincos(I((I(i*1.0)*cell).lo[:, None], (I(i + 1.0)*cell).hi[:, None]))
    for a in range(nmu):
        s = I(np.nextafter(a/(nmu*X), 0), np.nextafter((a + 1)/(nmu*X), 1))
        v = same(sn, cs, s, hc, "w").hi; assert np.isfinite(v).all()
        top = max(top, float(v.max()))
    return top, N*jn*nmu
def tail_wide(X=32, N=64, nmu=4, dz=1/16, z0=2.5, z1=12):
    """x>=X, y=x+z, z0<=z<=z1, same sign: x^2F from the sum and difference form."""
    cell = I(PI.lo/N, PI.hi/N); i = np.arange(N)
    ph = I((I(i*1.0)*cell).lo[:, None], (I(i + 1.0)*cell).hi[:, None])
    zl = np.arange(int(z0/dz), int(z1/dz))*dz; z = I(zl[None, :], zl[None, :] + dz)
    sx, _ = sincos(ph); sy, _ = sincos(ph + z); sd, _ = sincos(z); r = sd/z; left = n = 0
    for a in range(nmu):
        s = I(np.nextafter(a/(nmu*X), 0), np.nextafter((a + 1)/(nmu*X), 1))
        p = sx; q = sy*(1.0 + s*z).inv()
        val = 0.5*((p + q).sq()*(1.0 + r).inv() + (p - q).sq()*(1.0 - r).inv())
        low = 3.0*(1.0 + s*(PI - ph)).sq().inv()
        assert np.isfinite(val.hi).all() and np.isfinite(low.lo).all()
        n += val.lo.size; left += int((~(val.hi < low.lo)).sum())
    return n, left
def tail_far(X=32):
    """Upper bounds of x^2F: same sign with z>=12, opposite sign (separation>=2X), and the lower bound of x^2 M."""
    f = lambda z: 1.0 + (1.0 + 1.0/I(float(z))).sq()*(1.0 - 1.0/I(float(z)).sq()).inv()
    low = 3.0*(1.0 + PI/float(X)).sq().inv()
    r = float(f(12).hi), float(f(2*X).hi), float(low.lo); assert all(map(math.isfinite, r))
    return r
# ---- exact series near the origin
DEG = 40                                         # total degree kept in Q
def ser1(kind, n):
    """coefficients of z^(2k), k<=n"""
    if kind == "s2": return [Fr((-1)**k * 2**(2*k+1), f_(2*k+2)) for k in range(n+1)]      # s(z)^2
    if kind == "s":  return [Fr((-1)**k, f_(2*k+1)) for k in range(n+1)]                    # s(z)
def Qseries():
    """Taylor polynomial of degree DEG of Q=(1-s(x)^2-s(y)^2-s(x-y)^2+2s(x)s(y)s(x-y))/(x^2y^2(x-y)^2).
    One list per degree, entry i is the coefficient of x^i y^(n-i). Asserts that the division is exact."""
    n2 = DEG//2 + 3; s2, s1 = ser1("s2", n2), ser1("s", n2)
    comb = math.comb; out = []
    for t in range(n2 + 1):
        n = 2*t; p = [Fr(0)]*(n + 1)
        if t == 0: p[0] += 1
        p[n] -= s2[t]; p[0] -= s2[t]
        for i in range(n + 1): p[i] -= s2[t]*comb(n, i)*(-1)**(n - i)
        for a in range(t + 1):                   # 2 s(x)s(y)s(x-y)
            for b in range(t + 1 - a):
                c = t - a - b; q = 2*s1[a]*s1[b]*s1[c]
                for i in range(2*c + 1): p[2*a + i] += q*comb(2*c, i)*(-1)**i
        if t < 3:
            assert not any(p); continue
        assert p[0] == p[1] == p[n] == p[n-1] == 0
        p = p[2:n-1]                             # divided by x^2 y^2, degree n-4
        for _ in range(2):                       # divide by (x-y): p_i = g_{i-1} - g_i
            g = []; acc = Fr(0)
            for c in p[:-1]: acc = acc - c; g.append(acc)
            assert g[-1] == p[-1]; p = g
        out.append(p)
    return out

def small_zone(xm=Fr(13, 8), ym=Fr(11, 4), yn=Fr(2), n=128):
    """Lower bound of  2K+yK_y  times q(x-y)^2 on 0<=x<=xm, -yn<=y<=ym."""
    Q = Qseries()
    # Cauchy on |x|=8,|y|=16 (so |x-y|>=8): |Q|<=B1/(64*256*64), |s(z)|<=sinh|z|/|z|<=e^|z|/(2|z|)
    e = lambda r: Fr(272, 100)**r/(2*r)          # 2.72>e
    B1 = 1 + e(8)**2 + e(16)**2 + e(24)**2 + 2*e(8)*e(16)*e(24)
    MQ = B1/(64*256*64); t = max(xm/8, ym/16); N = DEG + 2
    # sum_{i+j>=N} t^(i+j) <= sum_n (n+1)t^n, and sum j |y|^(j-1).. <= sum (n+1)n t^(n-1)/16
    tQ = MQ*sum((k + 1)*t**k for k in range(N, N + 200)) + MQ*Fr(1, 10**30)
    tQy = MQ/16*sum((k + 1)*k*t**(k - 1) for k in range(N, N + 200)) + MQ*Fr(1, 10**30)
    # q(z)=(1-s(z)^2)/z^2, |z|<=5: series with 40 terms, tail below 1e-40
    qc = [frac(Fr((-1)**k * 2**(2*k+3), f_(2*k+4))) for k in range(40)]
    dqc = [frac(Fr((-1)**k * 2**(2*k+3)*2*k, f_(2*k+4))) for k in range(1, 40)]     # q'(z)=z*sum
    xs = np.arange(int(xm*n))/n; ys = np.arange(-int(yn*n), int(ym*n))/n
    X = I(xs[:, None], xs[:, None] + 1/n); Y = I(ys[None, :], ys[None, :] + 1/n)
    def evalQ(X, Y):
        # coefficients by powers: Q=sum_j y^j sum_i x^i c_ij
        J = DEG; a = []; 
        for j in range(J + 1):
            a.append(horner([frac(Q[(i + j)//2][i]) if (i + j) % 2 == 0 else I(0.0) for i in range(J - j + 1)], X))
        q0 = horner(a, Y); q1 = horner([a[j]*float(j) for j in range(1, J + 1)], Y)
        return q0 + pm(float(tQ)*1.01), q1 + pm(float(tQy)*1.01)
    q0, q1 = evalQ(X, Y); z = X - Y; z2 = z.sq()
    q = horner(qc, z2) + pm(1e-30); dq = z*(horner(dqc, z2) + pm(1e-30))
    P = 2.0*(q0*q) + Y*(q1*q + q0*dq)
    assert np.isfinite(P.lo).all()
    return P, float(tQ), float(tQy), Q

def small_far(e, y0, y1, n, xm=1.625):
    """Lower bound over cells of (1-F(x,e y))/x^2 - x^2/45 for 0<x<=xm, y0<=y<=y1, from the shifted Gram identity
    1-F(x,e y)=(1-s(x)^2)(1-F(y,y-e x))/(1-s(y-e x)^2)."""
    i = np.arange(int(xm*n))/n; x = I(i[:, None], i[:, None] + 1/n)
    j = np.arange(int(y0*n), int(y1*n))/n; y = I(j[None, :], j[None, :] + 1/n)
    qc = [frac(Fr((-1)**k * 2**(2*k+3), f_(2*k+4))) for k in range(40)]
    qx = horner(qc, x.sq()) + pm(1e-30)
    h = 0.5*x; m = y - float(e)*h; o = y - float(e)*x
    sn, cs = sincos(m); mu = 1.0/m
    Fs = same(sn, cs, mu, h)*mu.sq()
    so, _ = sincos(o); r2 = (so/o).sq()
    D = qx*(1.0 - Fs)*(1.0 - r2).inv() - x.sq()*frac(Fr(1, 45))
    assert np.isfinite(D.lo).all()
    return D.lo.size, float(D.lo.min())
# ---- one-variable part: the regimes of M
def one(x):
    """s, s', sigma=s(2x), sigma' on positive intervals"""
    sn, cs = sincos(x); mu = 1.0/x
    s = sn*mu; sp = (cs - s)*mu; sg = mu*(sn*cs); sgp = (cs.sq() - sn.sq() - sg)*mu
    return mu, s, sp, sg, sgp
def dG(x):                                       # G'=-4 s'(s+3 s'/x)
    mu, s, sp, _, _ = one(x); return -4.0*(sp*(s + 3.0*(sp*mu)))
def dHs(x):                                      # H'=2 s g/(1+sigma)^2, g=2s'(1+sigma)-s sigma'
    mu, s, sp, sg, sgp = one(x); return s, 2.0*(sp*(1.0 + sg)) - s*sgp
def dg(x):                                       # g'=2s''(1+sigma)+s' sigma'-s sigma''
    mu, s, sp, sg, sgp = one(x)
    spp = -s - 2.0*(sp*mu); sgpp = -4.0*sg - 2.0*(sgp*mu)
    return 2.0*(spp*(1.0 + sg)) + sp*sgp - s*sgpp
def cells(a, b, n):
    i = np.arange(int(a*n), int(b*n)); return I(i/n, (i + 1)/n)
def GmH_series(xm=1.625, n=64):
    """Lower bound of [G(1+sigma)-2s^2]/x^6 on [0,xm] by an exact series to degree 40 and a Cauchy tail at |x|=8."""
    N = 24
    s2 = [Fr((-1)**k * 2**(2*k+1), f_(2*k+2)) for k in range(N)]
    G_ = [Fr(1), Fr(0)] + [Fr(-(-1)**k * 8 * 4**k * (2*k+3)*(k-1), f_(2*k+4)) for k in range(2, N)]
    sg = [Fr((-1)**k * 4**k, f_(2*k+1)) for k in range(N)]; sg[0] += 1
    c = [sum(G_[i]*sg[k-i] for i in range(k + 1)) - 2*s2[k] for k in range(N)]
    assert c[0] == c[1] == c[2] == 0
    # |s|<=B, |s'|<=B, |s(2x)|<=e^16/32 on |x|=8 with B=2.72^8/8. The majorants are sinh r/r for s and cosh r/r for s', at r=8
    B = Fr(272, 100)**8/8; Mx = 4*B*B*(1 + Fr(272, 100)**16/32) + 2*B*B
    tail = Mx*sum(Fr(13, 64)**(2*k)for k in range(N, N + 60))*2/(Fr(13, 8)**6)
    x = cells(0, xm, n)
    return float((horner([frac(q) for q in c[3:]], x.sq()) + pm(float(tail)*1.01)).lo.min()), float(tail)

def regimes(tf):
    """Theorem 2. All printed digits are tested here."""
    D = lambda q: frac(Fr(q)); G1 = lambda q: GH(D(q))[0]; H1 = lambda q: GH(D(q))[1]; c = []; out = []
    below = lambda v, q: bool((v.hi < D(q).lo).all())             # exact decimal q, not its nearest float
    # G decreasing and H<G on (0,3.90625]
    gm, _ = GmH_series(); g, h = GH(cells(1.625, 3.90625, 256))
    c += [gm > 0, (g - h).lo.min() > 0, dG(cells(2, 3.90625, 256)).hi.max() < 0]
    # H on [4.5,4.75]: s<0, g'>0, so H rises then falls. xi by the sign of g
    x = cells(4.5, 4.75, 1024); sv, _ = dHs(x)
    xi = ("4.60159163195", "4.60159163196"); Hx = ("0.0911216960", "0.0911216961")
    c += [sv.hi.max() < 0, dg(x).lo.min() > 0, dHs(D(xi[0]))[1].hi < 0, dHs(D(xi[1]))[1].lo > 0]
    XI = I(D(xi[0]).lo, D(xi[1]).hi); hx = GH(XI)[1]
    c += [D(Hx[0]).hi < hx.lo, hx.hi < D(Hx[1]).lo]
    # G on [4.5625,inf): k=s+3s'/x, G'=-4s'k, s'>0 on [4.5625,7], k changes sign once
    def k_(x): mu, s, sp, _, _ = one(x); return sp, s + 3.0*(sp*mu)
    def dk(x): mu, s, sp, _, _ = one(x); return sp + 3.0*((-s - 2.0*(sp*mu))*mu) - 3.0*(sp*mu.sq())
    et = ("5.76345919689", "5.76345919690"); Ge = ("0.0896433249", "0.0896433250")
    u = cells(4.5625, 5.6875, 256); v = cells(5.875, 7, 256)
    c += [k_(u)[0].lo.min() > 0, k_(v)[0].lo.min() > 0, k_(cells(5.6875, 5.875, 256))[0].lo.min() > 0,
          k_(u)[1].hi.max() < 0, k_(v)[1].lo.min() > 0, dk(cells(5.6875, 5.875, 256)).lo.min() > 0,
          k_(D(et[0]))[1].hi < 0, k_(D(et[1]))[1].lo > 0]
    ge = GH(I(D(et[0]).lo, D(et[1]).hi))[0]
    c += [D(Ge[0]).hi < ge.lo, ge.hi < D(Ge[1]).lo]
    g, h = GH(cells(7, 32, 256)); top = 5.0/1024                    # x>=32: x^2G<=1+3(33/32)^2<5
    c += [below(g, "0.0896"), top < D("0.0896").lo, D("0.0896").hi < ge.lo]
    # other bounds below H(xi) on [3.90625,4.5625]
    g, h = GH(cells(3.90625, 4.5625, 1024)); h2 = GH(cells(3.90625, 4.5, 1024))[1]
    c += [below(g, "0.0911"), below(h2, "0.0911"), D("0.0911").hi < hx.lo]
    # H below the later maximum of G on [4.75,32], then the tail constants
    x = cells(4.75, 32, 256); i = np.arange(int(4.75*256), 32*256)
    c += [bool((GH(x)[1].hi < suffix("G")[i + 1]).all()), tf[1] < tf[2]]
    a = ("3.89721530144", "3.89721530145"); b = ("4.732537699", "4.732537700")
    c += [G1(a[0]).lo > hx.hi, G1(a[1]).hi < hx.lo, H1(b[0]).lo > ge.hi, H1(b[1]).hi < ge.lo]
    for n, q in (("a", a), ("xi", xi), ("H(xi)", Hx), ("b", b), ("eta", et), ("G(eta)", Ge)): out.append(f"{q[0]} < {n} < {q[1]}")
    if not all(c): out.append("failed conditions: " + str([k for k, q in enumerate(c) if not q]))
    return all(bool(q) for q in c), out
# ---- tests of the library and of the statement with independent code
def lib_test():
    """Every enclosure function against mpmath with 50 digits, random arguments and extremes."""
    import mpmath as mp
    mp.mp.dps = 50; rng = np.random.default_rng(7); bad = n = 0
    def inside(r, t):
        nonlocal bad, n
        n += 1; bad += not (float(r.lo) <= t <= float(r.hi))
    pts = [0.0, 1e-300, 1e-9, 0.785398163397448, 1.5707963267948966, 3.141592653589793, 355.0, 999.9, -0.3, -77.7]
    for c in pts + list(rng.uniform(-1000, 1000, 300)):
        for r in (0.0, 1e-13, 1e-3, 0.3):
            s_, c_ = sincos(I(c - r, c + r)); t = mp.mpf(float(c)) + mp.mpf(r)*float(rng.choice([-.999, 0, .999]))
            inside(s_, mp.sin(t)); inside(c_, mp.cos(t))
    S_ = lambda w: mp.sinc(mp.sqrt(w))
    ex = {"C": lambda w: mp.cos(mp.sqrt(w)), "S": S_, "E": lambda w: (1 - S_(4*w))/w,
          "S1": lambda w: (mp.cos(mp.sqrt(w)) - S_(w))/(2*w),
          "E1": lambda w: (-4*w*(mp.cos(2*mp.sqrt(w)) - S_(4*w))/(8*w) - (1 - S_(4*w)))/w**2}
    for w in [1e-8, 1e-3, 1.0, 3.999] + list(rng.uniform(0, 4, 100)):
        for r in (0.0, 1e-3, 0.2):
            a, b = max(w - r, 0.0), min(w + r, 4.0); t = min(max(mp.mpf(float(w)) + mp.mpf(r)*float(rng.uniform(-.99, .99)), mp.mpf(a) + mp.mpf(10)**-9), mp.mpf(b))
            for k in ex: inside(wfun(k, I(a, b)), ex[k](t))
    s = lambda x: mp.sin(x)/x
    def F(x, y):
        r = s(x - y); a, b = s(x), s(y); return (a*a + b*b - 2*r*a*b)/(1 - r*r)
    for _ in range(60):
        m = float(rng.uniform(1, 60)); h = float(rng.uniform(0.02, min(1.24, m - .01))); d = float(10**rng.uniform(-12, -2))
        M, Hh = I(m - d, m + d), I(max(h - d, 0.0), h + d); sn, cs = sincos(M)
        mm = mp.mpf(m) + mp.mpf(d)*float(rng.uniform(-.99, .99)); hh = mp.mpf(h) + mp.mpf(d)*float(rng.uniform(-.99, .99))
        for e, fn in ((1, same), (-1, opposite)):
            g = lambda w: F(mm + mp.sqrt(w), e*(mm - mp.sqrt(w)))
            inside(fn(sn, cs, 1.0/M, Hh), mm**2*g(hh**2)); inside(fn(sn, cs, 1.0/M, Hh, "w"), mm**2*mp.diff(g, hh**2))
            inside(fn(sn, cs, 1.0/M, Hh, "B"), mm**2*mp.diff(lambda y: F(y, e*(mm - hh)), mm + hh))
    return n, bad

def float_test(useH=True):
    """Final statement in plain floating point, projection by Gauss-Legendre quadrature. Largest F-M over random pairs."""
    u, wt = np.polynomial.legendre.leggauss(120); wt = wt/2; rng = np.random.default_rng(3)
    si = lambda x: np.sinc(x/np.pi)
    t = np.linspace(0.05, 90, 900000); g = (3*((np.cos(t) - si(t))/t)**2 + si(t)**2); h = 2*si(t)**2/(1 + si(2*t))
    M = np.maximum.accumulate((np.maximum(g, h) if useH else g)[::-1])[::-1]; worst = -9.0
    for _ in range(4000):
        x = float(rng.uniform(0.05, 1.0)*10**rng.uniform(0, 1.6)); y = x + float(10**rng.uniform(-1.5, 1.3)); x = max(x, 0.05)
        if rng.random() < .3: x = float(rng.uniform(4, 5)); y = x + float(rng.uniform(0, .5))
        for e in (1, -1):
            B = np.stack([np.exp(1j*x*u), np.exp(1j*e*y*u)], 1)*np.sqrt(wt)[:, None]; one_ = np.sqrt(wt)
            q, _ = np.linalg.qr(B); f = float((np.abs(q.conj().T @ one_)**2).sum())
            assert math.isfinite(f); worst = max(worst, f - M[min(int((x - 0.05)/(89.95)*899999), 899999)])
    return worst

def window_test():
    """Largest error of the transform formula of Lemma 2, and of its zeros at n*omega-1, by quadrature."""
    u, wt = np.polynomial.legendre.leggauss(200); err = zer = 0.0
    si = lambda x: np.sinc(x/np.pi)
    for om in (0.75, 0.9, 0.999, 1.0, 1.07, 1.25):
        p = 2*np.pi/om; de = 1 - om; v = (u + 1)*p/2
        w = (p - v)*si(de*(p - v)); assert w.min() >= 0
        w = w*wt*p/2; w = w/(2*w.sum())
        hat = lambda z: 2*(w*np.cos(z*v)).sum()
        for z in (-2.3, -1.0, 0.3, 1.9, 4.4):
            err = max(err, abs(hat(z) - si((z - de)*p/2)*si((z + de)*p/2)/si(de*p/2)**2))
        for n in range(-6, 7):
            if n != 1: zer = max(zer, abs(hat(n*om - 1)))
    return err, zer

def reduction_exact():
    """Exact facts used in Section 2 of proof.md, in fractions, in units of pi. Returns their number and the failures."""
    lo, hi = Fr(3, 4), Fr(5, 4); c = []
    # |delta|p/pi=2|1-w|/w is monotone on each side of w=1, so its maximum is at an end: 2/3<1, so w_omega>=0
    c += [max(2*abs(1 - w)/w for w in (lo, hi)) == Fr(2, 3)]
    # support: two windows of half length p<=2 pi/(3/4), and pi/2 for the uniform density, give L=35 pi/6
    c += [2*(2/lo) + Fr(1, 2) == Fr(35, 6)]
    # (z+delta)p/(2 pi)=(z+1-w)/w equals n-1 at z=n w-1. Times w both sides are linear in n and in w, so 2x2 values prove it
    c += [(n*w - 1 + 1 - w)/w == n - 1 for n in (0, 2) for w in (lo, hi)]
    # the uniform density has the transform s(pi z/2), which vanishes at z=2 and z=-2
    c += [Fr(z, 2).denominator == 1 and z != 0 for z in (2, -2)]
    c += [2*(Fr(1, 4) + Fr(1, 4)) == 1]                           # 2|(1,-i)/2|^2=1
    c += [1 - Fr(1, 4) == lo and 1 + Fr(1, 4) == hi]              # w=1+x/T with |x|<=T/4 is admissible
    return len(c), c.count(False)

def survey_test(T=150.0, d=2.0, nh=5):
    """Residuals of complete fits (position, motion, harmonics -5..5 of both orbits) for a grid of period pairs."""
    si = lambda x: np.sinc(x/np.pi); t = np.linspace(0.02, 80, 400000)
    g = np.maximum(3*((np.cos(t) - si(t))/t)**2 + si(t)**2, 2*si(t)**2/(1 + si(2*t))); M = lambda z: g[t >= z].max()
    n = 3000; tt = (np.arange(n) + .5)*2*T/n - T; al = 1 - 35*math.pi/6/T; res = []; fit = []
    for x in (-5, -3, -2, 2, 2.01, 3, 5):
        for y in (-5, -3, -2, 2, 2.01, 3, 5):
            if x > y: continue
            F2 = lambda a, b: si(a)**2 + (si(b) - si(a - b)*si(a))**2/(1 - si(a - b)**2) if a != b else si(a)**2
            fit.append(1 - F2(x, y)); cols = [np.ones(n), tt/T] + [np.exp(1j*k*(1 + z/T)*tt) for z in (x, y) for k in range(-nh, nh + 1) if k]
            A = np.stack(cols, 1); c = np.linalg.lstsq(A, np.exp(1j*tt), rcond=1e-11)[0]
            res.append(float((np.abs(A @ c - np.exp(1j*tt))**2).mean()))
    return al*(1 - M(al*d)), min(res), min(fit), max(a - b for a, b in zip(res, fit)), 1 - M(d)

def violations(fun, which, n=1024, b=8, jn=8):
    """Cells 13/8<=x<=b, h<=jn/n where F is certified to exceed the upper bound of sup_{t>=x} of the chosen functions."""
    g, h = GH(cells(1.625, 34, n)); v = {"G": g.hi, "H": h.hi, "GH": np.maximum(g.hi, h.hi)}[which]
    U = np.maximum(np.maximum.accumulate(v[::-1])[::-1], 5.0/1024)           # x^2G<5 and x^2H<5 beyond 34
    i = np.arange(int(1.625*n), b*n); x = I((i/n)[:, None], ((i + 1)/n)[:, None]); hl = np.arange(jn)/n
    hc = I(hl[None, :], hl[None, :] + 1/n); m = x + hc; sn, cs = sincos(m); mu = 1.0/m
    return int(((fun(sn, cs, mu, hc)*mu.sq()).lo > U[:len(i)][:, None]).sum())

def main():
    t0 = time.time(); ok = {}
    def claim(k, good, text):
        ok[k] = bool(good); print(f"CLAIM {k}: {'PASS' if good else 'FAIL'}  {text}", flush=True)
    n, bad = lib_test()
    print(f"library: {n} enclosures compared with 50 digit values, {bad} misses", flush=True); lib = bad == 0

    nx, nb = reduction_exact(); e, z = window_test(); lo, r, up, gap, lim = survey_test()
    claim(1, nb == 0 and e < 1e-12 and z < 1e-12 and lo <= r and gap < 1e-5,
          f"reduction to two frequencies, proved in Section 2 of proof.md. Tested here: {nx} exact arithmetic facts it uses, {nb} failures. Floating point illustration: window transform "
          f"error {e:.1e}, zeros {z:.1e}, T=150, d=2: lower bound {lo:.4f} <= best tested full fit {r:.4f}, and no full fit is worse than its two-frequency value 1-F by more than {gap:.1e} (best 1-F {up:.4f}, limit {lim:.4f})")

    P, tq, tqy, Q = small_zone(); assert Q[0] == [Fr(1, 135)]
    f = [small_far(1, 2.75, 5, 128), small_far(1, 5, 34, 32), small_far(-1, 2, 34, 32)]
    # y>=34: F(y,y-x)<=G(m)<=(1+3(1+1/32)^2)/32^2 by tool C in the tail, (1-s^2)/x^2>=1/3-2x^2/45
    x2 = Fr(13, 8)**2; far_s = (Fr(1, 3) - 2*x2/45)*(1 - (1 + 3*Fr(33, 32)**2)/1024) - x2/45
    print(f"  0<x<=13/8: series cells {P.lo.size}, min of q^2(2K+yK_y) >= {P.lo.min():.3e}, tails {tq:.1e} {tqy:.1e}")
    print(f"  0<x<=13/8, larger |y|: cells {sum(a[0] for a in f)}, min of (1-F)/x^2-x^2/45 >= {min(a[1] for a in f):.4f}, beyond 34: {float(far_s):.4f}")
    claim(2, lib and P.lo.min() > 0 and min(a[1] for a in f) > 0 and far_s > 0, "F(x,+-y)<max(G,H)(x) for 0<x<=13/8, y>x (Lemmas 4 and 5)")

    T = suffix()
    fr = far(T); res = {}
    for nm, fn, e in (("same", same, 1), ("opposite", opposite, -1)):
        a = near(fn, T, 1.625, 32, 64, 32, 1.25); b = wide(e, T); res[nm] = [a[4], b[1], fr[1]]
        print(f"  {nm} sign, 13/8<=x<=32: h<=1.25 cells {a[0]}, closed by A {a[1]}, B {a[2]}, C {a[3]}, left {a[4]}. 2.5<=y-x<=12 cells {b[0]}, left {b[1]}. y-x>=12 cells {fr[0]}, left {fr[1]}")
    tc, tn = tail_C(); tw = tail_wide(); tf = tail_far()
    print(f"  same sign, x>=32: h<=1.25 max of m^2 dF/d(h^2) <= {tc:.4f} on {tn} cells. 2.5<=y-x<=12 cells {tw[0]}, left {tw[1]}. y-x>=12: {tf[0]:.4f} < {tf[2]:.4f}")
    print(f"  opposite sign, x>=32: {tf[1]:.4f} < {tf[2]:.4f}")
    claim(3, lib and sum(res["same"]) == 0 and tc < 0 and tw[1] == 0 and tf[0] < tf[2], "F(x,y)<max_{t>=x} max(G,H)(t) for x>=13/8, y>x (Lemmas 6 to 8)")
    claim(4, lib and sum(res["opposite"]) == 0 and tf[1] < tf[2], "F(x,-y)<max_{t>=x} max(G,H)(t) for x>=13/8, y>x (Lemmas 6 to 8)")

    good, lines = regimes(tf)
    for l in lines: print("  " + l)
    claim(5, lib and good, "regimes of M: G(d) up to a, H(xi) up to xi, H(d) up to b, then max_{x>=d} G(x) (Theorem 2)")

    w = float_test()
    claim(6, all(ok[k] for k in (2, 3, 4)) and w < 1e-6, f"F<=max(G,H) beyond min(|x|,|y|), equality only if |x|=|y| (claims 2 to 4), "
          f"with Claim 1 the limit formula for every d>0. Separate floating point quadrature test inside this program on 8000 pairs: largest F-M = {w:.1e}")

    # negative controls: wrong statements must be refuted by the same enclosures, the right one must not
    v = [violations(opposite, "G"), violations(same, "H"), violations(opposite, "GH") + violations(same, "GH")]
    c3 = float_test(False); half = wide(1, 0.5*T)[1]
    ctl = v[0] > 0 and v[1] > 0 and v[2] == 0 and c3 > 1e-3 and half > 0
    print(f"NEGATIVE CONTROLS: {'PASS' if ctl else 'FAIL'}  M=max G alone is refuted on {v[0]} cells (floating point excess {c3:.4f}), M=max H alone on {v[1]} cells, "
          f"the stated M on {v[2]} cells, halving M leaves {half} wide cells open")
    print(f"time {time.time()-t0:.0f} s"); return 0 if all(ok.values()) and ctl and lib else 1

if __name__ == "__main__":
    raise SystemExit(main())
