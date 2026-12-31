#!/usr/bin/env python3
"""Checks for: D^-(Omega,W)/Omega -> infinity (slow damped-oscillator noise on the Anderson chain).
Run: python3 -I verify.py     Needs numpy, scipy, mpmath.
The theorem itself is proved in proof.md. Each claim line below says what the program tests."""
import sys, time, math, random
from fractions import Fraction as Fr
import itertools
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
import mpmath as mp
T0 = time.time()
RES = {}
def claim(n, ok, text):
    RES[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}  [{time.time()-T0:.0f} s]", flush=True)
def info(s): print("   " + s, flush=True)

# ---------------------------------------------------------------- claim 1
# Period-2 potential (g_0, g_1 repeated). Only u=(g_0-g_1)/sqrt2 matters, u is one damped oscillator.
def claim1():
    s = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.])]
    def ad(h):   # B -> i[h,B] in the Pauli basis
        return np.array([[np.trace(s[i] @ (1j*(h@s[j]-s[j]@h))).real/2 for j in range(4)] for i in range(4)])
    def h0(k):
        o = -(1+np.exp(-1j*k)); return np.array([[0, o], [np.conj(o), 0]])
    def hop(k):  # velocity i[H,X] with X the true position: hops x->x+1 and x->x-1
        # H_k = -(1+e^{-ik}) on (0,1): element 1 is the hop 1->0 inside the cell, e^{-ik} is the hop from site -1 to 0
        return np.array([[0, 1j*(-1)*(1) + 1j*(-np.exp(-1j*k))*(-1)], [0, 0]])
    def Jk(k):
        a = hop(k); return a + a.conj().T
    W = 2.0
    def build(n, Om, k):
        a = sp.diags(np.sqrt(np.arange(1, n)), 1); I = sp.identity(n)
        ag = sp.kron(a, I); ap = sp.kron(I, a)
        X = ap.T@ag - ag.T@ap; Np = ap.T@ap; g = ag+ag.T
        Ga = sp.kron(sp.identity(n*n), ad(h0(k))) + sp.kron(g, ad(W/np.sqrt(2)*s[3])) + Om*sp.kron(X, np.eye(4))
        S = Om*sp.kron(Np, np.eye(4))
        one = np.zeros(n*n); one[0] = 1
        J = np.kron(one, np.array([np.trace(s[i]@Jk(k)).real/2 for i in range(4)]))
        return Ga.tocsr(), S.tocsr(), J
    # (a) D_eta from its definition (mean square displacement, simulation) against <J,(eta-G)^-1 J>
    Om, eta, NK, NP, dt, T = 1.0, 1.0, 32, 1500, 0.01, 14.0
    ks = 2*np.pi*np.arange(NK)/NK
    Dres = 0.
    for k in ks[::2]:
        Ga, S, J = build(22, Om, k)
        Dres += J @ sl.spsolve((eta*sp.identity(len(J))+S-Ga).tocsc(), J)/(NK/2)
    rng = np.random.default_rng(5)
    A = np.array([[0, 1.], [-1., -1.]]); w, V = np.linalg.eig(A*Om*dt)
    E = (V@np.diag(np.exp(w))@np.linalg.inv(V)).real; C = np.linalg.cholesky(np.eye(2)-E@E.T)
    gp = rng.normal(size=(2, NP))
    psi = np.zeros((NP, NK, 2), complex); psi[:, :, 0] = 1
    o = -(1+np.exp(-1j*ks)); absn = np.abs(o); ph = np.where(absn > 1e-14, o/np.maximum(absn, 1e-14), 1)
    c, sn = np.cos(absn*dt), -1j*np.sin(absn*dt)
    pos = np.arange(NK); pos = np.where(pos >= NK/2, pos-NK, pos)
    acc = np.zeros(NP); prev = np.zeros(NP); nst = int(round(T/dt))
    def msd():
        q = np.fft.ifft(psi, axis=1)              # cell index
        P = np.abs(q)**2
        return (P[:, :, 0]*(2*pos)**2).sum(1) + (P[:, :, 1]*(2*pos+1)**2).sum(1)
    for i in range(nst):
        gn = E@gp + C@rng.normal(size=(2, NP)); um = (gp[0]+gn[0])/2; gp = gn
        f = np.exp(-1j*W/np.sqrt(2)*um*dt/2)[:, None]
        a0, a1 = psi[:, :, 0]*f, psi[:, :, 1]*f.conj()
        psi[:, :, 0] = (c*a0+sn*ph*a1)*f; psi[:, :, 1] = (c*a1+sn*np.conj(ph)*a0)*f.conj()
        if (i+1) % 5 == 0:
            m = msd()*np.exp(-eta*(i+1)*dt); acc += (prev+m)/2*5*dt; prev = m
    acc *= eta**2/2
    D, err = acc.mean(), acc.std()/np.sqrt(NP)
    # the ring has 64 sites, so the front (speed 2) wraps only after t=16
    ok = abs(D-Dres) < 4*err+0.01
    info(f"D_eta by simulation of the definition {D:.4f} +- {err:.4f}, by the resolvent {Dres:.4f}")
    # (b) the variational bound, deterministic, for the truncated operator (still of the form S - G_a)
    worst = 0; bad = 0; k = 0.9; n = 18
    for Om in (1., .3, .1):
        Ga, S, J = build(n, Om, k); m = len(J); eta = 1e-6
        ok &= abs(Ga+Ga.T).max() < 1e-12
        D = J@sl.spsolve((eta*sp.identity(m)+S-Ga).tocsc(), J); d = eta+S.diagonal()
        deg = np.add.outer(np.arange(n), np.arange(n)).ravel().repeat(4)
        for t in range(100):
            f = rng.normal(size=m)*(deg <= 5); gf = Ga@f
            worst = max(worst, (J@f)**2/(f@(d*f)+gf@(gf/d))/D)
        ix = np.where(deg <= 10)[0]; Aq = Ga.tocsc()[:, ix].toarray()
        Q = np.diag(d[ix])+Aq.T@(Aq/d[:, None]); x = np.linalg.solve(Q, J[ix]); best = J[ix]@x/D
        worst = max(worst, best)
        # negative control: leave out the term with G_a f
        f = np.zeros(m); f[ix] = x; bad = max(bad, (J@f)**2/(f@(d*f))/D)
        info(f"Omega={Om}: D={D:.5f}, best test operator of degree 10 reaches {best:.4f} D")
    ok &= worst <= 1+1e-7
    ctrl = bad > 1.5
    info(f"negative control: without the G_a term the 'bound' reaches {bad:.2f} D (must exceed D): {ctrl}")
    claim(1, ok and ctrl, "variational bound (Prop. 1) and resolvent formula, tested on a period-2 potential")

