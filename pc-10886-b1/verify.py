#!/usr/bin/env python3
"""Checks for the claims of proof.md.  Run: python3 -I verify.py  (from inside out/)

EXACT parts use integers and fractions. FLOAT parts are tests of a written proof on
examples, and are labelled so. The theorems themselves rest on proof.md.
"""
import sys, math, random, itertools
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp

rng = random.Random(20261231)
bad = {k: [] for k in range(1, 6)}
def need(claim, cond, what):
    if not cond:
        bad[claim].append(what)
def say(s): print(s, flush=True)

# ---------------------------------------------------------------- exact Ising tools
def rfr(lo, hi, den=12):
    return Fr(rng.randint(int(lo*den), int(hi*den)), den)

class Ising:
    """sites V (tuple of labels), w[{i,j}] = exp(K_ij), x[i] = exp(a_i), counting measure."""
    def __init__(s, V, w, x):
        s.V = tuple(V); s.st = []; s.wt = []
        for c in itertools.product((1, -1), repeat=len(s.V)):
            sp = dict(zip(s.V, c)); t = Fr(1)
            for i in s.V: t *= x[i] if sp[i] == 1 else 1/x[i]
            for a, b in itertools.combinations(s.V, 2):
                k = w.get((a, b), Fr(1)); t *= k if sp[a]*sp[b] == 1 else 1/k
            s.st.append(sp); s.wt.append(t)
        s.Z = sum(s.wt)
    def E(s, g): return sum(t*g(c) for t, c in zip(s.wt, s.st))/s.Z

def lin(f, V): return lambda c: sum(f[i]*c[i] for i in V)

def cum(I, fs):
    """joint cumulants of order 2,3,4 by centring"""
    m = [I.E(g) for g in fs]
    h = [(lambda c, g=g, mm=mm: g(c)-mm) for g, mm in zip(fs, m)]
    P = lambda idx: I.E(lambda c: math.prod(h[i](c) for i in idx))
    n = len(fs)
    if n == 2: return P((0, 1))
    if n == 3: return P((0, 1, 2))
    return P((0, 1, 2, 3))-P((0, 1))*P((2, 3))-P((0, 2))*P((1, 3))-P((0, 3))*P((1, 2))

def log_up(w):
    """rational upper bound of log w, w >= 1: 2 artanh(y), series plus geometric tail"""
    y = (w-1)/(w+1); s = Fr(0); p = y
    for k in range(12):
        s += p/(2*k+1); p *= y*y
    return 2*(s+p/(25*(1-y*y)))

def replica(I, z, Y, ins):
    """d_{ins...} (Z^2 Cov(s_z,Y)) = 1/2 sum over two replicas, each derivative inserts s_w+s'_w"""
    tot = Fr(0)
    yv = [Y(c) for c in I.st]
    for a in range(len(I.st)):
        for b in range(a):           # symmetric, diagonal vanishes
            d = I.st[a][z]-I.st[b][z]
            if d == 0: continue
            e = 1
            for q in ins: e *= I.st[a][q]+I.st[b][q]
            if e: tot += I.wt[a]*I.wt[b]*d*(yv[a]-yv[b])*e
    return tot

