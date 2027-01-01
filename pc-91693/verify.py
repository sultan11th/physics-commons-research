#!/usr/bin/env python3
"""Checks for: the covariance of the meandric crossing with the endpoint height difference is bounded below.

Standard library only. Exact integers and fractions everywhere. Run: python3 -I verify.py
Each CLAIM line says what the program tested. The statements for all m rest on proof.md.
"""
import itertools
import random
import sys
import time
from fractions import Fraction as Fr
from math import comb, isqrt

T0 = time.time()


# ---------------------------------------------------------------- literal definitions
def heights(x):
    h = [0]
    for s in x:
        h.append(h[-1] + s)
    return h


def comps_literal(U, V):
    """Components of the graph, straight from the definition in the problem. Both parities at once."""
    n = len(U)
    lab = list(range(n))

    def find(a):
        while lab[a] != a:
            a = lab[a]
        return a
    for W in (U, V):
        for i in range(n):
            for j in range(i + 1, n):
                if W[j] <= W[i]:
                    if W[j] == W[i] and j > i + 1:
                        a, b = find(i), find(j)
                        lab[a] = b
                    break
    return [find(a) for a in range(n)]


def records(W):
    n = len(W)
    left = [i for i in range(n) if all(W[i] < W[k] for k in range(i))]
    right = [i for i in range(n) if all(W[i] < W[k] for k in range(i + 1, n))]
    return left, right


def crossings_literal(x, y, green, wrong_side=False):
    """(A, A*) for the colouring in which vertex i is green iff i % 2 == green.
    wrong_side=True exchanges the two marks of V and serves as a negative control."""
    U, V = heights(x), heights(y)
    c = comps_literal(U, V)
    lu, ru = records(U)
    lv, rv = records(V)
    if wrong_side:
        lv, rv = rv, lv
    A = bool({c[i] for i in lu if i % 2 == green} & {c[i] for i in rv if i % 2 == green})
    B = bool({c[i] for i in ru if i % 2 != green} & {c[i] for i in lv if i % 2 != green})
    return A, B


# ---------------------------------------------------------------- structure (independent code path)
def match(x):
    """partner list on steps 1..m (0 = unmatched), list of unmatched steps, number of unmatched downs"""
    st, partner, um, L = [], [0] * (len(x) + 1), [], 0
    for s, v in enumerate(x, 1):
        if v == 1:
            st.append(s)
        elif st:
            a = st.pop()
            partner[a], partner[s] = s, a
        else:
            um.append(s)
            L += 1
    return partner, um + st, L


def comps_fast(pu, pv):
    n = len(pu)
    lab = list(range(n))

    def find(a):
        while lab[a] != a:
            lab[a] = lab[lab[a]]
            a = lab[a]
        return a
    for p in (pu, pv):
        for s in range(1, n):
            if p[s] > s:
                lab[find(s - 1)] = find(p[s])
    return [find(a) for a in range(n)]


class Structure:
    """Matched pairs of both walks. prof[l] = largest V-index touched by a green component that touches U-index <= l."""

    def __init__(self, x, y, green=0):
        self.pu, self.su, self.LU = match(x)
        self.pv, self.sv, self.LV = match(y)
        self.pU, self.pV = len(self.su), len(self.sv)
        c = comps_fast(self.pu, self.pv)
        fu, fv = [0] + self.su, [0] + self.sv
        gmax, rmin = {}, {}
        for k, i in enumerate(fv):
            if i % 2 == green:
                gmax[c[i]] = k
            else:
                rmin.setdefault(c[i], k)
        self.prof, best = [], -1
        for i in fu:
            if i % 2 == green:
                best = max(best, gmax.get(c[i], -1))
            self.prof.append(best)
        # redprof[l] = smallest V-index touched by a red component that touches U-index >= l
        best, rp = 10 ** 9, []
        for i in reversed(fu):
            if i % 2 != green:
                best = min(best, rmin.get(c[i], 10 ** 9))
            rp.append(best)
        self.redprof = rp[::-1]

    def A(self, l, k):
        return self.prof[l] >= k

    def Astar(self, l, k):
        return self.redprof[l] <= k

    def countA(self):
        return sum(t + 1 for t in self.prof)


