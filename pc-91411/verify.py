#!/usr/bin/env python3
"""Checker for: sharp exponential rate of the largest reverse power through a wide strip.
Run: python3 -I verify.py      (needs numpy, mpmath; under one minute, one core)
Claim 5 is exact integer/rational arithmetic. Claims 1-4 are numerical tests of statements
proved in proof.md. Claim 6 compares the theorem with an independent computation of B(L)."""
import sys, time
from fractions import Fraction as Fr
from math import comb
import numpy as np
from numpy.polynomial.legendre import leggauss, legval, legint, legvander
import mpmath as mp
T0 = time.time(); RES = {}; rng = np.random.default_rng(20261229)

def report(k, ok, msg):
    RES[k] = bool(ok); print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {msg}", flush=True)

# ---------------------------------------------------------------- claim 5: exact enclosure of Lambda
def pi_enclosure(d):
    """rationals lo < pi < hi with hi-lo far below 10^-d, Machin formula with alternating series"""
    g = 10**(d+10)
    def atan_inv(n):            # returns rational (lower, upper) for atan(1/n)
        s = Fr(0); k = 0; t = Fr(1, n)
        while t*g > Fr(1, 1000):
            s += (-1)**k*t/(2*k+1); t /= n*n; k += 1
        e = t/(2*k+1)           # first omitted term bounds the error
        return s-e, s+e
    a, b = atan_inv(5), atan_inv(239)
    return 16*a[0]-4*b[1], 16*a[1]-4*b[0]

def lambda_enclosure(c0, J):
    """Lambda/pi = 2(c0-c)^2 sum_j C(2j,j)/4^j sum_k C(2j,k) c^(2j-k) (c0-c)^k W_(k+2), c=c0/3, W_n=C(2n,n)/4^n.
    All terms are positive. Tail j>=J: u<=c0 gives at most (3/8) c0^(2J)/(1-c0^2) inside the sum."""
    c = c0/3; h = c0-c; s = Fr(0)
    W = [Fr(comb(2*n, n), 4**n) for n in range(2*J+3)]
    for j in range(J):
        s += Fr(comb(2*j, j), 4**j)*sum(comb(2*j, k)*c**(2*j-k)*h**k*W[k+2] for k in range(2*j+1))
    tail = Fr(3, 8)*c0**(2*J)/(1-c0*c0)
    return 2*h*h*s, 2*h*h*(s+tail)

def claim5():
    lo, hi = lambda_enclosure(Fr(1, 2), 90); pl, ph = pi_enclosure(60)
    lo *= pl; hi *= ph
    d = 45; a = lo.numerator*10**d//lo.denominator; b = -((-hi.numerator*10**d)//hi.denominator)
    print("   Lambda(pi/3) in [0.%0*d, 0.%0*d]" % (d, a, d, b))
    P = (Fr(2933631298739432642, 10**19), Fr(2933631298739432643, 10**19))
    ok = P[0] < lo and hi < P[1] and hi-lo < Fr(1, 10**50)
    # printed two-sided bound (pi/3)c0^2 < Lambda < (pi/3) c0^2/sin(theta0): squared to stay rational
    ok &= ph/12 < lo                      # lower bound on Lambda: needs the upper bound of pi
    ok &= hi**2 < (pl/12)**2*Fr(4, 3)      # upper bound on Lambda: needs the lower bound of pi
    bad = Fr(2933631298739432643, 10**19) < lo          # negative control: shifted digits must fail
    mp.mp.dps = 30
    f = lambda t: (mp.cos(t)-mp.mpf(1)/6)**1.5/mp.sqrt(mp.mpf(1)/2-mp.cos(t))
    A, C = mp.pi/3, mp.acos(mp.mpf(1)/6)
    q = 2*mp.quad(lambda v: f(A+v*v)*2*v, [0, mp.sqrt(C-A)])   # original integral, independent route
    ok &= abs(q-mp.mpf(lo.numerator)/lo.denominator) < mp.mpf(10)**-12
    report(5, ok and not bad, "exact arithmetic: 0.2933631298739432642 < Lambda(pi/3) < 0.2933631298739432643, width < 1e-50 "
           "before rounding. Shifted digits rejected.")