# ---------------------------------------------------------------- exact polynomials for claim 2
class Pol(dict):   # {exponent tuple: Fraction}
    def __add__(s, o):
        r = Pol(s)
        for k, v in o.items():
            r[k] = r.get(k, 0)+v
            if r[k] == 0: del r[k]
        return r
    def scale(s, c): return Pol({k: v*c for k, v in s.items()}) if c else Pol()
    def __sub__(s, o): return s+o.scale(-1)
    def __mul__(s, o):
        r = {}
        for k, v in s.items():
            for l, u in o.items():
                q = tuple(a+b for a, b in zip(k, l)); r[q] = r.get(q, 0)+v*u
        return Pol({k: v for k, v in r.items() if v})
    def d(s, i): return Pol({k[:i]+(k[i]-1,)+k[i+1:]: v*k[i] for k, v in s.items() if k[i]})
def gm(n): return 0 if n % 2 else math.prod(range(1, n, 2))      # Gaussian moments
def mean(p): return sum((v*math.prod(gm(e) for e in k) for k, v in p.items()), Fr(0))
def var(n, i): return Pol({tuple(int(j == i) for j in range(n)): Fr(1)})
def invN(p, nv):   # inverse of N_ou = -sum (d_i-g_i)d_i on mean-zero polynomials, exact, by top degree
    out = Pol(); p = Pol(p)
    while p:
        k = max(p, key=sum); D = sum(k)
        if D == 0: raise ValueError("mean not zero")
        t = Pol({k: p[k]/D}); out = out+t
        N = t.scale(D)
        for i in range(nv): N = N-t.d(i).d(i)
        p = p-N
    return out

def claim2():
    rnd = random.Random(3); ok = True
    # (a) level formulas (2.1)-(2.4) for X = sum p_x d_{g_x} - g_x d_{p_x}. Variables g0,g1,g2,p0,p1,p2
    n = 6; g = [var(n, i) for i in range(3)]; p = [var(n, i+3) for i in range(3)]; one = Pol({(0,)*n: Fr(1)})
    def rp(deg, m=3, nv=6, terms=5):
        r = Pol()
        for _ in range(terms):
            e = [0]*nv
            for _ in range(rnd.randint(0, deg)): e[rnd.randrange(m)] += 1
            r = r+Pol({tuple(e): Fr(rnd.randint(-5, 5), rnd.randint(1, 4))} if True else {})
        return Pol({k: v for k, v in r.items() if v})
    X = lambda f: sum((p[i]*f.d(i)-g[i]*f.d(i+3) for i in range(3)), Pol())
    dl = lambda x: one if x else Pol()
    for _ in range(20):
        f0 = rp(3); f1 = [rp(3) for _ in range(3)]; f2 = [[None]*3 for _ in range(3)]
        for x in range(3):
            for y in range(x, 3): f2[x][y] = f2[y][x] = rp(3)
        f = f0
        for x in range(3):
            f = f+p[x]*f1[x]
            for y in range(3): f = f+(p[x]*p[y]-dl(x == y))*f2[x][y]
        r = Pol()
        for x in range(3):
            r = r+f1[x].d(x)-g[x]*f1[x]
            r = r+p[x]*(f0.d(x)+sum((f2[x][y].d(y)-g[y]*f2[x][y] for y in range(3)), Pol()).scale(2))
            for y in range(3):
                r = r+(p[x]*p[y]-dl(x == y))*(f1[x].d(y)+f1[y].d(x)).scale(Fr(1, 2))
                for z in range(3):
                    h3 = p[x]*p[y]*p[z]-dl(x == y)*p[z]-dl(x == z)*p[y]-dl(y == z)*p[x]
                    r = r+h3*f2[x][y].d(z)
        ok &= (X(f)-r) == {}
    info(f"level formulas exact on 20 random polynomial operators: {ok}")
    # (b) Gaussian divergence equation and the norm bounds of Lemma 2
    nv = 3; ok2 = True
    for _ in range(20):
        e = rp(4, 3, 3); e = e-Pol({(0,)*3: mean(e)} if mean(e) else {})
        if not e: continue
        v = invN(e, nv); u = [v.d(i) for i in range(nv)]; G = [var(nv, i) for i in range(nv)]
        div = sum((u[i].d(i)-G[i]*u[i] for i in range(nv)), Pol())
        E2 = mean(e*e)
        ok2 &= (div+e) == {} and sum(mean(a*a) for a in u) <= E2
        ok2 &= sum(mean(a.d(j)*a.d(j)) for a in u for j in range(nv)) <= E2
        ok2 &= all(sum(mean(G[j]*G[j]*a*a) for a in u) <= 6*E2 for j in range(nv))
    info(f"div f1' = -e and the bounds of Lemma 2, exact on random polynomials: {ok2}")
    # (c) parity: mean of [H,Z] on a ring of 7 sites, Z = sum of translates of a real antisymmetric block
    L = 7; ok3 = True; ctrl = False; Wd = Fr(3, 2); Gs = [var(L, i) for i in range(L)]
    def shift(q, a): return Pol({tuple(k[(i-a) % L] for i in range(L)): v for k, v in q.items()})
    def refl(q): return Pol({tuple(k[(-i) % L] for i in range(L)): v for k, v in q.items()})
    for _ in range(4):
        Z = [[Pol() for _ in range(L)] for _ in range(L)]
        for x, y in ((0, 1), (0, 2), (1, 2)):
            q = rp(3, 3, L)
            for a in range(L):
                X1, Y1 = (x+a) % L, (y+a) % L; s = shift(q, a)
                Z[X1][Y1] = Z[X1][Y1]+s; Z[Y1][X1] = Z[Y1][X1]-s
        Zo = [[(Z[x][y]-refl(Z[-x % L][-y % L])).scale(Fr(1, 2)) for y in range(L)] for x in range(L)]
        def cm(Z, x, y):    # mean of [H,Z](x,y)
            r = (Gs[x]-Gs[y]).scale(Wd)*Z[x][y]
            for s in (1, -1): r = r-Z[(x+s) % L][y]+Z[x][(y+s) % L]
            return mean(r)
        ok3 &= all(cm(Zo, x, y) == 0 for x in range(L) for y in range(L))
        ctrl |= any(cm(Z, x, y) != 0 for x in range(L) for y in range(L))
    info(f"parity-odd part has mean zero in every entry: {ok3}. Negative control (no parity projection) fails: {ctrl}")
    claim(2, ok and ok2 and ok3 and ctrl, "level formulas, Gaussian divergence equation and parity cancellation, exact rational arithmetic")

