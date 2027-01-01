"""Checks for the note "the orbit that carries the min-max level c_N is irrationally elliptic".
The theorem itself is proved in proof.md. This program tests the exact index arithmetic the proof uses,
the concatenation identity, the rank statement on ellipsoids and the second variation lemma.
Claims 1 to 4 use exact arithmetic (integers, fractions, numbers p+q*sqrt(2)). Claim 5 is a floating point test.
Run: python3 -I verify.py
"""
import itertools, math, random, sys
from fractions import Fraction as Fr
from math import isqrt, lcm

random.seed(1607)
OK = {}

# ---------- exact numbers p + q*sqrt(2) ----------
def fl(x):
    """exact floor of p+q*sqrt(2), x=(p,q) fractions"""
    p, q = x
    c = lcm(p.denominator, q.denominator)
    a, b = int(p * c), int(q * c)
    s = isqrt(2 * b * b)
    if b < 0:
        s = -s - 1          # floor of -sqrt(2b^2), irrational because b != 0
    return (a + s) // c
def ce(x): return -fl((-x[0], -x[1]))
def mul(k, x): return (k * x[0], k * x[1])
def isint(x): return x[1] == 0 and x[0].denominator == 1
def phi(x): return 0 if isint(x) else 1

# ---------- iteration formula of Long, as printed in Liu-Ou (2.3) ----------
class Form:
    """blocks: pm=N1(1,1), p0=I2, pp=N1(1,-1), qm=N1(-1,1), q0=-I2, qp=N1(-1,-1), k=hyperbolic planes,
    R = angles of rotations, NN = angles of nontrivial N2, NT = angles of trivial N2 (all divided by 2 pi)"""
    def __init__(s, i1, pm, p0, pp, qm, q0, qp, k, R, NN, NT):
        s.i1, s.pm, s.p0, s.pp, s.qm, s.q0, s.qp, s.k = i1, pm, p0, pp, qm, q0, qp, k
        s.R, s.NN, s.NT = R, NN, NT
        s.n = pm + p0 + pp + qm + q0 + qp + k + len(R) + 2 * len(NN) + 2 * len(NT)
    def i(s, m):
        e = 1 if m % 2 == 0 else 0
        return (m * (s.i1 + s.pm + s.p0 - len(s.R)) + 2 * sum(ce(mul(m, t)) for t in s.R) - len(s.R) - s.pm - s.p0
                - e * (s.q0 + s.qp) + 2 * sum(phi(mul(m, t)) - 1 for t in s.NN))
    def nu(s, m):
        e = 1 if m % 2 == 0 else 0
        return (s.pm + 2 * s.p0 + s.pp + e * (s.qm + 2 * s.q0 + s.qp)
                + 2 * sum(1 - phi(mul(m, t)) for t in s.R + s.NN + s.NT))
    def top(s, m): return s.i(m) + s.nu(m) - 1
    def P(s):
        return lcm(2, *[t[0].denominator for t in s.R + s.NN + s.NT if t[1] == 0])
    def den(s):
        """a common even multiple of all denominators: 2M=den*q with q*sqrt2 nearly an integer"""
        return lcm(2, *[x.denominator for t in s.R + s.NN + s.NT for x in t])

def rnd_angle(irr):
    while True:
        c = random.randint(2, 9)
        t = (Fr(random.randint(-6, 20), c), Fr(random.choice([-3, -2, -1, 1, 2, 3]), c) if irr else Fr(0))
        if fl(t) == 0 and not isint(t) and t != (Fr(1, 2), Fr(0)):
            return t
def rnd_form(i1min=True):
    a = [random.randint(0, 2) for _ in range(7)]
    a[0] += 1
    R = [rnd_angle(random.random() < .6) for _ in range(random.randint(0, 3))]
    NN = [rnd_angle(random.random() < .5) for _ in range(random.randint(0, 2))]
    NT = [rnd_angle(random.random() < .5) for _ in range(random.randint(0, 2))]
    f = Form(0, *a, R, NN, NT)
    f.i1 = f.n + random.randint(0, 3)
    return f
