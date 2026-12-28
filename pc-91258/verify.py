#!/usr/bin/env python3
"""Checker for: a centrally symmetric magnetic billiard table (R > max rho) that carries invariant circles of
four-periodic states of both rotation numbers 1/4 and 3/4 is a circle.

Run:  python3 -I verify.py            checks certificate.npz, one core, needs numpy and mpmath
      python3 -I verify.py --jobs 8   the same check, spread over processes
      python3 -I verify.py --search   first finds the certificate again (overwrites certificate.npz), then checks it

The certificate holds the bisection trees and the auxiliary choices (varpi, X1, theta). The check rebuilds the boxes from the
cells in this file, tests every box that is declared accepted, and searches nothing. A wrong certificate can only make it fail.
Decimal constants such as 0.54 mean the nearest binary double. Both sides of a border use the same double.

Notation follows proof.md.  Everything called a cover is a branch and bound proof in outward rounded interval
arithmetic: a box is accepted only when the interval bound proves the stated inequality for all its points.
Floating point guesses (class V) choose auxiliary points in the search and start the Newton enclosure.  They are never trusted."""
import os, sys, time
from fractions import Fraction as Fr
from types import SimpleNamespace as NS
import numpy as np
np.seterr(all='ignore')
# ------------------------------------------------------------------ outward rounded interval arithmetic
EPS, TINY = 3e-16, 1e-300
def dn(x): return x - (np.abs(x)*EPS + TINY)
def up(x): return x + (np.abs(x)*EPS + TINY)
def fix(lo, hi): return np.where(np.isnan(lo), -np.inf, lo), np.where(np.isnan(hi), np.inf, hi)
def imul(al, ah, bl, bh):
    a, b, c, d = al*bl, al*bh, ah*bl, ah*bh
    return fix(dn(np.minimum(np.minimum(a, b), np.minimum(c, d))), up(np.maximum(np.maximum(a, b), np.maximum(c, d))))
class J:
    """row 0: interval value.  rows 1..m: intervals for the partial derivatives.  columns: boxes"""
    __slots__ = ('l', 'h')
    def __init__(s, l, h): s.l, s.h = l, h
    @staticmethod
    def var(lo, hi, i, m):
        l = np.zeros((m+1, len(lo))); h = l.copy(); l[0], h[0] = lo, hi
        if m: l[i+1] = h[i+1] = 1
        return J(l, h)
    def const(s, lo, hi=None):
        l = np.zeros_like(s.l); h = np.zeros_like(s.l); l[0] = lo; h[0] = lo if hi is None else hi; return J(l, h)
    def __add__(s, o):
        if isinstance(o, J): return J(*fix(dn(s.l+o.l), up(s.h+o.h)))
        l, h = s.l.copy(), s.h.copy(); l[0] = dn(l[0]+o); h[0] = up(h[0]+o); return J(l, h)
    __radd__ = __add__
    def __neg__(s): return J(-s.h, -s.l)
    def __sub__(s, o): return s + (-o)
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        if not isinstance(o, J):
            a, b = s.l*o, s.h*o; return J(*fix(dn(np.minimum(a, b)), up(np.maximum(a, b))))
        l, h = imul(s.l[:1], s.h[:1], o.l, o.h)
        if len(l) > 1:
            l2, h2 = imul(s.l[1:], s.h[1:], o.l[:1], o.h[:1]); l[1:] = dn(l[1:]+l2); h[1:] = up(h[1:]+h2); l, h = fix(l, h)
        return J(l, h)
    __rmul__ = __mul__
    def chain(s, vl, vh, dl, dh):
        """compose with a function whose value lies in [vl,vh] and whose derivative lies in [dl,dh]"""
        l, h = np.empty_like(s.l), np.empty_like(s.l); l[0], h[0] = fix(vl, vh)
        if len(l) > 1: dl, dh = fix(dl, dh); l[1:], h[1:] = imul(s.l[1:], s.h[1:], dl[None], dh[None])
        return J(l, h)
    def inv(s):
        a, b = s.l[0], s.h[0]; ok = (a > 0) | (b < 0)
        vl, vh = np.where(ok, dn(1/b), -np.inf), np.where(ok, up(1/a), np.inf)
        ql, qh = imul(vl, vh, vl, vh); ql = np.where(ok, np.maximum(ql, 0), 0); return s.chain(vl, vh, -qh, -ql)
    def __truediv__(s, o): return s*(o.inv() if isinstance(o, J) else s.const(float(o)).inv())
    def __rtruediv__(s, o): return s.inv()*o
    def sq(s):
        a, b = s.l[0], s.h[0]; m = np.maximum(np.abs(a), np.abs(b)); z = np.where((a <= 0) & (b >= 0), 0, np.minimum(np.abs(a), np.abs(b)))
        return s.chain(np.maximum(dn(z*z), 0), up(m*m), 2*a, 2*b)
    def sqrt(s):
        """square root of max(value,0). if the interval reaches 0 or below, the derivative enclosure is [0,inf]: it contains the
        derivative 0 of the clipped part, and the infinite end switches the mean value bound off (mvf then uses the natural bound)"""
        a, b = np.maximum(s.l[0], 0), np.maximum(s.h[0], 0); vl, vh = np.maximum(dn(np.sqrt(a)), 0), up(np.sqrt(b))
        return s.chain(vl, vh, np.where(s.l[0] > 0, np.maximum(dn(.5/vh), 0), 0), np.where((s.l[0] > 0) & (vl > 0), up(.5/vl), np.inf))
    def pos(s):
        """max(value,0) with a generalised gradient"""
        l, h = s.l.copy(), s.h.copy(); neg = s.h[0] <= 0; mix = (s.l[0] < 0) & ~neg
        if len(l) > 1:
            l[1:] = np.where(neg, 0, np.where(mix, np.minimum(l[1:], 0), l[1:])); h[1:] = np.where(neg, 0, np.where(mix, np.maximum(h[1:], 0), h[1:]))
        l[0] = np.maximum(l[0], 0); h[0] = np.maximum(h[0], 0); return J(l, h)
class V(np.ndarray):
    """plain floating point arrays with the same method names, used for guesses only"""
    def sq(s): return s*s
    def sqrt(s): return np.sqrt(np.maximum(s, 0))
    def pos(s): return np.maximum(s, 0)
    def const(s, x): return (np.zeros(s.shape)+x).view(V)
class One:
    """the constant 1 as scale factor (regions without rescaling)"""
    def __mul__(s, o): return o
    def sq(s): return s
ONE = One()
SLACK = 0.          # the search asks for 1e-12 more than needed. the check of the certificate uses 0
def series(z, co, rlo, rhi):
    """z in [0,1.2]: co[0]-co[1] z+co[2] z^2-..., each 1/co an integer, tail coefficient in [rlo,rhi]"""
    r = J(np.full_like(z.l, dn(rlo)), np.full_like(z.l, up(rhi)))
    for n in co[::-1]: v = 1./n; r = J(np.full_like(z.l, dn(v)), np.full_like(z.l, up(v))) - z*r
    return r
def ser3(z, co, dco, rem, drem):
    """value and derivative of an alternating series in z=max(z,0). boxes reaching beyond 1.2 are marked invalid"""
    zz = J(np.maximum(z.l[:1], 0), np.maximum(z.h[:1], 0)); bad = ~(z.h[0] <= 1.2)
    v, d = series(zz, co, 0., rem), -series(zz, dco, 0., drem); r = [v.l[0], v.h[0], d.l[0], d.h[0]]
    for i in range(4): r[i] = np.where(bad, -np.inf if i % 2 == 0 else np.inf, r[i])
    return z.chain(*r)
def cossinc(z):
    """cos(sqrt z) and sin(sqrt z)/sqrt z"""
    if isinstance(z, V): m = np.sqrt(np.maximum(z, 0)); return np.cos(m), np.sinc(m/np.pi).view(V)
    c = ser3(z, (1, 2, 24, 720, 40320), (2, 12, 240, 10080), 1/3628800, 1/725760)
    s = ser3(z, (1, 6, 120, 5040, 362880), (6, 60, 1680, 90720), 1/39916800, 1/7983360)
    return c, s
def s3f(z):
    """(1-sin(sqrt z)/sqrt z)/z"""
    if isinstance(z, V): m = np.sqrt(np.maximum(z, 1e-6)); return ((1-np.sinc(m/np.pi))/(m*m)).view(V)
    return ser3(z, (6, 120, 5040, 362880), (120, 2520, 120960), 1/39916800, 1/9979200)