# ---------------------------------------------------------------- CLAIM 1
def claim1():
    n_id = 0
    for case in range(14):
        n = 3 if case < 8 else 4
        V = tuple(range(n))
        w = {e: 1+rfr(0, 2) for e in itertools.combinations(V, 2)}
        x = {i: Fr(rng.randint(3, 20), rng.randint(3, 20)) for i in V}
        # a_i and K_ij enter the identities linearly, so they may be independent numbers here
        a = {i: rfr(-3, 3) for i in V}
        K = {}
        for e in w: K[e] = K[e[::-1]] = rfr(0, 3)
        f = {i: rfr(0, 2) for i in V}; v = {i: rfr(0, 2) for i in V}
        F = Ising(V, w, x); YF = lin(f, V); Z2 = F.Z**2
        for j in V:
            D = tuple(i for i in V if i != j)
            g = lambda i: w[(min(i, j), max(i, j))]
            DP = Ising(D, w, {i: x[i]*g(i) for i in D}); DM = Ising(D, w, {i: x[i]/g(i) for i in D})
            YD = lin(f, D); tp, tm = x[j]**2, x[j]**-2
            q = cum(F, [lambda c: c[j], YF]); mj = F.E(lambda c: c[j])
            need(1, q >= 0, 'q sign')
            # third cumulant
            u3 = cum(F, [YF]*3); u4j = cum(F, [YF, YF, YF, lambda c: c[j]])
            lhs = 2*mj*Z2*u3+Z2*u4j-2*tp*DP.Z**2*cum(DP, [YD]*3)+2*tm*DM.Z**2*cum(DM, [YD]*3)
            A = -lhs/2/Z2
            need(1, A == q**3/(1-mj**2), 'identity U3')
            # B_z
            Bs = {}
            for z in V:
                CF = replica(F, z, YF, ())
                l = (CF if z == j else 0)+a[z]*replica(F, z, YF, (j,))
                l += sum(K[(z, o)]*replica(F, z, YF, (o, j)) for o in V if o != z)/2
                if z != j:
                    for s, I, t in ((1, DP, tp), (-1, DM, tm)):
                        b = (a[z]+s*K[(z, j)])*replica(I, z, YD, ())
                        b += sum(K[(z, o)]*replica(I, z, YD, (o,)) for o in D if o != z)/2
                        l -= s*2*t*b
                need(1, l == (CF if z == j else 0), 'identity B')
                Bs[z] = l/Z2
            # Z^2 <sum v^3 s>
            S3F = lambda c: sum(v[i]**3*c[i] for i in V); S3D = lambda c: sum(v[i]**3*c[i] for i in D)
            l = 2*mj*Z2*F.E(S3F)+Z2*cum(F, [S3F, lambda c: c[j]])
            l += -2*tp*DP.Z**2*DP.E(S3D)+2*tm*DM.Z**2*DM.E(S3D)
            need(1, l == Z2*v[j]**3*(1+mj**2), 'identity mean')
            tot = A-3*sum(v[z]**2*Bs[z] for z in V)+2*l/Z2
            need(1, tot >= (q-v[j])**2*(q+2*v[j]) >= 0, 'D_j H >= 0')
            n_id += 1
    # the inequality itself, with K = log w bounded above by rationals (s' increases in K)
    worst = Fr(0); nk = 0
    for case in range(60):
        n = rng.choice((2, 3, 4, 5)); V = tuple(range(n))
        w = {}
        for e in itertools.combinations(V, 2):
            if rng.random() < .8: w[e] = 1+Fr(rng.randint(1, 40), rng.choice((10, 20, 40)))
        f = {i: Fr(rng.randint(0, 6), 3) for i in V}
        if not any(f.values()): f[0] = Fr(1)
        r, J = cubic_ratio(V, w, f)
        need(1, r <= 1, 'cubic inequality'); worst = max(worst, r); nk += 1
    # negative control: the constant cannot be 1.05 (small coupling is nearly an equality)
    r, J = cubic_ratio((0, 1), {(0, 1): Fr(101, 100)}, {0: Fr(1), 1: Fr(1)})
    need(1, Fr(21, 20)*r > 1, 'negative control 1 did not fail')
    say(f'  exact: {n_id} deletion steps, three identities each. {nk} instances of (K), largest ratio at most {worst.numerator*10000//worst.denominator/1e4 if worst==1 else (worst.numerator*10000//worst.denominator+1)/1e4}')
    say(f'  negative control: constant 1.05 is violated (ratio {float(Fr(21,20)*r):.4f} > 1)')

def cubic_ratio(V, w, f):
    I = Ising(V, w, {i: Fr(1) for i in V}); Y = lin(f, V)
    y2 = I.E(lambda c: Y(c)**2); y4 = I.E(lambda c: Y(c)**4); J = (3*y2**2-y4)/2
    s = Fr(0)
    for j in V:
        h = I.E(lambda c: c[j]*Y(c))
        t = f[j]*h
        for i in V:
            k = w.get((min(i, j), max(i, j)))
            if i != j and k:
                t += log_up(k)*(I.E(lambda c: c[i]*c[j]*Y(c)**2)-I.E(lambda c: c[i]*c[j])*y2)/2
        if h > 0: s += t**3/h**2
        else: need(1, t == 0, 'h=0 but s>0')
    return s/J, J

