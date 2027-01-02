#!/usr/bin/env python3
"""Checker for the exact backbone three-point constant R_BB(g), 1/2 < g <= 1.
Run as  python3 -I verify.py  from inside this folder. Needs mpmath and numpy.
PASS lines say what was tested. What rests on the written proof is named in README.md."""
import sys, os, json, time
import numpy as np
from fractions import Fraction as Fr
from mpmath import (mp, mpf, mpc, pi, sin, cos, tan, cot, sinh, cosh, exp, log, sqrt, gamma,
                    loggamma, quad, findroot, acos, nstr)
mp.dps = 25
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time(); RES = {}
def claim(n, ok, text):
    RES[n] = bool(ok); print("CLAIM %d: %s  %s  [%.0f s]" % (n, "PASS" if ok else "FAIL", text, time.time()-T0), flush=True)

# ---------------------------------------------------------------- claim 1: exact map identity
# Third derivative in the vertex weight of the bridge-free partition function, at fixed induced face weights:
#   F''' = - sum_{dx=0} Res (d eta)^3/(dx dW) + [x^-1] k'(y) (dW)^3 - 1     (vertex weight u=1)
# left side: all rooted planar maps with at most NM edges, by brute force. right side: exact power series.
NM = 6; KM = 2*NM
GW = {1: Fr(2,3), 2: Fr(-1,2), 3: Fr(5,7), 4: Fr(3,11), 5: Fr(1,2), 6: Fr(-2,5)}   # arbitrary test weights
LO = [-10**9]                       # lowest power of x or z that is kept
class S:
    """truncated series: {(power of tau, power of z): Fraction}, one factor tau per edge side"""
    def __init__(s, d=None): s.d = {k: v for k, v in (d or {}).items() if v}
    def __add__(a, b):
        d = dict(a.d)
        for k, v in b.d.items(): d[k] = d.get(k, 0)+v
        return S(d)
    def sc(a, c): return S({k: v*c for k, v in a.d.items()})
    def __sub__(a, b): return a+b.sc(-1)
    def __mul__(a, b):
        d = {}
        for (t, p), v in a.d.items():
            for (q, r), w in b.d.items():
                if t+q <= KM and p+r >= LO[0]: d[(t+q, p+r)] = d.get((t+q, p+r), 0)+v*w
        return S(d)
    def filt(a, f): return S({k: v for k, v in a.d.items() if f(k[1])})
def mono(t, p, c=1): return S({(t, p): Fr(c)})
ONE = mono(0, 0)
def powr(a, n):
    r = ONE
    for _ in range(n): r = r*a
    return r
def inv(a):
    a0 = a.d[(0, 0)]; e = ONE-a.sc(1/a0); r = ONE; t = ONE
    for _ in range(KM): t = t*e; r = r+t
    return r.sc(1/a0)
def brute():
    memo = {0: [((), None)]}
    phi = lambda s, d: s[d ^ 1]
    def inb(s, d, x):
        p = d
        while s[p] != d: p = s[p]
        s[p] = x; s[x] = d
    def gen(n):
        if n in memo: return memo[n]
        out = []
        for i in range(n):                       # root edge is a bridge
            for s1, r1 in gen(i):
                for s2, r2 in gen(n-1-i):
                    s = list(s1)+[x+2*i for x in s2]; a = 2*(n-1); b = a+1; s += [a, b]
                    if r1 is not None: inb(s, r1, a)
                    if r2 is not None: inb(s, r2+2*i, b)
                    out.append((tuple(s), a))
        for s0, r0 in gen(n-1):                  # root edge cuts the root face
            face = []
            if r0 is not None:
                d = r0
                while True:
                    face.append(d); d = phi(s0, d)
                    if d == r0: break
            for j in range(len(face)+1):
                s = list(s0); a = 2*(n-1); b = a+1; s += [a, b]
                if r0 is None: s[a] = b; s[b] = a
                elif j == 0: inb(s, face[0], a); inb(s, a, b)
                elif j == len(face): inb(s, face[0], a); inb(s, face[0], b)
                else: inb(s, face[0], a); inb(s, face[j], b)
                out.append((tuple(s), a))
        memo[n] = out; return out
    def cyc(f, n):
        lab = [-1]*n; L = []
        for i in range(n):
            if lab[i] < 0:
                j = i; c = 0
                while lab[j] < 0: lab[j] = len(L); c += 1; j = f(j)
                L.append(c)
        return lab, L
    cnt = []; B3 = [Fr(0)]*(NM+1)
    for n in range(1, NM+1):
        ms = gen(n); assert len(set(ms)) == len(ms); cnt.append(len(ms))
        for s, r in ms:
            v, V = cyc(lambda d: s[d], 2*n); f, F = cyc(lambda d: phi(s, d), 2*n)
            assert len(V)-n+len(F) == 2
            w = Fr(1, 2*n)                        # sum over rooted maps / (2n) = sum over maps / |Aut|
            for k in F: w *= GW.get(k, 0)
            if not w: continue
            p = list(range(len(V)))
            def fd(x):
                while p[x] != x: x = p[x]
                return x
            for e in range(n):                    # an edge is a bridge iff one face lies on both its sides
                if f[2*e] != f[2*e+1]: p[fd(v[2*e])] = fd(v[2*e+1])
            sz = {}
            for x in range(len(V)): sz[fd(x)] = sz.get(fd(x), 0)+1
            B3[n] += w*sum(m*(m-1)*(m-2) for m in sz.values())
    return cnt, B3
