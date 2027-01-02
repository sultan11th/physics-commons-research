#!/usr/bin/env python3
"""Checker for: momentum moments in the truncated eigenstate bootstrap are not bounded by the degree budget.
Standard library only, exact arithmetic (integers, fractions, residues modulo a prime). Run: python3 -I verify.py
Operators are handled through real Weyl symbols and the Moyal product. Nothing here uses floating point for a decision."""
from fractions import Fraction as Fr
from itertools import product
from math import factorial, comb, gcd
from math import isqrt
import json, os, sys, time
T0 = time.time()
ok_all = {}
def report(n, ok, text):
    ok_all[n] = bool(ok)
    print(("CLAIM %d: " % n if isinstance(n, int) else n + ": ") + ("PASS" if ok else "FAIL") + "  " + text, flush=True)
def dn(x, n=4):
    """decimal string, rounded down"""
    v = (Fr(x) * 10 ** n).__floor__(); return "%d.%0*d" % (v // 10 ** n, n, v % 10 ** n)
def up(x, n=4):
    """decimal string, rounded up"""
    v = (Fr(x) * 10 ** n).__ceil__(); return "%d.%0*d" % (v // 10 ** n, n, v % 10 ** n)
def info(s): print("   " + s, flush=True)

# ---------- polynomials: dict exponent tuple -> Fraction ----------
def mul(A, B):
    o = {}
    for a, x in A.items():
        for b, y in B.items():
            q = tuple(i + j for i, j in zip(a, b)); o[q] = o.get(q, 0) + x * y
    return {a: x for a, x in o.items() if x}
def add(*L):
    o = {}
    for c, A in L:
        for a, x in A.items(): o[a] = o.get(a, 0) + c * x
    return {a: x for a, x in o.items() if x}
def pw(A, n):
    r = {(0,) * len(next(iter(A))): Fr(1)}
    for _ in range(n): r = mul(r, A)
    return r
def dif(A, j, times=1):
    for _ in range(times):
        o = {}
        for a, x in A.items():
            if a[j]:
                b = list(a); b[j] -= 1; o[tuple(b)] = o.get(tuple(b), 0) + x * a[j]
        A = o
    return A
def deg(A): return max((sum(a) for a in A), default=-1)
def part(A, n): return {a: x for a, x in A.items() if sum(a) == n}
def unit(n, j): return tuple(int(i == j) for i in range(n))
def exps(d, n):
    if d == 1: return [(n,)]
    return [(i,) + r for i in range(n, -1, -1) for r in exps(d - 1, n - i)]
def ff(n, j):
    r = 1
    for i in range(j): r *= n - i
    return r
def rank_mod(rows, p):
    rows = [[x % p for x in r] for r in rows]; rk = 0; nc = len(rows[0])
    for c in range(nc):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        iv = pow(rows[rk][c], -1, p); R = [x * iv % p for x in rows[rk]]; rows[rk] = R
        for i in range(rk + 1, len(rows)):
            f = rows[i][c]
            if f: rows[i] = [(x - f * y) % p for x, y in zip(rows[i], R)]
        rk += 1
        if rk == len(rows): break
    return rk
def modp(x, p): x = Fr(x); return x.numerator * pow(x.denominator, -1, p) % p
def poly_rank_mod(polys, p):
    keys = sorted({a for A in polys for a in A})
    return rank_mod([[modp(A.get(a, 0), p) for a in keys] for A in polys], p)
def pd_exact(M):
    """Exact Gaussian elimination. True exactly when the symmetric rational matrix is positive definite."""
    M = [r[:] for r in M]; n = len(M)
    for i in range(n):
        for j in range(i):
            if M[i][j] != M[j][i]: return False
    for k in range(n):
        if M[k][k] <= 0: return False
        nz = [j for j in range(k + 1, n) if M[k][j] != 0]
        for i in nz:
            f = M[i][k] / M[k][k]
            for j in nz: M[i][j] -= f * M[k][j]
    return True

# ---------- Moyal product of real symbols in (q_1..q_d,p_1..p_d) ----------
def moyal(A, B, d):
    """returns (re, im) with A*B = re + i im, for symbols with real coefficients, [q,p]=i"""
    re, im = {}, {}
    for a, x in A.items():
        for b, y in B.items():
            for t in product(*[range(min(a[j], b[j + d]) + 1) for j in range(d)], *[range(min(a[j + d], b[j]) + 1) for j in range(d)]):
                u, v = t[:d], t[d:]; n = sum(t); c = x * y * Fr((-1) ** sum(v), 2 ** n)
                for j in range(d):
                    if u[j] or v[j]:
                        c *= Fr(ff(a[j], u[j]) * ff(b[j + d], u[j]) * ff(a[j + d], v[j]) * ff(b[j], v[j]), factorial(u[j]) * factorial(v[j]))
                q = tuple(a[j] + b[j] - u[j] - v[j] for j in range(d)) + tuple(a[j + d] + b[j + d] - u[j] - v[j] for j in range(d))
                o = im if n % 2 else re
                o[q] = o.get(q, 0) + (1, 1, -1, -1)[n % 4] * c
    return {a: x for a, x in re.items() if x}, {a: x for a, x in im.items() if x}
def lift(A, d): return {a + (0,) * d: x for a, x in A.items()}
def hamiltonian(V, d):
    return add((1, lift(V, d)), *[(Fr(1, 2), {(0,) * d + tuple(2 * i for i in unit(d, j)): Fr(1)}) for j in range(d)])
def urow(H, O1, O2, E, d):
    """symbol of i[H,O2] + (H O1 + O1 H)/2 - E O1"""
    u = {}
    if O2: u = add((-2, moyal(H, O2, d)[1]))
    if O1: u = add((1, u), (1, moyal(H, O1, d)[0]), (-E, O1))
    return u

# ---------- the forms of the main theorem ----------
ZER = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1), (1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)]
X3 = [{unit(3, j): Fr(1)} for j in range(3)]
ONE3 = {(0, 0, 0): Fr(1)}
def robinson(a, b, c):
    a2, b2, c2 = mul(a, a), mul(b, b), mul(c, c)
    o = add((1, pw(a2, 3)), (1, pw(b2, 3)), (1, pw(c2, 3)), (3, mul(a2, mul(b2, c2))))
    for u, v in ((a2, b2), (b2, c2), (a2, c2)): o = add((1, o), (-1, mul(mul(u, u), v)), (-1, mul(u, mul(v, v))))
    return o
