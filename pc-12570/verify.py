#!/usr/bin/env python3
"""Checks for: normal linear stability of the planar interface of Active Model B+.
Run: python3 -I verify.py   (numpy, scipy, sympy). One line per claim, exit code 0 only if all pass.
The theorem is proved in proof.md. This program tests each claim
at sample parameters, independently of the proof. It is an illustration and not a part of the proof."""
import sys, time, random
from fractions import Fraction as Fr
import numpy as np, sympy as sp
from scipy.optimize import brentq
from scipy.linalg import expm, eigvals
T0 = time.time(); RES = {}
def say(*a): print(*a, flush=True)
def claim(n, ok, txt): RES[n] = bool(ok); say('CLAIM %d: %s  %s  [%.0f s]' % (n, 'PASS' if ok else 'FAIL', txt, time.time()-T0))
GX, GW = np.polynomial.legendre.leggauss(60); GX = (GX+1)/2; GW = GW/2

# ---------------------------------------------------------------- profile, scaled problem K=-a=b=1, one parameter nu
class Profile:
    def __init__(s, nu):
        s.nu = nu; mc = 2/3/3**.5
        def G(mu):
            r = s.roots(mu); y = r[0]+(r[2]-r[0])*GX
            return (r[2]-r[0])*np.sum(GW*(y**3-y-mu)*np.exp(-2*nu*(y-r[1])))
        e = 1e-9; s.ends = (G(-mc+e), G(mc-e))
        s.mu = brentq(G, -mc+e, mc-e, xtol=1e-16, rtol=1e-15); s.r = s.roots(s.mu)
        s.D = (3*s.r[0]**2-1, 3*s.r[2]**2-1)
    @staticmethod
    def roots(mu):                      # three real roots of y^3-y=mu, trigonometric formula
        t = np.arccos(np.clip(mu*3*3**.5/2, -1, 1))/3
        return np.sort(2/3**.5*np.cos(t-2*np.pi*np.arange(3)/3))
    def W(s, y):                        # int (f'-mu)e^{-2 nu s}, from the nearer end, no cancellation
        y = np.atleast_1d(y); a, m, b = s.r
        e0 = np.where(y < m, a, b)[:, None]; z = e0+(y[:, None]-e0)*GX
        return ((y-e0[:, 0])*np.sum(GW*(z-a)*(z-m)*(z-b)*np.exp(-2*s.nu*z), axis=1))
    def slope(s, y): return np.sqrt(np.maximum(2*s.W(y), 0))*np.exp(s.nu*np.atleast_1d(y))
    def grid(s, R, n):                  # phi on n+1 equally spaced points of [-R,R], x=0 at the middle root
        h = 2*R/n; N = n//2; sub = max(1, int(np.ceil(h/0.01))); k = h/sub; out = np.zeros(n+1); out[N] = s.r[1]
        for sg in (1, -1):
            d = 0.0; e = s.r[2] if sg > 0 else s.r[0]     # store distance to the end state, keeps relative accuracy
            q = abs(e-s.r[1]); F = lambda q: float(s.dist_slope(q, sg))
            for i in range(1, N+1):
                for _ in range(sub):
                    k1 = F(q); k2 = F(q-k*k1/2); k3 = F(q-k*k2/2); k4 = F(q-k*k3); q -= k*(k1+2*k2+2*k3+k4)/6
                out[N+sg*i] = q
        s.q = out.copy(); s.q[N] = 0
        phi = np.where(np.arange(n+1) > N, s.r[2]-out, s.r[0]+out); phi[N] = s.r[1]
        g = np.array([s.r[1]*0+s.slope(np.array([s.r[1]]))[0] if i == N else s.dist_slope(out[i], 1 if i > N else -1) for i in range(n+1)], float)
        return np.linspace(-R, R, n+1), phi, g
    def dist_slope(s, q, sg):           # phi' as a function of the distance q>0 to the end state
        a, m, b = s.r
        if sg > 0: t = b-q*GX; I = q*q*np.sum(GW*GX*(t-a)*(t-m)*np.exp(-2*s.nu*t)); y = b-q
        else: t = a+q*GX; I = q*q*np.sum(GW*GX*(m-t)*(b-t)*np.exp(-2*s.nu*t)); y = a+q
        return np.sqrt(2*I)*np.exp(s.nu*y)