def formula():
    LO[0] = -10**9
    zi = mono(0, -1); Z = mono(0, 1); a = S(); R = ONE
    def Vp(x):
        r = x
        for m, c in GW.items(): r = r-powr(x, m-1)*mono(m, 0, c)
        return r
    for _ in range(KM+2):
        x = Z+a+zi*R; v = Vp(x); a = a-v.filt(lambda p: p == 0); R = R-(v.filt(lambda p: p == -1)*Z-ONE)
    x = Z+a+zi*R; v = Vp(x)
    assert not v.filt(lambda p: p == 0).d and not (v.filt(lambda p: p == -1)*Z-ONE).d
    Wz = v.filt(lambda p: p < 0); xp = ONE-mono(0, -2)*R
    Wl = [(powr(x, l)*Wz*xp).filt(lambda p: p == -1)*Z for l in range(2*KM+2)]
    LO[0] = -(2*KM+4)
    toX = lambda cs: sum((c*mono(0, -l-1) for l, c in enumerate(cs)), S())
    WX = toX(Wl); X = mono(0, 1); q = WX*mono(0, -1); geo = ONE; t = ONE
    for _ in range(KM+2): t = t*q; geo = geo+t
    Gp = sum((mono(m, m-1, c) for m, c in GW.items()), S())
    gh = {k: (Gp*powr(geo*mono(0, -1), k)).filt(lambda p: p == -1)*X for k in range(1, KM+1)}   # induced face weights
    y = X-WX; yp = [ONE]
    for k in range(KM): yp.append(yp[-1]*y)
    k0 = sum((gh[k]*yp[k-1] for k in gh), S()); k1 = sum((gh[k]*yp[k-2].sc(k-1) for k in gh if k > 1), S())
    dy = ONE+toX([c.sc(l+1) for l, c in enumerate(Wl)])*mono(0, -1)
    assert not ((k0*dy).filt(lambda p: p >= 0)-Gp).d              # [k(y) y']_+ = G'
    Gd = S()
    for it in range(KM+2):
        xz = S(); xpw = [ONE]; save = LO[0]; LO[0] = -10**9
        for _ in range(max([p for (_, p) in Gd.d], default=0)): xpw.append(xpw[-1]*x)
        for (tt, p), c in Gd.d.items(): xz = xz+xpw[p]*mono(tt, 0, c)
        neg = xz.filt(lambda p: p < 0); ep = mono(0, -1)-S({(t_, p-1): c*p for (t_, p), c in neg.d.items()})
        dl = [(powr(x, l)*ep).filt(lambda p: p == -1)*Z for l in range(KM+2)]; LO[0] = save
        dW = toX(dl); new = (k0*dW).filt(lambda p: p >= 0).sc(-1)
        if new.d == Gd.d: break
        Gd = new
    else: raise RuntimeError("leg iteration did not close")
    LO[0] = -10**9; r = ONE
    for _ in range(KM+2): r = (r+R*inv(r)).sc(Fr(1, 2))
    assert not (r*r-R).d
    ri = inv(r)
    def atr(a, s):
        d = S(); pw = {0: ONE}; lo = min(p for _, p in a.d); hi = max(p for _, p in a.d)
        for p in range(1, hi+1): pw[p] = pw[p-1]*r
        for p in range(-1, lo-1, -1): pw[p] = pw[p+1]*ri
        for (t_, p), c in a.d.items(): d = d+pw[p]*mono(t_, 0, c*(s**(p % 2)))
        return d
    dWz = S({(t_, p-1): c*p for (t_, p), c in Wz.d.items()}); xpp = mono(0, -3)*R.sc(2); T = S()
    for s in (1, -1): T = T-powr(atr(ep, s), 3)*inv(atr(xpp, s)*atr(dWz, s))
    LO[0] = -(2*KM+4)
    U = (k1*powr(dW, 3)).filt(lambda p: p == -1)*X
    get = lambda a: [a.d.get((2*n, 0), Fr(0)) for n in range(NM+1)]
    return get(T+U-ONE), get(T-ONE)
cnt, B3 = brute(); F3, Tonly = formula()
print("  rooted planar maps with 1..%d edges: %s (Tutte: 2, 9, 54, 378, 2916, 24057)" % (NM, cnt))
print("  brute force, edges 3..6:", [str(x) for x in B3[3:]])
print("  formula    , edges 3..6:", [str(x) for x in F3[3:]])
print("  negative control, residue term without the contour term:", [str(x) for x in Tonly[3:]])
claim(1, cnt == [2, 9, 54, 378, 2916, 24057] and B3 == F3 and Tonly != B3,
      "map identity equals brute-force enumeration exactly for all maps with at most 6 edges, control fails")

# ---------------------------------------------------------------- continuum functions
def root(g):
    """the root of sin(2 pi w) = (w/g) sin(2 pi g) in (1/2,1) other than w=g"""
    h = lambda w: (sin(2*pi*w)-w/g*sin(2*pi*g))/(w-g)
    return findroot(h, (mpf('0.5')+mpf(10)**-12, 1-mpf(10)**-12), solver='anderson', tol=1e-20)
def I3(a, b, c, g):
    """finite part of int_0^oo cosh t sinh at sinh bt sinh ct /(sinh gt sinh^2 t) dt, for a+b+c < min(1+5g, 3+g)"""
    s = a+b+c; p, q = s-1-g, s-1-3*g
    def f(t):
        if t == 0: return mpf(-1)
        if t < 1: return cosh(t)*sinh(a*t)*sinh(b*t)*sinh(c*t)/(sinh(g*t)*sinh(t)**2)-(exp(p*t)+exp(q*t))/2
        A, B, C, r, z = exp(-2*a*t), exp(-2*b*t), exp(-2*c*t), exp(-2*t), exp(-2*g*t)
        N1 = -A-B-C+A*B+A*C+B*C-A*B*C
        return exp(p*t)/2*(N1*(1+r)+3*r-r*r+z*z*(1-r)**2)/((1-z)*(1-r)**2)
    return quad(f, [0, 1, 3, 8, 20, 60, 120])-1/(2*p)-1/(2*q)
def V3(a, b, c, g, weight=1):
    """cubic vertex / (abc): residue term + weight * contour term"""
    return sin(pi*a)*sin(pi*b)*sin(pi*c)/(g*sin(pi*g))-weight*sin(2*pi*g)/(pi*g*g)*I3(a, b, c, g)
def V2(w): return cos(2*pi*w)-sin(2*pi*w)/(2*pi*w)

