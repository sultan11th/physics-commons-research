"""Checker for the all-strength stability theorem of the patched Beck column.
Run: python3 -I verify.py   (numpy, scipy, mpmath, sympy; one core)
The theorem is proved in proof.md. This program checks its exact ingredients (claims 3, 4, 5) and tests its
conclusion on the full equation with code that uses nothing from the proof (claims 1, 2). A PASS for claims 1
and 2 means that the finite tests agree with the theorem. It is not a proof of these limit statements."""
import sys, os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v] = "1"
from fractions import Fraction as Q
from math import isqrt
import numpy as np, scipy, mpmath, sympy as sp
from scipy.linalg import expm
from scipy.optimize import brentq
from mpmath import mp, mpf, mpc
RES = {}
def claim(n, ok, text):
    RES[n] = bool(ok); print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)

# ---------------------------------------------------------------- root counting (double precision)
PAIRS = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def comp2(A):
    M = np.zeros(A.shape[:-2]+(6,6), complex)
    for r,(i,j) in enumerate(PAIRS):
        for c,(k,l) in enumerate(PAIRS):
            v = 0
            if j==l: v = v+A[...,i,k]
            if i==k: v = v+A[...,j,l]
            if j==k: v = v-A[...,i,l]
            if i==l: v = v-A[...,j,k]
            M[...,r,c] = v
    return M
def step(q, chi, kap, length):
    A = np.zeros(q.shape+(4,4), complex)
    A[...,0,1] = A[...,1,2] = A[...,2,3] = kap
    A[...,3,0] = -q/kap**3; A[...,3,2] = -chi/kap
    d = np.sqrt(chi*chi/4-q+0j)
    sh = np.abs(np.sqrt(-chi/2+d).real)+np.abs(np.sqrt(-chi/2-d).real)      # real shift, does not change the phase
    return expm((comp2(A)-sh[...,None,None]*np.eye(6))*length)
W = np.array([1,2,3,3,4,5])
def scale(v, r): return v*((r[...,None]**W)/(r**5)[...,None])[...,None]
def F(z, chi, s, h, gam):
    """positive multiple of det(u'',u''')(1) over the two clamped solutions, through 2x2 minors (stable)"""
    z = np.atleast_1d(np.asarray(z, complex)); q0 = z*z; q1 = q0+z*gam/(2*h)
    k0 = np.maximum(1.0, np.abs(q0)**.25); k1 = np.maximum(1.0, np.abs(q1)**.25)
    v = np.zeros(z.shape+(6,1), complex); v[...,5,0] = 1
    v = scale(step(q0,chi,k0,1-s-h)@v, k0/k1)
    v = scale(step(q1,chi,k1,2*h)@v, k1/k0)
    return (step(q0,chi,k0,s-h)@v)[...,5,0]
def winding(f, ts, maxd=0.4, maxn=60000):
    v = f(ts); final = False
    while True:
        if not (np.isfinite(v).all() and (v != 0).all()): raise RuntimeError("bad value")
        d = np.abs(np.angle(v[1:]/v[:-1])); bad = np.where(d > maxd)[0]
        if len(bad) == 0:
            if final: break
            final = True; bad = np.arange(len(ts)-1); old = np.angle(v[1:]/v[:-1]).sum()
        if len(ts) > maxn: raise RuntimeError("too fine")
        m = (ts[bad]+ts[bad+1])/2; w = f(m); ts = np.insert(ts,bad+1,m); v = np.insert(v,bad+1,w)
    tot = np.angle(v[1:]/v[:-1]).sum()
    if abs(tot-old) > 1e-3: raise RuntimeError("aliasing")
    return tot
def count(chi, s, h, gam, J):
    """number of modes with Re z>0, |z|<R (upper half path, doubled by conjugation)"""
    th = np.pi*(np.arange(1,J+2)-.5); R = (th[J-1]**2+th[J]**2)/2
    n = int(6*2*h*(R*gam/(2*h)+R*R)**.25)
    arc = np.linspace(0, np.pi/2, 200+n)
    ax = np.union1d(np.linspace(0,1,40*J), 1-np.linspace(0,1,60*int(np.sqrt(J))+n)**2)
    a = winding(lambda t: F(R*np.exp(1j*t),chi,s,h,gam), arc)
    b = winding(lambda t: F(1j*(np.sqrt(R)*(1-t))**2,chi,s,h,gam), ax)
    x = (a+b)/np.pi
    if abs(x-round(x)) > 1e-6: raise RuntimeError("not an integer")
    return round(x)