def absmax(f): return np.maximum(np.abs(f.l[1:]), np.abs(f.h[1:]))
def mvf(f, m, rad):
    """lower bound over the box: natural bound or mean value form (value at centre minus sum |derivative|*radius)"""
    s = m.l[0].copy(); g = absmax(f)
    for i, r in enumerate(rad): s = dn(s - up(g[i]*r))
    return np.maximum(f.l[0], np.where(np.isnan(s), -np.inf, s))
def mvfu(f, m, rad): return -mvf(-f, -m, rad)
# ------------------------------------------------------------------ parameters (m0, kappa)
def build(sg, snh, c, sc, Kh, lamh, omh, kh, fr, sn2):
    sg2 = sg.sq(); lam = sg2*lamh; ka = 1-lam; K = sg2*Kh; d = ka*c
    return NS(sg=sg, sg2=sg2, snh=snh, snh2=snh.sq(), sn2=sn2, c=c, sc=sc, Kh=Kh, K=K, lamh=lamh, lam=lam, ka=ka, d=d, omh=omh, kh=kh, k2h=omh*(1+d), fr=fr)
def base(vs, ch):
    """A: (sn,kappa).  B: (sqrt c,kappa).  P: sqrt c=r b, 1-kappa=r^2(1-b^2)."""
    a, b = vs[0], vs[1]
    if ch == 'A': snh = a; sn2 = a.sq(); lam = 1-b; c = (1-sn2).sqrt(); sc = c.sqrt(); K = sn2/(1+c)
    else:
        sc = a if ch == 'B' else a*b; lam = 1-b if ch == 'B' else a.sq()*((1-b)*(1+b))
        c = sc.sq(); sn2 = (1-c)*(1+c); snh = sn2.sqrt(); K = 1-c
    ka = 1-lam; om = lam+ka*K; k = (om*(1+ka*c)).sqrt()
    return build(ONE, snh, c, sc, K, lam, om, k, snh*(1+ka)/(k+snh), sn2)
def sbase(sg, rh, b):
    """corner: r=sg*rh, sn=r b, 1-kappa=r^2(1-b^2)/2. hatted quantities are divided by sg or sg^2"""
    snh = rh*b; snh2 = snh.sq(); sn2 = sg.sq()*snh2; c = (1-sn2).sqrt(); lamh = rh.sq()*((1-b)*(1+b))*.5; ka = 1-sg.sq()*lamh
    om1 = ((1-b)*(1+b))*.5+ka*b.sq()/(1+c); kh1 = (om1*(1+ka*c)).sqrt()
    return build(sg, snh, c, c.sqrt(), snh2/(1+c), lamh, rh.sq()*om1, rh*kh1, b*(1+ka)/(kh1+b), sn2)
# ------------------------------------------------------------------ plus contacts (Lemma 5 of proof.md)
def prep(b, X, w, a2h):
    """a2h=(1-2w)/sg^2"""
    q = (1-X)*(1+X); iX = 1/((1-X)+b.lam*X); N = w*iX; kdq = b.ka*b.d*q
    return NS(X=X, q=q, iX=iX, N=N, kdq=kdq, w=w, a2h=a2h, g=1-b.K*(kdq*N), T0=a2h-b.Kh-2*w*(b.ka*X*b.snh2*iX))
def phi(M, b, p):
    rho = p.kdq*(b.sg2*M)/(1+b.c); m2 = b.sn2*rho.sq(); C1, S1 = cossinc(m2); C2, S2 = cossinc(m2*.25)
    smr = C1+b.c*rho*S1; DD = (C2+(b.c*rho*S2)*.5)*S2; DS = (b.c*C2-(b.sn2*rho*S2)*.5)*S2
    MD = M*DD; df = (1+p.g)*MD-b.Kh*p.N; Sig = b.c*p.N+p.g*(b.sg2*MD); su = 2*Sig-b.sg2*df
    T = p.T0+2*MD*(1+p.g*b.d*p.X)-p.kdq*df*su; Tp = T.pos(); D = (b.k2h+p.kdq*Tp).sqrt()
    return (p.N*b.snh2*smr-Tp*(b.snh/(D+b.kh)))/(1+DS), NS(smr=smr, MD=MD, Sig=Sig, T=T, D=D, GK=1-p.kdq*(p.N-b.sg2*MD))
def guess(b, p, phi=phi):
    """floating point root of M=phi(M) by bracketed Newton steps"""
    f = lambda M: np.asarray(M-phi(M.view(V), b, p)[0]); M = np.zeros(np.broadcast(p.N, b.c).shape); lo, hi = M-np.inf, M+np.inf
    for _ in range(15):
        e = 1e-7*(1+np.abs(M)); v = f(M); lo = np.where(v <= 0, M, lo); hi = np.where(v >= 0, M, hi); new = M-v/((f(M+e)-v)/e)
        bad = ~((new >= lo) & (new <= hi) & np.isfinite(new)); mid = .5*(lo+hi); mid = np.where(np.isfinite(mid), mid, np.where(np.isfinite(hi), hi-1, lo+1)); M = np.where(v == 0, M, np.where(bad, mid, new))
    return M
def sub(ns, f): return NS(**{k: f(v) if isinstance(v, J) else v for k, v in ns.__dict__.items()})
def solve(b, p, pad, M0, phi=phi):
    """interval Newton enclosure of the root of M=phi(M), with implicit derivatives. ok: existence and uniqueness in the enclosure"""
    m = len(b.c.l)-1; l, h = M0-pad, M0+pad; ok = np.zeros(len(M0), bool); z = np.zeros_like(b.c.l[:1])
    v0 = lambda x: J(x.l[:1], x.h[:1]); ext = lambda x: J(np.vstack([x.l, z]), np.vstack([x.h, z]))
    b0, p0 = sub(b, v0), sub(p, v0); b1, p1 = sub(b0, ext), sub(p0, ext)
    for it in range(4):
        mc = .5*(l+h); f0, _ = phi(J(mc[None], mc[None]), b0, p0); f1, _ = phi(J.var(l, h, 0, 1), b1, p1)
        den = J(dn(1-f1.h[1:]), up(1-f1.l[1:])); pos = den.l[0] > 0
        nw = J(dn(f0.l-mc), up(f0.h-mc))/den+mc; nl, nh = nw.l[0], nw.h[0]; ok |= pos & (nl > l) & (nh < h); fin = np.isfinite(nl) & np.isfinite(nh)
        l = np.where(ok, np.maximum(l, nl), np.where(fin, np.minimum(nl, mc-pad)-.2*pad, l-pad)); h = np.where(ok, np.minimum(h, nh), np.where(fin, np.maximum(nh, mc+pad)+.2*pad, h+pad))
    l, h = np.where(ok, l, -np.inf), np.where(ok, h, np.inf)
    if m == 0: return J(l[None], h[None]), ok
    f, _ = phi(J.var(l, h, m, m+1), sub(b, ext), sub(p, ext)); den = J(dn(1-f.h[-1:]), up(1-f.l[-1:])); ok = ok & (den.l[0] > 0); iv = den.inv()
    gl, gh = imul(f.l[1:-1], f.h[1:-1], iv.l, iv.h); return J(np.vstack([l[None], gl]), np.vstack([h[None], gh])), ok
def contact(b, X, w, a2h, pad, M0):
    p = prep(b, X, w, a2h); M, ok = solve(b, p, pad, M0); _, f = phi(M, b, p); f.__dict__.update(p.__dict__); f.M = M
    return f, ok & (f.GK.l[0] > 0) & (f.smr.l[0] > 0)          # G>0 and sin m>0: the root is the geometric one
# ------------------------------------------------------------------ two step inequality (Lemmas 8 and 9)
def tail(b, w):
    """right Riemann sum of the integral in Lemma 8, and sin m / sn - like factor"""
    cw = b.c*w; Kw = b.K*w; cc = b.c*cw/(1+b.c); A = 0
    for t in (.25, .5, .75, 1.): A = ((1-Kw*t)/(1+cc*t)).sqrt()+A
    return cw, A*.25, b.snh*(1+cc).sqrt()