# ---------------------------------------------------------------- claim 3
def count_above(diag, z):   # number of eigenvalues > z of the Jacobi matrix (off-diagonal 1), exact
    c = 0; q = None
    for a in diag:
        q = (a-z) - (0 if q is None else 1/q)
        if q == 0: raise ZeroDivisionError
        c += q > 0
    return c
def claim3():
    rnd = random.Random(11); ok = True; mn = None; ndec = 0; ctrl = False
    mp.mp.dps = 40
    for it in range(120):
        W = rnd.choice([Fr(1, 2), Fr(1), Fr(2), Fr(5)]); a = 4/W; l = a+rnd.choice([1, 2, 5]); R = rnd.randint(5, 8); d = rnd.randint(3, 9)
        mode = it % 4; n = 2*R+d+1; iA, iB = R, R+d
        lo, hi = -l, l-a
        gs = [lo+(hi-lo)*Fr(rnd.randint(0, 1000), 1000) for _ in range(n)]
        if mode == 1: gs = [lo]*n
        if mode == 2: gs = [hi]*n
        gA = l+3*Fr(rnd.randint(0, 1000), 1000); gs[iA] = gA
        if mode == 3: gs[iB] = lo+(l+3-lo)*Fr(rnd.randint(0, 1000), 1000)
        else:       # tune g_B to the avoided crossing (float bisection, then exact test at that rational point)
            b0, b1 = float(gA)-min(3, 3/float(W)), float(gA)+min(3, 3/float(W))
            dg = np.array([float(W*x) for x in gs])
            for _ in range(60):
                bm = (b0+b1)/2; dg[iB] = float(W)*bm
                w, v = np.linalg.eigh(np.diag(dg)+np.diag(np.ones(n-1), 1)+np.diag(np.ones(n-1), -1))
                if v[iA, -1]**2 > v[iB, -1]**2: b0 = bm
                else: b1 = bm
            gs[iB] = min(max(Fr(b0).limit_denominator(10**14), lo), l+3)
        diag = [W*x for x in gs]
        gap = Fr(2, 3)/(2*W*l+3*W+2)**(d-1)
        # exact certificate: rationals u0<u1 with E in (u0,u1], u1-u0 < gap/1000, one eigenvalue above u1-1.001*gap. Then E-E_2 > gap
        top = max(diag)+3
        # bisect the top eigenvalue from below
        u0, u1 = max(diag)-1, top
        for _ in range(70+4*d):
            m = (u0+u1)/2
            try: c = count_above(diag, m)
            except ZeroDivisionError: m += Fr(1, 10**40); c = count_above(diag, m)
            if c >= 1: u0 = m
            else: u1 = m
        good = count_above(diag, u0) == 1 and count_above(diag, u1-gap*Fr(1001, 1000)) == 1 and u1-u0 < gap/1000
        ok &= good
        # how sharp: second eigenvalue in 40 digits, decay bounds
        if it % 3 == 0 or mode == 1:
            M = mp.zeros(n)
            for i in range(n):
                M[i, i] = mp.mpf(diag[i].numerator)/diag[i].denominator
                if i: M[i, i-1] = M[i-1, i] = 1
            ev, Q = mp.eigsy(M); E = ev[n-1]; psi = [abs(Q[i, n-1]) for i in range(n)]
            g_true = E-ev[n-2]; rat = g_true/(mp.mpf(gap.numerator)/gap.denominator)
            mn = rat if mn is None else min(mn, rat)
            mu = mp.acosh(2); mup = mp.acosh(mp.mpf(3)/2); D = min(mp.mpf(1), g_true)
            ok &= all(psi[i] <= mp.exp(-mu*abs(i-iA))+mp.exp(-mu*abs(i-iB))+mp.mpf(10)**-30 for i in range(n))
            ctrl |= any(psi[i] > mp.exp(-3*mu*abs(i-iA))+mp.exp(-3*mu*abs(i-iB)) for i in range(n))
            r2 = lambda x, y: sum(Q[x, j]*Q[y, j]/(E-ev[j])**2 for j in range(n-1))
            for x in (0, n-1):
                for y in range(n):
                    ok &= abs(r2(x, y))*psi[y] <= 8/D**2*mp.exp(-mup*R)
            ndec += 1
    info(f"gap bound certified exactly in 120 configurations, smallest true gap / bound = {mp.nstr(mn, 5)} (must be >= 1)")
    info(f"decay of the top state and of the squared reduced resolvent tested in {ndec} of them (40 digits)")
    info(f"negative control: a decay rate three times larger is violated: {ctrl}")
    # comparison of two boxes with one high site
    rng = np.random.default_rng(2); worst = 0
    for _ in range(200):
        W = rng.choice([.5, 1., 2., 5.]); a = 4/W; l = a+rng.uniform(1, 5); R = 5; d = int(rng.integers(3, 10)); n = 2*R+d+1
        gs = rng.uniform(-l, l-a, n)
        if rng.random() < .3: gs[:] = l-a
        gs[R] = l+rng.random(); H = np.diag(W*gs)+np.diag(np.ones(n-1), 1)+np.diag(np.ones(n-1), -1)
        v = np.linalg.eigh(H)[1][:, -1]; w = np.zeros(n); w[:2*R+1] = np.linalg.eigh(H[:2*R+1, :2*R+1])[1][:, -1]
        worst = max(worst, np.linalg.norm(np.outer(v, v)-np.outer(w, w))/math.exp(-math.acosh(2)*R))
    info(f"two boxes, one high site: max ||P-P'|| / e^(-mu R) = {worst:.4f} (Lemma 5 gives at most 1)")
    # derivative bounds (4.2), with delta replaced by the true gap
    w3 = [0., 0., 0.]; ct = False
    for _ in range(150):
        W = rng.choice([.5, 1., 2., 5.]); a = 4/W; l = a+rng.uniform(1, 3); R = 3; d = int(rng.integers(3, 6)); n = 2*R+d+1
        gs = rng.uniform(-l, l-a, n); gs[R] = l+rng.uniform(0, 3); gs[R+d] = min(l+3, gs[R]+rng.normal()*rng.choice([.01, .1, 1.]))
        def pz(gs, y):
            e, v = np.linalg.eigh(np.diag(W*gs)+np.diag(np.ones(n-1), 1)+np.diag(np.ones(n-1), -1)); ps = v[:, -1]
            T2 = (v[:, :-1]/(e[-1]-e[:-1])**2)@v[:, :-1].T; V = np.zeros((n, n)); V[y, y] = W
            return np.outer(ps, ps), np.outer(ps, ps)@V@T2-T2@V@np.outer(ps, ps), e[-1]-e[-2]
        x = int(rng.choice([R, R+d, rng.integers(n)])); y = int(rng.choice([R, R+d, rng.integers(n)]))
        P, Z, gp = pz(gs, y); hh = 1e-4*min(gp, 1)/W; q1 = gs.copy(); q1[x] += hh; q2 = gs.copy(); q2[x] -= hh
        A1, A2 = pz(q1, y), pz(q2, y); nm = lambda M: np.linalg.norm(M, 2)
        v3 = (nm(Z)*gp**2/(2*W), nm(A1[0]-A2[0])/(2*hh)*gp/(2*W), nm(A1[1]-A2[1])/(2*hh)*gp**3/(52*W*W))
        w3 = [max(p, q) for p, q in zip(w3, v3)]; ct |= nm(A1[1]-A2[1])/(2*hh) > 52*W*W/gp**2
    info(f"derivative bounds (4.2): ||Z||, ||dP||, ||dZ|| over their bounds at most {w3[0]:.3f}, {w3[1]:.3f}, {w3[2]:.3f}. With one power of the gap less the last one fails: {ct}")
    ok &= max(w3) <= 1 and ct
    claim(3, ok and mn >= 1 and worst <= 1 and ctrl, "gap (exact Sturm counts) and decay bounds (40 digits) on 120 sampled configurations, derivative bounds (4.2) in floating point")

