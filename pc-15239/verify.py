#!/usr/bin/env python3
"""Checks for the edge universality theorem for complex symmetric matrices.
Run:  python3 -I verify.py     (numpy, scipy, sympy). Exit code 0 only if every claim passes.
The theorems are proved in proof.md. This program checks the exact identities (rational arithmetic), the
characteristic calculus (symbolic), the index counting of Section 8 (complete enumeration), the exponents
(fractions), and tests the final statements on random matrices with discrete entry laws. The lines for claims 1, 4 and 5
are consistency tests of theorems, not verifications of them.
"""
import itertools, math, os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
from scipy.special import erfc, gammaincc, gammainc, gammaln
from scipy.integrate import quad, solve_ivp

T0 = time.time(); FAILED = []
def claim(n, ok, text):
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}  [{time.time()-T0:.0f}s]", flush=True)
    if not ok: FAILED.append(n)
def info(*a): print("   ", *a, flush=True)

# ---------------------------------------------------------------- entry laws
def offdiag(law, size, rng):
    if law == "gauss": return (rng.standard_normal(size)+1j*rng.standard_normal(size))/np.sqrt(2)
    if law == "bern":  return (rng.choice([-1., 1.], size)+1j*rng.choice([-1., 1.], size))/np.sqrt(2)
    if law == "skew":  return np.exp(2j*np.pi*rng.integers(0, 3, size)/3)      # E x^3 = 1
    if law == "skew2":
        f = lambda: np.where(rng.random(size) < .2, 2., -.5)
        return (f()+1j*f())/np.sqrt(2)
def diagonal(law, n, rng):
    if law == "gauss": return rng.standard_normal(n)+1j*rng.standard_normal(n)
    if law == "bern":  return offdiag("bern", n, rng)
    if law == "skew":  return 1.5*rng.choice([-1., 1.], n)
    if law == "skew2": return np.zeros(n)
def sample(law, N, rng):
    A = np.triu(offdiag(law, (N, N), rng), 1)
    return (A+A.T+np.diag(diagonal(law, N, rng)))/np.sqrt(N)
LAWS = ["bern", "skew", "skew2"]

# ---------------------------------------------------------------- limit profile and Gaussian finite N density
def Theta(s):
    return .25*erfc(s/np.sqrt(2))+erfc(-s/2)/(2*np.sqrt(2))*(np.exp(-s*s/4)-np.sqrt(np.pi/2)*s/2*np.exp(s*s/4)*erfc(s/np.sqrt(2)))
def rho_over_r(N, x):
    """Akemann-Fyodorov-Savin eq. (9) divided by r, x = N r^2/2, evaluated through logarithms."""
    lk = N/2*np.log(x)-x/2; lG = gammaln(N+2); r = np.sqrt(2*x/N)
    lQ = gammaln(N)+np.log(gammaincc(N, x)); lg = gammaln((N+3)/2)+np.log(gammainc((N+3)/2, x/2))
    a = np.sqrt(x/2)*(np.exp(2*lk-lG)+(N-x/2)*np.exp(lQ-lG))
    b = np.exp(N/2*np.log(2)+lg+lk-lG)+(N-1-x)/2*np.exp(N/2*np.log(2)+lg+lQ-lk-lG)
    return 2*np.sqrt(N)*(a+b)/r