def all_walks(m):
    return list(itertools.product((1, -1), repeat=m))


def first_argmin(U):
    return U.index(min(U))


def cut_check(x, y, t, st=None):
    """Both inequalities of the cut lemma at time t >= 1 (blocks [0,t-1] and [t,m]). Returns (ok, F1, F2, LV1, RV2)."""
    st = st or Structure(x, y)
    N = st.countA()
    PQ = (st.pU + 1) * (st.pV + 1)
    b1 = Structure(x[:t - 1], y[:t - 1], 0)
    b2 = Structure(x[t:], y[t:], t % 2)
    F1 = max([l + 1 for l in range(b1.pU + 1) if b1.Astar(l, b1.LV)], default=0)
    F2 = max([r + 1 for r in range(b2.pU + 1) if b2.A(b2.pU - r, b2.LV)], default=0)
    ok = (PQ - N >= F1 * (st.pV - st.LV + 1)) and (N >= F2 * (st.LV + 1))
    return ok, F1, F2, b1, b2


# ================================================================ claim 2, 3, 4 (exhaustive part)
def exhaustive(mmax):
    dual = resign = mono = half = cov = cut = psi = True
    side_fail = cut_fail = False
    aval, EPsi, npairs, ncuts = {}, {}, 0, 0
    for m in range(0, mmax + 1):
        W = all_walks(m)
        groups, tot, psi_sum, psi_cut = {}, 0, Fr(0), Fr(0)
        bypq = {}
        for x in W:
            for y in W:
                npairs += 1
                A, B = crossings_literal(x, y, 0)
                A1, B1 = crossings_literal(x, y, 1)
                dual &= (A != B) and (A1 != B1)
                if m <= 5:
                    Aw, Bw = crossings_literal(x, y, 0, wrong_side=True)
                    side_fail |= (Aw == Bw)
                st = Structure(x, y)
                st1 = Structure(x, y, 1)
                resign &= st.A(st.LU, st.LV) == A and st.Astar(st.LU, st.LV) == B
                resign &= st1.A(st1.LU, st1.LV) == A1 and st1.Astar(st1.LU, st1.LV) == B1
                key = (tuple(st.pu), tuple(st.pv), tuple(st.su), tuple(st.sv))
                groups.setdefault(key, []).append((st.LU, st.LV, A, sum(y) - sum(x)))
                d = sum(y) - sum(x)
                tot += d if A else 0
                q = bypq.setdefault((st.pU, st.pV), [0, 0, 0, 0])
                q[0] += A
                q[1] += 1
                q[2] += B * (st.LU + 1) * (st.LV + 1)
                q[3] += A * (st.pU - st.LU + 1) * (st.pV - st.LV + 1)
                if m % 2 == 1:
                    P, Q = st.pU + 1, st.pV + 1
                    N = st.countA()
                    Psi = Fr(min(P, Q) * N * (P * Q - N), (P * Q) ** 2)
                    psi_sum += Psi
                    t = first_argmin(heights(x))
                    if t >= 2 and t % 2 == 0:
                        ok, F1, F2, b1, b2 = cut_check(x, y, t, st)
                        cut &= ok
                        ncuts += 1
                        P1, P2, Q1, Q2 = b1.pU + 1, b2.pU + 1, b1.pV + 1, b2.pV + 1
                        cut &= (P == P1 + P2) and (Q <= Q1 + Q2) and b1.LU == b1.pU and b2.LU == 0
                        low = Fr(F1 * F2 * (b1.LV + 1) * (b2.pV - b2.LV + 1), P * Q * (P + Q))
                        psi &= Psi >= low
                        psi_cut += low
                    if m == 7:
                        cut_fail |= any(not cut_check(x, y, t2, st)[0] for t2 in (2, 4, 6) if t2 != t)
        for (pu, pv, su, sv), rows in groups.items():
            p, q = len(su), len(sv)
            table = {(l, k): A for l, k, A, _ in rows}
            resign &= len(rows) == (p + 1) * (q + 1) == len(table)
            for (l, k), A in table.items():
                mono &= (l == 0 or table[l - 1, k] <= A) and (k == 0 or table[l, k - 1] >= A)
            if m == 0:
                continue
            tot_d = sum(d for *_, d in rows)
            s1 = sum(d for *_, A, d in rows if A)
            K, N = len(rows), sum(A for *_, A, _ in rows)
            c = Fr(s1, K) - Fr(N, K) * Fr(tot_d, K)
            var_l = sum(Fr(n, p + 1) * (1 - Fr(n, p + 1)) for n in
                        (sum(table[l, k] for l in range(p + 1)) for k in range(q + 1))) / (q + 1)
            var_k = sum(Fr(n, q + 1) * (1 - Fr(n, q + 1)) for n in
                        (sum(table[l, k] for k in range(q + 1)) for l in range(p + 1))) / (p + 1)
            cov &= tot_d == 0 and c == (p + 1) * var_l + (q + 1) * var_k
            cov &= c >= min(p + 1, q + 1) * Fr(N, K) * (1 - Fr(N, K))
        if m % 2 == 1:
            half &= all(2 * v[0] == v[1] for v in bypq.values())
            psi &= all(min(v[2], v[3]) >= ETA * (p + 1) * (q + 1) * v[1] for (p, q), v in bypq.items())
            aval[m] = Fr(tot, 4 ** m)            # a_n * sqrt(m), since E[V_m - U_m] = 0
            EPsi[m] = (psi_sum / 4 ** m, psi_cut / 4 ** m)
            cov &= aval[m] >= EPsi[m][0] >= 0
    return dict(dual=dual, resign=resign, mono=mono, half=half, cov=cov, cut=cut, psi=psi,
                side_fail=side_fail, cut_fail=cut_fail, aval=aval, EPsi=EPsi, npairs=npairs, ncuts=ncuts)