PELL = [(1, 1)]
while len(PELL) < 60:
    p, q = PELL[-1]
    PELL.append((p + 2 * q, p + q))          # p/q -> sqrt2, error below 1/q, alternating sign

def center(f, M2):
    """the even integer d and the signs of the small parts for the iterate M2=2M"""
    I, pos = [], 0
    for t in f.R:
        x = mul(M2, t)
        k = fl((x[0] + Fr(1, 2), x[1])); I.append(k)
        if not isint(x) and fl((x[0] - k, x[1])) == 0: pos += 1
    return M2 * (f.i1 + f.pm + f.p0 - len(f.R)) + 2 * sum(I), pos

# ---------- CLAIM 1: normal form at the level c_N, and the count ----------
def leading(pm, p0, pp, qm, q0, qp, k, rirr, rrat, ns, nt_rat, nt_irr, D):
    """is 2N-2+n in the index interval of x^{2m}, relative to 2N"""
    r, n = rirr + rrat, pm + p0 + pp + qm + q0 + qp + k + rirr + rrat + 2 * ns + 2 * (nt_rat + nt_irr)
    top = 2 * D - r + p0 + pp + qm + q0 + 2 * (rrat + nt_rat) - 1
    return n - 2 <= top, n
def claim1():
    bad = seen = hits = 0
    for t in itertools.product(range(1, 4), *[range(3)] * 11):
        if sum(t[:9]) + 2 * sum(t[9:]) > 6: continue
        for D in range(t[7] + 1):
            inside, n = leading(*t, D); seen += 1
            if not inside: continue
            hits += 1
            pm, p0, pp, qm, q0, qp, k, rirr, rrat, ns, ntr, nti = t
            if not (pm == 1 and qp == k == ns == nti == 0 and D == rirr): bad += 1; continue
            delta = p0 + pp + qm + q0 + rrat + 2 * ntr
            # delta=0 must be the same as: one N1(1,1) and n-1 irrational rotations
            if (delta == 0) != (rirr == n - 1): bad += 1
    print(f"  normal form types tested {seen}, types with 2N-2+n in the interval {hits}, violations {bad}")
    # the number c that equation (5.1) gives, computed from the iterated index itself
    lead = mini = 0
    def c_from(f, diff, deg): return Fr(diff, 2) - deg - 1 + f.n
    for _ in range(800):
        a = [1] + [random.choice([0, 0, 1, 2]) for _ in range(4)] + [0, 0]
        f = Form(0, *a, [rnd_angle(random.random() < .8) for _ in range(random.randint(0, 4))], [],
                 [rnd_angle(False) for _ in range(random.choice([0, 0, 1]))])
        f.i1 = f.n + random.randint(0, 3); M2 = f.den() * random.choice(PELL[25:])[1]; l = f.P() * random.randint(1, 3)
        c = c_from(f, f.top(M2 + l) - f.top(M2 - l), f.top(l))
        deg0 = f.p0 == f.pp == f.qm == f.q0 == len(f.NT) == 0 and all(t[1] != 0 for t in f.R)
        bad += not (c <= f.n and (c == f.n) == deg0); lead += 1
        g = rnd_form(); g.i1 = g.n; M2 = g.den() * random.choice(PELL[25:])[1]
        bad += not c_from(g, g.i(M2 + 1) - g.i(M2 - 1), g.n) >= g.n; mini += 1
    print(f"  solving (5.1) for c with computed indices: {lead} leading forms (c<=n, equality only without degenerate blocks), {mini} minimal forms (c>=n), total violations {bad}")
    return bad == 0 and hits > 50

