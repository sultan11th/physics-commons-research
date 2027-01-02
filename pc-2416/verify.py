"""Checks for the theorem in proof.md. Run: python3 -I verify.py   (numpy and mpmath needed)

What PASS means:
 CLAIM 1, 5: exact rational arithmetic on the explicit inequalities used in the proof. The theorem itself rests on proof.md.
 CLAIM 2, 3: high precision tests of the window lemma and of the transversality lemma on random perturbed families.
 CLAIM 4:    double precision test of the covering lemma on small cases.
Claims 2, 3 and 4 are proved in proof.md. The tests here are independent evidence, not proofs.
The tests use eps=1e-3 (some covering cases eps=0) and hand-picked (m',m). For eps=1e-3 condition (3.2) of the proof,
(5 eps)^r <= (4D)^-4, fails for every r in (0,1). So these tests lie outside the range in which the proof works.
"""
import sys, random
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
mp.mp.dps = 60
OK = {}

def report(n, ok, text):
    OK[n] = ok
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)

# ---------------------------------------------------------------- exact constants (claims 1 and 5)
def constants_ok(N, lam, D, e):
    """All explicit one-step inequalities of sections 2 to 6, for given N, lambda, D, epsilon."""
    b = Fr(101, 100)                                   # upper bound for |(1,sigma)| when |sigma|<=e
    c = [1 + e*e <= b*b, lam >= 20, D == 2*lam]
    c += [Fr(1)+4+Fr(16, 9) <= 9]                      # |(x,y,p)| <= 3 on the unit ball of the weighted norm
    f = Fr(4, 5)
    c += [Fr(3, 4)*(1+3*e) <= f, Fr(1, 2)*(Fr(4, 3)+3*e) <= f, (1+3*e)/2 <= f, (1+3*e)/D <= f, (Fr(4, 3)+3*e)/lam <= f]
    c += [Fr(3, 4)*(Fr(1, 10)+e) <= Fr(1, 10), e/2 <= Fr(1, 10), (1+e)/D <= Fr(1, 10)]      # d/dt of the system
    c += [Fr(1, lam) <= Fr(1, 20), (N-1+e)/lam <= Fr(26, 100), e <= Fr(26, 100)]            # d/dk and d/dq
    # boxes: strips inside (0.6,0.9), disjoint, images cover what is needed
    c += [Fr(16, 10)/D < Fr(3, 10)/N, Fr(6, 10)-e > Fr(1, 2), Fr(155, 100)+e < Fr(21, 10)]
    c += [(Fr(9, 10)+e)/2 < Fr(46, 100), (Fr(46, 100)+e)/2 < Fr(24, 100), (Fr(24, 100)+e)/2 < Fr(24, 100)]
    c += [Fr(24, 100)+Fr(1, 400)+e < Fr(1, 4)]
    # cones
    c += [b*e/(2-b*e) <= e, (lam*e+b*e)/(D-b*e) <= e, b*e <= 2*e, e+e*e <= 2*e]
    c += [(3*e)/(2-b*e)**2 <= Fr(53, 100), ((D+e)*(lam+e)+e*e)/(D-2*e)**2 <= Fr(53, 100), b*2*e*(1+e)/(2-b*e) <= 2*e]
    c += [Fr(53, 100)*5*e+2*e <= 5*e, 8*e <= Fr(1, 10), Fr(1, 10)-3*e >= Fr(9, 100)]
    # derivative bounds and the digit gap
    c += [Fr(2, 3)/(1+7*e) > Fr(1, 2), Fr(4, 3)/(1-7*e) < Fr(3, 2), Fr(1, 10)-Fr(1, 100)-5*e > 0]
    c += [Fr(N-1, lam-1) < Fr(1, 4), lam+2*e < D-2*e, D-2*e > N]
    # extended 3x3 matrices: sqrt(2) < 1.4143, singular values of the model C are at most 1.01 and sqrt(2)
    r2 = Fr(14143, 10000)
    c += [r2*r2 > 2, (2+e)*(r2+e) <= 3, (r2+e)*(Fr(101, 100)+e) <= 2, 1+4*Fr(1, 400) <= Fr(101, 100)**2]
    return all(c)