# ---------------------------------------------------------------- CLAIM 2
def chain_phi4(n, lam, r, Jc, m, box, f):
    """open chain, returns -U4(Y) and sum_x lam D_x^3/h_x^2, by the trapezoidal rule"""
    x = np.linspace(-box, box, m); lw = -lam*x**4/24-r*x**2/2
    M = np.exp(Jc*np.outer(x, x)+lw[None, :]/2+lw[:, None]/2-lw.max())
    M /= M.max(); e = np.exp(lw/2-lw.max()/2)
    fac = np.array([1, 1, 2, 6, 24.])
    def run(ins, xs):
        # polynomial in t of < exp(tY) * phi^ins at site xs >
        P = np.zeros((5, m)); P[0] = e
        for i in range(n):
            if i: P = P@M
            pw = np.array([(f[i]*x)**k/fac[k] for k in range(5)])
            P = np.array([sum(P[a]*pw[k-a] for a in range(k+1)) for k in range(5)])
            if ins and i == xs: P = P*x**ins
        return (P@e)*fac
    z = run(0, 0); y2, y4 = z[2]/z[0], z[4]/z[0]
    tot = 0.
    for s in range(n):
        h = run(1, s)[1]/z[0]; a = run(2, s)/z[0]
        D = (a[2]-a[0]*y2)/2
        tot += lam*D**3/h**2
    return 3*y2**2-y4, tot

def claim2():
    worst = 0.; cnt = 0; skipped = 0
    tests = []
    for n in (1, 2, 3, 5, 8):
        for lam in (0.02, 0.3, 2., 20., 300.):
            for r in (-3., -.5, .7, 2.5, 6.):
                if r < 0 and lam < 1: continue
                tests.append((n, lam, r))
    for n, lam, r in tests:
        f = [rng.choice((0., .5, 1., 2.)) for _ in range(n)]; f[0] = 1.
        rmin = r-2.2
        box = 1.3*max(math.sqrt(80/max(rmin, .3)) if rmin > 0 else 0, (24*60/lam)**.25,
                      (math.sqrt(12*max(-rmin, 0)/lam)+(24*40/lam)**.25))
        a = chain_phi4(n, lam, r, 1., 401, box, f); b = chain_phi4(n, lam, r, 1., 561, box*1.1, f)
        # resolved only if both grids agree
        if abs(a[0]-b[0]) > 1e-7*abs(b[0]) or abs(a[1]-b[1]) > 1e-7*abs(b[1]): skipped += 1; continue
        cnt += 1; q = b[1]/b[0]; worst = max(worst, q); need(2, q <= 1+1e-6, f'phi4 {n,lam,r} {q}')
    need(2, cnt >= 60, f'too few resolved phi4 cases {cnt}')
    # one site, 30 digits
    mp.mp.dps = 30; w1 = mp.mpf(0)
    def single(lam, r):
        g = lambda k: 2*mp.quad(lambda t: t**k*mp.exp(-lam*t**4/24-r*t*t/2), [0, .5, 1, 2, 4, 8, 16, 32])
        z = g(0); a, b = g(2)/z, g(4)/z
        return lam*((b-a*a)/2)**3/a**2/(3*a*a-b)
    for lam, r in ((.01, 1), (.1, 1), (1, 1), (10, 1), (100, 1), (1, 0), (1, -1), (1, -3)):
        q = single(mp.mpf(lam), mp.mpf(r)); w1 = max(w1, q); need(2, q <= 1, 'single site')
    q = single(mp.mpf('.01'), mp.mpf(1))
    need(2, q*mp.mpf('1.05') > 1, 'negative control 2 did not fail')
    # block limit: exact finite N sums for one block, constant 2/s^4 = lambda (s=1, b=1: lambda=2, r=1)
    prev = None; target = single(mp.mpf(2), mp.mpf(1)); errs = []
    for N in (100, 400, 1600, 6400):
        Kc = (1-mp.mpf(N)**-.5)/N; c = mp.mpf(N)**-.75
        S = np.arange(-N, N+1, 2, dtype=float)
        lg = np.array([math.lgamma(N+1)-math.lgamma((N+s)/2+1)-math.lgamma((N-s)/2+1) for s in S])
        l = lg+float(Kc)*S**2/2; p = np.exp(l-l.max()); p /= p.sum(); ph = S*float(c)
        m2, m4 = (p*ph**2).sum(), (p*ph**4).sum(); h = m2/float(c)
        # sum over the block of s'_j with f_j=c:  c*N*h/N ... = <phi Y> + (K/2c^2) Var(phi^2)
        A = m2+float(Kc/c**2)*(m4-m2**2)/2
        ratio = float(c)**2*A**3/m2**2/((3*m2**2-m4)/2)
        need(2, ratio <= 1+1e-9, 'block'); errs.append(abs(ratio-float(target)))
    need(2, errs[-1] < errs[0]/4 and errs[-1] < .03, f'block limit {errs}')
    say(f'  float test: {cnt} resolved phi^4 chains (1 to 8 sites), {skipped} unresolved and not counted, largest ratio {worst:.6f}')
    say(f'  one site, 30 digits: largest ratio {mp.nstr(w1,8)}. Block limit error {errs[0]:.4f} (N=100) to {errs[-1]:.4f} (N=6400)')
    say(f'  negative control: 1.05 lambda is violated at lambda=0.01, r=1 (ratio {mp.nstr(q*mp.mpf("1.05"),6)} > 1)')