# ================================================================ CLAIM 1
def claim1():
    # (i) complete enumeration of the index patterns of the derivatives of log|det(H - i eta)|
    # letters: a, A = a+N, b, B = b+N.  d/dX_ab H = E_aB + E_bA,  d/dconj(X_ab) H = E_Ba + E_Ab
    D = {"D": [("a", "B"), ("b", "A")], "S": [("B", "a"), ("A", "b")]}
    typ = lambda p: p.lower(); ok = True; seen = {}
    for k in (3, 4):
        for word in itertools.product("DS", repeat=k):
            for ch in itertools.product(range(2), repeat=k):
                e = [D[w][c] for w, c in zip(word, ch)]
                # Tr G D1 G D2 ... : entries G_{end of D_{i-1}, start of D_i}
                G = [(e[i-1][1], e[i][0]) for i in range(k)]
                mixed = [g for g in G if typ(g[0]) != typ(g[1])]
                seen.setdefault((k, len(mixed)), 0); seen[k, len(mixed)] += 1
                ok &= (len(mixed) % 2 == k % 2)
                if k == 3 and len(mixed) == 1:      # G_ab-type times one a-type and one b-type entry
                    rest = sorted(typ(g[0]) for g in G if typ(g[0]) == typ(g[1])); ok &= (rest == ["a", "b"])
    info("index patterns (order, number of mixed entries) -> count:", seen)
    ok &= set(seen) == {(3, 1), (3, 3), (4, 0), (4, 2), (4, 4)}
    # (ii) exponents, xi = 0. This recomputes the arithmetic of the proof. It is not an independent check of the estimates.
    d, c1 = Fr(1, 16), Fr(1, 20); psi = Fr(-1, 4)+d; h = Fr(1, 2)
    ex = {"third order, constants": -h, "third order, one fluctuation": 2*psi, "third order, rest": h+3*psi,
          "fourth order": psi, "fifth order": -h, "eta_0 removal, sigma>eta_2": -d, "eta_0 removal, middle": -d,
          "tiny singular values": h-(h+2*c1)}
    for k, v in ex.items(): info(f"exponent {k}: {v}")
    ok &= max(ex.values()) == Fr(-1, 16)
    ok &= -h+3*c1-h <= -h                    # Section 6: N^(3 c1) Pi(1/N) <= 1
    # (iii) simulation, independent of the proof: edge density of X minus the exact Gaussian density at the same N.
    # For discrete laws this deviation is a real finite N effect, many standard errors large. The theorem says that it tends
    # to 0, so the test is its decay: c = <dev_100, dev_25>/|dev_25|^2 is near 1 if the deviation persists.
    E = np.arange(-1.5, 1.51, .5); rng = np.random.default_rng(11)
    bins = lambda dens, N: np.array([quad(lambda x: dens(x, N)*(1+x/np.sqrt(N)), a, a+.5)[0] for a in E[:-1]])
    exact = {N: bins(lambda x, N: 2*rho_over_r(N, N*(1+x/np.sqrt(N))**2), N) for N in (25, 100)}
    gin = bins(lambda x, N: erfc(np.sqrt(2)*x), 100)
    info("bins of sqrt(N)(|lambda|-1), Gaussian exact N=100:", np.round(exact[100], 3))
    def ginibre(N): return offdiag("bern", (N, N), rng)/np.sqrt(N)          # no symmetry, outside the theorem
    for law in ["gauss"]+LAWS+["control"]:
        dev, se = {}, {}
        for N, n in ((25, 6000), (100, 1500)):
            H = np.array([np.histogram(np.sqrt(N)*(abs(np.linalg.eigvals(ginibre(N) if law == "control" else sample(law, N, rng)))-1), E)[0]
                          for _ in range(n)])/np.sqrt(N)
            m = H.mean(0); dev[N] = m-exact[N]; se[N] = H.std(0).max()/np.sqrt(n)
        big = {N: np.max(abs(dev[N])) for N in dev}; neg = np.max(abs(m-gin))
        c = dev[100]@dev[25]/(dev[25]@dev[25]); cs = se[100]/np.linalg.norm(dev[25])
        info(f"law {law:7s} max deviation N=25: {big[25]:.4f} = {big[25]/se[25]:.1f} s.e., N=100: {big[100]:.4f} = {big[100]/se[100]:.1f} s.e."
             + ("" if law == "gauss" else f", ratio c = {c:.2f} +- {cs:.2f}") + f", distance to the Ginibre profile {neg:.3f}")
        if law == "gauss": ok &= all(big[N] < 4*se[N] for N in big)
        elif law == "control": ok &= c > .85                                # negative control: here the deviation persists
        else: ok &= c < .75 and big[100] < big[25]
        if law != "control": ok &= neg > 2.5*big[100] and neg > 10*se[100]  # negative control: the Ginibre profile is rejected
    claim(1, ok, "consistency test of Theorem 1 (universality, proved in proof.md): index patterns by enumeration, exponent arithmetic of the proof recomputed, decay of the finite N deviation for three discrete laws. Not a verification of the theorem")

