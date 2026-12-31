#!/usr/bin/env python3
"""Checks for: slowest collective decay of k excitations with random detunings.

Run:  python3 -I verify.py      (about ten seconds, one core)
Exact parts use Gaussian rationals or Fractions. Floating-point parts are labelled "float".
The limit theorems (claims 1 and 2) rest on the written proof in proof.md. The program tests
their exponent bookkeeping exactly, and it says so in the claim line.
"""
import sys, itertools, math
from fractions import Fraction as Fr
import numpy as np

ok_all = True
def report(n, good, text):
    global ok_all
    ok_all &= bool(good)
    print("CLAIM %s: %s  %s" % (n, "PASS" if good else "FAIL", text), flush=True)

# ---------------------------------------------------------------- exact sparse operators
class Op:
    """Sparse matrix over the Gaussian rationals: {(row, col): (re, im)}."""
    __slots__ = ("m",)
    def __init__(s, m=None): s.m = m or {}
    def __add__(s, o):
        r = dict(s.m)
        for key, (a, b) in o.m.items():
            c, d = r.get(key, (0, 0)); v = (a + c, b + d)
            if v == (0, 0): r.pop(key, None)
            else: r[key] = v
        return Op(r)
    def scale(s, re, im=0):
        if re == 0 and im == 0: return Op()
        return Op({q: (a*re - b*im, a*im + b*re) for q, (a, b) in s.m.items()})
    def __neg__(s): return s.scale(Fr(-1))
    def __sub__(s, o): return s + (-o)
    def __mul__(s, o):
        rows = {}
        for (i, j), v in o.m.items(): rows.setdefault(i, []).append((j, v))
        r = {}
        for (i, j), (a, b) in s.m.items():
            for l, (c, d) in rows.get(j, ()):
                x, y = r.get((i, l), (0, 0)); r[(i, l)] = (x + a*c - b*d, y + a*d + b*c)
        return Op({q: v for q, v in r.items() if v != (0, 0)})
    def dag(s): return Op({(j, i): (a, -b) for (i, j), (a, b) in s.m.items()})
    def zero(s): return not s.m

def comm(a, b): return a*b - b*a

class Sys:
    def __init__(s, w):
        N = s.N = len(w); s.w = w; dim = 2**N
        s.one = Op({(q, q): (Fr(1), Fr(0)) for q in range(dim)})
        s.sm = [Op({(q ^ (1 << j), q): (Fr(1), Fr(0)) for q in range(dim) if q >> j & 1}) for j in range(N)]
        s.sp = [a.dag() for a in s.sm]
        s.n = [p*m for p, m in zip(s.sp, s.sm)]
        s.Sm = s.tot(s.sm); s.Sp = s.Sm.dag(); s.num = s.tot(s.n)
        s.D = s.tot([s.n[j].scale(w[j]) for j in range(N)])
        s.H = s.D + (s.Sp*s.Sm).scale(Fr(0), Fr(-1, N))
        s.sz = [s.one - s.n[j].scale(Fr(2)) for j in range(N)]          # 1 - 2 n_j
    def tot(s, L):
        r = Op()
        for x in L: r = r + x
        return r
    def P1(s, i, j):                                                     # swap minus one
        return s.sp[i]*s.sm[j] + s.sp[j]*s.sm[i] + (s.sz[i]*s.sz[j] - s.one).scale(Fr(1, 2))
    def R(s, j, wrong=False):
        r = s.n[j]
        for i in range(s.N):
            if i != j:
                c = Fr(-1, s.N)/(s.w[j] - s.w[i])
                if wrong and (i, j) in ((0, 1),): c = -c
                r = r + s.P1(i, j).scale(Fr(0), c)
        return r

W5 = [Fr(1, 17), Fr(3, 13), Fr(19, 47), Fr(20, 47), Fr(8, 9)]

