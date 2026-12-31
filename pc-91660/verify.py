#!/usr/bin/env python3
"""Checks for: activated random walk on the comb, spine against interval, small sleep rates.

Run: python3 -I verify.py      (needs mpmath, everything else is the standard library)

All laws are computed exactly in rational arithmetic, by solving the finite absorbing
Markov chain of a legal toppling strategy. The solver knows nothing about the lemmas.
The theorem itself is proved in proof.md for all n. This program tests the lemmas on
finite graphs and checks the closing constants.
"""
import sys, time, itertools, random
from fractions import Fraction as F
from mpmath import iv, mp
iv.dps = 50
mp.dps = 50
T0 = time.time()
SINK = -1


# ---------- graphs: adjacency lists, SINK = -1 ----------
def interval(n):
    return [[v - 1 if v > 0 else SINK, v + 1 if v < n - 1 else SINK] for v in range(n)]


def comb(n):      # spine 0..n-1, tooth of i is n+i
    return [a + [n + i] for i, a in enumerate(interval(n))] + [[i] for i in range(n)]


def random_graph(m, rng):
    adj = [[] for _ in range(m)]
    for v in range(1, m):
        u = rng.randrange(v)
        adj[u].append(v)
        adj[v].append(u)
    for _ in range(2):
        u, v = rng.sample(range(m), 2)
        if v not in adj[u]:
            adj[u].append(v)
            adj[v].append(u)
    for v in rng.sample(range(m), rng.randint(1, 2)):
        adj[v].append(SINK)
    return adj


# ---------- exact final law from one active particle per site ----------
def solve_sparse(rows, order):
    """rows[i] = {j: p} transitions of transient states, absorbing targets are ('f', w).
    Eliminates states in the given order, returns the absorption law from the last one."""
    pred = {i: set() for i in rows}
    for i, r in rows.items():
        for j in r:
            if j in pred:
                pred[j].add(i)
    for k in order[:-1]:
        r = rows.pop(k)
        loop = r.pop(k, F(0))
        if loop:
            c = 1 / (1 - loop)
            for j in r:
                r[j] *= c
        for i in pred.pop(k):
            if i == k or i not in rows:
                continue
            ri = rows[i]
            c = ri.pop(k)
            for j, p in r.items():
                ri[j] = ri.get(j, 0) + c * p
                if j in pred:
                    pred[j].add(i)
        for j in r:
            if j in pred:
                pred[j].discard(k)
    r = rows[order[-1]]
    loop = r.pop(order[-1], F(0))
    return {j[1]: p / (1 - loop) for j, p in r.items()}


def law(adj, lam):
    m = len(adj)
    s = lam / (1 + lam)
    start = (1,) * m
    rows, todo, seen = {}, [start], {start}
    while todo:
        t = todo.pop()
        v = max(range(m), key=lambda x: t[x])     # -1 codes a sleeper
        r = {}

        def add(u, p):
            u = tuple(u)
            if max(u) <= 0:
                key = ('f', tuple(-x for x in u))
            else:
                key = u
                if u not in seen:
                    seen.add(u)
                    todo.append(u)
            r[key] = r.get(key, F(0)) + p
        move = F(1)
        if t[v] == 1:
            u = list(t)
            u[v] = -1
            add(u, s)
            move = 1 - s
        for w in adj[v]:
            u = list(t)
            u[v] -= 1
            if w != SINK:
                u[w] = abs(u[w]) + 1
            add(u, move / len(adj[v]))
        rows[t] = r
    # eliminate states with many particles first, the start state last
    order = sorted((x for x in rows if x != start), key=lambda x: (-sum(map(abs, x)), x)) + [start]
    P = solve_sparse(rows, order)
    assert sum(P.values()) == 1
    return P


CACHE = {}


def LAW(kind, n, lam):
    k = (kind, n, lam)
    if k not in CACHE:
        CACHE[k] = law({'comb': comb, 'int': interval}[kind](n), lam)
    return CACHE[k]


def mean(P, f=sum):
    return sum(p * f(w) for w, p in P.items())


def phi(lam):
    return lam * (4 + 3 * lam) / (2 * (1 + lam))


def dirichlet(adj, y, target, kill=F(0)):
    """Expected visits to y from y for the walk killed at target, at the sinks, and with
    chance kill at every step. With kill = 0 this is deg(y) R_eff(y <-> target and sinks)."""
    keep = [v for v in range(len(adj)) if v not in target]
    pos = {v: i for i, v in enumerate(keep)}
    A = []
    for v in keep:
        r = [F(0)] * (len(keep) + 1)
        r[pos[v]] += 1
        for u in adj[v]:
            if u in pos:
                r[pos[u]] -= (1 - kill) / len(adj[v])
        r[-1] = F(int(v == y))
        A.append(r)
    N = len(keep)
    for c in range(N):
        piv = next(i for i in range(c, N) if A[i][c] != 0)
        A[c], A[piv] = A[piv], A[c]
        A[c] = [x / A[c][c] for x in A[c]]
        for i in range(N):
            if i != c and A[i][c] != 0:
                g = A[i][c]
                A[i] = [a - g * b for a, b in zip(A[i], A[c])]
    return A[pos[y]][-1]


