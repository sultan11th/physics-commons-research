#!/usr/bin/env python3
"""Checks for "First narrowing of a drying elastic array". Run: python3 -I verify.py  (about a minute on one core)
The limit theorem itself is proved in proof.md. The program tests the ingredients of the proof at finite size.
Lines "CLAIM n: PASS" say in brackets what was tested."""
import sys, time, warnings, numpy as np
from fractions import Fraction as Fr
from math import pi, log, sqrt, exp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize_scalar
import mpmath as mp
warnings.filterwarnings('ignore', category=RuntimeWarning, module='scipy'); T0 = time.time(); ok = {}
def report(n, good, text): ok[n] = bool(good); print("CLAIM %d: %s  [%s]" % (n, "PASS" if good else "FAIL", text), flush=True)
def note(*a): print("   ", *a, flush=True)
AS = 0.27412280437                       # numerical value of A_*, recomputed under claim 5
c1 = 2*sqrt(2/pi)
phi = lambda s: c1*quad(lambda r: 2*exp(-8*(r*r-s)**2), 0, 3.5, epsabs=0, epsrel=1e-12)[0]
psi = lambda s: 2*c1*quad(lambda r: 2*r*r*exp(-8*(r*r-s)**2), 0, 3.5, epsabs=0, epsrel=1e-12)[0]

