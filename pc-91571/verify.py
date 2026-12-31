#!/usr/bin/env python3
"""Checker for: every optimal balanced mask of the diffusive arch has at most two illuminated intervals, for every l>0.
Every number is a ball (centre, radius). Radii collect rounding errors, the width of the t-cell and the width of the l-box.
Notation, lemmas and the meaning of each test are in proof.md. Run: python3 -I verify.py"""
import sys, os, json, math, time
import numpy as np
U = 2.0**-53; KK = 1+2.0**-48; EL = 2.0**-49; TINY = 1e-290
SQ2 = math.sqrt(2.0)

# ------------------------------------------------------------------ balls
class B:
    __slots__ = ('c', 'r'); __array_priority__ = 1000
    def __init__(s, c, r=0.0):
        s.c = np.asarray(c, float); r = np.asarray(r, float); s.r = r if r.shape == s.c.shape else np.broadcast_to(r, s.c.shape)
    def __add__(s, o):
        if isinstance(o, B): c = s.c+o.c; return B(c, (s.r+o.r+np.abs(c)*U)*KK)
        c = s.c+o; return B(c, (s.r+np.abs(c)*U)*KK)
    __radd__ = __add__
    def __neg__(s): return B(-s.c, s.r)
    def __sub__(s, o): return s+(-o)
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        if isinstance(o, B):
            c = s.c*o.c; a = np.abs(s.c); b = np.abs(o.c)
            return B(c, (a*o.r+s.r*(b+o.r)+np.abs(c)*U+TINY)*KK)
        c = s.c*o; return B(c, (s.r*np.abs(o)+np.abs(c)*U+TINY)*KK)
    __rmul__ = __mul__
    def inv(s):
        a = np.abs(s.c); d = (a-s.r)*(1-2**-50)
        if np.any(d <= 0): raise ZeroDivisionError('ball contains 0')
        c = 1/s.c; return B(c, (s.r/(a*d)+np.abs(c)*2*U+TINY)*KK)
    def __truediv__(s, o): return s*(o.inv() if isinstance(o, B) else B(o).inv())
    def __rtruediv__(s, o): return s.inv()*o
    def __getitem__(s, i): return B(s.c[i], s.r[i])
    @property
    def hi(s): return s.c+s.r*KK+np.abs(s.c)*2*U
    @property
    def lo(s): return s.c-s.r*KK-np.abs(s.c)*2*U
    @property
    def mag(s): return (np.abs(s.c)+s.r)*KK
    def widen(s, x): return B(s.c, (s.r+x)*KK)
def hull(x, y):
    lo = np.minimum(x.lo, y.lo); hi = np.maximum(x.hi, y.hi); c = .5*(lo+hi)
    return B(c, np.maximum(hi-c, c-lo)*KK+np.abs(c)*4*U)
def where(m, x, y): return B(np.where(m, x.c, y.c), np.where(m, x.r, y.r))
# sin, cos, exp from + - * and rounding only, no library function. Error bounds: proof.md, Section 7. EL=16*2^-53 covers each of them
PH, PT = float.fromhex('0x1.921fb54400000p+0'), float.fromhex('0x1.0b4611a626331p-34')     # pi/2 = PH+PT+tiny, PH has 33 bits
LH, LT = float.fromhex('0x1.62e42fee00000p-1'), float.fromhex('0x1.a39ef35793c76p-33')     # log 2 = LH+LT+tiny, LH has 32 bits
SC_ = [(-1)**j/math.factorial(2*j+1) for j in range(9)]; CC_ = [(-1)**j/math.factorial(2*j) for j in range(9)]; EC_ = [1/math.factorial(j) for j in range(14)]
LAST = [None, None, None]
def sincos(x):
    """absolute error at most 12*2^-53 for |x|<=2^20. The last argument is kept, since sin and cos are mostly needed together"""
    if LAST[0] is x: return LAST[1], LAST[2]
    if not np.all(np.abs(x) <= 2.0**20): raise ArithmeticError('sincos range')
    k = np.rint(x*(2/math.pi)); r = (x-k*PH)-k*PT; z = r*r; s = SC_[8]; c = CC_[8]
    for j in range(7, 0, -1): s = s*z+SC_[j]; c = c*z+CC_[j]
    s = (s*z)*r+r; c = c*z+1.0; q = np.asarray(k).astype(np.int64) & 3; o = (q & 1) == 1
    S, C = np.where(o, c, s)*(1.0-(q & 2)), np.where(o, s, c)*(1.0-((q+1) & 2)); LAST[:] = [x, S, C]
    return S, C
def expf(x):
    """relative error at most 5*2^-53 for -700<=x<=700. Smaller x are replaced by -700, exp(-700)<TINY"""
    if not np.all(x <= 700): raise ArithmeticError('exp range')
    x = np.maximum(x, -700.0); k = np.rint(x/LH); r = (x-k*LH)-k*LT; p = EC_[13]
    for j in range(12, -1, -1): p = p*r+EC_[j]
    return np.ldexp(p, np.asarray(k).astype(np.int64))
def bcos(x): return B(sincos(x.c)[1], (np.minimum(x.r, 2)+EL)*KK)
def bsin(x): return B(sincos(x.c)[0], (np.minimum(x.r, 2)+EL)*KK)
def bexp(x):
    c = expf(x.c); r = x.r       # e^r-1 <= r+r^2/2+0.2184 r^3 for 0<=r<=1
    if not np.all(r <= 1): raise ArithmeticError('exp radius')
    return B(c, c*(r*(1+r*(.5+.2184*r))*KK+EL)*KK+TINY)
def bsum(x, axis=None):
    n = x.c.size if axis is None else x.c.shape[axis]
    return B(np.sum(x.c, axis=axis), (np.sum(x.r, axis=axis)+(n+2)*U*np.sum(np.abs(x.c), axis=axis))*(1+(n+4)*U)*KK)
def dot(w, X):
    """exact float vector w times ball matrix X (sum over modes)"""
    n = len(w); a = np.abs(w)
    return B(w@X.c, (a@(X.r+(n+2)*U*np.abs(X.c)))*(1+(n+4)*U)*KK+TINY)
def usum(x): x = np.asarray(x); return float(np.sum(x))*(1+(x.size+4)*U)   # upper bound of a sum of nonnegative floats
def usqrt(x): return np.sqrt(np.maximum(x, 0))*(1+4*U)
PI = B(math.pi, 1.3e-16); K = 2.0*PI; K2 = K*K

# ------------------------------------------------------------------ frequencies (proof.md, Section 1)
def modes(N):
    """n-th frequency lies in [(n+1)pi,(n+2)pi]. Even n: (n+2)pi. Odd n: the root of tan(x/2)=x/2. Balls, parity."""
    n = np.arange(1, N+1); p = np.where(n % 2 == 0, 1, -1); c = np.zeros(N); r = np.zeros(N)
    e = p > 0; ev = B((n[e]+2).astype(float))*PI; c[e], r[e] = ev.c, ev.r
    m = (n[~e]+2)*math.pi; x = m-4/m
    for _ in range(60): x = m-2*np.arctan(2/x)
    h = 2e-14*np.maximum(1, x/10)
    F = lambda y: bsin(B(y)*.5)-B(y)*.5*bcos(B(y)*.5)
    a, b = F(x-h), F(x+h); s = np.sign(a.c)
    if not (np.all(np.abs(a.c) > a.r) and np.all(np.abs(b.c) > b.r) and np.all(s*np.sign(b.c) < 0)): raise ArithmeticError('roots')
    if not (np.all(x-h > (n[~e]+1)*3.1415926535897936) and np.all(x+h < (n[~e]+2)*3.141592653589793)): raise ArithmeticError('root interval')
    c[~e] = x; r[~e] = h*KK
    return B(c, r), p
def weight(nu): return nu/(nu*nu-K2)                    # sqrt(2 B(nu)) = nu/(nu^2-k^2)

# ------------------------------------------------------------------ accumulated cell data
class Acc:
    """sums over modes of the enclosed coordinates Phi_nu on each cell, split by parity"""
    def __init__(s, n): z = lambda: B(np.zeros(n)); s.we, s.wo, s.wce, s.wco, s.ze, s.zo, s.cc = z(), z(), z(), z(), z(), z(), z(); s.rr = np.zeros(n)
    def add(s, Phi, w, z, p):
        e = p > 0; o = ~e
        s.we += dot(w[e], Phi[e]); s.wo += dot(w[o], Phi[o]); C = B(Phi.c)
        s.ze += dot(z[e], C[e]); s.zo += dot(z[o], C[o]); s.wce += dot(w[e], C[e]); s.wco += dot(w[o], C[o])
        s.cc += bsum(C*C, 0); s.rr = s.rr+np.sum(Phi.r**2, 0)*(1+(len(w)+4)*U)
    def g(s, sd): return s.we+sd*s.wo
    def rho(s, sd, f, R, tail):
        """upper bound of |P(Phi - f z)| on the cell, P = projection orthogonal to w, side sd (odd coordinates change sign on the right side).
        R=(w.w, z.z, z.w)"""
        W, zz, zw = R; wc = s.wce+sd*s.wco; zc = s.ze+sd*s.zo-zw*wc/W; zz = zz-zw*zw/W; fc = B(f.c)
        q = s.cc-wc*wc/W-2.0*(fc*zc)+fc*fc*zz
        return (np.sqrt((usqrt(q.hi)+usqrt(s.rr)+f.r*usqrt(zz.hi))**2*KK+tail**2*KK))*KK

