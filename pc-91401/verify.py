#!/usr/bin/env python3
"""Checker for: the helix is the unique maximiser up to the linear threshold for every b >= b*.
Run: python3 -I verify.py      (numpy, sympy, mpmath, one core)
Every float operation that enters a proof step is an interval operation rounded outward by nextafter.
Notation of proof.md: tau=t^2, s=t*cos y, V=3p-1-p*tau+2(1-p)s-s^2, W=(1-s)/sqrt V, Z=<W>, N=<(p+s)W>,
E=(1-p)(p-tau), X=Z^2, n=N^2, F1=X(2n-E X)-(n+E X), F2=(1-p*)n-p* E X, kappa=3(p+ - p)/(2(3p-1)^2), G=F1-kappa*tau*F2,
H=G-(1/2)*tau^2*(n+E X). Phi=A^2/A_lin(B)^2 satisfies F1=(n+E X)(Phi-1)."""
import sys, time
import numpy as np, sympy as sp, mpmath as mp
mp.mp.dps = 50
np.seterr(all='ignore')
INF = np.inf
def dn(x): return np.nextafter(x, -INF)
def up(x): return np.nextafter(x, INF)

class I:
    """Interval [a,b], arrays or floats."""
    __slots__ = ('a', 'b')
    __array_priority__ = 1000
    def __init__(s, a, b=None):
        s.a = np.asarray(a, float); s.b = s.a if b is None else np.asarray(b, float)
    def __add__(x, y): y = iv(y); return I(dn(x.a+y.a), up(x.b+y.b))
    __radd__ = __add__
    def __neg__(x): return I(-x.b, -x.a)
    def __sub__(x, y): y = iv(y); return I(dn(x.a-y.b), up(x.b-y.a))
    def __rsub__(x, y): return iv(y)-x
    def __mul__(x, y):
        y = iv(y); c = (x.a*y.a, x.a*y.b, x.b*y.a, x.b*y.b)
        return I(dn(np.minimum(np.minimum(c[0], c[1]), np.minimum(c[2], c[3]))),
                 up(np.maximum(np.maximum(c[0], c[1]), np.maximum(c[2], c[3]))))
    __rmul__ = __mul__
    def sq(x):
        lo = np.where(x.a > 0, x.a, np.where(x.b < 0, -x.b, 0.0)); hi = np.maximum(abs(x.a), abs(x.b))
        return I(np.maximum(0.0, dn(lo*lo)), up(hi*hi))
    def inv(x):                      # caller guarantees x.a > 0
        return I(dn(1.0/x.b), up(1.0/x.a))
    def sqrt(x):                     # caller guarantees x.a >= 0
        return I(np.maximum(0.0, dn(np.sqrt(x.a))), up(np.sqrt(x.b)))
    def at(x, m): return I(np.broadcast_to(x.a, m.shape)[m], np.broadcast_to(x.b, m.shape)[m])
def iv(y): return y if isinstance(y, I) else I(float(y) if np.isscalar(y) else y)   # floats and arrays are taken as exact doubles
def enc(x):
    """Double interval that contains the 50-digit mpmath number x."""
    f = float(x); return I(np.nextafter(f, -INF), np.nextafter(f, INF))
def rat(a, b): return I(float(a))*I(float(b)).inv()       # a/b for exactly representable integers

SQ17 = enc(mp.sqrt(17))
PSTAR = enc((5-mp.sqrt(17))/2); PPLUS = enc((5+mp.sqrt(17))/2)

# ---------------------------------------------------------------- nodes and cells
def nodes(n): return [enc(mp.cos(mp.pi*(2*i+1)/(2*n))) for i in range(n)]
def cellmax(n): return [min(1.0, float(enc(mp.cos(mp.pi*i/n)).b)) for i in range(n)]     # upper bound of cos on cell i
NN = 64; NODES = nodes(NN); NC = 256; CMAX = cellmax(NC)