# ---------------------------------------------------------------- the iterated path (Sections 5 and 6 of proof.md)
P = 10
gx = np.polynomial.legendre.leggauss(P)[0]; nod = np.concatenate([[-1], gx])
Vi = np.linalg.inv(np.vander(nod, increasing=True))
dV = np.array([[k*x**(k-1) if k else 0. for k in range(P+1)] for x in nod]); Df = dV@Vi
Dn, D0 = Df[1:, 1:], Df[1:, 0]; In = np.linalg.inv(Dn); Eo = np.ones(P+1)@Vi
Dg = np.array([[k*x**(k-1) if k else 0. for k in range(P)] for x in gx])@np.linalg.inv(np.vander(gx, increasing=True))
class Path:
    """levels 0..K of the iteration on a periodic lattice with N sites, collocation in time"""
    def __init__(self, m, fac, K, Ly, s0=-1.2, vol=8.0, seed=None):
        self.m, self.K, self.vol = m, K, vol; self.d = 1/m; self.q = self.d**2; self.E = self.d**4
        N = int(Ly*m*m); N += N % 2; self.N = N; L = N*self.q; y = np.arange(N)*self.q-L/2
        A = AS*fac*np.exp(-(L/pi*np.sin(pi*y/L))**2/3)
        if seed is not None:                              # random Gaussian envelope with the spectrum of U_m, scaled to sup|A| = fac A_*
            g = np.random.default_rng(seed); A = 0*y
            for n in range(int(4*L/pi)):
                w = 2*pi*n/L; A += exp(-3*w*w/8)*(g.normal()*np.cos(w*y)+g.normal()*np.sin(w*y))
            A *= AS*fac/np.abs(A).max()
        self.w = 2*pi*np.fft.rfftfreq(N, 1/N)/L; self.cut = 12.
        self.s = s0; X, Y = self.d*A*phi(s0), self.d**3*A*psi(s0)
        self.st = [(X, Y, 0*A) for _ in range(K+1)]; self.Z = 0*A; self.rec = []
    def Dd(self, f): return (2*f-np.roll(f, 1, -1)-np.roll(f, -1, -1))/4
    def fil(self, f): return np.fft.irfft(np.fft.rfft(f, axis=-1)*(self.w < self.cut), self.N, axis=-1)
    def F(self, X, Z, Y, Q, Xt, Zt, u):
        o = []
        for g in (1, -1):
            a, b = g*X+Z, g*Y+Q; o.append((u-b)**3/(1+a)**6*(g*Xt+Zt)+(-b-u*(2*a+a*a))/(1+a)**2)
        return (o[0]-o[1])/2, (o[0]+o[1])/2
    def ode(self, X0, Y0, Z, Zt, Q, f, s, h, lead):
        m = self.m; T = 2/(h*m*m); u = (.5-self.q*s)[:, None]; X = np.repeat(X0[None], P, 0); rg = range(P)
        for it in range(40):
            Y = Y0+self.E/T*(In@X); Xt = T*(Dn@X+D0[:, None]*X0)
            if lead:
                R = 1.; G = Xt-self.q*(-16*s[:, None]*X+16*m*m*X**3)-self.vol*Y; J = -self.q*(-16*s[:, None]+48*m*m*X*X)
            else:
                G = self.F(X, Z, Y, Q, Xt, Zt, u)[0]+X+f; p, n = 1+X+Z, 1-X+Z; vp, vn = u-Y-Q, u+Y-Q
                Rp, Rn = vp**3/p**6, vn**3/n**6; R = (Rp+Rn)/2
                J = 1+(-6*Rp/p*(Xt+Zt)-2*vp/p**3-6*Rn/n*(Xt-Zt)-2*vn/n**3)/2
            M = (R*np.ones_like(X)).T[:, :, None]*(T*Dn)[None]; M[:, rg, rg] += J.T
            dX = -np.linalg.solve(M, G.T[:, :, None])[:, :, 0].T; X = X+dX
            if np.abs(dX).max() < 3e-13*np.abs(X).max(): break
        return X, Y0+self.E/T*(In@X), T*(Dn@X+D0[:, None]*X0)
    def panel(self, h):
        m, K = self.m, self.K; sn = self.s+(gx+1)*h/2; u = (.5-self.q*sn)[:, None]; T = 2/(h*m*m); new = []; lev = []
        for n in range(K+1):
            X0, Y0, Q0 = self.st[n]; Z = Zt = Q = f = np.zeros((P, self.N))
            if n:
                Z = self.fil(-self.Dd(Fe)); Zt = T*(Dg@Z); Q = Q0+self.E/T*(In@Z); g = X; f = 0
                for i in range(K): g = self.Dd(g); f = f+g
            X, Y, Xt = self.ode(X0, Y0, Z, Zt, Q, f, sn, h, n == 0); X = self.fil(X)
            Fo, Fe = self.F(X, Z, Y, Q, Xt, Zt, u); lev.append((X, Z, Fo, Fe, Y, Q))
            e = lambda v0, v: Eo[0]*v0+Eo[1:]@v
            new.append((e(X0, X), e(Y0, Y), e(Q0, Q)))
        self.st = new; self.s += h; self.Z = Z[-1]
        L = 1+m*max(np.abs(new[0][0]).max(), 0)
        dif = [np.abs(lev[n][0]-lev[n-1][0]).max()*m**(2*n+1)/L**3 for n in range(1, K+1)]
        res = [max(np.abs(X+Fo-self.Dd(Fo)).max(), np.abs(Z+self.Dd(Fe)).max()) for X, Z, Fo, Fe, _, _ in lev]
        self.last = lev[-1]; self.lastu = u; self.rec.append((self.s, dif, res))
    def mx(self, n): return np.abs(self.st[n][0]).max()
    def run(self, stop, smax, restart, cs=.008, hmax=.05):
        while self.s < smax-1e-12:
            H = self.m*max(self.mx(n) for n in range(self.K+1)); self.cut = 12+25*H
            self.panel(min(hmax, cs/max(H, 1e-9)**2, smax-self.s))
            if restart: self.st = [tuple(v.copy() for v in self.st[-1]) for _ in range(self.K+1)]
            if self.mx(self.K) >= stop or (not restart and self.mx(0) >= stop): return True
        return False

# ================================================================ claim 1: consistency of the threshold prediction
def alternating_threshold(m, s0=-1.2):
    """smallest amplitude/A_* for which equation (1.5) reaches 1/4 by T, data prescribed at s0"""
    d = 1/m; f0, g0 = d*AS*phi(s0), d**3*AS*psi(s0)
    def f(s, v):
        x, y = v; u = .5-d*d*s; R = lambda a, b: (u-b)**3/(1+a)**6
        return [((2*u-1)*x+(1+x*x)*y+2*x**3-x**5)/((1-x*x)**2*(R(x, y)+R(-x, -y))/2)*m*m, x*d*d]
    ev = lambda s, v: v[0]-.25
    ev.terminal = True
    hit = lambda A: len(solve_ivp(f, [s0, 0], [A*f0, A*g0], method='LSODA', rtol=1e-10, atol=1e-18, events=ev).t_events[0]) > 0
    lo, hi = .5, 9.
    for _ in range(24): md = (lo+hi)/2; lo, hi = (lo, md) if hit(md) else (md, hi)
    return (lo+hi)/2