# ---------- CLAIM 2: index identities ----------
def identities(f, counts, wrong=0):
    g = f.den(); ok = True
    for m in range(1, 25):
        ok &= f.i(m + 1) >= f.i(m) + f.nu(m) + 1
    P = f.P()
    for (p, q) in random.sample(PELL[25:], 4):
        M2 = g * q
        d, pos = center(f, M2)
        irr = sum(t[1] != 0 for t in f.R)
        rk = lambda L: sum(t[1] == 0 for t in L)
        ok &= d % 2 == 0 and f.i(M2 + 1) == d + f.i1 and f.top(M2) <= d + f.n - 2
        ok &= f.top(M2) == d + 2 * pos - len(f.R) + f.p0 + f.pp + f.qm + f.q0 + 2 * (rk(f.R) + rk(f.NT)) - 1
        ok &= f.top(M2 - 1) < d + f.n - 2
        ok &= f.i(M2 + 1) - f.i(M2 - 1) == 2 * (f.i1 + f.pm + f.p0) + wrong
        for l in range(1, 13):
            ok &= f.nu(M2 + l) == f.nu(l) == f.nu(M2 - l) == f.nu(math.gcd(l, P))
        if f.pm == 1 and f.qp == f.k == len(f.NN) == 0 and rk(f.NT) == len(f.NT):
            delta = f.p0 + f.pp + f.qm + f.q0 + rk(f.R) + 2 * rk(f.NT)
            for j in range(1, 4):
                l = P * j
                ok &= f.top(M2 + l) - f.top(M2 - l) == 2 * (f.top(l) + 1 - delta)
                counts[0] += 1; counts[1] += delta > 0
    return ok
def claim2():
    c = [0, 0]; bad = 0
    for _ in range(300):         # shape of the theorem: only irrational rotations
        f = Form(0, 1, 0, 0, 0, 0, 0, 0, [rnd_angle(True) for _ in range(random.randint(1, 5))], [], [])
        f.i1 = f.n + random.randint(0, 3)
        bad += not identities(f, c)
    for _ in range(1500):
        bad += not identities(rnd_form(), c)
    for _ in range(1500):        # leading shape (3.15)
        a = [1] + [random.randint(0, 2) for _ in range(4)] + [0, 0]
        f = Form(0, *a, [rnd_angle(random.random() < .7) for _ in range(random.randint(0, 4))], [],
                 [rnd_angle(False) for _ in range(random.randint(0, 2))])
        f.i1 = f.n + random.randint(0, 3)
        bad += not identities(f, c)
    print(f"  3300 random normal forms, mirror identity tested {c[0]} times ({c[1]} with degenerate part), failures {bad}")
    return bad == 0 and c[1] > 1000 and c[0] - c[1] > 1000