def step1(b, rh, X1, s1):
    """pair (maximum, point X1) with D'/K=sg*Dh. returns b1, b2, lamh+c omega, Dh, omega.  s1=sin(theta)/sg"""
    o = b.c.const(1.); eta, eta1 = o*(.5*(1+X1)), o*(.5*(1-X1)); Dh = ((1+b.d)*(b.sg2*b.omh+2*b.d*eta)).sqrt()*s1
    e1 = b.d*eta1; Gm = (e1.sq()+b.sg2*Dh.sq()).sqrt(); ke = b.ka*eta; ke1 = eta1+b.lam*eta; KG = b.K*Gm
    g = (KG+(KG.sq()+4*b.c*(1-b.K*ke)).sqrt())*.5; cm = (1-b.K*ke)/g
    wh = (1+cm)*(Dh.sq()-(b.omh-ke*b.Kh)*(e1+ke1))/((Gm+ke1)*(1+b.c/g)*g); cw, A, smh = tail(b, b.sg2*wh)
    Q = (2*ke1-b.lam+cw)/(Dh+Gm*smh); return b.fr-b.snh*Q, wh*(A-b.snh*Q), b.lamh+b.c*wh, Dh, wh
def step2(b, rh, f, th, sw, cs):
    """pair (maximum, plus partner of X1). value multiplied by sg^-1. cs=(cos theta, sin(theta)/sg). sw=sqrt(w)"""
    eta = (1-f.X)*.5+b.ka*f.q*f.Sig; s3 = b.Kh*f.N-f.g*f.MD; a1 = b.lamh*f.iX
    e1h = (1+f.X)*.5*(a1+f.a2h-b.sg2*(a1*f.a2h))+b.ka*f.q*s3                 # (1-eta)/sg^2
    ph = b.ka*f.q.sqrt()*f.smr*sw*b.sc*((1+b.c)*(1+f.g)*f.iX).sqrt()         # A.B/K
    Dh = ((1+b.d)/(1+b.d*f.X)).sqrt()*(f.D*cs[0]-ph*cs[1])
    sg, sg2 = b.sg, b.sg2; de = b.d*e1h; k1 = e1h+b.lamh*eta; Gh = ((sg*de).sq()+Dh.sq()).sqrt(); ke = b.ka*eta; KG = b.K*(sg*Gh)
    g = (KG+(KG.sq()+4*b.c*(1-b.K*ke)).sqrt())*.5; cm = (1-b.K*ke)/g
    w1 = (1+cm)*(Dh.sq()-sg2*((b.omh-ke*b.Kh)*(de+k1)))/((Gh+sg*k1)*(1+b.c/g)*g); cw, A, smh = tail(b, sg*w1)
    Q = (sg2*(2*k1-b.lamh)+sg*(b.c*w1))/(Dh+sg*(Gh*smh)); return b.fr-b.snh*Q, w1*(A-b.snh*Q), sg*b.lamh+b.c*w1, Dh, w1
def val(b, r, second): return (b.sg*(b.lamh*r[0]) if second else b.lamh*r[0])+b.c*r[1]
def good(b, bm, r, rm, rad, second):
    v = mvf(val(b, r, second), val(bm, rm, second), rad) > SLACK
    v |= (mvf(r[0], rm[0], rad) > SLACK) & (mvf(r[1], rm[1], rad) > SLACK)
    mono = (mvf(r[2], rm[2], rad) >= 0) | (mvf(r[4], rm[4], rad) >= 0)          # lam+c omega>=0, implied by omega>=0
    return v & mono & (mvf(r[3], rm[3], rad) > SLACK)
def trig(half, like):
    """cos and sin of 2*half, half an array of floats in [0,1]"""
    c, s = cossinc(like.const(half).sq()); s = s*like.const(half); return c.sq()-s.sq(), 2*(s*c)
# ------------------------------------------------------------------ region F: comparison with the ellipse (Lemma 10)
def ellipse(b, f, z, om):
    """returns the normalised F_-(x',y,D1)-C_- (lower bound after subtracting cub), D1>0, sin m' >= x', sin m' >= y"""
    c, sn, K, ka, d, k, X, q = b.c, b.snh, b.K, b.ka, b.d, b.kh, f.X, f.q; kk = ka.sq(); iD = 1/(1+d*X)
    h = 1/(ka*(1+X)+om); kh = ka*h; ct2 = 1/(1+kh.sq()*q); h1 = h*(1-X*kh)*ct2; sh = h1+f.Sig; r = h1-f.Sig
    chi = f.smr*z*b.sc*((1+c)*(1+f.g)*f.iX).sqrt(); P = (chi+h*(f.kdq*chi+k*f.D)*iD).sq()*ct2
    G = ((1+f.kdq*sh).sq()-kk*q*P).sqrt(); gam = (2*c*sh+kk*c.sq()*q*sh.sq()-P)/(G+1); e1 = 2*X*ka*r+kk*q*r.sq()-1
    D1 = (G.sq()-d.sq()*(1+q*e1)).sqrt()
    R = (e1*(1+k)-kk*gam-kk*(gam*(G+1)-c.sq()*e1)/(D1+k))/((G+D1)*(1+k))
    j = (K.sq()*G.sq()+4*c*(1-K*kk*q*sh)).sqrt(); nt = (gam+(K*gam*(G+1)-4*c*sh)/(j+1+c))*-.5
    g1 = 1-K*kk*q*nt; L = (sh-nt)/g1; ccm = 2*c-c*K*kk*q*L; sr = (1+c*kk*q*L*ccm/(1+c)).sqrt(); Ls = L*2/(1+sr)
    v = gam/(1+sn)+sn*R+sh-(g1+c)*kk*q*Ls.sq()/(2*(1+c))
    Ln = np.maximum(-Ls.l[0], 0); cub = up(up(up(up(.16667*c.h[0]*K.h[0]*1.00001)*up(kk.h[0]*kk.h[0])*up(q.h[0]*q.h[0]))*up(up(Ln*Ln)*Ln)*1.00001)/dn(1+c.l[0]))
    side = f.D*(1+f.kdq*h*iD)-kk*q*h*(k*chi*iD); uni = kk*q*L*ccm
    return v, cub, side, (1-ka*(X+2*ka*q*h1))+uni, (1-ka*(2*ka*q*f.Sig-X))+uni
OMS = (0., .03, .08, .15, .25, .35, .5, .7, 1., 1.4, 2.)
def fl(x): return np.asarray(x, float).view(V)
def evalF(vs, ch, om, pad, M0):
    b = base(vs, ch); w = vs[3].sq(); f, ok = contact(b, vs[2], w, 1-2*w, pad, M0); return ellipse(b, f, vs[3], om), f.T, ok
def testF(lo, hi, C, rad, ch, tag=None):
    """tag: index into OMS of the auxiliary point of each box, taken from the certificate or chosen here in search mode"""
    n, D = lo.shape[1], 4; vc = [fl(x) for x in C]; b = base(vc, ch); w = vc[3].sq(); p = prep(b, vc[2], w, 1-2*w); M0 = guess(b, p); _, f = phi(M0.view(V), b, p); f.__dict__.update(p.__dict__)
    if tag is None: tag, best, todo = np.zeros(n, int), np.full(n, -np.inf), OMS
    else: todo = ()
    for io, o in enumerate(todo):
        vsx = np.asarray(ellipse_f(b, f, vc[3], o)); vsx = np.where(np.isfinite(vsx), vsx, -np.inf); hh = 1/(C[1]*(1+C[2])+o); vsx = np.where(vsx > 0, vsx/(1+hh)**4, vsx)
        tag = np.where(vsx > best, io, tag); best = np.maximum(best, vsx)
    om = np.array(OMS)[tag]; v, T, ok = evalF([J.var(lo[i], hi[i], i, D) for i in range(D)], ch, om, .01+1.5*(hi-lo).max(0), M0)
    vm, Tm, okm = evalF([J.var(C[i], C[i], i, 0) for i in range(D)], ch, om, np.full(n, .01), M0)
    g = (dn(mvf(v[0], vm[0], rad)-v[1]) > SLACK) & (mvf(v[2], vm[2], rad) > SLACK) & (mvf(v[3], vm[3], rad) >= 0) & (mvf(v[4], vm[4], rad) >= 0)
    return ok & okm & (g | (mvfu(T, Tm, rad) < -SLACK)), np.where(ok[None], absmax(v[0])*np.array(rad), np.nan), tag
