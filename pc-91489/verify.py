#!/usr/bin/env python3
"""Checker for: I(d) is C^1 on sqrt(1-sqrt3/2) < d < 1/sqrt2.  Run: python3 -I verify.py
Notation and lemma numbers are those of proof.md.  Angles R, t are in degrees at the interface.
Interval arithmetic: every + - * / is widened by one unit in the last place on each side.
sin, cos, arcsin, arccos values are widened by PAD = 1e-13 (tested against mpmath in part 0)."""
import sys, time
import numpy as np
import mpmath as mp
np.seterr(all='ignore')
T0 = time.time()
PI, PAD, INF = np.pi, 1e-13, np.inf
dn = lambda x: np.nextafter(x, -INF)
up = lambda x: np.nextafter(x, INF)

class I:
    __slots__ = ('l', 'h', 'e')
    def __init__(s, l, h=None):
        s.l = np.asarray(l, float); s.h = s.l if h is None else np.asarray(h, float)
    def __add__(a, b): b = iv(b); return I(dn(a.l+b.l), up(a.h+b.h))
    __radd__ = __add__
    def __neg__(a): return I(-a.h, -a.l)
    def __sub__(a, b): return a+(-iv(b))
    def __rsub__(a, b): return iv(b)+(-a)
    def __mul__(a, b):
        b = iv(b); p, q, r, s = a.l*b.l, a.l*b.h, a.h*b.l, a.h*b.h
        return I(dn(np.minimum(np.minimum(p, q), np.minimum(r, s))), up(np.maximum(np.maximum(p, q), np.maximum(r, s))))
    __rmul__ = __mul__
    def inv(a):                       # only for a >= 0, a lower end 0 gives an infinite upper end
        return I(dn(1/a.h), np.where(a.l > 0, up(1/a.l), INF))
def dec(a, b): return float(dn(a)), float(up(b))      # a stored decimal is only the nearest double: widen the interval outward
def iv(x): return x if isinstance(x, I) else I(x)
def sect(a, b): return I(np.maximum(a.l, b.l), np.minimum(a.h, b.h))
PIi = I(dn(PI), up(PI))               # contains pi: the double PI is below pi, the next double is above
SQ3 = I(dn(np.sqrt(3.)), up(np.sqrt(3.)))
DEG = PIi*I(dn(1/180.), up(1/180.))
THIRD = I(dn(1/3.), up(1/3.))
def icos(x):                          # true argument in [0,pi]
    return I(np.maximum(-1, np.cos(np.minimum(x.h, PI))-PAD), np.minimum(1, np.cos(np.maximum(x.l, 0))+PAD))
def isin(x):                          # true argument in [-pi/2, 3pi/2]
    y = x-PIi*0.5; a, b = np.abs(y.l), np.abs(y.h)
    return icos(I(np.where((y.l <= 0) & (y.h >= 0), 0, np.minimum(a, b)), np.maximum(a, b)))
def iacos(x):                         # of the part of x inside [-1,1]
    return I(np.maximum(0, np.arccos(np.clip(x.h, -1, 1))-PAD), np.arccos(np.clip(x.l, -1, 1))+PAD)
def icot(x):                          # argument inside [0.2, 2.7]
    return I(np.cos(x.h)/np.sin(x.h)-20*PAD, np.cos(x.l)/np.sin(x.l)+20*PAD)
def isqrt(x): return I(dn(np.sqrt(np.maximum(x.l, 0))), up(np.sqrt(x.h)))

# ---------------------------------------------------------------- basis angles (Lemma 5)
N = 12
NAMES = dict(pi=0, psi=1, beta=2, d=3, pe=4, eta=5, chi=6, mu=7, nu=8, dT=9, pT=10, eT=11)
def vec(**k):
    v = np.zeros(N)
    for a, b in k.items(): v[NAMES[a]] = b
    return v