def signs_of(tl, tu, ints, amb):
    """+1 on cells inside the lit intervals, -1 on cells outside, 0 on cells that may contain a cut"""
    s = -np.ones(len(tl))
    for x0, x1 in ints:
        s[(tl >= x0) & (tu <= x1)] = 1
        for x in (x0, x1):
            if x > 0: s[(tl < x) & (tu > x)] = 0
    for x0, x1 in amb: s[(tu > x0) & (tl < x1)] = 0
    return s

# ------------------------------------------------------------------ the core test (proof.md, Section 2)
QS = (64., 32., 16., 8., 4., 2., 1., .5)
def core(sides, W, E1, p1, v1o, ext, tau, orient, Lam=0.0, dmax_spec=None, info=None):
    """sides: list of dicts with g,f (balls), rho (upper), go (ball), s (sign pattern), wt (cell measure, inf for outer cells).
    Returns (ok, dstar, X) : every maximiser has loss ratio delta<=dstar and |v_perp(m)-v_perp(U1)|<=X."""
    wn = usqrt(W.hi); wl = math.sqrt(W.lo)*(1-4*U); p1lo, p1hi = float(p1.lo), float(p1.hi)
    if p1lo <= 0: return False, 'p1', None
    def mass(Ihi, wt):
        I = np.maximum(Ihi, 0); fin = np.isfinite(wt)
        return math.inf if np.any(I[~fin] > 0) else usum(I[fin]*wt[fin]*KK)
    def b(q, kap, k2):
        t = 0.
        for S in sides:
            def val(sg):
                x = B(S['rho'])-(q*sg)*S['g']
                if kap: x = x+(kap*sg)*S['f']
                if k2: x = x-(k2*sg)*S['go']
                return x.hi
            s = S['s']; I = np.where(s > 0, val(1.), np.where(s < 0, val(-1.), np.maximum(val(1.), val(-1.))))
            t += mass(I, S['wt'])
        return t*KK
    X0 = [(q, b(q, 0., 0.)) for q in QS]; lines = [((E1+x)/p1lo*KK, q*wn*KK) for q, x in X0]
    if orient:
        for q, kap, k2 in ext: lines.append(((E1+b(q, kap*tau, k2)+k2*max(float(v1o.hi), 0))/p1lo*KK, q*wn*KK))
    Lp = Lam/(p1lo*wl)*KK; ex = []
    for A, Q in lines:
        if not math.isfinite(A): continue
        # (A+Q d)^2 < (d-Lp)(2-d-Lp)
        aa = 1+Q*Q; bb = 1-A*Q; cc = A*A+2*Lp-Lp*Lp; di = bb*bb-aa*cc
        if bb > 0 and di > 0:
            x0 = (bb-math.sqrt(di))/aa*(1+1e-7)+1e-13; x1 = (bb+math.sqrt(di))/aa*(1-1e-7)
            good = lambda d: (A+Q*d)**2*(1+1e-13) < (d-Lp)*(2-d-Lp)*(1-1e-13)
            if x0 < x1 and x0 > Lp and good(x0) and good(x1): ex.append((x0, x1))
    if orient:
        dm = math.inf
        for cc in np.concatenate([np.linspace(-1.5, 1.5, 31), np.linspace(-.3, 0, 61)])*abs(tau):
            t = sum(mass((-(S['g']+(tau-cc)*S['f']-S['go'])).hi, S['wt']) for S in sides); dm = min(dm, t)
        dmax = 1+dm/(wl*p1lo)*KK
    else: dmax = dmax_spec
    if not math.isfinite(dmax): return False, 'dmax', None
    cur = dmax*KK; ch = True
    while ch:
        ch = False
        for x0, x1 in ex:
            if x0 < cur and x1 >= cur: cur = x0; ch = True
    if info is not None: info.update(dstar=cur, dmax=dmax, lines=lines)
    if cur > .3: return False, 'gap', None
    return True, cur, min((q*cur*p1hi*wn+x)*KK for q, x in X0)

def theta_bound(sides, chi, tau):
    """smallest tested th such that |theta|<th for every maximiser (balance of 1{G>0})"""
    def side_int(th, up):
        t = 0.
        for S in sides:
            hi = (S['g']+B(0*S['rho'], S['rho']*chi*KK)).hi; lo = (S['g']-B(0*S['rho'], S['rho']*chi*KK)).lo
            fl, fh, wt = S['f'].lo, S['f'].hi, S['wt']; fin = np.isfinite(wt); pos = fl > 0; neg = fh < 0; mix = ~(pos | neg)
            if up:   # upper bound of int m f when theta>=th
                on = pos & ~(hi*1.0-th*fl < -1e-300-1e-15*np.abs(th*fl)); sure = neg & (lo-th*fh > 1e-15*np.abs(th*fh))
                x = np.where(on | mix | sure, fh, 0.)
                if np.any(~fin & (on | mix)): return math.inf
            else:    # upper bound of -int m f when theta<=-th
                sure = pos & (lo+th*fl > 1e-15*np.abs(th*fl)); on = neg & ~(hi+th*fh < -1e-15*np.abs(th*fh))
                x = np.where(on | mix | sure, -fl, 0.)
                if np.any(~fin & (on | mix)): return math.inf
            x = np.where(fin, x, 0.); w = np.where(fin, wt, 0.); y = x*w
            t += float(np.sum(y))+(len(y)+8)*U*float(np.sum(np.abs(y)))*2
        return t
    for th in np.geomspace(1e-3, 3, 60)*abs(tau):
        if side_int(th, True) < 0 and side_int(th, False) < 0: return float(th)
    return None

def codes_of(S, chi, th):
    """1/-1: sign of G known, 2/-2: G increasing/decreasing in the folded coordinate, 0 unknown"""
    R = (S['g'].r+S['rho']*chi+th*S['f'].mag+np.abs(S['g'].c)*4*U)*KK; R1 = (S['g1'].r+S['rho1']*chi+th*S['f1'].mag+np.abs(S['g1'].c)*4*U)*KK
    cd = np.zeros(len(R), int); cd[S['g1'].c > R1] = 2; cd[S['g1'].c < -R1] = -2; cd[S['g'].c > R] = 1; cd[S['g'].c < -R] = -1
    return cd
def count_components(full, zero_ends=True, conv=None):
    """upper bound for the number of components of {G>0}, or None. full: codes from t=0 to t=1 (derivative in t).
    conv: optional curvature signs of the cells next to t=1 (+1 convex, -1 concave, 0 unknown)."""
    full = np.asarray(full)
    if conv is not None:            # after the last cell with G>0: decreasing cells, then only cells with G convex up to t=1, where G=0
        ix = np.nonzero(full == 1)[0]; i = ix[-1]+1 if len(ix) else 0
        while i < len(full) and full[i] == -2: i += 1
        if len(ix) and np.all(conv[i:] == 1): full = full[:ix[-1]+1]        # no further positive component (proof.md, Lemma 8)
    sg = []; run = []
    for c in list(full):
        if abs(c) == 1:
            if run:
                g = set(run)
                if 0 in g or len(g) > 1: return None
                if not sg:
                    if zero_ends: sg.append(1 if g == {2} else -1)
                    elif g == {-2} and c == -1: sg.append(1)
                    elif g == {2} and c == 1: sg.append(-1)
                run = []
            if not sg or sg[-1] != c: sg.append(int(c))
        else: run.append(int(c))
    if run:
        g = set(run)
        if not sg: return None
        if not zero_ends:
            if 0 in g or len(g) > 1: return None
            if g == {2} and sg[-1] == -1: sg.append(1)
        elif 0 not in g and len(g) == 1: sg.append(1 if g == {-2} else -1)
        else: return None
    return sum(1 for i, x in enumerate(sg) if x == 1 and (i == 0 or sg[i-1] != 1))

# ------------------------------------------------------------------ regime II : boxes in l
class Grid:
    def __init__(s, N, edges):
        s.N = N; s.nu, s.p = modes(N); s.odd = s.p < 0; s.ed = edges; s.tl = edges[:-1]; s.tu = edges[1:]
        s.tc = .5*(s.tl+s.tu); s.h = np.maximum(s.tu-s.tc, s.tc-s.tl)*(1+4*U); s.wt = (s.tu-s.tl)*(1+4*U)
        nu = s.nu; q = B(np.where(s.odd, 2/nu.c, 0), np.where(s.odd, 2*nu.r/nu.c**2*1.01+1e-16, 0)); s.q = q
        x = B(nu.c[:, None], nu.r[:, None])*s.tc; c, S = bcos(x), bsin(x); qq = B(q.c[:, None], q.r[:, None]); nn = B(nu.c[:, None], nu.r[:, None])
        s.rh = c-qq*S; s.rh1 = -(nn*(S+qq*c)); s.amp = usqrt((1+q*q).hi)*KK; s.wn = weight(nu)
        y = K*s.tc; s.ck, s.sk = bcos(y), bsin(y); s.nu2 = (nu*nu).hi