def quartic(a, b): return mul(mul(a, b), add((1, mul(a, a)), (-1, mul(b, b))))
def cheb(k, s, z):
    a, b = ONE3, s
    for _ in range(k - 1): a, b = b, add((2, mul(s, b)), (-1, mul(mul(z, z), a)))
    return b
def phi(k):
    A, B, C = cheb(k, X3[0], X3[2]), cheb(k, X3[1], X3[2]), pw(X3[2], k)
    return add((3, A)), add((1, C), (Fr(-3, 2), A)), add((3, B))
def forms(k):
    f = phi(k); return robinson(*f), quartic(f[0], f[1])
R2 = add(*[(1, mul(x, x)) for x in X3])
ev = lambda A, z: sum(x * z[0] ** a[0] * z[1] ** a[1] * z[2] ** a[2] for a, x in A.items())
PR = (1 << 61) - 1

# ========== CLAIM 1 ==========
def claim1():
    good = True
    R = robinson(*X3); P = quartic(X3[0], X3[1])
    S = lambda u, v, w: mul(u, mul(add((1, u), (-1, v)), add((1, u), (-1, w))))
    sq = [mul(x, x) for x in X3]
    a = R == add((1, S(sq[0], sq[1], sq[2])), (1, S(sq[1], sq[0], sq[2])), (1, S(sq[2], sq[0], sq[1])))
    b = all(ev(R, z) == 0 == ev(P, z) for z in ZER) and all(ev(dif(R, j), z) == 0 for j in range(3) for z in ZER)
    c = rank_mod([[z[0] ** e[0] * z[1] ** e[1] * z[2] ** e[2] for e in exps(3, 3)] for z in ZER], PR) == 10
    d = poly_rank_mod([mul({e: Fr(1)}, dif(R, j)) for j in range(3) for e in exps(3, 2)], PR) == 18
    good &= a and b and c and d
    info("Robinson form: Schur identity %s, ten zeros %s, zeros on no cubic %s, no Jacobian syzygy of degree 2 %s" % (a, b, c, d))
    primes = {1: 7, 2: 479, 3: 3529, 4: 5569}
    al = [(Fr(2 * z[0], 3 * (z[0] + 2 * z[1])), Fr(2 * z[2], 3 * (z[0] + 2 * z[1]))) for z in ZER]
    good &= all(abs(x) < 1 and abs(y) < 1 for x, y in al)
    for k in (1, 2, 3, 4):
        p = primes[k]; F0, Ve = forms(k); K = 4 * k - 1
        good &= deg(F0) == 6 * k and deg(Ve) == 4 * k and all(sum(x) == 6 * k for x in F0) and all(sum(x) == 4 * k for x in Ve)
        def Tk(s):
            u, v = 1, s
            for _ in range(k - 1): u, v = v, (2 * s * v - u) % p
            return v
        fib = {}
        for s in range(p): fib.setdefault(Tk(s), []).append(s)
        pts = []; spl = True
        for x, y in al:
            fx, fy = fib.get(modp(x, p), []), fib.get(modp(y, p), [])
            spl &= len(fx) == k and len(fy) == k
            pts += [(s, t, 1) for s in fx for t in fy]
        F0p = {e: modp(x, p) for e, x in F0.items()}; Vep = {e: modp(x, p) for e, x in Ve.items()}
        def evp(A, z):
            pwz = [[pow(c, n, p) for n in range(6 * k + 1)] for c in z]
            return sum(x * pwz[0][a[0]] * pwz[1][a[1]] * pwz[2][a[2]] for a, x in A.items()) % p
        van = all(evp(F0p, z) == 0 == evp(Vep, z) for z in pts)
        mon = exps(3, K)
        rk = rank_mod([[pow(s, e[0], p) * pow(t, e[1], p) % p for e in mon] for s, t, _ in pts], p)
        gr = [dif(F0, j) for j in range(3)]
        syz = [mul({e: Fr(1)}, g) for g in gr for e in exps(3, 2 * k - 1)]
        rs = poly_rank_mod(syz, PR)
        good &= spl and van and len(set(pts)) == 10 * k * k and rk == len(mon) and rs == len(syz)
        info("k=%d: D=%d, K=%d, %d zeros, rank on forms of degree K: %d of %d, rank of v -> grad F0.v for deg v=%d: %d of %d"
             % (k, 6 * k, K, len(pts), rk, len(mon), 2 * k - 1, rs, len(syz)))
    report(1, good, "main theorem: its finite algebraic inputs (Lemma 5 on the Robinson form, and Lemmas 6 and 7 for k=1,2,3,4) hold exactly. The theorem for every k rests on proof.md.")

