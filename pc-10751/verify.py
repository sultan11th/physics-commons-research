#!/usr/bin/env python3
"""Checks for the explicit limit-cycle bound of even-degree Lienard systems.
Run: python3 -I verify.py     (numpy, scipy, mpmath, one core, a few minutes)

What is checked and how:
 CLAIM 1  the chain of explicit constants of proof.md, in outward rounded interval arithmetic, on a grid of (n, C),
          and the comparison 8 n W <= Q of Section 9 (ii) for all even n >= 4 and all C >= 0 in exact arithmetic
 CLAIM 2  the large-cycle lemma: an exact rational identity for kappa_j, and numerical tests of Lemmas 4 to 6
 CLAIM 3  the node case |a_1| >= 1: numerical test of the threshold lemma and of dH/dV = exp(-I)
 CLAIM 4  the case |a_1| <= 1 near the centre: numerical test of the lower bound
 CLAIM 5  the two zero-counting lemmas: numerical tests
The theorem itself, for all n and C, rests on the written proof. The sampled tests are not proofs."""
import sys, math
from fractions import Fraction as Fr
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
import mpmath as mp
from mpmath import iv
iv.prec = 200; mp.mp.dps = 50
rng = np.random.default_rng(10751)
NEG = []      # negative controls: every entry must be True (the wrong input was rejected)

def hi(x): return mp.mpf(x.b)
def lo(x): return mp.mpf(x.a)