def omega_ok(N, lam, e):
    """omega = log((lam+2e)/(lam-2e)) <= log(N)/100, written with integer powers, exact."""
    return lam > 2*e and (lam+2*e)**100 <= N*(lam-2*e)**100

def cond_32_possible(D, e):
    """Is (5e)^r <= (4D)^-4 for some r in (0,1)? The left side decreases in r, so this means 5e < (4D)^-4."""
    return 5*e < Fr(1, (4*D)**4)

def exponent_above(j, r, e_exp, s):
    """N=2^j, lambda=2^(j+2), D=2^(j+3), eps=2^-e_exp. Checks s_* > s by rational bounds on base 2 logs.
    Uses log2(9) < 3.17 (since 9^100 < 2^317) and log2(1+-u) within 2u of 0 for 0<=u<=1/2."""
    assert 9**100 < 2**317
    u = Fr(1, 2**(e_exp-1))                            # 2 eps, so |log2(lambda_pm/lambda)| <= 2u and same for D
    num = j+(j+2)-2*u
    den = 2*(j+3+2*u)+(j+2+2*u)+r*Fr(317, 100)
    return num > s*den

good = all(constants_ok(N, 4*N, 8*N, Fr(1, 1000)) for N in list(range(5, 200))+[2**k for k in range(8, 40)])
bad1 = constants_ok(100, 100, 200, Fr(1, 1000))        # control: lambda = N, digits no longer separated
bad2 = constants_ok(10, 40, 80, Fr(1, 10))             # control: perturbation too large
report(1, good and not bad1 and not bad2,
       "explicit one-step inequalities of the proof hold for eps=1/1000, N=5..199 and N=2^8..2^39. Controls fail as they must")

# ---------------------------------------------------------------- perturbed families
class Family:
    """Model plus phi. phi has all derivatives up to order 2 bounded by eps (crude normalisation)."""
    def __init__(self, N, eps, seed, lib, tilt=1):
        self.N, self.lam, self.D, self.eps, self.L, self.tilt = N, 4*N, 8*N, eps, lib, tilt
        rng = random.Random(seed)
        self.terms = {}
        for piece in ["A", "C"]+list(range(N)):
            for comp in (0, 1):
                T = []
                for _ in range(3):
                    a, b = rng.randint(-2, 2), rng.randint(-2, 2)
                    e, g, h = rng.uniform(-3, 3), rng.uniform(-3, 3), rng.uniform(0, 6.28)
                    fr = (2*np.pi*abs(a)+2*np.pi*abs(b)+abs(e)+abs(g)+1)
                    T.append((rng.choice([-1, 1])*eps/(3*1.5*fr*fr), a, b, e, g, h))
                self.terms[(piece, comp)] = T
    def phi(self, piece, comp, x, y, p, q):
        tp = 2*self.L.pi; s = 0
        for c, a, b, e, g, h in self.terms[(piece, comp)]:
            s = s+c*self.L.cos(tp*(a*y+b*p)+e*x+g*q+h)
        return s
    def dphi(self, piece, comp, x, y, p, q):
        tp = 2*self.L.pi; sx = sy = 0
        for c, a, b, e, g, h in self.terms[(piece, comp)]:
            v = -c*self.L.sin(tp*(a*y+b*p)+e*x+g*q+h)
            sx = sx+v*e; sy = sy+v*tp*a
        return sx, sy
    def xi(self, i):
        return (self.L.mpf(6)/10+self.L.mpf(3)*i/(10*self.N)) if self.L is mp else 0.6+0.3*i/self.N

    def solve(self, w, k, t, q, m, sweeps=400, tol=None):
        """Solve the closed orbit system by sweeps. Returns lists x,y and p."""
        L = self.L; mm = len(w); n = 1+m+mm
        x = [0*t for _ in range(n+1)]; y = [0*t+0.5 for _ in range(n+1)]
        for l in range(mm): x[m+1+l] = self.xi(w[l])+0*t
        p = 0*t+0*k+0.5; c0 = 1.5
        for it in range(sweeps):
            old = p
            x[0] = c0+t; y[0] = 0.5+x[1]-t*t-self.phi("C", 0, x[0], y[0], p, q)
            x[n] = x[0]; y[n] = y[0]+k
            for l in range(mm-1, -1, -1):
                j = m+1+l
                fx = self.phi(w[l], 0, x[j], y[j], p, q); fy = self.phi(w[l], 1, x[j], y[j], p, q)
                x[j] = self.xi(w[l])+(x[j+1]-fx-0.5)/self.D
                y[j] = (y[j+1]-self.tilt*w[l]*q-fy)/self.lam
            p = y[m+1]-self.phi("A", 1, x[m], y[m], p, q)
            for j in range(m, 0, -1):
                x[j] = (x[j+1]-self.phi("A", 0, x[j], y[j], p, q))/2
            y[1] = p+self.phi("C", 1, x[0], y[0], p, q)
            for j in range(1, m): y[j+1] = p+self.phi("A", 1, x[j], y[j], p, q)
            if tol is not None and abs(p-old) < tol and it > 12: break
        return x, y, p
    def maps(self, w, m): return ["C"]+["A"]*m+list(w)
    def step(self, piece, x, y, p, q):
        if piece == "C": a, b = y-0.5+(x-1.5)**2, p
        elif piece == "A": a, b = 2*x, p
        else: a, b = 0.5+self.D*(x-self.xi(piece)), self.lam*y+self.tilt*piece*q
        return a+self.phi(piece, 0, x, y, p, q), b+self.phi(piece, 1, x, y, p, q)
    def jac(self, piece, x, y, p, q):
        a = self.dphi(piece, 0, x, y, p, q); b = self.dphi(piece, 1, x, y, p, q)
        if piece == "C": M = (2*(x-1.5), 1, 0, 0)
        elif piece == "A": M = (2, 0, 0, 0)
        else: M = (self.D, 0, 0, self.lam)
        return (M[0]+a[0], M[1]+a[1], M[2]+b[0], M[3]+b[1])

