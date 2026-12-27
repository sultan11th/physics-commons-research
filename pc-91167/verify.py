"""Checks for the five claims of README.md / proof.md.  Run: python3 -I verify.py
The claims are proved in proof.md, and that text is the certificate.  This program does not prove the continuum
statements.  It tests the main identities and inequalities of the proof on finite analogues: exact lattice gases (full enumeration), random complex
Boltzmann factors (exact Gaussian rationals), and a radial three dimensional closure model."""
import sys, itertools, math, random, time
from fractions import Fraction as Fr
import numpy as np

T0 = time.time(); rng = np.random.default_rng(20261227); random.seed(20261227)
results = {}
def report(n, ok, msg):
    results[n] = results.get(n, True) and bool(ok)
    print(f"  [{n}] {'ok  ' if ok else 'BAD '} {msg}")

# ---------------------------------------------------------------- exact Gaussian rationals
class G:
    __slots__ = ("a", "b")
    def __init__(s, a, b=0): s.a, s.b = Fr(a), Fr(b)
    def __add__(s, o): return G(s.a+o.a, s.b+o.b)
    def __sub__(s, o): return G(s.a-o.a, s.b-o.b)
    def __mul__(s, o): return G(s.a*o.a-s.b*o.b, s.a*o.b+s.b*o.a)
    def __eq__(s, o): return s.a == o.a and s.b == o.b
    def ab(s): return math.sqrt(float(s.a*s.a+s.b*s.b))

def subsets(t):
    for r in range(len(t)+1):
        yield from itertools.combinations(t, r)

def forests(X, Y):
    """edge lists of all forests on X+Y in which every component has exactly one root in X"""
    Y = list(Y); V = list(X)+Y
    for par in itertools.product(V, repeat=len(Y)):
        p = dict(zip(Y, par)); good = True
        for y in Y:
            s, c = set(), y
            while c in p:
                if c in s: good = False; break
                s.add(c); c = p[c]
            if not good: break
        if good: yield list(p.items())

def lemma1(n, m, control=False):
    """phi(X|Y) from its definition by the algebraic inverse, against the recursion (exact) and the forest bound"""
    V = tuple(range(n)); X, Y = V[:m], V[m:]
    t = {}
    for i, j in itertools.combinations(V, 2):
        core = random.random() < .3
        t[i, j] = t[j, i] = G(Fr(random.randint(1, 5), 100) if core else Fr(random.randint(60, 190), 100), Fr(random.randint(-30, 30), 100 if not core else 1000))
    def psi(S):
        r = G(1)
        for i, j in itertools.combinations(S, 2): r = r*t[i, j]
        return r
    inv = {(): G(1)}
    for r in range(1, len(Y)+1):
        for S in itertools.combinations(Y, r):
            acc = G(0)
            for Z in subsets(S):
                if Z: acc = acc + psi(Z)*inv[tuple(y for y in S if y not in Z)]
            inv[S] = G(0)-acc
    direct = G(0)
    for Z in subsets(Y): direct = direct + psi(X+Z)*inv[tuple(y for y in Y if y not in Z)]
    memo = {}
    def phi(A, Bs):
        if not A: return G(1) if not Bs else G(0)
        key = (A, Bs)
        if key in memo: return memo[key]
        x, rest = A[0], A[1:]
        w = G(1)
        for a in rest: w = w*t[x, a]
        acc = G(0)
        for S in subsets(Bs):
            k = G(1)
            for s in S: k = k*(t[x, s]-G(1))
            acc = acc + k*phi(tuple(sorted(rest+S)), tuple(y for y in Bs if y not in S))
        memo[key] = w*acc
        return memo[key]
    same = direct == phi(X, Y)
    # smallest stability constant of the modulus: prod |t| <= e^{betaB |S|}
    bB = max([math.log(max(psi(S).ab(), 1e-300))/len(S) for S in subsets(V) if S]+[0.])
    if control: bB = -0.3
    F = sum(math.prod((t[e]-G(1)).ab() for e in f) for f in forests(X, Y))
    return same, direct.ab() <= math.exp(2*bB*n)*F*(1+1e-12)