def grid_edges(l, n):
    t0 = min(l, .05/max(1, (l/.4)**2)); x = np.linspace(0, .5, 20001); d = 1+.25/(x+t0)
    F = np.concatenate([[0], np.cumsum(.5*(d[1:]+d[:-1])*np.diff(x))]); e = np.interp(np.linspace(0, F[-1], n+1), F, x); e[0] = 0; e[-1] = .5
    return e
def ec_es(t, l):
    """cosh((1/2-t)/l)/cosh(1/(2l)) and sinh((1/2-t)/l)/sinh(1/(2l)), t a ball or float array, l exact"""
    li = 1.0/B(l); t = t if isinstance(t, B) else B(t); x = bexp(-(t*li)); y = bexp((t-1.0)*li); E = bexp(-li)
    return (x+y)/(1.0+E), (x-y)/(1.0-E)
def scale_ratio(nu, l):
    L = B(l)*l; lam2 = nu[0]*nu[0]; return (1.0+L*lam2)/(1.0+L*(nu*nu))
def tails(N, l0, l1, lam):
    """bounds of |(Phi_nu)_{n>N}|, |(Phi_nu')_{n>N}|, |(PhiH_nu)_{n>N}|, using nu_n>=(n+1)pi and |D|<=2.01, |D'|<=1.01nu+coth/l"""
    M = 60000; v = (np.arange(N+1, N+M+1)+1)*math.pi*(1-1e-14); a = 1+l0*l0*lam*lam*(1+1e-12); k2 = 4*math.pi**2*(1+1e-14)
    sg = v/(v*v-k2)*a/(1+l0*l0*v*v); E_ = bexp(-1.0/B(l1)); ct = float(((1.0+E_)/(1.0-E_)).hi)/l0*(1+1e-12)
    V = (N+M+1)*math.pi*(1-1e-14); r = 1.001*a/(l0*l0)      # beyond: sg<=r/v^3
    T0 = 2.01*math.sqrt(usum(sg**2)+r*r/(5*math.pi*(V*V*V*V*V))); T1 = math.sqrt(usum((sg*(1.01*v+ct))**2)+(1.01*r+ct*r/V)**2/(3*math.pi*(V*V*V)))
    aH = 1+l1*l1*lam*lam*(1+1e-12); TH = 1.01*aH*math.sqrt(usum((v/(v*v-k2))**2)+1.001**2/(math.pi*V))
    return T0*(1+1e-9), T1*(1+1e-9), TH*(1+1e-9)
def float_ref(phi, prim, cuts, a_scale):
    """floating reference: w=v(U0)/|v(U0)|, tau, z. Any values are admissible in the proof."""
    a, b, c = cuts; A, fa = prim(a); Bb, fb = prim(b); C, fc = prim(c); v = A+(C-Bb); w = v/math.sqrt(v@v)
    ph, f = phi(a); tau = float(ph@w/f); num = 0; den = 0
    for t in ([a, b]+([c] if c < 1 else [])):
        ph, f = phi(t); h = 1e-5*a_scale; G = lambda x: phi(x)[0]@w-tau*phi(x)[1]
        s = abs(G(t+h)-G(t-h))/(2*h) if t+h < 1 else abs(G(t)-G(t-h))/h
        pp = ph-w*(ph@w); num = num+pp*f/s; den += f*f/s
    return w, tau, num/den
def ref_mid(G, l, cuts):
    nu, p = G.nu.c, G.p; sg = nu/(nu**2-4*math.pi**2)*(1+l*l*nu[0]**2)/(1+l*l*nu**2); q = np.where(p < 0, 2/nu, 0); k = 2*math.pi
    def half(t): x = math.exp(-t/l); y = math.exp(-(1-t)/l); E = math.exp(-1/l); return x, y, E
    def phi(t):
        P = 1. if t <= .5 else p; t = min(t, 1-t); x, y, E = half(t)
        return P*sg*(np.cos(nu*t)-q*np.sin(nu*t)-np.where(p > 0, (x+y)/(1+E), (x-y)/(1-E))), (x+y)/(1+E)-math.cos(k*t)
    def prim(t):
        x, y, E = half(t); return sg*((np.sin(nu*t)+q*(np.cos(nu*t)-1))/nu-np.where(p > 0, l*(1-E-x+y)/(1+E), l*(1+E-x-y)/(1-E))), 0.
    return float_ref(phi, prim, cuts, cuts[0])
EXT = [(q, kap, k2) for q in (2., 1., .5) for k2 in (0., .6, 1.2) for kap in (0., .3, .8)]
def box_mid(G, l0, l1, cuts, info=None, mutate=None):
    """certifies: for every l in [l0,l1] each maximiser has at most two intervals. cuts=(a,b,c), U0=[0,a]u[b,c]"""
    info = {} if info is None else info; nu, p, odd = G.nu, G.p, G.odd; lam = float(nu.c[0]); n = len(G.tc); a, b, c = cuts
    w, tau, z = ref_mid(G, .5*(l0+l1), cuts)
    if mutate: w, tau, z = mutate(w, tau, z)
    W = bsum(B(w)*B(w)); Rf = (W, bsum(B(z)*B(z)), bsum(B(z)*B(w)))
    c0, s0 = ec_es(G.tc, l0); c1, s1 = ec_es(G.tc, l1); ec, es = hull(c0, c1), hull(s0, s1)
    i0, i1 = 1.0/B(l0), 1.0/B(l1); E0, E1_ = bexp(-i0), bexp(-i1)
    th = hull((1.0-E0)/(1.0+E0), (1.0-E1_)/(1.0+E1_)); li = hull(i0, i1)
    d_c = -(li*es*th); d_s = -(li*ec/th); e2 = ec_es(G.tl, l1)[0].hi*(i0*i0).hi*KK      # derivatives of e_c, e_s and a bound of the second derivatives
    sr = hull(scale_ratio(nu, l0), scale_ratio(nu, l1)); sg = G.wn*sr; T0, T1, TH = tails(G.N, l0, l1, lam)
    A, A1 = Acc(n), Acc(n); h = G.h
    f0 = ec-G.ck; f1c = d_c+K*G.sk; m2f = (K2.hi+e2)*KK
    f = f0.widen((f1c.mag+m2f*h/2)*h*KK); f1 = f1c.widen(m2f*h*KK)
    for i in range(0, G.N, 256):
        j = slice(i, i+256); od = odd[j][:, None]; M2 = ((G.nu2*G.amp)[j][:, None]+e2)*KK
        D = G.rh[j]-where(od, B(es.c[None], es.r[None]), B(ec.c[None], ec.r[None])); D1 = G.rh1[j]-where(od, B(d_s.c[None], d_s.r[None]), B(d_c.c[None], d_c.r[None]))
        S = B(sg.c[j][:, None], sg.r[j][:, None])
        A.add(S*D.widen((D1.mag+M2*h/2)*h*KK), w[j], z[j], p[j]); A1.add(S*D1.widen(M2*h*KK), w[j], z[j], p[j])
    # balance: U1=[0,a]u[b1,c], |b1-b|<=db
    def intec(t0, t1, l, odd_):
        x0, x1 = [bexp(-(B(t)/B(l))) for t in (t0, t1)]; y0, y1 = [bexp((B(t)-1.0)/B(l)) for t in (t0, t1)]; E = bexp(-1.0/B(l))
        return B(l)*(x0-x1+(y0-y1))/(1.0-E) if odd_ else B(l)*(x0-x1+(y1-y0))/(1.0+E)
    rb = 1-b; rc = 1-c      # exact for the stored cuts (checked)
    if not (b == 1-rb and c == 1-rc and .5 <= b < c <= 1 and 0 < a < .5): return False, 'cuts'
    pieces = [(0., a, 1.), (rc, rb, -1.)]
    F = sum((hull(intec(x, y, l0, 0), intec(x, y, l1, 0))-(bsin(K*y)-bsin(K*x))/K for x, y, _ in pieces), B(0.))
    db = 0.
    for _ in range(8):
        ix = (G.tu >= rb-db) & (G.tl <= rb+db); fm = f.lo[ix].min()
        if fm <= 0: return False, 'fmin'
        nd = float(F.mag)/fm*(1+1e-9)+1e-15
        if nd <= db: break
        db = nd*1.05
    else: return False, 'db'
    if rb+db > .5 or rb-db <= rc: return False, 'db range'
    v = B(np.zeros(G.N))
    for x, y, sd in pieces:
        Ie = hull(intec(x, y, l0, 0), intec(x, y, l1, 0)); Io = hull(intec(x, y, l0, 1), intec(x, y, l1, 1))
        r = (bsin(nu*y)-bsin(nu*x)+G.q*(bcos(nu*y)-bcos(nu*x)))/nu
        P = np.where(odd, sd, 1.); v = v+P*(sg*(r-where(odd, Io, Ie)))
    # mask changed between b and b1: enclose Phi for all t with |t-(1-b)|<=db
    tb = B(rb, db*KK+U); ca, sa_ = ec_es(tb, l0); cb, sb_ = ec_es(tb, l1); eb = where(odd, hull(sa_, sb_), hull(ca, cb))
    v = v.widen(db*(sg*(bcos(nu*tb)-G.q*bsin(nu*tb)-eb)).mag*KK)
    U_len = a+(c-b)+db; tl = T0*U_len*KK
    p1, Eb, v1o = proj(v, w, W, tl, odd)
    sL = signs_of(G.tl, G.tu, [(0., a)], []); sR = signs_of(G.tl, G.tu, [(rc, rb)], [(rb-db, rb+db)])
    sides = []
    for sd, s in ((1., sL), (-1., sR)):
        sides.append(dict(g=A.g(sd)-tau*f, f=f, rho=A.rho(sd, f, Rf, T0), go=sd*A.wo, s=s, wt=G.wt, g1=A1.g(sd)-tau*f1, f1=f1, rho1=A1.rho(sd, f1, Rf, T1)))
    if info.get('want'): info['dump'] = dict(kind='mid', sides=sides, w=w, tau=tau, z=z, tl=G.tl, tu=G.tu, v=v, U=cuts, N=G.N, p1=p1, Eb=Eb)
    spec = l1 <= .06; dms = None
    if spec:
        dms = spectral_dmax(nu, w, W, p1, 1+l1*l1*lam*lam*(1+1e-12))
        if dms is None: return False, 'spec'
    ok, ds, X = core(sides, W, Eb, p1, v1o, EXT, tau, not spec, 0., dms, info)
    if not ok: return False, ds
    gam = float(p1.lo)*(1-ds)/usqrt(W.hi)*(1-1e-14); chi = (Eb+X)/gam*KK; th_ = theta_bound(sides, chi, tau); info.update(X=X, chi=chi, th=th_, db=db)
    if th_ is None: return False, 'theta'
    cL, cR = codes_of(sides[0], chi, th_), codes_of(sides[1], chi, th_)
    full = np.concatenate([cL, np.where(np.abs(cR) == 2, -cR, cR)[::-1]]); m = count_components(full); info.update(full=full)
    if m is None:       # curvature near t=1 : l^2 G''=G-H
        ne = min(n, int(np.searchsorted(G.tl, .1))); H = Acc(ne); aa = hull(1.0+B(l0)*l0*(nu[0]*nu[0]), 1.0+B(l1)*l1*(nu[0]*nu[0])); wnH = G.wn*aa
        rad = (G.nu.hi*G.amp)[:, None]*h[None, :ne]*KK
        H.add(B(wnH.c[:, None], wnH.r[:, None])*G.rh[:, :ne].widen(rad), w, z, p)
        if info.get('want'): info['dumpH'] = H
        ak = hull(1.0+B(l0)*l0*K2, 1.0+B(l1)*l1*K2); fH = -(ak*G.ck[:ne].widen(K.hi*h[:ne]*KK)); S = sides[1]
        gH = H.g(-1.)-tau*fH; rH = H.rho(-1., fH, Rf, TH); d = S['g'][:ne]-gH; R = (d.r+(S['rho'][:ne]+rH)*chi+th_*(S['f'].mag[:ne]+fH.mag)+np.abs(d.c)*4*U)*KK
        cv = np.zeros(ne, int); cv[d.c > R] = 1; cv[d.c < -R] = -1
        conv = np.zeros(2*n, int); conv[-ne:] = cv[::-1]; m = count_components(full, True, conv); info['curv'] = True
    info['comp'] = m
    return (m is not None and m <= 2), ('ok' if m is not None and m <= 2 else 'structure')