def trace_det(F, w, m, x, y, p, q):
    P = (mp.mpf(1), mp.mpf(0), mp.mpf(0), mp.mpf(1)); det = mp.mpf(1)
    for j, pc in enumerate(F.maps(w, m)):
        J = F.jac(pc, x[j], y[j], p, q); det *= J[0]*J[3]-J[1]*J[2]
        P = (J[0]*P[0]+J[1]*P[2], J[0]*P[1]+J[1]*P[3], J[2]*P[0]+J[3]*P[2], J[2]*P[1]+J[3]*P[3])
    return P[0]+P[3], det

TOL = mp.mpf(10)**-52
def sol(F, w, k, t, q, m): return F.solve(w, k, mp.mpf(t), mp.mpf(q), m, tol=TOL)
def root_T(F, w, k, q, m, level):
    """Bisection for T(t)=level on [-1/20,1/20]."""
    lo, hi = mp.mpf(-1)/20, mp.mpf(1)/20
    for _ in range(75):
        mid = (lo+hi)/2; x, y, p = sol(F, w, k, mid, q, m)
        if trace_det(F, w, m, x, y, p, q)[0] < level: lo = mid
        else: hi = mid
    return (lo+hi)/2

def window_test(seed, mm, m, eps=1e-3, N=5):
    F = Family(N, eps, seed, mp); rng = random.Random(1000+seed)
    w = [rng.randrange(N) for _ in range(mm)]; k = rng.randrange(F.lam**mm); q = mp.mpf(rng.random())
    n = 1+m+mm; lamm, lamp = F.lam-2*eps, F.lam+2*eps; Dm, Dp = F.D-2*eps, F.D+2*eps
    ok = True
    # the solution is a true periodic orbit of the perturbed map, seen by forward iteration one step at a time
    x, y, p = sol(F, w, k, 0.01, q, m)
    err = max(max(abs(u-v) for u, v in zip(F.step(pc, x[j], y[j], p, q), (x[j+1], y[j+1]))) for j, pc in enumerate(F.maps(w, m)))
    ok &= err < mp.mpf(10)**-45
    h = mp.mpf(10)**-18
    dpt = lambda t: (sol(F, w, k, t+h, q, m)[2]-sol(F, w, k, t-h, q, m)[2])/(2*h)
    d20 = mp.mpf(1)/20
    ok &= dpt(-d20) > 0 and dpt(d20) < 0
    dk = sol(F, w, k+h, 0.01, q, m)[2]-sol(F, w, k-h, 0.01, q, m)[2]; dk /= 2*h
    ok &= 0.5*lamp**-mm <= dk <= 1.5*lamm**-mm
    ta, tb, tc = (root_T(F, w, k, q, m, L) for L in (mp.mpf(-1)/2, mp.mpf(1)/2, mp.mpf(1)))
    pa, pb, pc = (sol(F, w, k, t, q, m)[2] for t in (ta, tb, tc))
    length = pb-pa; ell = 1/(48*mp.mpf(9)**m*mp.mpf(Dp)**(2*mm)*mp.mpf(lamp)**mm); rho = mp.mpf(N*lamm)**-mm
    ok &= ta < tb < tc and length >= ell and pc-pa <= rho and pc >= pb
    # sinks: both eigenvalues inside the unit disc at 5 points of the window
    for s in range(5):
        t = ta+(tb-ta)*s/4; x, y, p = sol(F, w, k, t, q, m); T, dt = trace_det(F, w, m, x, y, p, q)
        r = mp.sqrt(mp.mpc(T*T/4-dt)); ok &= max(abs(T/2+r), abs(T/2-r)) < 1
    # direct iteration at the window end where T=1/2: after the first period (which amplifies the offset once, because
    # the derivative is far from symmetric) the distance to the orbit shrinks by the predicted factor 1/2 per period
    x, y, p = sol(F, w, k, tb, q, m); u, v = x[0]+mp.mpf(10)**-25, y[0]-mp.mpf(10)**-25; dist = []
    for _ in range(25):
        for pc in F.maps(w, m): u, v = F.step(pc, u, v, p, q)
        v -= k; dist.append(max(abs(u-x[0]), abs(v-y[0])))
    ok &= all(abs(dist[j+1]/dist[j]-0.5) < 0.01 for j in range(2, 24))
    return bool(ok), float(mp.log10(length/ell))

