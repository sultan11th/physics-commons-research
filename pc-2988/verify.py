#!/usr/bin/env python3
"""Exact checks for the counterexample to the product formula for quantum Steenrod powers.

Everything is exact (integers and fractions). Needs Python 3 and sympy (only for resultants in claim 2).
Run:  python3 -I verify.py        exit code 0 if and only if every claim passes.

What PASS means is printed with each claim. The statements for all p rest on proof.md.
The program checks the arithmetic for many p and recomputes the numbers by torus localization for small p.

Notation.  X1 = P(O + O(-1)^r) over P^k with r = p+3, k = p.  X2 = P^m with m = p.  X = X1 x X2.
B = line in the zero section of X1,  L = line in X2,  class A = 2B + L.
"""
import itertools, sys
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial

# ---------------------------------------------------------------------------------------------
# 1. Torus localization on Mbar_{0,n}(P^k x P^m, (d1,d2)), all fixed trees, integrand
#    prod_i h^{x_i} g^{y_i} psi_i^{s_i}  *  e(H^1(f^*O(-1,0)))^r
# ---------------------------------------------------------------------------------------------
def prod(it):
    r = Q(1)
    for x in it: r *= x
    return r

def multinom_int(n, pows):            # int_{Mbar_{0,n}} prod psi_i^{pows_i}
    if sum(pows) != n - 3: return 0
    r = factorial(n - 3)
    for a in pows: r //= factorial(a)
    return r

def vertex(ws, psis):
    """int over Mbar_{0,n} of prod 1/(w-psi) over flags ws, times psi powers at the marks (usual conventions for n<3)."""
    n = len(ws) + len(psis)
    if n == 1: return ws[0]
    if n == 2:
        if len(ws) == 2: return 1 / (ws[0] + ws[1])
        return (-ws[0]) ** psis[0]
    rest = n - 3 - sum(psis)
    if rest < 0: return Q(0)
    tot = Q(0)
    for c in itertools.product(range(rest + 1), repeat=len(ws)):
        if sum(c) == rest:
            tot += multinom_int(n, list(c) + list(psis)) * prod(w ** (-a - 1) for w, a in zip(ws, c))
    return tot

def labelled_trees(V):
    if V == 1: return [()]
    pairs = list(itertools.combinations(range(V), 2)); out = []
    for T in itertools.combinations(pairs, V - 1):
        comp = list(range(V))
        for a, b in T:
            ca, cb = comp[a], comp[b]
            if ca == cb: break
            comp = [ca if c == cb else c for c in comp]
        else: out.append(T)
    return out

def degree_splits(d1, d2, E):
    """ordered lists of E edge degrees, each (a,0) or (0,a) with a>0, total (d1,d2)"""
    if E == 0:
        if d1 == d2 == 0: yield ()
        return
    for a in range(1, d1 + 1):
        for s in degree_splits(d1 - a, d2, E - 1): yield ((a, 0),) + s
    for a in range(1, d2 + 1):
        for s in degree_splits(d1, d2 - a, E - 1): yield ((0, a),) + s