# ---------- CLAIM 3: concatenation makes sublevels null-homotopic in later ones ----------
def claim3():
    import sympy as sp
    t, s, Gu, Au, Gv, Av, al, be, lam = sp.symbols('t s Gu Au Gv Av alpha beta lambda', positive=True)
    G = al**2 * Gu / lam + be**2 * Gv / (1 - lam)
    A = al**2 * Au + be**2 * Av
    d = (G - (t + s) * A).subs(lam, t / (t + s)) - (al**2 * (t + s) / t * (Gu - t * Au) + be**2 * (t + s) / s * (Gv - s * Av))
    ident = sp.simplify(d) == 0
    wrong = sp.simplify((G - (t + s) * A).subs(lam, s / (t + s))
                        - (al**2 * (t + s) / t * (Gu - t * Au) + be**2 * (t + s) / s * (Gv - s * Av))) == 0
    # the formulas for G and A of a concatenation, exactly, on polygons in R^4 (G with h = Euclidean norm)
    def area_energy(steps):          # steps: list of (duration, velocity)
        dim = len(steps[0][1]); x = [Fr(0)] * dim; A = G = Fr(0)
        for dt, u in steps:
            # A = 1/2 int (-J u).x dt, J(q,p)=(-p,q), so -J(u1,u2)=(u2,-u1)
            h = dim // 2; v = list(u[h:]) + [-a for a in u[:h]]
            A += Fr(1, 2) * dt * sum(a * b for a, b in zip(v, x)); G += Fr(1, 4) * dt * sum(a * a for a in u)
            x = [a + dt * b for a, b in zip(x, u)]
        assert all(a == 0 for a in x)
        return A, G
    def loop():
        k = random.randint(3, 5); pts = [[Fr(random.randint(-5, 5)) for _ in range(4)] for _ in range(k)]
        return [(Fr(1, k), [k * (b - a) for a, b in zip(pts[i - 1], pts[i])]) for i in range(k)]
    bad = 0
    for _ in range(200):
        u, v = loop(), loop(); la, a, b = Fr(random.randint(1, 9), 10), Fr(random.randint(-4, 4)), Fr(random.randint(-4, 4))
        w = [(la * d, [a / la * c for c in e]) for d, e in u] + [((1 - la) * d, [b / (1 - la) * c for c in e]) for d, e in v]
        (Aw, Gw), (Au_, Gu_), (Av_, Gv_) = area_energy(w), area_energy(u), area_energy(v)
        bad += not (Aw == a * a * Au_ + b * b * Av_ and Gw == a * a * Gu_ / la + b * b * Gv_ / (1 - la))
    print(f"  identity {ident}, same identity with the wrong split point {wrong} (must be False), polygon failures {bad} of 200")
    return ident and not wrong and bad == 0

