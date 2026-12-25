#!/usr/bin/env python3
"""Checker for: the two-state private code is optimal for every dephrasure channel N_{p,q}.
Run:  python3 -I verify.py            all claims, one core
      python3 -I verify.py 3          only claim 3 (claims 1..6), for parallel runs
Interval arithmetic: numpy doubles, every operation rounded outward by one ulp (nextafter),
library logarithms widened by a relative 1e-14.  Notation as in proof.md."""
import sys, time, math
import numpy as np
np.seterr(all='ignore')
UP = lambda a: np.nextafter(a, np.inf)
DN = lambda a: np.nextafter(a, -np.inf)

# ---------------------------------------------------------------- intervals
class I:
    __slots__ = ('l', 'h')
    def __init__(s, l, h=None):
        s.l = np.asarray(l, float); s.h = s.l if h is None else np.asarray(h, float)
    def __add__(a, b): b = iv(b); return I(DN(a.l+b.l), UP(a.h+b.h))
    __radd__ = __add__
    def __neg__(a): return I(-a.h, -a.l)
    def __sub__(a, b): b = iv(b); return I(DN(a.l-b.h), UP(a.h-b.l))
    def __rsub__(a, b): return iv(b)-a
    def __mul__(a, b):
        b = iv(b); p = (a.l*b.l, a.l*b.h, a.h*b.l, a.h*b.h)
        return I(DN(np.minimum(np.minimum(p[0], p[1]), np.minimum(p[2], p[3]))),
                 UP(np.maximum(np.maximum(p[0], p[1]), np.maximum(p[2], p[3]))))
    __rmul__ = __mul__
    def __truediv__(a, b):
        b = iv(b)
        if not np.all(b.l > 0): raise ZeroDivisionError('divisor not positive')
        p = (a.l/b.l, a.l/b.h, a.h/b.l, a.h/b.h)
        return I(DN(np.minimum(np.minimum(p[0], p[1]), np.minimum(p[2], p[3]))),
                 UP(np.maximum(np.maximum(p[0], p[1]), np.maximum(p[2], p[3]))))
    def __rtruediv__(a, b): return iv(b)/a
def iv(b): return b if isinstance(b, I) else I(b)
def isqrt(a): return I(np.maximum(DN(np.sqrt(np.maximum(a.l, 0))), 0), UP(np.sqrt(a.h)))
def ln(a):
    l = np.log(a.l); h = np.log(a.h)
    return I(l-1e-14*np.abs(l)-1e-300, h+1e-14*np.abs(h)+1e-300)
def pos(a): return I(np.maximum(a.l, 0), np.maximum(a.h, 0))
def pick(m, a, b): return I(np.where(m, a.l, b.l), np.where(m, a.h, b.h))
def frac(a, b): return I(DN(a/b), UP(a/b))
def ex(a): return I(DN(np.exp(a.l)*(1-1e-14)), UP(np.exp(a.h)*(1+1e-14)))
def dec(v): return I(DN(v), UP(v))                 # interval around a decimal constant
# TINY: smallest distance d = 1-u at which the point functions are evaluated.  P1 raises d to TINY.  This is safe for
# UPPER ends of d (it weakens the bound).  For LOWER ends use up() and Klo(): below TINY they return the trivial bound.
TINY = 1e-300
def P1(d): return np.minimum(np.maximum(d, TINY), 1.0)
def cut1(D): return I(np.minimum(D.l, 1.0), P1(D.h))
def up(f, dl): return np.where(dl < TINY, np.inf, f(P1(dl)).h)       # upper bound of k, kappa, k' for 1-u >= dl
def Klo(dl): return np.where(dl < TINY, 0.0, K_pt(P1(dl)).l)          # lower bound of K for 1-u >= dl
def hup(dl): return np.where(dl < TINY, UP(0.5), h_pt(P1(dl)).h)      # h < sum d_m = 1/2

# ------------- point enclosures, argument d = 1-u given as an exact double in (0,1]
NT = 60; CUT = 0.3
def series(u, c):                    # sum_{n<NT} c(n)u^n + tail, 0<=c(n)<=1, u<=0.3
    s = I(np.zeros_like(u.h))
    for n in range(NT-1, -1, -1): s = s*u+c(n)
    return I(s.l, UP(s.h+UP(UP(u.h**NT*1.0000001)*2.0000001)))
def _split(d):
    d = np.asarray(d, float); u = pos(1.0-I(d)); sm = u.h < CUT
    db = np.where(sm, 0.5, d)
    return sm, I(np.where(sm, u.l, 0.1), np.where(sm, u.h, 0.1)), I(db), 1.0-I(db)