def ellipse_f(b, f, z, om):
    """floating point value of the first component of ellipse()"""
    c, sn, K, ka, d, k, X, q = b.c, b.snh, b.K, b.ka, b.d, b.kh, f.X, f.q; kk = ka*ka; iD = 1/(1+d*X)
    h = 1/(ka*(1+X)+om); kh = ka*h; ct2 = 1/(1+kh*kh*q); h1 = h*(1-X*kh)*ct2; sh = h1+f.Sig; r = h1-f.Sig
    chi = f.smr*z*b.sc*np.sqrt((1+c)*(1+f.g)*f.iX); P = (chi+h*(f.kdq*chi+k*f.D)*iD)**2*ct2
    G = np.sqrt((1+f.kdq*sh)**2-kk*q*P); gam = (2*c*sh+kk*c*c*q*sh*sh-P)/(G+1); e1 = 2*X*ka*r+kk*q*r*r-1; D1 = np.sqrt(G*G-d*d*(1+q*e1))
    R = (e1*(1+k)-kk*gam-kk*(gam*(G+1)-c*c*e1)/(D1+k))/((G+D1)*(1+k)); j = np.sqrt(K*K*G*G+4*c*(1-K*kk*q*sh)); nt = -(gam+(K*gam*(G+1)-4*c*sh)/(j+1+c))*.5
    L = (sh-nt)/(1-K*kk*q*nt); return gam/(1+sn)+sn*R+sh-kk*q*L*L/2
class Book:
    """part of the certificate that belongs to one group of cells: arrays that are written by the search and read by the check"""
    def __init__(s, data=None): s.data, s.pos, s.out = data, {}, {}
    def read(s, key, n):
        p = s.pos.get(key, 0); s.pos[key] = p+n; a = s.data[key][p:p+n] if key in s.data else np.zeros(0)
        if len(a) != n: raise ValueError('certificate too short')
        return a
    def write(s, key, a): s.out.setdefault(key, []).append(a)
    def done(s): return all(s.pos.get(k, 0) == len(a) for k, a in s.data.items())
    def arrays(s): return {k: np.concatenate(a) for k, a in s.out.items()}
def bisect(lo, hi, C, axis):
    """halve every box along its axis, both halves are kept"""
    k = np.arange(lo.shape[1]); l2, h1 = lo.copy(), hi.copy(); h1[axis, k] = C[axis, k]; l2[axis, k] = C[axis, k]; return np.hstack([lo, l2]), np.hstack([h1, hi])
def radii(lo, hi, C): return [up(np.maximum(hi[i]-C[i], C[i]-lo[i])) for i in range(len(lo))]
def cover(lo, hi, test, limit, scale=(1, 1, .5, 1), chunk=6000, keep=None, book=None):
    """level by level bisection of the boxes [lo,hi]. code of a box: axis (0 to 3) = bisected, 4+tag = accepted by test().
    With a certificate in book the codes are read, and test() is run on each box that is declared accepted. Nothing is searched.
    Without one, test() is run on every box and the codes are found and recorded. returns (boxes tested, all accepted)"""
    lo, hi = np.array(lo, float), np.array(hi, float); lo, hi = lo.reshape(len(lo), -1), hi.reshape(len(hi), -1); D = len(lo); tot = 0; sc = np.array(scale[:D])[:, None]; check = book is not None and book.data is not None
    while True:
        if keep is not None: s = keep(lo, hi); lo, hi = lo[:, s], hi[:, s]
        n = lo.shape[1]
        if n == 0: return tot, (book.done() if check else True)
        C = .5*(lo+hi)
        if check:
            code = book.read('code', n).astype(int); leaf = np.nonzero(code >= 4)[0]
            if (code[code < 4] >= D).any(): return tot, False
        else: code, leaf = np.zeros(n, int), np.arange(n)
        for a in range(0, len(leaf), chunk):
            i = leaf[a:a+chunk]; l, h, m = lo[:, i], hi[:, i], C[:, i]; tot += len(i); ok, inf, tag = test(l, h, m, radii(l, h, m), tag=code[i]-4 if check else None)
            if check:
                if not ok.all(): return tot, False
                continue
            wd = (h-l)*sc; inf = np.where(np.isfinite(inf).all(0)[None], inf, wd); inf = np.where((h-l) < (h-l).max(0)/64, 0, inf); code[i] = np.where(ok, 4+np.asarray(tag), inf.argmax(0))
            if tot > limit: return tot, False
        if book is not None and not check: book.write('code', code.astype(np.uint8))
        s = code < 4; lo, hi = bisect(lo[:, s], hi[:, s], C[:, s], code[s])
# ------------------------------------------------------------------ region K: two steps through an intermediate point
THR = np.concatenate([np.linspace(.15, .75, 31), np.linspace(.8, 1.3, 11)]); XS = (0., .25, .5, .75)
def choose(C, ch):
    """floating point choice of X1 and theta (stored as theta/2)"""
    b = base([fl(x) for x in C], ch); n = C.shape[1]; k = b.kh; bv, bx, bt = np.full(n, -9.), np.zeros(n), np.full(n, .1)
    w = np.concatenate([np.linspace(0, .35, 5)[:, None]*np.ones(n), np.maximum(.5-(np.asarray(k)*np.linspace(0, 4, 26)[:, None])**2, 0)]).view(V)
    for X1 in XS:
        X = w.const(X1); p = prep(b, X, w, 1-2*w); M = guess(b, p).view(V); _, f = phi(M, b, p); f.__dict__.update(p.__dict__); sw = np.sqrt(w)
        for t0 in THR:
            th = t0*k; r1 = step1(b, None, X1, np.sin(th)); r2 = step2(b, None, f, th, sw, (np.cos(th), np.sin(th)))
            v2 = np.where(f.T < -1e-9, 9., np.where((r2[3] <= 0) | (r2[2] < 0) | ~np.isfinite(r2[1]), -9., val(b, r2, True))).min(0)
            v = np.where((r1[2] < 0) | ~np.isfinite(r1[1]), -9., np.minimum(val(b, r1, False), v2/1.5)); u = v > bv
            bx, bt, bv = np.where(u, X1, bx), np.where(u, .5*np.asarray(th), bt), np.maximum(bv, v)
    return bx, bt
WTOP = .54
def wv(v, kd):
    """contact variable: w=v, or w=1/2-v^2. returns w and 1-2w"""
    s = v.sq(); pk = lambda x, y: J(np.where(kd[None], y.l, x.l), np.where(kd[None], y.h, x.h)); return pk(v, .5-s), pk(1-2*v, 2*s)
PIECES = [(0., .25, 0), (.5, WTOP, 0), (0., 2.**-7, 1)]+[(2.**-j, 2.**(1-j), 1) for j in range(2, 8)]
R1, RP2 = .25, .0899
def skipped(lo, hi, ch):
    """boxes contained in region C (chart A) or in chart P (chart B)"""
    lam = up(1-lo[1])
    if ch == 'A': return up(up(hi[0]*hi[0])+2*lam) <= R1*R1
    if ch == 'B': return up(up(hi[0]*hi[0])+lam) <= RP2
    return np.zeros(lo.shape[1], bool)
def coverK(ch, cells_, limit, cap=60, B=400, book=None):
    """base boxes: code 0,1 = bisected along that axis, 2 = skipped (inside region C or chart P), 4+j = accepted with X1=XS[j] and the
    recorded theta/2. contact pieces of an accepted base box: 1 = accepted, 0 = bisected. The certificate is used as in cover()"""
    a = np.array(cells_, float).reshape(-1, 4).T; lo, hi = a[[0, 2]], a[[1, 3]]; tot = 0; check = book is not None and book.data is not None
    while True:
        n = lo.shape[1]
        if n == 0: return tot, (book.done() if check else True)
        C = .5*(lo+hi); code = np.zeros(n, int); sk = skipped(lo, hi, ch)
        if check:
            code = book.read('base', n).astype(int)
            if ((code == 3) | (code > 7) | ((code == 2) & ~sk)).any(): return tot, False
        else: code[sk] = 2
        todo = np.nonzero(code >= 4 if check else code != 2)[0]
        for a in range(0, len(todo), B):
            i = todo[a:a+B]
            if check: X1, th = np.array(XS)[code[i]-4], book.read('theta', len(i))
            else: X1, th = choose(C[:, i], ch)
            ok, m = base_boxes(ch, lo[:, i], hi[:, i], C[:, i], X1, th, cap, book, check); tot += m
            if check:
                if not ok.all(): return tot, False
                continue
            code[i] = np.where(ok, 4+np.searchsorted(XS, X1), ((hi-lo)[:, i]*np.array([[8. if ch == 'P' else 1.], [1.]])).argmax(0))
            if book is not None: book.write('theta', th[ok])
            if tot > limit: return tot, False
        if book is not None and not check: book.write('base', code.astype(np.uint8))
        s = code < 2; lo, hi = bisect(lo[:, s], hi[:, s], C[:, s], code[s])
