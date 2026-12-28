#!/usr/bin/env python3
"""Checker for: star thermometers maximise the first excited multiplicity.
Run: python3 -I verify.py   (Python 3 with numpy and mpmath, one core, under a minute)

The theorems for all N rest on the written proof in proof.md. This program tests them:
exhaustively for small N, exactly on constructed and random Hamiltonians for larger N.
All counting uses integers. Energies come directly from h and J, not from cuts, in claims 2, 3 and 4.
"""
import itertools, random, sys, time
from fractions import Fraction as Fr
import numpy as np
from mpmath import iv, mp

T0 = time.time()
RNG = random.Random(20261227)
RESULT = {}

def bound(N):
    return 2 ** (N - 1) + N - 1

def say(*a):
    print(*a, flush=True)

# ---------------------------------------------------------------- cuts of {0..n-1}, stored as the side without vertex n-1
def canon(S, n):
    full = (1 << n) - 1
    return full ^ S if (S >> (n - 1)) & 1 else S

def crossing(S, U, n):
    full = (1 << n) - 1
    return bool(S & U) and bool(S & ~U) and bool(U & ~S) and bool(full & ~(S | U))

def star_family(n, a, b):
    out = set()
    for S in range(1, 1 << (n - 1)):
        if ((S >> a) ^ (S >> b)) & 1:
            out.add(S)
    for x in range(n):
        out.add(canon(1 << x, n))
    return frozenset(out)

def forbidden_triples(n):
    """all {cut(P1+P2), cut(P1+P3), cut(P2+P3)} over partitions into four nonempty parts, by direct colouring"""
    out = set()
    for col in itertools.product(range(4), repeat=n):
        if len(set(col)) == 4:
            P = [sum(1 << v for v in range(n) if col[v] == c) for c in range(4)]
            out.add(tuple(sorted(canon(P[x] | P[y], n) for x, y in ((0, 1), (0, 2), (1, 2)))))
    return sorted(out)

def hitting_sets(triples, size):
    """all sets of at most `size` cuts that meet every triple and are produced by branching.
    Every hitting set of at most `size` cuts contains one of the listed sets."""
    out = []
    masks = [(t, (1 << t[0]) | (1 << t[1]) | (1 << t[2])) for t in triples]
    def rec(H, banned, left, start):
        for idx in range(start, len(masks)):
            t, m = masks[idx]
            if not m & H:
                if left == 0:
                    return
                b = banned
                for x in t:
                    if not (b >> x) & 1:
                        rec(H | (1 << x), b, left - 1, idx + 1)
                        b |= 1 << x
                return
        out.append(H)
    rec(0, 0, size, 0)
    return out

def greedy_family(n, order):
    F, bad = [], set()
    for S in order:
        if S in bad:
            continue
        for U in F:
            if crossing(S, U, n):
                bad.add(canon(S ^ U, n))
        F.append(S)
    return F

def claim1():
    ok = True
    for n in range(3, 7):
        tr = forbidden_triples(n)
        total, g = 2 ** (n - 1) - 1, 2 ** (n - 2) + n - 2
        m = total - g
        smaller = hitting_sets(tr, m - 1) if m > 0 else []
        fams = {frozenset(S for S in range(1, 2 ** (n - 1)) if not (H >> S) & 1) for H in hitting_sets(tr, m)}
        stars = {star_family(n, a, b) for a, b in itertools.combinations(range(n), 2)}
        good = not smaller and fams == stars and all(len(f) == g for f in fams)
        ok &= good
        say(f"  n={n}: {len(tr)} forbidden triples, no family above {g}: {not smaller}, "
            f"families of size {g}: {len(fams)}, all are star families: {fams == stars}")
    for n in range(4, 9):                       # inequalities of the induction step, on random maximal families
        g, full = 2 ** (n - 2) + n - 2, (1 << n) - 1
        st = {star_family(n, a, b) for a, b in itertools.combinations(range(n), 2)}
        base = sorted(star_family(n, 0, 1))
        best, eq = 0, 0
        trials = {4: 60, 5: 500, 6: 1000, 7: 500, 8: 150}[n]
        for t in range(trials):
            order = list(range(1, 1 << (n - 1)))
            RNG.shuffle(order)
            if t % 2:
                order = RNG.sample(base, RNG.randint(1, len(base))) + order
                order = list(dict.fromkeys(order))
            F = greedy_family(n, order)
            k, U = min((bin(U).count("1"), U) for S in F for U in (S, full ^ S) if bin(U).count("1") > 1)
            split = sum(1 for S in F if S & U and U & ~S)
            ok &= split <= 2 ** (n - 2) - 2 ** (n - k - 1) + (k == 2)
            ok &= len(F) - split <= 2 ** (n - k - 1) + n - k - 1
            ok &= len(F) <= g and (len(F) < g or frozenset(F) in st)
            best = max(best, len(F)); eq += len(F) == g
        say(f"  n={n}: {trials} random maximal families, largest {best}, bound {g}, attained {eq} times")
    for n in range(4, 9):                       # control: a star family with any extra cut contains a forbidden triple
        S0 = star_family(n, 0, 1)
        for X in range(1, 1 << (n - 1)):
            if X not in S0:
                ok &= any(crossing(X, U, n) and canon(X ^ U, n) in S0 for U in S0)
        ok &= not any(crossing(X, U, n) and canon(X ^ U, n) in S0 for X in S0 for U in S0)
    say("  control: each star family is valid and every extra cut breaks it, n=4..8")
    return ok