# ---------------------------------------------------------------- claim 1: flux operator and projections
def claim1():
    L = 7.3; n = 256; M = 12; t = 2*np.pi*np.arange(n)/n
    D = t[:, None]-t[None, :]; S = np.sin(t)[:, None]-np.sin(t)[None, :]
    with np.errstate(all='ignore'):
        K = np.sin(L*S)/np.tan(D/2)/(2*np.pi)
    np.fill_diagonal(K, L*np.cos(t)/np.pi)
    worst = 0; bad = 1e9
    for _ in range(5):
        co = rng.normal(size=2*M+1)+1j*rng.normal(size=2*M+1)
        f = sum(co[k+M]*np.exp(1j*k*t) for k in range(-M, M+1))
        lhs = (np.conj(f)@K@f).real*(2*np.pi/n)**2
        def form(g, w0):
            h = np.fft.fft(g)/n; p = np.abs(h)**2*2*np.pi; return w0*p[0]+p[1:n//2].sum()
        e = np.exp(1j*L*np.sin(t))
        worst = max(worst, abs(lhs-(form(e*f, .5)-form(np.conj(e)*f, .5)))/np.sum(abs(co)**2))
        bad = min(bad, abs(lhs-(form(e*f, 0.)-form(np.conj(e)*f, 0.)))/np.sum(abs(co)**2))
    # physical side: direct x-integral of the flux for a random polynomial spectrum
    a = np.sqrt(3)/2; X, W = leggauss(80); u = a*X; wu = a*W; ww = np.sqrt(1-u*u)
    A = (1+.7j*u-1.3*u**2+(.4-2j)*u**3); L2 = 5.; x = L2*X; wx = L2*W
    ker = np.exp(1j*np.outer(x, u))/np.sqrt(2*np.pi)
    E = ker@(wu*A); H = ker@(wu*ww*A); flux = np.sum(wx*(np.conj(E)*H).real)
    th = np.arcsin(a)*X; wt = np.arcsin(a)*W; s = np.sin(th); f = np.cos(th)*(1+.7j*s-1.3*s**2+(.4-2j)*s**3)
    d = s[:, None]-s[None, :]; K2 = L2/(2*np.pi)*(np.cos(th)[:, None]+np.cos(th)[None, :])*np.sinc(L2*d/np.pi)
    dev = abs(flux-(np.conj(wt*f)@K2@(wt*f)).real)
    ok = worst < 1e-11 and dev < 1e-11 and bad > 1e-4
    report(1, ok, f"numerical test: projection formula of Lemma 1 (dev {worst:.1e}), flux integral against kernel "
           f"(dev {dev:.1e}). Dropping the half weight at frequency 0 fails (dev {bad:.1e}).")

# ---------------------------------------------------------------- claim 4: sign lemmas
def q0(z, c0, c2):   # branch 2z/sqrt(D), sqrt of each factor has positive value at 0 and no zero in the disc
    f = lambda c: np.sqrt(1-z*np.exp(1j*np.arccos(c)))*np.sqrt(1-z*np.exp(-1j*np.arccos(c)))
    return 2*z/(f(c0)*f(c2))
def claim4():
    mA = mB1 = mB2 = mu = 1e9; ctl = False
    for _ in range(4000):
        c0 = rng.uniform(.01, .99); y = 10**rng.uniform(-4, .9)
        b1 = rng.uniform(0, c0); c2 = rng.uniform(0, b1)
        b2 = (c0+c2)/2-b1
        if b2 < c2 and b1 > 1e-3:
            t = np.arccos(b1)+1j*y; z = np.exp(1j*t); p = (np.cos(t)-b1)*(np.cos(t)-b2)*q0(z, c0, c2)
            mA = min(mA, p.real/abs(p))
            # negative control: line started at a point that is not the zero b1
            t = np.arccos(c2*.5)+1j*y; z = np.exp(1j*t); p = (np.cos(t)-b1)*(np.cos(t)-b2)*q0(z, c0, c2)
            ctl |= p.real < 0
        c = c0/3; eta = 10**rng.uniform(-3, 1); ts = np.arccos(c-1j*eta)
        for r in (rng.uniform(0, 1), 1+10**rng.uniform(-3, .5)):
            t = ts.real+1j*ts.imag*r
            if t.imag > 12: continue
            p = ((np.cos(t)-c)**2+eta**2)*q0(np.exp(1j*t), c0, c); v = p.real/abs(p)
            if r < 1: mB1 = min(mB1, -v)
            else: mB2 = min(mB2, v)
        m = -4*eta*np.sin(ts)*q0(np.exp(1j*ts), c0, c); mu = min(mu, m.real/abs(m))
    ok = min(mA, mB1, mB2, mu) > 0 and ctl
    report(4, ok, f"numerical test on random parameters: smallest cos(arg) {mA:.1e} (Lemma 5), {mB1:.1e}, {mB2:.1e}, "
           f"{mu:.1e} (Lemma 7), all positive. A wrong starting point gives a sign change.")

# ---------------------------------------------------------------- claim 2: the contraction m
def cum(v, X, W):
    n = len(X); co = (2*np.arange(n)+1)/2*(legvander(X, n-1).T@(W*v)); ci = legint(co, lbnd=-1)
    return legval(X, ci), legval(1., ci), ci
def contraction(L, s, th0=np.pi/3, n=320, bshift=0.):
    c0 = np.cos(th0); c = c0/3; b1 = c+s; b2 = c-.75*s; c2 = c+.5*s; t1, t2 = np.arccos(b1), np.arccos(c2)
    X, W = leggauss(n); N = lambda u: (u-b1)*(u-b2+bshift)
    sub = lambda a, b, x: ((a+b)/2+(b-a)/2*np.sin(np.pi/2*x), (b-a)/2*np.pi/2*np.cos(np.pi/2*x))
    tI, jI = sub(-th0, th0, X); qI = jI/np.sqrt((np.cos(tI)-c0)*(np.cos(tI)-c2))
    EI, x2, _ = cum(qI, X, W); x0 = x2/2; EI = EI-x0
    VI, v2, _ = cum(-2*qI*N(np.cos(tI)), X, W); Vp = v2/2; VI = VI-Vp
    tJ, jJ = sub(th0, t2, X); qJ = jJ/np.sqrt((c0-np.cos(tJ))*(np.cos(tJ)-c2))
    _, y0, cy = cum(qJ, X, W); _, ut, cu = cum(2*qJ*N(np.cos(tJ)), X, W)
    inv = lambda t: 2/np.pi*np.arcsin(np.clip((t-(th0+t2)/2)/((t2-th0)/2), -1, 1))
    kap = legval(inv(t1), cu); Y1 = legval(inv(t1), cy); U2 = ut-kap
    Q = np.exp(np.pi*y0/x0); lA = -np.log(4*Q); beta = L*Vp-2*np.pi*np.round(L*Vp/2/np.pi)
    # vertical line t1+iy, geometric panels
    ed = np.linspace(np.log(1e-18), np.log(9.), 261); gx, gw = leggauss(12); h = np.diff(ed)[:, None]/2
    y = np.exp(ed[:-1, None]+h*(gx+1)); wy = h*gw*y; ze = t1+1j*y; z = np.exp(1j*ze); q = q0(z, c0, c2)
    def cumline(f):
        g = f*y*h; ci = legint(((g*gw)@legvander(gx, 11)*(2*np.arange(12)+1)/2).T, lbnd=-1)
        return legval(gx, ci)+np.concatenate([[0], np.cumsum(legval(1., ci))[:-1]])[:, None]
    dU = cumline(2*N(np.cos(ze))*q); dE = cumline(1j*q)
    ex = -L*dU+1j*beta*(dE+1j*Y1)/x0-lA; F = np.where(ex.real > -700, np.exp(np.maximum(ex.real, -700)+1j*ex.imag), 0).ravel()
    y = y.ravel(); wy = wy.ravel(); lo = y < 1; Fl = F[lo]*wy[lo]; Fu = F*wy; yl = y[lo]
    def cc(tau):
        r = np.empty(len(tau), complex)
        for i, a in enumerate(tau):
            ct = lambda b, v: 1/np.tan((b-a+1j*v)/2)
            r[i] = (-np.sum(2*(Fl*ct(t1, yl)).real)-np.sum(Fu[~lo]*ct(t1, y[~lo]))-1j*(2*Fl.real.sum()+Fu[~lo].sum())
                    + np.sum(np.conj(Fu)*(ct(-t1, y)+1j))+np.sum(Fl*(ct(-t1, -yl)+1j)))/(4*np.pi)
        return r
    out = []            # (tau, weight, m)
    g = cc(tI)-1; lF = -L*(-kap+1j*VI)+1j*beta*EI/x0-lA; phi = np.exp(2j*L*np.sin(tI)); out.append((tI, W*jI, phi*(1+g*np.exp(-lF))))
    eps = np.max(abs(g)*np.exp(-lF.real-L*0)*np.exp(L*kap)) if L*kap < 600 else np.nan
    for a, b in ((th0, t1), (t1, t2)):
        t, j = sub(a, b, X); U = legval(inv(t), cu)-kap; Y = legval(inv(t), cy)
        lF = -L*U-beta*Y/x0-lA; out.append((t, W*j, np.exp(2j*L*np.sin(t))*((t < t1)+(cc(t)-1)*np.exp(-lF))))
    x = (1+X)/2; t = t2+(np.pi-t2)*x*x; j = (np.pi-t2)*x; q = j/np.sqrt((c0-np.cos(t))*(c2-np.cos(t)))
    Ec = x0-cum(q, X, W)[0]; Vc = Vp+cum(2*q*N(np.cos(t)), X, W)[0]
    lF = -L*(U2+1j*Vc)+1j*beta*(Ec+1j*y0)/x0-lA; out.append((t, W*j, np.exp(2j*L*np.sin(t))*(cc(t)-1)*np.exp(-lF)))
    sup = max(np.max(abs(m)) for _, _, m in out[1:])
    neg = 0                                    # Fourier coefficients of m at -1..-6 must vanish
    for k in range(1, 7):
        tot = np.sum(out[0][1]*out[0][2]*np.exp(1j*k*out[0][0]))+2*sum(np.sum(w*m*np.exp(1j*k*t)) for t, w, m in out[1:]).real
        neg = max(neg, abs(tot)/2/np.pi)
    return kap, sup, np.max(abs(out[0][2]))-1, eps, neg
def claim2():
    ok = True
    for th0, lam in ((np.pi/3, .29336312987), (np.pi/4, .68390929934)):
        for s, L, n in ((.1, 150, 320), (.05, 150, 320), (.05, 400, 900), (.025, 400, 900)):
            kap, sup, exI, eps, neg = contraction(L, s, th0, n)
            ok &= sup <= 1+1e-10 and eps < 40 and neg < 1e-8 and exI < 40*np.exp(-kap*L)+1e-10
            ok &= kap < lam
            print(f"   theta0={th0:.4f} s={s} L={L}: kappa={kap:.6f} sup|m| off I={sup:.12f} "
                  f"e^(kappa L)max_I|phi-m|={eps:.3f} negative modes {neg:.1e}")
    ctl = contraction(150, .1, bshift=.05)     # negative control: zero condition at the origin violated
    ok &= ctl[4] > 1e-6 or ctl[1] > 1+1e-6
    report(2, ok, "numerical test of the contraction of Proposition A: analytic, bounded by 1 off I, exponentially close to phi on I. "
           f"Violated moment condition rejected (negative modes {ctl[4]:.1e}, sup {ctl[1]:.3f}).")

# ---------------------------------------------------------------- claims 3 and 6: high precision
def glmp(n):
    X = []; W = []
    for x in leggauss(n)[0]:
        x = mp.mpf(float(x))
        for _ in range(3):
            a, b = mp.mpf(1), x
            for k in range(2, n+1): a, b = b, ((2*k-1)*x*b-(k-1)*a)/k
            d = n*(x*b-a)/(x*x-1); x -= b/d
        X.append(x); W.append(2/((1-x*x)*d*d))
    return X, W
def trial(L, eta, n, th0, tune=True):
    """Rayleigh quotient of the explicit trial function (Proposition B) and the bound of Lemma 3"""
    L = mp.mpf(L); eta = mp.mpf(eta); c0 = mp.cos(th0); c = c0/3; t2 = mp.acos(c); X, W = glmp(n); R = range(n)
    P = [[mp.mpf(1)]*n, X[:]]
    for k in range(2, n+1): P.append([((2*k-1)*X[i]*P[k-1][i]-(k-1)*P[k-2][i])/k for i in R])
    def cu(v):
        co = [(2*k+1)*mp.fdot((W[i]*v[i], P[k][i]) for i in R)/2/(2*k+1) for k in R]
        return [co[0]*(X[i]+1)+mp.fsum(co[k]*(P[k+1][i]-P[k-1][i]) for k in range(1, n)) for i in R]
    sn = [mp.sin(mp.pi/2*x) for x in X]; cs = [mp.pi/2*mp.cos(mp.pi/2*x) for x in X]; N = lambda u: (u-c)**2+eta**2
    t = [th0*s for s in sn]; j = [th0*s for s in cs]; u = [mp.cos(a) for a in t]
    q = [j[i]/mp.sqrt((u[i]-c0)*(u[i]-c)) for i in R]; x0 = mp.fdot(W, q)/2; E = [a-x0 for a in cu(q)]
    v = [-2*q[i]*N(u[i]) for i in R]; Vp = mp.fdot(W, v)/2; V = [a-Vp for a in cu(v)]
    m, h = (th0+t2)/2, (t2-th0)/2; tj = [m+h*s for s in sn]; uj = [mp.cos(a) for a in tj]
    qj = [h*cs[i]/mp.sqrt((c0-uj[i])*(uj[i]-c)) for i in R]; y0 = mp.fdot(W, qj); vj = [2*qj[i]*N(uj[i]) for i in R]
    kap = mp.fdot(W, vj); Y = cu(qj); U = [a-kap for a in cu(vj)]
    beta = L*Vp-2*mp.pi*mp.nint(L*Vp/2/mp.pi)
    if not tune: beta += mp.pi/2
    sq = lambda t: (mp.cos(t)-c0)*mp.sqrt((mp.cos(t)-c)/(mp.cos(t)-c0)); ts = mp.acos(c-1j*eta)
    if ts.imag < 0: ts = -ts
    if ts.real < 0: ts = -mp.conj(ts)
    line = lambda f: mp.quad(lambda s: f(t2+(ts-t2)*s*s)*2*s*(ts-t2), [0, 1])
    Us = 1j*Vp+line(lambda t: -2j*N(mp.cos(t))/sq(t)); Es = x0+1j*y0+line(lambda t: 1/sq(t))
    mu = -4*eta*mp.sin(ts)/sq(ts); Y0 = mp.quad(lambda y: 1/mp.sqrt((mp.cosh(y)-c0)*(mp.cosh(y)-c)), [0, 1, 3, 10, mp.inf])
    G0 = mp.cosh(mp.pi*Y0/x0); Gs = mp.cos(mp.pi*Es/x0); hh = mp.exp(-1j*L*Us.imag+1j*beta*Es/x0)/mp.sqrt(mu)
    v = mp.sqrt(-1j*mp.conj(hh)/abs(hh))/(Gs-G0); b = v.imag/Gs.imag; a = v.real-b*Gs.real; r = lambda G: (G-G0)*(a+b*G)
    rr = [r(mp.cos(mp.pi*e/x0)) for e in E]; ph = [mp.expj(-L*V[i]/2+beta*E[i]/x0/2) for i in R]; big = mp.exp(L*kap/2)
    f = [2*big*ph[i].imag*rr[i] for i in R]; w = [W[i]*j[i] for i in R]
    nrm = mp.fsum(w[i]*f[i]**2 for i in R)
    S = mp.fsum(w[i]*big**2*(ph[i]**2).real*rr[i]**2 for i in R) \
        + 2*mp.fsum(W[i]*h*cs[i]*mp.exp(-L*U[i]-beta*Y[i]/x0)*r(-mp.cosh(mp.pi*Y[i]/x0))**2 for i in R)
    tc = [t2+(mp.pi-t2)*((1+x)/2)**2 for x in X]; jc = [(mp.pi-t2)*(1+x)/2 for x in X]
    Ec = [x0-e for e in cu([jc[i]/mp.sqrt((c0-mp.cos(tc[i]))*(c-mp.cos(tc[i]))) for i in R])]
    dl = 2*mp.exp(-beta*y0/x0)*mp.fsum(W[i]*jc[i]*abs(r(mp.cos(mp.pi*(Ec[i]+1j*y0)/x0)))**2 for i in R)
    s = [mp.sin(a) for a in t]; Sn = [mp.sin(L*a) for a in s]; Cn = [mp.cos(L*a) for a in s]; g = [w[i]*f[i] for i in R]
    form = mp.fsum(g[i]**2*L*u[i] for i in R)/mp.pi+mp.fsum(g[i]*g[k]*(u[i]+u[k])/(s[i]-s[k])*(Sn[i]*Cn[k]-Cn[i]*Sn[k])
                                                            for i in R for k in range(i))/mp.pi
    return kap, Us.real, S, -form/nrm, (-2*S-3*dl)/nrm, -2*mp.exp(-L*Us.real-beta*Es.imag/x0)*mp.sqrt(2*mp.pi/L/abs(mu))
def claim3():
    mp.mp.dps = 32; ok = True
    for den, L, eta, n, dps in ((3, 32, '.3', 130, 32), (3, 128, '.12', 360, 36), (4, 48, '.4', 200, 60)):
        mp.mp.dps = dps; th0 = mp.pi/den; kap, Us, S, B, bd, lap = trial(L, eta, n, th0)
        ok &= B > 0 and B >= bd and Us < 0 and S < 0
        print(f"   theta0={float(th0):.4f} L={L} eta={eta}: kappa={mp.nstr(kap,8)} U_s={mp.nstr(Us,6)} S={mp.nstr(S,7)} (saddle {mp.nstr(lap,7)}) "
              f"reverse fraction={mp.nstr(B,6)} >= Lemma 3 bound={mp.nstr(bd,6)}{'' if bd > 0 else ' (negative, so this row tests only the sign of the flux)'}, "
              f"-log(reverse fraction)={mp.nstr(-mp.log(B),6) if B > 0 else 'none'}, kappa L={mp.nstr(kap*L,6)}, "
              f"bound e^(-kappa L) of Proposition B {'reached' if B > mp.exp(-kap*L) else 'not yet reached at this L'}")
    mp.mp.dps = 32; bad = trial(32, '.3', 130, mp.pi/3, tune=False)
    ok &= bad[3] < 1e-3*float(trial(32, '.3', 130, mp.pi/3)[3])
    report(3, ok, f"high precision test: the explicit trial function has negative flux and obeys Lemma 3. "
           f"A detuned phase gives reverse fraction {mp.nstr(bad[3],3)} (rejected).")

def posdef(L, th0, n, par, lam):
    """K+lam positive definite on the sector of parity par? Gauss-Legendre Nystrom matrix and LDL pivots"""
    X, W = GL[n]; t = [th0*(x+1)/2 for x in X]; w = [mp.sqrt(th0*x/2) for x in W]; s = [mp.sin(a) for a in t]; c = [mp.cos(a) for a in t]
    Sn = [mp.sin(L*a) for a in s]; Cn = [mp.cos(L*a) for a in s]; A = []
    for i in range(n):
        row = []
        for k in range(i+1):
            d = L*c[i]/mp.pi if i == k else (c[i]+c[k])/(s[i]-s[k])*(Sn[i]*Cn[k]-Cn[i]*Sn[k])/(2*mp.pi)
            e = (c[i]+c[k])/(s[i]+s[k])*(Sn[i]*Cn[k]+Cn[i]*Sn[k])/(2*mp.pi)
            row.append(w[i]*w[k]*(d+par*e))
        row[i] += lam; A.append(row)
    D = []; Lr = []
    for i in range(n):
        y = []
        for k in range(i): y.append(A[i][k]-mp.fdot(zip(y, Lr[k])) if k else A[i][0])
        l = [y[k]/D[k] for k in range(i)]; d = A[i][i]-(mp.fdot(y, l) if i else 0)
        if d <= 0: return False
        D.append(d); Lr.append(l)
    return True
GL = {}
def claim6():
    """-log B(L) from an independent discretisation (no use of the proof), stored values confirmed by inertia"""
    mp.mp.dps = 45; ok = True; th0 = mp.pi/3; lam = 0.29336312987394; val = STORED; prev = None
    for L, n in ((16, 30), (64, 60), (96, 80), (128, 100)):
        if n not in GL: GL[n] = glmp(n)
        v = mp.mpf(val[L]); a = posdef(L, th0, n, -1, mp.exp(-v+mp.mpf('.001'))) and posdef(L, th0, n, 1, mp.exp(-v+mp.mpf('.001')))
        b = posdef(L, th0, n, -1, mp.exp(-v-mp.mpf('.001'))) and posdef(L, th0, n, 1, mp.exp(-v-mp.mpf('.001')))
        ok &= a and not b
        print(f"   L={L}: -log B = {val[L]} +- 0.001 confirmed={a and not b}, (-log B)/L = {float(v)/L:.4f}")
    B16 = float(mp.exp(-mp.mpf(val[16]))); ok &= abs(B16/5.90672e-6-1) < 2e-3      # proposers' certified value
    s1 = (float(val[96])-float(val[64]))/32; s2 = (float(val[128])-float(val[96]))/32
    ok &= lam < s2 < s1 < lam+.04
    report(6, ok, f"consistency test of the theorem, not a proof: slopes of -log B are {s1:.4f} (64 to 96), {s2:.4f} (96 to 128), "
           f"decreasing towards Lambda = {lam:.6f}. B(16) matches the proposers' certified value.")
STORED = {16: '12.0394', 64: '28.8638', 96: '38.9229', 128: '48.8776'}

if __name__ == '__main__':
    for f in (claim1, claim2, claim3, claim4, claim5, claim6): f()
    print("time %.0f s" % (time.time()-T0)); good = all(RES.values()) and len(RES) == 6
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED"); sys.exit(0 if good else 1)