# ---------------------------------------------------------------- CLAIM 3
def claim3():
    n = 0; worst = Fr(0)
    for case in range(60):
        V = tuple(range(5)); S = (0, 1)
        w = {e: 1+rfr(0, 3) for e in itertools.combinations(V, 2) if rng.random() < .75}
        f = {2: rfr(0, 2), 3: rfr(0, 2), 4: 1+rfr(0, 1)}
        one = {i: Fr(1) for i in V}
        I = Ising(V, w, one); R = Ising((2, 3, 4), w, one); Y = lin(f, f)
        dif = I.E(lambda c: Y(c)**2)-R.E(lambda c: Y(c)**2)
        g = [I.E(lambda c: c[s]*Y(c)) for s in S]; k = I.E(lambda c: c[0]*c[1])
        # sup over lambda >= 0 of (g.l)^2/(l0^2+l1^2+2k l0 l1)
        l0, l1 = g[0]-k*g[1], g[1]-k*g[0]
        p = (g[0]*l0+g[1]*l1)/(1-k*k) if l0 >= 0 and l1 >= 0 else max(g[0], g[1])**2
        need(3, 0 <= dif <= p, 'prediction lemma'); n += 1
        if p: worst = max(worst, dif/p)
    # plane sums on ring(4) x path(9), exact integers. States by bits.
    A = 4; NS = 1 << A; ring_worst = Fr(0); ctrl = Fr(0); m = 0
    sp = [[1 if s >> i & 1 else -1 for i in range(A)] for s in range(NS)]; mag = [sum(s) for s in sp]
    for num, den in ((5, 4), (3, 2), (2, 1)):     # exp(2K) = num/den
        w2 = Fr(num, den)
        intra = [w2**(sum(1 for i in range(A) if s[i] == s[(i+1) % A])) for s in sp]
        T = [[w2**sum(1 for i in range(A) if a[i] == b[i]) for b in sp] for a in sp]
        def prop(v): return [intra[b]*sum(v[a]*T[a][b] for a in range(NS)) for b in range(NS)]
        N = 9; L = [intra[:]]
        for _ in range(N-1): L.append(prop(L[-1]))
        Zt = sum(L[-1]); back = [[Fr(1)]*NS]
        for _ in range(N-1): back.append([sum(T[a][b]*intra[b]*back[-1][b] for b in range(NS)) for a in range(NS)])
        def H(i, k):
            v = [mag[s]*L[i][s] for s in range(NS)]
            for _ in range(k-i): v = prop(v)
            return sum(v[s]*mag[s]*back[N-1-k][s] for s in range(NS))/Zt/A
        c = 4
        for i in range(0, 4):
            for k in range(5, 9):
                r = H(c, c)*H(i, k)/(H(i, c)*H(c, k)); need(3, r <= 2, 'plane sums')
                ring_worst = max(ring_worst, r); m += 1
        ctrl = max(ctrl, ring_worst)
    need(3, ctrl > 1, 'negative control 3 did not fail')
    say(f'  exact: prediction lemma on {n} graphs, largest ratio {float(worst):.4f}. Plane sums, {m} triples, largest H(0)H(n+m)/(H(n)H(m)) = {float(ring_worst):.4f} (allowed 2)')
    say(f'  negative control: constant 1 in place of 2 is violated ({float(ctrl):.4f} > 1)')

# ---------------------------------------------------------------- CLAIM 4
def Aprime(d): return 3*(4*d*math.factorial(d)*20**d+1)
def cd(d): return Fr(1, 16*Aprime(d))