# ---------------------------------------------------------------- claim 2, part A: exact solution of the FK-decorated map (Theorem 2, u=1)
def mapsol(g, T, wrong=0):
    """closed form of Lemma 8a: returns X(t), W(t) (as functions of t), L0, c, s, M"""
    a = 1-g; Sg, Cg = cos(pi*g/2), sin(pi*g/2); N = int(62/(2*T*min(a, g)))+3; rng = range(-N, N+1)
    H1 = lambda v: a*a/2 if v == 0 else (a*sinh(a*v)*sinh(v)-(cosh(a*v)-1)*cosh(v))/sinh(v)**2
    BT = a+2*sum(sinh(2*a*m*T)/sinh(2*m*T) for m in range(1, N)); DT = sum(H1(2*m*T) for m in rng)
    L0 = 2*Sg/sqrt(DT)*(1+wrong); c = L0/(4*Sg**2*Cg); s_ = Cg*L0*BT/Sg
    X = lambda t: L0*sum(1/cosh(t-(2*m+1)*T) for m in rng)
    W = lambda t: X(t)/(4*Sg**2)+s_/(4*Cg**2)-c*sum(cosh(a*(t-(2*m+1)*T))/cosh(t-(2*m+1)*T) for m in rng)
    return X, W, L0, c, s_, mp.re(X(mpf(0)))
def tutte(n, h, K=64, it=500):
    """moments W_k, k < K, by direct iteration of the recursion of the decorated maps (double precision, no use of the closed form)"""
    k = np.arange(1, K+1)[:, None]; m = np.arange(K)[None, :]
    lg = np.array([0.0, 0.0]+list(np.cumsum(np.log(np.arange(1, 2*K+2)))))      # lg[j] = log Gamma(j)
    B = np.exp(lg[k+m]-lg[m+1]-lg[k]+(k+m)*np.log(h)); w = np.zeros(K); w[0] = 1
    for _ in range(it):
        G = n*B@w; v = np.zeros(K); v[0] = 1; v[1] = G[:K-1]@w[:K-1]
        for j in range(K-2): v[j+2] = w[:j+1]@w[j::-1]+G[:K-1-j]@w[j+1:K]
        w = v
    return w
okA = True; print("  exact map solution:  g, T, h/h_c, loop equation residual, x, W(x) closed form, W(x) recursion")
for g, T in ((mpf(2)/3, mpf('1.9')), (mpf('0.56'), mpf('1.7')), (mpf('0.85'), mpf('2.0'))):
    X, W, L0, c, s_, M_ = mapsol(g, T); n = -2*cos(pi*g); hc = 1/(2*sqrt(4+2*n)); h = 1/(2*s_); r = T*mpf('0.37')
    res = abs(W(r+1j*pi)+W(r-1j*pi)+n*W(r)-X(r+1j*pi)-s_); w = tutte(float(n), float(h)); x = s_+mp.re(X(T+0j))+4; vals = []
    for wr in (0, mpf('0.001')):
        X, W, *_r = mapsol(g, T, wr); sh = _r[2]; th = findroot(lambda th: 1/mp.re(X(T+1j*th))-1/(x-sh), (mp.acos(_r[0]/(x-sh)), mp.acos(_r[0]/(x-sh))+mpf('1e-3'))); vals.append(mp.re(W(T+1j*th)))
    rec = sum(mpf(float(w[k]))/x**(k+1) for k in range(len(w)))
    print("  ", nstr(g, 4), nstr(T, 3), nstr(h/hc, 6), nstr(res, 2), nstr(x, 6), nstr(vals[0], 12), nstr(rec, 12)); okA &= res < mpf(10)**-18 and h < hc and abs(vals[0]-rec) < mpf(10)**-11
    okA &= abs(vals[1]-rec) > mpf(10)**-6       # control: L_0 wrong by 0.1 percent
for g in (mpf('0.55'), mpf(2)/3, mpf('0.8')):    # constant in (3.3), and the scaling form (3.1)
    X, W, L0, c, s_, M_ = mapsol(g, mpf(24)); a = 1-g; Sg, Cg = cos(pi*g/2), sin(pi*g/2); n = -2*cos(pi*g); c1 = a/(8*Sg*Cg**2)
    q1 = (s_-sqrt(4+2*n))/M_**(2*g)/(c/(c1*(4*L0)**(2*g))); t = mpf('0.8'); Kc = 2*c/(4*L0)**g
    q2 = (X(t)/(2-n)+s_/(2+n)-W(t))/(Kc*M_**g*cosh(g*t)); print("   near critical, g =", nstr(g, 4), " ratios to the stated constants:", nstr(q1, 8), nstr(q2, 8)); okA &= abs(q1-1) < mpf('1e-3') and abs(q2-1) < mpf('1e-3')
for g in (mpf('0.51'), mpf('0.6'), mpf('0.75'), mpf('0.95')):   # Lemma 8c: signs of the two edge sums on a grid
    a = 1-g; f1 = lambda v: (a*cosh(a*v)*cosh(v)-sinh(a*v)*sinh(v))/cosh(v)**2
    for T in (mpf('0.4'), mpf(1), mpf(2), mpf(5), mpf(12)):
        R_ = range(-int(62/(2*T*g))-3, int(62/(2*T*g))+4); okA &= sum(f1((2*m+1)*T) for m in R_) < 0 and sum(f1(2*m*T) for m in R_) > 0
okA &= abs(2/(4*(4+2*mpf(1)))-mpf(1)/12) < mpf(10)**-20   # Q=1: 2 h_c^2 = 1/12