def exponents():
    """Every relative error is (power of log N) * N^e, e affine in (theta, x), k = N^x, on the polygon
    0 <= theta <= 1/14, 0 <= x <= 4/7 - theta.  Test e <= -theta/2 at its four vertices (exact)."""
    F = Fr; V = [(F(0), F(0)), (F(0), F(4, 7)), (F(1, 14), F(0)), (F(1, 14), F(1, 2))]
    s = lambda t, x: F(-8, 7); g = lambda t, x: x - F(13, 7) - t; ds = lambda t, x: F(-8, 7) - t
    Lam = lambda t, x: F(1, 7); be = lambda t, x: F(3, 2)*x - 1
    T = {
     "9-point clusters":            lambda t, x: 9 + 8*s(t, x),
     "beta":                        be,
     "Lam*beta":                    lambda t, x: Lam(t, x) + be(t, x),
     "g/s":                         lambda t, x: g(t, x) - s(t, x),
     "class II count/k (Markov)":   lambda t, x: 3 + g(t, x) + s(t, x) - x + t/2,
     "class III, quadratic":        lambda t, x: 2*be(t, x) - 1 - g(t, x),
     "class III, linear":           lambda t, x: be(t, x) - g(t, x)/2 - x,
     "class IV, quadratic":         lambda t, x: 2*be(t, x) - 1 - ds(t, x),
     "class IV, linear":            lambda t, x: be(t, x) - ds(t, x)/2 - x,
     "Lam*N*dstar":                 lambda t, x: Lam(t, x) + 1 + ds(t, x)}
    good = True
    for name, e in T.items():
        good &= all(e(t, x) <= -t/2 for t, x in V)
    # negative control: beyond 4/7 the same choice of parameters must fail
    bad = any(e(F(0), F(3, 5)) > 0 for e in T.values())
    return good, bad, len(T)

# ---------------------------------------------------------------- float part
def build(w):
    N = len(w); dim = 2**N; st = np.arange(dim); sm = []
    for j in range(N):
        A = np.zeros((dim, dim)); q = st[(st >> j) & 1 == 1]; A[q ^ (1 << j), q] = 1; sm.append(A)
    return sm