# ---------------------------------------------------------------- one-dimensional profiles
CB = None
def beta(u):
    return CB*mp.exp(-1/(u*(1-u))) if 0 < u < 1 else mp.mpf(0)
def setup_beta():
    global CB
    CB = 1/mp.quad(lambda u: mp.exp(-1/(u*(1-u))) if 0 < u < 1 else mp.mpf(0), mp.linspace(0, 1, 9))
gam = lambda g: mp.exp(-g*g/2)/mp.sqrt(2*mp.pi)
C1 = lambda: 144*mp.exp(7)
Mf = lambda l: C1()*(l+4)**3*mp.exp(4*l)
def claim4():
    mp.mp.dps = 25; ok = True
    b0 = max(beta(mp.mpf(i)/4000) for i in range(4001))
    b1 = max(abs(mp.diff(beta, mp.mpf(i)/800)) for i in range(5, 796))
    info(f"bump: max beta = {mp.nstr(b0,6)} (used 3), max |beta'| = {mp.nstr(b1,6)} (used 12)")
    ok &= b0 <= 3 and b1 <= 12
    # the analytic bound of Section 5 in interval arithmetic: 1/c >= 0.0067 (Jensen on three intervals)
    iv = mp.iv; iv.dps = 30; at = lambda v: iv.log((1+v)/(1-v))/2; vs = [iv.mpf(k)/10 for k in (0, 3, 6, 8)]
    low = sum(((y-x)*iv.exp(-4*(at(y)-at(x))/(y-x)) for x, y in zip(vs, vs[1:])), iv.mpf(0))
    s0 = 3+iv.sqrt(3); m0, m1 = 150*iv.exp(-4), 150*s0**2*iv.sqrt(1-4/s0)*iv.exp(-s0)
    jen = low.a >= mp.mpf(67)/10000 and m0.b <= 2.75 and m1.b <= 11.7 and 1/CB >= low.a
    ok &= bool(jen); info(f"analytic bump bounds (intervals): 1/c >= 0.0067, beta <= 2.75, |beta'| <= 11.7: {bool(jen)}")
    # step function int_0^u beta by a fine table (Simpson) for speed
    K = 2000; xs = [mp.mpf(i)/K for i in range(K+1)]; tab = [mp.mpf(0)]
    for i in range(K): tab.append(tab[-1]+(beta(xs[i])+4*beta((xs[i]+xs[i+1])/2)+beta(xs[i+1]))/(6*K))
    def step(u):
        if u <= 0: return mp.mpf(0)
        if u >= 1: return mp.mpf(1)
        i = min(int(u*K), K-1); return tab[i]+(u-xs[i])*(beta(xs[i])+4*beta((xs[i]+u)/2)+beta(u))/6
    big0 = 0; ctrl = False
    for W, l in ((4, 5), (2, 6), (2, 9), (1, 9), (1, 14)):
        a = mp.mpf(4)/W; l = mp.mpf(l); q = lambda f, pts: mp.quad(f, pts, maxdegree=5)
        th = lambda g: step(g+l)*step(l-a-g)
        co = [-l, -l+1, -2, 0, 2, l-a-1, l-a] if l-a-1 > 2 else [-l, -l+1, 0, l-a-1, l-a]
        co = sorted(set(co)); Zt = q(lambda g: th(g)*gam(g), co); t = lambda g: th(g)/Zt
        N1 = q(lambda g: beta(g-l)*gam(g), mp.linspace(l, l+1, 17)); h = lambda g: beta(g-l)/N1
        N2 = q(lambda g: beta(g-l-2)*gam(g), mp.linspace(l+2, l+3, 17)); hp = lambda g: beta(g-l-2)/N2
        # grid of Gauss-Legendre cells, cumulative integrals
        cells = []; pts = []
        g0 = -l
        n = int((2*l+3)*100)
        cells = [(-l+(2*l+3)*mp.mpf(i)/n, -l+(2*l+3)*mp.mpf(i+1)/n) for i in range(n)]
        def cum(f):
            c = [mp.mpf(0)]
            for (x, y) in cells:
                m = (x+y)/2; c.append(c[-1]+(y-x)/6*(f(x)+4*f(m)+f(y)))
            return c
        ct, ch, cp = (cum(lambda g, F=F: F(g)*gam(g)) for F in (t, h, hp))
        for nm, c in (("t", ct), ("h", ch), ("h+", cp)): ok &= abs(c[-1]-1) < 1e-5; big0 = max(big0, abs(c[-1]-1))
        varpi = mp.erfc((l-1)/mp.sqrt(2))/2+mp.erfc((l-a-1)/mp.sqrt(2))/2
        lim = Mf(l)/gam(l); big = 0
        nodes = [cells[0][0]]+[c[1] for c in cells]; dx = nodes[1]-nodes[0]
        def L2(vals): return dx*sum(v*v*gam(g) for v, g in zip(vals, nodes))
        for (c1, c2, f1, f2) in ((ct, cp, t, hp), (ch, ct, h, t), (cp, ch, hp, h)):
            Phi = [(u-v)/gam(g) for u, v, g in zip(c1, c2, nodes)]
            dPhi = [g*P+f1(g)-f2(g) for P, g in zip(Phi, nodes)]
            # divergence identity by central differences: (d-g)Phi = f1-f2
            num = [((Phi[i+1]-Phi[i-1])/(2*dx)-nodes[i]*Phi[i])*gam(nodes[i]) for i in range(1, n)]
            ref = [(f1(nodes[i])-f2(nodes[i]))*gam(nodes[i]) for i in range(1, n)]
            ok &= max(abs(x-y) for x, y in zip(num, ref)) < 0.05*max(abs(y) for y in ref)
            big = max(big, L2(Phi)/lim, L2(dPhi)/lim)
        for F in (h, hp):
            big = max(big, L2([F(g) for g in nodes])/lim, L2([mp.diff(F, g) if F(g) > 0 else 0 for g in nodes])/lim)
        # window profile Phi_t on [-l,l] and the exact tails
        Pt = [((mp.erfc(-g/mp.sqrt(2))/2)-c)/gam(g) for g, c in zip(nodes, ct) if g <= l]
        nn = [g for g in nodes if g <= l]
        nt = dx*sum(v*v*gam(g) for v, g in zip(Pt, nn))
        nt += 2*mp.quad(lambda g: (mp.erfc(g/mp.sqrt(2))/2)**2/gam(g), [l, l+2, l+6])
        limt = 44*l**3*mp.exp(2*(a+1)*l)*gam(l)
        ok &= big <= 1 and nt <= limt and varpi <= 2*gam(l)*mp.exp((a+1)*l)
        t2 = L2([t(g) for g in nodes]); ok &= t2 <= 1+2*varpi+mp.mpf(10)**-6
        ctrl |= L2([(u-v)/gam(g) for u, v, g in zip(ct, cp, nodes)]) > 1/gam(l-1)
        info(f"W={W}, l={mp.nstr(l,3)}: largest norm^2 / (M(l)/gamma(l)) = {mp.nstr(big,3)}, ||Phi_t||^2 / bound = {mp.nstr(nt/limt,3)}, ||t||^2-1 = {mp.nstr(t2-1,3)}")
    info(f"normalisation of the profiles: largest error {mp.nstr(big0,3)} (allowed 1e-5)")
    info(f"negative control: the smaller bound 1/gamma(l-1) for ||Phi_1||^2 fails: {ctrl}")
    claim(4, ok and ctrl, "flow profiles: divergence identities and norm bounds of Lemma 6 at five parameter pairs (quadrature, not intervals)")