# ================================================================ CLAIM 1: profile
def ripple_tension(lam, ze):            # sigma_cw of arXiv 2103.15563 eq. (10), K=-a=b=1, psi' = w g
    nu = lam-ze/2; p = Profile(nu); x, f, g = p.grid(12, 600); h = x[1]-x[0]; w = np.exp(-2*nu*f)
    psi = np.cumsum(w*g)*h-w*g*h/2
    return np.sum(w*g*g)*h-1.5*ze*np.sum((psi-(psi[0]+psi[-1])/2)*g*g)*h
def ripple_tension2(lam, ze):           # same quantity, second method: integrals over phi, closed form of psi, no x grid
    nu = lam-ze/2; p = Profile(nu); a, m, b = p.r; psi = lambda y: -np.expm1(-2*nu*y)/(2*nu); tot = 0
    for lo, hi in ((a, m), (m, b)):
        y = lo+(hi-lo)*GX; tot += (hi-lo)*np.sum(GW*p.slope(y)*(np.exp(-2*nu*y)-1.5*ze*(psi(y)-(psi(a)+psi(b))/2)))
    return tot
def check1():
    ok = True
    for nu in (-3, -1, 0, .25, .75, 1, 1.75, 3, 5):
        p = Profile(nu); R = 12; x, f, g = p.grid(R, 1200); h = x[1]-x[0]
        lap = (-f[4:]+16*f[3:-1]-30*f[2:-2]+16*f[1:-3]-f[:-4])/12/h/h
        res = np.abs((f**3-f-p.mu)[2:-2]-lap+nu*g[2:-2]**2).max()
        y = np.linspace(p.r[0], p.r[2], 2003)[1:-1]
        good = p.ends[0] > 0 > p.ends[1] and min(p.D) > 0 and p.W(y).min() > 0 and g.min() > 0 and res < 1e-6
        if nu == 0: good &= np.abs(f-np.tanh(x/2**.5)).max() < 1e-9
        ok &= bool(good)
        say('  nu=%5.2f  densities %.6f %.6f  f"(phi+-)=%.4f %.4f  min phi\'=%.1e  ODE residual %.1e' % (nu, p.r[0], p.r[2], *p.D, g.min(), res))
    # published numbers: phi_1=-0.9, phi_2=1.08 at lam=1.75, zeta=2, and ripple threshold lam=1.29 at zeta=1
    p = Profile(.75); ok &= abs(p.r[0]+.9) < .006 and abs(p.r[2]-1.08) < .006
    s = [ripple_tension(1.28, 1), ripple_tension(1.31, 1), ripple_tension(2, 2), ripple_tension(1.75, 2), ripple_tension(2.5, 1.5)]
    say('  ripple tension at (lam,zeta)=(1.28,1),(1.31,1),(2,2),(1.75,2),(2.5,1.5): ' + ' '.join('%.3f' % v for v in s))
    s2 = [ripple_tension2(*v) for v in ((1.28, 1), (1.31, 1), (2, 2), (1.75, 2), (2.5, 1.5))]
    say('  the same by quadrature over phi                                                : ' + ' '.join('%.3f' % v for v in s2))
    ok &= s[0] > 0 > s[1] and max(s[2:]) < 0 and max(abs(u-v) for u, v in zip(s, s2)) < 1e-3
    # exact identity: H = phi'^2 e^{-2nu phi/K} - (2/K) W(phi) is constant along solutions
    X, K, n, mu = sp.symbols('x K nu mu'); P = sp.Function('P')(X); W = sp.Function('W'); F = sp.Function('F')
    s_ = sp.Symbol('s'); E = sp.exp(-2*n*P/K)
    dH = 2*P.diff(X)*P.diff(X, 2)*E-2*n/K*P.diff(X)**3*E-2/K*(F(P)-mu)*E*P.diff(X)
    ok &= sp.simplify(dH.subs(P.diff(X, 2), (F(P)-mu+n*P.diff(X)**2)/K)) == 0
    claim(1, ok, 'at the tested nu: unique monotone profile with f"(phi+-)>0, ripple-unstable parameters included')