def localize(k, m, deg, r, marks, lam, mu):
    """marks: list of (x,y,s) or functions; x may be a pair ('pt',j) meaning the equivariant class h - lam_j."""
    lam = [Q(v) for v in lam[:k + 1]]; mu = [Q(v) for v in mu[:m + 1]]
    d1, d2 = deg; n = len(marks); total = Q(0)
    Tk = [prod(lam[i] - lam[l] for l in range(k + 1) if l != i) for i in range(k + 1)]
    Tm = [prod(mu[a] - mu[l] for l in range(m + 1) if l != a) for a in range(m + 1)]
    @lru_cache(None)
    def edge(kind, i, j, d):          # Euler class of moving part of H^0(f^*T) along the edge factor
        t = lam if kind == 0 else mu
        return prod(x for l in range(len(t)) for a in range(d + 1)
                    for x in [(a * t[i] + (d - a) * t[j]) / d - t[l]] if x != 0)
    def cls(mk, i, a):
        x, y, _ = mk
        v = (lam[i] - lam[x[1]]) if isinstance(x, tuple) else lam[i] ** x
        return v * mu[a] ** y
    for E in range(1, d1 + d2 + 1):
        V = E + 1
        trees = labelled_trees(V)
        for degs in degree_splits(d1, d2, E):
            for T in trees:
                adj = [[] for _ in range(V)]
                for e, (u, v) in enumerate(T): adj[u].append((v, e)); adj[v].append((u, e))
                order = []; seen = {0}; st = [0]
                while st:
                    u = st.pop()
                    for v, e in adj[u]:
                        if v not in seen: seen.add(v); order.append((u, v, e)); st.append(v)
                def assign(idx, lab):
                    if idx == len(order): yield lab; return
                    u, v, e = order[idx]; i, a = lab[u]
                    if degs[e][0]:
                        for j in range(k + 1):
                            if j != i: yield from assign(idx + 1, {**lab, v: (j, a)})
                    else:
                        for b in range(m + 1):
                            if b != a: yield from assign(idx + 1, {**lab, v: (i, b)})
                for start in itertools.product(range(k + 1), range(m + 1)):
                    for lab in assign(0, {0: start}):
                        c = Q(1, factorial(V)); flags = [[] for _ in range(V)]; ob = Q(1)
                        zero = 0
                        for e, (u, v) in enumerate(T):
                            (i, a), (j, b) = lab[u], lab[v]; da, db = degs[e]; d = da or db
                            c /= d
                            if da:
                                c /= edge(0, i, j, d) * Tm[a]
                                w = (lam[i] - lam[j]) / d
                                for q in range(1, d): ob *= -(q * lam[i] + (d - q) * lam[j]) / d
                            else:
                                c /= edge(1, a, b, d) * Tk[i]
                                w = (mu[a] - mu[b]) / d
                                ob /= -lam[i]
                            flags[u].append(w); flags[v].append(-w)
                        for v in range(V):
                            i, a = lab[v]; val = len(flags[v])
                            c *= (Tk[i] * Tm[a]) ** (val - 1); ob *= (-lam[i]) ** (val - 1)
                        if r: c *= ob ** r
                        for loc in itertools.product(range(V), repeat=n):
                            t = c
                            for q in range(n):
                                t *= cls(marks[q], *lab[loc[q]])
                                if not t: break
                            if not t: continue
                            for v in range(V):
                                t *= vertex(flags[v], [marks[q][2] for q in range(n) if loc[q] == v])
                                if not t: break
                            total += t
    return total

LAM = [3, -7, 19, 41, -29, 67, -83, 101]; MU = [1005, -2011, 5023, -9037, 17059, -33071]
LAM2 = [v + 2 for v in LAM]; MU2 = [3 * v - 1 for v in MU]

# ---------------------------------------------------------------------------------------------
# 2. Fixed locus contributions  (1/2) int_F c_rho(E_- - N_-) * constraints   (proof.md, Section 5)
#    F = D x (near side A) x (far side C1),  D = Mbar_{0,2}(P^k,1) = Bl_Delta(P^k x P^k).
# ---------------------------------------------------------------------------------------------
def pmul(a, b, n):
    c = [Q(0)] * (n + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(min(len(b), n + 1 - i)): c[i + j] += x * b[j]
    return c
def plin(w, n): return ([Q(1), w] + [Q(0)] * n)[:n + 1]
def pinv(w, n): return [(-w) ** i for i in range(n + 1)]
def smooth_node(t, mom, n):
    """1/(1 + t - psi) expanded, psi^j replaced by its moment on the side away from the double cover"""
    out = [Q(0)] * (n + 1)
    for tot in range(n + 1):
        for j in range(min(tot, len(mom) - 1) + 1):
            d = tot - j                                   # (psi - t)^tot, coefficient of psi^j
            out[tot] += Q(factorial(tot), factorial(j) * factorial(d)) * mom[j] * (-t) ** d
    return out
def F_term(k, r, near_x, far_x, near_mom, far, far_mom, lam, use_L0=True):
    """far in {'none','mark','curve'}: what sits at the second ramification point."""
    rho = r - (k + 1) - {'none': 0, 'mark': 1, 'curve': 2}[far]
    if rho < 0: return Q(0)
    lam = [Q(v) for v in lam[:k + 1]]; tot = Q(0)
    for i in range(k + 1):
        for j in range(k + 1):
            if i == j: continue
            li, lj = lam[i], lam[j]; oth = [lam[l] for l in range(k + 1) if l not in (i, j)]
            for same in (0, 1):                            # both branch points at i, or at i and j
                eT = prod((li - l) * (lj - l) for l in oth) * ((li - lj) ** 2 if same else -(li - lj) ** 2)
                t0, t1 = (Q(0), Q(0)) if same else ((li - lj) / 2, (lj - li) / 2)
                x1 = li if same else lj
                if same: plus, minus, ob = [lj - l for l in lam] + [li - lj], [lj - li], -li
                else:    plus, minus, ob = [(li + lj) / 2 - l for l in lam], [], -(li + lj) / 2
                if far == 'none': minus = minus + [t1]
                S = [Q(1)] + [Q(0)] * rho
                for _ in range(r): S = pmul(S, plin(ob, rho), rho)
                for w in plus: S = pmul(S, pinv(w, rho), rho)
                for w in minus: S = pmul(S, plin(w, rho), rho)
                if use_L0: S = pmul(S, smooth_node(t0, near_mom, rho), rho)
                else: S = [s * near_mom[0] for s in S]
                if far == 'curve': S = pmul(S, smooth_node(t1, far_mom, rho), rho)
                tot += li ** near_x * x1 ** far_x * S[rho] / eT
    return tot / 2

def psi_moments_near(m, d, ys, extra_y, free, J, lam=LAM, mu=MU):
    """int psi_n^j prod g^{y_i}(mark i) g^{extra_y}(n), j=0..J, over the moduli of near sides with the domain cross ratio fixed.
    Computed on Mbar_{0,N}(P^1 x P^m,(1,d)): the P^1 factor rigidifies the main component. free: n is a further free mark."""
    marks = [(('pt', i % 2), y, 0) for i, y in enumerate(ys)]
    out = []
    for j in range(J + 1):
        nm = (0 if free else ('pt', len(ys) % 2), extra_y, j)
        out.append(localize(1, m, (1, d), 0, marks + [nm], lam, mu))
    return out

# ---------------------------------------------------------------------------------------------
ok_all = True; WORKERS = 1
def claim(n, ok, text):
    global ok_all; ok_all &= bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)