# ---------------------------------------------------------------- claim 5
def claim5():
    # the test operator of one piece on a small box, conditional on the other sites
    rng = np.random.default_rng(8); ok = True; Om = 0.01; big = 0; err0 = 0; errg = 0; ctrl = False
    from scipy.integrate import quad
    CBf = float(CB); bet = lambda u: CBf*math.exp(-1/(u*(1-u))) if 0 < u < 1 else 0.
    G = lambda g: math.exp(-g*g/2)/math.sqrt(2*math.pi)
    for it in range(4):
        W = [2., 3., 4., 2.][it]; a = 4/W; l = 3.2; d = [3, 4, 5, 6][it]; R = 5; n = 2*R+d+1; iA, iB = R, R+d
        env = np.clip(rng.normal(size=n), -l, l-a)
        st = lambda u: 0. if u <= 0 else 1. if u >= 1 else quad(bet, 0, u, epsabs=1e-13)[0]
        th = lambda g: st(g+l)*st(l-a-g)
        Zt = quad(lambda g: th(g)*G(g), -l, l-a, epsabs=1e-12, limit=200)[0]
        N1 = quad(lambda g: bet(g-l)*G(g), l, l+1)[0]; N2 = quad(lambda g: bet(g-l-2)*G(g), l+2, l+3)[0]
        t = lambda g: th(g)/Zt; h = lambda g: bet(g-l)/N1; hp = lambda g: bet(g-l-2)/N2
        # Gauss-Legendre in smooth blocks
        xg, wg = np.polynomial.legendre.leggauss(40)
        def gl(p, q): return (p+q)/2+(q-p)/2*xg, (q-p)/2*wg
        blocks = [(-l, -l+1), (-l+1, 0), (0, l-a-1) if l-a-1 > 0 else (0, 0), (max(l-a-1, 0), l-a), (l-a, l), (l, l+1), (l+1, l+2), (l+2, l+3)]
        pos = np.arange(n)-R
        def spec(gA, gB):
            gs = env.copy(); gs[iA] = gA; gs[iB] = gB
            H = np.diag(W*gs)+np.diag(np.ones(n-1), 1)+np.diag(np.ones(n-1), -1); e, v = np.linalg.eigh(H); return H, e, v
        def ops(gA, gB, z):
            H, e, v = spec(gA, gB); ps = v[:, -1]; iv = 1/(e[-1]-e[:-1]); Rr = (v[:, :-1]*iv)@v[:, :-1].T
            dH = np.zeros((n, n)); dH[z, z] = W; P = np.outer(ps, ps)
            dP = Rr@dH@P+P@dH@Rr; Z = P@dH@Rr@Rr-Rr@Rr@dH@P
            return H, P, dP, Z, ps
        # (i) i[H,f0] = -Om w dP with f0 = i Om w Z, and dP against a finite difference
        for _ in range(20):
            gA = l+rng.random(); gB = rng.uniform(-l, l+3); z = iB
            H, P, dP, Z, ps = ops(gA, gB, z)
            r = (H@Z-Z@H)-dP; err0 = max(err0, abs(r).max()/abs(dP).max())
            hh = 1e-5; f = (ops(gA, gB+hh, z)[1]-ops(gA, gB-hh, z)[1])/(2*hh)
            if abs(gB-gA) > .3: err0 = max(err0, abs(f-dP).max()/max(abs(dP).max(), 1e-3)*1e-3)
        # (ii) gain: <J,f0>/Om for the three legs = E m_end q - E m_start q  (J = i[H,X])
        # <J, i Z> = tr(J^* i Z) with J = i[H,X]. For fixed outer variable the inner one moves.
        # The crossing is located by bisection and resolved with a sinh map of the width of the gap.
        def batch(gA, gB):
            gA, gB = np.broadcast_arrays(np.asarray(gA, float), np.asarray(gB, float)); m = len(gA)
            H = np.zeros((m, n, n)); ii = np.arange(n); H[:, ii, ii] = W*env
            H[:, iA, iA] = W*gA; H[:, iB, iB] = W*gB
            H[:, ii[:-1], ii[1:]] = 1; H[:, ii[1:], ii[:-1]] = 1
            e, v = np.linalg.eigh(H); return H, e, v
        def JZ(gA, gB, z):
            H, e, v = batch(gA, gB); ps = v[:, :, -1]; c = W*v[:, z, :-1]*ps[:, [z]]/(e[:, -1:]-e[:, :-1])**2
            a = np.einsum('mij,mj->mi', v[:, :, :-1], c)          # a = R^2 dH psi, Z = psi a^T - a psi^T
            Z = ps[:, :, None]*a[:, None, :]-a[:, :, None]*ps[:, None, :]
            C = H*(pos[None, None, :]-pos[None, :, None])         # [H,X]
            return np.einsum('mij,mij->m', C, Z)                  # tr((iC)^* iZ), C and Z real
        def crossing(go, leg):
            p, q = go-2, go+2
            for _ in range(50):
                c = (p+q)/2; gA, gB = (c, go) if leg == 1 else (go, c)
                v = batch([gA], [gB])[2][0, :, -1]; mv, fx = (iA, iB) if leg == 1 else (iB, iA)
                if v[mv]**2 > v[fx]**2: q = c
                else: p = c
            gA, gB = (c, go) if leg == 1 else (go, c); e = batch([gA], [gB])[1][0]
            return c, (e[-1]-e[-2])/W
        x8, w8 = np.polynomial.legendre.leggauss(8)
        def gain(leg):
            z = iB if leg != 1 else iA; tot = 0.
            fo = (h, hp, t)[leg]
            outer = [[(l, l+1)], [(l+2, l+3)], [(p, q) for p, q in blocks if q > p and q <= l-a+1e-12]][leg]
            for p, q in outer:
                xo, wo = np.polynomial.legendre.leggauss(14)
                for go, w1 in zip((p+q)/2+(q-p)/2*xo, (q-p)/2*wo):
                    if leg == 2: lo, c0, s0, m = l, l+1.5, 1., 12
                    else: lo = -l; (c0, s0) = crossing(go, leg); m = 40
                    yy = np.linspace(math.asinh((lo-c0)/s0), math.asinh((l+3-c0)/s0), m+1)
                    y = ((yy[:-1]+yy[1:])/2)[:, None]+((yy[1:]-yy[:-1])/2)[:, None]*x8
                    wy = (((yy[1:]-yy[:-1])/2)[:, None]*w8).ravel(); y = y.ravel(); gi = c0+s0*np.sinh(y)
                    val = JZ(gi, np.full_like(gi, go), z) if leg == 1 else JZ(np.full_like(gi, go), gi, z)
                    pg = np.interp(gi, tabx, tabF[leg])           # Phi times the Gaussian density
                    tot += w1*fo(go)*G(go)*np.sum(wy*s0*np.cosh(y)*val*pg)
            return tot
        tabx = np.linspace(-l, l+3, 6001)
        def cumtab(f):
            v = np.array([f(x)*G(x) for x in tabx]); m = np.array([f(x)*G(x) for x in (tabx[1:]+tabx[:-1])/2])
            return np.concatenate([[0.], np.cumsum((v[:-1]+4*m+v[1:])/6*np.diff(tabx))])
        sx = np.linspace(0, 1, 4001); sm = (sx[1:]+sx[:-1])/2; bv = np.array([bet(x) for x in sx]); bm = np.array([bet(x) for x in sm])
        sF = np.concatenate([[0.], np.cumsum((bv[:-1]+4*bm+bv[1:])/6/4000)])
        fst = lambda u: float(np.interp(u, sx, sF))
        t = lambda g: fst(g+l)*fst(l-a-g)/Zt
        ct, ch, cp = cumtab(t), cumtab(h), cumtab(hp); tabF = [ct-cp, ch-ct, cp-ch]
        tot = sum(gain(i) for i in range(3))
        def Eq(fa, fb, Ba, Bb):
            s = 0.
            for p, q in Ba:
                xa, wa = gl(p, q)
                for p2, q2 in Bb:
                    xb, wb = gl(p2, q2); ga, gb = (v.ravel() for v in np.meshgrid(xa, xb, indexing='ij'))
                    ww = np.outer([w*fa(x)*G(x) for x, w in zip(xa, wa)], [w*fb(x)*G(x) for x, w in zip(xb, wb)]).ravel()
                    s += np.sum(ww*(batch(ga, gb)[2][:, :, -1]**2@pos))
            return s
        xg, wg = np.polynomial.legendre.leggauss(14)
        tb = [(p, q) for p, q in blocks if q > p and q <= l-a+1e-12]
        qs = Eq(h, t, [(l, l+1)], tb); qe = Eq(t, h, tb, [(l, l+1)])
        info(f"W={W}, d={d}: gain/Omega from the operator {tot:.4f}, from the end positions {qe-qs:.4f}, lower bound d-1/3 = {d-1/3:.4f}")
        errg = max(errg, abs(tot-(qe-qs))); ok &= (qe-qs) >= d-1/3-1e-3
        ctrl |= abs(-tot-(qe-qs)) > 1
    ok &= errg < 1e-3 and err0 < 1e-6
    w5, sz, ct5 = residual_check(); ok &= w5 < sz/100 and sz < math.exp(-math.acosh(1.5)*5)*10*4 and ct5 > sz/2
    info(f"five flow pieces together: level-0 residual equals (6.4) up to {w5:.1e} (allowed: size/100), its size is {sz:.1e} (relative to the flow). Wrong sign gives {ct5:.1e}")
    info(f"commutator identity [H,Z]=dP: relative error {err0:.1e}. Largest gain mismatch {errg:.1e}. Wrong sign rejected: {ctrl}")
    claim(5, ok and ctrl, "test operator: [H,Z]=dP, gain = displacement of the top state, level-0 residual (6.4), on small boxes (floating point)")