# ---------------------------------------------------------------- spin Hamiltonians, energies straight from h and J
def energies(N, h, J, K3=None):
    out = []
    for s in itertools.product((1, -1), repeat=N):
        e = sum(h[i] * s[i] for i in range(N))
        for (i, j), v in J.items():
            e += v * s[i] * s[j]
        if K3:
            for (i, j, k), v in K3.items():
                e += v * s[i] * s[j] * s[k]
        out.append(e)
    return out

def levels(E):
    """number of ground states, gap, g_1, number strictly below E0+4/3 gap (excited), number up to and including it"""
    E0 = min(E)
    ex = [e - E0 for e in E if e > E0]
    if not ex:
        return len(E), 0, 0, 0, 0
    D = min(ex)
    return (len(E) - len(ex), D, ex.count(D), sum(1 for x in ex if 3 * x < 4 * D), sum(1 for x in ex if 3 * x <= 4 * D))

def abiuso(N, b=1):
    return [b * (N - 3)] + [b] * (N - 1), {(0, i): b for i in range(1, N)}

def from_weights(N, w, s0):
    """vertices 0..N-1 are spins, N is the ghost spin. h, J are minus the weights (gauged): E-E0 = 2 * cut weight, integers stay integers"""
    h = [0] * N
    J = {}
    for (i, j), v in w.items():
        if v == 0:
            continue
        i, j = min(i, j), max(i, j)
        if j == N:
            h[i] -= v * s0[i]
        else:
            J[(i, j)] = -v * s0[i] * s0[j]
    return h, J

def star_weights(n, a, b, unit=1):
    """units: gap = 2*unit in cut value"""
    w = {}
    for x in range(n):
        if x not in (a, b):
            w[(min(x, a), max(x, a))] = unit
            w[(min(x, b), max(x, b))] = unit
    w[(min(a, b), max(a, b))] = (4 - n) * unit
    return w

def sharp_weights(n, a, b, l1, l2):
    """units: gap = 6 in cut value. The other n-4 vertices are leaves"""
    w = {tuple(sorted(e)): 2 for e in itertools.combinations((a, b, l1, l2), 2)}
    for x in range(n):
        if x not in (a, b, l1, l2):
            w[tuple(sorted((x, a)))] = 3
            w[tuple(sorted((x, b)))] = 3
    w[tuple(sorted((a, b)))] = 2 - 3 * (n - 4)
    return w

def box4(c=2):
    """all N=4 Hamiltonians with integer coefficients -c..c, exact int16 arithmetic (energies are at most 10c in size).
    Returns: total, number with one ground state, max g_1, max window count, {gap: number of maximisers}"""
    N, vals = 4, np.arange(-c, c + 1, dtype=np.int16)
    conf = np.array(list(itertools.product((1, -1), repeat=N)), dtype=np.int16)
    pr = list(itertools.combinations(range(N), 2))
    bonds = np.array([conf[:, i] * conf[:, j] for i, j in pr], dtype=np.int16)
    grid = lambda k: np.array(list(itertools.product(vals, repeat=k)), dtype=np.int16)
    EJ = grid(len(pr)) @ bonds
    total = uniq = mg = mw = 0
    gaps = {}
    for h in grid(N):
        X = EJ + conf @ h
        X -= X.min(axis=1, keepdims=True)
        total += len(X)
        X = X[(X == 0).sum(axis=1) == 1]                 # exactly one ground state
        uniq += len(X)
        D = np.where(X == 0, 32000, X).min(axis=1, keepdims=True)
        g1 = (X == D).sum(axis=1)
        win = ((X > 0) & (3 * X < 4 * D.astype(np.int32))).sum(axis=1)
        mg, mw = max(mg, int(g1.max(initial=0))), max(mw, int(win.max(initial=0)))
        for d in D[g1 == bound(N), 0]:
            gaps[int(d)] = gaps.get(int(d), 0) + 1
    return total, uniq, mg, mw, dict(sorted(gaps.items()))