# ================================================================ CLAIM 2
def claim2():
    ok = True; s = np.linspace(-4, 4, 41); last = None
    for N in (10**2, 10**4, 10**6):
        err = np.max(abs(rho_over_r(N, N+np.sqrt(N)*s)-Theta(s))); info(f"N={N}: sup over |s|<=4 of |rho/r - Theta| = {err:.2e}, times sqrt(N) = {err*np.sqrt(N):.3f}")
        ok &= err*np.sqrt(N) < 1; ok &= last is None or err < last/5; last = err
    for N in (2, 3, 7, 40):
        I = quad(lambda r: r*rho_over_r(N, N*r*r/2), 1e-9, 1.5+6/np.sqrt(N)+1, limit=200)[0]; ok &= abs(I-1) < 1e-6
    # independent simulation of the finite N formula
    rng = np.random.default_rng(5)
    for N in (2, 3):
        n = 200000; A = offdiag("gauss", (n, N, N), rng); A = np.triu(A, 1); A = A+np.transpose(A, (0, 2, 1))
        dg = rng.standard_normal((n, N))+1j*rng.standard_normal((n, N)); A[:, range(N), range(N)] = dg
        r = np.sqrt(2)*abs(np.linalg.eigvals(A/np.sqrt(N))).ravel()
        for a, b in ((0, .7), (.7, 1.3), (1.3, 3)):
            p = quad(lambda r: r*rho_over_r(N, N*r*r/2), max(a, 1e-9), b)[0]; q = np.mean((r >= a) & (r < b))
            ok &= abs(p-q) < 4*np.sqrt(.25/n); info(f"N={N} P({a}<r<{b}) formula {p:.4f} simulation {q:.4f}")
    x = np.linspace(-3, 3, 13); neg = np.max(abs(.5*erfc(x/np.sqrt(2))-rho_over_r(10**6, 10**6+10**3*x)))
    ok &= neg > .05                          # negative control: Ginibre profile
    claim(2, ok, "numerical check of the limit profile (1/pi)Theta(2 Re w) (Theorem 2): exact Gaussian density converges to it, Ginibre profile rejected")

# ================================================================ CLAIM 3 (exact arithmetic)
class Q2:                                     # Gaussian rationals
    __slots__ = ("a", "b")
    def __init__(s, a, b=0): s.a, s.b = Fr(a), Fr(b)
    def __add__(s, o): o = q2(o); return Q2(s.a+o.a, s.b+o.b)
    __radd__ = __add__
    def __neg__(s): return Q2(-s.a, -s.b)
    def __sub__(s, o): return s+(-q2(o))
    def __rsub__(s, o): return q2(o)-s
    def __mul__(s, o): o = q2(o); return Q2(s.a*o.a-s.b*o.b, s.a*o.b+s.b*o.a)
    __rmul__ = __mul__
    def conj(s): return Q2(s.a, -s.b)
    def inv(s): n = s.a**2+s.b**2; return Q2(s.a/n, -s.b/n)
    def __eq__(s, o): o = q2(o); return s.a == o.a and s.b == o.b
def q2(x): return x if isinstance(x, Q2) else Q2(x)
def mul(A, B): return [[sum((A[i][k]*B[k][j] for k in range(len(B))), Q2(0)) for j in range(len(B[0]))] for i in range(len(A))]
def herm(A): return [[A[j][i].conj() for j in range(len(A))] for i in range(len(A[0]))]
def inv_det(A):
    n = len(A); M = [list(r)+[Q2(int(i == j)) for j in range(n)] for i, r in enumerate(A)]; det = Q2(1)
    for c in range(n):
        p = next(r for r in range(c, n) if not M[r][c] == 0)
        if p != c: M[c], M[p] = M[p], M[c]; det = -det
        det = det*M[c][c]; iv = M[c][c].inv(); M[c] = [x*iv for x in M[c]]
        for r in range(n):
            if r != c: f = M[r][c]; M[r] = [x-f*y for x, y in zip(M[r], M[c])]
    return [r[n:] for r in M], det