def residual_check():
    # all five flow pieces of one distance d at random points: finite-difference divergence + commutator
    # against m_0 P^{L0} - m_0^[d] P^{d+L0} + (right side of (6.4)), and the size of (6.4)
    from scipy.interpolate import CubicSpline
    from scipy.special import erfc
    rng = np.random.default_rng(21); W, l, d, R = 4., 3.2, 3, 5; a = 4/W; worst = 0; size = 0; ctrl = 0
    xs = np.linspace(-l, l+3, 12001); G = np.exp(-xs**2/2)/math.sqrt(2*math.pi); dx = xs[1]-xs[0]
    sg = np.linspace(0, 1, 20001); bb = np.zeros(20001); u = sg[1:-1]; bb[1:-1] = np.exp(-1/(u*(1-u)))
    B = CubicSpline(sg, bb/(bb.sum()*(sg[1]-sg[0]))); SB = B.antiderivative()
    bet = lambda v: np.where((v > 0) & (v < 1), B(np.clip(v, 0, 1)), 0.); st = lambda v: SB(np.clip(v, 0, 1))
    raw = {'t': lambda g: st(g+l)*st(l-a-g), 'h': lambda g: bet(g-l), 'H': lambda g: bet(g-l-2)}
    nrm = {k: float((f(xs)*G).sum()*dx) for k, f in raw.items()}
    fn = {k: (lambda g, k=k: float(raw[k](np.float64(g)))/nrm[k]) for k in raw}
    cum = {k: CubicSpline(xs, raw[k](xs)*G/nrm[k]).antiderivative() for k in raw}
    ga = lambda g: math.exp(-g*g/2)/math.sqrt(2*math.pi)
    C = lambda k, g: float(cum[k](min(max(g, -l), l+3)))
    ph = lambda p, q, g: (C(p, g)-C(q, g))/ga(g) if -l < g < l+3 else 0.
    pht = lambda g: (0.5*erfc(-g/math.sqrt(2))-C('t', g))/ga(g) if g < l-a else -0.5*erfc(g/math.sqrt(2))/ga(g)
    # sites -R-1..d+R+1, one extra site on each side
    n = 2*R+d+3; o = R+1; idx = lambda x: x+o
    Lam = {'d': range(-R, d+R+1), '0': range(-R, R+1), 's': range(d-R, d+R+1)}
    def box(g, nm):
        ii = np.array([idx(x) for x in Lam[nm]]); m = len(ii)
        e, v = np.linalg.eigh(np.diag(W*g[ii])-np.diag(np.ones(m-1), 1)-np.diag(np.ones(m-1), -1))
        E = np.zeros((n, m)); E[ii, np.arange(m)] = 1; v = E@v
        return np.outer(v[:, -1], v[:, -1]), (v[:, :-1]/(e[-1]-e[:-1])**2)@v[:, :-1].T
    T = lambda g, S: math.prod(fn['t'](g[idx(x)]) for x in S)
    def fields(g):     # {(site, box): scalar}
        A, D = g[idx(0)], g[idx(d)]; Td = T(g, [x for x in Lam['d'] if x not in (0, d)]); w = {}
        w[(d, 'd')] = (fn['h'](A)*ph('t', 'H', D)+fn['t'](A)*ph('H', 'h', D))*Td
        w[(0, 'd')] = ph('h', 't', A)*fn['H'](D)*Td
        m0 = fn['h'](A)*T(g, [x for x in Lam['0'] if x]); ms = fn['h'](D)*T(g, [x for x in Lam['s'] if x != d])
        for nm, S, mm, sign in (('0', [R+i for i in range(1, d+1)], m0, 1), ('s', [d-R-i for i in range(1, d+1)], ms, -1)):
            for i, z in enumerate(S): w[(z, nm)] = sign*mm*T(g, S[:i])*pht(g[idx(z)])
        return w, m0, ms
    for it in range(60):
        g = np.clip(rng.normal(size=n), -l+.3, l-a-.3); mode = it % 5
        if mode == 0: g[idx(0)] = l+.2+.6*rng.random(); g[idx(d)] = rng.uniform(-1, l+2.8)
        if mode == 1: g[idx(d)] = l+2.2+.6*rng.random(); g[idx(0)] = rng.uniform(-1, l+.8)
        if mode == 2: g[idx(d)] = rng.uniform(l+.1, l+2.9)
        if mode == 3: g[idx(0)] = l+.2+.6*rng.random()
        if mode == 4: g[idx(d)] = l+.2+.6*rng.random()
        if abs(g[idx(0)]-g[idx(d)]) < .2 and mode < 2: g[idx(0)] -= .3 if mode == 1 else 0; g[idx(d)] += .3 if mode == 0 else 0
        H = np.diag(W*g)-np.diag(np.ones(n-1), 1)-np.diag(np.ones(n-1), -1)
        w, m0, ms = fields(g); tot = np.zeros((n, n)); hh = 1e-4
        for z in sorted({k[0] for k in w}):
            col = []
            for s in (-2, -1, 1, 2):
                q = g.copy(); q[idx(z)] += s*hh; wq = fields(q)[0]
                col.append(sum(v*box(q, k[1])[0] for k, v in wq.items() if k[0] == z))
            tot += (col[0]-8*col[1]+8*col[2]-col[3])/(12*hh)
            tot -= g[idx(z)]*sum(v*box(g, k[1])[0] for k, v in w.items() if k[0] == z)
        Pd, T2 = box(g, 'd'); P0 = box(g, '0')[0]; Ps = box(g, 's')[0]; edge = np.zeros((n, n))
        Hb = H.copy(); Hb[0, 1] = Hb[1, 0] = Hb[-1, -2] = Hb[-2, -1] = 0
        for z in (0, d):
            V = np.zeros((n, n)); V[idx(z), idx(z)] = W; Z = w[(z, 'd')]*(Pd@V@T2-T2@V@Pd)
            tot -= H@Z-Z@H                    # i[H,f0]/Omega with f0 = i Omega Z
            K = H-Hb; edge -= K@Z-Z@K
        mi = m0*T(g, [R+i for i in range(1, d+1)]); mo = ms*T(g, [d-R-i for i in range(1, d+1)])
        lead = m0*P0-ms*Ps; rest = edge+mi*(Pd-P0)-mo*(Pd-Ps)
        sc = max(abs(v) for v in w.values())+abs(m0)+abs(ms)
        worst = max(worst, abs(tot-lead-rest).max()/sc); size = max(size, abs(rest).max()/sc); ctrl = max(ctrl, abs(tot-lead+rest).max()/sc)
    return worst, size, ctrl