def claim2():
    ok = True
    row = []
    for N in range(2, 14):
        g0, D, g1, win, _ = levels(energies(N, *abiuso(N)))
        ok &= g0 == 1 and D == 4 and g1 == bound(N)
        row.append(g1)
    say("  star of Abiuso et al., N=2..13, g_1 =", row)
    # exhaustive small grids, original variables
    for N, vals in ((2, range(-6, 7)), (3, range(-3, 4))):
        pairs = list(itertools.combinations(range(N), 2))
        cnt = uniq = 0; mx = 0
        for c in itertools.product(vals, repeat=N + len(pairs)):
            g0, D, g1, win, _ = levels(energies(N, c[:N], dict(zip(pairs, c[N:]))))
            cnt += 1
            if g0 == 1:
                uniq += 1; mx = max(mx, g1); ok &= g1 <= bound(N)
        ok &= mx == bound(N)
        say(f"  N={N}: all {cnt} integer Hamiltonians with coefficients {vals[0]}..{vals[-1]}, {uniq} with one ground state, max g_1 = {mx}")
    total, uniq, mg, mw, gaps = box4()
    ok &= total == 5 ** 10 and mg == bound(4) and mw == bound(4) and set(gaps.values()) == {160}
    say(f"  N=4: all {total} integer Hamiltonians with coefficients -2..2, {uniq} with one ground state, max g_1 = {mg}, "
        f"max window count = {mw}, maximisers by gap {gaps}")
    # controls
    g0, D, g1, *_ = levels(energies(4, [-1, -1, 0, 0], {(0, 1): -1}))
    c1 = g0 == 4 and g1 == 12 and g1 > bound(4)
    g0b, _, g1b, *_ = levels(energies(3, [-1] * 3, {p: -1 for p in itertools.combinations(range(3), 2)}, {(0, 1, 2): -1}))
    c2 = g0b == 1 and g1b == 7 and g1b > bound(3)
    c3 = not (levels(energies(6, *abiuso(6)))[2] <= bound(6) - 1)
    say(f"  controls: four ground states allow g_1=12 > 11 at N=4: {c1}. A three-spin term allows 7 > 6 at N=3: {c2}. Bound minus 1 fails: {c3}")
    return ok and c1 and c2 and c3

def random_instance(N):
    n = N + 1
    V = list(range(n)); RNG.shuffle(V)
    kind = RNG.randrange(5)
    pairs = list(itertools.combinations(range(n), 2))
    if kind == 0 or (kind == 1 and n < 4):
        w = {p: RNG.randint(-2, 4) for p in pairs}
    elif kind == 1:
        w = {p: 6 * v for p, v in sharp_weights(n, *V[:4]).items()}
    elif kind == 2:
        w = {p: 18 * v for p, v in star_weights(n, *V[:2]).items()}
    elif kind == 3:
        w = {p: 12 for p in pairs}
    else:
        w1 = star_weights(n, *V[:2]); w2 = star_weights(n, *V[1:3]); x = RNG.randint(1, 9)
        w = {p: 2 * (x * w1.get(p, 0) + (10 - x) * w2.get(p, 0)) for p in pairs}
    if kind and RNG.random() < .8:
        for p in RNG.sample(pairs, RNG.randint(1, len(pairs))):
            w[p] = w.get(p, 0) + RNG.choice((-3, -2, -1, 1, 2, 3))
    s0 = [RNG.choice((1, -1)) for _ in range(N)]
    return from_weights(N, w, s0)