def claim1():
    # finite-size shift of the threshold, so that the amplitudes below can be judged
    ms = (6, 10, 20, 40, 80, 160); th = [alternating_threshold(m) for m in ms]; ex = [(t-1)*m*m for t, m in zip(th, ms)]
    note("finite-size threshold / A_* of alternating data prescribed at s=-1.2, m=6,10,20,40,80,160:", " ".join("%.4f" % t for t in th), " excess times m^2:", " ".join("%.1f" % e for e in ex))
    shift = all(60 < e < 100 for e in ex[1:]) and all(th[i+1] < th[i] for i in range(5)) and 1 < th[-1] < 1.004 and all(abs(t-r) < .005 for t, r in zip(th, (4.60, 1.82, 1.17, 1.04, 1.01)))
    full = True
    for fac in (5., .8):                                   # original equations on the full ring of the question
        a, b = direct(6, fac, 12, 0., 1e-6, seed=1, stop=.25); full &= len(a) == 432 and (a.min() < -.2499) == (fac > 1)
        note("original equations, full ring m=6, N=2m^3=%d, random envelope, sup|A|=%.1f A_*: smallest width %.4f by T" % (len(a), fac, 1+a.min()))
    K = 3; g = []; note("the next lines use the iterated path of order 3, not the original equations")
    for fac in (1.3, 0.85):
        p = Path(20, fac, K, 6); hit = p.run(.05, 0., False) and p.run(.25, 0., True); g.append((fac, hit, p.s, p.mx(K)))
    for f, h, s, x in g: note("localized peak, m=20, amplitude %.2f A_*: departure 1/4 %s before T (s=%.5f, departure %.4f)" % (f, "reached" if h else "not reached", s, x))
    # a wide range of fixed departures: 0.6 at the same peak
    p = Path(16, 1.45, K, 5); h6 = p.run(.05, 0., False) and p.run(.6, 0., True, cs=.004)
    note("localized peak, m=16, amplitude 1.45 A_*: departure 0.6 %s (s=%.5f)" % ("reached" if h6 else "not reached", p.s))
    good = shift and full and g[0][1] and not g[1][1] and h6
    for seed, fac in ((1, 1.6), (2, 1.6), (1, .8), (2, .8)):      # the full ring of the question, N=2m^3, random envelope
        p = Path(12, fac, K, 24, seed=seed); hit = p.run(.05, 0., False) and p.run(.25, 0., True); good &= hit == (fac > 1) and p.N == 2*12**3
        note("random envelope, m=12, N=2m^3=%d, seed %d, sup|A|=%.1f A_*: departure 1/4 %s before T (s=%.5f, departure %.4f)" % (p.N, seed, fac, "reached" if hit else "not reached", p.s, p.mx(K)))
    return good

# ================================================================ claim 2: orders of the iteration, exact splitting, true array
def splitting():
    import random
    rn = random.Random(5); N = 12; f = [Fr(rn.randint(-99, 99), 100) for _ in range(N)]
    Dm = lambda v: [(2*v[j]-v[(j+1) % N]-v[j-1])/4 for j in range(N)]
    a = Dm([(-1)**j*f[j] for j in range(N)]); g = Dm(f); good = all(a[j] == (-1)**j*(f[j]-g[j]) for j in range(N))
    for _ in range(50):                                   # identity (1.4) and the mean-free form of the model
        u, x, y = (Fr(rn.randint(1, 60), 100) for _ in range(3))
        po = ((u-y)/(1+x)**2-(u+y)/(1-x)**2)/2
        good &= po+x == -((2*u-1)*x+(1+x*x)*y+2*x**3-x**5)/(1-x*x)**2
    return good