def claim4():
    # printed constants: c_3 >= 3.6e-8, 2c_3 >= 7.2e-8, c_2 >= 3.2e-6
    need(4, Aprime(3) == 1728003 and Aprime(2) == 19203, 'A values')
    need(4, cd(3) >= Fr(36, 10**9) and 2*cd(3) >= Fr(72, 10**9) and cd(2) >= Fr(32, 10**7), 'printed c_d')
    for d in range(2, 7):               # 3(1+4 d d! (5R)^d) <= A'_d X^d for R = 4X, X = 1+xi >= 1
        for X in (Fr(1), Fr(9, 8), Fr(3), Fr(50)):
            need(4, 3*(1+4*d*math.factorial(d)*(20*X)**d) <= Aprime(d)*X**d, 'A step')
    for q in (Fr(k, 17) for k in range(17)): need(4, (1+q)/(1-q) == 2/(1-q)-1, '(4.3) algebra')
    # four points: two pairings contain a pair at distance >= D/2 (exhaustive)
    pts2 = list(itertools.product(range(4), repeat=2)); cnt = 0
    dist = lambda a, b: max(abs(p-q) for p, q in zip(a, b))
    def pair_ok(P, th=Fr(1, 2)):
        D = max(dist(a, b) for a, b in itertools.combinations(P, 2))
        pr = ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))
        return sum(max(dist(P[a], P[b]), dist(P[c], P[d])) >= th*D for a, b, c, d in pr) >= 2
    for P in itertools.product(pts2, repeat=3):
        cnt += 1; need(4, pair_ok(((0, 0),)+P) , 'pairings')
    for P in itertools.product(range(12), repeat=3):
        cnt += 1; need(4, pair_ok(((0,),)+tuple((p,) for p in P)), 'pairings 1d')
    need(4, not pair_ok(((0,), (10,), (5,), (5,)), Fr(3, 5)), 'negative control 4 did not fail')
    # moment lemma: sum n^d q^n <= d! (1-q)^(-d-1), exact through Eulerian polynomials
    for d in range(1, 7):
        eu = [sum((-1)**j*math.comb(d+1, j)*(k+1-j)**d for j in range(k+1)) for k in range(d)]
        need(4, sum(eu) == math.factorial(d) and min(eu) >= 0, 'Eulerian')
    # growth inequality on the infinite chain (closed forms, 30 digits) and on cylinders
    mp.mp.dps = 30; g1 = mp.mpf(0)
    for k in range(1, 60):
        b = mp.mpf(k)/20; chi = mp.exp(2*b); u4 = 3*mp.exp(6*b)-mp.exp(2*b)
        q = (2*b*chi)/((u4/2)**(mp.mpf(1)/3)*chi**(mp.mpf(2)/3)); g1 = max(g1, q); need(4, q <= 1, 'chain growth')
    g2 = 0.; ir = 0.; cx = 0.; lo = 9.; up = 0.
    for A in (3, 4, 5, 6):
        NS = 1 << A; sp = np.array([[1. if s >> i & 1 else -1. for i in range(A)] for s in range(NS)]); M = sp.sum(1)
        en = (sp*np.roll(sp, 1, axis=1)).sum(1); X = sp@sp.T
        for b in (.1, .2, .3, .4, .5):
            def top(bb): return np.linalg.eigh(np.exp(bb*X+bb*(en[None]+en[:, None])/2))
            def stat(bb):
                ev, U = top(bb); o = U[:, -1]; q = ev/ev[-1]; q[-1] = 0
                c = U.T@(M*o); mu = c**2/A; chi = (mu*(1+q)/(1-q)).sum()
                return ev, U, q, mu, chi
            ev, U, q, mu, chi = stat(b); xi = -1/math.log(q[mu > 1e-12].max())
            dchi = (stat(b+1e-5)[4]-stat(b-1e-5)[4])/2e-5*b
            # u4 per site from a long periodic power series of the top eigenvalue in h (perturbation theory)
            l0 = ev[-1]; Tn = U@np.diag(ev)@U.T/l0; D = [np.diag((M/2)**k/math.factorial(k)) for k in range(5)]
            V = [sum(D[i]@Tn@D[k-i] for i in range(k+1)) for k in range(5)]
            o = U[:, -1]; psi = [o]; lam = [1.]
            Rs = U[:, :-1]@np.diag(1/(1-ev[:-1]/l0))@U[:, :-1].T
            for k in range(1, 5):
                rhs = sum(V[i]@psi[k-i] for i in range(1, k+1)); lk = o@rhs
                rhs = rhs-sum(lam[i]*psi[k-i] for i in range(1, k)); lam.append(lk); psi.append(Rs@rhs)
            # log(1+l2 h^2+l4 h^4): chi = 2 l2/A, u4 = 24 (l4-l2^2/2)/A
            chi2 = 2*lam[2]/A; u4 = 24*(lam[4]-lam[2]**2/2)/A
            need(4, abs(chi2-chi) < 1e-7*chi, 'two ways for chi')
            g = dchi/((-u4/2)**(1/3)*chi**(2/3)); g2 = max(g2, g); need(4, g <= 1, 'cylinder growth')
            aa = q[mu > 1e-12].max(); rat = chi/mu.sum(); lo = min(lo, rat*(1-aa)); up = max(up, rat/(2/(1-aa)-1))
            need(4, rat*(1-aa) >= 1-1e-9 and rat <= (2/(1-aa)-1)*(1+1e-9), '(4.3)')
            f = (mu*(1-q)).sum()*2*b; ir = max(ir, f); need(4, f <= 1+1e-9, 'H(0)-H(1) <= 1/(2J)')
            f = chi*b/(1+xi)**2; cx = max(cx, f); need(4, f <= 1, 'chi <= (1+xi)^2/J')
    say(f'  exact: A_2=19203, A_3=1728003, constants of the window step, {cnt} four-point sets, moment lemma d<=6')
    say(f'  c_2 >= 3.2e-6, c_3 >= 3.6e-8 (exact comparison). Negative control: distance 3D/5 in place of D/2 fails')
    say(f'  float test: growth ratio {mp.nstr(g1,6)} on the chain, {g2:.4f} on cylinders. Largest 2J(H(0)-H(1)) = {ir:.4f} and largest J chi/(1+xi)^2 = {cx:.4f}')
    say(f'  float test of (4.3) on cylinders: smallest (1-a)chi/H(0) = {lo:.4f} (allowed 1), largest chi/H(0) over its upper bound = {up:.4f} (allowed 1)')