# ---------------------------------------------------------------- lattice gas on a ring
class Ring:
    """sites 0..N-1, occupation 0/1 (infinite repulsion at distance 0), weight z^n prod t(d)"""
    def __init__(s, N):
        s.N = N
        s.O = np.array(list(itertools.product((0, 1), repeat=N)), float)
        s.n = s.O.sum(1)
        s.P = np.array([[(s.O*np.roll(s.O, -d, 1)).sum(1)] for d in range(N)])[:, 0, :].T/2.   # sum_d P v = H_v
        s.P[:, 0] = 0
        s.idx = (np.arange(N)[None, :]-np.arange(N)[:, None]) % N
    def w(s, lz, u):
        e = s.n*lz - s.P @ u          # beta = 1
        return np.exp(e)
    def solve_lz(s, u, rho0, lz=0.):
        for _ in range(100):
            w = s.w(lz, u); Z = w.sum(); m = (w*s.n).sum()/Z; vr = (w*s.n**2).sum()/Z-m*m
            st = (m-rho0*s.N)/vr; lz = lz-st
            if abs(st) < 1e-15: break
        return lz
    def pair(s, u, rho0, lz=0.):
        lz = s.solve_lz(u, rho0, lz); w = s.w(lz, u); w = w/w.sum()
        return (w @ s.P)*2/s.N, lz
    def jac(s, u, rho0):
        """A = -F'(u) at fixed density, exact covariances, acting on functions of d=0..N-1 (d=0 inert)"""
        rho2, lz = s.pair(u, rho0); w = s.w(lz, u); w = w/w.sum()
        Pc = s.P-w@s.P; nc = s.n-w@s.n
        C = (Pc*w[:, None]).T@Pc; c = (Pc*w[:, None]).T@nc; vn = (w*nc*nc).sum()
        return (C-np.outer(c, c)/vn)*2/s.N, rho2, lz

def cumulant_kernel(R, u, rho0):
    """M,T,K of Lemma 5 from Ursell functions. Returns full kernel and the pieces"""
    N, O = R.N, R.O
    lz = R.solve_lz(u, rho0); w = R.w(lz, u); w = w/w.sum()
    r = w@O; rho = r[0]
    off = 1-np.eye(N)
    r2 = np.einsum('c,ci,cj->ij', w, O, O)*off
    O0 = w*O[:, 0]
    r3 = np.einsum('c,ci,cj->ij', O0, O, O)*off; r3[0, :] = 0; r3[:, 0] = 0
    r4 = np.einsum('c,ci,cj,ck->ijk', O0, O, O, O)
    r4 *= off[:, :, None]*off[:, None, :]*off[None, :, :]; r4[0] = 0; r4[:, 0] = 0; r4[:, :, 0] = 0
    om = r2-rho**2; o1 = om[0]
    # omega3(0,i,j), omega4(0,i,j,k)
    w3 = r3-rho*(om[0][:, None]+om[0][None, :]+om)-rho**3
    full3 = np.array([np.roll(np.roll(w3, a, 0), a, 1) for a in range(N)])       # full3[a,b,c]
    w4 = (r4 - rho*(w3[:, :, None]+w3[:, None, :]+w3[None, :, :]*0) - rho*w3[None, :, :] - rho*full3
          - (o1[:, None, None]*om[None, :, :]+o1[None, :, None]*om[:, None, :]+o1[None, None, :]*om[:, :, None])
          - rho**2*(o1[:, None, None]+o1[None, :, None]+o1[None, None, :]+om[:, :, None]+om[:, None, :]+om[None, :, :]) - rho**4)
    chi = rho+o1.sum()
    sh = lambda j: (np.arange(N)+j) % N
    a = o1+.5*np.array([w3[np.arange(N), sh(j)].sum() for j in range(N)])
    K = 2*w3-2/chi*np.outer(a, a)+.5*np.array([w4[:, np.arange(N), sh(j)].sum(1) for j in range(N)]).T
    T = 2*rho*om+om@om
    return np.diag(r2[0]), T, K, a, chi, lz