def direct(m, fac, Ly, s1, tol, seed=None, stop=None):
    """original equations (h,V) of a small ring, stiff solver, from s=-1.2 to s1 or to departure stop.
    The splitting is used only for the small slow part of the starting data."""
    d = 1/m; E = d**4; N = int(Ly*m*m); N += N % 2; L = N*d*d; j = np.arange(N); y = j*d*d-L/2; s0 = -1.2; sg = (-1.)**j
    A = AS*fac*np.exp(-(L/pi*np.sin(pi*y/L))**2/3); k = 2*pi*j/N; iv = np.zeros(N); iv[1:] = 1/np.sin(k[1:]/2)**2
    r = np.fft.ifft(iv).real; Am = r[(j[:, None]-j[None]) % N]
    # slow part of the entry data: relax it with the path value (Z) computed by the iteration at s0
    p = Path(m, fac, 3, Ly, seed=seed); p.panel(1e-3); X, Z, _, _, Y, Q = p.last; s0 = p.s-1e-3+(gx[-1]+1)*5e-4
    a0 = sg*X[-1]+Z[-1]; b0 = sg*Y[-1]+Q[-1]; t0 = s0*m*m
    sc = np.concatenate([np.ones(N), np.full(N, d*d)])
    def rhs(t, v):
        one = v.ndim == 1; v = v.reshape(2*N, -1); a = v[:N]; b = v[N:]*d*d; u = .5-E*t
        Ri = (1+a)**6/(u-b)**3; w = (-b-u*(2*a+a*a))/(1+a)**2+Am@a
        c = (Ri*w).sum(0)/Ri.sum(0); da = Ri*(c-w); o = np.concatenate([da, E*a/d/d]); return o[:, 0] if one else o
    v0 = np.concatenate([a0, b0/d/d])
    ev = lambda t, v: v[:N].min()+(stop or 2.)
    ev.terminal = True
    r = solve_ivp(rhs, [t0, s1*m*m], v0, method='Radau', rtol=tol, atol=tol*1e-7, vectorized=True, events=ev)
    return r.y[:N, -1], r.y[N:, -1]*d*d
def claim2(vol=8.0, quiet=False):
    tab = []; res = []
    for m in (14, 20, 28):
        p = Path(m, 1.3, 3, 6, vol=vol); p.run(9, -.3, False); tab.append(p.rec[-1][1]); res.append(p.rec[-1][2])
        if not quiet: note("m=%d s=-0.3: sup|X^n-X^(n-1)| m^(2n+1)/Lambda^3 for n=1,2,3:" % m, " ".join("%.3f" % v for v in tab[-1]), " residuals n=0..3:", " ".join("%.1e" % v for v in res[-1]))
    t = np.array(tab); spread = (t.max(0)/t.min(0)).max(); r = np.array(res)
    order = np.log(r[0]/r[2])/log(2.0)
    if not quiet: note("spread of the normalized corrections over m: %.3f, observed residual orders in 1/m for n=0..3: %s" % (spread, " ".join("%.2f" % v for v in order)))
    return spread < 1.8 and all(order[n+1] > order[n]+1.5 for n in range(3))
def claim2b(tol=1e-8):
    m, fac, Ly = 10, 1.9, 4; er = []; s1 = None
    for K in (4, 3, 2):
        p = Path(m, fac, K, Ly); p.run(.05, .2, False)
        if s1 is None:
            hit = p.run(.25, .2, True); s1 = p.s; a, b = direct(m, fac, Ly, s1, tol)
        else: p.run(9., s1, True)
        er.append(np.abs(a-((-1.)**np.arange(p.N)*p.st[-1][0]+p.Z)).max())
    note("m=10 ring of %d sites, stiff integration of the original equations to departure %.4f (s=%.5f): max distance to the path of order 2, 3, 4:" % (p.N, np.abs(a).max(), s1), " ".join("%.1e" % v for v in er[::-1]))
    return hit and np.abs(a).max() > .25 and er[0] < 5e-6 and er[1] < er[2]/5 and er[0] < er[1]/5