# ---------------------------------------------------------------- claim 2, part B: linear response = backbone equation
ok = True
for g in (mpf('0.52'), mpf('0.6'), mpf(2)/3, mpf('0.75'), mpf('0.9'), mpf('0.99')):
    w = root(g); cp = sin(2*pi*g)/g; a = -cp*w*cot(pi*w)
    for s in (1, -1):
        for u in (mpf('0.3'), mpf('1.7'), mpf(4)):
            t = u+s*1j*pi; kap = cp/sin(pi/g)*cosh(t-s*1j*pi/g)
            # Lambda = a cosh(wt) + cp cot(pi/g) cosh(t) eta'/sinh t is even and analytic in |Im t|<pi
            lhs = kap*w*sinh(w*t)/sinh(t)-(cosh(w*(u+1j*pi))+cosh(w*(u-1j*pi)))
            rhs = a*cosh(w*t)+cp*cot(pi/g)*cosh(t)*w*sinh(w*t)/sinh(t)
            ok &= abs(lhs-rhs) < mpf(10)**-15*(1+abs(lhs))
    F = lambda w: sin(2*pi*w)-w/g*sin(2*pi*g)
    xs = [mpf(1)/2+mpf(i)/2000 for i in range(1001)]; nz = sum(1 for p, q in zip(xs, xs[1:]) if F(p+mpf(10)**-7)*F(q+mpf(10)**-7) < 0)
    ok &= nz == 2
    kc = 4/g; x = g/2*((w/g)**2-(1-1/g)**2); rt = sqrt(kc*x/2+(1-kc/4)**2)
    ok &= abs(sin(8*pi/kc)*rt-sin(8*pi/kc*rt)) < mpf(10)**-15      # printed equation of arXiv:2410.06419, Sec. 4
bad = root(mpf(2)/3)+mpf('0.01'); g = mpf(2)/3; ctl = abs(sin(2*pi*bad)-bad/g*sin(2*pi*g)) > mpf('0.01')
x1 = g/2*((root(g)/g)**2-(1-1/g)**2); print("  backbone dimension at Q=1:", nstr(x1, 12))
claim(2, okA and ok and ctl and abs(x1-mpf('0.3566668')) < mpf('1e-6'),
      "the closed form of the decorated map matches its recursion and the scaling form, the leg solves the response equation on both lips of the cut and its exponent solves the published backbone equation")

# ---------------------------------------------------------------- claim 3: vertex, two-point form, translation identities
ok = True; mx = 0
def contour(g, w, th=mpf('1.3')):
    ct = sin(2*pi*g)/(g*sin(pi/g)); cut = [0, 2, 5, 10, 30, 80, 250]
    k = lambda t, s: ct*cosh(t-s*1j*pi/g); kp = lambda t, s: ct*sinh(t-s*1j*pi/g); dW = lambda t: w*sinh(w*t)/sinh(t)
    f3 = lambda t, s: kp(t, s)/(g*sinh(g*t))*dW(t)**3*sinh(t)
    f2 = lambda t, s: -(k(t, s)-cosh(t)/sinh(t)*kp(t, s))*dW(t)**2*sinh(t)
    I = lambda f: ((quad(lambda u: f(u+1j*th, 1), cut)-quad(lambda u: f(u-1j*th, -1), cut))/(2j*pi)).real
    return I(f3), I(f2)
mp.dps = 20
for g, w in ((mpf('0.9'), root(mpf('0.9'))), (mpf('0.92'), root(mpf('0.92'))), (mpf('0.7'), mpf('0.4'))):
    u3, u2 = contour(g, w)
    c3 = -w**3*sin(2*pi*g)/(pi*g*g)*I3(w, w, w, g); c2 = -w*w*sin(2*pi*g)*(1-pi*w*cot(pi*w))/(2*pi*g)
    ok &= abs(u3-c3) < mpf(10)**-8 and abs(u2-c2) < mpf(10)**-12
    if g >= mpf('0.9'): ok &= abs((-w*w*sin(pi*w)**2+u2)-w*w*V2(w)) < mpf(10)**-12
mp.dps = 25
for g in (mpf('0.6'), mpf(2)/3, mpf('0.7'), mpf('0.75'), mpf('0.8'), mpf('0.9')):
    w = root(g)
    for leg in ((g, w, w), (g, g, w), (g, g, g)): v = abs(V3(*leg, g)); mx = max(mx, v); ok &= v < mpf(10)**-10
ctl = [abs(V3(mpf(2)/3, root(mpf(2)/3), root(mpf(2)/3), mpf(2)/3, weight=c)) for c in (0, mpf('0.5'), mpf('1.01'))]
print("  largest translation-identity residual", nstr(mx, 3), " controls with contour weight 0, 0.5, 1.01:", [nstr(c, 3) for c in ctl])
def mixed(g, a, b):        # Lemma 12(e): two-point form of two different legs a, b, without the prefactor -A_a A_b a b/M, integral done directly
    return sin(pi*a)*sin(pi*b)+sin(2*pi*g)/(pi*g)*quad(lambda t: sinh(a*t)*sinh(b*t)/sinh(t)**2 if t > 0 else a*b, [0, 1, 5, 20, 80, 400])
mxm = mpf(0); gl = (mpf('0.52'), mpf('0.6'), mpf(2)/3, mpf('0.75'), mpf('0.9'))
for g in gl: mxm = max(mxm, abs(mixed(g, g, root(g))))
ctm = abs(mixed(mpf(2)/3, mpf(2)/3, root(mpf(2)/3)+mpf('0.01'))); ok &= mxm < mpf(10)**-15 and ctm > mpf('1e-3')
print("  largest mixed two-point term (translation leg with omega leg)", nstr(mxm, 3), "  control, omega shifted by 0.01:", nstr(ctm, 3))
claim(3, ok and min(ctl) > mpf('1e-4'), "contour integrals match the closed forms, every vertex with a translation leg and the mixed two-point term vanish")

# ---------------------------------------------------------------- imaginary DOZZ constant, two evaluators
def lUps(b, x):
    """log |Upsilon_b(x)|, integral representation, shifts by b"""
    Q = b+1/b; x = mpf(x); s = mpf(0)
    sh = lambda x: log(abs(gamma(b*x)/gamma(1-b*x)*b**(1-2*b*x)))
    while x <= mpf('0.05')*Q: s -= sh(x); x += b
    while x >= mpf('0.95')*Q: x -= b; s += sh(x)
    f = lambda t: ((Q/2-x)**2*exp(-t)-sinh(t/2*(Q/2-x))**2/(sinh(b*t/2)*sinh(t/(2*b))))/t
    return s+quad(f, [0, 1, 3, 8, 20, 60, 150])