TAU = brentq(lambda t: np.cos(t)-np.sin(t)+np.exp(-t), 1, 1.1)
LS = np.sqrt(3)*np.exp(-TAU)/(2*np.sin(TAU)*TAU**3)
def instances(seed, N, loads):
    rng = np.random.default_rng(seed); kj = np.pi*(np.arange(1,400)-.5); out = []
    while len(out) < N:
        eps = np.exp(rng.uniform(np.log(.03),np.log(.15))); lam = np.exp(rng.uniform(np.log(.34),np.log(10)))
        s = eps*rng.uniform(.5,1); c = kj[(TAU/kj > eps/2)&(TAU/kj < eps)]
        if len(out)%2 and len(c):            # aim at the first tip node with a patch just above threshold
            k = c[0]; s = TAU/k*(1+rng.uniform(-1,1)*1.5/k**2); lam = rng.uniform(.34,.4)
        if lam*eps**3 >= eps/2 or not eps/2 <= s <= eps: continue
        out.append((rng.uniform(0,1) if loads else 1., s, lam*eps**3, 10**rng.uniform(-3,12), int(np.ceil(1.7/eps))+4))
    return out
def c1():
    bad = sum(count(*a) != 0 for a in instances(11, 240, False))
    ctl = [count(1.,.132934,.0004,1.,7), count(1.,.07356661,.000063,1.,9)]   # below threshold: must be unstable
    print("  random geometries at load 1, gamma from 1e-3 to 1e12: 240 counts, nonzero:", bad)
    print("  negative controls (h/eps^3 < 0.2), roots in the right half plane:", ctl)
    claim(1, bad == 0 and ctl == [2,2], "finite test of: stability above lambda_* at every strength (proved in proof.md, not by this program)")
def c2():
    bad = sum(count(*a) != 0 for a in instances(12, 160, True))
    ctl = count(25., .1, .004, .01, 4)                                          # load 25 is beyond the flutter load
    print("  random loads in [0,1]: 160 counts, nonzero:", bad, "  control at load 25 (must be nonzero):", ctl)
    # the circle estimate of Lemma 7
    th = [brentq(lambda t: np.cos(t)+1/np.cosh(t), (n-.5)*np.pi-.35, (n-.5)*np.pi+.35) for n in range(1,60)]
    th = np.array(th); ok = True
    for j in range(5,50):
        R = (th[j]**2+th[j+1]**2)/2; z = R*np.exp(1j*np.linspace(0,np.pi/2,91))[:,None]
        lhs = ((th**2+R)/np.abs(th**4+z**2)).max(); ok &= lhs <= np.sqrt(2)/np.abs(th**2-R).min()*(1+1e-12)
    print("  circle estimate of Lemma 7 on 45 circles:", bool(ok))
    claim(2, bad == 0 and ctl != 0 and ok, "finite test of: no crossing for any load in [0,1] (proved in proof.md, not by this program)")