def is_star(N, h, J, E):
    """reads the cut weights relative to the ground state from energies and compares with the star weights"""
    idx = min(range(len(E)), key=E.__getitem__)
    s = [1 - 2 * ((idx >> (N - 1 - i)) & 1) for i in range(N)]
    D = levels(E)[1]
    w = {(i, N): -2 * h[i] * s[i] for i in range(N)}
    w.update({p: 0 for p in itertools.combinations(range(N), 2)})
    for (i, j), v in J.items():
        w[(i, j)] = -2 * v * s[i] * s[j]
    for a, b in itertools.combinations(range(N + 1), 2):
        t = star_weights(N + 1, a, b)
        if all(2 * v == D * t.get(p, 0) for p, v in w.items()):
            return True
    return False

def claim3():
    ok = True
    for N, trials in ((2, 6000), (3, 9000), (4, 9000), (5, 6000), (6, 4000), (7, 2000), (8, 800)):
        uniq = att = more = eq = 0; mxw = 0
        for _ in range(trials):
            h, J = random_instance(N)
            E = energies(N, h, J)
            g0, D, g1, win, _ = levels(E)
            if g0 != 1:
                continue
            uniq += 1
            ok &= win <= bound(N)
            mxw = max(mxw, win); att += win == bound(N); more += win > g1
            if g1 == bound(N):
                eq += 1; ok &= is_star(N, h, J, E)
        say(f"  N={N}: {uniq} random Hamiltonians with one ground state, largest number of states in the window {mxw}, bound {bound(N)}, "
            f"attained {att} times, window holds more than one level {more} times, g_1 = bound {eq} times and always a star")
    row = []
    for N in range(3, 13):                      # the constant 4/3 cannot be replaced by a larger one
        V = list(range(N + 1)); RNG.shuffle(V)
        s0 = [RNG.choice((1, -1)) for _ in range(N)]
        g0, D, g1, win, closed = levels(energies(N, *from_weights(N, sharp_weights(N + 1, *V[:4]), s0)))
        ok &= g0 == 1 and win <= bound(N) and closed == bound(N) + 1
        row.append(closed - bound(N))
    say("  control: with the end point E_0+4/3 gap included the count is bound+1 for N=3..12, excess =", row)
    return ok