# ---------- CLAIM 4: ellipsoids, exact ranks, degrees and recurrence counts ----------
def ell(ps, kmax, shift=0):
    """ellipsoid with actions sqrt(p), p distinct primes. Maslov index from the normal form N1(1,1)+rotations"""
    n = len(ps); rows = []
    F = lambda k, j, i: isqrt(k * k * ps[j] // ps[i])           # floor(k a_j/a_i), exact
    for j in range(n):
        ks = isqrt(kmax * kmax // ps[j])
        fi = [F(1, j, i) for i in range(n)]
        i1 = n + 2 * sum(fi[i] for i in range(n) if i != j)
        for k in range(1, ks + 1):
            ind = k * (i1 + 1 - (n - 1)) - (n - 1) - 1
            for i in range(n):
                if i != j: ind += 2 * (F(k, j, i) - k * fi[i] + 1)   # E(k theta/2pi), theta/2pi = a_j/a_i - floor
            rows.append((k * k * ps[j], j, k, ind + shift))
    rows.sort()
    return n, rows
def check_ell(ps, kmax, tol, shift=0):
    n, rows = ell(ps, kmax, shift)
    ok = all(r[3] == 2 * rk - 2 + n for rk, r in enumerate(rows, 1)) and len({r[0] for r in rows}) == len(rows)
    pos = {(j, k): rk for rk, (_, j, k, _) in enumerate(rows, 1)}
    a = [math.sqrt(p) for p in ps]; events = 0; lead = set()
    for K in range(2, int(kmax / a[0]) - 60, 2):
        T = K * a[0]; M = [2 * round(T / (2 * b)) for b in a]
        if max(abs(M[j] * a[j] - T) for j in range(n)) > tol or min(M) < 40: continue
        events += 1
        ranks = sorted(pos[j, M[j]] for j in range(n)); R = ranks[-1]
        ok &= ranks == list(range(R - n + 1, R + 1))              # cluster of exactly c=n
        for j in range(n):
            d = lambda k: rows[pos[j, k] - 1][3]
            for l in range(1, 4):
                if l * a[j] > 6: break
                ok &= d(M[j] + l) - d(M[j] - l) == 2 * (d(l) + n + 1 - n)
        lead.add(rows[R - 1][1])
    return ok, len(rows), events, lead
def claim4():
    res = True
    for ps, kmax, tol in (((2, 3, 7), 20000, .06), ((3, 5, 11), 20000, .06), ((2, 5, 7, 13), 30000, .12), ((2, 3, 5, 7, 11), 40000, .25)):
        ok, N, ev, lead = check_ell(ps, kmax, tol)
        print(f"  actions sqrt{ps}: {N} iterates, rank/degree and mirror counts ok {ok}, events {ev}, last orbit of the cluster {sorted(lead)}")
        res &= ok and ev > 0
    return res

# ---------- CLAIM 5: second variation lemma, floating point test on a toric body that is not an ellipsoid ----------
def claim5():
    import numpy as np
    a, kap, b = 1.0, 1.3, 2.2                       # h^4 = a r1^4 + kap r1^2 r2^2 + b r2^4, v=(x1,x2,y1,y2)
    def hh(v):                                      # h, grad h, Hess(h^2/2)
        r = np.array([v[0]**2 + v[2]**2, v[1]**2 + v[3]**2])
        g = a * r[0]**2 + kap * r[0] * r[1] + b * r[1]**2
        gr = np.array([2 * a * r[0] + kap * r[1], kap * r[0] + 2 * b * r[1]])
        Gr = np.array([[2 * a, kap], [kap, 2 * b]])
        D = np.array([[2 * v[0], 0, 2 * v[2], 0], [0, 2 * v[1], 0, 2 * v[3]]])
        dg = gr @ D
        ddg = D.T @ Gr @ D + np.diag([2 * gr[0], 2 * gr[1], 2 * gr[0], 2 * gr[1]])
        H = .5 * (.5 * g**-.5 * ddg - .25 * g**-1.5 * np.outer(dg, dg))    # Hess of sqrt(g)/2
        return g**.25, .25 * g**-.75 * dg, H
    J = np.block([[np.zeros((2, 2)), -np.eye(2)], [np.eye(2), np.zeros((2, 2))]])
    ok = True; lines = []
    def test(m1, m2, rho, expect=None):
        nonlocal ok
        K, Nf = 256, 24
        s = np.arange(K) / K
        ang1, ang2 = 2 * np.pi * m1 * s, 2 * np.pi * m2 * s
        best = None
        for sg in (1, -1):                          # the sign that makes the action positive
            v = np.stack([rho[0] * np.cos(ang1), rho[1] * np.cos(ang2), sg * rho[0] * np.sin(ang1), sg * rho[1] * np.sin(ang2)], 1)
            k = np.fft.fftfreq(K, 1 / K); vh = np.fft.fft(v @ J.T, axis=0)   # u = J v
            with np.errstate(divide='ignore', invalid='ignore'):
                x = np.fft.ifft(np.where(k[:, None] != 0, vh / (2j * np.pi * k[:, None]), 0), axis=0).real
            A = .5 * np.mean(np.sum(v * x, 1))
            if A > 0: best = (v, x, A)
        v, x, A = best
        data = [hh(w) for w in v]
        h = np.array([d[0] for d in data]); dh = np.array([d[1] for d in data]); H = np.array([d[2] for d in data])
        t = .25 * np.mean(h**2) / A
        crit = .5 * h[:, None] * dh - t * x
        ok &= np.abs(crit - crit.mean(0)).max() < 1e-10 and np.ptp(h) < 1e-12 and np.linalg.eigvalsh(H).min() > 0
        ok &= bool(np.abs(.25 * h**2 - .5 * .5 * h * np.sum(dh * v, 1)).max() < 1e-12)
        B, PB = [], []                              # basis for w=-J eta, and Pi(eta)=J Pi w
        for kk in range(1, Nf + 1):
            c, si = np.cos(2 * np.pi * kk * s), np.sin(2 * np.pi * kk * s)
            for e in np.eye(4):
                B += [np.outer(c, e), np.outer(si, e)]; PB += [np.outer(si, J @ e) / (2 * np.pi * kk), -np.outer(c, J @ e) / (2 * np.pi * kk)]
        B, PB = np.array(B) * 2**.5, np.array(PB) * 2**.5
        Q0 = .5 * np.einsum('asi,sij,bsj->ab', B, H, B, optimize=True) / K - t * np.einsum('asi,bsi->ab', B, PB, optimize=True) / K
        L = np.einsum('asi,si->as', B, dh)
        out = []
        for beta in (None, 2.5, 3.0, 5.0):          # None: the quadratic functional, otherwise H_alpha^* with exponent beta
            Q = Q0 if beta is None else Q0 + (beta - 2) / 2 * (L @ L.T) / K
            e = np.linalg.eigvalsh((Q + Q.T) / 2)
            out.append((int((e < -1e-7).sum()), int((abs(e) <= 1e-7).sum())))
        good = all(o == (out[0][0], out[0][1] - 1) for o in out[1:])
        if expect is not None: good &= out[1] == expect
        ok &= good
        lines.append(f"{(m1, m2)}:{out[1]}")
        return out[1]
    prev = None
    for m in range(1, 7):                           # axis orbit: known normal form, transversal action ratio 2a/kap
        q = m * 2 * a / kap
        cur = test(m, 0, (1.0, 0.0), (2 * (m - 1) + 2 * math.floor(q), 1))
        if prev: ok &= cur[0] >= prev[0] + prev[1] + 1
        prev = cur
    for (p, q) in ((1, 1), (2, 2), (3, 3), (2, 3), (4, 6), (3, 2)):  # torus orbits, degenerate (they come in families)
        # critical ratio: p(2a r1+kap r2)=q(kap r1+2b r2), r_i squared radii
        num, den = 2 * b * q - kap * p, 2 * a * p - kap * q
        if num * den <= 0: continue
        test(p, q, (math.sqrt(num / den), 1.0))
    print("  (index, nullity) of f_alpha'' by winding numbers: " + ", ".join(lines))
    return bool(ok)

# ---------- negative controls ----------
def controls():
    f = Form(0, 1, 0, 1, 0, 0, 0, 0, [(Fr(0), Fr(1, 3))], [], []); f.i1 = f.n
    a = not identities(f, [0, 0], wrong=2)                       # wrong bottom identity must fail
    b = not check_ell((2, 3, 7), 3000, .1, shift=1)[0]           # shifted degrees must fail
    # a degenerate leading form (one N1(1,-1) block) must give c<n in (5.1), against c>=n
    h = Form(0, 1, 0, 1, 0, 0, 0, 0, [(Fr(0), Fr(1, 3))], [], []); h.i1 = h.n; M2 = h.den() * PELL[30][1]
    c = Fr(h.top(M2 + 2) - h.top(M2 - 2), 2) - h.top(2) - 1 + h.n < h.n
    d = not leading(2, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)[0]    # two N1(1,1) blocks cannot sit at c_N
    print("  controls rejected:", a, b, c, d)
    return a and b and c and d

text = {1: "exact index arithmetic only: enumeration n<=6 that the index position forces form (3.15), and the values of c that equation (5.1) gives. Equation (5.1) itself and Theorem A rest on the written proof",
        2: "exact index identities of Lemmas 4 and 5 on random normal forms (proved in proof.md)",
        3: "concatenation identity behind the null-homotopy of Lemma 2 (sphere statement, Proposition 9, proved in proof.md)",
        4: "ellipsoids n=3,4,5: rank = degree order, exactly n orbits per recurrence event (general case proved in proof.md)",
        5: "second variation Lemma 1, floating point test on a non-ellipsoidal toric body in R^4 (proved in proof.md)"}
allok = True
for k, fn in enumerate((claim1, claim2, claim3, claim4, claim5), 1):
    r = bool(fn()); allok &= r
    print(f"CLAIM {k}: {'PASS' if r else 'FAIL'} ({text[k]})", flush=True)
r = controls(); allok &= r
print("NEGATIVE CONTROLS:", "PASS" if r else "FAIL")
sys.exit(0 if allok else 1)