def _kk(db, ub): s = isqrt(ub); return ln((1.0+s)*(1.0+s)/db)/(2.0*s)
def k_pt(d):   sm, us, db, ub = _split(d); return pick(sm, series(us, lambda n: frac(1.0, 2*n+1)), _kk(db, ub))
def kap_pt(d): sm, us, db, ub = _split(d); return pick(sm, series(us, lambda n: frac(1.0, 2*n+3)), (_kk(db, ub)-1.0)/ub)
def kp_pt(d):  sm, us, db, ub = _split(d); return pick(sm, series(us, lambda n: frac(n+1.0, 2*n+3)), (1.0/db-_kk(db, ub))/(2.0*ub))
def h_pt(d):   sm, us, db, ub = _split(d); return pick(sm, series(us, lambda n: frac(1.0, (2*n+1)*(2*n+3))), (1.0-db*_kk(db, ub))/(2.0*ub))
def hp_pt(d):
    sm, us, db, ub = _split(d); kk = _kk(db, ub); hh = (1.0-db*kk)/(2.0*ub)
    return pick(sm, series(us, lambda n: frac(n+1.0, (2*n+3)*(2*n+5))), (kk-3.0*hh)/(2.0*ub))
def K_pt(d):
    s = isqrt(pos(1.0-I(d))); a = 1.0+s; m = I(d)/a
    return a*ln(2.0/a)+m*ln(2.0/m)
# monotone extensions to intervals (k, kappa, k' increase with u, K decreases with u)
def k(D): return I(k_pt(D.h).l, up(k_pt, D.l))
def kap(D): return I(kap_pt(D.h).l, up(kap_pt, D.l))
def kp(D): return I(kp_pt(D.h).l, up(kp_pt, D.l))
def K(D): return I(Klo(D.l), K_pt(D.h).h)

# ---------------------------------------- t(alpha,eta) <= Delta_0/eta, decreasing in alpha, increasing in eta
RG = np.unique(np.round(np.r_[np.geomspace(.004, .5, 75), 1-np.geomspace(.5, .04, 25)]*2**20)/2**20)
NA = 128
JL = (2.0*ln(I(2.0))-K(I(1.0-RG))).l
def _tab():
    N = 600; n = np.arange(2, N+1); out = np.zeros((NA+1, len(RG)))
    pw = RG[:, None]**n[None, :]
    for i in range(NA+1):
        c = np.cumsum((i/NA)**np.arange(0, N-1.))/(n*(2*n-1.))
        out[i] = ((c[None, :]*pw).sum(1)+RG**(N+1)/(2*N*(1-RG)))*(1+1e-11)   # sums of positive terms, rel. error < 1e-12
    return out
ML = _tab()
def tlow(a1, e0):
    i = np.minimum(np.ceil(a1*NA), NA).astype(int); out = np.empty(len(a1))
    for s in range(0, len(a1), 20000):
        j = slice(s, s+20000); out[j] = (JL[None, :]-ML[i[j]]*(1+1e-15)/e0[j, None]).max(1)-1e-14
    return out

# ================================================================= claims 2 and 3 : cover of (alpha,eta,x,sigma)
TSCALE = 1.0                                   # changed only by the negative control
def Eend(al, be, eta, X, s, low):              # one-sided bound of E at the exact value sigma=s
    dS = X*(1.0-I(s)); dP = X*(1.0-al*s); dS = cut1(dS); dP = cut1(dP)
    kS = k(dS); tr = 1.0-be*eta; good = be.l > 1e-3; bg = I(np.where(good, be.l, 1), np.where(good, be.h, 1))
    Eb = (tr*kS-k(dP))/bg; Ea = X*s*I(kp(dP).l, kp(dS).h)-eta*kS
    if low: return np.where(good, np.maximum(Ea.l, Eb.l), Ea.l)
    return np.where(good, np.minimum(Ea.h, Eb.h), Ea.h)