# ================================================================ random large instances
def random_large(seed, sizes):
    rng = random.Random(seed)
    ok, cuts, n = True, 0, 0
    for m, reps in sizes:
        for _ in range(reps):
            x = [rng.choice((1, -1)) for _ in range(m)]
            y = [rng.choice((1, -1)) for _ in range(m)]
            st = Structure(x, y)
            n += 1
            ok &= all(st.A(l, k) != st.Astar(l, k) for l in range(st.pU + 1) for k in range(st.pV + 1))
            t = first_argmin(heights(x))
            if t >= 2 and t % 2 == 0:
                cuts += 1
                ok &= cut_check(x, y, t, st)[0]
    return ok, n, cuts


# ================================================================ constants
def ln_bounds(q, terms=60):
    """lower and upper rational bounds for ln(q), q > 1, from ln q = 2 artanh((q-1)/(q+1))"""
    z = (q - 1) / (q + 1)
    s = sum(z ** (2 * k + 1) / (2 * k + 1) for k in range(terms))
    tail = z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return 2 * s, 2 * (s + tail)


def sqrt_up(q, D=10 ** 20):
    r = isqrt(q.numerator * D * D // q.denominator) + 1
    assert Fr(r, D) ** 2 >= q
    return Fr(r, D)


PI_LO = Fr(314159265358979323846, 10 ** 20)      # lower bound of pi
PI_HI = PI_LO + Fr(1, 10 ** 20)


def pi_check():
    """Machin's formula with alternating tails"""
    def atan_inv(k):
        s, n = Fr(0), 30
        for j in range(n):
            s += Fr((-1) ** j, (2 * j + 1) * k ** (2 * j + 1))
        e = Fr(1, (2 * n + 1) * k ** (2 * n + 1))
        return s - e, s + e
    a, b = atan_inv(5), atan_inv(239)
    return PI_LO <= 16 * a[0] - 4 * b[1] and 16 * a[1] - 4 * b[0] <= PI_HI


ETA = Fr(379, 10 ** 4)
PHI = Fr(1261, 100)
C_INF = Fr(9, 10 ** 6)
C_ALL = Fr(6, 10 ** 6)


def eta_lower(lam):
    """lower bound of lam/2 - (3/4) lam^2 - (1/2) lam^2 ln(1/lam), a lower bound of eta for every lam in (0,1)"""
    return lam / 2 - Fr(3, 4) * lam ** 2 - lam ** 2 / 2 * ln_bounds(1 / lam)[1]


def eta_upper():
    """upper bound of the maximum over lam: the function is concave with derivative 1/2 - lam - lam ln(1/lam)"""
    lo, hi = Fr(18, 100), Fr(19, 100)
    # derivative positive at lo and negative at hi, |derivative| <= 1/2 on [lo, hi], so max <= value(lo) + (hi-lo)/2 ...
    for _ in range(40):
        mid = (lo + hi) / 2
        mid = Fr(round(mid * 10 ** 15), 10 ** 15)
        l, u = ln_bounds(1 / mid)
        if Fr(1, 2) - mid - mid * u > 0:
            lo = mid
        elif Fr(1, 2) - mid - mid * l < 0:
            hi = mid
        else:
            break
    v = lo / 2 - Fr(3, 4) * lo ** 2 - lo ** 2 / 2 * ln_bounds(1 / lo)[0]
    return v + (hi - lo) / 2


def p_law(s):
    """law of p (number of unmatched steps) for a walk with s steps, by exact counting of matchings"""
    law = {}
    for k in range(s % 2, s + 1, 2):
        j = (s - k) // 2
        law[k] = Fr((k + 1) * (comb(s, j) - (comb(s, j - 1) if j else 0)), 2 ** s)
    return law


def constants(nmax):
    ok = pi_check()
    eta = eta_lower(Fr(3, 16))
    ok &= eta >= ETA
    phi = 18 * sqrt_up(1 / PI_LO) + sqrt_up(Fr(6))
    ok &= phi <= PHI
    c = ETA ** 2 / (12 * PHI)
    ok &= c >= C_INF and C_INF * Fr(3, 4) >= C_ALL
    # laws of p against enumeration, and the two moment identities
    for s in range(0, 9):
        cnt = {}
        for x in all_walks(s):
            k = len(match(x)[1])
            cnt[k] = cnt.get(k, 0) + 1
        ok &= all(Fr(v, 2 ** s) == p_law(s)[k] for k, v in cnt.items())
    mom = {}
    for s in range(0, 2 * nmax):
        law = p_law(s)
        h = Fr(comb(s, s // 2), 2 ** s)
        e1 = sum((k + 1) * v for k, v in law.items())
        e2 = sum((k + 1) ** 2 * v for k, v in law.items())
        em = sum(v / (k + 1) for k, v in law.items())
        ok &= sum(law.values()) == 1 and em == h and e2 == 3 * s + 1
        if s % 2 == 1:
            ok &= h * h <= 2 / (PI_HI * (s + 1))
        mom[s] = (e1, e2, em)
    # D_k <= 12.61 sqrt(2n) / g_k with g_k = sqrt(k(n-k))/n
    for n in range(2, nmax + 1):
        for k in range(1, n):
            a, b = mom[2 * k - 1], mom[2 * (n - k) - 1]
            D = (a[1] + b[1] + 2 * a[0] * b[0]) * (a[2] + b[2]) + (a[0] + b[0]) * (2 + a[0] * b[2] + b[0] * a[2])
            ok &= D * D * Fr(k * (n - k), n * n) <= PHI ** 2 * 2 * n
    return ok, eta, phi, c


def chain_small(ex):
    """the lower bound of E Psi for m = 3, 5, 7, 9, every link exact: E Psi >= cut sum >= (eta^2/2) sum E[Y] """
    ok = True
    for m in (3, 5, 7, 9):
        if m not in ex["EPsi"]:
            continue
        s = Fr(0)
        for t in range(2, m, 2):
            l1, l2 = p_law(t - 1), p_law(m - t)
            for (a, pa), (b, pb), (c, pc), (d, pd) in itertools.product(l1.items(), l2.items(), l1.items(), l2.items()):
                P, Q = a + b + 2, c + d + 2
                s += pa * pb * pc * pd * Fr((c + 1) * (d + 1), P * Q * (P + Q))
        ok &= ex["EPsi"][m][0] >= ex["EPsi"][m][1] >= ETA ** 2 / 2 * s > 0
    return ok


# ================================================================ claim 5: the dynamics
def strands(pu, pv):
    """component label of each step in the graph of matched pairs, and the set of labels of cycles"""
    m = len(pu) - 1
    lab = list(range(m + 1))

    def find(a):
        while lab[a] != a:
            a = lab[a]
        return a
    for p in (pu, pv):
        for s in range(1, m + 1):
            if p[s] > s:
                lab[find(s)] = find(p[s])
    lb = [find(a) for a in range(m + 1)]
    open_ = {lb[s] for s in range(1, m + 1) if pu[s] == 0 or pv[s] == 0}
    return lb, open_


def dynamics(m, tmax, printed=False):
    """printed=False: the chain of the problem on walks with m steps (one idle move, m-1 swaps, last step negated).
    printed=True: the chain of Wei's Section 4 on walks with N = m+1 steps (N-1 swaps, last step negated, no idle move).
    The crossing is always that of the box [0, m], so for the printed chain it is a function of the first m steps."""
    box = m
    if printed:
        m = m + 1
    idle = 0 if printed else 1
    W = all_walks(m)
    idx = {w: i for i, w in enumerate(W)}
    K = len(W)
    Aev = [[False] * K for _ in range(K)]
    st = {}
    for i, x in enumerate(W):
        for j, y in enumerate(W):
            s = Structure(x[:box], y[:box])
            Aev[i][j] = s.A(s.LU, s.LV)
    moves = []
    for jj in range(1, m + 1):
        mv = []
        for w in W:
            z = list(w)
            if jj < m:
                z[jj - 1], z[jj] = z[jj], z[jj - 1]
            else:
                z[-1] = -z[-1]
            mv.append(idx[tuple(z)])
        moves.append(mv)
    lemma, changed, naive = True, 0, False
    for jj in range(1, 1 if printed else m):
        for i, x in enumerate(W):
            if x[jj - 1] == -1 and x[jj] == 1:      # valley of U at vertex jj
                i2 = moves[jj - 1][i]
                pu = match(x)[0]
                for j, y in enumerate(W):
                    if Aev[i][j] != Aev[i2][j]:
                        changed += 1
                        lb, op = strands(pu, match(y)[0])
                        lemma &= lb[jj] != lb[jj + 1] and lb[jj] in op and lb[jj + 1] in op
                        lb2, op2 = strands(match(W[i2])[0], match(y)[0])
                        naive |= lb2[jj] == lb2[jj + 1]
    # exact iteration of P. Vectors are integers, scaled by (2(m+1)) at each step.
    f = [[1 if Aev[i][j] else -1 for j in range(K)] for i in range(K)]      # 2f
    den = 2 * (m + idle)

    def step(g):
        out = [[2 * idle * v for v in row] for row in g]
        for mv in moves:
            for i in range(K):
                gi, gm, o = g[i], g[mv[i]], out[i]
                for j in range(K):
                    o[j] += gm[j] + gi[mv[j]]
        return out
    ends = [sum(w) for w in W]
    corr, cs, ip = [], [], []
    g = f
    h = ends[:]                                     # E[U_m(t) | U(0)], scaled the same way
    N = K * K
    for t in range(tmax + 1):
        D = den ** t
        corr.append(Fr(sum(a * b for r, q in zip(g, f) for a, b in zip(r, q)), 4 * N * D))
        ip.append(Fr(sum(g[i][j] * (ends[j] - ends[i]) for i in range(K) for j in range(K)), 2 * N * D))
        cs.append(Fr(sum(a * b for a, b in zip(h, ends)), K * m * D))
        g = step(g)
        h = [(2 * idle + m) * h[i] + sum(h[mv[i]] for mv in moves) for i in range(K)]
    ok = lemma and (printed or changed > 0)
    eps = Fr(1, 2) - 2 * corr[1]                    # P(A_0 differs from A_1)
    a2m = ip[0]                                     # a_n * sqrt(box), also for the printed chain
    ok &= all(cs[t + 1] <= cs[t] and cs[t] >= 0 for t in range(tmax))
    for s in range(0, tmax // 2 + 1):
        # <P^s f, S>^2 <= 2 ||P^s f||^2 with S scaled by sqrt(m), and <P^s f,S> >= a_n - sqrt(1-c_n(s))
        ok &= ip[s] ** 2 <= 2 * m * corr[2 * s]
        gap = a2m - ip[s]
        ok &= gap <= 0 or gap ** 2 <= m * (1 - cs[s])
    for t in range(1, tmax, 2):
        ok &= corr[t] >= corr[t + 1] - eps
    return ok, eps, changed, naive, a2m


def main():
    print("meandric crossing against endpoint heights: checks")
    ex = exhaustive(9)
    print(f"  pairs of walks enumerated: {ex['npairs']}, cuts at an even first minimum: {ex['ncuts']}")
    print("  exact a_n*sqrt(m):", ", ".join(f"m={m}: {v}" for m, v in ex["aval"].items()), f"[{time.time()-T0:.0f}s]")
    print("  exact E Psi      :", ", ".join(f"m={m}: {float(v[0]):.4f}" for m, v in ex["EPsi"].items()))
    okc, eta, phi, c = constants(40)
    print(f"  eta lower bound {float(eta):.6f} (used 0.0379), Phi(1/2) upper bound {float(phi):.5f} (used 12.61), "
          f"eta^2/(12*12.61) = {float(c):.4e} (used 9e-6)")
    okr, nr, cuts = random_large(20270101, [(51, 300), (301, 150), (2001, 40)])
    print(f"  random pairs of walks tested: {nr}, with a cut at an even first minimum: {cuts} [{time.time()-T0:.0f}s]")
    a_ok = all(v > 0 and v * v >= (C_INF * (1 - Fr(4, (m + 1) ** 2))) ** 2 * m and v * v >= C_ALL ** 2 * m
               for m, v in ex["aval"].items())
    a_ok &= ex["aval"][1] == Fr(1, 2) and ex["aval"][3] == Fr(3, 4)
    dyn = {m: dynamics(m, 8) for m in (3, 5, 7)}
    dyp = {m: dynamics(m, 8, printed=True) for m in (3, 5)}
    for m, d in dyp.items():
        print(f"  dynamics as printed in the paper, box m={m}, walks with {m+1} steps: P(A_0 differs from A_1) = {d[1]}")
    for m, d in dyn.items():
        print(f"  dynamics m={m}: P(A_0 differs from A_1) = {d[1]}, pairs (valley, change) tested: {d[2]}")

    claims = {
        1: (okc and a_ok and chain_small(ex),
            "constants 0.0379, 12.61, 9e-6, 6e-6 certified in exact arithmetic, D_k bound for n<=40, "
            "theorem compared with exact a_n for m=1,3,5,7,9 (all n: proof.md)"),
        2: (ex["dual"] and ex["resign"] and ex["half"] and okr,
            "duality and uniform re-signing for all pairs with m<=9 in both colourings, probability 1/2 given (p_U,p_V) "
            "for odd m<=9, duality on random pairs up to m=2001 (all m: proof.md)"),
        3: (ex["mono"] and ex["cov"],
            "monotonicity, covariance identity and covariance inequality for every structure with m<=9 (all m: proof.md)"),
        4: (ex["cut"] and ex["psi"] and okr,
            "cut inequalities at every even first minimum and the 0.0379 moment bound for odd m<=9, cut inequalities on random pairs up to m=2001 (all m: proof.md)"),
        5: (all(d[0] and d[4] == ex["aval"][m] for dd in (dyn, dyp) for m, d in dd.items()),
            "swap lemma for all pairs with m=3,5,7, and the spectral inequalities up to time 8, for the chain of the problem with "
            "m=3,5,7 and for the chain printed in Wei's paper with boxes m=3,5 "
            "(the limit statement: proof.md and the cited uniqueness theorem)"),
    }
    ctrl = {
        "exchanging the two marks of V breaks the duality": ex["side_fail"],
        "cutting at an even time that is not the first minimum violates the cut inequalities for some pair": ex["cut_fail"],
        "eta >= 0.0380 is refuted": eta_upper() < Fr(380, 10 ** 4),
        "the opposite sign convention gives a negative covariance": -ex["aval"][7] < 0,
        "the swap lemma is false for the peak configuration": dyn[5][3],
    }
    good = True
    for k, (ok, txt) in claims.items():
        print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'} ({txt})")
        good &= bool(ok)
    for txt, ok in ctrl.items():
        print(f"NEGATIVE CONTROL: {'behaves as expected' if ok else 'UNEXPECTED'} ({txt})")
        good &= bool(ok)
    print(f"time {time.time()-T0:.0f} s")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