def tr(A): return sum((A[i][i] for i in range(len(A))), Q2(0))
def cumulant_norms():
    """Lemma 2.2a: norms (2.8b), (2.8c) of arXiv 1705.10661 for kappa = 1 on tuples of labels in one orbit, exact counts."""
    ok = True; ctrl = []
    for N in (2, 4, 8, 16):
        n = 2*N; hat = lambda x: (x+N) % n
        direct = lambda p: {p, (hat(p[0]), hat(p[1]))}
        orbit = lambda p: direct(p) | {(hat(p[1]), hat(p[0])), (p[1], p[0])}
        labels = [(x, y) for x in range(n) for y in range(n) if (x < N) != (y < N)]
        ty = lambda p, q: "d" if q in direct(p) else "c"
        out = {k: {} for k in ("dd", "dc", "cd", "cc")}; wrong = {}
        for p in labels:
            for q in orbit(p):
                ok &= ty(p, q) == ty(q, p)
                for r in orbit(p):
                    k = ty(p, q)+ty(p, r)
                    ok &= (ty(q, r) == "d") == (ty(p, q) == ty(p, r))       # number of cross pairs is even
                    key = {"dd": (q[1], r[0]), "cc": (q[1], r[0]), "cd": (r[1], p[0]), "dc": (p[1], q[0])}[k]
                    out[k][key] = out[k].get(key, 0)+1
                    if k == "cd": wrong[q[1], r[0]] = wrong.get((q[1], r[0]), 0)+1
        sq = {k: Fr(sum(c*c for c in o.values()), n*n) for k, o in out.items()}
        ok &= all(s <= 16 for s in sq.values())                              # each norm at most 4
        ctrl.append(Fr(sum(c*c for c in wrong.values()), n*n))
    info("cumulant norms of order 3, squared, N=16:", {k: float(s) for k, s in sq.items()}, " control (part cd in the norm dd), N=2,4,8,16:", [float(x) for x in ctrl])
    return ok and all(b > 1.5*a for a, b in zip(ctrl, ctrl[1:]))             # negative control: grows like N