def alias(p, t, nn=NN):
    """Complex strip |Im y| <= eta, x=e^eta. Returns ok, |cos y|<=g, |s|<=rho, |V|>=vm, factor 2/(x^(2n)-1). p, t intervals."""
    pl, th = p.a, t.b
    R = 3*pl-1-pl*th*th; q = 1-pl
    rmax = -q+np.sqrt(np.maximum(q*q+R, 0))
    ga = np.where(rmax > th, 1+0.6*(rmax/np.maximum(th, 1e-3)-1), 1.0)      # any choice of x>1 is legitimate
    x = np.clip(ga+np.sqrt(np.maximum(ga*ga-1, 0)), 1.0+1e-9, 50.0)
    X = I(x); g = ((X+X.inv())*0.5).b; rho = up(th*g)
    P = I(pl); r = I(rho)
    vm = (3.0*P-1.0-P*I(th).sq()-2.0*(1.0-P)*r-r.sq()).a
    y = X
    for _ in range(int(np.log2(2*nn))): y = I(np.minimum(y.a*1.0, 1e100), np.maximum(y.b, 1.0)); y = I(np.maximum(1.0, dn(y.a*y.a)), up(y.b*y.b))
    fac = up(2.0/dn(y.a-1.0))
    ok = (vm > 1e-6) & (y.a > 1e3)
    return ok, g, rho, vm, fac

def averages(p, t, grad, nds=NODES):
    """Enclosures of Z, N (and p-, t-derivatives) for all (p,t) in the box. ok=False where V may vanish."""
    ok, g, rho, vm, fac = alias(p, t, len(nds))          # the number of nodes is a power of 2
    tau = t.sq(); one = 1.0
    k = 2.0*(one-p); V0 = 3.0*p-one-p*tau
    acc = [I(np.zeros_like(p.a)) for _ in range(6 if grad else 2)]
    good = ok.copy()
    for c in nds:
        s = t*c; V = V0+s*(k-s); good &= V.a > 0
        V = I(np.where(V.a > 0, V.a, 1.0), np.where(V.a > 0, V.b, 1.0))
        iV = V.inv(); r = iV.sqrt(); m = one-s; ps = p+s
        W = m*r; terms = [W, ps*W]
        if grad:
            h = (m*(r*iV))*(-0.5)
            Wp = h*(3.0-tau-2.0*s); Vt = 2.0*(c*(one-p-s)-p*t); Wt = h*Vt-c*r
            terms += [Wp, W+ps*Wp, Wt, c*W+ps*Wt]
        for i, q in enumerate(terms): acc[i] = acc[i]+q
    h = rat(1, len(nds))
    # sup norms on the strip, all rounded up
    vm = np.where(vm > 1e-6, vm, 1.0); r = I(vm).inv().sqrt().b; R = I(rho); G_ = I(g); r_ = I(r); P = I(p.b); Tm = I(t.b)
    w = (1.0+R)*r_; q = P+R; b = [w, q*w]
    if grad:
        h3 = (1.0+R)*r_*I(vm).inv()*0.5; wp = h3*(3.0+Tm.sq()+2.0*R)
        vt = 2.0*(G_*(1.0-I(p.a)+R)+P*Tm); wt = h3*vt+G_*r_
        b += [wp, w+q*wp, wt, G_*w+q*wt]
    out = []
    for a, e in zip(acc, b):
        e = up(fac*e.b); a = a*h; out.append(I(dn(a.a-e), up(a.b+e)))
    return good, out

class D:
    """value with p- and t-derivative"""
    def __init__(s, v, p, t): s.v, s.p, s.t = v, p, t
    def __add__(x, y): return D(x.v+y.v, x.p+y.p, x.t+y.t)
    def __sub__(x, y): return D(x.v-y.v, x.p-y.p, x.t-y.t)
    def __mul__(x, y): return D(x.v*y.v, x.p*y.v+x.v*y.p, x.t*y.v+x.v*y.t)
def con(c): return D(iv(c), I(0.0), I(0.0))