# ------------------------------------------------------------------ CLAIM 1
def chain(n, C):
    """Returns an upper bound of ln ln ln N and a list of (name, truth value). All quantities are intervals."""
    ok = []
    def le(name, x, y): ok.append((name, hi(x) <= lo(y)))
    I = iv.mpf; ln = iv.log; ex = iv.exp
    l = n//2; c = I(C) + 1; b = 10*n*n*c; M = (4*b)**n; e4 = ex(4*iv.pi)
    # small constants used in Lemmas 3 to 6, each at its worst case in the lemma
    al = I(1)/(8*n); th = I(1)/(16*n); psi = I(1)/(2*n)
    le('|y| decreases at rate >= 0.998', I('0.998'), iv.cos(al+th))
    le('small x: |F| <= 0.26|y|', (1+I(1)/(10*n))/4 + I(1)/(10*n)/I(4)**n, I('0.26'))
    le('small x: growth >= 0.7', I('0.7'), iv.cos(psi+al+th) - I('0.26'))
    le('tangent of the path', iv.tan(th)/(1-1/(4*iv.cos(th))), iv.tan(2*th))
    le('sector condition', I(1)/(10*n), iv.sin(psi/2))
    le('layer integral', I('1.26')*(I('0.99')**(-I(2)/n))*I('0.73'), I('0.94'))
    eps = I('1.01')*c/(I('2.8')*b)
    le('Re(nu k) >= 0.24 n |y|^(1-2/n)', I('0.24'), (iv.cos(al+(n-2)*psi/2)-eps)*I(4)**(-(1-I(2)/n)))
    le('R bound, constant part', 1 + I('1.32')*n*I('0.94') + I('1.32')*I('4.2')*I('1.26'), I(6*n))
    le('R bound, log part', I('1.32')*I('4.2')*I('1.01')*n, I(6*n))
    le('error at x_M', I(1)/(10*n*I('2.8')), I('0.009'))
    le('|x_M| <= 4.1 b', I('1.02')**(I(1)/n)*4, I('4.1')); le('|x_M| >= 3.9 b', I('3.9'), I('0.98')**(I(1)/n)*4)
    le('Lemma 2 strip at the centre', I('0.08'), I('0.163')*I('0.96')-I('0.58')*I('0.04'))
    le('Lemma 2 radius at the centre', ln(100)+2*n*n*5**n*iv.pi/iv.sqrt(I(3)/4), I(8*n*n*5**n))
    le('lower bound of |G_j(0)|', iv.exp(-I(3*n)), 2*iv.pi/(n+1)*iv.exp(-I('1.814')*(n-1)))
    le('rho top', I('1.64')*b + 8*n*b + 12*n, 10*n*b)
    le('E bound', I('0.275')*b + I('0.23')*b/n, I('0.4')*b)
    # bottom part
    r1 = 1/(8*c); sb = r1/e4; eb = sb/(8*c); Lb = 2*c*n*n*(5*b+1)**n; Tb = 1 + 16*c*M/sb; W = Lb*Tb
    ln_inv_db = ln(2/eb) + W                      # ln(1/delta_b)
    ln_inv_rho = ln(20*b*n) + ln_inv_db           # ln(1/rho)
    t = ln(2*Lb*(Tb+1)) + ln_inv_rho
    lnK1 = t + ln(1 + ex(ln(10*n*b) - t))
    lnsa = ln(2) + l*ln(I(32*n**3)) + lnK1; lnY0 = n*(ln(2)+lnsa)
    le('Y_a >= 4M', ln(4*M), n*lnsa)
    le('exp(-Y_a/2) <= delta_b/2', ln(2*(ln(2)+ln_inv_db)), n*lnsa)
    # middle part
    lnidg = I(8*n*n*5**n)                         # ln(1/delta_g)
    lnisp = ln(2*c*e4) + lnidg                    # ln(1/sigma')
    le('b^n + X_0 + 1 <= Y_0/2', ln(2*(b**n+1)+2) , lnY0 - 1)
    le('X_0 small against Y_0', ln(I(8)) + lnsa, lnY0 - 2)
    lnL0 = ln(2*c*n*n) + n*(ln(4+ex(-lnsa)) + lnsa)
    lnT0 = ln(16*c) + lnY0 + lnisp + ln(1+ex(-lnY0))
    U = lnL0 + lnT0                               # ln Z, Z = Lambda_0 T_0
    lnA = ln(ln(16*c)+lnisp + ln(2) + lnY0)       # ln of the part of ln X1 besides Z
    lnlnX1 = U + ln(1+ex(lnA-U))                  # X1 = 2 Y0/eps0
    lnir0 = 2*lnidg + ln(114*c*n) + n*(ln(3)+3)
    extra = ln(I(n)) + ln(2) + n*(ln(3)+3) + n*lnir0
    lnX2 = lnlnX1 + ln(1+ex(ln(extra)-lnlnX1))    # X2 = ln(K/m)
    le('case A has the smaller K/m', ln(27*c), ln(extra) + lnisp)
    # N <= l + (1/2) exp(X1) X2 <= exp(X1 + X2 + l),  ln N <= X1(1+...), so ln ln N <= lnX1 + ln(1+(X2+l)/X1)
    # ln X1 = exp(lnlnX1) is huge, and (X2+l)/X1 <= 1 because lnX2+l+1 <= ln X1
    le('X2 + l <= X1', lnX2 + l + 1, lnlnX1**2/2)   # exp(t) >= t^2/2 for t >= 0
    lnlnlnN = lnlnX1 + ln(1 + ln(2)*ex(-lnlnX1))
    Q = (100*n*n*(I(C)+1))**(3*n)
    le('ln ln ln N <= (100 n^2 (C+1))^(3n)', lnlnlnN, Q)
    le('ln(2 Y_0) <= (100 n^2 (C+1))^(3n)', ln(2)+lnY0, Q)
    le('8 n W <= Q', 8*n*W, Q)
    return lnlnlnN, Q, lnY0, ok