def claim3():
    ok = True; rng = np.random.default_rng(3); rq = lambda: Fr(int(rng.integers(-9, 10)), int(rng.integers(1, 8)))
    neg = 0
    for N in (2, 3, 4):
        for _ in range(4):
            X = [[None]*N for _ in range(N)]
            for i in range(N):
                for j in range(i, N): X[i][j] = X[j][i] = Q2(rq(), rq())
            z = Q2(rq(), rq()+Fr(1, 3)); eta = Fr(int(rng.integers(1, 9)), 5)
            sh = lambda M, w: [[M[i][j]-(w if i == j else 0) for j in range(N)] for i in range(N)]
            Y, Xs = sh(X, z), herm(X); Ys = sh(Xs, z.conj())
            add = lambda M: [[M[i][j]+(eta**2 if i == j else 0) for j in range(N)] for i in range(N)]
            R, P0 = inv_det(add(mul(Ys, Y))); Rt, _ = inv_det(add(mul(Y, Ys)))
            ok &= all(R[i][j] == Rt[j][i] for i in range(N) for j in range(N))          # Lemma 1.1(b)
            G21 = mul(R, Ys); t = tr(R)*Q2(eta/N); Q = tr(mul(X, G21))*Q2(Fr(1, N))-t*t  # m^2 = -t^2
            # d/dz of log det((X*-zbar)(X-z)+eta^2), zbar kept fixed: the determinant is a polynomial of degree N in z.
            # Its derivative at z is obtained by exact interpolation from N+1 values, without the trace formula.
            pts = [Fr(j) for j in range(N+1)]; val = [P0]+[inv_det(add(mul(Ys, sh(X, z+Q2(p)))))[1] for p in pts[1:]]
            der = Q2(0)
            for j in range(N+1):              # derivative at 0 of the Lagrange basis polynomials
                den = Fr(1)
                for k in range(N+1):
                    if k != j: den *= pts[j]-pts[k]
                num = Fr(0)
                for l in range(N+1):
                    if l != j:
                        pr = Fr(1)
                        for k in range(N+1):
                            if k not in (j, l): pr *= -pts[k]
                        num += pr
                der = der+val[j]*Q2(num/den)
            lhs = z*der*P0.inv(); rhs = Q2(N)*(Q2(1)-Q2(eta)*t-t*t-Q)
            ok &= lhs == rhs; neg += (lhs == rhs+Q2(N)*Q)       # negative control: the equation without Q
    ok &= neg == 0
    # covariance operator by complete enumeration of a discrete law, N = 3: off-diagonal (+-1 +-i)/sqrt(2N), diagonal +-3/sqrt(2N)
    N = 3; A = rng.integers(-5, 6, (2*N, 2*N))+1j*rng.integers(-5, 6, (2*N, 2*N)); A22 = A[N:, N:]; A21 = A[N:, :N]
    S1 = np.zeros((N, N), complex); S2 = S1.copy(); cnt = 0; off = [1+1j, 1-1j, -1+1j, -1-1j]
    for e in itertools.product(off, repeat=3):
        for dg in itertools.product((3, -3), repeat=3):
            X = np.diag(np.array(dg, complex)); X[0, 1] = X[1, 0] = e[0]; X[0, 2] = X[2, 0] = e[1]; X[1, 2] = X[2, 1] = e[2]
            S1 += X@A22@X.conj().T; S2 += X@A21@X; cnt += 1
    # entries times sqrt(2N) are Gaussian integers, so all sums are exact. v = u = 9/2.
    I = np.eye(N); full = 2*(np.trace(A22)*I+A22.T)+2*(4.5-2)*np.diag(np.diag(A22))
    ok &= np.array_equal(S1, cnt*full) and np.array_equal(S2, cnt*9*np.diag(np.diag(A21)))
    ok &= not np.array_equal(S1, cnt*(full-2*A22.T))            # negative control: transposed term left out
    ok &= cumulant_norms()
    claim(3, ok, "exact equation z d_z h = N(1 - eta t - t^2 - Q), covariance operator S[G] (Lemmas 1.1, 1.2, 2.1), rational arithmetic, and orbit counts of the cumulant norms (Lemma 2.2a), integer arithmetic")

# ================================================================ CLAIM 4
def tstar(r, eta):
    lo, hi = max(0., math.sqrt(max(0., 1-r*r))-eta), 1/eta
    for _ in range(200):
        mid = (lo+hi)/2
        if mid*(r*r-1+(mid+eta)**2) > eta: hi = mid
        else: lo = mid
    return (lo+hi)/2