def proj(v, w, W, tail, odd):
    """v ball vector: p1=v.w/|w|, bound of the orthogonal part, and v.w_odd"""
    if not .5 < float(W.c) < 2: raise ArithmeticError('w is not normalised')
    d = dot(w, v); wn = B(math.sqrt(W.c), (W.r+W.c*4*U)*KK); p1 = d/wn; lam = d.c/W.c; q = B(v.c)-B(w)*float(lam)
    E = math.sqrt((math.sqrt(usum((q.mag)**2))+math.sqrt(usum(v.r**2)))**2+tail**2)*(1+1e-12)
    return p1, E, dot(np.where(odd, w, 0.), v)
def spectral_dmax(nu, w, W, p1, scale):
    """small l: J<=b2/4+(b1-b2)theta^2 and J>=(p1/scale)^2, orientation v_1>=0"""
    b = weight(nu[:2]); b = b*b*.5; b1, b2 = b[0], b[1]; J = B(float(p1.lo)/scale*(1-1e-13)); J = J*J
    c2 = float(((1.0-b2/(4.0*J))/(1.0-b2/b1)).lo); w1 = float(w[0])/usqrt(W.hi)*(1-1e-14)
    if c2 <= 0 or w1 <= 0 or c2 >= 1: return None
    cs = math.sqrt(c2)*w1-math.sqrt(1-c2)*math.sqrt(max(1-w1*w1, 0)+1e-14)-1e-12
    return 1-cs if cs > 0 else None

# ------------------------------------------------------------------ regime III : boxes in s=l^-2, s in (0,s1]
def series(q, coef):
    """sum coef[n] q^n for a ball q>=0 with q<=1/4. The coefficients are positive and at most 1/n!. Remainder below 1e-17 for 12 terms"""
    x = B(q.c*0+coef[-1], q.c*0+coef[-1]*U*KK)
    for a in coef[-2::-1]: x = x*q+B(a, a*U*KK)       # each stored coefficient is rounded, relative error at most U
    return x.widen(1e-16)
H_C = [1/math.factorial(2*n+1) for n in range(12)]; CH_C = [1/math.factorial(2*n) for n in range(12)]
def end_terms(t, s):
    """Ec=(1-e_c)/(s t), Eo=(1-2t-e_s)/(s t) for t a ball in [0,1/2], s a ball in (0,1]"""
    q = s*.25; om = 1.0-t; u = 1.0-2.0*t; u2 = u*u
    Ec = .5*om*series(q*(t*t), H_C)*series(q*(om*om), H_C)/series(q, CH_C)
    P = B(t.c*0+1.0); G_ = B(t.c*0); up_ = B(t.c*0+1.0); fac = B(1.0)
    for n in range(1, 12):
        a = 1/math.factorial(2*n+1); G_ = G_+up_*fac*B(a, a*U*KK); up_ = up_*u2+1.0; fac = fac*q
    Eo = u*om*G_.widen(1e-16)/series(q, H_C)
    return Ec, Eo
def bsinc(y): return bsin(y)/y
def tails_large(N, s1, lam):
    M = 60000; v = (np.arange(N+1, N+M+1)+1)*math.pi*(1-1e-14); a = (s1+lam*lam)*(1+1e-12); k2 = 4*math.pi**2*(1+1e-14); V = (N+M+1)*math.pi*(1-1e-14)
    sg = v/(v*v-k2)*a       # times nu^2/(s+nu^2)<=1
    Ta = math.sqrt(usum((sg*(.5+.91/v))**2)+(.51*a)**2*1.01/(math.pi*V)); Tb = .5*math.sqrt(usum((sg/v**2)**2)+a*a*1.01/(5*math.pi*(V*V*V*V*V)))
    Tc = math.sqrt(usum((sg*(.521+1/v+5/v**2))**2)+(.53*a)**2*1.01/(math.pi*V))
    return Ta*(1+1e-9), Tb*(1+1e-9), Tc*(1+1e-9)
def ref_large(nu, p, sg, s, xa, xb):
    k = 2*math.pi
    def half(x):
        t = s*x; Ec, Eo = [float(y.c) for y in end_terms(B(t), B(s))]; A = lambda v: v*v*x/2*np.sinc(v*t/2/math.pi)**2
        return sg*(-A(nu)+np.where(p < 0, 2*(1-np.sinc(nu*t/math.pi))/s-0*nu+Eo, Ec)), float(A(k))-Ec
    gx, gw = np.polynomial.legendre.leggauss(24)
    def integ(x1): return sum(.5*x1*wt*(.5*x1*(1+g))*half(.5*x1*(1+g))[0] for g, wt in zip(gx, gw))
    v = integ(xa)+p*integ(xb); w = v/math.sqrt(v@v); fa, ga = half(xa); fb, gb = half(xb); fb = p*fb; tau = float(fa@w/ga); num = 0; den = 0
    for ph, f, x, P in ((fa, ga, xa, 1.), (fb, gb, xb, p)):
        h = 1e-5*xa; S = abs(((P*(half(x+h)[0]-half(x-h)[0]))@w)-tau*(half(x+h)[1]-half(x-h)[1]))/(2*h)/x
        pp = ph-w*(ph@w); num = num+pp*f/S; den += f*f/S
    return w, tau, num/den
def blocks(N, N2, ratio):
    """groups the modes N<n<=N2 of equal parity: (centre, half width) of the frequencies, parity, sums of a_nu^2/(s+lam^2)^2 as functions of s"""
    ed = [N]
    while ed[-1] < N2: ed.append(min(N2, max(ed[-1]+2, int(ed[-1]*ratio))))
    out = []
    for i, j in zip(ed[:-1], ed[1:]):
        for par in (1, -1):
            n = np.arange(i+1, j+1); n = n[(n % 2 == 0) == (par > 0)]
            if len(n) == 0: continue
            # odd n: nu=(n+2)pi-2arctan(2/nu) lies in [(n+2)pi-4.1/((n+1)pi),(n+2)pi]
            hi_ = (n+2)*math.pi*(1+4*U); lo_ = (n+2)*math.pi*(1-4*U)-(0 if par > 0 else 4.1/((n+1)*math.pi)); c = .5*(hi_[-1]+lo_[0])
            out.append((c, max(hi_[-1]-c, c-lo_[0])*KK, par, B(.5*(lo_+hi_), .5*(hi_-lo_)*KK+4*U*hi_)))
    return out