def test(b, mode):
    a0, a1, e0, e1, x0, x1, s0, s1 = b
    al = I(a0, a1); be = I(1-a1, 1-a0); eta = I(e0, e1); X = I(x0, x1); s = I(s0, s1); dl = I(1-s1, 1-s0)  # dyadic: exact
    skip = up(kap_pt, 1-a1) < e0                       # eta > kappa(alpha) on the whole box
    t = tlow(a1, e0)*TSCALE
    dS = X*dl; dP = X*(1.0-al*s); dT = be*X
    dS = cut1(dS); dP = cut1(dP)
    if mode == 2:                                        # points with 1-S < TINY have K(S) <= K_pt(TINY) < t: not in (C).
        lay = K_pt(TINY).h < t                           # All other points have 1-P >= 1-S >= TINY.
        dS = I(np.where(lay, P1(dS.l), dS.l), dS.h); dP = I(np.where(lay, P1(dP.l), dP.l), dP.h)
    kS = k(dS); kP = k(dP); tr = 1.0-be*eta; tr = I(np.maximum(tr.l, 0), tr.h); R = X*s
    Elow = (R*I(kp(dP).l)-eta*kS).l
    good = be.l > 1e-3; bg = I(np.where(good, be.l, 1), np.where(good, be.h, 1))
    Elow = np.where(good, np.maximum(Elow, ((tr*kS-kP)/bg).l), Elow)
    KS = K(dS)
    skip |= (s1 < 1) & (Eend(al, be, eta, X, s1, False) < 0)          # R < R* on the whole box
    if mode == 2: skip |= KS.h < t                                    # K(S) < Delta_0/eta
    else:
        skip |= Eend(al, be, eta, X, s0, True) > 0                    # R > R* on the whole box
        mid = k_pt(P1((X*(1.0-s*0.5)).h)).l
        skip |= (np.minimum((KS+R*kS*0.5).h, (KS+R*pos(kS-I(mid))/eta).h) < t) | (K_pt(x1).h < t)
    er = pos(eta-R*I(hp_pt(dP.h).l)/I(hup(dS.l))); er = I(er.h)    # upper bound of eta_r
    trs = I(np.maximum(tr.l, 1e-9), np.maximum(tr.h, 1e-9)); c = dl*er/trs; e = al*c
    base = I(kap_pt(P1(dT.h)).l)+np.maximum(Elow, 0)
    U = (1.0-e)*base-s*kap(dP)-c*pos(1.0/X-kP)
    return skip, (U.l > 0) & (e.h < 1) & (tr.l >= 1e-9)            # tr.l < 1e-9: box not accepted
def cover(mode, A, H, X, Sg, cap=6000000, maxit=70):
    g = np.meshgrid(*[np.arange(len(v)-1) for v in (A, H, X, Sg)], indexing='ij'); b = []
    for v, i in zip((A, H, X, Sg), g): b += [v[:-1][i.ravel()], v[1:][i.ravel()]]
    b = np.array(b); tot = 0
    for it in range(maxit):
        r = np.empty(b.shape[1], bool)
        for s in range(0, b.shape[1], 50000):
            sk, ok = test(b[:, s:s+50000], mode); r[s:s+50000] = ~(sk | ok)
        tot += b.shape[1]; b = b[:, r]
        if b.shape[1] == 0 or tot > cap: break
        j = np.array([b[1]-b[0], np.log(b[3]/b[2])*0.7, np.log(b[5]/b[4]), b[7]-b[6]]).argmax(0)
        n = np.arange(b.shape[1]); m = (b[2*j, n]+b[2*j+1, n])/2; c = b.copy(); c[2*j, n] = m; b[2*j+1, n] = m
        b = np.concatenate([b, c], 1)
    return tot, b
ETA0, ETA1 = 0.002, 4.0
def grid():
    H = np.geomspace(ETA0, ETA1, 25); H[0] = ETA0; H[-1] = ETA1
    X = np.geomspace(1e-4, 1, 20); X[0] = 1e-4; X[-1] = 1.0
    return np.arange(9)/8., H, X, np.arange(9)/8.
def claim23(mode):
    T = time.time(); tot, b = cover(mode, *grid())
    edge = K_pt(1e-4).h < tlow(np.array([1.0]), np.array([ETA0]))[0]   # nothing to check for x < 1e-4
    ok = b.shape[1] == 0 and bool(edge)
    return ok, "%d boxes, %d left, region empty for x<1e-4: %s, %.0f s" % (tot, b.shape[1], bool(edge), time.time()-T)