def rank(rows):
    rows = [[Fr(x) for x in r] for r in rows]; rk = 0
    for c in range(len(rows[0])):
        p = next((r for r in range(rk, len(rows)) if rows[r][c]), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        for r in range(rk + 1, len(rows)):
            if rows[r][c]:
                f = rows[r][c] / rows[rk][c]
                rows[r] = [x - f * y for x, y in zip(rows[r], rows[rk])]
        rk += 1
    return rk

def claim4():
    ok = True
    for N in range(2, 7):
        n = N + 1; pairs = list(itertools.combinations(range(n), 2)); seen = set()
        for a, b in pairs:
            F = star_family(n, a, b)
            R = [[((S >> i) ^ (S >> j)) & 1 for i, j in pairs] for S in F]
            ok &= rank(R) == len(pairs)          # the weights are determined by the star family
            sw = star_weights(n, a, b)
            for s0 in itertools.product((1, -1), repeat=N):
                h, J = from_weights(N, sw, s0)
                key = (tuple(h), tuple(sorted(J.items())))
                if key not in seen:
                    seen.add(key)
                    g0, D, g1, *_ = levels(energies(N, h, J))
                    ok &= g0 == 1 and g1 == bound(N) and D == 4
        expect = {2: 4, 3: 24}.get(N, 2 ** N * N * (N + 1) // 2)
        ok &= len(seen) == expect
        say(f"  N={N}: {len(seen)} maximising Hamiltonians at fixed gap (formula {expect}), each checked by enumeration")
    row = []
    for N in range(3, 12):                      # the two-centre form printed in proof.md
        h = [-1, -1] + [0] * (N - 2)
        J = {(0, 1): N - 3}
        for r in range(2, N):
            J[(0, r)] = J[(1, r)] = -1
        E = energies(N, h, J)
        g0, D, g1, *_ = levels(E)
        ok &= g0 == 1 and D == 4 and g1 == bound(N); row.append(g1)
        spec = sorted(e - min(E) for e in E)
        E1 = energies(N, *abiuso(N))
        ok &= spec == sorted(e - min(E1) for e in E1)
        ok &= spec == sorted([4] * 2 ** (N - 1) + [4 * bin(k).count("1") for k in range(2 ** (N - 1))])
    say("  two-centre star, N=3..11, g_1 =", row)
    say("  its whole spectrum equals that of the star of Abiuso et al. and the formula in proof.md, N=3..11")
    J2 = {(0, i): 1 for i in range(1, 5)}
    ctl = levels(energies(5, [3] + [1] * 4, J2))[2] < bound(5)     # field (N-3)b replaced by 3b
    say("  control: a star with a wrong central field stays below the bound:", ctl)
    return ok and ctl

def claim5():
    iv.dps = 40; mp.dps = 50
    ok = True; n_inst = 0; closest = {}
    def ratio(E, D, x):
        """enclosure of F_T T^4 exp(D/T)/D^2 = Var(e) exp(x), e = (E-E0)/D, x = D/T"""
        E0 = min(E); cnt = {}
        for e in E:
            cnt[e - E0] = cnt.get(e - E0, 0) + 1
        Z = A = B = iv.mpf(0)
        for e, c in cnt.items():
            r = iv.mpf(e) / iv.mpf(D); p = c * iv.exp(-r * x)
            Z += p; A += p * r; B += p * r * r
        return (B / Z - (A / Z) ** 2) * iv.exp(x)
    def upper(N, x):
        return bound(N) + (2 ** (N - 1) - N) * (iv.mpf(16) / 9) * iv.exp(-x / 3)
    for N in range(2, 8):
        for t in range(120 if N < 6 else 50):
            h, J = random_instance(N) if t else abiuso(N)
            E = energies(N, h, J); g0, D, *_ = levels(E)
            if g0 != 1:
                continue
            for x in (iv.mpf(2), iv.mpf(3), iv.mpf(RNG.randint(4, 40))):
                q = ratio(E, D, x)
                ok &= bool(q.b <= upper(N, x).a); n_inst += 1
                y = mp.mpf(int(x.mid)); e = [mp.mpf(v - min(E)) / D for v in E]      # same number, plain 50 digit sums
                Z = mp.fsum(mp.exp(-y * v) for v in e); m1 = mp.fsum(v * mp.exp(-y * v) for v in e) / Z
                val = mp.fsum((v - m1) ** 2 * mp.exp(-y * v) for v in e) / Z * mp.exp(y)
                tol = mp.mpf(10) ** -25                                             # rounding of the 50 digit sum, not part of the bound
                ok &= bool(q.a - tol <= val <= q.b + tol) and bool(q.delta < tol)
        E = energies(N, *abiuso(N))
        r = ratio(E, 4, iv.mpf(60))
        eps = iv.mpf(1) / 10 ** 6
        ok &= bool(r.a >= (bound(N) - eps).b) and bool(r.b <= (bound(N) + eps).a)
    say(f"  {n_inst} pairs (Hamiltonian, temperature with T <= gap/2) satisfy the bound, interval arithmetic, enclosures agree with 50 digit sums")
    say("  star at gap/T = 60: the ratio is within 1e-6 of 2^(N-1)+N-1 for N=2..7")
    E = energies(5, *abiuso(5))
    ctl = bool(ratio(E, 4, iv.mpf(60)).a > bound(5) - 1)
    say("  control: the bound with 2^(N-1)+N-2 as leading term fails for the star:", ctl)
    return ok and ctl

CLAIMS = [
    (1, claim1, "set theorem: exhaustive for n=3..6 vertices, induction step tested for n=4..8 (all n: proof.md)"),
    (2, claim2, "g_1 <= 2^(N-1)+N-1: exhaustive small boxes for N=2,3,4, attained by the star for N=2..13 (all N: proof.md)"),
    (3, claim3, "window of width 4/3 gap: random tests N=2..8, constant 4/3 sharp for N=3..12 (all N: proof.md)"),
    (4, claim4, "maximisers: list and count checked for N=2..6, equal spectra for N=3..11 (completeness for all N: proof.md)"),
    (5, claim5, "Fisher information bound for T <= gap/2: interval tests N=2..7 (all N: proof.md)"),
]
if __name__ == "__main__":
    allok = True
    for k, f, text in CLAIMS:
        say(f"claim {k}")
        t = time.time(); r = bool(f()); allok &= r
        say(f"CLAIM {k}: {'PASS' if r else 'FAIL'}  {text}")
        print(f"  [{time.time() - t:.1f} s]", file=sys.stderr)
    say("ALL CLAIMS PASS" if allok else "SOME CLAIM FAILED")
    sys.exit(0 if allok else 1)