OK = True


def claim(k, ok, text):
    global OK
    OK &= bool(ok)
    print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'} {text}  [{time.time() - T0:.0f} s]", flush=True)


def control(ok, text):
    global OK
    OK &= bool(ok)
    print(f"  control {'rejected as it must be' if ok else 'NOT REJECTED'}: {text}", flush=True)


LAMS = [F(1, 1000), F(1, 100), F(1, 10), F(1), F(3)]
COMBS = [(1, l) for l in LAMS] + [(2, l) for l in LAMS] + [(3, F(1, 1000)), (3, F(1, 100)), (3, F(1, 2))]

# ---------- claim 1: closing arithmetic of the theorem ----------
e = iv.exp(1)
ok1 = F(105, 100) ** 58 > 6 * F(2719, 1000) and e.b < iv.mpf(2719) / 1000
ok1 &= F(2) / (F(4, 3) + F(2, 300)) ** 2 > F(105, 100) ** 2          # K = 100
for l in LAMS + [F(k, 997) for k in range(1, 60)]:
    s = l / (1 + l)
    p = s * (1 + (1 - s) / 3) / (1 - (1 - s) ** 2 / 3)               # sleep in the column
    ok1 &= p / (1 - p) == phi(l) and 3 * l / 2 < phi(l) < 2 * l
q1 = 1 - 2 / (e + 1 / e)                                              # lower density constant
ok1 &= (q1 / (1 + q1)).a > (iv.mpf(1) / 6 * (iv.sqrt(2) / (1 - iv.mpf(1) / 1200) + iv.mpf(1) / 10)).b
ok1 &= F(105, 100) ** 58 > F(169, 10) and F(169, 60) > F(2719, 1000)            # digits printed in proof.md
ok1 &= F(2) / F(134, 100) ** 2 > F(10553, 10000) ** 2 and (q1 / (1 + q1)).a > (iv.mpf(2602) / 10000).b
ok1 &= (iv.sqrt(2) / (1 - iv.mpf(1) / 1200) + iv.mpf(1) / 10).b < (iv.mpf(15155) / 10000).a
ok1 &= F(2602, 15155) * F(1, 1) > F(1, 6) * F(1, 1)


def gain(k, K=100):                 # the factor after f in section 7 of proof.md at lam = 10^(-k)
    l = iv.mpf(10) ** (-k)
    a = -iv.log(4 * l * (1 + 6 * K * (K + 1)))
    r = iv.mpf(1) / 3 + 2 * (1 + l) / (3 * K * (1 - 2 * K * K * l))
    return iv.sqrt(iv.mpf(3) / 2 + 1 / (2 * (1 + l))) * (1 - 12 * iv.sqrt(48) / a) / (1 + r), a


g0, a0 = gain(7100)
ok1 &= g0.a > (iv.mpf(105001) / 100000).b and a0.a > 16335
ok1 &= 2 ** 57 < 145 * 10 ** 15 and 2 ** 57 < 10 ** 18                         # 2^57 x_0 <= lam_0
claim(1, ok1, "closing arithmetic: 1.05^58 > 6e, gain > 1.05001 at lam_0 = 10^-7100, formula of phi, constant 1/6. "
      "The theorem itself rests on proof.md, not on this line.")
control(not F(105, 100) ** 57 > F(1631, 100) * F(105, 100), "57 steps of gain 1.05 with one step of slack do not reach 6e")
control(gain(7000)[0].b < (iv.mpf(105) / 100).a, "the larger threshold 10^-7000 does not give the gain 1.05")

# ---------- claim 2: column reduction ----------
ok2 = True
for n, l in COMBS:
    a, b = mean(LAW('comb', n, l)), mean(LAW('int', n, phi(l)))
    ok2 &= a >= b
    print(f"  n={n} lam={l}: E(T+B)={float(a):.6f} E I(phi)={float(b):.6f}")
claim(2, ok2, f"E(T_n+B_n)(lam) >= E I_n(phi(lam)) exactly in {len(COMBS)} cases with n <= 3.")
bad = [(n, l) for n, l in COMBS if mean(LAW('comb', n, l)) < mean(LAW('int', n, 4 * l))]
control(bad, f"the same with 4 lam in place of phi(lam) fails in {len(bad)} cases")

# ---------- claim 3: resistance product bound ----------
rng = random.Random(5)
tests = [(comb(2), l, LAW('comb', 2, l)) for l in LAMS]
tests += [(interval(4), l, LAW('int', 4, l)) for l in (F(1, 1000), F(1, 10), F(2))]
for _ in range(12):
    g = random_graph(4, rng)
    l = rng.choice(LAMS)
    tests.append((g, l, law(g, l)))