def claim1():
    good = True; cnt = 0
    for n in range(4, 42, 2):
        for C in ('0', '0.5', '1', '3', '10', '1000', '1e9', '1e40'):
            v, Q, y, ok = chain(n, C)
            bad = [nm for nm, t in ok if not t]; cnt += len(ok)
            if bad: good = False; print('   fails', n, C, bad)
            if (n, C) in ((4, '0'), (6, '1')):
                print('   n=%d C=%s: ln ln ln N <= %s, allowed %s, ln Y_0 <= %s' % (n, C, mp.nstr(hi(v)*mp.mpf('1.001'), 4), mp.nstr(lo(Q)*mp.mpf('0.999'), 4), mp.nstr(hi(y)*mp.mpf('1.001'), 4)))
    # Section 9 (ii) for all even n >= 4, b >= 160: Q/(8nW) >= g(n,b) = (1000/20.04)^n b^(n-3)/(2296 n)
    g = lambda n, b: (Fr(1000)/Fr(2004, 100))**n * Fr(b)**(n-3)/(2296*n)
    e4 = Fr(286752); good &= hi(iv.exp(4*iv.pi)) <= 286752
    good &= 128*e4/25600 + Fr(1, 160**2*640**4) <= 1435           # T_b <= 1435 b^2 (4b)^n, uses c <= b/160
    good &= 5+Fr(1, 160) <= Fr(501, 100) and Fr(1435, 5) == 287 and 287*8 == 2296
    good &= g(4, 160) > 10**5                                     # base case, g increases in b as n-3 > 0
    good &= (Fr(1000)/Fr(2004, 100))**2 * 160**2 * Fr(4, 6) > 1   # step n -> n+2, n/(n+2) >= 4/6
    print('   8 n W <= Q for all even n >= 4 and C >= 0: base value %d, step factor above 1 (exact)' % int(g(4, 160)))
    # negative controls: the exponent n in place of 3n, and a tower that is one level shorter
    v, Q, y, ok = chain(4, '1'); NEG.append(not hi(v) <= lo((iv.mpf(100*16*2))**4))
    NEG.append(not hi(iv.exp(v)) <= lo(Q))
    # n = 2: div(e^{-2y} (y-F, -x)) = -a_1 e^{-2y}:  -F'(x) + 2x + a_1 = 0 for F = x^2 + a_1 x
    for _ in range(50):
        a1, x = Fr(int(rng.integers(-99, 99)), 7), Fr(int(rng.integers(-99, 99)), 5)
        good &= (-(2*x+a1) + 2*x == -a1)
    print('   %d interval inequalities on 152 pairs (n, C)' % cnt)
    return good

# ------------------------------------------------------------------ CLAIM 2
def kappa(n, j): return Fr(n*(j+2-n), n+j-2)

def top(n, C, sabs, args, a):
    """Integrates q = y - F(x) from Y to M for complex data. Returns R = I_top - A, max|arg w|, |x_M|/b."""
    c = C+1; b = 10*n*n*c; M = (4.0*b)**n; al = [0]+list(a)
    F = lambda x: sum(al[i]*x**i for i in range(1, n+1))
    dF = lambda x: sum(i*al[i]*x**(i-1) for i in range(1, n+1))
    k = lambda x: dF(x)/x
    def inv(v):
        x = abs(v)**(1/n)*np.exp(1j*np.angle(v)/n)
        for _ in range(40):
            d = (F(x)-v)/dF(x); x -= d
            if abs(d) < 1e-15*abs(x): break
        return x
    def kd(x, xs):   # (k(x)-k(xs))/(x-xs)
        return sum(i*al[i]*sum(x**p*xs**(i-3-p) for p in range(i-2)) for i in range(3, n+1)) - al[1]/(x*xs)
    def dd(x, xs): return sum(al[i]*sum(x**p*xs**(i-1-p) for p in range(i)) for i in range(1, n+1))
    S = sabs; Y = (S*np.exp(1j*args))**n; D = abs(Y-M); nu = (Y-M)/D
    def f(t, u):
        x = S*np.sqrt(2*u[0]); y = Y-nu*t*S**(2-n); xs = inv(y)
        return [nu*(y-F(x))/S**n, nu*(kd(x, xs)*(x-xs))*S**(2-n)]
    t0 = 1e-9; W0 = nu*Y*t0/S**n
    ev = lambda t, u: abs(2*u[0])**(n/2)*S**n-abs(Y-nu*t*S**(2-n))/4
    ev.terminal = True
    s1 = solve_ivp(f, [t0, 50], np.array([W0, al[1]*S*np.sqrt(2*W0)/Y], complex), method='DOP853', rtol=1e-10, atol=1e-13, events=ev)
    assert s1.success and len(s1.t_events[0])
    mx = max(abs(np.angle(s1.y[0]))); tau1 = s1.t[-1]*S**(2-n); x = S*np.sqrt(2*s1.y[0, -1]); q = Y-nu*tau1-F(x)
    sc = lambda y: n*np.exp((n-2)/n*(np.log(abs(y))+1j*np.angle(y)))
    def g(z, u):
        tau = np.exp(z); y = Y-nu*tau; q = u[0]/sc(y); xs = inv(y); e = -q/dF(xs)
        if abs(e) < 1e-7*abs(xs): e = -q/dd(xs+e, xs); x = xs+e
        else: x = inv(y-q); e = x-xs
        return [tau*((-nu-nu*k(x)*q)*sc(y)-nu*(n-2)/n/y*u[0]), tau*nu*kd(x, xs)*e]
    gr = lambda z, v: (lambda d: [d[0].real, d[0].imag, d[1].real, d[1].imag])(g(z, [v[0]+1j*v[1], v[2]+1j*v[3]]))
    q0 = q*sc(Y-nu*tau1); R0 = s1.y[1, -1]
    tau2 = 300*tau1; s2 = solve_ivp(gr, [np.log(tau1), np.log(tau2)], [q0.real, q0.imag, R0.real, R0.imag], method='Radau', rtol=1e-6, atol=1e-6)
    assert s2.success
    s2.y = np.array([s2.y[0]+1j*s2.y[1], s2.y[2]+1j*s2.y[3]])
    for i in range(0, len(s2.t), 3):
        y = Y-nu*np.exp(s2.t[i]); mx = max(mx, 2*abs(np.angle(inv(y-s2.y[0, i]/sc(y)))))
    # for tau >= tau2 the fast part has decayed, q = -1/k up to a relative error of order 1/(k|y|) < 1e-9
    mx = max(mx, *(2*abs(np.angle(inv(Y-nu*tau))) for tau in np.linspace(tau2, D, 50))); qf = lambda y: -1/k(inv(y))
    steady = abs(s2.y[0, -1]/sc(Y-nu*tau2)/qf(Y-nu*tau2)-1)
    assert steady < 1e-3
    def h(z):   # the point at distance e^z from M on the path
        d = np.exp(z); y = M+nu*d; xs = inv(y)
        return d*nu*kd(xs, xs)*(-qf(y)/dd(xs, xs))
    pr = [quad(lambda z: getattr(h(z), part), np.log(M)-12, np.log(D-tau2), limit=400, epsabs=1e-7)[0] for part in ('real', 'imag')]
    R = s2.y[1, -1]+pr[0]+1j*pr[1]
    return R, mx, abs(inv(M-qf(M)))/b