# ================================================================ CLAIM 2: factorization, symbolic
def check2():
    X, K, n, s = sp.symbols('x K nu sigma'); P = sp.Function('P')(X); g = P.diff(X); u = sp.Function('u')(X); m = sp.Function('m')(X)
    f2 = (K*g.diff(X, 2)-2*n*g*g.diff(X))/g             # derivative of the profile equation solved for f"(P)
    A = lambda v, c=0: (f2+c)*v-K*v.diff(X, 2)+2*n*g*v.diff(X)
    w = sp.exp(-2*n*P/K); fac = lambda v: -K/(w*g)*(w*g**2*(v/g).diff(X)).diff(X)
    ok = sp.simplify(A(g)) == 0 and sp.simplify(sp.expand(A(u)-fac(u))) == 0
    a1, a2, a3 = K/(w*g), w*g**2, 1/g
    Pm = a1*(a2*(a3*m.diff(X, 2)).diff(X)).diff(X)
    ok &= sp.simplify(sp.expand(A(m.diff(X, 2)/s)+Pm/s)) == 0       # A(m''/sigma) = -Pm/sigma, so Au=m gives Pm=-sigma m
    # symmetry of w*A : w(vAu-uAv) is a total derivative
    v = sp.Function('v')(X); ok &= sp.simplify(sp.expand(w*(v*A(u)-u*A(v))+K*(w*(v*u.diff(X)-u*v.diff(X))).diff(X))) == 0
    neg = sp.simplify(sp.expand(A(u, 1)-fac(u))) != 0
    claim(2, ok and neg, 'A = -(K/(w g)) d (w g^2) d (1/g), Pm=-sigma m, control with shifted f" fails as it must')