# ================================================================= claim 4 : on-axis criterion on (alpha,eta)
NJ = 32; JJ = np.arange(1, NJ+1); MS = (2*JJ-1.)/NJ**2
YB = (I(2.0*(JJ**3-(JJ-1)**3))/(3.0*NJ*(2*JJ-1))).h
def gmax(a0, e1):                               # upper bound of u(1) at the corner (a0,e1)
    lo = np.zeros(len(a0)); hi = np.ones(len(a0))
    for _ in range(40):
        m = (lo+hi)/2; inc = (1-m*m)*kap_pt(P1((1-a0)*(1-m*m))).l > e1
        lo = np.where(inc, m, lo); hi = np.where(inc, hi, m)
    lo = np.maximum(lo-1e-7*(1-lo), 0); hi = np.minimum(hi+1e-7*(1-hi), 1-1e-12)
    def om(c):
        z = I(c); y = (1.0-z)*(1.0+z); d = I(1-a0)*y; return y*I(kap_pt(P1(d.h)).l, up(kap_pt, d.l))
    ok = ((lo == 0) | (om(lo).l >= e1)) & (om(hi).h <= e1)
    y1 = (1.0-I(hi)).l; y0 = (1.0-I(lo)).h; z = pos(1.0-I(UP(YB[None, :]*y0[:, None])))
    kk = kap_pt(P1((I(1-a0[:, None])*((1.0-z)*(1.0+z))).h)).l
    s = (DN(MS*(1-1e-15))[None, :]*kk).sum(1)*(1-1e-13)
    return np.where(ok, np.maximum((I(e1)*2.0*ln(2.0/(1.0+I(lo)))-I(y1)*y1*s).h, 0), np.inf)
def qlow(w, al, R):                             # lower bound of q(R), upper bound of k(w+R)
    x = 1.0-I(w); dS = x-R; okd = dS.l > 0; dS = cut1(dS); dP = x-I(al)*R; dm = x-(1.0+I(al))*R*0.5
    kS = k(dS); mid = (I(R)*I(kp_pt(P1(dm.h)).l)).l
    b = 1.0-I(al); g = b.l > 1e-4; dr = (kS-k(cut1(dP)))/I(np.where(g, b.l, 1), np.where(g, b.h, 1))
    return np.where(okd, np.where(g, np.maximum(mid, dr.l), mid), 0), np.where(okd, kS.h, np.inf)
def qhigh(w, al, R):                            # upper bound of q(R), lower bound of k(w+R)
    x = 1.0-I(w); dS = x-R; dS = cut1(dS); dP = x-I(al)*R; dP = cut1(dP)
    kS = k(dS); tr = (I(R)*(kp(dS)+kp(dP))*0.5).h
    b = 1.0-I(al); g = b.l > 1e-4; dr = (kS-k(dP))/I(np.where(g, b.l, 1), np.where(g, b.h, 1))
    return np.where(g, np.minimum(tr, dr.h), tr), kS.l
def fk(u):
    u = np.clip(u, 0, 1-1e-16); s = np.sqrt(u); return np.where(u < 1e-3, 1+u/3+u*u/5, np.arctanh(s)/np.where(s == 0, 1, s))
def fkp(u):
    return np.where(u < 1e-2, 1/3+.4*u+3*u*u/7+4*u**3/9, (1/(1-np.minimum(u, 1-1e-16))-fk(u))/(2*np.maximum(u, 1e-3)))
def guessR(w, al, eta, n):                      # floating point guess of R*, never trusted
    lo = np.zeros(np.broadcast(w, al, eta).shape); hi = lo+(1-w)
    for _ in range(n):
        R = (lo+hi)/2; S = w+R; P = w+al*R; kS = fk(S)
        q = np.where(1-al > 1e-3, (kS-fk(P))/np.maximum(1-al, 1e-3), R*fkp((S+P)/2)); neg = q < eta*kS
        lo = np.where(neg, R, lo); hi = np.where(neg, hi, R)
    return (lo+hi)/2
NW = 192; WC = np.arange(0, NW+1)/NW*0.96
def reach(a0, a1, e0, e1):                      # largest grid w' with (a) proved on [0,w'] for the whole box
    n = len(a0); sh = (n, NW); w0 = np.broadcast_to(WC[:-1], sh); w1 = np.broadcast_to(WC[1:], sh)
    A0 = np.broadcast_to(a0[:, None], sh); A1 = np.broadcast_to(a1[:, None], sh)
    R = guessR(w0, A0, e1[:, None], 26); R = R*(1+1e-5)+1e-7*(1-w0-R); R = np.minimum(R, (1-w1)*(1-1e-12))
    ql, kS = qlow(w0, A0, R); ok = ql >= (I(e1[:, None])*kS).h          # R*(w0;a0,e1) <= R
    x = 1.0-I(w1); dP = (x-I(A1)*R).l; tr = (I(R)*(I(up(kp_pt, dP))+I(up(kp_pt, x.l)))*0.5).h
    g = A1 > .05; dr = ((I(up(k_pt, dP))-k_pt(P1(x.h)))/I(np.where(g, A1, 1))).h
    ok &= np.where(g, np.minimum(tr, dr), tr) <= e0[:, None]
    return WC[np.cumprod(ok, 1).sum(1)]