def base_boxes(ch, lo, hi, C, X1, th, cap, book, check):
    n = lo.shape[1]; tot = n; rad = radii(lo, hi, C); log = []
    if not ((th > 0) & (th < .75)).all(): return np.zeros(n, bool), tot                          # 0<theta<pi/2
    b, bm = base([J.var(lo[i], hi[i], i, 2) for i in (0, 1)], ch), base([J.var(C[i], C[i], i, 0) for i in (0, 1)], ch)
    ok = good(b, bm, step1(b, None, X1, trig(th, b.c)[1]), step1(bm, None, X1, trig(th, bm.c)[1]), rad, False)
    i = np.concatenate([np.arange(n)]*len(PIECES)); zl, zh, kd = [np.repeat([p[j] for p in PIECES], n) for j in range(3)]; kd = kd.astype(bool); s = ok[i]; i, zl, zh, kd = i[s], zl[s], zh[s], kd[s]
    if check and not ok.all(): return ok, tot
    for dep in range(14):
        if len(i) == 0: break
        if dep == 13: ok[i] = False; break
        zc = .5*(zl+zh); acc = book.read('piece', len(i)) == 1 if check else np.ones(len(i), bool); g = np.zeros(len(i), bool); j_ = np.nonzero(acc)[0]; tot += len(j_)
        if len(j_): g[j_] = pieces_ok(ch, lo, hi, C, rad, X1, th, i[j_], zl[j_], zh[j_], zc[j_], kd[j_])
        if check and not g[j_].all(): return np.zeros(n, bool), tot
        log.append((i, g)); u = ~g; i, zl, zh, kd, zc = i[u], zl[u], zh[u], kd[u], zc[u]
        if not check: big = np.bincount(i, minlength=n) > cap; ok[big] = False; u = ~big[i]; i, zl, zh, kd, zc = i[u], zl[u], zh[u], kd[u], zc[u]
        i = np.concatenate([i, i]); kd = np.concatenate([kd, kd]); zl, zh = np.concatenate([zl, zc]), np.concatenate([zc, zh])
    if book is not None and not check:
        for i, g in log: book.write('piece', g[ok[i]].astype(np.uint8))
    return ok, tot
def pieces_ok(ch, lo, hi, C, rad, X1, th, i, zl, zh, zc, kd):
    r3 = [r[i] for r in rad]+[up(np.maximum(zh-zc, zc-zl))]; L, H, Z = [lo[0, i], lo[1, i], zl], [hi[0, i], hi[1, i], zh], [C[0, i], C[1, i], zc]
    bf = base([fl(Z[0]), fl(Z[1])], ch); wc = np.where(kd, .5-zc*zc, zc).view(V); M0 = guess(bf, prep(bf, fl(X1[i]), wc, 1-2*wc)); R = []
    for lo_, hi_, m, pad in ((L, H, 3, .01+np.maximum((hi-lo)[:, i].max(0), zh-zl)), (Z, Z, 0, np.full(len(i), .01))):
        v = [J.var(lo_[j], hi_[j], j, m) for j in range(3)]; bb = base(v[:2], ch); w, a2 = wv(v[2], kd); f, o = contact(bb, bb.c.const(X1[i]), w, a2, pad, M0)
        R.append((bb, step2(bb, None, f, None, w.sqrt(), trig(th[i], bb.c)), f.T, o))
    return R[0][3] & R[1][3] & (good(R[0][0], R[1][0], R[0][1], R[1][1], r3, True) | (mvfu(R[0][2], R[1][2], r3) < -SLACK))
# ------------------------------------------------------------------ region C: rescaled corner
CX1, TAU, S0, S1 = .5, .4, .5, 16.
def evalC(vs, ch, pad, C):
    o = vs[0].const(1.); mk = lambda v, one: {'C1': lambda: (v[0], one, v[1], v[2]), 'C2': lambda: (v[0], v[1], v[2], one), 'C3': lambda: (((1-v[0])*(1+v[0])).sqrt(), v[1], v[2], one), 'S1': lambda: (v[0], one, v[1], one), 'FC': lambda: (v[0], one, v[1], one*(-S0))}[ch]()
    sg, rh, bb, a2h = mk(vs, o); b = sbase(sg, rh, bb); n = len(pad); th = sg*rh*o.const(TAU); c2, s2 = cossinc((th*.5).sq()); cs = (c2.sq()-(th*.5*s2).sq(), rh*o.const(TAU)*(s2*c2))
    if ch == 'S1': return b, step1(b, None, CX1, cs[1]), None, np.ones(n, bool)
    vf = [fl(x) for x in C]; sgf, rhf, bf_, af = mk(vf, vf[0].const(1.)); bf = sbase(sgf, rhf, bf_); wf = (1-sgf.sq()*af)*.5; M0 = guess(bf, prep(bf, vf[0].const(CX1), wf, af))
    w = (1-sg.sq()*a2h)*.5; f, ok = contact(b, o.const(CX1), w, a2h, pad, M0); sw = vs[0]*o.const(.5).sqrt() if ch == 'C3' else w.sqrt(); return b, step2(b, None, f, None, sw, cs), f.T, ok
def testC(lo, hi, C, rad, ch, tag=None):
    D, n = lo.shape; b, r, T, ok = evalC([J.var(lo[i], hi[i], i, D) for i in range(D)], ch, .02+(hi-lo).max(0)*(.5 if ch == 'C1' else 1), C); bm, rm, Tm, okm = evalC([J.var(C[i], C[i], i, 0) for i in range(D)], ch, np.full(n, .01), C)
    neg = np.zeros(n, bool) if T is None else mvfu(T, Tm, rad) < -SLACK; sec = ch != 'S1'; g = neg if ch == 'FC' else neg | good(b, bm, r, rm, rad, sec); return ok & okm & g, np.where(ok[None], absmax(T if ch == 'FC' else val(b, r, sec))*np.array(rad), np.nan), 0
CELLSC = [('S1', (0, .25, 0, 1)), ('FC', (0, .25, 0, 1)), ('C1', (0, .25, 0, 1, -S0, 2)), ('C1', (0, .25, 0, 1, 2, S1)), ('C2', (0, .75, 0, .25, 0, 1)), ('C3', (0, .7, 0, .25, 0, 1))]
# ------------------------------------------------------------------ contact range: T<0 at w=0.54 (Lemma 7), the factor c divided out
def phiW(R, b, p):
    r1 = p.kq*(p.N*R)/(1+b.c); z = b.sn2*(b.c*r1).sq(); C1, S1 = cossinc(z); _, S2 = cossinc(z*.25); h = S2.sq()*.5; c = b.c
    DSc = S1-b.sn2*r1*h; z1 = b.sn2*r1.sq(); s3 = s3f(z); e = c*(r1*S1-z1*h); f = c*(r1*h-z1*s3); N = p.N      # sin m/sn=1+c e, DD=1+c f, DS=c DSc
    q1 = (DSc+c-b.sn2*(e+f+c*(e*f)))/(1+c*DSc); Q = c*(N*q1); Sig = c*N+p.g*(N*R*(1+c*f))
    return b.sn2*(1+c*e)/(1+c*DSc), NS(T=1-2*N*q1+2*b.ka*p.X*Sig-p.kq*(Sig-Q)*(Sig+Q), GK=1-p.kq*c*Q, smr=1+c*e)
def setW(c, ka, X, WT):
    N = WT/(1-ka*X); kq = ka.sq()*((1-X)*(1+X)); return NS(c=c, ka=ka, sn2=(1-c)*(1+c)), NS(N=N, X=X, kq=kq, g=1-(1-c)*(c*(kq*N)))
WFACE = .54
def testW(lo, hi, C, rad, ch, tag=None):
    n = lo.shape[1]; vf = [fl(x) for x in C]; M0 = guess(*setW(*vf, WFACE), phiW); out = []
    for l_, h_, D, pad in ((lo, hi, 3, .02+(hi-lo).max(0)), (C, C, 0, np.full(n, .01))):
        b, p = setW(*[J.var(l_[i], h_[i], i, D) for i in range(3)], WFACE); M, ok = solve(b, p, pad, M0, phiW); f = phiW(M, b, p)[1]; out.append((f.T, ok & (f.GK.l[0] > 0) & (f.smr.l[0] > 0)))
    return out[0][1] & out[1][1] & (mvfu(out[0][0], out[1][0], rad) < -SLACK), np.where(out[0][1][None], absmax(out[0][0])*np.array(rad), np.nan), 0