def A_slow(n, a, Y, M):
    """A = int (F')^2/x dx between the slow points, closed form, 140 digits."""
    al = [mp.mpf(0)]+[mp.mpmathify(v) for v in a]
    F = lambda x: mp.fsum(al[i]*x**i for i in range(1, n+1)); dF = lambda x: mp.fsum(i*al[i]*x**(i-1) for i in range(1, n+1))
    def inv(v):
        x = mp.root(v, n)
        for _ in range(80):
            d = (F(x)-v)/dF(x); x -= d
            if abs(d) < mp.mpf(10)**(6-mp.mp.dps)*abs(x): break
        return x
    def Phi(x):
        r = al[1]**2*mp.log(x)
        for i in range(1, n+1):
            for j in range(1, n+1):
                if i+j > 2: r += i*j*al[i]*al[j]*x**(i+j-2)/(i+j-2)
        return r
    return Phi(inv(Y))-Phi(inv(M))

def claim2():
    good = True
    # exact: d/da of int_0^X (F')^2/x dx, F = x^n + a x^j, F(X) = Y, at a = 0 equals kappa_j X^(n+j-2)
    for n in range(4, 62, 2):
        for j in range(1, n, 2):
            d = Fr(2*n*j, n+j-2) - Fr(n*n, n)
            good &= d == kappa(n, j) and abs(d) >= Fr(1, 2) and abs(d) <= n
    worst = 0
    for n in (4, 6, 8):
        for _ in range(4):
            C = int(rng.choice([0, 1, 4])); c = C+1; b = 10*n*n*c
            a = [c*np.exp(2j*np.pi*rng.random()) for _ in range(n-1)]+[1]
            s = 4*b*4**(1/n)*10**(0.01+1.2*rng.random())
            R, mx, xm = top(n, C, s, rng.choice([-1, 1])/(16*n*n), a)
            q = abs(R)/(6*n*(1+math.log(s))); worst = max(worst, q)
            good &= q <= 1 and mx <= 1/(2*n) and 3.9 <= xm <= 4.1
    print('   Lemma 5, 12 complex samples: max |R|/(6n(1+log|s|)) = %.3f' % worst)
    worst = wneg = 0; mp.mp.dps = 140
    for n in (4, 6, 8):
        for _ in range(3):
            C = int(rng.choice([0, 1, 4])); c = C+1; b = 10*n*n*c; M = mp.mpf(4*b)**n
            a = [C*mp.expjpi(2*rng.random()) for _ in range(n-1)]+[1]
            s = mp.mpf(4*b*4**(1/n)*(1.01+30*rng.random()))*mp.expj(mp.mpf(1)/(16*n*n)); Y = s**n
            for j in range(1, n, 2):
                h = mp.mpf(10)**(-20); ap = list(a); am = list(a); ap[j-1] += h; am[j-1] -= h
                d = (A_slow(n, ap, Y, M)-A_slow(n, am, Y, M))/(2*h)/s**(n+j-2); k = mp.mpf(kappa(n, j).numerator)/kappa(n, j).denominator
                bd = mp.mpf('0.82')*b/abs(s)+abs(k)*(4*b/abs(s))**(n+j-2)
                worst = max(worst, abs(d-k)/bd)
                wrong = mp.mpf(n*(j+1-n))/(n+j-2)
                if abs(s) > 60*b: wneg = max(wneg, abs(d-wrong)/bd)
    mp.mp.dps = 50; good &= worst <= 1; NEG.append(bool(wneg > 1))
    print('   Lemma 6: max |dA/da_j / s^(n+j-2) - kappa_j| / bound = %s, with a wrong kappa_j: %s' % (mp.nstr(worst, 4), mp.nstr(wneg, 4)))
    # the real flow at moderate height: (I[F]-I[F(-x)])/(a_j s^(n+j-2)) against 2 kappa_j, at s = 3 and s = 6
    w = 0
    for n, j in ((4, 1), (4, 3), (6, 1), (6, 3), (6, 5)):
        v = []
        for s in (3.0, 6.0):
            a = [0.0]*n; a[-1] = 1.0; a[j-1] = 0.01; m = list(a); m[j-1] = -0.01
            v.append((arc(a, s**n)[1]-arc(m, s**n)[1])/(0.01*s**(n+j-2)))
        k2 = float(2*kappa(n, j)); w = max(w, abs(v[1]/k2-1)); good &= abs(v[1]/k2-1) < 0.05 and abs(v[1]-k2) <= abs(v[0]-k2)+1e-3
    print('   real flow at s = 6: largest relative distance of Psi/(a_j s^(n+j-2)) to 2 kappa_j = %.4f' % w)
    return bool(good)