def Dup(w, a0, e1):                             # upper bound of Delta(w)/eta at the corner (a0,e1)
    R = guessR(w, a0, e1, 45); Ra = R*(1-1e-4); Rb = np.minimum(R*(1+1e-4), (1-w)*(1-1e-13))
    qh, kl = qhigh(w, a0, Ra); ql, kh = qlow(w, a0, Rb); ok = (qh <= (I(e1)*kl).l) & (ql >= (I(e1)*kh).h)
    x = 1.0-I(w); KK = K_pt(P1(x.h))-I(Klo((x-Rb).l))
    iq = (I(Ra)*Ra*I(kp_pt(P1((x-(1.0+I(a0))*Ra*0.25).h)).l)*0.5).l
    g = (a0 > 1e-3) & (a0 < .999); A = np.where(g, a0, .5); dS = x-Ra; dP = x-I(A)*Ra
    Kx = K(cut1(x)); J1 = Kx-K(cut1(dS)); J2 = (Kx-K(cut1(dP)))/A
    iq = np.where(g, np.maximum(iq, ((J1-J2)/(1.0-I(A))).l), iq)
    ex0 = (J1-I(Ra)*I(up(k_pt, (x-I(a0)*Ra).l))).l; iq = np.where(a0 <= 1e-3, np.maximum(iq, ex0), iq)
    return np.where(ok, (KK-I(iq)/e1).h, np.inf)
WX = 1-np.geomspace(.97, 2e-4, 120)
def onaxis(b):
    a0, a1, e0, e1 = b; skip = up(kap_pt, 1-a1) < e0
    y = 1.0-I(WX); om = (y*I(kap_pt(P1((I(1-a0[:, None])*y).h)).l)).l >= e1[:, None]     # z_i^2 >= w'
    w = np.maximum(np.where(om.any(1), (om*WX).max(1), 0.0), reach(a0, a1, e0, e1))
    V = (I(e0)*(I(tlow(a1, e0))-I(Dup(w, a0, e1)))).l
    return skip | ((w > 0) & (V >= gmax(a0, e1)))
def claim4():
    T = time.time(); A = np.arange(33)/32.; H = np.geomspace(ETA0, ETA1, 385); H[0] = ETA0; H[-1] = ETA1
    a, h = np.meshgrid(np.arange(32), np.arange(384)); a = a.ravel(); h = h.ravel()
    b = np.array([A[a], A[a+1], H[h], H[h+1]]); tot = 0
    for it in range(14):
        ok = np.concatenate([onaxis(b[:, s:s+500]) for s in range(0, b.shape[1], 500)]); tot += len(ok); b = b[:, ~ok]
        if b.shape[1] == 0 or b.shape[1] > 20000: break
        i = 0 if it % 2 == 0 else 2; m = (b[i]+b[i+1])/2; c = b.copy(); c[i] = m; b[i+1] = m; b = np.concatenate([b, c], 1)
    return b.shape[1] == 0, "%d boxes, %d left, %.0f s" % (tot, b.shape[1], time.time()-T)

# ================================================================= claim 5 : the two ends of eta (numbers used in proof.md)
def claim5():
    c = []; L2 = ln(I(2.0))                          # every quantity is an interval, every decimal goes through dec
    ge = lambda name, a, b: c.append((name, float(iv(a).l) >= float(iv(b).h)))
    # small eta: c0 = 1.5+1.5eta-3.6eta/(1-3eta) at eta=.002, m0=3e-4
    e = dec(0.002); c0 = 1.5+1.5*e-dec(3.6)*e/(1.0-3.0*e); ge('c0>=1.495', c0, dec(1.495))
    m = dec(3e-4); x = m*(2.0-m); ge('(1-w)kappa(w)>=.002 at m0', x*kap(x), dec(0.002))
    ell = ln(2.0/m); lhs = (1.0+ell)/(2.0-m); rhs = dec(1.495)*(0.5*ell-1.0+0.5*ln(1.0-m*0.5))
    ge('K<1.495 x kappa at m0', rhs, lhs); ge('slope', dec(1.495)*0.5, 1.0/(2.0-m))
    # large eta
    R = dec(0.9); pw = R; M9 = I(0.0)
    for n in range(2, 601): pw = pw*R; M9 = M9+pw*(n-1.0)/I(n*(2*n-1.0))
    M9 = M9+pw*R/(1200.0*(1.0-R))                    # tail: (n-1)/(n(2n-1)) <= 1/(2n) <= 1/1200 for n > 600
    ge('t(eta>=4)>=.98', 2.0*L2-K(1.0-R)-M9/4.0, dec(0.98))
    d = dec(0.06); ge('S*>=.94', 4.0*k(d), (1.0/d-k(d))*0.5); ge('K(.94)<=.16', dec(0.16), K(d))
    d = dec(0.0005); ge('kappa(.9995)<4', 4.0, kap(d)); ge('.0005kappa(.9995)<=.002', dec(0.002), d*kap(d))
    k0 = dec(4.28); ge('4k^2exp(-1.93k)<.136 at 4.28', dec(0.136), 4.0*k0*k0*ex(-(dec(1.93)*k0)))
    kb = isqrt(dec(0.136)/dec(0.0005)); ge('.55ln(9k^3)<k at %.2f' % float(kb.l), kb, dec(0.55)*ln(9.0*kb*kb*kb))
    ge('t-K(.75)>=2ln2-1', dec(0.98)-K(I(0.25)), 2.0*L2-1.0)
    ge('k(.999)<4.99', dec(4.99), k(dec(0.001)))
    ge('q bound at eta=4', dec(0.249)/24.0*ex(dec(1.998)*5.0), 20.0)
    bad = [n for n, v in c if not v]
    return not bad, "%d inequalities, all in interval arithmetic%s" % (len(c), '' if not bad else ', failed: '+', '.join(bad))