def forms(Z, N, p, t, ps):
    """F1, F2, H as elements of a ring with + - * (D or I)."""
    w = (lambda c: con(c)) if isinstance(p, D) else iv
    tau = t*t; E = (w(1.0)-p)*(p-tau); X = Z*Z; n = N*N; EX = E*X
    F1 = X*(w(2.0)*n-EX)-(n+EX); F2 = (w(1.0)-w(ps))*n-w(ps)*EX
    if isinstance(p, D):
        i = (3.0*p.v-1.0).inv(); kap = D((PPLUS-p.v)*i.sq()*1.5, (i.sq()*(-1.5))-(PPLUS-p.v)*i.sq()*i*9.0, I(0.0))
    else: kap = (PPLUS-p)*(3.0*p-1.0).inv().sq()*1.5
    return F1, F2, F1-kap*tau*F2-w(0.5)*tau*tau*(n+EX)

def zlow(p, t):
    """Lower bound of Z on the box by monotonicity (Lemma 7 of proof.md). No quadrature error, V may vanish in the box."""
    ph, tl = I(p.b), I(t.a); acc = I(np.zeros_like(p.a))
    for c in CMAX:
        s = ((I(t.b) if c > 0 else tl)*I(c)).b          # upper bound of t*cos y on the cell
        S = I(s); V = 3.0*ph-1.0-ph*tl.sq()+S*(2.0*(1.0-ph)-S)
        pos = (V.a > 0) & (s < 1); q = (1.0-S)*I(np.where(pos, V.b, 1.0)).inv().sqrt()
        acc = acc+I(np.where(pos, np.maximum(q.a, 0), 0.0))       # a cell where V>0 is not certain contributes 0
    return (acc*rat(1, NC)).a

def boxes(t0, ps, maxgen=16, cap=400000, verbose=False):
    """Cover p in [ps,1], t in [t0,1]. A box is closed when it lies outside the domain of
    Proposition 6, or H>0 on it, or (3ps-1)X > 1+t^4/2 on it. Returns the number of open boxes, the number visited and statistics."""
    M = 64; pe = np.linspace(ps.a, 1.0, M+1); te = np.linspace(t0, 1.0, M+1)
    pe[0] = ps.a; pe[-1] = 1.0; te[0] = t0; te[-1] = 1.0
    B = np.array([(pe[i], pe[i+1], te[j], te[j+1]) for i in range(M) for j in range(M)])
    tot = 0; stat = dict(outside=0, H=0, X=0)
    for gen in range(maxgen):
        tot += len(B)
        if tot > cap: break
        p = I(B[:, 0], B[:, 1]); t = I(B[:, 2], B[:, 3]); tl = I(t.a)
        t2 = tl.sq(); out = (p.b < (ps+0.5*t2-rat(53, 1000)*t2.sq()).a) | ((I(p.b)*(3.0-tl)).b < (1.0+tl).a)
        stat['outside'] += int(out.sum()); B = B[~out]
        if not len(B): break
        p = I(B[:, 0], B[:, 1]); t = I(B[:, 2], B[:, 3])
        done = np.zeros(len(B), bool)
        pm = I(np.clip((p.a+p.b)/2, p.a, p.b)); tm = I(np.clip((t.a+t.b)/2, t.a, t.b))
        g1, a = averages(p, t, True); g2, c = averages(pm, tm, False)
        P = D(p, I(1.0), I(0.0)); T = D(t, I(0.0), I(1.0))
        H = forms(D(a[0], a[2], a[4]), D(a[1], a[3], a[5]), P, T, ps)[2]
        low = (forms(c[0], c[1], pm, tm, ps)[2]+H.p*(p-pm)+H.t*(t-tm)).a          # mean value form
        done = g1 & g2 & (low > 0); stat['H'] += int(done.sum())
        B = B[~done]
        if not len(B): break
        z = zlow(I(B[:, 0], B[:, 1]), I(B[:, 2], B[:, 3])); d = (z > 0) & ((I(z).sq()*(3.0*ps-1.0)).a > (1.0+0.5*I(B[:, 3]).sq().sq()).b); stat['X'] += int(d.sum())
        B = B[~d]
        if verbose: print('  gen', gen, 'open', len(B), stat)
        if not len(B): break
        u = (B[:, 0]+B[:, 1])/2; v = (B[:, 2]+B[:, 3])/2
        B = np.concatenate([np.c_[B[:, 0], u, B[:, 2], v], np.c_[u, B[:, 1], B[:, 2], v],
                            np.c_[B[:, 0], u, v, B[:, 3]], np.c_[u, B[:, 1], v, B[:, 3]]])
    return len(B), tot, stat