def keepW(lo, hi): return ~((lo[2] > 0) & (dn(lo[1]*lo[2]) > .8))
# ------------------------------------------------------------------ the region map
STR = [0, .05, .1, .15, .2, .25, .3, .35, .4, .45, .5, .55, .6, .65, .7, .75, .8, .85, .9]
def kF(s): return .8 if s < .15 else .74 if s < .25 else .66 if s < .4 else .62 if s < .55 else .6 if s < .75 else .56
FS = [(0, .05), (.05, .1), (.1, .15), (.15, .25), (.25, .4), (.4, .55), (.55, .75), (.75, .9)]
def cells():
    F, K = [], []
    for s0, s1 in FS:
        ks = [0, .4, .55]+[x for x in (.65, .7, .75) if x < kF(s0)]+[kF(s0)]; F += [('A', (s0, s1, x, y)) for x, y in zip(ks, ks[1:])]
    for s0, s1 in zip(STR, STR[1:]):
        k = kF(s0); ks = [k, .84 if k == .8 else .8, .88, .95, 1.]; K += [('A', (s0, s1, x, y)) for x, y in zip(ks, ks[1:])]
    for s0, s1 in ((0, .35), (.35, .7)): F += [('B', (s0, s1, 0, .4)), ('B', (s0, s1, .4, .56))]
    for i in range(7): K += [('B', (i/10, (i+1)/10, x, y)) for x, y in ((.56, .7), (.7, .85), (.85, 1.))]
    K += [('P', (x, y, u, v)) for x, y in ((0, .1), (.1, .2), (.2, .3)) for u, v in ((0, .5), (.5, 1.))]
    return F, K
def tiles(rects, xmax, ymin, ymax):
    """exact test that the rectangles (x0,x1,y0,y1) cover [0,xmax]x[ymin(x),ymax(x)] strip by strip"""
    xs = sorted({Fr(v) for r in rects for v in r[:2]} | {Fr(0), Fr(xmax)}); xs = [x for x in xs if x <= Fr(xmax)]
    for u, v in zip(xs, xs[1:]):
        ys = sorted((Fr(r[2]), Fr(r[3])) for r in rects if Fr(r[0]) <= u and v <= Fr(r[1])); at = Fr(ymin(float(u)))
        for y0, y1 in ys:
            if y0 <= at: at = max(at, y1)
        if at < Fr(ymax(float(u))): return False
    return True
def mapcheck():
    F, K = cells(); g = lambda L, ch: [r for c, r in L if c == ch]; one = lambda s: 1; zero = lambda s: 0
    ok = tiles(g(F, 'A')+g(K, 'A'), .9, zero, one) and tiles(g(F, 'B')+g(K, 'B'), .7, zero, one) and tiles(g(K, 'P'), .3, zero, one)
    ok &= tiles([r for c, r in F], .9, zero, zero) and max(r[3] for c, r in F) <= .8 and max(XS) <= .75     # kappa X <= 0.8 for Lemma 7
    ok &= Fr(.7)**4+Fr(.9)**2 >= 1                                                       # charts A and B overlap: c<=0.49 or sn<=0.9
    ok &= Fr(R1)**2 <= Fr(1, 16) and Fr(RP2) <= Fr(.3)**2                  # skipped boxes lie in region C or chart P
    ok &= Fr(.75)**2+Fr(.7)**2 >= 1 and Fr(S1) >= 16                                     # corner charts C1, C2, C3 overlap
    P = PIECES; ok &= P[0][1] == .25 and P[1][0] == .5 and min(p[0] for p in P if p[2]) == 0 and max(p[1] for p in P if p[2]) == .5 and tiles([(0, 1, p[0], p[1]) for p in P if p[2]], 1, zero, lambda s: .5)
    return bool(ok) and Fr(FZ)**2 >= Fr(WTOP) and WFACE <= WTOP                          # regions F and K contain all w up to the face of Lemma 7