def finite_checks(w, k, link):
    """All lemma inequalities of the lower bound with their explicit constants, on every eigenvector (float)."""
    N = len(w); w = np.sort(w); sm = build(w); dim = 2**N; I = np.eye(dim)
    n = [a.T@a for a in sm]; Sm = sum(sm)
    H = sum(w[j]*n[j] for j in range(N)) - 1j/N*Sm.T@Sm
    P1 = lambda i, j: sm[i].T@sm[j] + sm[j].T@sm[i] + ((I-2*n[i])@(I-2*n[j]) - I)/2
    R = [n[j] - 1j/N*sum(P1(i, j)/(w[j]-w[i]) for i in range(N) if i != j) for j in range(N)]
    cl = [[0]]
    for j in range(1, N):
        if w[j]-w[j-1] <= link: cl[-1].append(j)
        else: cl.append([j])
    of = {j: c for c, C in enumerate(cl) for j in C}; m = max(map(len, cl))
    Lam = max(sum(1/(N*abs(w[i]-w[j])) for i in range(N) if of[i] != of[j]) for j in range(N))
    idx = np.array([q for q in range(dim) if bin(q).count("1") == k])
    ev, V = np.linalg.eig(H[np.ix_(idx, idx)])
    pairs = [C for C in cl if len(C) == 2]
    nS = npos = 0
    Lam = max(Lam, 1.)                                      # the lemmas assume Lam >= 1
    slack = {}; ident = 0.                                  # smallest slack per lemma, largest error in beta^2 = N Gamma
    def add(name, x): slack[name] = min(slack.get(name, math.inf), x)
    # precondition: the numerical vector is a joint eigenvector, residual relative to the size of the charge
    joint = 0.; nR = [max(1., abs(Rj).sum(1).max()) for Rj in R]
    s2 = math.sqrt(2)
    for q in range(len(ev)):
        psi = np.zeros(dim, complex); psi[idx] = V[:, q]; psi /= np.linalg.norm(psi)
        b = Sm@psi; be = np.linalg.norm(b); G = -ev[q].imag
        ident = max(ident, abs(be*be - N*G))
        r = [np.vdot(psi, Rj@psi) for Rj in R]
        joint = max(joint, max(np.linalg.norm(Rj@psi - x*psi)/z for Rj, x, z in zip(R, r, nR)))
        tot = sum(np.linalg.norm(sum(sm[j]@psi for j in C))**2 for C in cl)
        add('5', 4*m*(1+4*Lam)**2*k*be**2 - tot)
        ys = [((I-2*n[j])@sm[i]@psi, c) for c, C in enumerate(cl) for i in C for j in C if i != j]
        if ys:
            Y = np.array([y for y, _ in ys]); lhs = np.linalg.norm(Y.conj()@b)**2
            add('6a sharp', (m*(m-1) + (m-1)*(2*be**2+10*be)*Lam)*be**2 - lhs)          # before beta <= 1 is used
            if be <= 1: add('6a', (m*m + 12*m*be*Lam)*be**2 - lhs)                       # as stated
        chis = []; nonS = 0.
        for a in pairs:
            i, j = a; d = w[j]-w[i]; al = 2/(N*d)
            gg = (I-n[i])@(I-n[j]); up = (sm[i].T - sm[j].T)/s2
            PS = up@gg@up.T; PT = I - PS
            pS = np.linalg.norm(PS@psi)**2; pT = np.linalg.norm(PT@psi)
            chi = gg@up.T@psi
            if abs(r[i]) >= al/2:
                lam = 1 + 2*Lam; eps = lam*N*d
                add('7S sharp', min(eps - pT, N*d*(1 + lam*be) - np.linalg.norm(PT@b)))
                add('7S', min(3*Lam*N*d - pT, N*d*(1 + 3*Lam*be) - np.linalg.norm(PT@b)))
                low = N*d*(0.5*(1-2*eps**2) - 2*be**2*lam - 2*be*(1+lam*be) - s2*lam*be)
                add('8 sharp', s2*abs(np.vdot(b, chi)) - low)
                if be <= 1:
                    low8 = N*d/(2*s2)*(1 - 2*(3*Lam*N*d)**2 - 24*Lam*be - 4*be - 12*Lam*be**2)
                    add('8', abs(np.vdot(b, chi)) - low8); npos += low8 > 0
                nS += 1
                chis.append(np.vdot(b, chi))
            else:
                nonS += pS
                Epsi = R[i]@psi - 2j/(N*(w[i]-w[j]))*(PS@psi)
                add('7N', (N*d)**2*np.linalg.norm(Epsi)**2 - pS)
        if pairs:
            dm = max(w[a[1]]-w[a[0]] for a in pairs)
            add('7N total', (N*dm)**2*(1+4*Lam)**2*k - nonS)
        if chis:
            up2 = (1 + (2*be**2+6*be)*Lam)*be**2
            sq = sum(abs(c)**2 for c in chis); add('6b sharp', up2 - sq)
            if be <= 1: add('6b', (1 + 8*be*Lam)*be**2 - sq)
    return slack, ident, nS, len(ev), joint, npos

def gamma_matrix(w, k):
    N = len(w); S = list(itertools.combinations(range(N), k)); ix = {s: i for i, s in enumerate(S)}
    H = np.zeros((len(S),)*2, complex)
    for s, i in ix.items():
        H[i, i] = sum(w[list(s)]) - 1j*k/N
        for a in s:
            for c in range(N):
                if c not in s: H[i, ix[tuple(sorted(set(s)-{a} | {c}))]] = -1j/N
    return np.linalg.eigvals(H)

def richardson(w, a, itmax=60):
    """Fixed point of the Richardson equations near the midpoints of the pairs (a, a+1), sorted w (float)."""
    N = len(w); d = w[a+1]-w[a]; m = (w[a]+w[a+1])/2; t = -1j*N*d*d/8
    def Rf(t):
        z = m+t; S = np.empty(len(a), complex)
        for q, i in enumerate(a):
            v = z[q]-w; v[i] = np.inf; v[i+1] = np.inf; S[q] = (1/v).sum()
        Z = z[:, None]-z[None]; np.fill_diagonal(Z, np.inf)
        return S - 2*(1/Z).sum(1)
    for it in range(itmax):
        new = .5*(1j*N-Rf(t))*(t*t-d*d/4); e = np.max(abs(new-t)/abs(new)); t = new
        if e < 1e-13: break
    resid = np.max(abs(2*t/(t*t-d*d/4) + Rf(t) - 1j*N))/N
    return m, d, t, resid