def Cim(g, w, lU=lUps):
    """|C(g,alpha)| of the imaginary DOZZ formula with alpha = (sqrt g - 1/sqrt g)/2 + w/(2 sqrt g)"""
    b = sqrt(g)
    return exp(3*lU(b, (g+1-w)/(2*b))+lU(b, (g+1-3*w)/(2*b))-mpf(3)/2*(lU(b, (1-w)/b)+lU(b, (g-w)/b)+lU(b, b))+lU(b, 2*b-1/b)/2)
from math import lgamma
_x, _wt = np.polynomial.legendre.leggauss(60)
def lUps2(b, x):
    """second evaluator: double precision, shifts by 1/b, Gauss-Legendre panels"""
    b = float(b); x = float(x); Q = b+1/b; s = 0.0; c = 1/b
    def lg(z): return lgamma(z)                       # log|Gamma|
    sh = lambda x: lg(c*x)-lg(1-c*x)+(2*c*x-1)*np.log(b)
    while x <= 0.12*Q: s -= sh(x); x += c
    while x >= 0.88*Q: x -= c; s += sh(x)
    tot = 0.0; ed = [0, .5, 1, 2, 4, 8, 16, 32, 64, 128, 400]
    for lo, hi in zip(ed, ed[1:]):
        t = (hi-lo)/2*_x+(hi+lo)/2; m = abs(Q/2-x)
        hyp = np.exp(m*t-Q*t/2)*(1-np.exp(-m*t))**2/((1-np.exp(-b*t))*(1-np.exp(-t/b)))
        tot += (hi-lo)/2*np.sum(_wt*(m*m*np.exp(-t)-hyp)/t)
    return s+tot
def CimB(g, w): return Cim(g, w, lUps2)

# ---------------------------------------------------------------- claim 4: FK calibration and the gravity identity
ok = True; FKref = {1: '1.02201', 2: '1.05245', 3: '1.09236'}
def Rgrav(g, w, v3, v2):
    """C_im |F_BBB| |F_MMM|^(1/2) / |F_BBM|^(3/2) with leg amplitude 1, C=M=1"""
    return Cim(g, w)*abs(w**3*v3)*sqrt(2*g*g*sin(pi*g)**2)/abs(w*w*v2)**mpf('1.5')
for Q in (1, 2, 3):
    g = acos(-sqrt(mpf(Q))/2)/pi; h = mpf(1)/2
    fk = Rgrav(g, h, sin(pi*h)**3/(g*sin(pi*g)), -sin(pi*h)**2)       # no contour term for the whole cluster
    # that fk equals sqrt(2) C_im is an algebraic identity of this code and no test. the test is the comparison with the published digits
    ok &= abs(fk-mpf(FKref[Q])) < mpf('1.5e-5')
    print("  Q=%d: FK constant from the gravity calculation %s (published %s...)" % (Q, nstr(fk, 9), FKref[Q]))
def lDOZZ(gam, al):
    """log |DOZZ| without the cosmological prefactor, which cancels in the identity"""
    b = gam/2; Q = b+1/b; s = sum(al)/2
    return sum(lUps(b, a) for a in al)-lUps(b, s-Q)-sum(lUps(b, s-a) for a in al)
for g in (mpf('0.7'), mpf('0.9')):
    gam = 2*sqrt(g); Q = gam/2+2/gam; w = root(g); aB = Q-w/sqrt(g)
    lhs = lDOZZ(gam, [aB]*3)+lDOZZ(gam, [gam, gam, gam])/2-mpf(3)/2*lDOZZ(gam, [aB, aB, gam])+log(Cim(g, w))
    ok &= abs(lhs) < mpf(10)**-12
    bad = lDOZZ(gam, [aB+mpf('0.05')]*3)+lDOZZ(gam, [gam, gam, gam])/2-mpf(3)/2*lDOZZ(gam, [aB, aB, gam])+log(Cim(g, w))
    ok &= abs(bad) > mpf('1e-3')
claim(4, ok, "the calculation for whole clusters matches the published FK digits at Q=1, 2, 3, and DOZZ times imaginary DOZZ factorizes at the backbone leg")

# ---------------------------------------------------------------- claim 5: the formula
def RBB(g, w=None, C=Cim):
    w = root(g) if w is None else w
    return sqrt(mpf(2))*C(g, w)*abs(sin(pi*w)**3-2*sin(pi*g)**2*cos(pi*g)/(pi*g)*I3(w, w, w, g))/abs(V2(w))**mpf('1.5')
PRINT = {'1': '1.277148', '1.5': '1.240902', '2': '1.219379', '2.5': '1.205180', '3': '1.195452', '3.5': '1.189093'}
PUB = {'1': ('1.2771', '0.0004'), '1.5': ('1.2401', '0.0001'), '2': ('1.2188', '0.0006'), '2.5': ('1.2063', '0.0002'),
       '3': ('1.199', '0.002'), '3.5': ('1.194', '0.002')}
ok = True
print("   Q      g         omega_B      R_BB        2nd evaluator   published Monte Carlo")
for Q in PRINT:
    g = acos(-sqrt(mpf(Q))/2)/pi; w = root(g); r = RBB(g, w); r2 = RBB(g, w, CimB)
    ok &= abs(r-mpf(PRINT[Q])) <= mpf('5.1e-7') and abs(r-r2) < mpf('1e-8')
    print("  %4s  %s  %s  %s  %s  %s(%s)" % (Q, nstr(g, 7), nstr(w, 9), nstr(r, 10), nstr(r2, 10), *PUB[Q]))