def claim4():
    t, e, q, r2, s = sp.symbols("t eta q r2 s"); tau = t+e
    Phi = t*(r2-1+tau**2)-e
    d = sp.diff(Phi, t)*(-t+q)+sp.diff(Phi, e)*(2*t+e)+sp.diff(Phi, r2)*2*r2
    ok = sp.expand(d-Phi-q*(r2-1+tau**2+2*t*tau)) == 0          # Lemma 1.3
    F = t*(sp.exp(2*s)-1+tau**2)-e; Ft = sp.diff(F, t); ts, te = -sp.diff(F, s)/Ft, -sp.diff(F, e)/Ft
    ex = sp.together(ts+(e+2*t)*te+t); num = sp.numer(ex)
    ok &= sp.simplify(sp.expand(num.subs(sp.exp(2*s), (e/t)+1-tau**2))) == 0   # Lemma 3.1(g)
    ok &= sp.expand(sp.diff(Phi, t)*(-t+q)-Phi) != 0            # negative control: wrong characteristic
    # Lemma 3.1 on random arguments, constants for K = 3
    rng = np.random.default_rng(4); w = [0, 9, 0]
    for _ in range(4000):
        N = 10**rng.uniform(2, 9); eta = 10**rng.uniform(-.75*math.log10(N), 1.6); r = 1+(10**rng.uniform(-6, .95) if rng.random() < .6 else -3*rng.random()*N**-.5)
        x = tstar(r, eta); y = tstar(r, eta*1.01); u = tstar(r*1.001, eta)
        ok &= y/1.01 <= x*(1+1e-9) and 1.01*y >= x*(1-1e-9) and u <= x*(1+1e-9) and x < 1/eta
        w[0] = max(w[0], x/eta**(1/3)); w[1] = min(w[1], x/eta)
        w[2] = max(w[2], eta/(x*(max(r*r-1, 0)+x*x)) if eta < 1 else 0)
    info("Lemma 3.1: max t*/eta^(1/3) = %.2f, min t*/eta = %.4f, max eta/(t*((r^2-1)_+ + t*^2)) for eta<1 = %.2f" % tuple(w)); ok &= w[0] < 4 and w[1] > 1e-4 and w[2] < 50
    # formula (4.1) along a true characteristic of one matrix
    N = 40; X = sample("skew", N, rng); th = np.exp(.3j); I = np.eye(N)
    def parts(s, eta):
        z = np.exp(s)*th; Y = X-z*I
        def tQ(et):
            R = np.linalg.inv(Y.conj().T@Y+et*et*I); tt = et*np.trace(R).real/N
            return tt, (np.trace(X@R@Y.conj().T)/N-tt*tt).real
        hh = 1e-4*eta; tt = tQ(eta)[0]; return tt, -(tQ(eta+hh)[1]-tQ(eta-hh)[1])/(2*hh)
    def rhs(s, y):
        eta = y[0]; tt, qq = parts(s, eta); ta = tt+eta; w = math.exp(2*s)-1+ta*ta+2*tt*ta
        return [2*tt+eta, math.exp(-s)*qq*w]
    s1 = math.log(10); sol = solve_ivp(rhs, (0, s1), [N**-.75, 0], rtol=1e-9, atol=1e-12)
    P = lambda s, eta: (lambda tt: tt*(math.exp(2*s)-1+(tt+eta)**2)-eta)(parts(s, eta)[0])
    a, b = P(0, N**-.75), math.exp(-s1)*P(s1, sol.y[0, -1])-sol.y[1, -1]
    info(f"formula (4.1) on one matrix: left {a:.8f} right {b:.8f}"); ok &= abs(a-b) < 1e-6
    # |t - t*| N eta and h - 2N log|z| - c on random matrices
    # Corollary 4.3 says that the spread of h - 2N log|z| over 1-N^(-1/2) <= |z| <= 10 does not grow like a power of N.
    # Test: its root mean square grows by less than 1.3 from N=100 to N=400. (Runs up to N=1600: runs/h_spread.txt.)
    for law in LAWS:
        rms = {}; ctl = {}
        for N, n in ((100, 100), (400, 20)):
            m1 = m2 = m3 = m4 = 0
            for _ in range(n):
                X = sample(law, N, rng); ph = np.exp(2j*np.pi*rng.random()); e1 = N**-.75
                H = []
                for r in (1-N**-.5, 1, 1+N**-.5, 1.3, 2, 5, 10):
                    sv = np.linalg.svd(X-r*ph*np.eye(N), compute_uv=False)
                    for eta in e1*np.array([1, 3, 10, 30]):
                        tt = np.mean(eta/(sv**2+eta**2)); m1 = max(m1, N*eta*abs(tt-tstar(r, eta))); m3 = max(m3, N*eta*abs(tt-tstar(math.sqrt(r*r+.5), eta)))
                    H.append(np.log(sv**2+e1**2).sum()-2*N*math.log(r))
                m2 += np.ptp(H)**2/n
                m4 += np.ptp(np.array(H)+.1*N*np.log([1-N**-.5, 1, 1+N**-.5, 1.3, 2, 5, 10]))**2/n      # control: coefficient 1.9 N
            info(f"law {law:6s} N={N}: max N eta|t-t*| = {m1:.2f}, rms spread of h - 2N log|z| = {m2**.5:.2f} (with 1.9 N: {m4**.5:.1f}), control (r^2 shifted by 1/2) = {m3:.1f}")
            ok &= m1 < 3 and m3 > 3*m1; rms[N] = m2**.5; ctl[N] = m4**.5
        ok &= rms[400] < 1.3*rms[100] and ctl[400] > 2*ctl[100]
    claim(4, ok, "consistency test of the edge local law |t - t*| < N^xi/(N eta) (Proposition 4.1): characteristics symbolic, formula (4.1), discrete laws")