# ------------------------------------------------------------------ arcs of the real system
def arc(a, Y, method='LSODA', rtol=1e-10):
    """Right half arc from (0,Y). Returns (h, I) or None when the arc tends to the origin. a = (a_1..a_n)."""
    a = np.asarray(a, float); n = len(a); pc = np.concatenate([a[::-1], [0.0]]); dc = np.polyder(pc)
    f = lambda t, z: [z[1]-np.polyval(pc, z[0]), -z[0], np.polyval(dc, z[0])]
    e1 = lambda t, z: z[0] if t > 0 else 1.0
    e1.terminal = True; e1.direction = -1
    e2 = lambda t, z: abs(z[0])+abs(z[1])-1e-5
    e2.terminal = True
    s = solve_ivp(f, [0, 1e4], [0.0, Y, 0.0], method=method, rtol=rtol, atol=rtol/100, events=[e1, e2])
    if len(s.t_events[0]) == 0: return None
    z = s.y_events[0][0]
    return (-z[1], z[2]) if z[1] < 0 else None

def claim3():
    good = True; worst = math.inf; found = 0; tries = 0
    while found < 12 and tries < 200:
        tries += 1
        n = int(rng.choice([4, 6])); C = float(rng.choice([3, 5])); a = list(rng.uniform(-C, C, n-1))+[1.0]; a[0] = float(rng.uniform(1, C))
        r1 = 1/(8*(C+1)); am = [(-1)**(i+1)*v for i, v in enumerate(a)]
        ok = lambda Y: (lambda r: r is not None and r[0] > r1)(arc(a, Y))
        if not ok(6.0): continue
        L, H = r1/2, 6.0
        if ok(L): good = False; continue
        for _ in range(36):
            m = (L+H)/2
            if ok(m): H = m
            else: L = m
        hm = arc(am, H)
        found += 1
        good &= H >= 1.6*r1 and hm is not None and hm[0] >= 1.6*r1
        worst = min(worst, hm[0]/r1 if hm else 0)
    good &= found == 12
    print('   node samples with a_1 >= 1: %d, min h_-(Y*)/r_1 = %.3f (proof.md: at least 1.6)' % (found, worst))
    # dH/dV = exp(-I)
    w = 0
    for _ in range(8):
        n = int(rng.choice([4, 6])); a = list(rng.uniform(-1, 1, n-1))+[1.0]; Y = float(rng.uniform(0.3, 1.5)); d = 1e-4
        hp, h0, hm = (arc(a, v, 'DOP853', 1e-12) for v in (Y+d, Y, Y-d))
        lhs = (hp[0]**2-hm[0]**2)/((Y+d)**2-(Y-d)**2); w = max(w, abs(lhs*math.exp(h0[1])-1))
    good &= w < 1e-5
    print('   derivative identity dH/dV = exp(-I): largest relative error %.1e' % w)
    return good