def is_prime(n): return n > 1 and all(n % q for q in range(2, int(n ** .5) + 1))

def claim1():
    """Degrees. Toric data of X1: divisors h (k+1 times), xi, xi-h (r times), and h.B=1, xi.B=0, h.fib=0, xi.fib=1."""
    good = True
    for p in range(2, 200):
        k = m = p; r = p + 3
        c1B = (k + 1) * 1 + 0 + r * (0 - 1); c1L = m + 1
        dimX = (k + r) + m; c1A = 2 * c1B + c1L
        good &= c1B == -2 and c1A == p - 3
        good &= 3 - (k + r) <= c1B < 0                     # X1 is not semipositive
        good &= 2 * p - 2 * c1L < 0                        # real degree of the q^L part of QSt(g): no such class exists
        vdim = dimX + c1A; good &= vdim == p * 2 + (p + p) # = degree of (h g)^{x p} and h^p g^p
        dimM = k + m + 2 * (k + 1) + (m + 1); rkOb = r
        good &= dimM - rkOb == vdim
        rho = {(far, c): r - (k + 1 + {'none': 0, 'mark': 1, 'curve': 2}[far]) for far in ('none', 'mark', 'curve') for c in (0,)}
        good &= (rho['none', 0], rho['mark', 0], rho['curve', 0]) == (2, 1, 0)
        good &= r + 2 * p > k + 2 * (k + 1)                # e(Ob) h^{2p} lives on a space of dimension 3p+2
        good &= 2 * p > p and 2 * p - 1 > p                # h^{2p} and h^{2p-1} vanish on P^p
    return good