def ev(M):       # even projection
    N = len(M); q = (-np.arange(N)) % N
    return (M+M[q])/2

# ---------------------------------------------------------------- hidden cells (Lemma 4)
def hidden_cells(control=False):
    """7 or 8 sites on a line: cells {0,1,2},{4,5,6} plus outside sites. Random pair law, random v, c."""
    cells = [(0, 1, 2), (4, 5, 6)] if rng.random() < .5 else [(0, 1), (3, 4), (6, 7)]
    n = 7 if len(cells) == 2 else 8
    out = [i for i in range(n) if all(i not in c for c in cells)]
    u = np.concatenate([[0], np.sort(rng.exponential(2., 1)), rng.normal(0, .4, n-1)])
    v = rng.normal(0, 1, n+1); v[1:] *= rng.choice([1., 0.05, 3.], n); c = rng.normal(0, 2); z = rng.uniform(.2, 1.5)
    if rng.random() < .3: v[:] = 1.; c = rng.normal(1, .3)
    t = lambda i, j: math.exp(-u[abs(i-j)])
    conf = [tuple(i for i in range(n) if b >> i & 1) for b in range(2**n)]
    wt = lambda s: z**len(s)*math.prod(t(i, j) for i, j in itertools.combinations(s, 2))
    X = lambda s: sum(v[abs(i-j)] for i, j in itertools.combinations(s, 2))-c*len(s)
    W = np.array([wt(s) for s in conf]); Z = W.sum(); W /= Z; xs = np.array([X(s) for s in conf])
    var = (W*xs**2).sum()-(W*xs).sum()**2
    e2B = math.exp(2*max([math.log(math.prod(t(i, j) for i, j in itertools.combinations(s, 2)))/len(s) for s in conf if s]+[0.]))
    nc = len(cells); states = [[s for s in subsets(cl) if len(s) <= 2] for cl in cells]
    U = lambda a, b: math.prod(t(i, j) for i in a for j in b)
    kap = {(i, j): min(U(a, b) for a in states[i] for b in states[j]) for i, j in itertools.combinations(range(nc), 2)}
    pairs = list(kap)
    group = {}   # (zeta, g, states of non isolated good cells) -> list of (isolated states, prob, X)
    tot = 0.
    for s, w, x in zip(conf, W, xs):
        loc = [tuple(i for i in s if i in cl) for cl in cells]; good = [len(a) <= 2 for a in loc]
        gp = [p for p in pairs if good[p[0]] and good[p[1]]]
        for g in itertools.product((0, 1), repeat=len(gp)):
            pr = w
            for b, p in zip(g, gp):
                q = U(loc[p[0]], loc[p[1]])/kap[p]-1
                pr *= (q if b else 1)/(1+q)
            if pr == 0: continue
            iso = tuple(good[i] and not any(b and i in p for b, p in zip(g, gp)) for i in range(nc))
            key = (tuple(i for i in s if i in out), g, iso, tuple(None if iso[i] else loc[i] for i in range(nc)))
            group.setdefault(key, []).append((tuple(loc[i] for i in range(nc) if iso[i]), pr, x)); tot += pr
    cond = low = 0.; fact = 0.
    for key, L in group.items():
        p = np.array([q for _, q, _ in L]); m = p.sum(); xx = np.array([x for *_, x in L])
        vr = max((p*xx**2).sum()/m-((p*xx).sum()/m)**2, 0); cond += m*vr
        iso = [i for i in range(nc) if key[2][i]]
        fixed = list(key[0])+[j for a in key[3] if a and len(a) > 2 for j in a]   # outside and bad cells only
        pi = {i: {x: z*math.prod(t(x, f) for f in fixed) for x in cells[i]} for i in iso}
        # the conditional law must factorise with the one-cell weights
        one = {i: {s: math.prod(pi[i][x] for x in s)*(t(*s) if len(s) == 2 else 1) for s in states[i]} for i in iso}
        Zi = {i: sum(one[i].values()) for i in iso}
        for ss, q, _ in L:
            fact = max(fact, abs(q/m-math.prod(one[i][s]/Zi[i] for i, s in zip(iso, ss))))
        P = {i: sum(pi[i].values()) for i in iso}; lb = 0.
        for i in iso:
            lb += sum(pi[i][x]*pi[i][y]*t(x, y)*v[abs(x-y)]**2 for x in cells[i] for y in cells[i] if x != y)/(8*e2B**2*(1+P[i])**4)
        for i, j in itertools.combinations(iso, 2):
            lb += sum(pi[i][x]*pi[j][y]*v[abs(x-y)]**2 for x in cells[i] for y in cells[j])/(4*e2B**2*(1+P[i])**3*(1+P[j])**3)
        if control: lb *= 200*e2B**2
        assert control or lb <= vr*(1+1e-9)+1e-13, "conditional bound"
        low += m*lb
    return abs(tot-1) < 1e-12 and fact < 1e-12, var, cond, low