# ------------------------------------------------------------------ CLAIM 4
def claim4():
    good = True; mn = 9e9
    for n in (4, 6, 8, 12):
        for j in range(1, n, 2):
            def gj(b1):
                w = math.sqrt(1-b1*b1/4); T = math.pi/w
                v = quad(lambda t: math.exp(-b1*(T-t))*(math.exp(-b1*t/2)*math.sin(w*t)/w)**(j+1), 0, T)[0]
                return v*math.exp(b1*T/2)
            for a1 in (-1.0, -0.5, 0.0, 0.3, 1.0):
                G = quad(lambda t: gj(t*a1), -1, 1, limit=50)[0]; good &= G >= math.exp(-3*n); mn = min(mn, G)
                # finite difference test of the formula for dg/db_j with the nonlinear system
            if n <= 6:
                e = 1e-5
                for b1 in (-0.7, 0.4):
                    v = [0.0]*n; v[0] = b1; vp = list(v); vm = list(v); vp[j-1] += e; vm[j-1] -= e
                    fd = (arc(vp, 1.0)[0]-arc(vm, 1.0)[0])/(2*e); good &= abs(fd+gj(b1)) < 1e-4*(1+gj(b1))
    print('   min of -G_j(0) over the samples = %.4f' % mn)
    # Lemma 8: for |a_1| <= 1 the arc exits and stays outside the disc of radius exp(-4 pi) min(Y, r_1)
    m8 = math.inf
    for _ in range(30):
        n = int(rng.choice([4, 6, 8])); C = float(rng.choice([1, 3, 10])); a = list(rng.uniform(-C, C, n-1))+[1.0]; a[0] = float(rng.choice([-1, 1, rng.uniform(-1, 1)]))
        r1 = 1/(8*(C+1)); Y = r1*10**rng.uniform(-2, 1); pc = np.concatenate([a[::-1], [0.0]])
        ev = lambda t, z: z[0] if t > 0 else 1.0
        ev.terminal = True; ev.direction = -1
        s = solve_ivp(lambda t, z: [z[1]-np.polyval(pc, z[0]), -z[0]], [0, 1e10], [0.0, Y], method='LSODA', rtol=1e-9, atol=1e-13, events=ev)   # deep wells of F give very long arcs
        good &= len(s.t_events[0]) == 1; m8 = min(m8, np.min(np.hypot(*s.y))/min(Y, r1))
    good &= m8 >= math.exp(-4*math.pi)
    print('   Lemma 8, 30 samples: min r / min(Y, r_1) = %.4f (proof.md: at least exp(-4 pi) = 3.4e-6)' % m8)
    # coefficient bound for polynomials, (1+sqrt 2)^d, tested at the extremal Chebyshev polynomials and at random ones
    for d in range(1, 16):
        co = np.polynomial.chebyshev.cheb2poly([0]*d+[1]); good &= max(abs(co)) <= (1+math.sqrt(2))**d
        for _ in range(20):
            p = rng.normal(size=d+1); s = max(abs(np.polynomial.polynomial.polyval(np.linspace(-1, 1, 4001), p)))
            good &= max(abs(p)) <= (1+math.sqrt(2))**d*s*1.0001
    # displacement near the centre, linear in the odd coefficients
    r = 9e9
    for _ in range(6):
        n = 6; a = np.append(rng.uniform(-1, 1, n-1), 1.0); od = np.array([1, 0, 1, 0, 1, 0]); mm = max(abs(a*od))
        for ep in (1e-1, 1e-2, 1e-3):
            b = a*(1-od)+a*od*ep/mm; bm = b*(1-2*od)
            r = min(r, max(abs(arc(b, Y)[0]-arc(bm, Y)[0]) for Y in (0.1, 0.2, 0.3, 0.4))/ep)
    good &= r > 0
    print('   sup |Delta|/eps on (0, 0.4] for 6 directions and eps = 0.1, 0.01, 0.001: min %.4f' % r)
    return bool(good)