res = [window_test(s, mm, m) for s, mm, m in [(1, 1, 3), (2, 1, 3), (3, 2, 3), (4, 2, 4), (5, 2, 4), (6, 3, 4)]]
report(2, all(r[0] for r in res), "window lemma on %d random perturbed families (test, eps=1e-3, outside condition (3.2)), log10(length/lower bound) from %.1f to %.1f"
       % (len(res), min(r[1] for r in res), max(r[1] for r in res)))

# ---------------------------------------------------------------- transversality
def slope_test(seed, mm, m, i, tilt, eps, N=5):
    """Two words that first differ at digit i, second k chosen so that the two parameters nearly agree."""
    F = Family(N, eps, seed, mp, tilt); rng = random.Random(77+seed)
    w = [rng.randrange(N) for _ in range(mm)]; v = w[:i-1]+[(w[i-1]+rng.randrange(1, N)) % N]+[rng.randrange(N) for _ in range(mm-i)]
    q = mp.mpf(rng.random()); k = mp.mpf(rng.randrange(F.lam**mm)); k2 = k; h = mp.mpf(10)**-18
    t1, t2 = mp.mpf(rng.uniform(-.04, .04)), mp.mpf(rng.uniform(-.04, .04))
    p1 = sol(F, w, k, t1, q, m)[2]
    for _ in range(12): k2 += (p1-sol(F, v, k2, t2, q, m)[2])*mp.mpf(F.lam)**mm     # real k2 with the same p
    d = lambda u, kk, t: (sol(F, u, kk, t, q+h, m)[2]-sol(F, u, kk, t, q-h, m)[2])/(2*h)
    val = -(d(w, k, t1)-d(v, k2, t2))*(1 if w[i-1] > v[i-1] else -1)*mp.mpf(F.lam)**i
    return float(val)

cases = [(s, 3, 4, i) for s in range(4) for i in (1, 2, 3)]
vals = [slope_test(s, a, b, i, 1, 1e-3) for s, a, b, i in cases]
ctrl = [slope_test(s, a, b, i, 0, 1e-3) for s, a, b, i in cases[:6]]
report(3, all(0.5 <= v <= 10 for v in vals) and not all(0.5 <= v <= 10 for v in ctrl),
       "(test, eps=1e-3, outside condition (3.2)) normalised slope differences in [%.2f, %.2f], inside [1/2, 2N] with N=5. Control without the term i*q: max %.1e"
       % (min(vals), max(vals), max(abs(v) for v in ctrl)))

