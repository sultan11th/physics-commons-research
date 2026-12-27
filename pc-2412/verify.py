"""Checks for: strong H^s instability of zero for cubic NLS with convolution potentials.
Run: python3 -I verify.py   (needs numpy, scipy, sympy, mpmath). Exit code 0 only if every claim passes.
The theorems are proved in proof.md. This program checks the exact identities of the proof, the parameter
choices on concrete tori and potentials, and the mechanism in a direct simulation of the equation."""
import sys, math, random, itertools
from fractions import Fraction as F
import numpy as np
import sympy as sp
import mpmath as mp
from scipy.integrate import solve_ivp

random.seed(2412)
results = {}

def report(n, ok, text):
    results[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)

# ---------------------------------------------------------------- chain of Section 1
def chain(J, al, be, kap):
    z = [(F(al), F(be))]; y = []
    for _ in range(J - 1):
        a, b = z[-1]
        w = (-kap / a, kap / b)
        y.append(w); z.append((a + w[0], b + w[1]))
    return z, y

def points(J, z, y):
    return {'0': (F(0), F(0)), **{('z', j + 1): z[j] for j in range(J)}, **{('y', j + 2): y[j] for j in range(J - 1)}}

def allowed_corners(J):
    s = set()
    for j in range(2, J + 1):
        q = ['0', ('z', j - 1), ('z', j), ('y', j)]
        for i in range(4):
            s.add((q[i], frozenset((q[i - 1], q[(i + 1) % 4]))))
    return s

def right_angles(P):
    out = set()
    for v in P:
        for u, w in itertools.combinations([k for k in P if k != v], 2):
            if (P[u][0] - P[v][0]) * (P[w][0] - P[v][0]) + (P[u][1] - P[v][1]) * (P[w][1] - P[v][1]) == 0:
                out.add((v, frozenset((u, w))))
    return out

def claim1():
    ok = True
    # (i) exact right-angle structure for concrete rational chains
    for J, al, be in ((4, F(101, 100), F(2)), (5, F(1001, 1000), F(39, 20)), (7, F(100001, 100000), F(2)), (9, F(10**7 + 1, 10**7), F(41, 20))):
        z, y = chain(J, al, be, F(2)); P = points(J, z, y)
        good = len(set(P.values())) == 2 * J and right_angles(P) == allowed_corners(J)
        good &= all(z[j][1] * y[j][1] == 2 and z[j][0] * y[j][0] == -2 for j in range(J - 1))
        n2 = lambda v: v[0] ** 2 + v[1] ** 2
        good &= all(n2(v) <= 11 for v in y + z[:2]) and all(n2(z[j]) >= 3 * (j + 1) for j in range(J))
        # integer version and the detuning on a torus: <Lc,Ld>_w = h^2 (w^2 q^2 - p^2) kappa0, as a polynomial in w^2
        D = 1
        for v in P.values():
            for c in v: D = D * c.denominator // math.gcd(D, c.denominator)
        p, q, h = 355, 113, 7
        for j in range(J - 1):
            c = [int(D * t) for t in z[j]]; d = [int(D * t) for t in y[j]]
            const, w2 = h * h * p * p * c[0] * d[0], h * h * q * q * c[1] * d[1]
            good &= const == -h * h * p * p * 2 * D * D and w2 == h * h * q * q * 2 * D * D
        ok &= good
        print(f"   chain J={J}: exact, right angles found {len(right_angles(P))}, rectangle corners {4*(J-1)}, common denominator with {len(str(D))} digits, ok={good}")
    # (ii) the claim inside Lemma 1: P(alpha) is constant exactly for rectangle corners
    J = 7
    vals = []
    for al in (F(3, 7), F(5, 3), F(11, 4)):
        z, y = chain(J, al, F(1), F(2)); vals.append({k: v[0] for k, v in points(J, z, y).items()})
    const = set()
    for v in vals[0]:
        for u, w in itertools.combinations([k for k in vals[0] if k != v], 2):
            if len({(t[u] - t[v]) * (t[w] - t[v]) for t in vals}) == 1: const.add((v, frozenset((u, w))))
    ok &= const == allowed_corners(J)
    # negative control: the unperturbed chain with alpha=1 and J=5 repeats first coordinates, a wrong product must be seen
    z, y = chain(4, F(101, 100), F(2), F(2)); bad = [(a + F(1, 50), b) for a, b in y]
    ctrl = right_angles(points(4, z, bad)) != allowed_corners(4)
    print(f"   negative control (one coordinate of the y_j shifted) rejected: {ctrl}")
    report(1, ok and ctrl, "chains of right triangles with one common product, no other right angles (exact)")