def claim2():
    """Count formula on P^2/(z -> -z) and E = O(a)+O(b): exact solution counts against e/2 - fixed contributions."""
    import random, sympy as sp
    rng = random.Random(7); x, w = sp.symbols('x w'); n = 0; bad = 0; wrong = 0
    for a in range(1, 5):
        for b in range(a, 5):
            for e1, e2 in itertools.product((0, 1), repeat=2):      # parity of the section in z
                polys = []
                for d, e in ((a, e1), (b, e2)):                     # z^e * q(x, y, z^2), y = 1, w = z^2
                    f = sum(rng.choice([-1, 1]) * rng.randint(1, 30) * x ** i * w ** j
                            for j in range((d - e) // 2 + 1) for i in range(d - e - 2 * j + 1))
                    polys.append(sp.Poly(f, x, w))
                def count(f, g):                                    # common zeros with w != 0, all simple
                    if f.total_degree() == 0 or g.total_degree() == 0: return 0
                    sh = lambda q: q.as_expr().subs(x, x + 3 * w)       # shear, so that x separates the solutions
                    R = sp.Poly(sp.resultant(sp.expand(sh(f)), sp.expand(sh(g)), w), x)
                    assert not R.is_zero and R.gcd(R.diff(x)).degree() <= 0
                    R0 = sp.gcd(sp.Poly(f.as_expr().subs(w, 0), x), sp.Poly(g.as_expr().subs(w, 0), x))
                    assert R0.degree() <= 0
                    return R.degree()
                free = count(*polys)
                odd_line = e1 + e2
                line = {2: a + b - 1, 1: (b if e1 else a), 0: 0}[odd_line]           # c_rho(E_- - N_-) on {z=0}
                odd_pt = ((a - e1) % 2 == 1) + ((b - e2) % 2 == 1)
                pt = 1 if odd_pt == 2 else 0                                         # isolated point [0:0:1], N_- has rank 2
                pred = Q(a * b, 2) - Q(line, 2) - Q(pt, 2)
                n += 1; bad += pred != free; wrong += Q(a * b, 2) - line - pt != free
    print("   %d pairs tested, %d mismatches. Negative control without the factor 1/2: %d mismatches" % (n, bad, wrong))
    return bad == 0 and wrong > 0

def fixed_sum(p, lam, mu):
    """all types (mark J on the far side or none, far degree 0 or 1) of the fixed locus for the main example"""
    k = m = p; r = p + 3; T = {}
    hx, gy = [1] * p + [p], [1] * p + [p]; SX, SY = sum(hx), sum(gy)
    # for p > 2 the first term is computed with dummy near side moments: it is zero for every value of them, since h^{2p} = 0
    T['no mark, L near'] = F_term(k, r, SX, 0, psi_moments_near(m, 1, gy, 0, True, 2, lam, mu) if p == 2 else [Q(1)] * 3, 'none', None, lam)
    T['no mark, L far'] = F_term(k, r, SX, 0, [Q(1)], 'curve', [localize(0, m, (0, 1), 0, [(0, SY, 0)], lam, mu)], lam)
    for J, name in ((0, 'input'), (p, 'output')):
        ys = [gy[i] for i in range(p + 1) if i != J]
        near = psi_moments_near(m, 1, ys, gy[J], False, 1, lam, mu)
        T['%s far, L near' % name] = F_term(k, r, SX - hx[J], hx[J], near, 'mark', None, lam)
        cf = localize(0, m, (0, 1), 0, [(0, SY - gy[J], 0), (0, gy[J], 0)], lam, mu)
        T['%s far, L far' % name] = F_term(k, r, SX - hx[J], hx[J], [Q(1)], 'curve', [cf], lam)
    tot = sum(v * (p if n.startswith('input') else 1) for n, v in T.items())
    return T, tot

def claim3():
    good = True
    for p in (2, 3, 5):
        for lam, mu in ((LAM, MU), (LAM2, MU2)):
            if p == 5 and lam is LAM2: continue
            T, tot = fixed_sum(p, lam, mu)
            want = {n: (Q(1, 2) if n.startswith('output') else Q(0)) for n in T}
            good &= T == want and tot == 1
        print("   p=%d fixed locus terms: %s  sum=%s" % (p, {n: str(v) for n, v in T.items()}, tot))
    for lam, mu in ((LAM, MU), (LAM2, MU2)):
        g = localize(2, 2, (2, 1), 5, [(1, 1, 0), (1, 1, 0), (2, 2, 0)], lam, mu)
        good &= g == 0
    print("   p=2 rational Gromov-Witten number of X in class 2B+L by direct localization: %s, so the count is %s" % (g, g - 1))
    return good

def case4(arg):
    """(rational number, fixed part, fixed part with the node line L0 left out) for one choice of data, three marks"""
    k, m, r, xs, ys = arg; SX, SY = sum(xs), sum(ys)
    gw = localize(k, m, (2, 1), r, [(x, y, 0) for x, y in zip(xs, ys)], LAM, MU)
    r0, r1, r2 = r - k - 1, r - k - 2, r - k - 3; terms = []
    if r0 >= 0: terms.append((SX, 0, psi_moments_near(m, 1, ys, 0, True, r0), 'none', None))
    if r2 >= 0:                       # near side: main component with a free point n, and int psi_n = 1 for three marks
        far = [localize(0, m, (0, 1), 0, [(0, SY, j)], LAM, MU) for j in range(r2 + 1)]
        terms.append((SX, 0, [Q(0), Q(1)] + [Q(0)] * r2, 'curve', far))
    for J in range(3):
        yy = [ys[i] for i in range(3) if i != J]
        if r1 >= 0: terms.append((SX - xs[J], xs[J], psi_moments_near(m, 1, yy, ys[J], False, r1), 'mark', None))
        if r2 >= 0:
            far = [localize(0, m, (0, 1), 0, [(0, SY - ys[J], j), (0, ys[J], 0)], LAM, MU) for j in range(r2 + 1)]
            terms.append((SX - xs[J], xs[J], [Q(1)] + [Q(0)] * r2, 'curve', far))
    f, f0 = (sum((F_term(k, r, *t, LAM, L0) for t in terms), Q(0)) for L0 in (True, False))
    return gw, f, f0

def claim4():
    """Integrality of (rational number) - (fixed locus terms) for many (k,r,m), three marks. Both parts computed separately."""
    import multiprocessing as mp
    cases = []
    for k, m, rmax in ((1, 1, 7), (1, 2, 6), (2, 1, 8)):
        for r in range(k + 1, rmax + 1):
            total = 3 * k + 2 - r + 2 * m + 1
            al = [(k, m, r, xs, ys) for xs in itertools.product(range(k + 1), repeat=3) for ys in itertools.product(range(m + 1), repeat=3)
                  if sum(xs) + sum(ys) == total and sorted(zip(xs, ys)) == list(zip(xs, ys))]
            cases += al[::max(1, len(al) // 6)]
    with mp.Pool(min(WORKERS, mp.cpu_count())) as pool: res = pool.map(case4, cases, chunksize=1)
    half = sum(f.denominator != 1 for _, f, _ in res); nonint = sum((g - f).denominator != 1 for g, f, _ in res)
    ctrl = sum((g - f0).denominator != 1 for g, _, f0 in res)
    print("   %d cases, fixed part not integral in %d, difference not integral in %d, nonzero in %d"
          % (len(res), half, nonint, sum(g != f for g, f, _ in res)))
    print("   negative control, node smoothing line left out of N_-: difference not integral in %d" % ctrl)
    zero = [f for (_, f, _), c in zip(res, cases) if c[2] == c[0] + 1]
    print("   c1(B) = 0 (no holomorphic curve has negative Chern number): fixed part zero in %d of %d cases" % (sum(f == 0 for f in zero), len(zero)))
    return zero and not any(zero) and len(res) > 40 and half > 0 and nonint == 0 and ctrl > 0

def claim5():
    good = True
    for p in range(2, 1000):
        if is_prime(p):
            N, productside = 0 - (Q(1, 2) + Q(1, 2)), 0
            sign = (-1) ** ((2 * 2 * p * (p - 1) // 2) % 2)          # |a1| = |a2| = 2
            good &= sign == 1 and (productside - sign * int(N)) % p != 0
    return good

if __name__ == "__main__":
    # optional arguments: claim numbers to run (default all), and -jN for the number of worker processes in claim 4 (default 1)
    args = sys.argv[1:]; WORKERS = max([int(a[2:]) for a in args if a.startswith("-j")] or [1])
    which = [int(a) for a in args if not a.startswith("-")] or [1, 2, 3, 4, 5]
    table = {
      1: (claim1, "degree and rank arithmetic for 2 <= p < 200. It gives the vanishing of the product side. The general case is in proof.md."),
      2: (claim2, "count formula for Z/2 isotropy, tested exactly on P^2/(z->-z). The formula itself is proved in proof.md."),
      3: (claim3, "fixed locus terms are 1/2 + 1/2 for p = 2, 3, 5 and the rational number is 0 for p = 2. All p: proof.md."),
      4: (claim4, "rational number minus fixed locus terms is an integer in every tested case. This is a test, not a proof."),
      5: (claim5, "the value -1 against 0 violates the identity mod p for every prime p < 1000. Trivial for all p.")}
    for n in which: claim(n, table[n][0](), table[n][1])
    print(("ALL CLAIMS PASS" if len(which) == 5 else "SELECTED CLAIMS PASS") if ok_all else "SOME CLAIM FAILED")
    sys.exit(0 if ok_all else 1)