# ---------------------------------------------------------------- small amplitudes
def series(p, K, ring):
    """Taylor coefficients in tau, orders 0..K, of Zt=sqrt(R) Z and Nt=sqrt(R) N, R=3p-1. ring(a,b) gives the constant a/b."""
    one = ring(1, 1); zero = ring(0, 1); iR = (ring(3, 1)*p-one).inv() if ring is rat else 1/(3*p-1)
    M = 2*K; q = ring(2, 1)*(one-p)
    # r_m(c), a polynomial in c=cos y: m R r_m = sum_j -(m-j/2) V_j r_{m-j}, V_1 = q c, V_2 = -(p+c^2)
    r = [[one]]
    def shift(P, d): return [zero]*d+P
    def add(A, B):
        L = max(len(A), len(B)); A = A+[zero]*(L-len(A)); B = B+[zero]*(L-len(B)); return [x+y for x, y in zip(A, B)]
    def scal(c, A): return [c*x for x in A]
    for m in range(1, M+1):
        T = scal(ring(1-2*m, 2)*q, shift(r[m-1], 1))
        if m >= 2: T = add(T, scal(ring(2*m-2, 2), add(scal(p, r[m-2]), shift(r[m-2], 2))))
        r.append(scal(iR*ring(1, m), T))
    def mean(P):
        out = zero
        for k in range(0, len(P), 2): out = out+ring(int(sp.binomial(k, k//2)), 2**k)*P[k]
        return out
    W = [r[0]]+[add(r[m], scal(ring(-1, 1), shift(r[m-1], 1))) for m in range(1, M+1)]
    Z = [mean(W[2*k]) for k in range(K+1)]
    N = [p*Z[k]+(mean(shift(W[2*k-1], 1)) if k else zero) for k in range(K+1)]
    return Z, N, iR, one, zero

def hseries(p, K, ring, ps, pp):
    """Coefficients of H in tau, orders 0..K. Also those of F1 and F2."""
    Z, N, iR, one, zero = series(p, K, ring)
    def mul(A, B):
        out = [zero]*(K+1)
        for i, a in enumerate(A):
            for j, b in enumerate(B):
                if i+j <= K: out[i+j] = out[i+j]+a*b
        return out
    X = [iR*x for x in mul(Z, Z)]; n = [iR*x for x in mul(N, N)]
    E = [p*(one-p), ring(-1, 1)*(one-p)]; EX = mul(E, X); two = ring(2, 1); m1 = ring(-1, 1)
    F1 = [a+m1*b+m1*c for a, b, c in zip(mul(X, [two*a+m1*b for a, b in zip(n, EX)]), n, EX)]
    F2 = [(one+m1*ps)*a+m1*ps*b for a, b in zip(n, EX)]
    kap = ring(3, 2)*(pp+m1*p)*iR*iR
    H = [F1[k]+(m1*kap*F2[k-1] if k else zero)+(ring(-1, 2)*(n[k-2]+EX[k-2]) if k >= 2 else zero) for k in range(K+1)]
    return H, F1, F2

def small(t1, ps, K=12, M=4000):
    """Lower bound of H/t^4 on 0<t<=t1, ps<=p<=1. Orders 2..K are interval Taylor coefficients, the tail is a Cauchy estimate."""
    e = ps.a+(1-ps.a)*(np.arange(M+1)/M)**1.5; e[0] = ps.a; e[-1] = 1.0
    p = I(e[:-1], e[1:]); g = hseries(p, K, rat, ps, PPLUS)[0]
    pl = I(p.a); R = 3.0*pl-1.0; q = 1.0-pl
    rmax = ((-q.a+np.sqrt(q.a**2+(1+pl.a)*R.a))/(1+pl.a)); rho = 0.8*rmax; r = I(rho)      # any rho with vm>0 is legitimate
    vm = R-pl*r.sq()-2.0*q*r-r.sq(); assert (vm.a > 0).all() and (rho > t1).all()
    w = (1.0+r)*I(vm.a).inv().sqrt(); P = I(p.b); X = w.sq(); n = (P+r).sq()*X; E = (1.0-pl)*(P+r.sq()); EX = E*X
    kap = (PPLUS-pl)*R.inv().sq()*1.5; pu = I(ps.b)
    S = X*(2.0*n+EX)+n+EX+kap*r.sq()*((1.0-I(ps.a))*n+pu*EX)+0.5*r.sq().sq()*(n+EX)      # |H| <= S.b on |t|=rho
    th = I(t1).sq(); ratio = th*r.sq().inv(); assert (ratio.b < 1).all(); tail = I(S.b)*r.sq().sq().inv()*(1.0-ratio).inv()
    for _ in range(K-1): tail = tail*ratio
    acc = I(0.0*rho)
    for k in range(K, 2, -1): acc = (acc+g[k])*I(np.zeros_like(rho), np.broadcast_to(th.b, rho.shape))
    return float((g[2]+acc-I(tail.b)).a.min()), float(tail.b.max()), g


# ---------------------------------------------------------------- the claims
T1 = 0.0625
def identities():
    p, t, s, y, e = sp.symbols('p t s y e', positive=True); r17 = sp.sqrt(17); ps = (5-r17)/2; pp = (5+r17)/2
    V = 3*p-1-p*t**2+2*(1-p)*s-s**2; T2 = (1-p)*(p-t**2); zero = lambda x: sp.simplify(sp.expand(x)) == 0
    res = {}
    h = (1-s)**2*(e+(p+s)**2)
    res['endpoint values equal iff e=(1-p)(p-t^2)'] = zero(h.subs(s, t)-h.subs(s, -t)-4*t*((1-p)*(p-t**2)-e))
    res['orbit factorisation'] = zero(h.subs(e, T2)-p*(1-t**2)**2-(t**2-s**2)*V)
    res['V at the lower end'] = zero(V.subs(s, -t)-(1+t)*(p*(3-t)-1-t)) and zero(V.subs(s, t)-V.subs(s, -t)-4*(1-p)*t)
    res['weighted mean of V'] = zero(sp.integrate(sp.expand(((1-s)*V).subs(s, t*sp.cos(y))), (y, 0, sp.pi))/sp.pi-(3*p-1-sp.Rational(3, 2)*t**2))
    X, n, E, k = sp.symbols('X n E k', positive=True); c2 = n/(n+E*X)
    res['F1=(n+EX)(Phi-1), F2=(n+EX)(c2-p*)'] = zero(sp.simplify(X*(2*n-E*X)-(n+E*X)-(n+E*X)*(X*(3*c2-1)-1))) and zero(sp.simplify((1-ps)*n-ps*E*X-(n+E*X)*(c2-ps)))
    b2 = (r17-1)/4; res['b*^2/(1+b*^2)=p*'] = sp.simplify(b2/(1+b2)-ps) == 0
    b = sp.symbols('b', positive=True); res['(2b^2-1)/(1+b^2)=3c^2-1'] = sp.simplify((2*b**2-1)/(1+b**2)-3*b**2/(1+b**2)+1) == 0
    r = 1-s; res['W_s=-(p(1-t^2)+p(1-s))/V^(3/2)'] = zero(-V-(1-s)*sp.diff(V, s)/2+p*(1-t**2)+p*r)
    H, F1, F2 = hseries(p, 2, lambda a, b_: sp.Rational(a, b_), ps, pp)
    res['orders 0 and 1 of H vanish identically'] = all(sp.simplify(sp.together(sp.expand(sp.together(x)))) == 0 for x in H[:2])
    # control: with a cutoff p0 = 21/50 instead of p* the order 1 coefficient must not vanish
    H0 = hseries(p, 1, lambda a, b_: sp.Rational(a, b_), sp.Rational(21, 50), pp)[0]
    res['control: wrong cutoff breaks the cancellation'] = sp.simplify(H0[1]) != 0
    return res

def orbit(p, t):
    """Independent check of the reduction: integrate the Hamiltonian system in q, P (floating point)."""
    from scipy.integrate import solve_ivp
    y = (np.arange(400)+.5)*np.pi/400; s = t*np.cos(y); W = (1-s)/np.sqrt(3*p-1-p*t*t+2*(1-p)*s-s*s)
    T = 1/np.sqrt((1-p)*(p-t*t)); Z = W.mean(); A = np.pi*Z; B = T*((p+s)*W).mean()/Z; lam = -1/(T*T*(1-t*t)*np.sqrt(p))
    def f(x, u):
        F = 1/np.cosh(u[0]); m = np.sqrt(F*F+A*A*u[1]**2)
        return [A*A*u[1]/m, F*F*np.tanh(u[0])/m+lam*np.cosh(u[0]), np.sinh(u[0])]
    u = solve_ivp(f, (0, 1), [np.arcsinh(T*(p-t)), 0, 0], method='DOP853', rtol=1e-12, atol=1e-13).y[:, -1]
    return max(abs(u[0]-np.arcsinh(T*(p+t))), abs(u[1]), abs(u[2]-B)/B)

def interval_tests(rng):
    """Enclosures against exact fractions and 50-digit mpmath values. A test of the code, not a proof step."""
    from fractions import Fraction as Fr
    ok = True
    a = rng.normal(size=300)*10.0**rng.integers(-9, 9, 300); b = rng.normal(size=300)*10.0**rng.integers(-9, 9, 300)
    for op in ('+', '-', '*', 'inv', 'sqrt', 'sq'):
        x, y = I(a), I(b)
        r = {'+': lambda: x+y, '-': lambda: x-y, '*': lambda: x*y, 'inv': lambda: I(abs(a)).inv(), 'sqrt': lambda: I(abs(a)).sqrt(), 'sq': lambda: x.sq()}[op]()
        for i in range(300):
            u, v = Fr(a[i]), Fr(b[i]); lo, hi = Fr(float(r.a[i])), Fr(float(r.b[i]))
            if op == 'sqrt': ok &= lo*lo <= abs(u) <= hi*hi
            else: ok &= lo <= {'+': u+v, '-': u-v, '*': u*v, 'inv': 1/abs(u), 'sq': u*u}[op] <= hi
    for c, m in zip(NODES, range(NN)): ok &= mp.mpf(float(c.a)) < mp.cos(mp.pi*(2*m+1)/(2*NN)) < mp.mpf(float(c.b))
    worst = 0.0; cnt = 0
    def ZN(p, t, n=1500):
        z = w = mp.mpf(0)
        for i in range(n):
            s = t*mp.cos(mp.pi*(2*i+1)/(2*n)); W = (1-s)/mp.sqrt(3*p-1-p*t*t+2*(1-p)*s-s*s); z += W; w += (p+s)*W
        return z/n, w/n
    pts = []
    while len(pts) < 24:
        t = rng.choice([rng.uniform(.001, .1), rng.uniform(.1, .98)]); lo = max(PSTAR.a+t*t/2-.05*t**4, (1+t)/(3-t)); p = lo+(1-lo)*rng.uniform(.03, 1)
        pts.append((p, t))
    pts += [(1.0, 0.5), (1.0, 0.97), (float(PSTAR.b), 1e-6), (float(PSTAR.b), 0.0625)]
    for p, t in pts:
        g, r = averages(I([p]), I([t]), True)
        if not g[0]: continue
        cnt += 1; P, T = mp.mpf(float(p)), mp.mpf(float(t)); h = mp.mpf(10)**-12
        z0 = ZN(P, T); zp = [ZN(P+k*h, T) for k in (-1, 1)]; zt = [ZN(P, T+k*h) for k in (-1, 1)]
        ref = [z0[0], z0[1], (zp[1][0]-zp[0][0])/(2*h), (zp[1][1]-zp[0][1])/(2*h), (zt[1][0]-zt[0][0])/(2*h), (zt[1][1]-zt[0][1])/(2*h)]
        for q, e in zip(r, ref):
            ok &= mp.mpf(float(q.a[0])) <= e <= mp.mpf(float(q.b[0])); worst = max(worst, float(q.b[0]-q.a[0]))
        ok &= bool(zlow(I([p]), I([t]))[0] <= z0[0])
    # Taylor route against direct evaluation of H at a few points
    for p in (0.44, 0.6, 0.99):
        ser = hseries(I([p]), 12, rat, PSTAR, PPLUS)[0]; t = 0.05; v = I([0.0])
        for c in reversed(ser): v = v*I(t).sq()+c
        g, c = averages(I([p]), I([t]), False); H = forms(c[0], c[1], I([p]), I([t]), PSTAR)[2]
        ok &= bool(abs(v.a[0]-H.a[0]) < 1e-11)
    return bool(ok), cnt, worst

def grid_check():
    """Proposition 6 tested directly at grid points, without H: interval enclosures of F1-(1/2)t^4(n+E X)=(n+E X)(Phi-1-t^4/2) and of F2.
    Points that 64 nodes do not decide (V close to 0) are repeated with 1024 nodes.
    Returns points certified to satisfy the inequality, points certified to have B < b*, points repeated, points left undecided."""
    t = np.repeat(np.linspace(.02, .99, 98), 150); u = np.tile((np.arange(150)+.5)/150, 98); lo = (1+t)/(3-t); p = lo+(1-lo)*u
    def test(p, t, nds):
        ok, c = averages(I(p), I(t), False, nds); P, T = I(p), I(t); F1, F2, _ = forms(c[0], c[1], P, T, PSTAR)
        X = c[0]*c[0]; S = c[1]*c[1]+(1.0-P)*(P-T*T)*X; good = ok & ((F1-0.5*(T*T)*(T*T)*S).a > 0)
        return good, ok & ~good & (F2.b < 0)
    good, below = test(p, t, NODES); rest = ~good & ~below; g2, b2 = test(p[rest], t[rest], nodes(1024))
    return int(good.sum()+g2.sum()), int(below.sum()+b2.sum()), int(rest.sum()), int((~g2 & ~b2).sum())

def direct(rng):
    """Floating-point search over slopes z = b + sum c_k cos(k pi x) at A = A_lin(b), no use of the reduction. Largest gain found."""
    from scipy.optimize import minimize
    x = (np.arange(400)+.5)/400; K = np.arange(1, 9); C = np.cos(np.pi*np.outer(K, x)); Sn = -np.pi*K[:, None]*np.sin(np.pi*np.outer(K, x)); best = -1.0
    def run(b, c0):
        A = np.pi*np.sqrt((1+b*b)/(2*b*b-1))
        def f(c):
            z = b+c@C; u = (c@Sn)/A; w = 1+z*z; r = w-u*u; R = np.sqrt(np.maximum(r, 1e-12)); pen = np.maximum(1e-12-r, 0)
            dz = z/(w*R)-2*z*R/w**2; du = -u/(w*R)
            return -(R/w).mean()+1e3*(pen**2).mean(), -(C@dz+Sn@du/A)/400
        o = minimize(f, c0, jac=True, method='L-BFGS-B'); z = b+o.x@C; u = (o.x@Sn)/A; r = 1+z*z-u*u
        return (np.sqrt(r)/(1+z*z)).mean()-1/np.sqrt(1+b*b) if (r > 0).all() else -1.0
    bs = float(mp.sqrt((mp.sqrt(17)-1)/4))
    for b in (bs, .9, 1.0, 1.3, 2.0, 5.0, 40.0):
        for _ in range(4): best = max(best, run(b, rng.normal(size=8)*rng.uniform(.1, .9)*b/K**2))
    ctrl = max(run(.85, rng.normal(size=8)*.5/K**2) for _ in range(6))
    return best, ctrl

def main():
    T0 = time.time(); rng = np.random.default_rng(20261229); res = {}
    def say(*a): print(*a, flush=True)
    ids = identities()
    for k, v in ids.items(): say('  identity %-55s %s' % (k, v))
    orb = max(orbit(p, t) for p, t in ((.5, .1), (.7, .5), (.95, .8), (.62, .45), (.99, .3)))
    say('  five orbits integrated in floating point, largest mismatch %.1e' % orb)
    res[1] = all(ids.values()) and orb < 1e-8
    say('CLAIM 1: %s  exact identities of the reduction to (p,t) hold (the reduction itself is proved in proof.md)' % ('PASS' if res[1] else 'FAIL'))
    low, tail, _ = small(T1, PSTAR)
    res[2] = low >= 0.0414
    say('  small amplitudes: lower bound of H/t^4 is %.6f (rounded value), Cauchy tail at most %.2e' % (low, tail))
    say('CLAIM 2: %s  H >= 0.0414 t^4 for 0 < t <= 1/16 and p* <= p <= 1' % ('PASS' if res[2] else 'FAIL'))
    left, tot, st = boxes(T1, PSTAR)
    res[3] = left == 0
    say('  boxes visited %d, open %d, closed as %s' % (tot, left, st))
    say('CLAIM 3: %s  for 1/16 <= t <= 1 every box of the domain has H > 0 or (3p*-1)Z^2 > 1+t^4/2' % ('PASS' if res[3] else 'FAIL'))
    it, cnt, wid = interval_tests(rng)
    say('  enclosure tests: %s, %d parameter pairs at 50 digits, widest enclosure %.1e' % (it, cnt, wid))
    gc = grid_check()
    say('  direct interval test of claim 4 without H at 14700 grid points: inequality certified at %d, B < b* certified at %d (%d points needed 1024 nodes), undecided %d' % gc)
    res[4] = it and cnt >= 20 and all(res[k] for k in (1, 2, 3)) and gc[3] == 0 and gc[0] >= 10000
    say('CLAIM 4: %s  claims 1 to 3, the enclosure tests and the direct grid test hold. Claims 1 to 3 with Proposition 6 give A^2/A_lin(B)^2 > 1+t^4/2 when B >= b*' % ('PASS' if res[4] else 'FAIL'))
    gain, ctrl = direct(rng)
    say('  direct search at A_lin(b), 7 values b >= b*: largest gain over the helix %.1e. Control b=0.85: gain %.2e' % (gain, ctrl))
    res[5] = res[4] and gain < 1e-10 and ctrl > 1e-6
    say('CLAIM 5: %s  claim 4 holds and a floating-point search finds no better path (optimality for all b >= b* is Theorem 1 of proof.md)' % ('PASS' if res[5] else 'FAIL'))
    # negative control: cutoff b = 0.85
    p0 = rat(7225, 17225); best = None
    tt = np.repeat(np.linspace(.05, .4, 71), 200); pp = np.tile(np.linspace(.41, .55, 200), 71)
    g, c = averages(I(pp), I(tt), False); F1, F2, _ = forms(c[0], c[1], I(pp), I(tt), p0)
    hit = g & (F1.b < 0) & (F2.a > 0); i = int(np.argmin(np.where(hit, F1.b, 1))); n = int(hit.sum())
    left85 = boxes(T1, p0, maxgen=4)[0]
    if n: say('  cutoff 0.85: %d grid orbits certified with B > 0.85 and A < A_lin(B), for example p=%.6f t=%.3f' % (n, pp[i], tt[i]))
    say('  cutoff 0.85: box cover leaves %d boxes open after 4 rounds' % left85)
    res[6] = n > 0 and left85 > 0
    say('CLAIM 6: %s  negative control: with the cutoff 0.85 in place of b* the inequality of claim 4 is false and the cover fails' % ('PASS' if res[6] else 'FAIL'))
    say('ALL CLAIMS PASS' if all(res.values()) else 'SOME CLAIM FAILS'); say('time %.0f s' % (time.time()-T0))
    return 0 if all(res.values()) else 1
if __name__ == '__main__': sys.exit(main())