# ================================================================= claim 1 : formulas and enclosures
def ent(r):
    v = np.linalg.eigvalsh(r); v = v[v > 1e-300]; return float(-(v*np.log2(v)).sum())
Z = np.diag([1., -1.])
def fdiff(r, p, q):                              # S(B)-S(E) from the output matrices
    B = np.zeros((3, 3), complex); B[:2, :2] = (1-q)*((1-p)*r+p*Z@r@Z); B[2, 2] = q
    ph = [np.array([math.sqrt(1-p), s*math.sqrt(p)]) for s in (1, -1)]
    E = np.zeros((4, 4), complex); E[:2, :2] = q*r; E[2:, 2:] = (1-q)*sum(r[i, i].real*np.outer(ph[i], ph[i]) for i in (0, 1))
    return ent(B)-ent(E)
def bloch(v): x, y, z = v; return np.array([[1+z, x-1j*y], [x+1j*y, 1-z]])/2
def H2(s): return -sum(v*math.log2(v) for v in ((1+s)/2, (1-s)/2) if v > 0)
def value(p, q):                                 # the formula, by golden section after a grid
    a = abs(1-2*p); f = lambda s: (1-q)*(1-H2(a*s))-q*(1-H2(s))
    g = np.linspace(0, 1, 401); i = int(np.argmax([f(s) for s in g])); lo, hi = g[max(i-1, 0)], g[min(i+1, 400)]
    for _ in range(80):
        m1 = lo+(hi-lo)*.382; m2 = lo+(hi-lo)*.618
        if f(m1) < f(m2): lo = m1
        else: hi = m2
    s = (lo+hi)/2; s = max([0, 1, s], key=f); return f(s), s