g = mpf(1)-mpf(10)**-6; r4 = RBB(g); print("  g=1-1e-6:", nstr(r4, 9), " 2^(1/4) =", nstr(mpf(2)**mpf('0.25'), 9)); ok &= abs(r4-mpf(2)**mpf('0.25')) < mpf('1e-5')
gs = findroot(lambda g: tan(2*pi*g)-2*pi*g, mpf('0.715')); side = [RBB(gs+d) for d in (mpf('-1e-4'), mpf('1e-4'))]
g3 = findroot(lambda g: 3*root(g)-1-g, mpf('0.83')); side3 = [RBB(g3+d) for d in (mpf('-1e-5'), mpf('1e-5'))]
print("  removable points: g =", nstr(gs, 9), [nstr(x, 9) for x in side], "  g =", nstr(g3, 9), [nstr(x, 9) for x in side3])
ok &= abs(side[0]-side[1]) < mpf('1e-3') and abs(side3[0]-side3[1]) < mpf('1e-3')
g = mpf(2)/3; w = root(g)
ctl = abs(sqrt(mpf(2))*Cim(g, w)*sin(pi*w)**3/abs(V2(w))**mpf('1.5')); print("  control, contour term dropped at Q=1:", nstr(ctl, 6)); ok &= abs(ctl-mpf('1.2771')) > mpf('0.1')
print("  small Q, consistency only:", ", ".join("Q=%s R*Q^(1/4)=%s" % (nstr(4*cos(pi*g)**2, 3), nstr(RBB(g)*(4*cos(pi*g)**2)**mpf('0.25'), 5)) for g in (mpf('0.51'), mpf('0.501'), mpf('0.5001'))))
claim(5, ok, "printed values reproduced by two evaluators, limit 2^(1/4) at g=1 (automatic, no test of the bridge term), finite at both removable points")
# ---------------------------------------------------------------- claim 6: amplitudes on the decorated map itself, no scaling assumption
def response(g, T, N=None):
    a = 1-g; S, C = np.cos(np.pi*g/2), np.sin(np.pi*g/2); n = -2*np.cos(np.pi*g)
    R = int(42/(2*T*min(a, g)))+2; ms = np.arange(-R, R+1); mp_ = np.arange(1, R+1)
    BT = a+2*np.sum(np.sinh(2*a*mp_*T)/np.sinh(2*mp_*T)); v = 2*mp_*T
    DT = a*a/2+2*np.sum((a*np.sinh(a*v)*np.sinh(v)-(np.cosh(a*v)-1)*np.cosh(v))/np.sinh(v)**2)
    L0 = 2*S/np.sqrt(DT); c = L0/(4*S*S*C); s = C*L0*BT/S; h = 1/(2*s)
    tm = lambda t: t[:, None]-(2*ms+1)*T
    X = lambda t: L0*np.sum(1/np.cosh(tm(t)), 1)
    dX = lambda t: -L0*np.sum(np.sinh(tm(t))/np.cosh(tm(t))**2, 1)
    W = lambda t: X(t)/(4*S*S)+s/(4*C*C)-c*np.sum(np.cosh(a*tm(t))/np.cosh(tm(t)), 1)
    M = X(np.array([0j]))[0].real; L = X(np.array([T+0j]))[0].real
    aX = -(M+L)/2; rho = (L-M)/4
    zm = (-aX/rho+np.sqrt((aX/rho)**2-4))/2            # image of X=0, the mirror cut starts a little further out
    xm = (M-aX)/rho; zm = (xm+np.sqrt(xm**2-4))/2      # image of X=M, start of the mirror cut
    r1, r2 = zm**(1/3), zm**(2/3)
    if N is None: N = int(2*34/np.log(zm)*3)//2*2; N = max(N, 128)
    def tof(z):
        """t with X(t) = aX + rho(z+1/z), upper half plane, by continuation from the real case"""
        x = aX+rho*(z+1/z); t = np.empty(len(z), complex)
        # start on the positive real axis: X in (-M, M) is t = i phi, 0 < phi < pi
        lo, hi = 0.0, np.pi
        for _ in range(60):
            mid = (lo+hi)/2
            if X(np.array([1j*mid]))[0].real > x[0].real: lo = mid
            else: hi = mid
        cur = 1j*lo; t[0] = cur
        for i in range(1, len(z)):
            steps = 4; x0 = x[i-1]
            for q in range(1, steps+1):
                xx = x0+(x[i]-x0)*q/steps
                for _ in range(4):
                    ar = np.array([cur]); cur = cur-(X(ar)[0]-xx)/dX(ar)[0]
            t[i] = cur
        return t
    out = []
    for r in (r1, r2):
        th = 2*np.pi*np.arange(N//2+1)/N; z = r*np.exp(1j*th); z[-1] = -r+0j
        t = tof(z[:-1]); x = aX+rho*(z+1/z)
        # last point: X < -L on the real axis, t = T + i phi with pi/2 < phi < pi
        lo, hi = np.pi/2+1e-9, np.pi
        for _ in range(60):
            mid = (lo+hi)/2
            if X(np.array([T+1j*mid]))[0].real < x[-1].real: lo = mid
            else: hi = mid
        t = np.append(t, T+1j*lo); err = np.max(np.abs(X(t)-x))
        Wx = W(t); Wm = W(t-1j*np.pi*np.sign(t.imag+1e-300))   # W(X) and W(-X)
        full = lambda f: np.concatenate([f, np.conj(f[1:-1][::-1])])
        z = full(z); out.append((z, full(x)+s, full(Wx), n*full(Wm), err))
    (z1, x1, W1, G1, e1), (z2, x2, W2, G2, e2) = out
    y1, y2 = x1-W1, x2-W2; thx1, thx2 = rho*(z1-1/z1), rho*(z2-1/z2)
    w2 = G2*thx2/N                                   # (1/2 pi i) G' dx on the outer circle
    Ker = 1/(y2[None, :]-y1[:, None]); k = Ker@w2; kp = (Ker**2)@w2; del Ker
    coef = lambda f, j: np.mean(f*z1**(-j))
    # consistency of the input: V' = x - G' has constant term 0 and [z^-1] = 1/rho
    Vp = x1-G1; chk = max(abs(coef(Vp, 0)), abs(coef(Vp, -1)*rho-1), e1, e2)
    K = N//2-1; q = k/thx1; ph = np.fft.fft(q)/N; kk = np.arange(N); lr = np.log(r1)
    # Laurent coefficients q_j, -N/2 <= j < N/2, scaled by r^j
    jj = np.where(kk < N//2, kk, kk-N); qs = np.zeros(N, complex); qs[:] = ph
    get = lambda j: np.where(np.abs(j) < N//2, qs[j % N], 0)   # q_j r^j
    J = np.arange(1, K+1); n_ = J[None, :]; j_ = J[:, None]
    # equation j: q_j + sum_n n e_n q_{j+n} + e_j = 0,  unknown E_n = e_n r^n, multiply by r^j
    A = np.eye(K)+(n_*get(j_+n_)*np.exp(-2*n_*lr)).real; E = np.linalg.solve(A, -get(J).real); e = E*np.exp(-J*lr)
    Ad = 1+(z1[:, None]**(-J[None, :]))@(J*e) if N < 3000 else 1+np.array([np.sum(J*E*np.exp(-J*(lr+np.log(zz)))) for zz in z1])
    Wd = Ad/thx1; F2 = np.log(rho**2)-coef(k*Wd, 0).real
    Vc = (np.fft.fft(Vp)/N)[1:K+1].real*np.exp(-J*lr)           # coefficient of z^j equals that of z^-j
    F3 = -1+np.mean(kp*Wd**3*thx1).real
    for sg in (1, -1):
        Aq = 1+np.sum(J*e*float(sg)**J); thW = -np.sum(J*Vc*float(sg)**J)
        # T = - Res A^3/(theta x theta W) dz/z at z = sg, theta x = rho (z-1/z), residue of 1/theta x dz/z is sg/(2 rho)
        F3 -= Aq**3/thW*sg/(2*rho)
    return M, h, F2, F3, N, chk, n
print("  decorated map at finite coupling, singular amplitudes b2 (pairs) and b3 (triples) by a fit, ratio b3/|b2|^(3/2) over the closed form")
okM = True
# small coupling: one 2-cycle and one triangle with faces of weight n each (hand count: n^2 h^4/2 and n^2 h^6, next order is relative 25 h^2. smaller h is lost in roundoff)
M_, h_, f2, f3, N_, ck, n_ = response(0.75, 1.2); z_ = h_*h_; okM &= abs(f2/(n_**2*z_**2/2)-1) < 0.02 and abs(f3/(n_**2*z_**3)-1) < 0.02
for g, unit, lab in ((0.6, 0.2, "0.382"), (2/3, 1/3, "1"), (0.75, 0.25, "2")):
    D = np.array([response(g, 2.4+0.2*i)[:4] for i in range(29)]); gm = {"0.382": mpf(3)/5, "1": mpf(2)/3, "2": mpf(3)/4}[lab]; w = root(gm); K_ = mapsol(gm, mpf(30)); Kc = 2*K_[3]/(4*K_[2])**gm
    br = -(sin(2*pi*gm)/(pi*gm**2))*I3(w, w, w, gm)+sin(pi*w)**3/(gm*sin(pi*gm)); nrm = w**3/Kc/abs(w*V2(w)/2)**mpf('1.5'); pred = float(br*nrm); noJ = float(sin(pi*w)**3/(gm*sin(pi*gm))*nrm)
    dl = 1-(2*D[:, 1])**2*(4-4*np.cos(np.pi*g)); i = D[:, 0] < 0.2; amp = []
    for y, lead in ((D[:, 2], float(2*w)), (D[:, 3], float(3*w-1-gm))):
        B_ = np.array([dl[i]**j for j in range(5)]+[D[i, 0]**(lead+unit*j) for j in range(9)]).T; sc = np.abs(B_).max(0)
        cf = np.linalg.lstsq(B_/sc/np.abs(y[i])[:, None], np.sign(y[i]), rcond=1e-15)[0]; amp.append(cf[5]/sc[5])
    q = amp[1]/abs(amp[0])**1.5; sgn = 1 if w < gm else -1       # the leg amplitude changes sign where omega = g
    print("   Q=%s  b2 = %.5f  b3 = %.5f  ratio/closed form = %.4f (expected sign %+d)   control without contour term %.4f" % (lab, amp[0], amp[1], q/pred, sgn, q/noJ))
    if lab == "0.382": print("         (reported only, not part of the claim: this point misses the 2 percent limit with the same fit)")
    else: okM &= abs(sgn*q/pred-1) < 0.02 and abs(abs(q/noJ)-1) > 0.2
    if w > gm:      # the mixed term M^(g+omega) would be the leading one here. it is left free in a second fit of the pairs
        B_ = np.array([dl[i]**j for j in range(5)]+[D[i, 0]**(float(2*w)+unit*j) for j in range(8)]+[D[i, 0]**float(gm+w)]).T; sc = np.abs(B_).max(0)
        cf = np.linalg.lstsq(B_/sc/np.abs(D[i, 2])[:, None], np.sign(D[i, 2]), rcond=1e-15)[0]/sc
        print("         free mixed amplitude over b2: %.4f" % (cf[-1]/cf[5])); okM &= abs(cf[-1]/cf[5]) < 0.05
claim(6, okM, "numerical evidence only: amplitude ratio of pairs and triples on the exact map within 2 percent of the closed form at Q=1, 2 for the fit used, free mixed amplitude below 5 percent at Q=0.382, 1")

# ---------------------------------------------------------------- REPORT, not a claim: the same fit on stored quadruple precision data. It does not enter the exit code.
print("REPORT: stored quadruple precision data (src/response_quad.cpp), fits with 100 digits, all points with M < 0.6, exponents as predicted under H1")
from mpmath import matrix, qr_solve
mp.dps = 100
for g_, u_, fn in ((mpf(2)/3, 3, "Q1"), (mpf(3)/4, 4, "Q2"), (mpf(3)/5, 5, "g0.6")):
    rows = sorted([mpf(x) for x in l.split()] for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs", "response_quad_%s.txt" % fn)) if l[0] != "#")
    dev = 0
    for r_ in rows[::12]:      # stored rows against a fresh double precision solution
        q_ = response(float(g_), float(r_[1])); dev = max(dev, *(abs(float(r_[2+k_])/q_[k_]-1) for k_ in range(4)))
    E_ = [r_ for r_ in rows if r_[2] < mpf("0.6")]; w = mp.findroot(lambda z: sin(2*pi*z)/z-sin(2*pi*g_)/g_, root(g_)); res_ = []
    K_ = mapsol(g_, mpf(30)); Kc = 2*K_[3]/(4*K_[2])**g_
    mp.dps = 30; pr_ = (-(sin(2*pi*g_)/(pi*g_**2))*I3(w, w, w, g_)+sin(pi*w)**3/(g_*sin(pi*g_)))*w**3/Kc/abs(w*V2(w)/2)**mpf("1.5"); mp.dps = 100
    for na, ns in ((5, 16), (6, 20), (7, 24), (8, 28)):
        am = []
        for col, lead in ((4, 2*w), (5, 3*w-1-g_)):
            B_ = matrix(len(E_), na+ns)
            for i_, r_ in enumerate(E_):
                d_ = 1-(2*r_[3])**2*(4-4*cos(pi*g_)); base = r_[2]**lead/r_[col]; st = r_[2]**(mpf(1)/u_)
                for j_ in range(na): B_[i_, j_] = d_**j_/r_[col]
                for j_ in range(ns): B_[i_, na+j_] = base*st**j_
            x_, _r = qr_solve(B_, matrix([1]*len(E_))); am.append(x_[na])
        res_.append("%.4f" % float(am[1]/abs(am[0])**mpf("1.5")/pr_))
    print("   %-5s ratio/closed form with 21, 26, 31, 36 terms: %s   stored rows against double precision, largest relative difference %.1e" % (fn, ", ".join(res_), dev))
print("   These numbers rest on the assumed exponents. With the legs of the next, complex roots added the amplitudes are not determined by the data (runs/response_quad_fits_*.txt, family B).")
# ---------------------------------------------------------------- REPORT, not a claim: own simulation. It does not enter the exit code.
def mcfit(sets, z, rmin, frac, peps, om=None):
    """generalized least squares fit R + a r^-om + b (r/L)^peps, covariance from the jackknife of the groups"""
    blk = []
    for S_ in sets:
        a = np.array(S_["groups"]); w = np.array(S_["weights"], float); r = np.array(S_["r"], float)
        f = lambda m: m[:, 4*z]/np.sqrt(m[:, 1+4*z]*m[:, 2+4*z]*m[:, 3+4*z])
        tot = np.tensordot(w, a, 1); nb = len(w); J = np.array([f((tot-w[i]*a[i])/(w.sum()-w[i])) for i in range(nb)])
        C = (nb-1)*np.cov(J.T, bias=True); i = (r >= rmin) & (r <= S_["L"]/frac)
        blk.append((r[i], r[i]/S_["L"], f(tot/w.sum())[i], np.linalg.inv(np.linalg.cholesky(C[np.ix_(i, i)]))))
    def lin(om):
        M = np.concatenate([A@np.stack([np.ones_like(r), r**-om, x**peps], 1) for r, x, m, A in blk]); v = np.concatenate([A@m for r, x, m, A in blk])
        c, *_ = np.linalg.lstsq(M, v, rcond=None); return c, float(np.sum((M@c-v)**2)), M
    if om is None:
        gr = np.linspace(0.2, 2.5, 2301); om = gr[np.argmin([lin(o)[1] for o in gr])]; free = 1
    else: free = 0
    c, chi, M = lin(om)
    if free: M = np.concatenate([M, ((lin(om+1e-4)[2]-lin(om-1e-4)[2])/2e-4@c)[:, None]], 1)
    cov = np.linalg.inv(M.T@M)
    return c[0], np.sqrt(cov[0, 0]), om, chi, len(M)-M.shape[1]
MCF = json.load(open(os.path.join(HERE, "runs", "mc_groups.json")))
print("   own simulation, square lattice torus, fit R + a r^-om + b (r/L)^(3/(2g)-1), r from 6 to L/32")
MCRES = {}
for Q in ("1", "1.5", "2.5"):
    g = acos(-sqrt(mpf(Q))/2)/pi; pe = float(3/(2*g)-1); sets = [s for s in MCF if s["Q"] == Q]
    y1 = float((1-g)*(g+3)/(2*g))
    for z, nm in ((0, "FK"), (1, "BB")):
        th = float(RBB(g)) if z else float(sqrt(mpf(2))*Cim(g, mpf(1)/2))
        for om in ((None,) if z == 0 else (None, y1)):
            R_, e, o, chi, nd = mcfit(sets, z, 6, 32, pe, om); MCRES[Q, nm, om is None] = (R_, e, th, max(1.0, float(np.sqrt(chi/nd))))
            print("   Q=%-3s %s  R = %.5f +- %.5f  formula %.5f  om = %.2f (%s)  chi2/dof = %.1f/%d" % (Q, nm, R_, e, th, o, "free" if om is None else "fixed", chi, nd))
worst = ("", "", 0.0)      # rule fixed before the final data: every fit with a free exponent within 3 standard errors (times sqrt(chi2/dof) if above 1)
for (Q, nm, fr), (R_, e, th, rc) in MCRES.items():
    if fr and abs(R_-th)/(e*rc) > worst[2]: worst = (Q, nm, abs(R_-th)/(e*rc))
print("REPORT: simulation rule fixed in advance (3 standard errors) is %s. Largest deviation %.2f standard errors, Q=%s %s" % ("met" if worst[2] < 3 else "NOT MET", worst[2], worst[0], worst[1]))
print("all claims pass" if all(RES.values()) else "FAILURE", "in %.0f s" % (time.time()-T0))
sys.exit(0 if all(RES.values()) else 1)