# ================================================================ CLAIM 1
print("Claim 1: forest bound for complex potentials, structure of the Jacobian")
ok1 = ok2 = True; cnt = 0
for n, m, rep in [(2, 1, 20), (3, 1, 20), (3, 2, 20), (4, 1, 12), (4, 2, 12), (5, 1, 6), (5, 2, 6), (5, 3, 6), (6, 2, 2)]:
    for _ in range(rep):
        a, b = lemma1(n, m); ok1 &= a; ok2 &= b; cnt += 1
report(1, ok1, f"definition of phi(X|Y) equals the recursion, exact arithmetic, {cnt} random complex instances")
report(1, ok2, "forest bound holds on the same instances")
ctl = [lemma1(4, 2, True)[1] for _ in range(30)]
report(1, not all(ctl), f"negative control: too small stability constant is caught ({ctl.count(False)} of 30)")
worst = 0; sym = 0; near = 0
for N in (6, 7, 8):
    R = Ring(N)
    for rep in range(6):
        u = np.zeros(N); h = N//2
        half = rng.normal(0, .5, h); half[0] = [0.5, 3., 12., 30., 1., 6.][rep]
        for d in range(1, h+1): u[d] = u[N-d] = half[d-1]
        rho0 = rng.uniform(.05, .3)
        M, T, K, a, chi, lz = cumulant_kernel(R, u, rho0)
        kern = ev(M+T+K)
        A, rho2, _ = R.jac(u, rho0)
        q = (-np.arange(N)) % N
        cs = np.zeros((N, N))
        for j in range(1, N):               # complex step derivative of F at fixed density
            du = np.zeros(N, complex); du[j] += .5; du[N-j] += .5
            f, _ = R.pair(u+1e-30j*du, rho0, lz+0j); cs[:, j] = -f.imag/1e-30
        E = lambda Q: ev(ev(Q).T).T[1:, 1:]
        worst = max(worst, abs(E(kern)-E(cs)).max(), abs(E(A)-E(cs)).max())
        sym = max(sym, abs(E(kern)-E(kern).T).max())
        near = max(near, (abs(E(T+K))[0]/np.exp(-u[1])).max())
report(1, worst < 1e-11, f"-F'(u) = M+T+K against complex step differentiation at fixed density, 18 lattice gases, max error {worst:.1e}")
report(1, near < 50, f"the row of T+K at the core stays O(e^-beta u) for core heights up to 30, max ratio {near:.2f}")
bad = abs(E(M+T+K+np.outer(a, a))-E(cs)).max()
report(1, bad > 1e-6, f"negative control: a wrong coefficient of the rank one term is caught, error {bad:.1e}")