def claim1():
    import mpmath as mp
    mp.mp.dps = 50; rng = np.random.default_rng(1); bad = 0; n = 0
    F = {k_pt: lambda u: mp.atanh(mp.sqrt(u))/mp.sqrt(u), K_pt: lambda u: (1+mp.sqrt(u))*mp.log(2/(1+mp.sqrt(u)))+(1-mp.sqrt(u))*mp.log(2/(1-mp.sqrt(u)))}
    kk = F[k_pt]; F[kap_pt] = lambda u: (kk(u)-1)/u; F[kp_pt] = lambda u: (1/(1-u)-kk(u))/(2*u)
    hh = lambda u: (1-(1-u)*kk(u))/(2*u); F[h_pt] = hh; F[hp_pt] = lambda u: (kk(u)-3*hh(u))/(2*u)
    D = np.r_[rng.random(120), 10.**(-300*rng.random(40)), 10.**(-12*rng.random(60)), 1-10.**(-12*rng.random(60)), .7, np.nextafter(.7, 0), np.nextafter(.7, 1), 1-2**-52]
    mp.mp.dps = 50
    for f, g in F.items():
        E = f(D)
        for i, d in enumerate(D):
            with mp.workdps(50 if d > 1e-12 else 340): v = g(1-mp.mpf(float(d))); bad += not (mp.mpf(float(E.l[i])) <= v <= mp.mpf(float(E.h[i]))); n += 1
    # exp, and the behaviour below TINY: upper bounds must be infinite, the lower bound of K zero, h below UP(1/2)
    for v in np.r_[-rng.random(60)*50, rng.random(60)*50]:
        E = ex(I(v)); w = mp.exp(mp.mpf(float(v))); bad += not (mp.mpf(float(E.l)) <= w <= mp.mpf(float(E.h))); n += 1
    for d in (0.0, 1e-320, 1e-301):
        D0 = I(d, .5); bad += not (k(D0).h == kap(D0).h == kp(D0).h == np.inf and K(D0).l == 0 and hup(d) > .5); n += 1
    # F formula against density matrices
    w1 = 0.; w2 = 0.; w3 = 0.; m3 = 1e9
    for _ in range(300):
        p = rng.random(); q = rng.random()*.98; v = rng.normal(size=3); v *= rng.random()**(1/3)/np.linalg.norm(v)
        a2 = (1-2*p)**2; tau = q/(1-q); R = v[0]**2+v[1]**2; w = v[2]**2; Kf = lambda u: 2*math.log(2)*H2(math.sqrt(min(u, 1)))
        w1 = max(w1, abs(fdiff(bloch(v), p, q)-(1-q)/(2*math.log(2))*(Kf(w+a2*R)-tau*Kf(w+R)-Kf(a2+(1-a2)*w))))
    # [US] identity: (1-e)(kT+E)-sig kP-c(1/x-kP) equals (pi... )-form of the determinant, 50 digits
    kd = lambda u: (1/(1-u)-kk(u))/(2*u)
    for _ in range(200):
        al, w, s, th = [mp.mpf(float(t)) for t in rng.random(4)*.98+.01]; be = 1-al; x = 1-w; R = s*x; P = w+al*R; S = w+R; T = al+be*w
        tau = al*(kk(P)/kk(S)+th*(1-kk(P)/kk(S))); eta = (al-tau)/(al*be); a = tau*kd(S); b = kd(P)
        twC = 2*w*be**2*kd(T)+tau*kk(S)-kk(P)+be*kk(T); lhs = twC*(a-al**2*b)-2*w*be**2*a*b
        dl = 1-s; tr = 1-be*eta; er = eta-(1-hh(P)/hh(S))/be; c = dl*er/tr; e = al*c; E = (tr*kk(S)-kk(P))/be; kap_ = lambda u: (kk(u)-1)/u
        U = (1-e)*(kap_(T)+E)-s*kap_(P)-c*(1/x-kk(P)); pi = be+al*dl
        w2 = max(w2, abs(lhs/(al*be**2*a/pi*U)-1)); m3 = min(m3, float(al*(kap_(T)+E)+1/x-kk(P)))
    ok = bad == 0 and w1 < 1e-12 and w2 < 1e-30 and m3 >= 0
    return ok, "%d enclosure tests, %d misses. entropy formula error %.1e. determinant identity error %.1e" % (n, bad, w1, float(w2))

def lp_test():
    # Best ensemble with any number of states from a grid of the disc y=0, by linear programming on output matrices.
    # The disc is enough: a state with transverse part (x,y) of length r can be replaced by a mixture of (r,0) and (-r,0) with mean x.
    from scipy.optimize import linprog
    g = np.r_[np.linspace(0, .9, 19), .93, .96, .98, .99, .997, 1.0]; th = np.linspace(0, 2*math.pi, 49)[:-1]; nav = 0; hi = 0; lo = 9
    for p in (.1085, .110, .112, .114, .116, .118, .120, .1212):
        q = 3*p; v, s = value(p, q); G = np.unique(np.r_[g, s])
        V = np.array([(0., 0., 0.)]+[(r*math.cos(t), 0., r*math.sin(t)) for r in G[1:] for t in th]); F = np.array([fdiff(bloch(u), p, q) for u in V])
        for r0, z0 in [(0, 0), (0, .1), (0, .3), (0, .6), (0, .9), (.05, .05), (.2, 0), (.2, .3), (.5, 0), (.5, .5), (.1, .8), (.8, .1)]:
            S = linprog(F, A_eq=np.array([np.ones(len(V)), V[:, 0], V[:, 2]]), b_eq=[1, r0, z0], bounds=(0, None), method='highs')
            if S.status != 0: raise RuntimeError('LP failed')
            gap = (fdiff(bloch((r0, 0, z0)), p, q)-S.fun)/v; nav += 1; hi = max(hi, gap)
            if r0 == z0 == 0: lo = min(lo, gap)
    return nav, hi, lo