def basis(Rl, Rh, tl, th):
    """Enclosures of the basis angles on boxes, and flags for the arcs that can exist and avoid the caps."""
    one = np.ones_like(Rl)
    R, t, H = I(Rl, Rh)*DEG, I(tl, th)*DEG, I(dn(Rl+tl), up(Rh+th))*DEG
    h = I(np.maximum(dn(tl-Rh), 0), np.maximum(up(th-Rl), 0))*DEG
    sR, cR, st, ct, sH, cH, sh, ch = isin(R), icos(R), isin(t), icos(t), isin(H), icos(H), isin(h), icos(h)
    cotH, cott = icot(H), icot(t)
    tow = (th > Rl) & (th >= 60)      # a toward contact needs t > R and t >= 60 (Lemma 4)
    def ac(x, cond=True): return iacos(x), (x.l <= 1) & (x.h >= -1) & cond
    def div(num, den):                # quotient that is a cosine, den >= 0 possibly 0
        q = num*den.inv(); bad = ~(den.l > 1e-6)
        return I(np.where(bad, -1, q.l), np.where(bad, 1, q.h))
    b = [None]*N
    b[0] = I(PIi.l*one, PIi.h*one)
    b[1], e1 = ac(SQ3*cotH)
    y = SQ3*0.5*sH.inv(); e2 = y.l <= 1
    b[2] = 2*(PIi*0.5-iacos(y)); b[2] = I(np.maximum(b[2].l, 0), b[2].h)
    b[3], e3 = ac(ct*sH.inv()); b[4], e4 = ac(-(cott*cotH)); b[5], e5 = ac(cH*st.inv())
    cc = ch*cH
    b[6], e6 = ac(div(-0.5-cc, sh*sH), tow)
    b[7], e7 = ac(div(cH+0.5*ch, SQ3*0.5*sh), tow)
    b[8], e8 = ac(div(ch+0.5*cH, SQ3*0.5*sH), tow)
    b[9], e9 = ac(div(ct, sh), tow); b[10], e10 = ac(div(-(ct*ch), st*sh), tow); b[11], e11 = ac(ch*st.inv(), tow)
    tau = SQ3*(sh*(1+ch).inv())       # tan(60 deg) tan(h/2)
    e0 = b[6]+b[7]+b[8]-PIi
    ETi = I(np.maximum(0, e0.l), np.minimum(np.where(tau.h < 0.99, up(2*(np.arcsin(np.minimum(tau.h, 0.99))+PAD)), 6.3), e0.h))
    def inside(z): return (z.l > cH.h) & (z.h < ch.l)     # certainly a collision
    lA = ~inside(cH*-0.5+SQ3*0.5*sH*isin(b[3])) & ~inside(cH*-0.5-SQ3*0.5*sH*isin(b[3]))
    lT = ~inside(ch*-0.5+SQ3*0.5*sh*isin(b[9]))
    B = I(np.array([x.l for x in b]), np.array([x.h for x in b])); B.e = ETi
    return B, dict(AA=e1 & e2, EA=e3 & e4 & e5, AT=e6 & e7 & e8, ET=e9 & e10 & e11, lA=lA, lT=lT), sR, cR, st, ct

# ---------------------------------------------------------------- arc table (Lemma 6)
v = vec
p, two = v(pi=.5), v(pi=2)
ps, be, ch_, mu, nu = v(psi=1), v(beta=1), v(chi=1), v(mu=1), v(nu=1)
E, Ee = v(psi=2, beta=1, pi=-1), v(pe=1, d=1, eta=1, pi=-1)
ET, EeT = v(chi=1, mu=1, nu=1, pi=-1), v(dT=1, pT=1, eT=1, pi=-1)
# name, contact type, angle, position on the cap, area of the triangle, is it long
ENT = [('s', 'A', v(pe=1), v(d=1), (0, -Ee), 0), ('l', 'A', two-v(pe=1), v(d=-1), (0, Ee), 1),
       ('s', 'T', v(pT=1), v(pi=1, dT=1), (0, -EeT), 0), ('l', 'T', two-v(pT=1), v(pi=1, dT=-1), (0, EeT), 1)]
EXI = [('s', 'A', v(pe=1), v(d=-1), (0, -Ee), 0), ('l', 'A', two-v(pe=1), v(d=1), (0, Ee), 1),
       ('s', 'T', v(pT=1), v(pi=1, dT=-1), (0, -EeT), 0), ('l', 'T', two-v(pT=1), v(pi=1, dT=1), (0, EeT), 1)]
# name, from, to, angle, departure, arrival, (multiple of 2pi/3, triangle), is it long.
ARC = [('n', 'A', 'A', be, p-ps, ps-p, (1, -E), 0), ('S', 'A', 'A', two-be, p+ps, -(p+ps), (1, E), 1),
       ('N', 'A', 'A', two-be, ps-p, p-ps, (-1, E), 1), ('s', 'A', 'A', be, -(p+ps), p+ps, (-1, -E), 0),
       ('n+', 'A', 'T', ch_, p-nu, p+mu, (1, -ET), 0), ('s+', 'A', 'T', two-ch_, p+nu, p-mu, (1, ET), 1),
       ('n-', 'A', 'T', two-ch_, nu-p, -(p+mu), (-1, ET), 1), ('s-', 'A', 'T', ch_, -(p+nu), mu-p, (-1, -ET), 0),
       ('n-', 'T', 'A', two-ch_, p+mu, p-nu, (-1, ET), 1), ('s-', 'T', 'A', ch_, p-mu, p+nu, (-1, -ET), 0),
       ('n+', 'T', 'A', ch_, -(p+mu), nu-p, (1, -ET), 0), ('s+', 'T', 'A', two-ch_, mu-p, -(p+nu), (1, ET), 1)]
CHAIN = {'PsA.1sA.1sP', 'PsA.1sA.1lP', 'PlA.1sA.1sP', 'PsA.1sA.1nA.0sP', 'PsA.0nA.1sA.1sP'}   # Lemma 10
HAND = {'PsA.0NA.0sP',                                                                       # Lemma 9
        'PsA.0lP', 'PlA.0sP', 'PsT.0lP', 'PlT.0sP'}                                          # Lemma 7

def linear(co, B):
    s = None
    for k in range(N):
        if co[k] is not None:
            z = co[k]*I(B.l[k], B.h[k]); s = z if s is None else s+z
    return s