# ================================================================ CLAIM 3: sign changes, exact rational arithmetic, and clamped spectra
def pmul(a, b):
    r = [Fr(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    return r
def pder(a): return [i*a[i] for i in range(1, len(a))] or [Fr(0)]
def trim(a):
    a = a[:]
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def pdivmod(a, b):
    a = trim(a); b = trim(b); q = [Fr(0)]*max(1, len(a)-len(b)+1)
    while len(a) >= len(b) and a != [0]:
        c = a[-1]/b[-1]; d = len(a)-len(b); q[d] = c
        for i, y in enumerate(b): a[i+d] -= c*y
        a = trim(a[:-1]) if len(a) > 1 else [Fr(0)]
    return q, a
def pval(a, x):
    r = Fr(0)
    for c in reversed(a): r = r*x+c
    return r
def sign_changes(p):                    # exact number of strong sign changes on (-1,1), None if a multiple root occurs
    p = trim(p)
    for e in (Fr(1), Fr(-1)):
        while len(p) > 1 and pval(p, e) == 0: p = trim(pdivmod(p, [-e, Fr(1)])[0])
    ch = [p, pder(p)]
    while trim(ch[-1]) != [0]:
        r = pdivmod(ch[-2], ch[-1])[1]; ch.append([-c for c in r])
    ch.pop()
    if len(trim(ch[-1])) > 1: return None
    def var(x):
        s = [v for v in (pval(c, x) for c in ch) if v != 0]; return sum(1 for a, b in zip(s, s[1:]) if a*b < 0)
    return var(Fr(-1))-var(Fr(1))
def check3():
    rnd = random.Random(12570); R = lambda: Fr(rnd.randint(-40, 40), rnd.randint(1, 12)); ok = True
    def pos():                          # positive on the real line
        a, b = R()/8, R()/8; return [a*a+Fr(rnd.randint(1, 9), 9), 2*a*b, b*b]
    B = pmul([Fr(1), Fr(0), Fr(-1)], [Fr(1), Fr(0), Fr(-1)]); cnt = eq = eqb = 0; viol = 0
    for trial in range(400):
        q = [Fr(rnd.choice((-1, 1)))]
        for _ in range(rnd.randint(0, 4)): q = pmul(q, [-Fr(rnd.randint(-95, 95), 100), Fr(1)])
        if rnd.random() < .5: q = pmul(q, pos())
        m = pmul(B, q); left = trial % 2 == 0
        if left: m = pmul(m, [Fr(1), Fr(1)])                       # then m''(-1)=0 as well
        def P(m): return pmul(pos(), pder(pmul(pos(), pder(pmul(pos(), pder(pder(m)))))))
        S, Sp = sign_changes(m), sign_changes(P(m))
        if S is None or Sp is None: continue
        cnt += 1; ok &= Sp >= S+(1 if left else 0)
        eq += (not left and Sp == S); eqb += (left and Sp == S+1)
        mf = pmul(q, [Fr(1), Fr(0), Fr(1)]); Sf, Sn = sign_changes(mf), sign_changes(P(mf))     # control: m not clamped
        viol += Sf is not None and Sn is not None and Sn < Sf
    say('  exact test: %d cases, S(Pm)>=S(m) and gain of one when m\'\'(-R)=0, equality in %d and %d cases. Control (m not clamped): %d violations' % (cnt, eq, eqb, viol))
    ok &= cnt > 300 and viol > 0
    # clamped eigenvalues. The scheme is a product of first differences, inverted, so the leading ones are accurate
    def clamped(a1, a2, a3, h):         # len a1=N, a2=N+1, a3=N+2
        N = len(a1); T = np.zeros((N+2, N)); i = np.arange(N); T[i, i] = 1; T[i+1, i] = -2; T[i+2, i] = 1
        D = lambda k: np.eye(k, k+1, 1)-np.eye(k, k+1)
        M = (a1[:, None]*D(N))@(a2[:, None]*D(N+1))@(a3[:, None]*T)/h**4
        z = eigvals(np.linalg.inv(M)); return z[np.argsort(-abs(z))]
    rng = np.random.default_rng(1); worst = 0; low = 1
    for _ in range(60):
        N = 100; c = lambda k: np.exp(np.cumsum(rng.normal(size=k))*rng.uniform(0, .5)); z = clamped(c(N), c(N+1), c(N+2), 1/N)[:12]
        worst = max(worst, np.max(abs(z.imag)/abs(z))); low = min(low, np.min(z.real/abs(z)))
    ok &= worst < 1e-6 and low > .999; say('  random positive a1,a2,a3: 12 leading clamped eigenvalues, max |Im|/|.| = %.1e, all of the right sign: %s' % (worst, low > .999))
    # The scheme sets m=0 at two neighbouring nodes, so m=m'=0 holds to second order at the midpoint between them.
    # The grid is therefore chosen such that these midpoints are exactly -8 and 8.
    def ambp(nu, n):
        p = Profile(nu); x, f, g = p.grid(8*n/(n-1), 2*n); h = x[2]-x[0]; w = np.exp(-2*nu*f)
        return clamped((1/(w*g))[4:-4:2], (w*g*g)[3:-3:2], (1/g)[2:-2:2], h)[:10]
    for nu in (0, .75, 1, 1.75, 3):
        z0, z = ambp(nu, 302), ambp(nu, 602); d = np.max(abs(z0[:4]/z[:4]-1))
        good = np.max(abs(z.imag)/abs(z)) < 1e-6 and np.min(z.real) > 0 and d < .01; ok &= bool(good)
        say('  AMB+ on [-8,8], nu=%.2f: largest sigma (approximate) = %s, change from half the grid %.1e, real and negative: %s' % (nu, ' '.join('%.3g' % v for v in (-1/z.real[:4])), d, good))
    claim(3, ok, 'clamped problem, tested cases: sign-change inequality in exact arithmetic, eigenvalues sigma real and negative')

# ================================================================ CLAIM 4: Evans function off (-inf,0]
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
def compound(M):
    C = np.zeros((6, 6))
    for r, (i, j) in enumerate(PAIRS):
        for c, (k, l) in enumerate(PAIRS):
            C[r, c] = M[i, k]*(j == l)+M[j, l]*(i == k)-M[i, l]*(j == k)-M[j, k]*(i == l)
    return C
def EM(*ent):
    M = np.zeros((4, 4))
    for i, j, v in ent: M[i, j] = v
    return compound(M)
C0, C1, C2, C3 = EM((0, 1, 1), (2, 3, 1), (3, 0, -1)), EM((1, 2, 1)), EM((3, 2, 1)), EM((3, 3, 1))
class Evans:
    def __init__(s, nu, shift=0., X=24., h=.02):
        s.p = Profile(nu); s.nu = nu; n = int(round(4*X/h)); s.x, s.f, s.g = s.p.grid(X, n); s.h = h; s.n = n
        s.c2 = 3*s.f**2-1-shift; s.c3 = 2*nu*s.g; s.D = (s.p.D[0]-shift, s.p.D[1]-shift)
    def start(s, sig, side):            # wedge of the two decaying modes divided by k2-k1, analytic in sigma
        e2 = np.sqrt(sig+0j); e1 = np.sqrt(s.D[0 if side < 0 else 1]+2*e2)*(1 if side < 0 else -1)
        hh = [1+0*e1, e1, e1*e1-e2]; Z = np.zeros((len(sig), 6), complex)
        for r, (i, j) in enumerate(PAIRS): Z[:, r] = e2**i*hh[j-i-1]*sig**(-1.*((i > 1)+(j > 1)))
        return Z, e1
    def run(s, Z, sig, e1, side, x0):   # integrate from side*x0 to 0
        mid = s.n//2; st = int(round(x0/s.h)); i = mid+side*2*st; d = -side*s.h
        def F(Z, i): return Z@(C0+s.c2[i]*C2+s.c3[i]*C3).T+sig[:, None]*(Z@C1.T)-e1[:, None]*Z
        for _ in range(st):
            j = i-side; k = i-2*side
            k1 = F(Z, i); k2 = F(Z+d/2*k1, j); k3 = F(Z+d/2*k2, j); k4 = F(Z+d*k3, k)
            Z = Z+d/6*(k1+2*k2+2*k3+k4); i = k
        return Z
    def planes(s, sig):
        r = []
        for side in (-1, 1): Z, e1 = s.start(sig, side); r.append(s.run(Z, sig, e1, side, s.x[-1]))
        return r
    @staticmethod
    def wedge(z, w): return z[:, 0]*w[:, 5]-z[:, 1]*w[:, 4]+z[:, 2]*w[:, 3]+z[:, 3]*w[:, 2]-z[:, 4]*w[:, 1]+z[:, 5]*w[:, 0]
    def E(s, sig): sig = np.asarray(sig, complex); return s.wedge(*s.planes(sig))
    def winding(s, r0=1e-3, r1=60., th=.96*np.pi, n=500):
        ray = np.exp(np.linspace(np.log(r1), np.log(r0), n)); arc = np.linspace(-th, th, n)
        c = np.concatenate([r1*np.exp(1j*arc), ray*np.exp(1j*th), r0*np.exp(-1j*arc), ray[::-1]*np.exp(-1j*th)])
        v = s.E(c); d = np.angle(np.roll(v, -1)/v); return d.sum()/2/np.pi, abs(d).max()
    def clamp_gap(s, sig, R):           # distance between the clamped plane from -R, +R and the decaying planes, at x=0
        sig = np.asarray(sig, complex); out = 0
        for side, Zd in zip((-1, 1), s.planes(sig)):
            _, e1 = s.start(sig, side); Z = np.zeros((len(sig), 6), complex); Z[:, 5] = 1; Z = s.run(Z, sig, e1, side, R)
            a = Z/np.linalg.norm(Z, axis=1)[:, None]; b = Zd/np.linalg.norm(Zd, axis=1)[:, None]
            out = max(out, np.sqrt(np.maximum(0, 1-abs(np.sum(a.conj()*b, axis=1))**2)).max())
        return out
def check4():
    ok = True
    for nu in (-1, 0, .5, .75, 1, 1.75, 3):
        ev = Evans(nu); w, d = ev.winding(); good = abs(w) < 1e-6 and d < 1; ok &= good
        gaps = [ev.clamp_gap([.3, 1j, -1+.5j, 2-3j], R) for R in (6, 12, 24)]; ok &= gaps[1] < gaps[0]/2 and gaps[2] < gaps[1]/4
        say('  nu=%5.2f: zeros of the Evans function in 0.001<|sigma|<60, |arg sigma|<0.96 pi: %.6f (max phase step %.2f). Clamped-plane gap R=6,12,24: %.1e %.1e %.1e' % (nu, w, d, *gaps))
    w, d = Evans(2., shift=.3).winding(); neg = abs(w-1) < 1e-6 and d < 1
    say('  control, A replaced by A-0.3 at nu=2: zeros %.6f (one growing mode is detected)' % w)
    claim(4, ok and neg, 'no Evans zero in 0.001<|sigma|<60, |arg sigma|<0.96 pi at 7 values of nu, clamped limit, control finds growth (full statement: proof.md)')

# ================================================================ CLAIM 5: the edge sigma=0 and decay in time
def check5():
    ok = True
    for nu in (0, 1, 1.75):
        R, n = 100, 1500; p = Profile(nu); x, f, g = p.grid(R, 2*n); h = x[2]-x[0]; w = np.exp(-2*nu*f); gm = g[1::2]; wm = w[1::2]
        x, f, g, w = x[::2], f[::2], g[::2], w[::2]; N = n+1; D = (np.eye(n, N, 1)-np.eye(n, N))/h
        A = (1/(w*g))[:, None]*(D.T@((wm*gm*gm)[:, None]*(D*(1/g)[None, :]))); L = -(D.T@D)@A     # L g=0 and mass conserved exactly
        u0 = np.exp(-(x-1.5)**2)*(x-1.5)+.5*(np.exp(-(x+3)**2)-np.exp(-(x-3)**2)); u0 -= u0.sum()*g/g.sum()
        v0 = np.exp(-(x-4)**2); c = v0.sum()*h/(p.r[2]-p.r[0]); E = expm(L); a = []; b = []; t = 1
        while t <= 256: a.append(abs(E@u0).max()*t**.5); b.append(abs(E@v0-c*g).max()*t**.5); E = E@E; t *= 2
        good = max(a) < 3*a[0]+1 and a[-1] < 1.1*max(a[-4:-1]) and b[-1] < 1.1*max(b[-4:-1]); ok &= bool(good)
        say('  nu=%.2f sqrt(t)*sup|u|, zero mass, t=1..256: %s' % (nu, ' '.join('%.3f' % v for v in a)))
        say('           sqrt(t)*sup|u-c phi0\'|, mass 1.77      : %s' % ' '.join('%.3f' % v for v in b))
        top = np.max(eigvals(L).real) if nu == 1.75 else 0.; ok &= top < 1e-8
        if nu == 1.75: say('           largest real part in the spectrum of the discrete operator: %.1e' % top)
        k = np.array([.4, .2, .1]); q = []; z = []
        for kk in k:
            S = np.linalg.solve(kk**2*np.eye(N)-L, np.stack([v0, u0], 1)); q.append(kk**2*S[n//2, 0]/g[n//2]/c); z.append(kk*abs(S[:, 1]).max())
        ok &= abs(q[2]-1) < abs(q[1]-1) < abs(q[0]-1) and abs(q[2]-1) < .25 and max(z) < 3
        say('           resolvent, kappa=0.4,0.2,0.1: kappa^2 alpha/c = %s (limit 1), zero mass kappa*sup|u| = %s' % (' '.join('%.3f' % v for v in q), ' '.join('%.3f' % v for v in z)))
    Lb = L+.3*(D.T@D); top = np.max(eigvals(Lb).real); neg = top > 1e-3; say('  control, A-0.3 at nu=1.75: largest growth rate %.4f' % top)
    claim(5, ok and neg, 'tested data, t<=256: zero integral decays like t^(-1/2) in sup norm, data with mass tend to a multiple of phi0\'')

if __name__ == '__main__':
    say('python %s numpy %s sympy %s' % (sys.version.split()[0], np.__version__, sp.__version__))
    for c in (check1, check2, check3, check4, check5): c()
    say('ALL PASS' if all(RES.values()) and len(RES) == 5 else 'SOME CLAIM FAILED'); sys.exit(0 if all(RES.values()) and len(RES) == 5 else 1)