# ================================================================= claim 6 : independent test of the theorem, slice numbers, controls
def claim6():
    from scipy.optimize import minimize, brentq
    T = time.time(); rng = np.random.default_rng(7)
    A = lambda s: math.atanh(s)/s
    pj = brentq(lambda p: 3*p/(1-3*p)-(1-4*p*(1-p)*A(1-2*p)), .05, .12); pg = brentq(lambda p: 3*p-(1-2*p)**2/(1+(1-2*p)**2), .05, .16)
    pts = [(p, 3*p) for p in (.02, .09, .1085, .110, .112, .114, .116, .118, .1195, .1205, .121, .13, 1/6)]+[(.01, .47), (.03, .41), (.2, .24), (.2, .255), (.3, .125), (.4, .034), (.46, .005)]
    worst = -1; att = 0; ctrl = 0
    for p, q in pts:
        v, s = value(p, q); att = max(att, abs(fdiff(bloch((0, 0, 0)), p, q)-.5*fdiff(bloch((s, 0, 0)), p, q)-.5*fdiff(bloch((-s, 0, 0)), p, q)-v))
        def J(t, n):
            t = t.reshape(n, 4); w = np.exp(t[:, 3]-t[:, 3].max()); w /= w.sum(); nr = np.linalg.norm(t[:, :3], axis=1)
            V = t[:, :3]*(np.tanh(nr)/np.maximum(nr, 1e-12))[:, None]; return fdiff(bloch(w@V), p, q)-sum(w[i]*fdiff(bloch(V[i]), p, q) for i in range(n))
        best = -1
        for n in (2, 2, 3, 3, 4):
            x0 = rng.normal(size=4*n)*np.tile([1, 1, 1, .3], n)
            for _ in range(20):
                y = rng.normal(size=4*n)*np.tile([1.5, 1.5, 1.5, .5], n); x0 = y if J(y, n) > J(x0, n) else x0
            r = minimize(lambda t: -J(t, n), x0, method='BFGS', options=dict(maxiter=60)); best = max(best, -r.fun)
        worst = max(worst, best-v); ctrl += best > .99*v+1e-7
    nav, lhi, llo = lp_test()                       # llo > .99 is the control: the value lowered by 1 percent is beaten
    # negative control: with Delta_0/eta replaced by 0.6 times itself the region is too large and the cover must not close
    global TSCALE
    TSCALE = 0.6; tot, b = cover(3, np.array([.25, .3125]), np.array([.25, .26]), np.array([.05, .5]), np.arange(9)/8., cap=30000); TSCALE = 1.0
    tot2, b2 = cover(3, np.array([.25, .3125]), np.array([.25, .26]), np.array([.05, .5]), np.arange(9)/8., cap=30000)
    ok = lhi < 1+1e-7 and llo > .99 and worst < 1e-9 and att < 1e-12 and ctrl > 0 and b.shape[1] > 0 and b2.shape[1] == 0 and abs(pj-.10819225) < 1e-8 and abs(pg-.12145073) < 1e-8
    return ok, ("p_j=%.8f p_g=%.8f. optimised ensembles exceed the formula by at most %.1e. value attained within %.1e. controls: value*0.99 beaten at %d of %d points, cover with a wrong region leaves %d boxes (right region %d). linear programming over grid ensembles with any number of states, %d averages at 8 p in the strip: largest ratio to the formula %.9f, smallest at the centre %.9f. %.0f s"
                % (pj, pg, worst, att, ctrl, len(pts), b.shape[1], b2.shape[1], nav, lhi, llo, time.time()-T))

TEXT = {1: 'formulas, determinant identity and interval enclosures', 2: 'off-axis inequality on R>=R*, K(S)>=Delta0/eta (interval cover)',
        3: 'boundary inequality at R=R* (interval cover)', 4: 'on-axis tangent certificate (interval cover)',
        5: 'the ends eta<=0.002 and eta>=4', 6: 'theorem against direct optimisation, slice constants, negative controls'}
if __name__ == '__main__':
    todo = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5, 6]; good = True; T = time.time()
    fn = {1: claim1, 2: lambda: claim23(2), 3: lambda: claim23(3), 4: claim4, 5: claim5, 6: claim6}
    for c in todo:
        try: ok, msg = fn[c]()
        except Exception as ex: ok, msg = False, repr(ex)
        good &= bool(ok); print("CLAIM %d: %s  %s. %s" % (c, 'PASS' if ok else 'FAIL', TEXT[c], msg), flush=True)
    print("total %.0f s, %s" % (time.time()-T, 'all requested claims pass' if good else 'SOME CLAIM FAILED')); sys.exit(0 if good else 1)