def search(box, cut, skip, maxdepth=9):
    """Word tree on many boxes. Returns the boxes where some word outside skip may be a loop of area 2pi mod 4pi
    and length <= cut, and the set of complete words met."""
    B, ex, sR, cR, st, ct = basis(*box)
    bad = np.zeros(len(box[0]), bool); met = {}
    o1, o2 = 1-ct, 1-cR
    def pick(x, ix): return I(x.l[ix], x.h[ix])
    def LT(ix, th, du, ad, po):
        """length = sin t*th + sin R*ad, area = (1-cos t)*th - (1-cos R)*du + po[0]*2pi/3 + po[1]"""
        def forms(th, pv, X):
            c1, c2 = [None]*N, [None]*N
            for k in range(N):
                if th[k] or ad[k]: c1[k] = s1*float(th[k])+s2*float(ad[k])
                if th[k] or du[k] or pv[k]: c2[k] = q1*float(th[k])-q2*float(du[k])+float(pv[k])
            return linear(c1, X), linear(c2, X)
        s1, s2, q1, q2 = pick(st, ix), pick(sR, ix), pick(o1, ix), pick(o2, ix)
        X = I(B.l[:, ix], B.h[:, ix]); L, A = forms(th, po[1], X)
        if th[6]:                     # second form with chi = pi+E_T-mu-nu
            Y = I(X.l.copy(), X.h.copy()); Y.l[6] = B.e.l[ix]; Y.h[6] = B.e.h[ix]
            def ch(z): z = z.copy(); z[0] += z[6]; z[7] -= z[6]; z[8] -= z[6]; return z
            L2, A2 = forms(ch(th), ch(po[1]), Y); L, A = sect(L, L2), sect(A, A2)
        return L, A+I(X.l[0], X.h[0])*(2.*po[0])*THIRD
    def leaf(w, ix, Lx, th, du, ad, po, nl):
        for cc in ((0, 1) if nl == 0 else (0,)):
            name = w+('+o' if cc else '')
            if name in skip: continue
            th2 = th.copy(); th2[0] += 2*cc
            L, A = LT(ix, th2, du, ad, po)
            lo = np.maximum(L.l, dn(Lx+dn(cc*st.l[ix]*6.283)))
            y = (A-2*PIi)*(PIi*4).inv()
            hit = ~(lo > cut[ix]) & ~(np.floor(y.h) < np.ceil(y.l))
            met[name] = met.get(name, 0)+int(hit.sum()); bad[ix[hit]] = True
    def rec(w, ty, ua, ix0, Lx0, th, du, ad, po, nl, depth):
        for table, isexit in ((EXI, 1), (ARC, 0)):
            for z in table:
                if isexit: nm, fr, tz, ud, pz, lg = z; to = 'P'; kind = 'E'+fr
                else: nm, fr, to, tz, ud, u2, pz, lg = z; kind = 'AA' if fr == to else 'AT'
                if fr != ty or nl+lg > 1: continue
                e = ex[kind][ix0] & ~bad[ix0]
                if isexit and lg: e = e & ex['l'+fr][ix0]
                ix = ix0[e]
                if not len(ix): continue
                Lx = Lx0[e]; X = I(B.l[:, ix], B.h[:, ix])
                raw = (ud-ua) if ty == 'A' else (ua-ud)
                ev = lambda q: linear([None if x == 0 else float(x) for x in q], X) if q.any() else I(np.zeros(len(ix)))
                al0 = ev(raw); arc = np.maximum(dn(np.maximum(ev(tz).l, 0)*st.l[ix]), 0)
                for k in range(-1, 7):
                    a = raw+two*k
                    if np.array_equal(a, 2*mu-two): continue        # negative for R < 60 (Lemma 6)
                    al = al0+I(X.l[0], X.h[0])*(2.*k)
                    nth, nad, ndu = th+tz, ad+a, du+(a if ty == 'A' else -a)
                    npo = (po[0]+pz[0], po[1]+pz[1])
                    L2 = np.maximum(dn(dn(Lx+dn(np.maximum(al.l, 0)*sR.l[ix]))+arc), LT(ix, nth, ndu, nad, npo)[0].l)
                    ok = ~(al.h < 0) & ~(L2 > cut[ix])
                    if np.array_equal(a, -2*nu): ok &= ~(box[2][ix] > 60)   # negative for t > 60 (Lemma 6)
                    if not ok.any(): continue
                    w2 = w+'.'+str(k)+nm+to
                    if isexit: leaf(w2, ix[ok], L2[ok], nth, ndu, nad, npo, nl+lg)
                    elif depth >= maxdepth: bad[ix[ok]] = True; met['deep'] = 1
                    else: rec(w2, to, u2, ix[ok], L2[ok], nth, ndu, nad, npo, nl+lg, depth+1)
    for nm, to, tz, ua, pz, lg in ENT:
        ix = np.where(ex['E'+to] & (ex['l'+to] if lg else True))[0]
        if not len(ix): continue
        lo = np.maximum(LT(ix, tz, 0*tz, 0*tz, pz)[0].l, 0); ok = ~(lo > cut[ix])
        if ok.any(): rec('P'+nm+to, to, ua, ix[ok], lo[ok], tz, 0*tz, 0*tz, pz, lg, 0)
    return bad, met