# ================================================================ claim 3: energy inequality
def claim3():
    g = np.random.default_rng(1); worst = -9.; cnt = 0; coer = 9.
    R = lambda a, b, u: (u-b)**3/(1+a)**6; p = lambda a, b, u: (u-b)/(1+a)**2; mx = lambda f: np.abs(f).max(); nn = np.linalg.norm
    x, w = np.polynomial.legendre.leggauss(12)
    for tr in range(3000):
        N = 2*int(g.integers(2, 30)); j = np.arange(N); k = 2*pi*j/N; iv = np.zeros(N); iv[1:] = 1/np.sin(k[1:]/2)**2
        A = np.fft.ifft(iv).real[(j[:, None]-j[None]) % N]; c0 = lambda f: f-f.mean(); pw = lambda a, b: 10**g.uniform(a, b)
        E = pw(-6, -2); u = g.uniform(.5, 1) if g.random() < .5 else .5+pw(-6, -1)
        a0 = c0(pw(-3, -.3)*((-1.)**j*(1+.3*np.cos(k*g.integers(0, 3)))/1.3+g.uniform(0, .1)*g.normal(size=N)))
        e = c0(pw(-4, -.7)*g.normal(size=N)*(1 if g.random() < .5 else (-1.)**j)); b0 = c0(pw(-4, -1)*g.normal(size=N)/3)
        dd = c0(pw(-5, -1)*g.normal(size=N)/3); at = c0(pw(-5, -.5)*g.normal(size=N)/3); r = c0(pw(-5, -1)*g.normal(size=N)); a, b = a0+e, b0+dd
        if max(mx(a), mx(a0)) > .5 or max(mx(b), mx(b0)) > .25: continue
        cnt += 1; f = -((R(a, b, u)-R(a0, b0, u))*at+p(a, b, u)-p(a0, b0, u)+A@e+r); Ri = 1/R(a, b, u); et = Ri*(f-(Ri*f).sum()/Ri.sum())
        t = np.outer((x+1)/2, e); W = w[:, None]/2*e; Rt = R(a0+t, b, u); Y2 = 2*(W*t*Rt).sum()/u**3; Y = sqrt(Y2)
        dY2 = 2*(e*R(a, b, u)*et).sum()/u**3+2*(W*t*(-6*Rt/(1+a0+t)*at-3*Rt/(u-b)*(E*a+E))).sum()/u**3+3*E/u*Y2
        lam = (2*u-1)/u**3; M = E+mx(at)+mx(b)+lam*(mx(a0)+mx(e))+mx(a0)**2+mx(e)**2+mx(a0+np.roll(a0, -1))
        worst = max(worst, (dY2/2/Y-lam*Y)/(M*Y+nn(dd)+nn(r))); coer = min(coer, (e@A@e-e@e-((e+np.roll(e, -1))**2).sum()/4)/(e@A@e))
    note("%d random cases with departures up to 1/2: largest observed constant %.3f, smallest coercivity margin %.1e" % (cnt, worst, coer))
    return worst < 30 and coer > -1e-9 and cnt > 1000

# ================================================================ claim 4: linear transfer to s=-B
def claim4():
    good = True; mp.mp.dps = 30
    # exact factor 1/2 in L(0) and expansion coefficients 3/8 and 8 by exact differentiation of the exponent
    Ex = lambda al, x: -2+al/2+2/(mp.mpf(1)/2+x)-al/(2*(mp.mpf(1)/2+x)**2)
    good &= abs(Ex(1, 0)-mp.mpf(1)/2) < 1e-25
    good &= abs(mp.diff(lambda x: Ex(1, x), 0, 2)/2+8) < 1e-9 and abs(mp.diff(lambda t: Ex(mp.sec(t/2)**2, 0), 0, 2)/2+mp.mpf(3)/8) < 1e-9
    prev = None
    for S in (3., 6., 12.):               # stop at s=-S, delta=0.001: ratio of the exact transfer to the claimed formula
        d = 1e-3; E = d**4; er = []
        for om in (0., 1., 2.):
            al = 1/np.cos(om*d*d/2)**2
            # Riccati variable rho=(g/f)/(E), integrated in v=u from 1 down to 1/2+d^2 S, with log f minus the explicit exponent
            f = lambda l, y: [-np.exp(l)*(1-((2*(.5+np.exp(l))-al)*y[0]+E*y[0]**2)/(.5+np.exp(l))**3)/E, -np.exp(l)*y[0]/(.5+np.exp(l))**3]
            r = solve_ivp(f, [log(.5), log(d*d*S)], [0., 0.], method='Radau', rtol=1e-10, atol=1e-12)
            rho, lf = r.y[0, -1], r.y[1, -1]; u0 = .5+d*d*S
            er += [abs(np.exp(lf)*d*sqrt(2*S)-1), abs(rho*E*16*S/d**2-1)]
        note("stop s=-%g: relative errors of the transfer formulas times s^2: max %.4f" % (S, max(er)*S*S)); good &= max(er)*S*S < .2
    for r in (4., 8., 16.):
        I = lambda b: mp.quad(lambda t: t**b*mp.exp(-16*r*t-8*t*t), [0, .01, .1, 1, 3]); cc = mp.sqrt(2/mp.pi)
        e1 = 2*cc*I(-.5)*mp.sqrt(2*r)-1; e2 = 2*I(.5)/I(-.5)*16*r-1; good &= max(abs(e1), abs(e2))*r*r < .2
    s = -.7; h = 1e-4; good &= abs((phi(s+h)-phi(s-h))/(2*h)+16*s*phi(s)-8*psi(s)) < 1e-5 and abs((psi(s+h)-psi(s-h))/(2*h)-phi(s)) < 1e-6
    return good