# ---- resummation of forests: S(X|P) coefficients against t^{..} H chains on a ring (Lemma 2)
def resum(N, X, P, nmax):
    fb = np.abs(rng.normal(0, 1, N)); fb = (fb+fb[(-np.arange(N)) % N])/2; fb = fb/fb.sum()*0.3
    cb = fb.sum(); f = lambda i, j: fb[(i-j) % N]
    pos = {('x', i): p for i, p in enumerate(X)} | {('p', i): p for i, p in enumerate(P)}
    co = []
    for n in range(nmax+1):
        Y = [('y', i) for i in range(n)]; s = 0.
        for F in forests([('x', i) for i in range(len(X))], [('p', i) for i in range(len(P))]+Y):
            for ys in itertools.product(range(N), repeat=n):
                q = dict(pos); q.update(zip(Y, ys)); s += math.prod(f(q[a], q[b]) for a, b in F)
        co.append(s/math.factorial(n))
    return fb, cb, co
N = 3; fb, cb, co = resum(N, (0, 1), (2,), 3)
import numpy.polynomial.polynomial as Po
tr = lambda p: np.array(list(p[:4])+[0]*(4-len(p[:4])))
tser = np.array([(n+1)**(n-1)*cb**n/math.factorial(n) for n in range(4)], float)
conv = lambda a, b: np.array([sum(a[(i-j) % N]*b[j] for j in range(N)) for i in range(N)])
H = np.zeros((4, N)); g = fb.copy(); tp = np.array([1., 0, 0, 0])
for k in range(4):
    for i in range(N): H[:, i] += np.concatenate([np.zeros(k), tp])[:4]*g[i]
    tp = tr(Po.polymul(tp, tser)); g = conv(g, fb)
pred = tr(Po.polymul(tr(Po.polymul(tser, tr(Po.polymul(tser, tser)))), H[:, 2]+H[:, 1]))
report(1, np.allclose(pred, co, rtol=1e-12), "forest resummation t^{|X|+|P|} sum H agrees with brute force up to three integrated points")

def reduced_forests(nx, np_, q):
    """reduced forests of Lemma 2: every one of the q unmarked points has at least two children"""
    X = [('x', i) for i in range(nx)]; Q = [('q', i) for i in range(q)]
    for F in forests(X, [('p', i) for i in range(np_)]+Q):
        if all(sum(b == c for _, b in F) >= 2 for c in Q): yield F
# formula (1.1) with two marked points (one branch point, marked inner points) on the ring of 3 sites
def ser_mul(a, b, n): return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(n+1)]
def formula11(Xp, Pp, cb, Hser, n, sites, tsr, zero, one):
    """coefficients of a^0..a^n of the right side of (1.1). Hser[d] is the series of H at displacement d"""
    tot = [zero]*(n+1); at = [zero]+tsr[:n]; pw = [one]+[zero]*n
    for q in range(len(Pp)):
        sub = [zero]*(n+1)
        for F in reduced_forests(len(Xp), len(Pp), q):
            for qs in itertools.product(range(sites), repeat=q):
                pos = {('x', i): x for i, x in enumerate(Xp)} | {('p', i): x for i, x in enumerate(Pp)} | {('q', i): x for i, x in enumerate(qs)}
                pr = [one]+[zero]*n
                for a_, b_ in F: pr = ser_mul(pr, Hser[(pos[a_]-pos[b_]) % sites], n)
                sub = [x+y for x, y in zip(sub, pr)]
        tot = [x+y/math.factorial(q) for x, y in zip(tot, ser_mul(pw, sub, n))]; pw = ser_mul(pw, at, n)
    for _ in range(len(Xp)+len(Pp)): tot = ser_mul(tot, tsr, n)
    return tot