def exclude(r0, r1, cutf, skip, levels=10, tr=(15., 90.)):
    """Adaptive subdivision. Returns (all excluded?, boxes used, words met, words that caused a subdivision)."""
    a, b = [x.ravel() for x in np.meshgrid(np.arange(r0, r1, 1.), np.arange(tr[0], tr[1], 1.), indexing='ij')]
    box = (a, a+1, b, b+1); n = 0; words = set(); hard = set()
    for _ in range(levels):
        keep = box[1]/2+box[3] >= 45  # t >= (90-R)/2 (Lemma 4)
        box = tuple(x[keep] for x in box); n += len(box[0])
        bad, met = search(box, cutf(box[1]), skip); words |= set(met); hard |= {w for w in met if met[w]}
        if not bad.any(): return True, n, words, hard
        q = [x[bad] for x in box]; rm, tm = (q[0]+q[1])/2, (q[2]+q[3])/2
        box = tuple(np.concatenate(z) for z in ((q[0], q[0], rm, rm), (rm, rm, q[1], q[1]), (q[2], tm, q[2], tm), (tm, q[3], tm, q[3])))
    return False, n, words, hard

# ---------------------------------------------------------------- the chain (Lemma 10), interval and mpmath versions
def chain(Rl, Rh, tl, th):
    """Enclosures of f = area+2pi and of the length for SS, SL, aba, and of A-delta. Boxes in degrees."""
    Rl, Rh, tl, th = [np.atleast_1d(np.asarray(x, float)) for x in (Rl, Rh, tl, th)]
    B, ex, sR, cR, st, ct = basis(Rl, Rh, tl, th)
    b = [I(B.l[k], B.h[k]) for k in range(N)]; A = PIi*0.5-b[1]
    a = 2*(PIi*THIRD)-b[2]*ct+2*A*cR; e = PIi-b[5]-b[4]*ct-b[3]*cR; At = 2*PIi*(1-ct)
    c0 = 2*PIi*cR-4*(PIi*THIRD)
    f = dict(SS=a+2*e+c0, SL=a+At+c0, aba=2*a+2*e+c0)
    L = dict(SS=st*(2*b[4]+b[2])+sR*(2*A-2*b[3]+2*PIi), SL=st*(2*PIi+b[2])+sR*(2*A+2*PIi),
             aba=st*(2*b[4]+2*b[2])+sR*(4*A-2*b[3]+2*PIi))
    return f, L, A-b[3], dict(a=a, e=e, At=At, c0=c0, st=st, ct=ct, sR=sR, cR=cR, A=A, b=b)
def m_angles(R, t):
    H = R+t; ac = lambda x: mp.acos(max(-1, min(1, x)))
    psi = ac(mp.sqrt(3)*mp.cot(H)); beta = 2*mp.asin(min(1, mp.sqrt(3)/2/mp.sin(H)))
    return mp.pi/2-psi, beta, ac(mp.cos(t)/mp.sin(H)), ac(-mp.cot(t)*mp.cot(H)), ac(mp.cos(H)/mp.sin(t))
def m_f(w, R, t):
    A, beta, d, pe, eta = m_angles(R, t)
    a = 2*mp.pi/3-beta*mp.cos(t)+2*A*mp.cos(R); e = mp.pi-eta-pe*mp.cos(t)-d*mp.cos(R)
    c0 = 2*mp.pi*mp.cos(R)-4*mp.pi/3
    return {'SS': a+2*e, 'SL': a+2*mp.pi*(1-mp.cos(t)), 'aba': 2*a+2*e}[w]+c0
def m_tstar(R):                       # delta = A, that is 4 sin^2(R+t) = 3+cos^2 t
    lo, hi = (mp.pi/2-R)/2, mp.pi/2-R
    for _ in range(170):
        m = (lo+hi)/2
        if 4*mp.sin(R+m)**2 < 3+mp.cos(m)**2: lo = m
        else: hi = m
    return (lo+hi)/2
def m_root(R):
    """word and t of the chain root (50 digits, not part of the proof: the result is certified by intervals)."""
    t0 = (mp.pi/2-R)/2; ts = m_tstar(R)
    if m_f('SL', R, t0) > 0: w, lo, hi = 'SS', t0, 2*mp.pi/3-R          # f falls in t
    elif m_f('SL', R, ts) > 0: w, lo, hi = 'SL', ts, t0                 # f rises in t: reversed bracket
    else: w, lo, hi = 'aba', t0, ts
    for _ in range(170):
        m = (lo+hi)/2
        if m_f(w, R, m) > 0: lo = m
        else: hi = m
    return w, (lo+hi)/2

def out(a, b, k):                     # decimal strings rounded outward
    return '%.*f' % (k, np.floor(a*10**k)/10**k), '%.*f' % (k, np.ceil(b*10**k)/10**k)

OK = {}
def report(n, ok, text):
    OK[n] = bool(ok); print('CLAIM %d: %s %s' % (n, 'PASS' if ok else 'FAIL', text), flush=True)