# ================================================================ claim 5: shooting margins and growth of perturbations
def shot(A, s0=-2.5, Hc=200., end=0.):
    # H up to Hc, then S=H^-2. Returns (H at 0 or None, explosion time or None)
    ev = lambda s, y: y[0]-Hc; ev.terminal = True
    r = solve_ivp(lambda s, y: [-16*s*y[0]+8*y[1]+16*y[0]**3, y[0]], [s0, end], [A*phi(s0), A*psi(s0)], method='DOP853', rtol=1e-12, atol=1e-40, events=ev)
    if not len(r.t_events[0]): return r.y[0, -1], None
    s, W = r.t[-1], r.y[1, -1]; e2 = lambda s, y: y[0]; e2.terminal = True
    q = solve_ivp(lambda s, y: [32*s*y[0]-16*y[1]*max(y[0], 0)**1.5-32, max(y[0], 1e-9)**-.5], [s, end], [Hc**-2, W], method='DOP853', rtol=1e-11, atol=1e-16, events=e2)
    return (q.y[0, -1]**-.5, None) if not len(q.t_events[0]) else (None, q.t_events[0][0])
def claim5():
    lo, hi = .2, .4
    for _ in range(36):
        md = (lo+hi)/2; lo, hi = (md, hi) if shot(md)[1] is None else (lo, md)
    note("threshold by bisection: %.9f (not used in the proof)" % ((lo+hi)/2)); As = (lo+hi)/2; good = abs(As-AS) < 1e-7
    r1, r2 = [], []
    for t in (.02, .01, .005, .0025): r1.append(shot(As-t)[0]*sqrt(t)); r2.append(-shot(As+t)[1]/t)
    note("H(0) sqrt(tau) below threshold:", " ".join("%.4f" % v for v in r1), " |explosion time|/tau above:", " ".join("%.4f" % v for v in r2))
    good &= max(r1)/min(r1) < 1.2 and max(r2)/min(r2) < 1.2 and min(r2) > 0
    # growth factor (4.10): exp(int 48 H^2) against the cube of the amplitude ratio, on the supercritical shot
    f = lambda s, y: [-16*s*y[0]+8*y[1]+16*y[0]**3, y[0], 48*y[0]**2]; ra = []
    for Hc in (10., 100., 1000.):
        ev = lambda s, y: y[0]-Hc; ev.terminal = True
        r = solve_ivp(f, [-1, 0], [(As+.02)*phi(-1), (As+.02)*psi(-1), 0], method='DOP853', rtol=1e-11, atol=1e-20, events=ev); ra.append(exp(r.y[2, -1])/(1+Hc)**3)
    note("growth factor / Lambda^3 at H=10,100,1000:", " ".join("%.4f" % v for v in ra)); return good and max(ra)/min(ra) < 3