# ---------------------------------------------------------------- covering lemma
def words(N, mm):
    g = np.indices((N,)*mm).reshape(mm, -1)
    return [g[l] for l in range(mm)]

def coverage(N, mm, m, tilt, eps, seed, nq=6, box=(0.31, 0.36)):
    """Mean over sampled q of |E cap I|/|I| with I=box, E = union of [P-rho,P+rho], P = max over t of p."""
    F = Family(N, eps, seed, np, tilt); lam = F.lam; W = words(N, mm); rho = (N*(lam-2*eps))**(-float(mm))
    rng = np.random.default_rng(seed); out = []
    for q in rng.random(nq):
        lo, hi = box; cs = []
        for idx in range(len(W[0])):
            w = [int(u[idx]) for u in W]
            base = sum(tilt*w[h]*q*lam**(mm-1-h) for h in range(mm))
            k = np.arange(np.floor(lo*lam**mm+base)-2-2*eps*lam**mm, np.ceil(hi*lam**mm+base)+3+2*eps*lam**mm)
            P = [F.solve(w, k, t, q, m, sweeps=14)[2] for t in (-0.02, 0.0, 0.02)]
            A = (P[0]+P[2]-2*P[1])/2; B = (P[2]-P[0])/2
            cs.append(P[1]-B*B/(4*A))                  # vertex of the parabola through three values of t
        c = np.sort(np.concatenate(cs)); a, b = np.clip(c-rho, lo, hi), np.clip(c+rho, lo, hi)
        prev = np.concatenate([[lo], np.maximum.accumulate(b)[:-1]])
        out.append(np.sum(np.clip(b-np.maximum(a, prev), 0, None))/(hi-lo))
    return float(np.mean(out))

cov = [coverage(5, 2, 3, 1, 0.0, 1), coverage(5, 2, 3, 1, 1e-3, 2), coverage(8, 2, 3, 1, 1e-3, 3), coverage(5, 3, 4, 1, 1e-3, 4, nq=2, box=(0.31, 0.32))]
cc = [coverage(5, 2, 9, 0, 0.0, 1), coverage(5, 3, 9, 0, 0.0, 1, nq=2, box=(0.31, 0.32))]
report(4, min(cov) > 0.4 and max(cc) < 0.1, "(test, eps=0 and 1e-3, outside condition (3.2) for eps=1e-3) covered share of a test interval: %s. Control without the term i*q: %s"
       % (", ".join("%.2f" % c for c in cov), ", ".join("%.3f" % c for c in cc)))

# ---------------------------------------------------------------- exponent
e5 = exponent_above(10, Fr(1, 100), 7000, Fr(57, 100)) and constants_ok(2**10, 2**12, 2**13, Fr(1, 2**7000))
e5 &= 5*Fr(1, 2**7000) <= Fr(1, 2**6000)                # gives (5 eps)^(1/100) <= 2^-60 = (4D)^-4
e5 &= omega_ok(2**10, 2**12, Fr(1, 2**7000)) and not omega_ok(5, 20, Fr(1, 10))   # second one is a control
e5 &= cond_32_possible(2**13, Fr(1, 2**7000)) and not cond_32_possible(40, Fr(1, 1000)) and not cond_32_possible(64, Fr(1, 1000))
e5 &= all((Fr(2*j+2, 3*j+8) > Fr(1, 2)) == (j >= 5) and Fr(2*j+2, 3*j+8) < Fr(2, 3) for j in range(3, 2000))
e5 &= Fr(2, 3)-Fr(2*1999+2, 3*1999+8) < Fr(1, 1000)
e5 &= not exponent_above(4, Fr(1, 100), 7000, Fr(1, 2))  # control: N=16 is too small
report(5, e5, "N=2^10, r=1/100, eps=2^-7000 meets the explicit conditions, including (3.2) and the one on omega, and gives s_*>0.57. Limit value of s_* for N=2^j is (2j+2)/(3j+8) -> 2/3")

sys.exit(0 if all(OK.get(i) for i in range(1, 6)) else 1)