def permanent_dev(rng):
    """Permanent lemma: |p(I)| >= |p(I minus i)|/2 when off-diagonal absolute row sums are below 1/4 (float)."""
    def per(M):
        q = len(M)
        return sum(np.prod([M[i, p[i]] for i in range(q)]) for p in itertools.permutations(range(q))) if q else 1
    worst = 9
    for _ in range(200):
        q = rng.integers(2, 6); M = rng.normal(size=(q, q)) + 1j*rng.normal(size=(q, q)); np.fill_diagonal(M, 0)
        M *= (.2499/abs(M).sum(1))[:, None]; np.fill_diagonal(M, 1)
        worst = min(worst, abs(per(M))/abs(per(M[1:, 1:])))
    return worst

def main():
    rng = np.random.default_rng(20261231)
    # ---- claims 1, 2
    good, bad, cnt = exponents()
    th = Fr(1, 14); lim = Fr(1, 8)*Fr(1, 3)
    report(1, good and Fr(4, 7)-th == Fr(1, 2) and lim == Fr(1, 24),
           "[limit 1/24 at k=floor(sqrt N): PROVED IN proof.md] tested here: theta=1/14 gives k<=N^(1/2), constant (1/8)(1/3)=1/24, exponents exact")
    report(2, good and bad,
           "[Gamma/A -> 1 for k<=N^kappa, kappa<4/7: PROVED IN proof.md] tested here: %d error exponents <= -theta/2 at all vertices, control beyond 4/7 fails as it must" % cnt)
    # ---- claim 3: charges, exact
    S = Sys(W5); N = S.N; R = [S.R(j) for j in range(N)]
    c1 = all(comm(R[a], R[b]).zero() for a in range(N) for b in range(a))
    c2 = all(comm(R[a], S.H).zero() for a in range(N))
    lin = S.tot([R[j].scale(S.w[j]) for j in range(N)])
    c3 = (lin - S.H - (S.num*(S.num - S.one.scale(Fr(1+N)))).scale(Fr(0), Fr(-1, N))).zero()
    c4 = all((comm(S.Sm, R[j]) - S.sm[j]).zero() for j in range(N))
    C = [1, 2, 3]
    ext = S.tot([S.n[j] for j in C]) + S.tot([S.P1(i, j).scale(Fr(0), Fr(-1, N)/(S.w[j]-S.w[i])) for j in C for i in (0, 4)])
    c5 = (S.tot([R[j] for j in C]) - ext).zero()
    neg = not comm(S.R(1, wrong=True), R[0]).zero()
    report(3, c1 and c2 and c3 and c4 and c5 and neg,
           "[exact, N=5] charges commute with each other and with H, sum w_j R_j = H + const, [S^-,R_j]=s_j^-, internal couplings cancel in clusters. Control: one flipped sign breaks it")
    # ---- claim 4: balance identities, exact
    def balance(X, comD):
        L = X*S.H - S.H.dag()*X
        A = comm(X, S.Sp); B = comm(S.Sm, X)
        rhs = (S.Sp*X*S.Sm).scale(Fr(2)) + A*S.Sm + S.Sp*B
        return (L - comD - rhs.scale(Fr(0), Fr(-1, N))).zero()
    g = True
    for i, j in itertools.permutations(range(N), 2):
        X = S.sp[i]*S.sm[j]
        g &= balance(X, X.scale(S.w[j]-S.w[i]))
        g &= (comm(X, S.Sp) - S.sp[i]*S.sz[j]).zero() and (comm(S.Sm, X) - S.sz[i]*S.sm[j]).zero()
    for i, j, l, m in itertools.permutations(range(N), 4):
        if (i, j, l, m)[0] > 1: continue
        X = S.sp[i]*S.sz[j]*S.sz[l]*S.sm[m]; g &= balance(X, X.scale(S.w[m]-S.w[i]))
        gj, gl = S.one-S.n[j], S.one-S.n[l]
        X = S.sp[i]*gj*gl*S.sm[m]; g &= balance(X, X.scale(S.w[m]-S.w[i]))
        g &= (comm(X, S.Sp) - S.sp[i]*(gj*gl*S.sz[m] - S.sp[j]*gl*S.sm[m] - gj*S.sp[l]*S.sm[m])).zero()
    # singlet operators on sites 0,1, multiplied by 2 or sqrt2 factors so that they stay rational
    a, bb = 0, 1; ga, gb = S.one-S.n[a], S.one-S.n[bb]; gg = ga*gb
    um, up = S.sp[a]-S.sp[bb], S.sp[a]+S.sp[bb]                 # sqrt2 |S><gg| = um gg, sqrt2 |T><gg| = up gg
    PS = (um*gg*um.dag()).scale(Fr(1, 2)); PT0 = (up*gg*up.dag()).scale(Fr(1, 2)); Pee = S.n[a]*S.n[bb]
    O = (up*gg*um.dag()).scale(Fr(1, 2)); de = S.w[a]-S.w[bb]
    g &= (S.P1(a, bb) + PS.scale(Fr(2))).zero() and (PS + PT0 + Pee + gg - S.one).zero()
    g &= balance(O, (PT0-PS).scale(de/2))
    chi2 = gg*um.dag()                                          # sqrt2 * |gg><S|
    ee2 = S.sp[a]*S.sp[bb]*gg*um.dag()                          # sqrt2 * |ee><S|
    g &= (comm(S.Sm, O) - chi2).zero() and (comm(O, S.Sp) + ee2).zero()
    g &= (chi2 - (gb*S.sm[a] - ga*S.sm[bb])).zero()
    ph = S.sm[a]+S.sm[bb]; g &= (ph.dag()*ph - (PT0+Pee).scale(Fr(2))).zero()
    neg = not balance(O, (PT0-PS).scale(de))
    report(4, g and neg, "[exact, N=5] two-point identity, its four-site versions, singlet identity, pair projections. Control: a wrong factor 2 in the detuning term fails")
    # ---- claim 5: Richardson
    good5 = True
    vac = Op({(0, 0): (Fr(1), Fr(0))})
    def inv(z, w):
        x, y = z[0]-w, z[1]; q = x*x+y*y; return (x/q, -y/q)
    zs = [(Fr(1, 3), Fr(-1, 7)), (Fr(2, 5), Fr(-2, 9)), (Fr(5, 7), Fr(-1, 11))]
    for k in (1, 2, 3):
        B = [S.tot([S.sp[j].scale(*inv(z, S.w[j])) for j in range(N)]) for z in zs[:k]]
        def prod(skip=None):
            v = vac
            for q in range(k):
                if q != skip: v = B[q]*v
            return v
        Psi = prod(); rhs = Op()
        for q in range(k):
            cr = sum(inv(zs[q], w)[0] for w in S.w); ci = sum(inv(zs[q], w)[1] for w in S.w)
            for r in range(k):
                if r != q:
                    x, y = inv((zs[q][0]-zs[r][0], zs[q][1]-zs[r][1]), 0); cr -= 2*x; ci -= 2*y
            rhs = rhs + (S.Sp*prod(q)).scale(cr, ci-N)          # coefficient minus iN
        E = (sum(z[0] for z in zs[:k]), sum(z[1] for z in zs[:k]))
        good5 &= (S.H*Psi - Psi.scale(*E) - rhs.scale(Fr(0), Fr(-1, N))).zero()
    pd = permanent_dev(rng)
    w = np.array([.1, .1007, .3, .45, .452, .7, .81, .8112, .97]); m, d, t, rs = richardson(w, np.array([0, 3, 6]))
    ev = gamma_matrix(w, 3); z = (m+t).sum(); small = abs(ev-z).min(); ismin = abs((-ev.imag).min() + t.sum().imag)
    out = []
    for N1 in (10**4, 10**5):
        w1 = np.sort(rng.random(N1)); k1 = math.isqrt(N1); gp = np.diff(w1); le = np.r_[1, gp[:-1]]; ri = np.r_[gp[1:], 1]
        cut = 1/(N1*math.log(N1)**2); iso = np.where(np.minimum(le, ri) > cut)[0]; aa = np.sort(iso[np.argsort(gp[iso])[:k1]])
        m, d, t, r1 = richardson(w1, aa); A = N1/8*(np.sort(gp)[:k1]**2).sum()
        out.append((N1, k1, r1, -t.imag.sum()/(N1/8*(d*d).sum()), -t.imag.sum()/A))
    fl = all(o[2] < 1e-9 and .9 < o[3] < 1.1 for o in out)
    for o in out: print("   float: N=%d k=%d  equation residual/N %.1e  width/(N/8 sum d^2 over chosen pairs) %.4f  width/A %.4f" % o)
    print("   float: N=9 k=3 root sum is an eigenvalue to %.1e and has the smallest width to %.1e. Permanent ratio min %.3f" % (small, ismin, pd))
    report(5, good5 and pd >= .5 and rs < 1e-10 and small < 1e-10 and ismin < 1e-10 and fl,
           "[exact, N=5, k=1,2,3] H Psi - (sum z) Psi = -(i/N) S^+ sum_a (c_a - iN) Psi_a for arbitrary roots. [float] solutions at k=floor(sqrt N) follow the pair formula within 10 percent")
    # ---- claim 6: finite inequalities, float
    slack = {}; nS = nv = 0; jt = idn = 0.; runs = npos = 0
    for N1, k1, tr in ((6, 2, 12), (7, 2, 8), (7, 3, 8), (8, 3, 3), (8, 4, 2)):
        for q in range(tr):
            base = np.sort(rng.random(N1)); w = base.copy(); d0 = 10.**(-rng.integers(2, 5))
            w[1] = w[0]+d0*(1+rng.random())/2
            if q % 2: w[3] = w[2]+d0*(1+rng.random())/2
            if q % 4 == 3: w[4] = w[3]+3*d0*rng.random()
            a, f, b, c, d, e = finite_checks(w, k1, 4*d0)
            for name, x in a.items(): slack[name] = min(slack.get(name, math.inf), x)
            idn = max(idn, f); nS += b; nv += c; jt = max(jt, d); npos += e; runs += 1
    shr = []
    for k1, prs in ((1, 1), (2, 2), (3, 3)):
        w = np.array([.11, .11+3e-5, .4, .4+5e-5, .77, .77+4e-5, .95, .23]); w = w[:2*k1].tolist()+[.95, .23]
        w = np.array(w); g0 = (-gamma_matrix(np.sort(w), k1).imag).min(); dd = [3e-5, 5e-5, 4e-5][:k1]
        shr.append(g0/(len(w)/8*sum(x*x for x in dd)))
    print("   float: %d systems, %d eigenvectors, %d singlet-type pairs (%d with a positive bound in Lemma 8 as stated)" % (runs, nv, nS, npos))
    print("   float: |beta^2 - N Gamma| at most %.1e, joint eigenvector residual relative to the charge norm %.1e" % (idn, jt))
    names = ["5", "6a", "6b", "7S", "7N", "7N total", "8"]
    print("   float: smallest slack (right side minus left side, no tolerance added), constants as stated: " + ", ".join("Lemma %s %.1e" % (q, slack[q]) for q in names))
    print("   float: the same with the sharper constants of the proofs, for every beta: " + ", ".join("%s %.1e" % (q, x) for q, x in sorted(slack.items()) if "sharp" in q))
    print("   float: width over (N/8) sum d^2 with k planted pairs: " + " ".join("%.5f" % x for x in shr))
    neg = all(x < 1.9 for x in shr)      # the constant N/4 in place of N/8 would need ratios >= 2
    report(6, all(q in slack for q in names) and min(slack.values()) >= 0 and idn < 1e-8 and jt < 1e-8 and npos > 10 and all(abs(x-1) < .01 for x in shr) and neg,
           "[float, test and not proof] every inequality of the lower bound, with its explicit constant, holds on all eigenvectors tested. Constant N/8 is attained within 1 percent. Control: N/4 is refuted")
    print("ALL PASS" if ok_all else "SOME CLAIM FAILED"); sys.exit(0 if ok_all else 1)

if __name__ == "__main__": main()