def strips():
    """Lemma 4.2: S=H^-2 on real and complex points of a two-peak profile, cubic equation, amplitude up to H=1000"""
    prof = lambda y: 1.25*AS*(np.exp(-y*y/3)-.97*np.exp(-(y-4)**2/3)); e = 1e-5; out = []
    # the grid must contain the true maximum, since the lemma concerns times before the first explosion
    pk = minimize_scalar(lambda y: -prof(y), bounds=(-.3, .3), method='bounded', options=dict(xatol=1e-10)).x
    x = np.sort(np.concatenate([[pk], np.linspace(-1.5, 5.5, 141), pk+np.geomspace(1e-4, .5, 40), pk-np.geomspace(1e-4, .5, 40)])); n = len(x)
    ys = np.concatenate([x, x+e, x-e]).astype(complex); etas = [.25, .5, 1., 2.]
    for Hc in (10., 100., 1000.):
        pts = np.concatenate([ys]+[x+1j*c/(10*(1+Hc)) for c in etas]+[x-1j*c/(10*(1+Hc)) for c in etas]); M = len(pts); A = prof(pts)
        f = lambda s, v: np.concatenate([-16*s*v[:M]+8*v[M:]+16*v[:M]**3, v[:M]])
        ev = lambda s, v: np.abs(v[:n]).max()-Hc; ev.terminal = True
        r = solve_ivp(f, [-1, 0], np.concatenate([A*phi(-1), A*psi(-1)]), method='DOP853', rtol=1e-12, atol=1e-13, events=ev)
        if not len(r.t_events[0]): return False
        H = r.y[:M, -1]; S = H**-2.; S0, Sp, Sm = S[:n].real, S[n:2*n].real, S[2*n:3*n].real; big = np.abs(H[:n]) > 3
        Sy = (Sp-Sm)/(2*e); a = np.max((Sy**2/S0)[big]); b = np.max(np.abs(Sy[big])); C = S[3*n:].reshape(8, n)
        dv = np.max(np.abs(C-S0)[:, big]/S0[big], axis=1); out.append((Hc, a, b)+tuple(np.maximum(dv[:4], dv[4:])))
    for o in out: note("H=%g: max S_y^2/S = %.3f, max |S_y| = %.3f, max |S(x+i eta)-S(x)|/S for |eta| Lambda = 0.025, 0.05, 0.1, 0.2: %.3f %.3f %.3f %.3f" % o)
    # the lemma asserts bounds uniform in H and a deviation proportional to the strip width, not particular constants
    t = np.array(out)[:, 1:]; uniform = (t.max(0)/t.min(0)).max() < 1.3; lin = all(1.8 < o[i+1]/o[i] < 2.2 for o in out for i in (3, 4, 5))
    return uniform and lin

# ================================================================ claim 6: extreme value law
def fact_ratio(B, power=1.0):
    """E N(N-1)/E N for upcrossings of level v in a block of length B^3, covariance exp(-h^2/3), plus the opposite-sign term"""
    from scipy.special import erf
    b2 = 2*(B+log(2*sqrt(2/3)/pi)); v = sqrt(b2); l2 = 2/3; Ph = lambda t: .5*(1+erf(t/sqrt(2))); ph = lambda t: np.exp(-t*t/2)/sqrt(2*pi)
    def dens(h):
        r = np.exp(-h*h/3); r1 = -2*h/3*r; w = 1-r*r; sig2 = l2-r1*r1/w; mu = -r1*v/(1+r); sig = np.sqrt(sig2)
        # E[X^+ Y^+] <= sqrt(E X^2) sqrt(E (Y^+)^2) for means mu, -mu
        t = -mu/sig; Yp = sig2*((1+t*t)*Ph(t)+t*ph(t)); up = np.sqrt((mu*mu+sig2)*np.maximum(Yp, 0))
        lo = np.exp(-v*v/(1+r)+v*v/2)/(2*pi*np.sqrt(w)); m2 = -r1*v/(1-r); op = (m2*m2+sig2)*np.exp(-v*v/(1-r)+v*v/2)/(2*pi*np.sqrt(w)); return up*lo, op
    ell = B**3; h = np.concatenate([np.geomspace(1e-3, 1, 4000), np.linspace(1, 12, 4000)[1:]]); a, o = dens(h); I = np.trapezoid(a, h), np.trapezoid(o, h)
    tail = ell*((l2/ (2*pi))/(2*pi)+l2/(2*pi))*exp(-v*v/2)*1.01      # h>12: independence up to rounding
    return (2*2*I[0]+2*I[1]+4*tail)/(2*sqrt(l2)/(2*pi))