ok3, worst, cnt = True, F(0), 0
for g, l, P in tests:
    R = {}
    for w, p in P.items():
        S = [v for v in range(len(g)) if w[v]]
        for o in itertools.permutations(S):
            b, prev = F(1), ()
            for y in o:
                if (y, prev) not in R:
                    R[y, prev] = dirichlet(g, y, prev)
                b *= l * R[y, prev]
                prev = (y,)
            ok3 &= p <= b
            cnt += 1
            if S:
                worst = max(worst, p / b)
ok3b, worstb = True, F(0)
for n, l in COMBS:                 # comb form: weight lam for a pair, 6 lam g for a column gap g
    for w, p in LAW('comb', n, l).items():
        b, last = F(1), 0
        for c in sorted(v % n + 1 for v in range(2 * n) if w[v]):
            b *= l if c == last else 6 * l * (c - last)
            last = c
        ok3b &= p <= b
claim(3, ok3 and ok3b, f"P(final=w) <= prod lam deg(y_j) R_eff(y_j <-> y_(j-1), sinks): {cnt} pairs (w, order) on "
      f"{len(tests)} graphs, largest ratio {float(worst):.4f}, and the comb form on {len(COMBS)} combs.")
control(worst > F(9, 10), "the bound multiplied by 0.9 fails")

# ---------- claim 4: a lone tooth against its spine site ----------
ok4, tight, cnt = True, F(0), 0
for n, l in COMBS:
    P, g, s = LAW('comb', n, l), comb(n), l / (1 + l)
    for w, p in P.items():
        for i in range(n):
            if w[n + i] and not w[i]:
                rest = tuple(v for v in range(2 * n) if w[v] and v != n + i)
                u = list(w)
                u[n + i], u[i] = 0, 1
                G = dirichlet(g, i, rest, s)
                c = (1 + l) / G + (1 - s) / 3
                ok4 &= p <= c * P[tuple(u)] and c <= 1 + l
                tight = max(tight, p / P[tuple(u)])
                cnt += 1
for K in (2, 5, 20):                # visits to b before the spine distance K: 3K/2
    ok4 &= dirichlet(comb(2 * K - 1), K - 1, ()) == F(3 * K, 2)
for K in (1, 2, 3, 6):             # estimate (2) of proof.md for the killed walk, s = lam/(1+lam)
    for l in (F(1, 10000), F(1, 500), F(1, 100)):
        ok4 &= dirichlet(comb(2 * K - 1), K - 1, (), l / (1 + l)) >= F(3 * K, 2) * (1 - 2 * K * K * l)
claim(4, ok4, f"P(w'+tooth) <= ((1+lam)/G+(1-s)/3) P(w'+spine) <= (1+lam) P(w'+spine) in {cnt} cases, "
      "deg R = 3K/2 for K = 2, 5, 20, and estimate (2) in 12 cases.")
control(tight > 1, "the bound P(w'+tooth) <= P(w'+spine) fails")

# ---------- claim 5: a priori estimates in finite volume ----------
ok5, cnt, ctrl = True, 0, False
for n in (1, 2, 3, 4, 5):
    for l in LAMS:
        P = LAW('int', n, l)
        for r in range(1, n + 1):
            a, b = F(1), 1 + l        # Chebyshev T_0, T_1 at 1+lam
            for _ in range(r - 1):
                a, b = b, 2 * (1 + l) * b - a
            q = 1 - 1 / b
            for x in range(r - 1, n - r + 1):
                occ = sum(p for w, p in P.items() if any(w[x - r + 1:x + r]))
                ok5 &= occ >= q / (1 + q)
                ctrl |= occ < 2 * q
                cnt += 1
        L = iv.mpf(l.numerator) / l.denominator
        lhs = sum(iv.exp(2 * sum(w)) * p.numerator / p.denominator for w, p in P.items())
        ok5 &= lhs.b <= (2 * iv.exp(2 * e * iv.sqrt(L) * n)).a
for n, l in COMBS:                    # small gaps on the comb, K = 1
    if 52 * l < 1:
        ea = 1 / (52 * l)
        lhs = F(0)
        for w, p in LAW('comb', n, l).items():
            c = sorted(v % n for v in range(2 * n) if w[v])
            lhs += p * ea ** sum(1 for x, y in zip(c, c[1:]) if y - x <= 1)
        L = iv.mpf(l.numerator) / l.denominator
        ok5 &= (iv.mpf(lhs.numerator) / lhs.denominator).b <= (2 * iv.exp(iv.sqrt(48 * L) * n)).a
claim(5, ok5, f"P(block not empty) >= q/(1+q) for {cnt} blocks in intervals n <= 5, and the exponential moment "
      "bounds of the number of sleepers and of small gaps.")
control(ctrl, "the bound P(block not empty) >= 2q fails")

print("ALL PASS" if OK else "SOME CHECK FAILED")
sys.exit(0 if OK else 1)