# ---------------------------------------------------------------- claim 6
def claim6():
    # explicit leading lower bound B_W = r^3 gamma(l)^2 / (738 M(l)^2) of (8.3), R = exp(l^2/2-b l), r = floor(R/ln R)
    mp.mp.dps = 50; ok = True; allr = []
    def lnB(W, l):
        a = mp.mpf(4)/W; b = a+2; lR = l*l/2-b*l; lr = lR-mp.log(lR)
        lr = mp.log(mp.floor(mp.exp(lr)))
        return lR, 3*lr-l*l-mp.log(2*mp.pi)-mp.log(738)-2*mp.log(Mf(l))
    for W in (mp.mpf(1)/4, mp.mpf(1), mp.mpf(4)):
        a = 4/W; b = a+2; row = []
        l0 = None
        for l in range(int(2*b)+4, 4000):
            if lnB(W, mp.mpf(l))[1] > 0: l0 = l; break
        for f in (1, 2, 4, 8, 16):
            lR, v = lnB(W, mp.mpf(l0*f)); row.append(v/lR)
        ok &= all(x < y for x, y in zip(row, row[1:])) and row[-1] > mp.mpf('0.8')
        info(f"W={mp.nstr(W,3)}: B_W > 1 from l = {l0} (ln R = {mp.nstr(lnB(W,mp.mpf(l0))[0],5)}). ln B_W / ln R at l0*(1,2,4,8,16): "+", ".join(mp.nstr(x, 3) for x in row))
        # inequality (8.4): ln B_W >= ln R - 3 lnln R - (2b+8) l - 6 ln(l+4) - 35
        for l in range(l0, l0+400, 7):
            l = mp.mpf(l); lR, v = lnB(W, l); ok &= v >= lR-3*mp.log(lR)-(2*b+8)*l-6*mp.log(l+4)-35
    # negative control: a single distance d=r instead of r/2<d<=r gives r^2 rho^2, which does not grow
    l = mp.mpf(400); a = mp.mpf(4); b = a+2; lR = l*l/2-b*l; ctrl = 2*(lR-mp.log(lR))-l*l-mp.log(2*mp.pi) < 0
    # powers of Omega in the remainders (section 8): with R = 2 ln(1/Omega), mu' = arccosh(3/2)
    mup = mp.acosh(mp.mpf(3)/2); ok &= 4*mup-2 > 1.84 and 2*mup > 1.92 and 2*mp.acosh(2) > 2.6
    info(f"largest remainder in Q/Omega (table in Lemma 8): Omega^{mp.nstr(4*mup-2,6)} up to Omega^(-epsilon)")
    info(f"negative control: one single distance gives no growth: {ctrl}")
    claim(6, ok and ctrl, "arithmetic of the explicit leading bound B_W (50 digits). The limit itself is the written proof")

ALL = (claim1, claim2, claim3, claim4, claim5, claim6)
PICK = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5, 6]     # "verify.py 4 5" runs only claims 4 and 5
if any(i in PICK for i in (4, 5, 6)):
    mp.mp.dps = 25; setup_beta()
for i in PICK: ALL[i-1]()
GOOD = all(RES.values()) and len(RES) == len(PICK)
print(("ALL PASS" if len(PICK) == 6 else "SELECTED CLAIMS PASS") if GOOD else "SOME CLAIM FAILED")
sys.exit(0 if GOOD else 1)