def claim6(Gc=3.0, quiet=False):
    G = (Gc*pi)**-.25; k = quad(lambda w: exp(-.75*w*w), -9, 9)[0]/(2*pi); good = abs(k/G**2-1) < 1e-10
    rng = np.random.default_rng(7); m = 2000; n = np.arange(0, int(log(m)*m/pi)+1); om = pi*n/m; M = 2**15; cnt = np.zeros(3); tot = 6000; zz = (-.5, 0., 1.)
    bm = sqrt(2*log(2*m*sqrt(2/3)/pi)); amp = np.exp(-3*om**2/8)/(G*sqrt(2*m))
    for i in range(0, tot, 100):
        c = (rng.normal(size=(100, len(n)))+1j*rng.normal(size=(100, len(n))))/sqrt(2)*amp; c[:, 0] = rng.normal(size=100)*amp[0]
        f = np.zeros((100, M//2+1), complex); f[:, :len(n)] = c; sup = np.abs(np.fft.irfft(f, M, axis=1)*M).max(1)
        for q, z in enumerate(zz): cnt[q] += (sup > bm+z/bm).sum()
    emp = cnt/tot; th = [1-exp(-exp(-z)) for z in zz]
    if not quiet: note("m=2000, 6000 samples of sup|U_m|: exceedance frequencies", " ".join("%.3f" % v for v in emp), " limits", " ".join("%.3f" % v for v in th))
    good &= max(abs(emp-th)) < .06
    rr = [fact_ratio(B) for B in (20, 40, 80, 160)]
    if not quiet: note("upper bound for E N(N-1)/E N per block at log m = 20, 40, 80, 160:", " ".join("%.1e" % v for v in rr))
    return good and rr[-1] < 1e-3 and all(rr[i+1] < rr[i] for i in range(3))

which = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5, 6, 0]
for w in which:
    t = time.time()
    if w == 1: g = claim1(); report(1, g, "limit theorem proved in proof.md. Tested here: (a) original equations on the full ring m=6, N=432, one random envelope at 5 A_* and 0.8 A_*. (b) iterated path of order 3 only: single peaks at m=20, departure 0.6 at m=16, random envelopes at m=12, N=3456. Amplitudes above A_* were chosen above the finite-size threshold, which exceeds A_* by 60/m^2 to 100/m^2 (relative) for alternating data at m=10 to 160")
    if w == 2: s = splitting(); g = claim2(); h = claim2b(); report(2, s and g and h, "exact splitting identities, order of the corrections in 1/m^2, residual orders, convergence to a direct solution of the original equations at departure 1/4. The bounds for all m are proved in proof.md")
    if w == 3: report(3, claim3(), "energy inequality with constant 30 on random arrays with departures up to 1/2. The inequality is proved in proof.md")
    if w == 4: report(4, claim4(), "transfer formulas and entrance asymptotics, errors of relative size below 0.2/s^2 in the tested cases. Proved in proof.md")
    if w == 5: a = claim5(); b = strips(); report(5, a and b, "strip lemma for a two-peak profile: quantities stable within a factor 1.3 for H=10 to 1000 and linear in the strip width. Also linear margins of near-critical shots and cubic growth of perturbations, floating point. Proved in proof.md, with the existence and uniqueness of A_*")
    if w == 6: report(6, claim6(), "variance normalization, simulated law of sup|U_m| within 0.06, second factorial moment ratio decreasing. Proved in proof.md, with the crossing formulas")
    if w == 0:
        a = claim2(vol=7.0, quiet=True); b = claim6(Gc=2.0, quiet=True); ok[0] = not a and not b
        print("NEGATIVE CONTROLS: %s  [volume coefficient 7 instead of 8 in level 0 must fail claim 2: %s. G=(2 pi)^(-1/4) must fail claim 6: %s]" % ("PASS" if ok[0] else "FAIL", "rejected" if not a else "accepted", "rejected" if not b else "accepted"))
    print("    time %.1f s" % (time.time()-t), flush=True)
print("total %.1f s, %s" % (time.time()-T0, "ALL PASS" if all(ok.values()) else "SOME FAILED")); sys.exit(0 if all(ok.values()) else 1)