# ---------------------------------------------------------------- CLAIM 5
def claim5():
    mp.mp.dps = 40; w = mp.mpf(0); wc = 0.; wr = 0.; n = 0
    m = lambda b, h: mp.sinh(h)/mp.sqrt(mp.sinh(h)**2+mp.exp(-4*b))
    for b in ('.1', '.5', '1', '2'):
        for h in ('.001', '.03', '.3', '1', '3'):
            b_, h_ = mp.mpf(b), mp.mpf(h); M = m(b_, h_)
            mh = mp.diff(lambda t: m(b_, t), h_); mhh = mp.diff(lambda t: m(b_, t), h_, 2); mb = mp.diff(lambda t: m(t, h_), b_)
            q = 2*(h_*mh+b_*mb)**3/(-M*M*mhh); w = max(w, q); need(5, q <= 1, 'field inequality chain')
    # complete graphs (K = beta/N) and the chain, t = log ratio: M(u+t,h) <= e M(u,h) at h = (3/4) t^(3/2),
    # and the form of Remark 6.3, M(u+t,h0) <= e M(u,2h0) at h0 = sqrt(2) t^(3/2)
    def cw(N):
        S = np.arange(-N, N+1, 2.); lg = np.array([math.lgamma(N+1)-math.lgamma((N+s)/2+1)-math.lgamma((N-s)/2+1) for s in S])
        def M(b, h):
            l = lg+b*S**2/(2*N)+h*S; p = np.exp(l-l.max()); return (p*S).sum()/p.sum()/N
        return M
    for M in (cw(20), cw(200), cw(2000), lambda b, h: float(m(mp.mpf(b), mp.mpf(h)))):
        for b in (.3, .8, .95, 1., 1.1, 1.6):
            for t in (.003, .03, .1, .3, 1.):
                h0 = math.sqrt(2)*t**1.5; q = M(b*math.exp(t), h0)/(math.e*M(b, 2*h0)); n += 1; wr = max(wr, q)
                h1 = .75*t**1.5; q1 = M(b*math.exp(t), h1)/(math.e*M(b, h1)); wc = max(wc, q1); need(5, q1 <= 1, 'comparison, Theorem 5')
                need(5, q <= 1, 'comparison')
    # exact: 6x-8x^2 = 9/8 - 8(x-3/8)^2, a quadratic identity checked at more than three points
    for k in range(9):
        x = Fr(k, 8); need(5, 6*x-8*x*x == Fr(9, 8)-8*(x-Fr(3, 8))**2, 'Lee-Yang summand')
    need(5, Fr(9, 8)*Fr(1, 2) == Fr(3, 4)**2, 'Ising field constant 3/4')
    # Lemma 6.2 on complete graphs: -h^2 M_hh / M <= 9/8, from cumulants
    wl = 0.; N = 200; S = np.arange(-N, N+1, 2.)
    lg = np.array([math.lgamma(N+1)-math.lgamma((N+s)/2+1)-math.lgamma((N-s)/2+1) for s in S])
    for b in (.5, .9, 1., 1.05, 1.2, 1.5):
        for h in (.001, .01, .05, .2, 1.):
            l = lg+b*S**2/(2*N)+h*S; p = np.exp(l-l.max()); p /= p.sum(); a = p@S; c3 = p@(S-a)**3
            wl = max(wl, -h*h*c3/a); need(5, -h*h*c3/a <= 1.125, 'Lemma 6.2')
    # phi^4 field form, one site: -M^2 M_hh >= lambda (-M_r)^3
    wp = mp.mpf(0); wq = mp.mpf(0); mp.mp.dps = 25
    for lam, r, h in ((.01, 1, .5), (1, 1, .3), (1, -2, .1), (10, 0, 1), (.1, 1, 2)):
        g = lambda k: mp.quad(lambda t: t**k*mp.exp(-lam*t**4/24-r*t*t/2+h*t), [-30, -10, -5, -2, 0, 2, 5, 10, 30])
        z = g(0); a = [g(k)/z for k in range(4)]
        k3 = a[3]-3*a[2]*a[1]+2*a[1]**3; mr = -(a[3]-a[2]*a[1])/2
        q = lam*(-mr)**3/(-a[1]**2*k3); wp = max(wp, q); need(5, q <= 1, 'phi4 field form')
        need(5, -h*h*k3/a[1] <= mp.mpf(9)/8, 'Lemma 6.2, phi4 site')
        for t in (.05, .5, 2.):         # comparison for phi^4, field (9/(8 lambda))^(1/2) t^(3/2)
            hh = mp.sqrt(mp.mpf(9)/(8*lam))*mp.mpf(t)**1.5; B = 30 if lam >= 1 else 60
            def mg(rr):
                e = lambda x: -lam*x**4/24-rr*x*x/2+hh*x
                xs = [mp.mpf(j)*B/400 for j in range(-400, 401)]; top = max(e(x) for x in xs); ws = [mp.exp(e(x)-top) for x in xs]
                return sum(x*y for x, y in zip(xs, ws))/sum(ws)
            qq = mg(r-t)/(mp.e*mg(r)); wq = max(wq, qq); need(5, qq <= 1, 'phi4 comparison')
        if lam == .01: need(5, 1.1*q > 1, 'negative control 5 did not fail'); qc = q
    say(f'  float test: field inequality, ratio {mp.nstr(w,6)} (chain), {mp.nstr(wp,6)} (phi^4 site). -h^2 M_hh/M at most {wl:.4f} (allowed 1.125)')
    say(f'  float test: comparison of Theorem 5 on {n} Ising cases, largest ratio {wc:.4f}, form of Remark 6.3 {wr:.4f}, phi^4 site {mp.nstr(wq,5)}')
    say(f'  negative control: 1.1 lambda is violated in the field form ({mp.nstr(1.1*qc,6)} > 1)')

TITLE = {1: 'cubic inequality for Ising: identities exact, inequality exact on instances',
         2: 'cubic inequality for lattice phi^4: tested on chains, block limit of the constant tested',
         3: 'q(n+m) <= 2 q(n) q(m): prediction lemma and plane sums exact on instances',
         4: 'main theorem: explicit constants and finite lemmas exact, analytic lemmas tested',
         5: 'magnetization comparison: constants exact, inequality tested on examples'}
if __name__ == '__main__':
    ok = True
    for k, fn in enumerate((claim1, claim2, claim3, claim4, claim5), 1):
        fn(); good = not bad[k]; ok &= good
        say(f'CLAIM {k}: {"PASS" if good else "FAIL"} ({TITLE[k]})')
        if not good: say('   problems: '+'; '.join(sorted(set(bad[k])))[:600])
    say('The theorems rest on the written proofs in proof.md. PASS refers to the checks named in each line.')
    sys.exit(0 if ok else 1)