def block_alpha(bl, s, lam2):
    """alpha=(sum a_nu^2)^(1/2), a_nu=sqrt(2B)(s+lam^2)/(s+nu^2) nu^2/2, at an exact s"""
    nu = bl[3]; a = weight(nu)*(nu*nu)/(nu*nu+s)*.5; q = bsum(a*a); c = math.sqrt(float(q.c)); return B(c, (float(q.r)/c+4*U*c)*KK)*(lam2+s)
MODE_CACHE = {}
def get_modes(N):
    if N not in MODE_CACHE: MODE_CACHE[N] = modes(N)
    return MODE_CACHE[N]
def box_large(s0, s1, xa, xb, N=150, n=1200, X=.3, N2=100000, ratio=1.06, info=None, mutate=None):
    """certifies: for every l with s0<=l^-2<=s1, l finite, each maximiser has at most two intervals. U0=[0,s xa]u[1-s xb,1]"""
    info = {} if info is None else info; nu, p = get_modes(N); odd = p < 0; lam = float(nu.c[0])
    sc = .5*(s0+s1); hs = max(s1-sc, sc-s0)*KK+2*U*s1; s = B(sc, hs)
    if (N, N2, ratio) not in MODE_CACHE: MODE_CACHE[N, N2, ratio] = blocks(N, N2, ratio)
    BL = MODE_CACHE[N, N2, ratio]; nb = np.array([q[0] for q in BL]); db_ = np.array([q[1] for q in BL]); pb = np.array([q[2] for q in BL]); lam2 = nu[0]*nu[0]
    al = [hull(block_alpha(q, s0, lam2), block_alpha(q, s1, lam2)) for q in BL]; al = B(np.array([float(q.c) for q in al]), np.array([float(q.r) for q in al]))
    sgf = nu.c/(nu.c**2-4*math.pi**2)*(sc+lam**2)/(sc+nu.c**2)
    w, tau, z = ref_large(np.append(nu.c, nb), np.append(p, pb), np.append(sgf, 2*al.c/nb**2), sc, xa, xb); pe = np.append(p, pb); odde = pe < 0; NT = len(pe)
    if mutate: w, tau, z = mutate(w, tau, z)
    W = bsum(B(w)*B(w)); Rf = (W, bsum(B(z)*B(z)), bsum(B(z)*B(w)))
    sg = weight(nu)*hull((nu[0]*nu[0]+s0)/(nu*nu+s0), (nu[0]*nu[0]+s1)/(nu*nu+s1)); Ta, Tb, Tc = tails_large(N2, s1, lam)
    # inner zone: cells in x=t/s, dense near the cuts
    x1 = 2.5*max(xa, xb); ed = np.unique(np.concatenate([np.linspace(0, x1, n), np.linspace(x1, X, n//4+1), [xa, xb]])); xl, xu = ed[:-1], ed[1:]
    xc = .5*(xl+xu); hx = np.maximum(xu-xc, xc-xl)*(1+4*U); wt = .5*(xu-xl)*(xu+xl)*(1+8*U); dx = 2*hx
    tb_ = (s*B(xc, hx)); Ec, Eo = end_terms(tb_, s)
    def AC(v, isodd):
        """balls for A and C on (s box) at x=xc, extra radii for the x cell, and for the cell mean; v ball column"""
        y = v*(sc*.5)*xc; sy = bsinc(y); vh = v.hi; yh = vh*(s1*.5)*xu*KK
        A = v*v*(.5*B(xc))*(sy*sy); ds = vh**2*xc*np.minimum(yh/3, .5)*(vh*xc*.5)*hs*KK
        A = A.widen(ds); ax = .521*vh**2; a2 = vh**2*np.minimum(5*yh/3, 1.32)*(vh*s1*.5)
        Y = 2.0*y; Yh = 2*yh; sY = bsinc(Y); C = 2.0*(1.0-sY)/B(sc); C = C.widen(2/3*vh**2*xc**2*hs*KK); cx = 2*vh*np.minimum(Yh/3, .5); c2 = 2*vh*(vh*s1)/3
        m = bsinc(Y)-.5*(sy*sy); dy = .5*vh*(s1*hx+xc*hs)*KK; m = (v*v)*m.widen(np.minimum(5*yh/3, 1.32)*dy)
        s1p = (bcos(Y)-sY)/Y; c1 = -2.0*(v*s1p.widen(2*dy/3*KK))
        o = np.where(isodd, 1., 0.)
        return A, C*o, (ax+cx*o)*KK, (a2+c2*o)*KK, m, c1*o
    kk = B(np.array([[K.c]]), np.array([[K.r]])); A_, _, ax, a2, m_, _ = AC(kk, np.array([[False]])); A_ = A_[0]; m_ = m_[0]
    lc = 1/(1-tb_.hi)+s1/6; lo_ = 2/(1-2*tb_.hi)+1/(1-tb_.hi)+s1/10; dEc = s1*Ec.mag*lc*KK; dEo = s1*Eo.mag*lo_*KK
    mean = lambda ax, a2: (ax*dx*dx/(12*xc)+a2*dx*dx/8)*KK
    f = A_.widen(ax[0]*hx*KK)-Ec; fmean = A_.widen(mean(ax[0], a2[0]))-Ec; f1 = m_.widen(dEc)
    acc, acc1 = Acc(len(xc)), Acc(len(xc)); va, vb = B(np.zeros(NT), np.zeros(NT)), B(np.zeros(NT), np.zeros(NT)); ina = xu <= xa; inb = xu <= xb; vm = np.zeros((NT, len(xc)))
    for i in range(0, N, 256):
        j = slice(i, min(i+256, N)); od = odd[j][:, None]; v = B(nu.c[j][:, None], nu.r[j][:, None]); S = B(sg.c[j][:, None], sg.r[j][:, None])
        A, C, ax, a2, m, c1 = AC(v, od); E_ = where(od, B(Eo.c[None], Eo.r[None]), B(Ec.c[None], Ec.r[None])); dE = np.where(od, dEo, dEc)
        core_ = C-A; Phi = S*(core_.widen(ax*hx*KK)+E_); acc.add(Phi, w[j], z[j], p[j]); acc1.add(S*(c1-m).widen(dE), w[j], z[j], p[j])
        Pm = S*(core_.widen(mean(ax, a2))+E_); va.c[j], va.r[j] = (lambda q: (q.c, q.r))(bsum((Pm*B(wt, wt*8*U))[:, ina], 1)); vm[j] = Phi.mag
        vb.c[j], vb.r[j] = (lambda q: (q.c, q.r))(bsum((Pm*B(wt, wt*8*U))[:, inb], 1))
    WTm = B(wt, wt*8*U); j = slice(N, NT); v = nb[:, None]; dv = db_[:, None]; al_ = B(al.c[:, None], al.r[:, None])    # block coordinates
    y = B(v)*(sc*.5)*xc; sy = bsinc(y); yh = .5*(v+dv)*s1*xu*KK; m3 = np.minimum(yh/3, .5); small = 1.82/(v-dv)*xu+1/(v-dv)**2; yl = np.maximum(.5*(v-dv)*s0*xl*(1-8*U), 1e-150)
    base = xc*m3*(v+dv)*xc*hs+xc*m3*s1*xc*dv; cap = xu*(sy*sy).mag+xu/yl**2      # |x sinc^2(y)| <= x/y^2 on the whole cell
    G0 = -(B(xc)*(sy*sy)); m5 = np.minimum(5*yh/3, 1.32); dy = .5*((v+dv)*(s1*hx+xc*hs)+s1*xc*dv)
    Phi = al_*G0.widen((np.minimum(base+1.042*hx, cap)+small)*KK*KK); acc.add(Phi, w[j], z[j], pb); vm[j] = Phi.mag
    Pm = al_*G0.widen((np.minimum(base+1.042*dx*dx/(12*xc)+m5*(v+dv)*s1*dx*dx/8, cap)+small)*KK*KK)
    for q, sel in ((va, ina), (vb, inb)): t_ = bsum((Pm*WTm)[:, sel], 1); q.c[j], q.r[j] = t_.c, t_.r
    m = 2.0*bsinc(2.0*y)-sy*sy; capm = m.mag+1/yl+1/yl**2; acc1.add(-(al_*m.widen((np.minimum(2*m5*dy, capm)+2/(v-dv)+2*np.maximum(dEc, dEo)/(v-dv)**2)*KK*KK)), w[j], z[j], pb)
    WT = B(wt, wt*8*U); F = bsum((fmean*WT)[ina])+bsum((fmean*WT)[inb]); db = 0.
    for _ in range(8):
        ix = (xu >= xb-db) & (xl <= xb+db); fm = f.lo[ix].min()*(xb-db)
        if fm <= 0: return False, 'fmin'
        nd = float(F.mag)/fm*(1+1e-9)+1e-15
        if nd <= db: break
        db = nd*1.05
    else: return False, 'db'
    if xb+db >= X or xb-db <= 0: return False, 'db range'
    v = va+np.where(odde, -1., 1.)*vb; v = v.widen(db*(xb+db)*vm[:, ix].max(1)*KK)
    tl = usum((Ta*xu+Tb)*wt*((xl < xa)*1.+(xl < xb+db)*1.))
    p1, Eb, v1o = proj(v, w, W, tl, odde); T0 = (Ta*xu+Tb)*KK
    # outer zone: t in [X s,1/2], everything divided by one more factor x. y=s/t=1/x enters linearly, both end values are used.
    te = np.concatenate([[0], np.geomspace(2e-3, .05, 160), np.linspace(.05, .5, 800)[1:]]); te = te[(np.append(te[1:], 1) > X*s0)]; ol, ou = te[:-1], te[1:]; oc = .5*(ol+ou); oh = np.maximum(ou-oc, oc-ol)*(1+4*U); tb2 = B(oc, oh)
    OEc, OEo = end_terms(tb2, s); y0 = s0/ou*(1-4*U); y1 = np.minimum(1/X, s1/np.maximum(ol, 1e-300))*(1+4*U); y1 = np.maximum(y1, y0)
    def ACo(v, isodd):
        y = v*.5*oc; sy = bsinc(y); vh = v.hi; yh = .5*vh*ou*KK; A = v*v*.5*(sy*sy); top = .5*vh**2*KK
        A = A.widen(np.minimum(.5*(vh*vh*vh)*np.minimum(yh/3, .5)*oh, np.maximum(A.c, top-A.c)+A.r)*KK)
        C = 2.0*(1.0-bsinc(2.0*y))/B(oc); C = C.widen(np.minimum(vh**2, (vh+2.44/np.maximum(ol, 1e-300))/np.maximum(ol, 1e-300))*oh*KK)
        return A, C*np.where(isodd, 1., 0.)
    Ak, _ = ACo(kk, np.array([[False]])); Ak = Ak[0]; outer = []
    ao = [Acc(len(oc)), Acc(len(oc))]
    for i in range(0, N, 256):
        j = slice(i, min(i+256, N)); od = odd[j][:, None]; v = B(nu.c[j][:, None], nu.r[j][:, None]); S = B(sg.c[j][:, None], sg.r[j][:, None]); A, C = ACo(v, od)
        E_ = where(od, B(OEo.c[None], OEo.r[None]), B(OEc.c[None], OEc.r[None]))
        for a_, y in zip(ao, (y0, y1)): a_.add(S*(C-A+E_*B(y)), w[j], z[j], p[j])
    v = nb[:, None]; dv = db_[:, None]; y = B(v)*.5*oc; sy = bsinc(y); yh = .5*(v+dv)*ou*KK; m3 = np.minimum(yh/3, .5); sq = sy*sy; j = slice(N, NT); al_ = B(al.c[:, None], al.r[:, None])
    dev = np.minimum(m3*((v+dv)*oh+ou*dv), np.maximum(sq.c, 1-sq.c)+sq.r)+1.82/(v-dv)
    for a_, ye in zip(ao, (y0, y1)): a_.add(-(al_*sq.widen((dev+ye/(v-dv)**2)*KK*KK)), w[j], z[j], pb)
    sides = []; inf = np.full(len(oc), np.inf)
    for sd, xcut, amb in ((1., xa, []), (-1., xb, [(xb-db, xb+db)])):
        S = dict(g=acc.g(sd)-tau*f, f=f, rho=acc.rho(sd, f, Rf, T0), go=sd*acc.wo, s=signs_of(xl, xu, [(0., xcut)], amb), wt=wt, g1=acc1.g(sd)-tau*f1, f1=f1, rho1=acc1.rho(sd, f1, Rf, Tc)); sides.append(S)
    for sd in (1., -1.):
        for a_, y in zip(ao, (y0, y1)):
            fo = Ak-OEc*B(y); sides.append(dict(g=a_.g(sd)-tau*fo, f=fo, rho=a_.rho(sd, fo, Rf, (Ta+Tb*y)*KK), go=sd*a_.wo, s=-np.ones(len(oc)), wt=inf, g1=B(0*oc), f1=B(0*oc), rho1=inf))
    if info.get('want'): info['dump'] = dict(kind='large', sides=sides, w=w, tau=tau, z=z, xl=xl, xu=xu, ol=ol, ou=ou, y0=y0, y1=y1, p1=p1, N=N, BL=BL, X=X)
    if not all(np.all(S['f'].lo > 0) for S in sides[2:]): return False, 'outer f'       # so f>0 for all y between the two end values
    ok, ds, Xx = core(sides, W, Eb, p1, v1o, EXT, tau, True, 0., None, info)
    if not ok: return False, ds
    gam = float(p1.lo)*(1-ds)/usqrt(W.hi)*(1-1e-14); chi = (Eb+Xx)/gam*KK; th_ = theta_bound(sides, chi, tau); info.update(X=Xx, chi=chi, th=th_, db=db)
    if th_ is None: return False, 'theta'
    cd = [codes_of(S, chi, th_) for S in sides]; info['outer'] = all(np.all(c == -1) for c in cd[2:])
    if not info['outer']: return False, 'outer sign'
    full = np.concatenate([cd[0], [-1], np.where(np.abs(cd[1]) == 2, -cd[1], cd[1])[::-1]]); m = count_components(full); info.update(full=full, comp=m)
    if abs(full[0]) != 1 or abs(full[-1]) != 1: return False, 'end cells'        # G/(s t) does not vanish at the clamps, so its sign must be known there
    return (m is not None and m <= 2), ('ok' if m is not None and m <= 2 else 'structure')

# ------------------------------------------------------------------ regime I : all l in (0,l0], comparison of temperatures
def box_small(l0, a, N=2000, n=4000, N0=12, C=8.0, alen=.012, info=None, mutate=None):
    """certifies: for every l in (0,l0] each maximiser has at most two intervals (l0<=.003, |a-.15|<=1e-3)"""
    info = {} if info is None else info
    if not (0 < l0 <= .003 and abs(a-.15) <= 1e-3): return False, 'range'
    nu, p = get_modes(N); odd = p < 0; lam = float(nu.c[0]); amp = usqrt(1+4/nu.lo**2*odd)*KK; wn_ = weight(nu)
    q = B(np.where(odd, 2/nu.c, 0), np.where(odd, 2*nu.r/nu.c**2*1.01+1e-16, 0))
    sh = round(.5*l0*2**40)/2**40; rb = .5-sh; dev = max(sh, 1.01*l0-sh)*KK            # reference cut 1-rb, true cut 1/2+[0,1.01 l]
    P = np.where(odd, -1., 1.); S1 = lambda x: bsin(nu*x)+q*bcos(nu*x)
    vU = wn_*((S1(a)-S1(0.)+P*(S1(rb)-S1(a)))/nu)      # integral over U_r=[0,a]u[1-rb,1-a]
    c0 = math.sqrt(vU.c@vU.c); w = vU.c/c0; nf = nu.c; k = 2*math.pi; sgf = nf/(nf**2-k*k); qf = np.where(odd, 2/nf, 0)
    ph = lambda t, sd: np.where(odd, sd, 1.)*sgf*(np.cos(nf*t)-qf*np.sin(nf*t)); f0 = lambda t: -math.cos(k*t); tau = float(ph(a, 1.)@w/f0(a)); num = 0; den = 0
    for t, sd in ((a, 1.), (rb, -1.), (a, -1.)):
        G = lambda x: ph(x, sd)@w-tau*f0(x); S = abs(G(t+1e-6)-G(t-1e-6))/2e-6; y = ph(t, sd); y = y-w*(y@w); num = num+y*f0(t)/S; den += f0(t)**2/S
    z = num/den
    if mutate: w, tau, z = mutate(w, tau, z)
    W = bsum(B(w)*B(w)); Rf = (W, bsum(B(z)*B(z)), bsum(B(z)*B(w))); wl = math.sqrt(float(W.lo))*(1-4*U); wh = usqrt(float(W.hi))
    ed = np.unique(np.concatenate([np.linspace(0, .5, n), [a, rb, .5-1.01*l0]])); tl, tu = ed[:-1], ed[1:]; tc = .5*(tl+tu); h = np.maximum(tu-tc, tc-tl)*(1+4*U); wt = (tu-tl)*(1+4*U); m = len(tc)
    f = -bcos(K*B(tc, h)); f1 = K*bsin(K*B(tc, h)); acc, acc1 = Acc(m), Acc(m)
    for i in range(0, N, 256):
        j = slice(i, min(i+256, N)); v = B(nu.c[j][:, None], nu.r[j][:, None]); x = v*tc; qq = B(q.c[j][:, None], q.r[j][:, None]); cc, ss = bcos(x), bsin(x); S = B(wn_.c[j][:, None], wn_.r[j][:, None]); vh = (v.hi*amp[j][:, None])
        r1 = -(v*(ss+qq*cc)); acc.add(S*(cc-qq*ss).widen(np.minimum(r1.mag*h+vh*v.hi*h*h/2, 2.1)*KK), w[j], z[j], p[j]); D1 = S*r1.widen(vh*v.hi*h*KK); acc1.add(D1, w[j], z[j], p[j])
        if i == 0: low = D1[:N0]
    # tails n>N : |phi_nu|<=1.01 sqrt(2B), nu>=(n+1)pi, sqrt(2B)<=1.001/nu
    V = (N+1)*math.pi*(1-1e-12); T0 = 1.0121/math.sqrt(math.pi*V)*(1+1e-9)
    vr = 1.01*l0+dev; vt = v_ = vU.widen(vr*wn_.mag*amp*KK); tl_v = (1.0121*6.1/math.sqrt(3*math.pi*(V*V*V))+T0*vr)*(1+1e-9)
    p1, Eb, v1o = proj(v_, w, W, tl_v, odd)
    sL = signs_of(tl, tu, [(0., a)], []); sR = signs_of(tl, tu, [(a, rb)], [(.5-1.01*l0, 1.)])
    sides = []
    for sd, s in ((1., sL), (-1., sR)):
        sides.append(dict(g=acc.g(sd)-tau*f, f=f, rho=acc.rho(sd, f, Rf, T0), go=sd*acc.wo, s=s, wt=wt, g1=acc1.g(sd)-tau*f1, f1=f1))
    G1 = max(float(S['g1'].mag.max()) for S in sides); ia = (tl <= a) & (tu >= a); gm = max(float(S['g'].mag.max()) for S in sides)
    def at(t, sd):    # |g| at a point
        y = where(odd, B(np.full(N, sd)), B(np.ones(N)))*(wn_*(bcos(nu*t)-q*bsin(nu*t))); return float((bsum(y*B(w))+tau*bcos(K*t)).mag)
    ga, gb, gc = at(a, 1.), at(rb, -1.), at(a, -1.); tiny = 4*float(bexp(-.148/B(l0)).hi)
    Lam = (3*G1*l0*l0+l0*(ga+gb+gc+G1*(dev+19*l0*l0))+19*l0*l0*(gb+G1*(dev+19*l0*l0))+tiny*gm)*(1+1e-9)
    Lp = Lam/(float(p1.lo)*wl)*KK; d0 = spectral_dmax(nu, w, W, B(float(p1.lo)*(1-Lp)*(1-1e-14)), 1.0)
    if d0 is None: return False, 'spec'
    if info.get('want'): info['dump'] = dict(sides=sides, w=w, tau=tau, z=z, tl=tl, tu=tu, p1=p1, Eb=Eb, Lam=Lam, rb=rb, a=a, N=N, v=v_)
    info.update(Lp=Lp, E1=Eb/float(p1.lo)); ok, ds, X = core(sides, W, Eb, p1, v1o, [], tau, False, Lam, 1-(1-Lp)*(1-d0)*(1-1e-14), info)
    if not ok: return False, ds
    pl, phh = float(p1.lo), float(p1.hi); Ls = ds*phh*wh*KK; gam = pl*(1-ds)/wh*(1-1e-14); chi = (Eb+X)/gam*KK
    neg = sum(usum(np.maximum(-np.where(S['s'] == 0, -S['g'].mag, (S['s']*S['g']).lo), 0)*wt*KK) for S in sides)     # int [g s]_-
    M = min(qq*Ls+sum(usum(np.maximum(1-qq*np.where(S['s'] == 0, -S['g'].mag, (S['s']*S['g']).lo), 0)*wt*KK) for S in sides) for qq in (4., 8., 16., 32., 64., 128.))
    # theta by the maximum principle
    off = 1.01*l0; x1 = off+4*C*l0+alen; A_ = (tu > .5-x1) & (tl < .5-off); A2 = (tl >= .5-x1+2*C*l0) & (tu <= .5-off-2*C*l0); sup = gm+chi*max(float(S['rho'].max()) for S in sides); th_ = None; eC = float(bexp(B(-C)).hi)*(1+1e-9)
    if not (np.any(A2) and np.all(sides[1]['g'].lo[A2] > 0) and np.all(sides[0]['g'].hi[A2] < 0)): return False, 'gain sign'       # the factor 1-2e^-C below needs this sign
    gainR = float(np.sum((sides[1]['g'].lo*(tu-tl))[A2]))*(1-1e-9)*(1-2*eC-1e-12); gainL = float(np.sum((-sides[0]['g'].hi*(tu-tl))[A2]))*(1-1e-9)*(1-2*eC-1e-12)
    if not (np.all(sides[1]['s'][A_] == 1) and np.all(sides[0]['s'][A_] == -1) and min(gainR, gainL) > (Ls+neg)*(1+1e-9)): return False, 'theta gain'
    for th in np.geomspace(.02, 1, 80):
        h1 = min(float((th*f.lo-sides[1]['g'].hi-sides[1]['rho']*chi)[A_].min()), float((th*f.lo+sides[0]['g'].lo-sides[0]['rho']*chi)[A_].min()))*(1-1e-12)
        fm = float(f.lo[A_].min())       # for theta>=th the ratio is at most max((sup+th)/h1, 1/min f), proof.md Section 6
        if h1 > 0 and fm > 0 and (max((sup+th)/h1, 1/fm)+1)*2*eC < 1-1e-9: th_ = float(th); break
    info.update(X=X, chi=chi, M=M, th=th_, Ls=Ls)
    if th_ is None: return False, 'theta'
    # derivative of xi: low modes by |v_perp|, high modes by the L2 norm of T-eta U_r
    nn = np.arange(N0+1, 100001); vv = (nn+1)*math.pi*(1-1e-12); kq = (vv/(vv*vv-4*math.pi**2*(1+1e-12)))**2; Kb = math.sqrt(usum(.5*(kq*kq)*(vv*vv+4))+.51/(math.pi*vv[-1]))
    e_lo, e_hi = pl*(1-ds)/(wh*c0)*(1-1e-12), (phh+neg/wl)/(wl*c0)*(1+1e-12); eta = max(abs(1-e_lo), abs(e_hi-1))
    L2 = math.sqrt(M)+math.sqrt(dev+.51*l0+tiny)+eta*math.sqrt(.52)
    err = e_hi*(usum(1.05*(np.abs(vU.r)+4*U*np.abs(vU.c)))+1.03*6.2/(math.pi*V)); wh_, zh_ = usqrt(usum(w[N0:]**2)), usqrt(usum(z[N0:]**2)); info.update(L2=L2, Kb=Kb)
    cd = []
    for S, sd in zip(sides, (1., -1.)):
        pr = np.where(odd[:N0], sd, 1.)[:, None]; wp = (acc1.we+sd*acc1.wo)/W; Y = low*pr-B(w[:N0][:, None])*wp-B(z[:N0][:, None])*f1; lo_ = usqrt(np.sum(Y.mag**2, 0)*(1+(N0+4)*U))
        xi1 = (lo_*(Eb+X)+Kb*L2+err+(wp.mag*wh_+f1.mag*zh_)*(Eb+X))/gam*KK; S['rho1'] = xi1/chi*KK; cd.append(codes_of(S, chi, th_))
    if info.get('want'): info['dump'].update(rho1=[S['rho1'] for S in sides], gam=gam, chi=chi, M=M, ds=ds, X=X)
    full = np.concatenate([cd[0], np.where(np.abs(cd[1]) == 2, -cd[1], cd[1])[::-1]]); mc = count_components(full, False); info.update(full=full, comp=mc)
    return (mc is not None and mc <= 2), ('ok' if mc is not None and mc <= 2 else 'structure')

# ------------------------------------------------------------------ enclosure tests against mpmath
def self_test():
    """random and extreme arguments of the elementary balls, frequencies, end terms, against 50 digits"""
    import mpmath as mp, random
    mp.mp.dps = 50; rnd = random.Random(5); bad = 0; cnt = 0; M = mp.mpf
    def chk(ball, val):
        nonlocal bad, cnt; cnt += 1
        if not abs(M(float(ball.c))-val) <= M(float(ball.r)): bad += 1
    for _ in range(4000):
        x = rnd.choice([rnd.uniform(-4, 4), rnd.uniform(-1, 1)*10**rnd.uniform(-9, 6)]); r = rnd.choice([0., abs(x)*1e-12, 10**rnd.uniform(-12, 0)]); y = M(x)+M(r)*M(rnd.choice([-1., 1., rnd.uniform(-1, 1)]))
        chk(bcos(B(x, r)), mp.cos(y)); chk(bsin(B(x, r)), mp.sin(y)); u = -abs(x) if abs(x) > 1 else x
        yu = M(u)+M(r)*M(rnd.choice([-1., 1.])); chk(bexp(B(u, r)), mp.exp(yu))
        a, b = rnd.uniform(-3, 3), rnd.choice([-1, 1])*rnd.uniform(.1, 9); ra, rb = 10**rnd.uniform(-17, -1.2), 10**rnd.uniform(-17, -1.2); s1, s2 = rnd.choice([-1, 1]), rnd.choice([-1, 1]); ya, yb = M(a)+s1*M(ra), M(b)+s2*M(rb)
        chk(B(a, ra)*B(b, rb), ya*yb); chk(B(a, ra)+B(b, rb), ya+yb); chk(B(a, ra)/B(b, rb), ya/yb)
    # the two splittings of constants, and the centres of sin, cos, exp alone, also next to multiples of pi/2 and log 2
    fr = lambda x, bits: float(x*2**bits).is_integer(); cnt += 2; bad += not (fr(PH, 32) and abs(mp.pi/2-M(PH)-M(PT)) <= M(U)*M(PT)); bad += not (fr(LH, 32) and abs(mp.log(2)-M(LH)-M(LT)) <= M(U)*M(LT))
    es = ee = 0.
    for i in range(6000):
        k = rnd.randrange(-667000, 667000) if i % 2 else rnd.randrange(-40, 40); x = float(k*mp.pi/2+rnd.choice([0, mp.pi/4, -mp.pi/4, rnd.uniform(-.8, .8), 10**rnd.uniform(-16, -3)]))
        S, C = sincos(np.float64(x)); es = max(es, float(abs(M(float(S))-mp.sin(M(x)))), float(abs(M(float(C))-mp.cos(M(x)))))
        x = rnd.choice([rnd.uniform(-700, 1), float(rnd.randrange(-1000, 2)*mp.log(2)/2), -10**rnd.uniform(-15, 0)]); y = mp.exp(M(x)); ee = max(ee, float(abs(M(float(expf(np.float64(x))))-y)/y))
    cnt += 12000; bad += es > 12*U; bad += ee > 5*U; print('sin and cos: largest absolute error %.2f, exp: largest relative error %.2f (unit 2^-53, proved bounds 12 and 5)' % (es/U, ee/U))
    nu, p = modes(2000)
    for i in list(range(12))+[rnd.randrange(2000) for _ in range(40)]+[1998, 1999]:
        n = i+1; v = (n+2)*mp.pi if n % 2 == 0 else mp.findroot(lambda x: mp.sin(x/2)-x/2*mp.cos(x/2), M(float(nu.c[i]))); chk(nu[i], v)
    for _ in range(300):
        s = 10**rnd.uniform(-6, 0); t = rnd.choice([rnd.uniform(0, .5), s*rnd.uniform(0, .3)]); Ec, Eo = end_terms(B(t), B(s)); l = 1/mp.sqrt(M(s)); h = 1/(2*l); X = (M(1)/2-M(t))/l
        chk(Ec, (1-mp.cosh(X)/mp.cosh(h))/(M(s)*M(t))); chk(Eo, (1-2*M(t)-mp.sinh(X)/mp.sinh(h))/(M(s)*M(t)))
        l_ = rnd.uniform(.002, 1); ec, es = ec_es(t, l_); h = 1/(2*M(l_)); X = (M(1)/2-M(t))/M(l_); chk(ec, mp.cosh(X)/mp.cosh(h)); chk(es, mp.sinh(X)/mp.sinh(h))
    # block sums and tails against direct sums
    for N, l in ((60, .05), (120, .5), (700, .002)):
        T0, T1, TH = tails(N, l, l*1.01, float(modes(1)[0].c[0])); nn, pp = modes(N+4000); v = nn.c[N:]; sg = v/(v*v-4*math.pi**2)*(1+l*l*nn.c[0]**2)/(1+l*l*v*v); cnt += 1; bad += not math.sqrt(np.sum((sg*2)**2)) <= T0
    return cnt, bad

# ------------------------------------------------------------------ main program
def main():
    import warnings; warnings.simplefilter('ignore'); t0 = time.time(); here = os.path.dirname(os.path.abspath(__file__)); cov = json.load(open(os.path.join(here, 'cover.json'))); res = {}
    def say(n, ok, text): res[n] = ok; print('CLAIM %d: %s  %s' % (n, 'PASS' if ok else 'FAIL', text), flush=True)
    cnt, bad = self_test(); print('enclosure tests against 50-digit values: %d comparisons, %d failures (%.0f s)' % (cnt, bad, time.time()-t0)); base = bad == 0
    l0, a0 = cov['small']; i = {}; ok, why = box_small(l0, a0, info=i)
    M1 = float(i.get('M', 9)); first = ok and i['full'][0] == 1; say(1, base and ok and l0 == .002 and M1 <= .037, 'small lengths: one test covers every l in (0,0.002], at most two intervals, int |T-T_ref| <= 0.037')
    mid = cov['mid']; fails = []; two = 0; det = []; att = []; ds = 0; G = None; gi = None
    for r in mid:
        if r[0] != gi: gi = r[0]; g = cov['groups'][gi]; G = Grid(int(g[2]), grid_edges(g[0], int(g[3])))
        i = {}; ok, why = box_mid(G, r[1], r[2], tuple(r[3:]), i); fails += [] if ok else [r]; ds = max(ds, float(i.get('dstar', 9))); two += ok and at_least_two(i['full']); first = first and ok and i['full'][0] in (1, 2)
        if ok: e = end_state(i['full']); (det if e < 0 else att if e > 0 else []).append(r)
    chain = mid[0][1] == .002 and mid[-1][2] == 1.0 and all(x[2] == y[1] for x, y in zip(mid, mid[1:])) and all(x[1] < x[2] for x in mid)
    say(2, base and chain and not fails and ds < .0154, 'middle lengths: %d boxes without gap cover [0.002,1], failures %d, loss ratio of every maximiser below 0.0154, exactly two intervals in %d boxes' % (len(mid), len(fails), two)); allmid = two == len(mid)
    lar = cov['large']; fails = []; two = 0; ds = 0
    for r in lar:
        i = {}; ok, why = box_large(*r, info=i); fails += [] if ok else [r]; ds = max(ds, float(i.get('dstar', 9))); two += ok and at_least_two(i['full'])
        first = first and ok and i['full'][0] == 1
        if ok and end_state(i['full']) > 0: att.append(r)
    chain = lar[0][0] == 0.0 and lar[-1][1] == 1.0 and all(x[1] == y[0] for x, y in zip(lar, lar[1:])) and all(x[0] < x[1] for x in lar)
    say(3, base and chain and not fails and ds < .0010, 'large lengths: %d boxes without gap cover 0<l^-2<=1, failures %d, loss ratio of every maximiser below 0.0010, exactly two intervals in %d boxes' % (len(lar), len(fails), two))
    say(4, res[1] and res[2] and res[3], 'the three ranges (0,0.002], [0.002,1], [1,infinity) cover every l>0. With the lemmas of proof.md every optimal mask has at most two intervals')
    d_to = 0.
    for r in mid:
        if r in det: d_to = r[2]
        else: break
    a_from = 1.
    for r in mid[::-1]:
        if r in att: a_from = r[1]
        else: break
    att_ok = all(r in att for r in lar) and a_from < 1; print('second interval: away from the clamp for 0.002<=l<=%.6f, touching the clamp for l>=%.6f (computed box ends)' % (d_to, a_from))
    say(5, res[1] and res[2] and res[3] and allmid and two == len(lar) and att_ok and d_to >= .120 and a_from <= .138 and first, 'exactly two intervals for every l>0. One starts at a clamp. The other one ends before the other clamp for 0.002<=l<=0.120 and touches it for l>=0.138')
    # negative controls: wrong inputs must be rejected
    ctr = []
    g = cov['groups'][4]; G = Grid(int(g[2]), grid_edges(g[0], int(g[3]))); r = next(x for x in mid if x[0] == 4 and x[1] <= .1 <= x[2]); sn = lambda x: round(x*2**40)/2**40
    ctr.append(('correct box accepted', box_mid(G, r[1], r[2], tuple(r[3:]))[0]))
    ctr.append(('candidate with a wrong first cut rejected', not box_mid(G, r[1], r[2], (sn(r[3]*1.25), r[4], r[5]))[0]))
    ctr.append(('wrong multiplier rejected', not box_mid(G, r[1], r[2], tuple(r[3:]), mutate=lambda w, t, z: (w, 1.5*t, z))[0]))
    ctr.append(('wrong length for the same cuts rejected', not box_mid(G, 2*r[1], 2*r[2], tuple(r[3:]))[0]))
    x = lar[len(lar)//2]; ctr.append(('large l: exchanged widths with wrong scale rejected', not box_large(x[0], x[1], sn(2*x[2]), x[3])[0])); ctr.append(('large l: too wide box rejected', not box_large(0., 1., x[2], x[3])[0]))
    ctr.append(('small l: wrong multiplier rejected', not box_small(l0, a0, mutate=lambda w, t, z: (w, t+.2, z))[0])); ctr.append(('small l: exchanged modes in the reference rejected', not box_small(l0, a0, mutate=lambda w, t, z: (np.concatenate([w[1::-1], w[2:]]), t, z))[0]))
    P, N_, m = [1], [-1], [0]
    ctr.append(('sign pattern + - + - + counted as three', count_components(P+N_+P+N_+P) == 3)); ctr.append(('unknown cell between two signs gives no verdict', count_components(P+m+N_) is None))
    for name, ok in ctr: print('control: %s: %s' % (name, 'ok' if ok else 'NOT OK'))
    good = base and all(res.values()) and all(ok for _, ok in ctr); print('controls %s, total time %.0f s, overall %s' % ('PASS' if all(ok for _, ok in ctr) else 'FAIL', time.time()-t0, 'PASS' if good else 'FAIL')); return 0 if good else 1
def at_least_two(full):
    """cells with known sign +,-,+ in this order"""
    s = [c for c in full if abs(c) == 1]; return any(x == -1 for x in s) and 1 in s[:s.index(-1)] and 1 in s[len(s)-1-s[::-1].index(-1) if s[-1] == 1 else s.index(-1):]
def end_state(full):
    """-1: G<0 next to t=1, +1: G>0 next to t=1, 0: not decided. G(1)=0"""
    j = len(full)-1; e = full[j]
    while j >= 0 and full[j] == e and abs(e) == 2: j -= 1
    if abs(e) == 2: return 1 if e == -2 else -1
    return int(e)
if __name__ == '__main__': sys.exit(main())