FZ = .735
# ------------------------------------------------------------------ audit against the definition of the action, 50 digits
def audit(seed=7, n=60):
    import mpmath as mp; mp.mp.dps = 50; rng = np.random.default_rng(seed); one = lambda x: J(np.array([[float(x)]]), np.array([[float(x)]])); bad = []; cnt = 0; worst = mp.mpf(0); nK = nF = nC = 0
    def inside(x, v, what):
        nonlocal cnt; cnt += 1
        if not (mp.mpf(float(x.l[0, 0])) <= v <= mp.mpf(float(x.h[0, 0]))): bad.append(what)
    # primitives, random and extreme arguments
    for _ in range(300):
        a, b = [float(v) for v in rng.normal(size=2)*10.**rng.uniform(-8, 8, 2)]; A, B = one(a), one(b); inside(A*B, mp.mpf(a)*mp.mpf(b), 'mul'); inside(A+B, mp.mpf(a)+mp.mpf(b), 'add'); inside(A/B, mp.mpf(a)/mp.mpf(b), 'div'); inside(A.sq(), mp.mpf(a)**2, 'sq'); inside(A.sq().sqrt(), abs(mp.mpf(a)), 'sqrt')
    for z in [0., 1e-300, 1e-30, 1e-12, 1.2, 1.1999]+list(rng.uniform(0, 1.2, 200))+list(10.**rng.uniform(-14, 0, 100)):
        s = mp.sqrt(mp.mpf(float(z))); v = J.var(np.array([float(z)]), np.array([float(z)]), 0, 1); c, si = cossinc(v); s3 = s3f(v); sn_ = mp.sin(s)/s if z else mp.mpf(1)
        big = z > 1e-12; inside(c, mp.cos(s), 'cos'); inside(si, sn_, 'sinc'); inside(s3, (1-sn_)/mp.mpf(float(z)) if z > 1e-20 else mp.mpf(1)/6-mp.mpf(float(z))/120, 's3')
        if big:
            z_ = mp.mpf(float(z)); d1 = -sn_/2; d2 = (mp.cos(s)-sn_)/(2*z_); d3 = -(d2*z_+1-sn_)/z_**2; row = lambda x: J(x.l[1:], x.h[1:]); inside(row(c), d1, 'dcos'); inside(row(si), d2, 'dsinc'); inside(row(s3), d3, 'ds3')
    H = lambda u: mp.asin(mp.sqrt(u)/2)+mp.sqrt(u*(4-u))/4                                    # definition of the action
    def F(A, B, sign):
        u1, u2 = (B[0]-A[0])**2+(B[1]-A[1])**2, (A[0]+B[0])**2+(A[1]+B[1])**2; return H(u1)+H(u2)+sign*(A[0]*B[1]-A[1]*B[0])
    rot = lambda A, t: (A[0]*mp.cos(t)-A[1]*mp.sin(t), A[0]*mp.sin(t)+A[1]*mp.cos(t)); tries = 0
    while (nK < n or nF < n or nC < n) and tries < 40*n:
        tries += 1; mode = tries % 3
        if mode == 2: r_, b_ = float(10.**rng.uniform(-3, -.6)), float(rng.uniform(.05, 1)); sn, lam = mp.mpf(r_)*b_, mp.mpf(r_)**2*(1-mp.mpf(b_)**2)/2; ka = 1-lam
        else: sf, kf = float(rng.uniform(.03, .97)), float(rng.uniform(.6, .97) if mode else rng.uniform(.05, .8)); sn, ka = mp.mpf(sf), mp.mpf(kf)
        c = mp.sqrt(1-sn**2); K = sn**2/(1+c); d = ka*c; a, b = mp.sqrt(K*(1+d)), mp.sqrt(K*(1-d)); P0, P1 = (a, mp.mpf(0)), (mp.mpf(0), b); Cp, Cm = F(P0, P1, 1), F(P0, P1, -1)
        Xf = [.0, .25, .5, .75][rng.integers(4)] if mode == 1 else .5 if mode == 2 else float(rng.uniform(-.95, .95)); X = mp.mpf(Xf); x = mp.sqrt(K*(1+d*X)); q = 1-X**2
        # a plus contact is found from the definition: partner y at offset u, F_+=C_+, with y solved for a random offset
        wf = float(rng.uniform(.01, .49)) if mode < 2 else .5-r_**2*float(rng.uniform(.05, min(8, .49/r_**2)))/1.; N = mp.mpf(wf)/(1-ka*X); cosn = 1-K*ka*d*q*N
        def pair(m):
            e_ = x**2-1+cosn*mp.cos(m); y2 = x**2-2*e_; pp = mp.sin(m)*mp.sqrt(1-cosn**2)
            if y2 <= 0 or pp >= x*mp.sqrt(y2): return None
            y = mp.sqrt(y2); u = mp.asin(pp/(x*y)); return y, u, (y*mp.sin(u), y*mp.cos(u))
        A = (x, mp.mpf(0)); m0 = mp.asin(sn); lo, hi = m0-mp.mpf('.5')*K, m0+mp.mpf('.5')*K; g_ = lambda m: (lambda t: None if t is None else F(A, t[2], 1)-Cp)(pair(m)); grid = [lo+(hi-lo)*i/60 for i in range(61)]; vals = [g_(m) for m in grid]; br = [i for i in range(60) if vals[i] is not None and vals[i+1] is not None and vals[i] <= 0 < vals[i+1]]
        if not br: continue
        l_, h_ = grid[br[0]], grid[br[0]+1]
        for _ in range(170):
            mid = (l_+h_)/2; vv = g_(mid)
            if vv is None: break
            l_, h_ = (mid, h_) if vv <= 0 else (l_, mid)
        else:
            m = (l_+h_)/2; y, u, Bp = pair(m); D = A[0]*Bp[1]
            u1, u2 = (Bp[0]-x)**2+Bp[1]**2, (Bp[0]+x)**2+Bp[1]**2; m1, m2 = 2*mp.asin(mp.sqrt(u1)/2), 2*mp.asin(mp.sqrt(u2)/2)          # half sums from the chords themselves
            if abs((m1+m2)/2-m) > mp.mpf(10)**-40 or abs(mp.cos((m2-m1)/2)-cosn) > mp.mpf(10)**-40: bad.append('half arcs')
            if D < a*b*(1+mp.mpf(10)**-12): continue
            sg = mp.mpf(1)
            if mode == 2:
                rJ, bJ = one(r_), one(b_); B_ = sbase(rJ, one(1.), bJ); sg = mp.mpf(r_); a2h = J(np.array([[dn((1-2*wf)/r_**2*(1-1e-15))]]), np.array([[up((1-2*wf)/r_**2*(1+1e-15))]])); wJ = one(wf)
            else: B_ = base([one(sf), one(kf)], 'A'); wJ = one(wf); a2h = 1-2*wJ
            fl_ = NS(**{k_: (v_.l[0].view(V) if isinstance(v_, J) else v_) for k_, v_ in B_.__dict__.items()}); XJ = one(Xf); M0 = guess(fl_, prep(fl_, fl([Xf]), fl([wf]), a2h.l[0].view(V))); f, ok = contact(B_, XJ, wJ, a2h, np.array([.01]), M0)
            if not ok[0]: bad.append('contact not isolated'); continue
            kdq = ka*d*q; inside(f.M, (m-m0)*(1+c)/(sn*kdq)/sg**2, 'M'); inside(f.D, D/K/sg if mode < 2 else D/K/sg, 'D'); inside(f.Sig, ((x**2+y**2)/2-K)/(K*kdq), 'Sigma'); inside(f.T, ((D/K)**2-(1-d*d))/kdq/sg**2, 'T'); inside(f.smr, mp.sin(m)/sn, 'sin m')
            if mode == 0:
                nF += 1; omf = float(rng.uniform(0, 1)); t = mp.atan(ka*mp.sqrt(q)/(ka*(1+X)+omf)); Cj = (K*d*mp.sqrt(q)/x, a*b/x); Ap = (x*mp.cos(t)+Cj[0]*mp.sin(t), Cj[1]*mp.sin(t)); D1 = Ap[0]*Bp[1]-Ap[1]*Bp[0]
                r = ellipse(B_, f, wJ.sqrt(), omf); true = (F(Ap, Bp, -1)-Cm)*sn/(K*c**2*ka**2*q); lowb = mp.mpf(float(r[0].l[0, 0]))-mp.mpf(float(r[1][0])); cnt += 1
                if D1 > 0 and not lowb <= true: bad.append('ellipse value')
                if D1 > 0: worst = max(worst, (true-lowb)/(1+abs(true)))
                s1, s2 = (Ap[0]-Bp[0])**2+(Ap[1]-Bp[1])**2, (Ap[0]+Bp[0])**2+(Ap[1]+Bp[1])**2; mp_ = mp.asin(mp.sqrt(s1)/2)+mp.asin(mp.sqrt(s2)/2); sm2 = mp.sin(mp_)**2
                inside(r[2], D1/K/mp.cos(t), 'side'); xp2 = Ap[0]**2+Ap[1]**2
                if D1 > 0: inside(r[3], (sm2-xp2)/(K*c), 'mono x'); inside(r[4], (sm2-y**2)/(K*c), 'mono y')
            else:
                nK += mode == 1; nC += mode == 2; th = float(rng.uniform(.2, .8))*float(mp.sqrt(1-d*d)); cs = trig(np.array([th/2]), B_.c); tt = mp.mpf(th/2)*2
                cs = (cs[0], cs[1]*(1/one(r_)) if mode == 2 else cs[1])
                r = step2(B_, None, f, None, wJ.sqrt(), cs); v = val(B_, r, True); Top = rot((a, mp.mpf(0)), tt); D2 = Top[0]*Bp[1]-Top[1]*Bp[0]         # the maximum, theta ahead of A
                fac = sn/(K*c**2)/sg; true = (F(Top, Bp, -1)-Cm)*fac; cnt += 1; inside(r[3], D2/K/sg, "D'")
                if D2 > 0 and not mp.mpf(float(v.l[0, 0])) <= true: bad.append('step 2 value')
                if D2 > 0: s1, s2 = (Top[0]-Bp[0])**2+(Top[1]-Bp[1])**2, (Top[0]+Bp[0])**2+(Top[1]+Bp[1])**2; mp_ = mp.asin(mp.sqrt(s1)/2)+mp.asin(mp.sqrt(s2)/2); inside(r[2], (mp.sin(mp_)**2-a*a)/(K*c)/sg, 'mono step 2')
                r = step1(B_, None, Xf, cs[1]); v = val(B_, r, False); Q_ = (x*mp.sin(tt), x*mp.cos(tt)); true = (F((a, mp.mpf(0)), (x*mp.cos(tt), x*mp.sin(tt)), -1)-Cm)*sn/(K*c**2)/sg**2; cnt += 1           # offset pi/2-theta
                if not mp.mpf(float(v.l[0, 0])) <= true: bad.append('step 1 value')
                inside(r[3], a*x*mp.sin(tt)/K/sg, "D' step 1")
    return bad, cnt, (nF, nK, nC), worst
def auditW(seed=3, n=40):
    """the face function T/c of Lemma 7 against the plain formula at 50 digits"""
    import mpmath as mp; mp.mp.dps = 50; rng = np.random.default_rng(seed); bad = 0
    for _ in range(n):
        cf, kf, Xf = float(10.**rng.uniform(-4, -.01)), float(rng.uniform(0, 1)), float(rng.uniform(-1, .78)); v = [np.array([z]) for z in (cf, kf, Xf)]; b, p = setW(*[J.var(z, z, 0, 0) for z in v], WFACE); M, ok = solve(b, p, np.array([.01]), guess(*setW(*[fl(z) for z in v], WFACE), phiW), phiW); T = phiW(M, b, p)[1].T
        c, ka, X = mp.mpf(cf), mp.mpf(kf), mp.mpf(Xf); K = 1-c; sn = mp.sqrt(1-c*c); m0 = mp.acos(c); d = ka*c; q = 1-X*X; N = mp.mpf(WFACE)/(1-ka*X); g = 1-K*ka*d*q*N
        m = mp.findroot(lambda t: t+g*mp.sin(t)-m0-sn, m0+mp.mpf(float(M.l[0, 0]*p.N.l[0, 0]))*sn*ka*d*q/(1+c)); G = g-mp.cos(m); e = K*(1+d*X)-1+g*mp.cos(m); kdq = ka*d*q
        if kdq > mp.mpf(10)**-12: t = ((G*G-e*e)/K**2-(1-d*d))/kdq/c; bad += not (ok[0] and mp.mpf(float(T.l[0, 0]))-mp.mpf(10)**-20 <= t <= mp.mpf(float(T.h[0, 0]))+mp.mpf(10)**-20)
    return bad