# ================================================================ CLAIM 5
def claim5():
    ok = True; rng = np.random.default_rng(8); N, n = 100, 4000; f = np.array([1, .5, .25])
    for law in LAWS:
        c = np.zeros(3); t2 = 0; b = np.zeros(3)
        for i in range(n):
            X = sample(law, N, rng); g = rng.normal(size=2)*.7
            z = np.exp(2j*np.pi*rng.random())*(1+(g[0]+1j*g[1])/np.sqrt(N))         # window of size N^(-1/2)
            s = np.linalg.svd(X-z*np.eye(N), compute_uv=False); c += s[-1] <= N**-.75*f
            eta = .25*N**-.75; t2 += np.mean(eta/(s*s+eta*eta))**2
            if i < 1000: b += np.linalg.svd(X-.3*z*np.eye(N), compute_uv=False)[-1] <= N**-.75*f
        rat = c/n/f**2; bul = b/1000/f**2
        info(f"law {law:6s} P(s_min<eta)/(N^(3/4) eta)^2 for eta N^(3/4) = 1, 1/2, 1/4:", np.round(rat, 3), f" sqrt(N) E t^2 = {t2/n*np.sqrt(N):.3f}", " bulk control:", np.round(bul, 2))
        ok &= rat.max() < 1.2 and t2/n*np.sqrt(N) < 2 and bul[2] > 2*rat[2]          # control: the edge exponent fails in the bulk
    # Lemma 5.1 on random data: disc centre 0, radius 1 (D(0,2) is the large disc), p = 4
    worst = 0; g = np.linspace(-1, 1, 161); Z = (g[:, None]+1j*g[None, :]); Z = Z[abs(Z) < 1]+1e-7
    big = np.concatenate([rr*np.exp(2j*np.pi*np.arange(400)/400) for rr in (2, 1.9)])
    for _ in range(300):
        k = int(rng.integers(1, 40)); lam = 2.5*np.sqrt(rng.random(k))*np.exp(2j*np.pi*rng.random(k)); a = rng.normal()*5+1j*rng.normal()*5
        v = lambda z: 2*np.log(abs(z[:, None]-lam[None, :])).sum(1)+(a*z).real
        M = v(big).max(); A = max((M-v(np.array([0j]))[0])/2, 1e-9); shift = (M+v(np.array([0j]))[0])/2
        worst = max(worst, (np.mean(abs(v(Z)-shift)**4))**.25/A)
    info(f"Lemma 5.1, p = 4: largest L^p norm over A in 300 random cases = {worst:.2f}"); ok &= worst < 30
    claim(5, ok, "consistency test of the small singular value bound at the edge, int N phi P(s_min<eta) < N^xi (N^(3/4) eta)^2 (Proposition 6.2), discrete laws")

for c in (claim3, claim2, claim4, claim5, claim1): c()
print("ALL CLAIMS PASS" if not FAILED else f"FAILED: {FAILED}"); sys.exit(bool(FAILED))