def main():
    mp.mp.dps = 50; rng = np.random.default_rng(1)
    # ------------------------------------------------------------ part 0: function tests
    worst = 0
    xs = list(rng.uniform(0, PI, 1500))+[0., 1e-9, 1e-300, PI, PI/2, float(np.nextafter(PI, 0))]
    ys = list(rng.uniform(-1, 1, 1500))+[1., -1., 0., 1-2**-53, -1+2**-53, 1-1e-12, 1e-300]
    for x in xs: worst = max(worst, abs(mp.mpf(float(np.cos(x)))-mp.cos(mp.mpf(x))), abs(mp.mpf(float(np.sin(x)))-mp.sin(mp.mpf(x))))
    arr = np.array(xs); worst = max(worst, max(abs(mp.mpf(float(c))-g(mp.mpf(x))) for f, g in ((np.cos, mp.cos), (np.sin, mp.sin)) for c, x in zip(f(arr), xs)))
    ya = np.array(ys)
    for f, g in ((np.arccos, mp.acos), (np.arcsin, mp.asin)):
        worst = max(worst, max(abs(mp.mpf(float(c))-g(mp.mpf(y))) for c, y in zip(f(ya), ys)))
    tan_ok = all(abs(mp.mpf(float(np.cos(x)/np.sin(x)))-mp.cot(mp.mpf(x))) < 20*PAD for x in rng.uniform(.2, 2.7, 1500))
    pi_ok = mp.mpf(float(PIi.l)) < mp.pi < mp.mpf(float(PIi.h)) and mp.mpf(float(DEG.l)) < mp.pi/180 < mp.mpf(float(DEG.h)) \
        and mp.mpf(float(SQ3.l)) < mp.sqrt(3) < mp.mpf(float(SQ3.h))
    # enclosures of all 12 basis angles, E_T, f and L at random points inside random boxes
    n = 3000; Ra, ta = rng.uniform(30, 60, n), rng.uniform(15, 90, n); Ra[:300] = 60-1e-3*rng.random(300); ta[:150] = 60+2e-3*rng.random(150)
    ta[150:300] = 90-1e-3*rng.random(150); w = 10.**rng.uniform(-6, -.5, n)
    bx = (Ra-w*rng.random(n), Ra+w*rng.random(n), ta-w*rng.random(n), ta+w*rng.random(n))
    B, ex, *_ = basis(*bx); cf, cL, cd, _ = chain(*bx); enc = True; tested = 0
    mp.mp.dps = 30
    for i in range(n):
        R, t = mp.radians(mp.mpf(Ra[i])), mp.radians(mp.mpf(ta[i])); H, h = R+t, t-R; c, s = mp.cos, mp.sin
        r3 = mp.sqrt(3)
        q = [mp.pi, r3*mp.cot(H), None, c(t)/s(H), -mp.cot(t)*mp.cot(H), c(H)/s(t)]
        if ta[i] >= 60 and h > 0:
            q += [(-.5-c(h)*c(H))/(s(h)*s(H)), (c(H)+c(h)/2)/(r3/2*s(h)), (c(h)+c(H)/2)/(r3/2*s(H)), c(t)/s(h), -mp.cot(t)*mp.cot(h), c(h)/s(t)]
        vals = {}
        for k, x in enumerate(q):
            if k == 0: vals[0] = mp.pi
            elif k == 2: vals[2] = 2*mp.asin(r3/2/s(H)) if r3/2 <= s(H) else None
            else: vals[k] = mp.acos(x) if abs(x) <= 1 else None
        for grp, key in (((1, 2), 'AA'), ((3, 4, 5), 'EA'), ((6, 7, 8), 'AT'), ((9, 10, 11), 'ET')):
            if all(vals.get(k) is not None for k in grp):
                enc &= bool(ex[key][i]) and all(B.l[k][i] <= vals[k] <= B.h[k][i] for k in grp); tested += 1
                if key == 'AT':
                    et = vals[6]+vals[7]+vals[8]-mp.pi; enc &= B.e.l[i]-1e-25 <= et <= B.e.h[i]
        if all(vals.get(k) is not None for k in (1, 2, 3, 4, 5)):
            for ww in ('SS', 'SL', 'aba'): enc &= bool(cf[ww].l[i] <= m_f(ww, R, t) <= cf[ww].h[i])
    mp.mp.dps = 50
    funcs = worst < PAD/10 and tan_ok and pi_ok and enc
    print('part 0: function error at most %s, constants %s, %d groups of random enclosures %s' % (mp.nstr(worst, 3), pi_ok and tan_ok, tested, enc))

    # ------------------------------------------------------------ part 1: upper bounds at the knots R = 30.125, ..., 60
    knots = 30+np.arange(1, 241)/8.; tl, th, wd = [], [], []
    for R in knots:
        w_, t_ = m_root(mp.radians(mp.mpf(R))); t_ = float(mp.degrees(t_)); wd.append(w_); tl.append(t_-1e-5); th.append(t_+1e-5)
    tl, th, wd = np.array(tl), np.array(th), np.array(wd)
    fl, _, d0, _ = chain(knots, knots, tl, tl); fh, _, d1, _ = chain(knots, knots, th, th); _, L, _, _ = chain(knots, knots, tl, th)
    U = np.zeros(240); kok = np.ones(240, bool)
    for w_ in ('SS', 'SL', 'aba'):
        m = wd == w_; a_, b_ = fl[w_], fh[w_]
        sign = (a_.l > 0) & (b_.h < 0) if w_ != 'SL' else (a_.h < 0) & (b_.l > 0)
        feas = (tl > (90-knots)/2) & (knots+th < 120) & (True if w_ == 'SS' else (d0.l > 0) & (d1.l > 0))
        kok[m] = (sign & feas)[m]; U[m] = L[w_].h[m]
    knot_ok = bool(kok.all())
    tab = (35, 40, 45, 50, 55, 57, 58, 59)
    for w_ in ('SS', 'SL', 'aba'):
        for R_ in tab:
            j_ = (R_-30)*8-1
            if wd[j_] == w_: print('        F(%d deg) in [%s, %s], pattern %s' % (R_, *out(L[w_].l[j_], L[w_].h[j_], 6), w_))
    cutf = lambda Rh: U[np.minimum(np.ceil((Rh-30)*8).astype(int), 240)-1]
    print('part 1: %d certified loops, cut-off from %.4f (R=30.125) to %.6f (R=60), all certified: %s  [%.0fs]' % (len(knots), U[0], U[-1], knot_ok, time.time()-T0))

    # ------------------------------------------------------------ part 2: exclusion of the other words
    good, nb, words, hard = exclude(30., 60., cutf, CHAIN | HAND)
    print('part 2: %d boxes, %d complete words met, all excluded: %s  [%.0fs]' % (nb, len(words), good, time.time()-T0))
    g60, nb6, _, _ = exclude(30., 60., cutf, (CHAIN | HAND)-{'PsA.1sA.1lP', 'PlA.1sA.1sP'}, tr=(60., 90.))
    good = good and g60
    print('part 2: SL with t >= 60 excluded: %s (%d boxes)  [%.0fs]' % (g60, nb6, time.time()-T0))
    # negative controls: (a) a longer cut-off must be refused, (b) the winner must be found when it is not skipped
    c1, _, _, h1 = exclude(32., 33., lambda r: 9.35+0*r, CHAIN | HAND, 5, (68., 80.))
    c2, _, _, h2 = exclude(44., 45., cutf, HAND, 5, (60., 72.))
    neg = (not c1) and 'PsA.0SA.0sP' in h1 and (not c2) and 'PsA.1sA.1sP' in h2
    print('part 2: negative controls: cut-off 9.35 refused at R in [32,33]: %s (%s), winner detected at R in [44,45]: %s' % (not c1, ','.join(sorted(h1))[:60], 'PsA.1sA.1sP' in h2))
    report(1, funcs and knot_ok and good and neg, 'every loop pattern outside the three chain patterns is longer than a certified loop or has the wrong area, 30 <= R <= 60 (patterns of Lemmas 7 and 9 are excluded in proof.md, library sin, cos, arcsin, arccos assumed accurate to 1e-13)')

    # ------------------------------------------------------------ part 3: the numerical inputs of Lemmas 9 and 10
    # (i) f_SL > 0 for 30<=R<=36 where delta <= A. (ii) all chain values stay inside (-4pi,4pi), also N-long.
    a, b = [x.ravel() for x in np.meshgrid(np.arange(30, 60, .5), np.arange(15, 90, .5), indexing='ij')]
    keep = ((a+.5)/2+b+.5 >= 45) & (a+b <= 120); a, b = a[keep], b[keep]
    f, _, dd, z = chain(a, a+.5, b, b+.5)
    m = (a < 36) & ~(dd.h < 0); lowSL = float(f['SL'].l[m].min()); i1 = lowSL > 0
    m2 = ~(dd.h < 0); lim = 12.566
    i2 = bool((np.abs(f['SS'].l) < lim).all() and (np.abs(f['SS'].h) < lim).all()) and all(bool((np.abs(f[w_].l[m2]) < lim).all() and (np.abs(f[w_].h[m2]) < lim).all()) for w_ in ('SL', 'aba'))
    NL = z['At']-z['a']+2*z['e']-2*PIi; mm = a+b+1 > 90; i2 = i2 and bool((NL.l[mm] > -lim).all())
    # (iii) g3(R) = f_aba at delta=0, t=(90-R)/2, psi_e=pi, eta=0, is positive
    r = 30+np.arange(0, 30*256)/256.; Rl, Rh = r, r+1/256.
    _, _, _, z = chain(Rl, Rh, (90-Rh)/2, (90-Rl)/2)
    g3 = 2*z['a']+z['At']+z['c0']; low3 = float(g3.l.min()); i3 = low3 > 0
    # (iv) beta-2tan(beta/2)+2pi > 0 at H = 63 degrees
    H = I(63.)*DEG; be_ = 2*(PIi*0.5-iacos(SQ3*0.5*isin(H).inv())); x = PIi*0.5-be_*0.5
    br = be_-2*icot(x)+2*PIi
    i4 = float(br.l) > 0
    print('part 3: min f_SL on R<=36: %.3f, min g3: %.4f, bracket at H=63: %.3f, ranges: %s  [%.0fs]' % (lowSL, low3, float(br.l), i2, time.time()-T0))
    report(2, OK[1] and i1 and i2 and i3 and i4, 'inputs of the uniqueness proof: f_SL > 0 for R <= 36, f_aba > 0 at delta = 0, slope bracket > 0 for R >= 36, no wrap-around (uniqueness itself: Lemma 10)')

    # ------------------------------------------------------------ part 4: identities used for monotonicity and for F' = W
    err = mp.mpf(0); gap = mp.mpf(0)
    def ids(R, t):
        H = R+t; A, beta, d, pe, eta = m_angles(R, t); s, c = mp.sin, mp.cos
        q = mp.sqrt(s(H)**2-mp.mpf(3)/4); r_ = mp.sqrt(s(H)**2-c(t)**2); k = c(R)+s(R)*mp.cot(t); out = []
        fa = lambda R, t: (lambda z: 2*mp.pi/3-z[1]*c(t)+2*z[0]*c(R))(m_angles(R, t)); fe = lambda R, t: (lambda z: mp.pi-z[4]-z[3]*c(t)-z[2]*c(R))(m_angles(R, t))
        fp = lambda R, t: (lambda z: z[1]*s(t)+2*z[0]*s(R))(m_angles(R, t)); fb = lambda R, t: (lambda z: z[3]*s(t)-z[2]*s(R))(m_angles(R, t))
        D = lambda g, j: mp.diff(g, (R, t), (1, 0) if j == 0 else (0, 1), h=mp.mpf(10)**-16)
        at, et = s(t)*(beta-2*mp.tan(beta/2)), s(t)*(pe-2*mp.tan(pe/2)); aR = -mp.sqrt(3)*s(t)/q-2*A*s(R); eR = d*s(R)-s(t)*c(R)/r_
        return [D(fa, 1)-at, D(fp, 1)-at*mp.cot(t), D(fe, 1)-et, D(fb, 1)-et*mp.cot(t), D(fa, 0)-aR, D(fe, 0)-eR,
                D(fp, 0)-mp.cot(t)*aR-2*A*k, D(fb, 0)-mp.cot(t)*eR+d*k]
    cnt = 0
    while cnt < 60:
        R, t = rng.uniform(30, 60), rng.uniform(15.2, 89.8)
        if R/2+t < 45.2 or R+t > 119.8: continue
        cnt += 1; err = max(err, max(abs(x) for x in ids(mp.radians(R), mp.radians(t))))
    i5 = err < mp.mpf(10)**-12
    # finite difference of the length against W along the solved chain
    def FW(R):
        w_, t = m_root(R); A, beta, d, pe, eta = m_angles(R, t); s = mp.sin
        al = {'SS': 2*A-2*d+2*mp.pi, 'SL': 2*A+2*mp.pi, 'aba': 4*A-2*d+2*mp.pi}[w_]; th_ = {'SS': 2*pe+beta, 'SL': 2*mp.pi+beta, 'aba': 2*pe+2*beta}[w_]
        return s(t)*th_+s(R)*al, al*(mp.cos(R)+s(R)*mp.cot(t))
    for Rd in (30.01, 31, 40, 50, 56, 57, 57.05, 57.2, 57.9, 58.05, 58.2, 59, 59.99):
        R = mp.radians(mp.mpf(Rd)); hh = mp.mpf(10)**-14; gap = max(gap, abs((FW(R+hh)[0]-FW(R-hh)[0])/(2*hh)-FW(R)[1]))
    i6 = gap < mp.mpf(10)**-10
    report(3, OK[2] and i5 and i6, "F' = W: derivative identities of Lemma 8 at 60 random points (error %s), difference quotients of F against W at 13 radii (error %s). The proof is Lemma 8 and Theorem 1" % (mp.nstr(err, 2), mp.nstr(gap, 2)))

    # ------------------------------------------------------------ part 5: the two transition radii
    def g1(Rl, Rh): _, _, _, z = chain(Rl, Rh, (90-Rh)/2-1e-12, (90-Rl)/2+1e-12); return z['a']+z['At']+z['c0']
    def tstar(Rl, Rh):                # certified enclosure of t* in degrees, t* falls in R
        out = []
        for R, s in ((Rh, -1), (Rl, 1)):
            t = float(mp.degrees(m_tstar(mp.radians(mp.mpf(float(R))))))+s*1e-9
            y = 4*isin(I(R+0*t)*DEG+I(t)*DEG)*isin(I(R)*DEG+I(t)*DEG)-3-icos(I(t)*DEG)*icos(I(t)*DEG)
            out.append(t); assert (y.h < 0 if s < 0 else y.l > 0)
        return out
    def g2(Rl, Rh): t0, t1 = tstar(Rl, Rh); return chain(Rl, Rh, t0, t1)[0]['SL']
    def bis(g, lo, hi):
        for _ in range(60):
            m = (lo+hi)/2
            if g(m) > 0: lo = m
            else: hi = m
        return (lo+hi)/2
    r1 = float(mp.degrees(bis(lambda R: m_f('SL', R, (mp.pi/2-R)/2), mp.radians(50), mp.radians(60))))
    r2 = float(mp.degrees(bis(lambda R: m_f('SL', R, m_tstar(R)), mp.radians(50), mp.radians(60))))
    R1, R2 = (np.floor(r1*1e6)/1e6, np.ceil(r1*1e6)/1e6), (np.floor(r2*1e6)/1e6, np.ceil(r2*1e6)/1e6)
    P1, P2 = (57.083731, 57.083732), (58.085050, 58.085051)      # printed enclosures, checked here
    # every decimal end point x is replaced by the interval dec(x, x), so the signs hold at the exact decimal
    j = bool(g1(*dec(P1[0], P1[0])).l > 0 and g1(*dec(P1[1], P1[1])).h < 0 and g2(*dec(P2[0], P2[0])).l > 0 and g2(*dec(P2[1], P2[1])).h < 0) 
    dval = lambda R: mp.sqrt(1-mp.cos(mp.radians(mp.mpf(R))))
    print('part 5: computed R1 in (%.6f, %.6f), R2 in (%.6f, %.6f)' % (*R1, *R2), ' d1 =', mp.nstr(dval(r1), 10), ' d2 =', mp.nstr(dval(r2), 10), ' signs certified:', j)
    for (a_, b_), (x, y) in ((P1, (0.675712, 0.675713)), (P2, (0.686542, 0.686543))):   # d^2 = 1-cos R
        x, y, a_, b_ = [I(*dec(z, z)) for z in (x, y, a_, b_)]
        j = j and bool((x*x+icos(a_*DEG)-1).h < 0 and (y*y+icos(b_*DEG)-1).l > 0)
    report(4, OK[2] and j, 'transition radii: R1 in (57.083731, 57.083732) and R2 in (58.085050, 58.085051) degrees, d1 in (0.675712, 0.675713) and d2 in (0.686542, 0.686543) (uniqueness of both: Lemma 11)')

    # ------------------------------------------------------------ part 6: jumps of F'' at R1 and R2
    def second(P, tb, side):
        """one-sided F'' enclosure. side in 'SS','SL','aba'. At R1 (delta=0) SS uses Lemma 12."""
        _, _, _, z = chain(P[0], P[1], tb[0], tb[1]); st, ct, sR, cR, A, b = z['st'], z['ct'], z['sR'], z['cR'], z['A'], z['b']
        H = I(dn(P[0]+tb[0]), up(P[1]+tb[1]))*DEG; sH, cH = isin(H), icos(H); q = isqrt(sH*sH-0.75); cot = ct*st.inv()
        tanb = SQ3*0.5*q.inv(); aR = -(SQ3*st*q.inv())-2*A*sR; at = st*(b[2]-2*tanb); AH = -(SQ3*0.5*(sH*q).inv())
        s_, sr, stt = cR+sR*cot, cR*cot-sR, -(sR*(st*st).inv())
        SLR, SLt = aR-2*PIi*sR, at+2*PIi*st
        if side == 'SS':
            tp = I(-0.5); g1p = SLR-0.5*SLt; dp = g1p*(2*cR).inv(); al = 2*A+2*PIi; alp = AH-2*dp
        elif side == 'SL':
            tp = -SLR*SLt.inv(); al = 2*A+2*PIi; alp = 2*AH*(1+tp)
        else:
            r_ = isqrt(sH*sH-ct*ct); d = b[3]; eR = d*sR-st*cR*r_.inv(); et = st*(b[4]-2*(cR*r_.inv()))
            TR, Tt = 2*aR+2*eR-2*PIi*sR, 2*at+2*et; tp = TR*(-Tt).inv(); al = 4*A-2*d+2*PIi
            dR = ct*cH*(sH*r_).inv(); dt = cR*(sH*r_).inv(); alp = 4*AH*(1+tp)-2*(dR+dt*tp)
        return alp*s_+al*(sr+stt*tp)
    P1, P2 = dec(*P1), dec(*P2)
    t1 = ((90-P1[1])/2-1e-12, (90-P1[0])/2+1e-12); t2 = tstar(*P2)
    sec = [second(P1, t1, 'SS'), second(P1, t1, 'SL'), second(P2, t2, 'SL'), second(P2, t2, 'aba')]
    pr = [(float(np.ravel(x.l)[0]), float(np.ravel(x.h)[0])) for x in sec]
    def fd(R, s): h_ = mp.mpf(10)**-9*s; R = mp.radians(mp.mpf(R)); return (FW(R+2*h_)[1]-FW(R+h_)[1])/h_
    num = [fd(P1[0], -1), fd(P1[1], 1), fd(P2[0], -1), fd(P2[1], 1)]
    for nm, x, y in zip(("F''(R1-)", "F''(R1+)", "F''(R2-)", "F''(R2+)"), pr, num): print('part 6: %s in [%s, %s], difference quotient %s' % (nm, *out(x[0], x[1], 4), mp.nstr(y, 6)))
    PR = [(88.12, 88.14), (-558.40, -558.38), (-235.81, -235.80), (329.00, 329.01)]            # printed enclosures
    k6 = all(up(x[0]) < y[0] and y[1] < dn(x[1]) for x, y in zip(PR, pr))
    agree = all(abs(float(y)-(x[0]+x[1])/2) < 1e-2*(1+abs(float(y))) for x, y in zip(pr, num))
    report(5, OK[4] and k6 and agree, "F'' (radians) jumps from (88.12, 88.14) to (-558.40, -558.38) at R1 and from (-235.81, -235.80) to (329.00, 329.01) at R2, so I is not C^2 there")
    ok = all(OK.values()) and len(OK) == 5
    print('ALL CLAIMS PASS' if ok else 'SOME CLAIM FAILS', '[%.0fs]' % (time.time()-T0))
    return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(main())