def curvature():
    """Lemma 4, exact rational arithmetic on a grid larger than the degrees: 1/alpha=1/(b d), 1/beta=-1/(a d) solve both degenerate Hessian equations"""
    n = 0
    for i in range(1, 13):
        for j in range(1, 13):
            t, s = Fr(i, 13), Fr(j, 13); sn = 2*t/(1+t*t); c = (1-t*t)/(1+t*t); K = 1-c; d, k = (1-s*s)/(1+s*s), 2*s/(1+s*s)
            if d >= c: continue                                                          # kappa<1
            a2, b2, ab = K*(1+d), K*(1-d), K*k; assert a2*b2 == ab*ab; al, be = d, -d    # alpha/b, beta/a
            for sg in (1, -1):
                Px, Py, U = (b2/t+sg*ab)*al, (a2/t+sg*ab)*be, -ab*(k/sn+sg)
                if Px*Py+U*(Px+Py) != 0: return False, n
            if not (0 < al < (a2-b2)/a2): return False, n
            n += 1
    return True, n
# ------------------------------------------------------------------ driver
CERT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'certificate.npz')
def groups():
    """cells of one chart are treated together in groups. the cells are part of this program and not of the certificate"""
    F, K = cells(); L = [('W', 'W', None)]+[('C', *x) for x in CELLSC]
    for kind, cl, size in (('F', F, 5), ('K', K, 12)):
        for ch in 'ABP': g = [r for c, r in cl if c == ch]; m = -(-len(g)//size); L += [(kind, ch, g[i::m]) for i in range(m)]
    return [(f'g{i}', *x) for i, x in enumerate(L)]
def run(kind, ch, cell, book, limit=2e6):
    if kind == 'F': a = np.array(cell, float).T; o = np.ones(len(cell)); return cover([a[0], a[2], -o, 0*o], [a[1], a[3], o, FZ*o], lambda *a, tag: testF(*a, ch, tag), limit, book=book)
    if kind == 'K': return coverK(ch, cell, limit, book=book)
    if kind == 'C': return cover(cell[0::2], cell[1::2], lambda *a, tag: testC(*a, ch), limit, scale=(4, 4, 1) if ch in ('C2', 'C3') else (4, 1, .1), book=book)
    return cover((0, 0, -1), (1, 1, 1), lambda *a, tag: testW(*a, ch), limit, scale=(1, 1, .5), keep=keepW, book=book)
def job(j):
    global SLACK
    (name, kind, ch, cell), data = j; t = time.time(); search = data is None; SLACK = 1e-12 if search else 0.; book = Book(data)
    try: r = run(kind, ch, cell, book)
    except ValueError: r = (0, False)
    SLACK = 0.; return kind, ch, cell, r[0], r[1], time.time()-t, {f'{name}_{k}': a for k, a in book.arrays().items()} if search else None
def negative(data):
    """wrong inputs that must be rejected. the first four are small searches, the last two are damaged certificates"""
    global OMS, THR, WFACE, TAU; out = []; keep_ = OMS, THR
    OMS = (1000.,); out.append(('ellipse comparison with the later point moved back to the contact point', run('F', 'A', [(.3, .31, .5, .51)], None, 2e4)[1])); OMS = keep_[0]
    THR = np.array([.02]); out.append(('two step test with the angle theta twenty to thirty times too small', run('K', 'A', [(.5, .51, .9, .91)], None, 2e4)[1])); THR = keep_[1]
    WFACE = .45; out.append(('contact range w<0.45 instead of w<0.54', run('W', 'W', None, None, 1e5)[1])); WFACE = .54
    TAU = 1.5; out.append(('corner cover with theta=1.5 r instead of 0.4 r', run('C', 'C1', (0, .25, 0, 1, -S0, 2), None, 2e4)[1])); TAU = .4
    g = [x for x in groups() if x[1] == 'F'][0]; d = {k: a.copy() for k, a in data[g[0]].items()}; d['code'][0] = 4; out.append(('certificate that declares an undivided cell of region F accepted', job((g, d))[4]))
    g = [x for x in groups() if x[1] == 'K'][0]; d = {k: a.copy() for k, a in data[g[0]].items()}; d['theta'] = d['theta']*.05; out.append(('certificate with the angles theta of region K divided by 20', job((g, d))[4]))
    return out
def main():
    t0 = time.time(); jobs = int(sys.argv[sys.argv.index('--jobs')+1]) if '--jobs' in sys.argv else 1; L = groups(); search = '--search' in sys.argv
    print('numpy', np.__version__, 'python', sys.version.split()[0]); ok = {}
    def pool(items):
        if jobs == 1: return [job(x) for x in items]
        from multiprocessing import Pool
        with Pool(jobs) as p: return list(p.imap_unordered(job, items))
    if search:
        R = pool([(g, None) for g in L]); data = {k: a for r in R for k, a in r[6].items()}
        print(f"search: {sum(r[3] for r in R)} boxes tested, complete: {all(r[4] for r in R)}, {time.time()-t0:.0f} s", flush=True)
        if not all(r[4] for r in R): return 1
        np.savez_compressed(CERT, **data)
    with np.load(CERT, allow_pickle=False) as z: raw = {k: z[k] for k in z.files}
    data = {g[0]: {k.split('_')[1]: a for k, a in raw.items() if k.split('_')[0] == g[0]} for g in L}
    c, n = curvature(); ok[1] = c
    print(f"CLAIM 1: {'PASS' if ok[1] else 'FAIL'}  r''=b d at minima and r''=-a d at maxima solve both degenerate second order conditions, and b d < b(a^2-b^2)/a^2 (exact, {n} rational parameter pairs, general identity in proof.md)", flush=True)
    R = pool([(g, data[g[0]]) for g in L])
    def tot(k): s = [r for r in R if r[0] == k]; return sum(r[3] for r in s), bool(s) and all(r[4] for r in s), sum(r[5] for r in s), sum(len(r[2]) if k in 'FK' else 1 for r in s)
    for r in R:
        if not r[4]: print('   certificate not accepted for', r[:2], str(r[2])[:300])
    mp_ = mapcheck(); w, f, k_, co = tot('W'), tot('F'), tot('K'), tot('C'); ok[2] = w[1]
    print(f"CLAIM 2: {'PASS' if ok[2] else 'FAIL'}  T<0 on the face w=0.54 for all c, kappa in [0,1], X in [-1,1] with kappa X<=0.8 ({w[0]} certificate boxes checked, {w[2]:.0f} s)")
    ok[3] = f[1] and mp_
    print(f"CLAIM 3: {'PASS' if ok[3] else 'FAIL'}  region F: every plus contact violates the minus bound at a later ellipse point ({f[3]} cells, {f[0]} certificate boxes checked, {f[2]:.0f} s)")
    ok[4] = k_[1] and mp_
    print(f"CLAIM 4: {'PASS' if ok[4] else 'FAIL'}  region K: the two step inequalities hold ({k_[3]} cells, {k_[0]} certificate boxes checked, {k_[2]:.0f} s). Regions F, K, C cover all (m0,kappa): {'yes' if mp_ else 'NO'} (exact)")
    ok[5] = co[1]
    print(f"CLAIM 5: {'PASS' if ok[5] else 'FAIL'}  region C, sin(m0)^2+2(1-kappa)<=1/16: the rescaled two step inequalities hold, field zero included ({co[0]} certificate boxes checked, {co[2]:.0f} s)", flush=True)
    bad, cnt, nn, worst = audit(); bw = auditW(); ok[6] = not bad and bw == 0 and min(nn) >= 20 and worst < 1e-2
    print(f"CLAIM 6: {'PASS' if ok[6] else 'FAIL'}  audit at 50 digits against the definition of the action: {cnt} enclosures correct, contacts tested (F,K,C)={nn}, face formula errors {bw}", bad[:5])
    neg = negative(data)
    for name, r in neg: print(f"NEGATIVE CONTROL: {'correctly rejected' if not r else 'WRONGLY ACCEPTED'}: {name}")
    good_ = all(ok.values()) and not any(r for _, r in neg)
    print('What rests on proof.md: the reduction to these inequalities (Lemmas 1 to 10) and the theorem itself.'); print(f"total time {time.time()-t0:.0f} s with {jobs} process(es)"); print('ALL CLAIMS PASS' if good_ else 'NOT ALL CLAIMS PASS'); return 0 if good_ else 1
if __name__ == '__main__': sys.exit(main())