# ---------------------------------------------------------------- cascade of Section 2
def cascade_rhs(t, v, J):
    Z = np.zeros(J + 2); Y = np.zeros(J + 2); Z[1:J + 1] = v[:J]; Y[2:J + 1] = v[J:]
    dZ = np.zeros(J); dZ[1:] += Z[1:J] * Y[2:J + 1]; dZ[:-1] -= Z[2:J + 1] * Y[2:J + 1]
    return np.concatenate([dZ, -Z[1:J] * Z[2:J + 1]])

def cascade(J, T, sign=1.0):
    Z = np.zeros(J); Z[0] = 2 ** -.5; Z[1] = sign * 2 ** -.5; Y = np.ones(J - 1); Y[0] = 2 ** -.5
    s = solve_ivp(cascade_rhs, (0, T), np.concatenate([Z, Y]), args=(J,), rtol=1e-9, atol=1e-11, t_eval=[T / 2, T])
    return s.y[:J, -1], s.y[J:, -1]

def claim2():
    ok = True
    # exact polynomial identity (2.2), modulo Y_j^2 = 1 - sum_{i>=j} Z_i^2 and sum Z^2 = 1
    for J in (4, 5, 6):
        Z = sp.symbols(f'z1:{J+1}'); Y = (None, None) + sp.symbols(f'y2:{J+1}')
        z = lambda j: Z[j - 1] if 1 <= j <= J else 0
        yy = lambda j: Y[j] if 2 <= j <= J else 0
        dz = {j: z(j - 1) * yy(j) - z(j + 1) * yy(j + 1) for j in range(1, J + 1)}
        dF = sum(-z(j - 1) * z(j) * z(j - 1) * z(j) + yy(j) * (dz[j - 1] * z(j) + z(j - 1) * dz[j]) for j in range(2, J + 1))
        rhs = sum(z(j) ** 4 for j in range(1, J + 1)) - sum(z(j - 1) ** 2 * z(j) ** 2 for j in range(2, J + 1)) - z(J) ** 2
        diff = sp.Poly(sp.expand(dF - rhs), *Y[2:])
        res = 0
        for mon, co in diff.terms():
            t = co
            for e, j in zip(mon, range(2, J + 1)):
                if e % 2: t = sp.nan
                else: t = t * (sum(z(i) ** 2 for i in range(1, j))) ** (e // 2)
            res += t
        res = sp.expand(res)
        # remaining relation: sum Z^2 = 1, eliminate z1^2
        res = sp.rem(sp.Poly(res, Z[0]), sp.Poly(sum(t ** 2 for t in Z) - 1, Z[0])).as_expr()
        ok &= sp.expand(res) == 0
    print(f"   identity F' = sum Z^4 - sum Z^2 Z^2 - Z_J^2 for J=4,5,6: {ok}")
    for J in (4, 6, 10, 20, 50, 100, 200, 400):
        t = (J - 2) / (4 * math.e); Z, Y = cascade(J, t); j = np.arange(1, J + 1)
        X = float((j * Z ** 2).sum()); inv = abs((Z ** 2).sum() - 1) + float(np.abs(Y ** 2 + np.cumsum((Z ** 2)[::-1])[::-1][1:] - 1).max())
        g = X >= J / 40 and inv < 1e-6 and abs(Z[-1]) <= 2.0 ** (3 - J) + 1e-9
        ok &= g
        print(f"   J={J:4d}: X(t*)={X:8.3f} >= J/40={J/40:6.2f}, invariants off by {inv:.1e}, ok={g}")
    # negative control: if all Y_j with j>=3 start at 1/10 (unequal constants), the transport bound must fail
    J = 200; Z0 = np.zeros(J); Z0[0] = Z0[1] = 2 ** -.5; Y0 = np.full(J - 1, .1); Y0[0] = 2 ** -.5; tt = (J - 2) / (4 * math.e)
    so = solve_ivp(cascade_rhs, (0, tt), np.concatenate([Z0, Y0]), args=(J,), rtol=1e-8, atol=1e-10)
    Xc = float((np.arange(1, J + 1) * so.y[:J, -1] ** 2).sum()); ctrl = Xc < J / 40
    print(f"   negative control (weak pumps Y_j=0.1): X(t*)={Xc:.3f} < J/40={J/40}: {ctrl}")
    # constants of Proposition 5
    s = sp.symbols('s', positive=True); mu, om, D, J = sp.symbols('mu omega D J', positive=True)
    d2 = mu ** 2 / 4 / ((3 * om * D) ** (2 * s) * 11 ** s * J)
    lhs = d2 / 2 * (D / 2) ** (2 * s) * (3 * J / 40) ** s
    rhs = mu ** 2 / 8 * (6 * om) ** (-2 * s) * sp.Rational(3, 440) ** s * J ** (s - 1)
    ok &= all(abs(float((lhs / rhs).subs({s: a, mu: .3, om: 1.7, D: 60, J: 1000})) - 1) < 1e-10 for a in (1.1, 2, 3.7))
    report(2, ok and ctrl, "cascade lemma: exact identity, transport bound and constants")

# ---------------------------------------------------------------- algebra of Section 3
def claim3():
    ok = True; rng = np.random.default_rng(1)
    # (i) sorting the cubic term around the background and the phase equation, on random finite data
    lab = [(a, b) for a in range(-2, 3) for b in range(-2, 3)]
    worst = 0
    for _ in range(3):
        g = {l: complex(*rng.normal(size=2)) for l in lab if l != (0, 0)}; rho = 1.3
        v = dict(g); v[(0, 0)] = rho
        def cub(d, l):
            t = 0
            for a in d:
                for b in d:
                    c = (l[0] - a[0] + b[0], l[1] - a[1] + b[1])
                    if c in d: t += d[a] * np.conj(d[b]) * d[c]
            return t
        for l in ((1, 0), (2, -1), (0, 0)):
            G = lambda k: g.get(k, 0)
            q = sum(g[a] * G((l[0] - a[0], l[1] - a[1])) for a in g) + 2 * sum(g[a] * np.conj(G((a[0] - l[0], a[1] - l[1]))) for a in g)
            if l != (0, 0): rhs = 2 * rho ** 2 * g[l] + rho ** 2 * np.conj(G((-l[0], -l[1]))) + rho * q + cub(g, l)
            else: rhs = rho ** 3 + rho * q + cub(g, l)
            worst = max(worst, abs(cub(v, l) - rhs))
    ok &= worst < 1e-9
    # (ii) removal of the linear coupling, symbolic
    E1, E2, A = sp.symbols('E1 E2 A', positive=True); D = (E1 + E2) / 2
    c = (D - sp.sqrt(D ** 2 - A ** 4)) / A ** 2; nu = E1 - c * A ** 2
    M = sp.Matrix([[E1, A ** 2], [-A ** 2, -E2]]); row = sp.Matrix([[1, c]])
    ok &= sp.simplify(row * M - nu * row) == sp.zeros(1, 2)
    # (iii) resonance identities, exact: E_c+E_d-E_{c+d} and E_a-E_b-E_{a-b} in terms of <.,.>_w and A^2-W_m
    c1, c2, d1, d2, w2, a2, Wm = sp.symbols('c1 c2 d1 d2 w2 a2 Wm')
    E = lambda x, y: x ** 2 + w2 * y ** 2 + a2 - Wm
    ip = lambda x, y, u, v: x * u + w2 * y * v
    ok &= sp.expand(E(c1, c2) + E(d1, d2) - E(c1 + d1, c2 + d2) - (-2 * ip(c1, c2, d1, d2) + a2 - Wm)) == 0
    ok &= sp.expand(E(c1, c2) - E(d1, d2) - E(c1 - d1, c2 - d2) - (2 * ip(d1, d2, c1 - d1, c2 - d2) - a2 + Wm)) == 0
    # (iv) the resonant terms of a concrete chain are exactly those of system (2.3)
    J = 6; z, y = chain(J, F(1001, 1000), F(2), F(2))
    dot = lambda u, v: u[0] * v[0] + u[1] * v[1]
    def resonant_terms(P):
        inv = {v: k for k, v in P.items()}; K = [k for k in P if k != '0']; found = set()
        for a in K:
            for b in K:
                u, v = P[a], P[b]
                if dot(u, v) == 0: found.add(('+', a, b, inv.get((u[0] + v[0], u[1] + v[1]))))
                m = (u[0] - v[0], u[1] - v[1])
                if a != b and dot(v, m) == 0: found.add(('-', a, b, inv.get(m)))
        return found
    found = resonant_terms(points(J, z, y)); want = set()
    for j in range(2, J + 1):
        c_, d_, e_ = ('z', j - 1), ('y', j), ('z', j)
        want |= {('+', c_, d_, e_), ('+', d_, c_, e_), ('-', e_, d_, c_), ('-', e_, c_, d_)}
    ok &= found == want
    # (v) (2.3) is the complex form of (2.1), at a random state
    state = rng.normal(size=2 * J - 1); der = cascade_rhs(0, state, J)
    def reduction_error(unit):
        f = {('z', j): unit ** j * state[j - 1] for j in range(1, J + 1)}; f.update({('y', j): state[J + j - 2] for j in range(2, J + 1)})
        df = {k: 0 for k in f}
        for s_, a, b, l in found: df[l] += .5j * f[a] * f[b] if s_ == '+' else 1j * f[a] * np.conj(f[b])
        return max([abs(df[('z', j)] - unit ** j * der[j - 1]) for j in range(1, J + 1)] + [abs(df[('y', j)] - der[J + j - 2]) for j in range(2, J + 1)])
    ok &= reduction_error(1j) < 1e-12
    # negative controls: (A) a chain with one leaf y_3 moved loses resonant terms, (B) without the phases i^j the reduction is false
    y_bad = list(y); y_bad[1] = (y[1][0] + F(1, 50), y[1][1]); lost = want - resonant_terms(points(J, z, y_bad))
    ctrlA = len(lost) >= 4 and all(('y', 3) in t_ or ('z', 3) in t_ for t_ in lost); ctrlB = reduction_error(1.0) > .1
    ctrl = ctrlA and ctrlB
    print(f"   cubic sorting error below 1e-9: {worst < 1e-9}, resonant terms {len(found)} = 4(J-1) = {4*(J-1)}, reduction error below 1e-12: {reduction_error(1j) < 1e-12}")
    print(f"   negative controls: moved leaf y_3 loses {len(lost)} resonant terms: {ctrlA}, reduction without the phases i^j fails: {ctrlB}")
    report(3, ok and ctrl, "three-wave reduction around the background mode: identities and list of resonant terms")

# ---------------------------------------------------------------- parameter choices of Section 5
def convergents(cf):
    p0, q0, p1, q1 = 1, 0, cf[0], 1
    out = [(p1, q1)]
    for a in cf[1:]:
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        out.append((p1, q1))
    return out

def claim4():
    mp.mp.dps = 3000; ok = True
    z, y = chain(4, F(101, 100), F(2), F(2)); pts = points(4, z, y); D = 1
    for v in pts.values():
        for c in v: D = D * c.denominator // math.gcd(D, c.denominator)
    X = [(int(D * v[0]), int(D * v[1])) for k, v in pts.items() if k != '0']; k0 = 2 * D * D
    def hyp(om, p, q, h, m, A, s, W):
        Q = mp.mpf(h) * q; eps = om ** 2 * q ** 2 - p ** 2
        w = max(abs(W(m[0] + h * p * x[0], m[1] + h * q * x[1])) for x in X)
        return [A, A ** 3 * Q ** (s - 2), Q ** (-s) / A, mp.hypot(*m) / Q, w / (A * Q ** (-s))], abs(h * h * eps)
    # case (a): omega = [1; 2, 4, 16, 256, ...], potentials of both signs that decay like |n|^{-s-1}/log, and W=0.
    # eta is held fixed here, as in the first part of the proof. Then A stays in [eta, 2 eta] and the other ratios must shrink.
    con = convergents([1] + [2 ** (2 ** k) for k in range(0, 12)]); om = mp.mpf(con[-1][0]) / con[-1][1]; m = (3, 2)
    for s in (mp.mpf('1.5'), mp.mpf(2)):
        for sg in (-1, 0, 1):
            W = lambda a, b: mp.mpf(0) if a == b == 0 else sg * (mp.mpf(a) ** 2 + mp.mpf(b) ** 2) ** (-(s + 1) / 2) / mp.log(2 + mp.hypot(a, b))
            w = W(*m); eta = min(mp.mpf('0.05'), mp.sqrt(abs(w) / 4)) if sg else mp.mpf('0.05'); rows = []
            for (p, q) in con[:-1]:
                aeps = abs(om ** 2 * q ** 2 - p ** 2)
                if 2 * k0 * aeps > eta ** 4 / 100: continue
                lo, hi = (abs(w) + eta ** 2, abs(w) + 2 * eta ** 2) if w <= 0 else (w - 2 * eta ** 2, w - eta ** 2)
                h = int(mp.ceil(mp.sqrt(lo / (2 * k0 * aeps)))); val = 2 * k0 * aeps * h * h
                A2 = val + w if w <= 0 else w - val
                good = 0 < lo <= val <= hi and eta ** 2 <= A2 <= 2 * eta ** 2
                rows.append((good, hyp(om, p, q, h, m, mp.sqrt(A2), s, W)[0]))
            good = len(rows) >= 2 and all(r[0] for r in rows)
            if good:
                r1, r2 = rows[0][1], rows[-1][1]
                good = r2[2] < r1[2] / 10 and r2[3] < r1[3] / 10 and (sg == 0 or r2[4] < r1[4] / 10) and r2[1] <= (2 * eta) ** 3
                print(f"   (a) s={mp.nstr(s,3)} sign(W)={sg:+d}: A={mp.nstr(r2[0],3)}, d/A={mp.nstr(r2[2],2)}, |m|/Q={mp.nstr(r2[3],2)}, W/(A Q^-s)={mp.nstr(r2[4],2)}, ok={good}")
            ok &= good
    # case (b), including tori with q^(2+2s)|w-p/q| bounded below: quotients a_{k+1} ~ q_k^{2s}
    for s in (mp.mpf('2.5'), mp.mpf(4), mp.mpf(7)):
        cfr = [1, 3]
        while len(cfr) < 6:
            q = convergents(cfr)[-1][1]
            if q > 10 ** 130: break
            cfr.append(int(mp.floor(mp.mpf(q) ** (2 * s))) + 1)
        con = convergents(cfr + [2]); om = mp.mpf(con[-1][0]) / con[-1][1]
        th = ((s - 2) / 3 + s - 1) / 2
        # critical decay |n|^{-2s}/log. The factor 4^{-2s} only makes the regime "k large" (|W_m| <= Q^{-2 theta}) visible at these sizes
        W = lambda a, b: -(16 * (mp.mpf(a) ** 2 + mp.mpf(b) ** 2)) ** (-s) / mp.log(2 + mp.hypot(a, b)) if (a, b) != (0, 0) else mp.mpf(0)
        rows = []
        for (p, q) in con[1:-2]:
            eps = abs(om ** 2 * q * q - p * p); lev = abs(om - mp.mpf(p) / q) * mp.mpf(q) ** (2 + 2 * s)
            h = int(mp.ceil((4 * mp.mpf(q) ** (-2 * th) / (2 * k0 * eps)) ** (1 / (2 + 2 * th)))); h = max(h, 1)
            while h > 1 and 2 * k0 * eps * (h - 1) ** 2 >= 4 * (mp.mpf(h - 1) * q) ** (-2 * th): h -= 1
            Q = mp.mpf(h) * q; B = 2 * k0 * h * h * eps
            vr = mp.mpf(1) / 4 * Q ** (th / s); m = (int(mp.floor(vr)), 0)
            A2 = B + W(*m)
            good = B >= 4 * Q ** (-2 * th) * (1 - mp.mpf(10) ** -50) and (h == 1 or B <= 4 ** (2 + th) * Q ** (-2 * th)) and A2 > 0
            good_m = abs(W(*m)) <= Q ** (-2 * th); rows.append((good, lev, h, hyp(om, p, q, h, m, mp.sqrt(abs(A2)), s, W)[0], mp.sqrt(abs(A2)) * mp.hypot(1, m[0]) ** s, good_m))
        a, b = rows[-2], rows[-1]
        good = b[0] and b[5] and b[2] >= 2 and b[1] > mp.mpf('0.1') and b[1] < 10 and all(b[3][i] < a[3][i] for i in range(5)) and b[4] < 20
        ok &= good
        print(f"   (b) s={mp.nstr(s,3)}: q^(2+2s)|w-p/q|={mp.nstr(b[1],3)}, theta={mp.nstr(th,3)}, A={mp.nstr(b[3][0],2)}, A^3Q^(s-2)={mp.nstr(b[3][1],2)}, d/A={mp.nstr(b[3][2],2)}, W/(A Q^-s)={mp.nstr(b[3][4],2)}, base norm={mp.nstr(b[4],3)}, ok={good}")
    # exponent inequalities of case (b) on a grid of rational s > 2, exact
    for i in range(1, 2000):
        s = 2 + F(i, 50); lo = (s - 2) / 3; ok &= lo < s - 1 and lo < s and 2 * lo < 2 * s
        th = (lo + s - 1) / 2; ok &= s - 2 - 3 * th < 0 and th - s < 0 and (1 - 2 * s) < -th - s
    ctrl = not (F(4) - 2 - 3 * F(1, 2) < 0)  # theta below (s-2)/3 violates (H1)
    print(f"   negative control (theta=1/2 for s=4 violates A^3 Q^(s-2) -> 0): {ctrl}")
    report(4, ok and ctrl, "parameter choices of Theorem 2 on concrete tori, with constant c > 0 in the approximation condition")

# ---------------------------------------------------------------- direct simulation of the equation
def simulate(H, A, d, B, W0, T, dt, w=0.0, n=48, cut=12):
    """-i v_x' = (H|x|^2 + e x_2^2) v_x + [|v|^2 v]_x on Z^2, Galerkin |x_i| <= cut, which is (0.1) on m+L Z^2 for W=0,
    p^2h^2=H, h^2 eps = e, after a Galilean change. Integer chain 3*(1,2), 3*(-1,3), 3*(1,11/3) with
    product 18, so 2<c,d> = 36 e = B. W0 is the potential at the background mode, and the tuned choice is A^2 = B + W0.
    w puts the potential w*(-1)^(x1+x2) on all other modes. It detunes the two triangles by 3w and w."""
    r = 2 ** -.5; e = B / 36
    k = np.fft.fftfreq(n, 1 / n); X1, X2 = np.meshgrid(k, k, indexing='ij')
    mask = (abs(X1) <= cut) & (abs(X2) <= cut); half = np.exp(1j * dt / 2 * (H * (X1 ** 2 + X2 ** 2) + e * X2 ** 2 + W0 * ((X1 == 0) & (X2 == 0)) + w * (-1.0) ** (X1 + X2) * ((X1 != 0) | (X2 != 0)))) * mask
    full = half * half; u = np.zeros((n, n), complex)
    pts = [(3, 6), (-3, 9), (3, 11), (-6, 3), (6, 2)]
    for (a, b), c in zip(pts, (1j * r, -r, 0, r, 1)): u[a, b] = d * c
    u[0, 0] = A; u = u * half
    for _ in range(int(round(T / dt))):
        v = np.fft.ifft2(u) * n * n
        v *= np.exp(1j * dt * (v.real ** 2 + v.imag ** 2))
        u = np.fft.fft2(v) / (n * n) * full
    return np.array([abs(u[a, b]) / d for a, b in pts])

def claim5():
    H, A, d, T = 5.0, .3, .015, 200.0
    r = 2 ** -.5
    v0 = np.array([r, r, 0, r, 1]); s = solve_ivp(cascade_rhs, (0, 2 * A * d * T), v0, args=(3,), rtol=1e-10, atol=1e-12)
    want = np.abs(s.y[:, -1])
    runs = [("tuned, W_m=0,     B=A^2,     w=0   ", A * A, 0.0, 0.0, True), ("tuned, W_m=-0.12, B=A^2-W_m, w=0   ", A * A + .12, -.12, 0.0, True),
            ("tuned, W_m=+0.12, B=A^2-W_m, w=5e-5", A * A - .12, .12, 5e-5, True), ("wrong, W_m=0,     B=0,       w=0   ", 0.0, 0.0, 0.0, False),
            ("wrong, W_m=-0.12, B=A^2,     w=0   ", A * A, -.12, 0.0, False), ("tuned, W_m=0,     B=A^2,     w=0.05", A * A, 0.0, .05, False)]
    print("   |amplitude|/delta of z1 z2 z3 y2 y3 at t=200. Cascade model:", np.round(want, 3)); ok = True
    print("   (rate 2*A*delta = 0.009. w is the potential on the high modes, small compared with the rate or not, see (H3))")
    for name, B, W0, w, tuned in runs:
        got = simulate(H, A, d, B, W0, T, .002, w); dev = abs(got - want).max()
        good = dev < .03 if tuned else dev > .4 and got[2] < .3
        ok &= good; print(f"   NLS {name}: {np.round(got, 3)} deviation {dev:.3f}, as expected: {good}", flush=True)
    report(5, ok, "direct Galerkin simulation follows the cascade when A^2 = 2<c,d> + W_m and W is small on the high modes, and is blocked otherwise")

# ---------------------------------------------------------------- square torus
def claim6():
    ok = True
    # (i) defects do not see the translation, exact
    for _ in range(300):
        x = [tuple(random.randint(-50, 50) for _ in range(2)) for _ in range(3)]; m = tuple(random.randint(-99, 99) for _ in range(2)); q = random.randint(1, 99)
        n = [(m[0] + q * a, m[1] + q * b) for a, b in x]; n4 = tuple(n[0][i] - n[1][i] + n[2][i] for i in (0, 1))
        sq = lambda v: v[0] ** 2 + v[1] ** 2
        ip = sum((x[0][i] - x[1][i]) * (x[2][i] - x[1][i]) for i in (0, 1))
        ok &= sq(n[0]) - sq(n[1]) + sq(n[2]) - sq(n4) == -2 * q * q * ip
    # (ii) Lemma 6 on a kernel with spikes exactly on the untranslated sets q*Lambda, s = 3/2, sigma = 2s-1 = 2
    Lam = [(1, 0), (0, 1), (1, 1), (2, 1), (-1, 2), (3, -1)]
    qs = [8, 16, 32, 64, 128, 256]
    spikes = {(q * a, q * b): 1 / ((a * a + b * b) * q * q * math.log2(q)) for q in qs for a, b in Lam}
    def W(a, b):
        r2 = a * a + b * b
        return spikes.get((a, b), 0) + r2 ** -1.5 / math.log(2 + r2)
    v0, best = [], []
    for q in qs:
        v0.append(max(W(q * a, q * b) for a, b in Lam) * q ** 3)
        R = q // 4; ms = [(i, j) for i in range(-R, R + 1) for j in range(-R, R + 1) if i * i + j * j <= R * R]
        if len(ms) > 4000: ms = random.sample(ms, 4000)
        best.append(min(max(W(i + q * a, j + q * b) for a, b in Lam) for i, j in ms) * q ** 3)
    ok &= v0[-1] > 5 * v0[0] and best[-1] < best[0] and best[-1] < 0.2
    print("   q^(2s) max|W| on q*Lambda      :", [round(t, 3) for t in v0], "(control, no translation: grows)")
    print("   q^(2s) max|W| on best translate:", [round(t, 4) for t in best], "(tends to 0)")
    # (iii) constants of the last lines of Section 6
    for s in (1.1, 2.0, 3.3):
        S3, mu, N = 7.0, .2, 30; d2 = mu ** 2 / (2 * 4 ** s * S3); SN = .5 * 2 ** ((s - 1) * (N - 5)) * S3
        ok &= abs(.25 * 4 ** -s * d2 * SN / (mu ** 2 / 16 * 16 ** -s * 2 ** ((s - 1) * (N - 5))) - 1) < 1e-12
    report(6, ok, "square torus: translation invariance of defects, averaging over translates, constants")

ALL = [claim1, claim2, claim3, claim4, claim5, claim6]
pick = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5, 6]  # optional: run only some claims, for example "verify.py 4"
for i in pick: ALL[i - 1]()
sys.exit(0 if len(results) == len(pick) and all(results.values()) else 1)