# ---------------------------------------------------------------- claim 3: threshold constant, exact rationals
def tay(t, kind):
    """rational enclosure of exp(-t), cos t, sin t for 0<=t<=5 (Taylor, Lagrange remainder)"""
    n = 60; s = Q(0); term = Q(1)
    for i in range(n):
        if kind == "e": s += term*(-1)**i
        elif i%2 == (kind == "s"): s += term*(-1)**(i//2)
        term = term*t/(i+1)
    return s-term, s+term
def c3():
    B = lambda t: tuple(a-b2+c for a,b2,c in zip(tay(t,"c"), tay(t,"s")[::-1], tay(t,"e")))
    ok = True; mp.dps = 50; rng = np.random.default_rng(3)
    for t in [Q(0),Q(5)]+[Q(int(x),10**6) for x in rng.integers(0,5*10**6,40)]:
        for kind,f in (("e",lambda x: mp.exp(-x)),("c",mp.cos),("s",mp.sin)):
            lo,hi = tay(t,kind); v = f(mpf(t.numerator)/t.denominator)
            ok &= mpf(lo.numerator)/lo.denominator <= v+mpf(10)**-45 and v-mpf(10)**-45 <= mpf(hi.numerator)/hi.denominator and hi-lo < Q(1,10**35)
    lo, hi = Q(1), Q(11,10)
    ok &= B(lo)[0] > 0 and B(hi)[1] < 0
    while hi-lo > Q(1,10**32):
        m = (lo+hi)/2; m = Q(int(m*10**34), 10**34); b = B(m)
        if b[0] > 0: lo = m
        elif b[1] < 0: hi = m
        else: ok = False; break
    r3 = Q(isqrt(3*10**80), 10**40)
    L = r3*tay(hi,"e")[0]/(2*tay(hi,"s")[1]*hi**3); U = (r3+Q(1,10**40))*tay(lo,"e")[1]/(2*tay(lo,"s")[0]*lo**3)
    ok &= L <= U and U-L < Q(1,10**28)
    # no zero of B in [11/10, 18/5]: |B'| <= 3
    t = Q(11,10); st = Q(1,200)
    while t < Q(18,5): ok &= B(t)[1] < -3*st; t += st
    # any zero t >= 18/5: (sin-cos)^2 = e^{-2t} <= 1/400, so sin+cos has square >= 2-1/400 and |sin t| >= 17/25
    ok &= tay(Q(3),"e")[1] < Q(1,20) and (2*Q(17,25)+Q(1,20))**2 <= 2-Q(1,400)
    late = (r3+Q(1,10**40))*tay(Q(18,5),"e")[1]/(2*Q(17,25)*Q(18,5)**3)
    ok &= late < Q(1,1000) < L
    D = 10**24; dn = L.numerator*D//L.denominator; up = -(-U.numerator*D//U.denominator)      # rounded outward
    ld = -(-late.numerator*10**6//late.denominator); ok &= Q(dn,D) <= L and U <= Q(up,D) and dn < up
    print("  lambda_* in [0.%024d, 0.%024d] (rounded outward), later nodes give at most 0.%06d" % (dn,up,ld))
    # crossings near the first node of the exact equation: largest h/s^3 against lambda_*/sqrt(1+(cG)^2)
    c = np.exp(-TAU)*(np.sinh(TAU)+np.sin(TAU))/2; good = True
    for j in (9,17):
        f = lambda k: F(1j*k*k,1.,.1,.01,0.)[0].real
        k0 = brentq(f, (j-.5)*np.pi-.6, (j-.5)*np.pi+.6, xtol=1e-13)
        for G in (.1,1.,10.):
            best = 0
            for sg in np.linspace(-.1,.3,9):
                s = (TAU+sg/k0**2)/k0; sol = crossing(s,G,k0,.8*LS/np.sqrt(1+(c*G)**2)*s**3)
                if sol: best = max(best, sol[1]/s**3)
            pred = LS/np.sqrt(1+(c*G)**2); good &= abs(best/pred-1) < .01
            print("  mode %d, G=gamma/k=%g: largest crossing h/s^3 = %.5f, limit formula %.5f" % (j,G,best,pred))
    claim(3, ok and good, "threshold constant exact, all later nodes lower, strength-dependent bound matches the full equation")
def crossing(s, G, k, h):
    """solve F(i k^2)=0 for real (k,h) at gamma = G k"""
    for _ in range(60):
        f = lambda k,h: F(1j*k*k,1.,s,h,G*k)[0]
        dk, dh = 1e-6*k, 1e-6*h; f0 = f(k,h); a = (f(k+dk,h)-f(k-dk,h))/2/dk; b = (f(k,h+dh)-f(k,h-dh))/2/dh
        d = np.linalg.solve(np.array([[a.real,b.real],[a.imag,b.imag]]), -np.array([f0.real,f0.imag]))
        d[1] = np.clip(d[1],-.3*h,.3*h); d[0] = np.clip(d[0],-.2,.2); k += d[0]; h += d[1]
        if abs(d[1]) < 1e-9*h and abs(d[0]) < 1e-10*k: return (k,h) if h > 0 else None
    return None

# ---------------------------------------------------------------- claim 4: low-frequency lemma
def c4():
    ok = True
    # exact constants: b >= pi, a^2 >= pi^2-1
    p = Q(314159,100000); ok &= p**2-1 > Q(297,100)**2
    a = Q(297,100); sh = a+a**3/6+a**5/120+a**7/5040                          # lower bound of sinh a
    ok &= sh > 9 and sh > 3*a and a*sh > 1+a                                   # a sinh a > 1+a >= b, increasing in a
    ok &= p**2*(sh-1)/(sh+1) > 7
    x = sp.symbols("x"); g = sp.symbols("a", positive=True)
    ok &= sp.simplify(sp.diff(g*sp.sinh(g)-1-g, g)-(sp.sinh(g)+g*sp.cosh(g)-1)) == 0
    worst = 1e9; tip = 1e9
    for chi in (0.,.25,.5,1.):
        fz = lambda b: np.tanh(np.sqrt(b*b-chi))*b*np.cos(b)-np.sqrt(b*b-chi)*np.sin(b)
        for n in range(1,12):
            b = brentq(fz, n*np.pi+1e-6, (n+.5)*np.pi); aa = np.sqrt(b*b-chi)
            worst = min(worst, abs(aa**3*np.sin(b)+b**3*np.sinh(aa))/abs(aa*np.sin(b)-b*np.sinh(aa)))
        for b in np.linspace(np.sqrt(chi)+1e-3, 30, 6000):                     # f1''(1), f2''(1)/(ab) never both small
            aa = np.sqrt(b*b-chi); v = np.hypot(aa*aa*np.cosh(aa)+b*b*np.cos(b), aa*np.sinh(aa)+b*np.sin(b)); tip = min(tip, v/np.cosh(aa)/b**2)
    mb = brentq(lambda b: np.tan(b)-b, 4.4, 4.6); ok &= mb > 1                  # static case: first zero of tan b=b is above 1
    print("  smallest |shear|/|slope| over 44 pinned modes: %.3f (Lemma 4 states > 7), tip pair minimum: %.3f" % (worst,tip))
    claim(4, ok and worst > 7 and tip > 0, "pinned reaction exceeds 7 times the end slope, tip values never vanish")

# ---------------------------------------------------------------- claim 5: identities of the proof
def c5():
    x,mu,w,G,L,t = sp.symbols("x mu w G L t", real=True); U,v = sp.Function("U")(x), sp.Function("v")(x)
    d = lambda f,n: sp.diff(f,x,n)
    Om = d(U,3)*v-d(U,2)*d(v,1)+mu*d(U,1)*v-(d(v,3)*U-d(v,2)*d(U,1)+mu*d(v,1)*U)
    e = sp.diff(Om,x).subs({d(U,4): -mu*d(U,2)+w*U-sp.I*G*U, d(v,4): -mu*d(v,2)+w*v})
    ok = sp.expand(e+sp.I*G*U*v) == 0
    H = d(v,3)*d(v,1)-d(v,2)**2/2+mu*d(v,1)**2/2-w*v**2/2
    ok &= sp.expand(sp.diff(H,x).subs(d(v,4), -mu*d(v,2)+w*v)) == 0
    f1 = (sp.cosh(x)+sp.cos(x))/2; f2 = (sp.sinh(x)+sp.sin(x))/2
    z = lambda a: sp.simplify(sp.expand(a.rewrite(sp.exp))) == 0
    ok &= z(f1*d(f2,1)-d(f1,1)*f2-(1+sp.cos(x)*sp.cosh(x))/2)
    ok &= z(f1*d(f2,2)-d(f1,2)*f2-(sp.cos(x)*sp.sinh(x)-sp.sin(x)*sp.cosh(x))/2)
    ok &= z(f1-f2-(sp.cos(x)-sp.sin(x)+sp.exp(-x))/2)
    print("  symbolic identities (pairing, energy, tip determinants):", bool(ok))
    # a true crossing below threshold, 60 digits: flux identity, pairing identity, node inequality
    mp.dps = 60; k0 = 26.694; s = TAU/k0; G0 = 1.
    f = lambda k: F(1j*k*k,1.,.1,.01,0.)[0].real
    k0 = brentq(f, k0-.3, k0+.3, xtol=1e-13); s = (TAU+.1/k0**2)/k0
    k,h = crossing(s,G0,k0,.29*s**3); s = mpf(s); k,h = mp.findroot(lambda k,h: (lambda y: (y.real,y.imag))(Fmp(k,s,h,G0*k)), (mpf(k),mpf(h)), tol=1e-70, maxsteps=30)
    gam = G0*k; om = k*k; nu = om*gam/(2*h)
    T1 = P(-om**2,1-s-h); T2 = lambda y: P(-om**2+1j*nu,y); T3 = P(-om**2,s-h)
    M = T3*T2(2*h)*T1; c = mp.matrix([0,0,M[2,3],-M[2,2]]); ya = T1*c; yb = T2(2*h)*ya; ye = T3*yb
    tip = ye[0]; u = lambda y: (T2(y)*ya)[0]/tip; q1 = ye[1]/tip
    I2 = mp.quad(lambda y: abs(u(y))**2,[0,2*h]); flux = -mp.im(q1); m = mp.quad(u,[0,2*h])/(2*h)
    e1 = abs(nu*I2/flux-1)
    var = I2/(2*h)-abs(m)**2; Ls = k*s
    lhs = abs(m)**2+var; rhs = mp.exp(-Ls)*abs(mp.re(m))/k**2
    lhs2 = lhs*4; rhs2 = rhs*2                                                   # normalised by c1=1, U(tip)=1
    resid = max(abs(ye[2]/tip),abs(ye[3]/tip))
    print("  crossing at k=%s, h/s^3=%s: tip residual %s, flux identity error %s" % (mp.nstr(k,12),mp.nstr(h/s**3,8),mp.nstr(resid,3),mp.nstr(e1,3)))
    print("  node inequality |m|^2+var = mu e^{-L}Re m (1+o(1)): ratio %s" % mp.nstr(lhs/rhs,8))
    ok2 = resid < mpf(10)**-25 and e1 < mpf(10)**-20 and abs(lhs/rhs-1) < .02
    wrong = abs(1.01*nu*I2/flux-1) < mpf(10)**-20                                # negative control: 1 percent more drag
    claim(5, ok and ok2 and not wrong, "exact identities, and the node balance at a true crossing below threshold")
def P(q, l):
    """transfer matrix of y''''+y''+q y=0 over length l"""
    l = mpf(l); d = mp.sqrt(mpc(mpf(1)/4-q)); r1 = mp.sqrt(-mpf(1)/2+d); r2 = mp.sqrt(-mpf(1)/2-d); D = r1**2-r2**2
    g = lambda n: ((r1**(n-1))*(mp.sinh(r1*l) if n%2==0 else mp.cosh(r1*l))-(r2**(n-1))*(mp.sinh(r2*l) if n%2==0 else mp.cosh(r2*l)))/D
    A = [g(n) for n in range(7)]; M = mp.matrix(4,4)
    for i in range(4): M[i,3]=A[i]; M[i,2]=A[i+1]; M[i,1]=A[i+2]+A[i]; M[i,0]=A[i+3]+A[i+1]
    return M
def Fmp(k, s, h, gam):
    q = -k**4; M = P(q,s-h)*P(q+1j*k*k*gam/(2*h),2*h)*P(q,1-s-h)
    return (M[2,2]*M[3,3]-M[2,3]*M[3,2])*mp.exp(-k)/k**2
if __name__ == "__main__":
    print("Python %s, numpy %s, scipy %s, mpmath %s, sympy %s" % (sys.version.split()[0],np.__version__,scipy.__version__,mpmath.__version__,sp.__version__))
    for n,f in enumerate((c1,c2,c3,c4,c5),1):
        try: f()
        except Exception as e: claim(n, False, "error: %r" % e)
    print("ALL PASS" if all(RES.values()) else "SOME CHECK FAILED"); sys.exit(0 if all(RES.values()) else 1)