def hseries(fb, tsr, n, zero, one):
    S_ = len(fb); g = list(fb); pw = [one]+[zero]*n; at = [zero]+tsr[:n]; H_ = [[zero]*(n+1) for _ in range(S_)]
    for _ in range(n+1):
        H_ = [[h+p*g[d] for h, p in zip(H_[d], pw)] for d in range(S_)]
        g = [sum(g[(d-e) % S_]*fb[e] for e in range(S_)) for d in range(S_)]; pw = ser_mul(pw, at, n)
    return H_
fb, cb, co = resum(3, (0,), (1, 2), 2); tl = [float((n+1)**(n-1))*cb**n/math.factorial(n) for n in range(3)]
pred = formula11((0,), (1, 2), cb, hseries(fb, tl, 2, 0., 1.), 2, 3, tl, 0., 1.)
report(1, np.allclose(pred, co, rtol=1e-12), "formula (1.1) of Lemma 2 with two marked points agrees with brute force on a ring, up to two integrated points")
# one site, weight 1: S(X|P) counts rooted forests, |X| (|X|+|P|+n)^(|P|+n-1) of them. Exact, up to n = 7
n = 7; tq = [Fr((k+1)**k, (k+1)*math.factorial(k)) for k in range(n+1)]; Hq = hseries([Fr(1)], tq, n, Fr(0), Fr(1)); okc = True; shapes = {}
for nx, npp in [(1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (2, 3)]:
    want = [Fr(nx)*Fr(nx+npp+k)**(npp+k-1)/math.factorial(k) for k in range(n+1)]
    okc &= formula11((0,)*nx, (0,)*npp, Fr(1), Hq, n, 1, tq, Fr(0), Fr(1)) == want
    shapes[nx, npp] = [sum(1 for _ in reduced_forests(nx, npp, q)) for q in range(npp+1)]
report(1, okc and all(c[-1] == 0 for c in shapes.values()), f"formula (1.1) counts all rooted forests exactly for |X|<=2, |P|<=3, up to seven integrated points, shapes by number of branch points for |X|=1, |P|=3: {shapes[1, 3]}")
nob = ser_mul([Fr(16)]+[Fr(0)]*n, tq, n)
report(1, nob != [Fr(4+k)**(2+k)/math.factorial(k) for k in range(n+1)], "negative control: dropping chains and branch points gives a wrong count")

# ================================================================ CLAIM 2
print("Claim 2: weighted coercivity by hidden cells")
rs = [hidden_cells() for _ in range(40)]
report(2, all(r[0] for r in rs), "latent graph construction: total mass one and exact product law of isolated cells, 40 instances")
report(2, all(r[3] <= r[2]*(1+1e-9) and r[2] <= r[1]*(1+1e-9) for r in rs), f"explicit bound <= conditional variance <= Var(H_v-cN), smallest ratio bound/variance {min(r[3]/r[1] for r in rs):.1e}")
rc = [hidden_cells(True) for _ in range(10)]
report(2, any(r[3] > r[1] for r in rc), "negative control: the bound multiplied by a large constant is violated")
R = Ring(12); cc = []
for ht in (2, 6, 12, 24):
    u = np.zeros(12)
    for d in range(1, 7): u[d] = u[12-d] = ht if d == 1 else -.4/d**4*16
    A, rho2, _ = R.jac(u, .25); h = 7
    B = np.array([[A[i, j]+A[i, -j] if j not in (0, 6) else A[i, j] for j in range(1, h)] for i in range(1, h)])
    w = np.sqrt(np.array([2., 2, 2, 2, 2, 1])); S = B*w[:, None]/w[None, :]; E0 = np.exp(-u[1:h])
    cc.append(np.linalg.eigvalsh((S+S.T)/2/np.sqrt(np.outer(E0, E0)))[0])
report(2, min(cc) > .2*max(cc) > 0, "ring of 12 sites, best constant in A >= c e^-u for core heights 2,6,12,24: "+", ".join(f"{c:.4f}" for c in cc))

# ================================================================ CLAIM 3
print("Claim 3: Lipschitz bound of the Jacobian relative to e^{-beta u}")
def reduced(R, u, rho0):
    N = R.N; h = N//2; A, rho2, _ = R.jac(u, rho0)
    w = np.array([2.]*(h-1)+[1.]); B = np.array([[A[i, j]+(A[i, -j] if j != h else 0) for j in range(1, h+1)] for i in range(1, h+1)])
    return B*np.sqrt(w)[:, None]/np.sqrt(w)[None, :], rho2[1:h+1]
R = Ring(10); mx = []
for ht in (1, 8, 16, 30):
    m = 0
    for _ in range(20):
        half = np.concatenate([[ht], rng.normal(0, .3, 4)]); dv = rng.uniform(-1, 1, 5)*10**rng.uniform(-3, -1)
        full = lambda q: np.concatenate([[0], q, q[-2::-1]])
        A1, _ = reduced(R, full(half), .2); A2, _ = reduced(R, full(half+dv), .2); e = np.exp(-half)
        m = max(m, np.linalg.norm((A1-A2)/np.sqrt(np.outer(e, e)), 2)/abs(dv).max())
    mx.append(m)
report(3, max(mx) < 5 and max(mx) < 4*min(mx), "constant for core heights 1,8,16,30: "+", ".join(f"{c:.3f}" for c in mx))

# ================================================================ CLAIM 4
print("Claim 4: convergence of the regularized iteration")
R = Ring(12); okm = okc = True; info = []
for lam in (1e-3, 1e-1, 1.):
    half = np.array([14., 1.5, -.5, -.2, -.05, -.02]); full = lambda q: np.concatenate([[0], q, q[-2::-1]])
    w = np.sqrt(np.array([2.]*5+[1.])); ud = half; Fd = R.pair(full(ud), .15)[0][1:7]
    e = rng.uniform(-1, 1, 6)*.05; e[0] = .05; E0 = e.copy(); u = ud+e; prev = np.linalg.norm(w*e); sup = 0
    n = 400 if lam < 1 else 8000
    for k in range(n):
        A, r2 = reduced(R, full(u), .15)
        A = A/w[:, None]*w[None, :]
        u = u+np.linalg.solve(lam*np.eye(6)+A, r2-Fd)
        e = u-ud; nn = np.linalg.norm(w*e); okm &= nn <= prev*(1+1e-10)+1e-13; prev = nn; sup = max(sup, abs(e).max())
    res = abs(R.pair(full(u), .15)[0][1:7]-Fd).max(); offcore = abs(e[1:]).max()
    okc &= res < 1e-6 and offcore < 1e-4 and sup < .5; info.append(f"lam={lam}: residual {res:.1e}, off core {offcore:.1e}, core error {e[0]:.3f}")
report(4, okm, "ring of 12 sites: the L2 error never increases")
report(4, okc, " | ".join(info))

# radial 3d closure model F1(u) = rho^2 e^{-u}(1+rho f*f), the gradient of a truncated free energy
class Radial:
    def __init__(s, n=400, L=12., rho=.05):
        s.n, s.h, s.rho = n, L/(n+1), rho; s.r = s.h*np.arange(1, n+1); s.k = np.pi/L*np.arange(1, n+1); s.w = 4*np.pi*s.r**2*s.h
        s.S = np.sin(np.outer(s.k, s.r))
        s.fw = 4*np.pi*s.h*s.S*s.r[None, :]/s.k[:, None]                  # 3d Fourier transform of radial functions
        s.bw = (np.pi/L)*s.S.T*s.k[None, :]/(2*np.pi**2)/s.r[:, None]
    def F(s, u):
        f = np.exp(-u)-1; return s.rho**2*(1+f)*(1+s.rho*(s.bw@((s.fw@f)**2)))
    def A(s, u):
        f = np.exp(-u)-1; fh = s.fw@f; y = 1+s.rho*(s.bw@fh**2)
        C = s.bw@(fh[:, None]*s.fw)
        return s.rho**2*(np.diag((1+f)*y)+2*s.rho*(1+f)[:, None]*C*(1+f)[None, :])
D = Radial(); al = 6.; r = D.r
ud = 4*(1/(r**12+1e-9)-1/r**6)*0+np.where(r < 1, r**-6., 0)+np.where(r >= 1, 1/r**6*np.cos(np.minimum(np.pi*(r-1), np.pi)), 0)
wt = (1+r*r)**(al/2); Fd = D.F(ud)
As = D.A(ud); q = np.sqrt(D.w); Sy = As*q[:, None]/q[None, :]
report(4, abs(Sy-Sy.T).max() < 1e-9*abs(Sy).max() and np.linalg.eigvalsh((Sy+Sy.T)/2)[0] > -1e-12, "radial model: Jacobian symmetric and nonnegative")
lam = 2e-5; hist = {}
e0 = .1*np.where(r < 1.3, 1., -.5)/wt; e = e0.copy(); u = ud+e; l2 = lambda e: math.sqrt((D.w*e*e).sum()); prev = l2(e); mono = True; drift = frozen = 0
E = np.exp(-ud)
for k in range(1, 1501):
    u = u+np.linalg.solve(lam*np.eye(D.n)+D.A(u), D.F(u)-Fd); e = u-ud
    n2 = l2(e); mono &= n2 <= prev*(1+1e-10); prev = n2
    drift = max(drift, (abs(e-e0)[E > 1e-9]/(k*E[E > 1e-9])).max()); frozen = max(frozen, abs(e-e0)[E <= 1e-9].max())
    if k in (10, 100, 300, 1000, 1500): hist[k] = (n2, abs(wt*(D.F(u)-Fd)).max(), abs(wt*e).max())
report(4, mono and hist[1500][1] < .02*abs(wt*(D.F(ud+e0)-Fd)).max(), "radial model, L2 error, V residual, V error: "+" | ".join(f"k={k}: {a:.2e} {b:.1e} {c:.2e}" for k, (a, b, c) in hist.items()))

# ================================================================ CLAIM 5
print("Claim 5: logarithmic rate")
bound = .1*D.rho**2/lam*10
report(5, drift < bound and frozen < bound*1500*1e-9, f"radial model: |e_k-e_0| <= C k e^-u with C = {drift:.2f} (allowed {bound:.1f}), so the core error is frozen where k e^-u is small")
rat = [hist[k][0]*math.log(k*D.rho**2/lam)**(3/(2*al)) for k in (100, 300, 1000, 1500)]
report(5, max(rat)/min(rat) < 1.25, "radial model: L2 error times (log(k rho^2/lam))^{3/(2 alpha)}: "+", ".join(f"{x:.4f}" for x in rat))
geo = hist[1500][0]/hist[1000][0]
report(5, geo > .9, f"negative control: a geometric or power law decay is excluded, error ratio k=1500 to 1000 is {geo:.3f}")
report(5, abs(hist[1500][2]-abs(wt*e0)[0]) < .02, "radial model: the V error stays at the initial core value")

print()
allok = True
names = {1: "finite tests of the forest bound and of the structure of the Jacobian, proof: Lemmas 1, 2, 5",
         2: "finite tests of the weighted coercivity, proof: Lemmas 4, 5",
         3: "finite tests of the relative Lipschitz bound, proof: Lemma 6",
         4: "iteration on lattice gases and a closure model, proof: Theorem 1",
         5: "rate in a closure model, proof: Theorem 2"}
print("The lines below report tests on finite analogues. The continuum statements are proved in proof.md, not by this program.")
for n in sorted(names):
    good = results.get(n, False); allok &= good
    print(f"CLAIM {n}: {'PASS' if good else 'FAIL'} ({names[n]})")
print(f"time {time.time()-T0:.0f} s", file=sys.stderr)
sys.exit(0 if allok else 1)