# ------------------------------------------------------------------ CLAIM 5
def claim5():
    good = True
    # log coth(d/2) >= 2 exp(-d), 100 digits
    mp.mp.dps = 100
    for d in np.linspace(0.001, 60, 4000): good &= mp.log(mp.coth(mp.mpf(d)/2)) >= 2*mp.exp(-mp.mpf(d))*(1-mp.mpf(10)**-40)
    mp.mp.dps = 50
    # growth and zeros: products of linear factors on a segment of length D, neighbourhood of width e
    for _ in range(200):
        D = rng.uniform(0.1, 5); e = rng.uniform(0.1, 1); N = int(rng.integers(1, 30)); z = rng.uniform(0, D, N)
        x = np.linspace(0, D, 801); f = lambda w: np.sum(np.log(np.abs(w[:, None]-z[None, :])+1e-300), axis=1)
        ph = np.linspace(-np.pi/2, np.pi/2, 200)
        bd = np.concatenate([x+1j*e, x-1j*e, D+e*np.exp(1j*ph), -e*np.exp(1j*ph)])
        good &= N <= 0.5*math.exp(2*D/e)*(max(f(bd))-max(f(x)))*(1+1e-9)
    # control: with the factor exp(2D/e) replaced by 0.01 the inequality must fail for z^N on a long segment
    D, e, N = 3.0, 0.2, 20; z = np.linspace(0, D, N); x = np.linspace(0, D, 3001)
    f = lambda w: np.sum(np.log(np.abs(w[:, None]-z[None, :])+1e-300), axis=1)
    NEG.append(bool(N > 0.5*0.01*(max(f(np.concatenate([x+1j*e, x-1j*e])))-max(f(x)))))
    # division-derivation: sum c_j s^(e_j)(1+rho_j(s)), rho_j = r_j/s, at most l-1 real zeros beyond 2 s_a
    most = 0
    for n in (4, 6, 8, 10):
        l = n//2; mu = 0.5*(32.0*n**3)**(-(l-1)); ex = [n+2*i-1 for i in range(l)]
        for _ in range(60):
            # zeros of the pure sum planted at u_i = log s_i, then perturbed
            roots = np.sort(rng.uniform(1, 4, l-1)); pol = np.poly(np.exp(2*roots)) if l > 1 else np.array([1.0])
            co = pol[::-1]; rr = rng.uniform(-mu, mu, l)
            u = np.linspace(math.log(2), 6, 6001); s = np.exp(u)
            v = sum(co[i]*np.exp(2*i*u-2*(l-1)*np.maximum(u, 0))*(1+rr[i]/s) for i in range(l))
            nz = int(np.sum(np.sign(v[1:]) != np.sign(v[:-1]))); most = max(most, nz-(l-1)); good &= nz <= l-1
    print('   division-derivation samples: largest (zeros - (l-1)) = %d' % most)
    return bool(good)

if __name__ == '__main__':
    res = []
    texts = ['explicit constants: ln ln ln of the count is at most (100 n^2 (C+1))^(3n) on the grid (interval arithmetic), and 8nW <= Q for all n, C (exact)',
             'large cycles: kappa_j identity (exact), Lemmas 4 to 6 on samples (numerical test)',
             'node case: threshold lemma and derivative identity on samples (numerical test)',
             '|a_1| <= 1: Lemma 8 and the lower bound for the displacement on samples (numerical test)',
             'zero-counting lemmas on samples (numerical test)']
    for i, fn in enumerate((claim1, claim2, claim3, claim4, claim5), 1):
        r = bool(fn()); res.append(r)
        print('CLAIM %d: %s  %s' % (i, 'PASS' if r else 'FAIL', texts[i-1]), flush=True)
    print('negative controls rejected: %d of %d' % (sum(NEG), len(NEG)))
    good = all(res) and all(NEG) and len(NEG) == 4
    print('ALL PASS' if good else 'FAILURE'); sys.exit(0 if good else 1)