# ========== CLAIM 2 ==========
def series(n, s_pow):
    """coefficients up to s^s_pow of alpha_n(s)=i[(1+is/2)^n-(1-is/2)^n] and beta_n(s)=[(1+is/2)^n+(1-is/2)^n]/2"""
    al, be = [Fr(0)] * (s_pow + 1), [Fr(0)] * (s_pow + 1)
    for j in range(min(n, s_pow) + 1):
        c = Fr(comb(n, j), 2 ** j)
        if j % 2: al[j] = -2 * c * (-1) ** ((j - 1) // 2)
        else: be[j] = c * (-1) ** (j // 2)
    return al, be
def mu_series(D, N):
    al, be = series(D, N); m = [Fr(0)] * (N + 1)
    for j in range(N + 1): m[j] = -al[j] - sum(be[i] * m[j - i] for i in range(1, j + 1))
    return m
def tpow(j):
    t = {(1, 0, 0, 1, 0, 0): Fr(1), (0, 1, 0, 0, 1, 0): Fr(1), (0, 0, 1, 0, 0, 1): Fr(1)}
    return pw(t, j)
def euler_pair(g, j, D):
    """G = g(x) t^j, returns O1 = mu(d_t) G, O2 = G, and dG/dt"""
    m = mu_series(D, j); G = lift(g, 3)
    O1 = add(*[(m[i] * ff(j, i), mul(G, tpow(j - i))) for i in range(1, j + 1)])
    return O1, mul(G, tpow(j)), add((j, mul(G, tpow(j - 1))))
def claim2():
    good = True; eps = Fr(1, 10 ** 6)
    for k in (1, 2):
        D = 6 * k; F0, Ve = forms(k); F = add((1, F0), (eps, pw(R2, 3 * k))); V = add((1, F), (1, Ve)); H = hamiltonian(V, 3)
        gr = [lift(dif(F, j), 3) for j in range(3)]; npairs = neul = 0
        for r in range(1, 2 * k + 1):
            lead = []
            pairs = [(None, {a + b: Fr(1)}) for i in range(1, r + 1, 2) for a in exps(3, r - i) for b in exps(3, i)]
            pairs += [({a + b: Fr(1)}, None) for i in range(0, r - 1, 2) for a in exps(3, r - 2 - i) for b in exps(3, i)]
            for O1, O2 in pairs:
                u = urow(H, O1, O2, Fr(7, 3), 3)
                pred = mul(lift(F, 3), O1) if O1 else add(*[(-1, mul(gr[j], dif(O2, j + 3))) for j in range(3)])
                good &= deg(u) <= D + r - 2 and part(u, D + r - 2) == pred
                lead.append(pred)
            eul = [(g, j) for j in range(1, r // 2 + 1, 2) for g in exps(3, r - 2 * j)]
            for g, j in eul:
                O1, O2, Gt = euler_pair({g: Fr(1)}, j, D); u = urow(H, O1, O2, Fr(7, 3), 3)
                good &= deg(u) == 4 * k + r - 2 and part(u, deg(u)) == add((2 * k, mul(lift(Ve, 3), Gt)))
            rk = poly_rank_mod(lead, PR); good &= rk == len(pairs) - len(eul)
            npairs += len(pairs); neul += len(eul)
        info("k=%d, eps=1e-6, E=7/3: %d pairs (O1,O2) in the budget, leading symbols exact, kernel dimension equals the number %d of Euler pairs, their symbols have leading part 2k*Ve*dG/dt" % (k, npairs, neul))
    # higher powers of t, where the quantum corrections mu_3, mu_5 enter (any homogeneous F, here k=1)
    F0, Ve = forms(1); H = hamiltonian(add((1, F0), (Fr(1, 7), pw(R2, 3)), (1, Ve)), 3)
    for g, j in (((0, 0, 0), 3), ((1, 0, 0), 3), ((0, 0, 0), 5)):
        O1, O2, Gt = euler_pair({g: Fr(1)}, j, 6); u = urow(H, O1, O2, Fr(-2), 3); r = sum(g) + 2 * j
        h = deg(u) == 4 + r - 2 and part(u, deg(u)) == add((2, mul(lift(Ve, 3), Gt))); good &= h
        O1c = add((6, Gt)); hc = deg(urow(H, O1c, O2, Fr(-2), 3)); good &= hc >= r
        info("G=x^%s t^%d: corrected pair has leading degree %d as stated: %s" % (g, j, deg(u), h))
    report(2, good, "leading symbols of the constraint operators (Lemmas 3 and 4) checked exactly for every pair at k=1,2, and for t^3, t^5. All k: proof.md.")

# ---------- feasibility test for a product functional l(q) x Gaussian(p), full moment matrix ----------
def gm(a):
    r = 1
    for n in a:
        if n % 2: return 0
        r *= factorial(n) // (2 ** (n // 2) * factorial(n // 2))
    return r
def test_functional(H, l, var, K, D, E, d):
    """returns (all linear constraints hold, moment matrix of size dim W_{<=K} positive definite, size)"""
    def L(A):
        s = Fr(0)
        for a, x in A.items():
            g = gm(a[d:])
            if g:
                m = l.get(a[:d], 0)
                if m:
                    for n, v in zip(a[d:], var): g *= v ** (n // 2)
                    s += x * m * g
        return s
    lin = L({(0,) * (2 * d): Fr(1)}) == 1
    for n in range(0, 2 * K - D + 3):
        for o in exps(2 * d, n):
            re, im = moyal(H, {o: Fr(1)}, d)          # [H,O] = 2i im
            lin &= L(im) == 0
            if n <= 2 * K - D: lin &= L(add((1, re), (-E, {o: Fr(1)}))) == 0
    pd = True; size = 0
    cls = {}
    for n in range(K + 1):
        for o in exps(2 * d, n): cls.setdefault(n % 2, []).append(o)
    for B in cls.values():
        size += len(B); M = [[Fr(0)] * len(B) for _ in B]
        for i, a in enumerate(B):
            for j, b in enumerate(B):
                if j < i: continue
                re, im = moyal({a: Fr(1)}, {b: Fr(1)}, d)
                # basis i^{|b|} q^a p^b makes the matrix real for a functional that is even in p
                y = (sum(b[d:]) - sum(a[d:])) % 4; r, s = L(re), L(im)
                z = [(r, s), (-s, r), (-r, -s), (s, -r)][y]
                if z[1] != 0: pd = False
                M[i][j] = z[0]; M[j][i] = z[0]
        pd = pd and pd_exact(M)
    # entries between the two parity classes vanish: odd total degree means an odd moment of q or p
    pd = pd and all(sum(a) % 2 == 0 for a, x in l.items() if x)
    return lin, pd, size

# ========== CLAIM 3 ==========
def quartic_V():
    V = {(4, 0, 0, 0): Fr(1), (0, 2, 2, 0): Fr(1), (0, 0, 2, 2): Fr(1), (0, 2, 0, 2): Fr(1), (1, 1, 1, 1): Fr(-4)}
    for j in range(4):
        if j: V[tuple(4 * i for i in unit(4, j))] = Fr(1, 20)
        V[tuple(2 * i for i in unit(4, j))] = Fr(-1, 2)
    return V
def quartic_l(E, T, bfac=Fr(47, 20)):
    P = (E + T) / 3; dl = (P + T) / 4; S = 20 * T * T; m = Fr(3, 2) * S
    l = {(0,) * 4: Fr(1), (1, 1, 1, 1): m}
    for i in range(4):
        l[tuple(2 * x for x in unit(4, i))] = T
        l[tuple(4 * x for x in unit(4, i))] = 10 * S if i else m + dl
        for j in range(i): l[tuple(2 * (x + y) for x, y in zip(unit(4, i), unit(4, j)))] = bfac * S if j == 0 else S + dl
    return l, P
def claim3():
    good = True
    # (i) inequalities of the proof for all T >= 20 + 2|E|, in units of S = 20 T^2 >= 8000
    q = Fr(1, 8000); vmax = Fr(1, 20); vmin = Fr(1, 20) * (1 - Fr(3, 800)) ** 2
    a = Fr(3, 2) - 9 * q - vmax; g = 10 - 9 * q - vmax; h = 1 - 3 * q - vmax; b = Fr(47, 20) - vmin; hu = 1 + Fr(3, 3200) - vmin
    i1 = a * (g + 2 * h) > 3 * b * b and g > hu and b > 0 and h > 0
    i2 = (Fr(47, 20) - 3 * q) * (1 - 3 * q) > Fr(9, 4)
    good &= i1 and i2
    info("inequalities for all T >= 20+2|E|: %s %s  (lower bound %s, upper bound %s, and lower bound %s against 2.25, rounded outward)" % (i1, i2, dn(a * (g + 2 * h)), up(3 * b * b), dn((Fr(47, 20) - 3 * q) * (1 - 3 * q))))
    # (ii) full exact feasibility at sample points
    H = hamiltonian(quartic_V(), 4)
    for E, T in ((Fr(0), Fr(20)), (Fr(-5), Fr(30)), (Fr(3), Fr(10 ** 4)), (Fr(17, 3), Fr(10 ** 9))):
        l, P = quartic_l(E, T); lin, pd, n = test_functional(H, l, [P] * 4, 2, 4, E, 4); good &= lin and pd and P == (E + T) / 3
        info("E=%s T=%s: constraints %s, %dx%d moment matrix positive definite %s, L(p_j^2)=%s" % (E, T, lin, n, n, pd, P))
    report(3, good, "explicit quartic in d=4, K=2, k=1: inequalities of the proof for all T >= 20+2|E| and full exact feasibility at 4 sampled (E,T).")
    l, P = quartic_l(Fr(0), Fr(20), Fr(11, 5)); c1 = test_functional(H, l, [P] * 4, 2, 4, Fr(0), 4)
    l, P = quartic_l(Fr(0), Fr(20)); c2 = test_functional(H, l, [P + 1] * 4, 2, 4, Fr(0), 4)
    return (c1[0] and not c1[1]), (not c2[0])

# ========== CLAIM 4 ==========
def solve(A, b):
    n = len(A); M = [r[:] + [y] for r, y in zip(A, b)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c] != 0); M[c], M[p] = M[p], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0: f = M[i][c]; M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return [r[-1] for r in M]
def claim4():
    good = True; d = 3
    F = add((1, robinson(*X3)), (Fr(1, 100), pw(R2, 3))); Ve = quartic(X3[0], X3[1]); V = add((1, F), (1, Ve)); H = hamiltonian(V, 3)
    e6 = exps(3, 6); const = lambda x: {(0, 0): Fr(x)} if x else {}
    rF = [mul(X3[i], dif(F, j)) for i in range(3) for j in range(3)]; rV = [mul(X3[i], dif(Ve, j)) for i in range(3) for j in range(3)]
    dl = [int(i == j) for i in range(3) for j in range(3)]
    mat = [[r.get(e, Fr(0)) for e in e6] for r in rF]; gram = [[sum(x * y for x, y in zip(r, t)) for t in mat] for r in mat]
    # scaled functional lam(a) = l(a) / T^(|a|/2), polynomial in u and e
    lam = {(0, 0, 0): const(1)}
    for e in exps(3, 2): lam[e] = const(gm(e))
    for e in exps(3, 4): lam[e] = const(10 * gm(e))
    c = {(1, 1): Fr(3, 2), (1, 0): Fr(-3)}; lam[(3, 1, 0)] = c; lam[(1, 3, 0)] = add((-1, c))
    N0 = {e: 10 ** 4 * (sum(z[0] ** e[0] * z[1] ** e[1] * z[2] ** e[2] for z in ZER) + Fr(gm(e), 10)) for e in e6}
    at = lambda A: add(*[(x, lam[k]) for k, x in A.items()])
    u1, u2 = {(1, 0): Fr(1)}, {(2, 0): Fr(1)}
    rhs = [add((dl[r], u2), (-1, mul(u1, at(rV[r]))), (-1, const(sum(x * N0[k] for k, x in rF[r].items())))) for r in range(9)]
    keys = sorted({k for r in rhs for k in r}); sol = {k: solve(gram, [r.get(k, Fr(0)) for r in rhs]) for k in keys}
    for n, e in enumerate(e6): lam[e] = add((1, const(N0[e])), (1, {k: sum(sol[k][r] * mat[r][n] for r in range(9)) for k in keys}))
    rows = all(add((1, at(rF[r])), (1, mul(u1, at(rV[r]))), (-dl[r], u2)) == {} for r in range(9))
    energy = add((1, at(F)), (1, mul(u1, at(Ve))), (Fr(3, 2), u2), (-1, {(2, 1): Fr(1)})) == {}
    def lp(a):                      # exp(-s^2 Laplacian/2) with s^2 = 1/(4T)
        L = []
        for t in product(*[range(x // 2 + 1) for x in a]):
            co = Fr(1)
            for x, y in zip(a, t): co *= Fr(factorial(x), factorial(x - 2 * y) * factorial(y)) * Fr(-1, 8) ** y
            L.append((co, mul({(2 * sum(t), 0): Fr(1)}, lam[tuple(x - 2 * y for x, y in zip(a, t))])))
        return add(*L)
    um, em = Fr(1, 10), Fr(1, 2); pos = True
    for par in (0, 1):
        B = [e for m in range(par, 4, 2) for e in exps(3, m)]; n = len(B)
        M = [[lp(tuple(x + y for x, y in zip(a, b))) for b in B] for a in B]
        M0 = [[m.get((0, 0), Fr(0)) for m in r] for r in M]
        bd = [[sum(abs(x) * um ** k[0] * em ** k[1] for k, x in m.items() if k != (0, 0)) for m in r] for r in M]
        w = [Fr(1000, isqrt(int(M0[i][i] * 10 ** 6))) for i in range(n)]
        pos &= pd_exact([[M0[i][j] - (sum(bd[i][l] * w[l] for l in range(n)) / w[i] if i == j else 0) for j in range(n)] for i in range(n)])
    good &= rows and energy and pos
    info("all T >= 10+2|E|: nine virial rows %s, energy row %s, position matrices positive definite on the whole range of (1/T, E/T) %s" % (rows, energy, pos))
    for E, T in ((Fr(0), Fr(10)), (Fr(-3), Fr(100)), (Fr(5), Fr(10 ** 6)), (Fr(-40), Fr(5000))):
        l = {k: sum(x * T ** (sum(k) // 2 - i[0]) * (E / T) ** i[1] for i, x in p.items()) for k, p in lam.items()}
        lin, pd, n = test_functional(H, l, [T] * 3, 3, 6, E, 3); good &= lin and pd
        info("E=%s T=%s: constraints %s, %dx%d moment matrix positive definite %s, L(p_j^2)=%s" % (E, T, lin, n, n, pd, T))
    report(4, good, "explicit sextic in d=3, K=3, k=1, L(p_j^2)=T: linear rows and positivity of the position matrices for all T >= 10+2|E| (the reduction to them is in proof.md), and full exact feasibility at 4 sampled (E,T).")

# ========== CLAIM 5 ==========
def bareiss_solve(A, b):
    """exact solution of a square integer system, None if singular"""
    n = len(A); M = [r[:] + [y] for r, y in zip(A, b)]; prev = 1
    for k in range(n):
        p = next((i for i in range(k, n) if M[i][k]), None)
        if p is None: return None
        M[k], M[p] = M[p], M[k]
        for i in range(k + 1, n):
            f = M[i][k]; g = M[k][k]
            M[i] = [0] * (k + 1) + [(g * M[i][j] - f * M[k][j]) // prev for j in range(k + 1, n + 1)]
        prev = M[k][k]
    x = [Fr(0)] * n
    for i in range(n - 1, -1, -1): x[i] = Fr(M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x
def pd_integer(A):
    """symmetric integer matrix, fraction-free elimination, True exactly when all leading principal minors are positive"""
    M = [r[:] for r in A]; n = len(M); prev = 1
    for k in range(n):
        g = M[k][k]
        if g <= 0: return False
        for i in range(k + 1, n):
            f = M[k][i]
            for j in range(i, n): M[i][j] = (g * M[i][j] - f * M[k][j]) // prev
        prev = g
    return True
def check_cert(c, eps):
    k, M = c["k"], c["M"]; n = M - 6 * k + 1; E = exps(3, M); piv = c["pivots"]; free = [j for j in range(len(E)) if j not in set(piv)]
    F = add((1, forms(k)[0]), (eps, pw(R2, 3 * k)))
    rows = [mul({e: Fr(1)}, dif(F, j)) for j in range(3) for e in exps(3, n)]
    if len(piv) != len(rows) or any(c["nu"][j] is None for j in free): return False
    den = 1
    for x in F.values(): den = den * x.denominator // gcd(den, x.denominator)
    R = [[int(r.get(e, 0) * den) for e in E] for r in rows]; nu = [None if x is None else int(x) for x in c["nu"]]
    x = bareiss_solve([[r[j] for j in piv] for r in R], [-sum(r[j] * nu[j] for j in free) for r in R])
    if x is None: return False
    for j, y in zip(piv, x): nu[j] = y
    if any(sum(a * y for a, y in zip(r, nu) if a) != 0 for r in R): return False      # nu kills grad F_eps . v exactly
    val = {e: Fr(y) for e, y in zip(E, nu)}; B = exps(3, M // 2); N = len(B); dg = [val[tuple(2 * i for i in b)] for b in B]
    if any(x <= 0 for x in dg): return False
    s = [Fr(10 ** 15, isqrt(int(x)) + 1) for x in dg]     # any positive scaling is allowed
    # after scaling the diagonal is near 10^30. A = nearest integers, error at most 1/2 each, so (true matrix) >= A - (N/2) I
    A = [[0] * N for _ in B]
    for i in range(N):
        for j in range(i, N): A[i][j] = A[j][i] = round(val[tuple(p + q for p, q in zip(B[i], B[j]))] * s[i] * s[j])
    for i in range(N): A[i][i] -= N
    return pd_integer(A)
def claim5():
    good = True; C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cert_eps.json")))
    for k, inv in ((1, 10 ** 3), (2, 10 ** 5), (3, 10 ** 8), (4, 10 ** 11)):
        cs = [c for c in C if c["k"] == k]; need = [6 * k - 1 + n for n in range(1, 2 * k, 2)]
        a = [c["M"] for c in cs] == need and all(check_cert(c, Fr(1, inv)) for c in cs)
        F = add((1, forms(k)[0]), (Fr(1, inv), pw(R2, 3 * k))); S = [mul({e: Fr(1)}, dif(F, j)) for j in range(3) for e in exps(3, 2 * k - 1)]
        b = poly_rank_mod(S, PR) == len(S); good &= a and b
        info("k=%d, eps=1/%d: functionals in degrees %s kill grad F_eps.v and are positive definite on squares %s, v -> grad F_eps.v injective %s" % (k, inv, need, a, b))
    report(5, good, "explicit potentials: eps = 10^-3, 10^-5, 10^-8, 10^-11 is admissible for k = 1, 2, 3, 4 (Lemma 8(ii)). With Theorem 1, proved in proof.md, the bound fails for these H.")
    return not check_cert([c for c in C if c["k"] == 2][0], Fr(1))

def controls(c, c5):
    a = rank_mod([[z[0] ** e[0] * z[1] ** e[1] * z[2] ** e[2] for e in exps(3, 4)] for z in ZER], PR) < 15
    f = add((1, pw(X3[0], 6)), (1, pw(X3[1], 6))); s = [mul({e: Fr(1)}, dif(f, j)) for j in range(3) for e in exps(3, 1)]
    b = poly_rank_mod(s, PR) < len(s)
    report("CONTROLS", a and b and c[0] and c[1] and c5,
           "wrong inputs are rejected: quartics through the ten zeros exist (%s), a degenerate form has syzygies (%s), a smaller mixed moment breaks positivity (%s), a wrong momentum variance breaks the constraints (%s), the certificate for k=2 fails for eps=1 (%s)" % (a, b, c[0], c[1], c5))

# MAIN
claim1(); claim2(); c = claim3(); claim4(); c5 = claim5(); controls(c, c5)
print("time %.0f s" % (time.time() - T0), file=sys.stderr)
print("ALL PASS" if all(ok_all.values()) else "SOME CHECK FAILED")
sys.exit(0 if all(ok_all.values()) else 1)
