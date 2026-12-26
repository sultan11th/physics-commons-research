#!/usr/bin/env python3
"""PC-91005.  Exact check of perfect transfers whose intermediate masses all lie in (1/3, 1).

Run inside this folder:  python3 -I verify.py            (standard library only)

Numbers are closed intervals with integer endpoints in units of 2^-B.  Every operation
rounds outward, so each interval contains the exact real value it stands for.
Nothing here is taken from the search programs.  Input: counterexample_*.json.
"""
import copy, json, os, sys
from fractions import Fraction as Q

B = 800
ONE = 1 << B


class I:
    """interval [lo, hi] * 2^-B with integers lo <= hi"""
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        if lo > hi:
            raise ArithmeticError("empty interval")
        self.lo, self.hi = lo, hi

    @staticmethod
    def frac(q):
        q = Q(q)
        n = q.numerator << B
        return I(n // q.denominator, -((-n) // q.denominator))

    def __add__(s, o):
        return I(s.lo + o.lo, s.hi + o.hi)

    def __sub__(s, o):
        return I(s.lo - o.hi, s.hi - o.lo)

    def __mul__(s, o):
        p = (s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi)
        return I(min(p) >> B, -((-max(p)) >> B))

    def __truediv__(s, o):
        if o.lo <= 0:
            raise ArithmeticError("divisor not certified positive")
        c = [(x << B, d) for x in (s.lo, s.hi) for d in (o.lo, o.hi)]
        return I(min(n // d for n, d in c), max(-((-n) // d) for n, d in c))

    def pos(s):
        return s.lo > 0

    def has(s, q):
        q = Q(q)
        return Q(s.lo, ONE) <= q <= Q(s.hi, ONE)

    def inside(s, o):
        return o.lo < s.lo and s.hi < o.hi


ZERO, UNIT = I(0, 0), I(ONE, ONE)
TWO = UNIT + UNIT


class Reject(Exception):
    pass


def need(ok, why):
    if not ok:
        raise Reject(why)


def load_masses(D):
    """n, d, rational mass centres, prefix (all that Claims 1 and 2 use)"""
    n = D["n"]
    need(type(n) is int and n >= 2, "n must be at least 2")
    d = n // 2
    need(len(D["half_masses"]) == d and all(type(s) is str for s in D["half_masses"]), "mass list")
    need(all(type(i) is int and 0 <= i < n for i in D["prefix"]), "contact labels")
    return n, d, [Q(s) for s in D["half_masses"]], D["prefix"]


def load_motion(D):
    """rational gaps and chronological order (used by Claim 3)"""
    n, g, w = D["n"], D["gaps_times_1e6"], D["order"]
    need(len(g) == n and all(type(a) is int and a > 0 for a in g), "every gap must be positive")
    need(all(type(i) is int and 0 <= i < n for i in w), "contact labels")
    return [Q(a, 10**6) for a in g], w


def spread(n, half):
    """full mirror-symmetric mass list: m_{n-i} = m_i, both ends 1"""
    back = list(reversed(half))
    return [UNIT] + list(half) + (back if n % 2 else back[1:]) + [UNIT]


def collide(a, b, u, v):
    """the collision rule of the problem"""
    J = TWO * a * b * (u - v) / (a + b)
    return u - J / a, v + J / b


def residual(n, d, half, prefix, want_jac):
    """f_i = v_i - v_{n-i} (i < d) after the prefix, with the derivative matrix by
    forward differentiation in the d unknown masses"""
    M = spread(n, half)
    slot = lambda i: None if i in (0, n) else min(i, n - i) - 1
    v = [UNIT] + [ZERO] * n
    G = [[ZERO] * d for _ in range(n + 1)] if want_jac else None
    for i in prefix:
        a, b = M[i], M[i + 1]
        S = a + b
        al, be = TWO * b / S, TWO * a / S            # u' = u - al (u-v),  v' = v + be (u-v)
        w = v[i] - v[i + 1]
        if want_jac:
            S2 = S * S
            for k in range(d):
                dw = G[i][k] - G[i + 1][k]
                dal = ZERO                           # d al = 2 (a db - b da) / S^2 = - d be
                if slot(i + 1) == k:
                    dal = dal + TWO * a / S2
                if slot(i) == k:
                    dal = dal - TWO * b / S2
                G[i][k] = G[i][k] - al * dw - dal * w
                G[i + 1][k] = G[i + 1][k] + be * dw - dal * w
        v[i], v[i + 1] = v[i] - al * w, v[i + 1] + be * w
    f = [v[i] - v[n - i] for i in range(d)]
    jac = [[G[i][k] - G[n - i][k] for k in range(d)] for i in range(d)] if want_jac else None
    return f, jac


def approx_inverse(A):
    """plain floating point Gauss-Jordan, only used as a preconditioner"""
    d = len(A)
    T = [[float(x) for x in r] + [float(i == j) for j in range(d)] for i, r in enumerate(A)]
    for i in range(d):
        p = max(range(i, d), key=lambda r: abs(T[r][i]))
        T[i], T[p] = T[p], T[i]
        need(T[i][i] != 0, "singular matrix")
        T[i] = [x / T[i][i] for x in T[i]]
        for r in range(d):
            if r != i:
                h = T[r][i]
                T[r] = [x - h * y for x, y in zip(T[r], T[i])]
    return [r[d:] for r in T]


def root_box(n, d, c, prefix, radius):
    """Krawczyk test: returns a box that contains exactly one zero of f"""
    X = [I.frac(q - radius).lo for q in c], [I.frac(q + radius).hi for q in c]
    X = [I(l, h) for l, h in zip(*X)]
    C = [I.frac(q) for q in c]
    f0, J0 = residual(n, d, C, prefix, True)
    _, J = residual(n, d, X, prefix, True)
    Y = approx_inverse([[Q(e.lo + e.hi, 2 * ONE) for e in r] for r in J0])
    Y = [[I.frac(Q(y)) for y in r] for r in Y]
    for i in range(d):
        K = C[i]
        for j in range(d):
            K = K - Y[i][j] * f0[j]
        for k in range(d):
            e = UNIT if i == k else ZERO
            for j in range(d):
                e = e - Y[i][j] * J[j][k]
            K = K + e * (X[k] - C[k])
        need(K.inside(X[i]), "Krawczyk inclusion fails for mass %d" % (i + 1))
    return X


def same_trace(n, a, b):
    """equal contact counts and equal projections to every pair of neighbouring edges"""
    return len(a) == len(b) and all(
        [j for j in a if j in (i, i + 1)] == [j for j in b if j in (i, i + 1)] for i in range(n - 1)
    ) and all(a.count(i) == b.count(i) for i in range(n))


def trajectory(n, M, gaps, order):
    """follow the claimed order.  At each contact time all other gaps are certified
    positive, so no other contact happened before.  Returns velocities and least wait."""
    v = [UNIT] + [ZERO] * n
    gap = [I.frac(g) for g in gaps]
    least, wide = None, 0
    for k, i in enumerate(order):
        w = v[i] - v[i + 1]
        need(w.pos(), "contact %d: pair %d does not approach" % (k, i))
        need(gap[i].pos(), "contact %d: pair %d has no gap" % (k, i))
        t = gap[i] / w
        need(t.pos(), "contact %d: waiting time not positive" % k)
        least = t.lo if least is None else min(least, t.lo)
        wide = max(wide, t.hi - t.lo, max(a.hi - a.lo for a in gap))
        for j in range(n):
            if j != i:
                gap[j] = gap[j] + t * (v[j + 1] - v[j])
                need(gap[j].pos(), "contact %d: pair %d met earlier or at the same time" % (k, j))
        gap[i] = ZERO
        v[i], v[i + 1] = collide(M[i], M[i + 1], v[i], v[i + 1])
    return v, Q(least, ONE), Q(wide, ONE)


def mirrored(n, d, prefix):
    """prefix, then (n odd) the contact of the two equal middle particles, then the mirror image backwards"""
    return prefix + ([d] if n % 2 else []) + [n - 1 - i for i in reversed(prefix)]


def test_velocities(n, M, word):
    """Claim 2: apply the word to (1, 0, ..., 0).  Every contact must approach and the
    enclosures must hold (0, ..., 0, 1).  Exactness comes from Lemma 2 of the proof."""
    v = [UNIT] + [ZERO] * n
    for k, i in enumerate(word):
        need((v[i] - v[i + 1]).pos(), "mirrored word: contact %d does not approach" % k)
        v[i], v[i + 1] = collide(M[i], M[i + 1], v[i], v[i + 1])
    need(all(q.has(i == n) for i, q in enumerate(v)), "mirrored word: wrong final velocities")
    return max(Q(q.hi - q.lo, ONE) for q in v)


def test_motion(D, M, word):
    """Claim 3: the rational gaps produce the stored order, which is the mirrored word
    up to exchanges of distant contacts (Lemmas 3 and 4 of the proof)"""
    n = D["n"]
    gaps, order = load_motion(D)
    v, least, wide = trajectory(n, M, gaps, order)
    need(same_trace(n, word, order), "order is not the mirrored word up to distant exchanges")
    need(all(q.has(i == n) for i, q in enumerate(v)), "trajectory: wrong final velocities")
    return least, wide, [order.count(i) for i in range(n)]


def report(D, floor=Q(1, 3), radius=Q(1, 10**70)):
    """Runs the tests of Claims 1, 2, 3 one by one.  r["why"][k] is None if test k passes and
    otherwise the reason.  A failure of one test does not stop the others.  The only
    exception: without the exact masses of test 1 there is nothing to run 2 and 3 on."""
    r = {"why": {}}

    def run(k, f):
        try:
            out = f()
            r["why"][k] = None
            return out
        except Reject as e:
            r["why"][k] = str(e)
        except (ArithmeticError, ValueError) as e:
            r["why"][k] = "%s: %s" % (type(e).__name__, e)

    def masses():
        n, d, c, prefix = load_masses(D)
        X = root_box(n, d, c, prefix, radius)
        r.update(n=n, masses=X, full=mirrored(n, d, prefix))
        need(all(Q(x.lo, ONE) > floor and Q(x.hi, ONE) < 1 for x in X), "a mass is outside the range")

    run(1, masses)
    if "masses" not in r:
        r["why"][2] = r["why"][3] = "not run, no exact masses"
        return r
    M = spread(r["n"], r["masses"])
    r["width"] = run(2, lambda: test_velocities(r["n"], M, r["full"]))
    out = run(3, lambda: test_motion(D, M, r["full"]))
    if out:
        r["least"], r["wide"], r["counts"] = out
    return r


def failed(r):
    """numbers of the tests that failed"""
    return [k for k in (1, 2, 3) if r["why"][k] is not None]


def down(q, k):
    return "%d.%0*d" % (int(q), k, int((q - int(q)) * 10**k))


def up(q, k):
    s = -((-q.numerator * 10**k) // q.denominator)
    return "%d.%0*d" % (s // 10**k, k, s % 10**k)


# least mass that every example must exceed; the first record has the fewest particles
RECORDS = {"counterexample_n37.json": Q(1, 3), "counterexample_n79.json": Q(1, 3), "counterexample_n40.json": Q(1, 3)}


# ---------------------------------------------------------------- independent plain simulation
def free_run(D, digits=110, horizon=10**6):
    """Event-driven run in decimal arithmetic for even and odd n.  It gets only masses and gaps.
    Every approaching pair counts, however slow it is.  The run ends when no pair can meet
    within the time horizon.  Returns also the time until the next contact after the last one
    (None if no pair approaches).  Rounding of the stored masses leaves speeds near 1e-85, so
    that time is either None or enormous."""
    from decimal import Decimal as X, getcontext
    getcontext().prec = digits
    n = D["n"]
    half = [X(s) for s in D["half_masses"]]
    m = [X(1)] + [half[min(i, n - i) - 1] for i in range(1, n)] + [X(1)]
    x = [X(0)]
    for g in D["gaps_times_1e6"]:
        x.append(x[-1] + X(g) / 10**6)
    v = [X(1)] + [X(0)] * n
    seq, now, rest = [], X(0), None
    while len(seq) < 10000:
        cand = [((x[i + 1] - x[i]) / (v[i] - v[i + 1]), i) for i in range(n) if v[i] > v[i + 1]]
        rest = min(cand)[0] if cand else None
        if rest is None or rest > horizon:
            break
        dt, i = min(cand)
        x = [p + dt * q for p, q in zip(x, v)]
        x[i + 1] = x[i]
        c = (m[i] * v[i] + m[i + 1] * v[i + 1]) / (m[i] + m[i + 1])
        v[i], v[i + 1] = 2 * c - v[i], 2 * c - v[i + 1]
        seq.append(i)
        now += dt
    err = max(abs(q - (1 if i == n else 0)) for i, q in enumerate(v))
    return seq, err, now, rest


def free_ok(D):
    seq, err, now, rest = free_run(D)
    ok = seq == D["order"] and err < Q(1, 10**38) and (rest is None or rest > 10**40)
    text = "%d particles, %d contacts, same order: %s, velocity error %.1e, duration %.2f, next contact %s" % (
        D["n"] + 1, len(seq), seq == D["order"], err, now, "never" if rest is None else "not before %.0e" % rest)
    return ok, text


# ---------------------------------------------------------------- negative controls
def three_body():
    """the known three-particle transfer with middle mass sqrt(5)-2, below 1/3 (arXiv:1310.5200)"""
    from math import isqrt
    m = isqrt(5 * 10**180) - 2 * 10**90
    return dict(n=2, half_masses=["0.%090d" % m], gaps_times_1e6=[10**6, 10**6], prefix=[0, 1], order=[0, 1, 0, 1])


def controls(D):
    def edit(f):
        E = copy.deepcopy(D)
        f(E)
        if E == D:
            raise RuntimeError("control did not change the record")
        return E

    def mass(k, eps):
        def f(E):
            q = Q(E["half_masses"][k]) + eps
            s = -((-q.numerator * 10**90) // q.denominator)
            E["half_masses"][k] = "0.%090d" % s
        return f

    d, P = D["n"] // 2, len(D["prefix"])
    out = []
    for k in (0, 1, d // 2, d - 1):
        for e in (10, 65):
            out.append(([1, 2, 3], "mass %d shifted by 1e-%d" % (k + 1, e), edit(mass(k, Q(1, 10**e)))))
    out.append(([1, 2, 3], "mass 1 set to 1/3 (90 digits)", edit(lambda E: E["half_masses"].__setitem__(0, "0." + "3" * 90))))
    out.append(([3], "gap 2 tripled", edit(lambda E: E["gaps_times_1e6"].__setitem__(1, 3 * E["gaps_times_1e6"][1]))))
    out.append(([3], "gap 5 negative", edit(lambda E: E["gaps_times_1e6"].__setitem__(4, -E["gaps_times_1e6"][4]))))
    out.append(([3], "all gaps equal", edit(lambda E: E.__setitem__("gaps_times_1e6", [10**6] * E["n"]))))
    out.append(([1, 2, 3], "last prefix contact removed", edit(lambda E: E["prefix"].pop())))
    out.append(([3], "one contact removed from the order", edit(lambda E: E["order"].pop(P))))
    out.append(([3], "first two contacts exchanged", edit(lambda E: E["order"].__setitem__(slice(0, 2), E["order"][1::-1]))))
    return out


def interval_selftest():
    """intervals against exact fractions on random arguments, both signs and all sizes"""
    import random
    rnd = random.Random(7)
    for _ in range(4000):
        def r():
            return Q(rnd.randint(-10**30, 10**30), rnd.randint(1, 10**30)) * Q(10) ** rnd.randint(-60, 3)
        a, b = r(), r()
        A, C = I.frac(a), I.frac(b)
        A2, C2 = A + I.frac(abs(r()) * Q(1, 10**20)) * I(-ONE, ONE), C + I.frac(abs(r()) * Q(1, 10**20)) * I(-ONE, ONE)
        for x, y in ((A, C), (A2, C2)):
            if not ((x + y).has(a + b) and (x - y).has(a - b) and (x * y).has(a * b)):
                return False
            if y.pos() and not (x / y).has(a / b):
                return False
    return True


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    results = {}

    def claim(k, ok, text):
        results[k] = bool(ok)
        print("CLAIM %d: %s  %s" % (k, "PASS" if ok else "FAIL", text), flush=True)

    recs = {}
    for name in RECORDS:
        D = json.load(open(os.path.join(here, name)))
        r = report(D, floor=RECORDS[name])
        recs[name] = (D, r)
        print("  %s" % name)
        for k, what in ((1, "exact masses"), (2, "mirrored word"), (3, "motion from the gaps")):
            print("    test %d (%s): %s" % (k, what, "pass" if r["why"][k] is None else "FAIL, " + r["why"][k]))
        if "masses" in r:
            r["lo"] = min(Q(x.lo, ONE) for x in r["masses"])
            hi = max(Q(x.hi, ONE) for x in r["masses"])
            print("    %d particles, %d contacts, intermediate masses in [%s, %s], least mass minus 1/3 > %s" % (
                r["n"] + 1, len(r["full"]), down(r["lo"], 12), up(hi, 12),
                down(r["lo"] - Q(1, 3), 9) if r["lo"] > Q(1, 3) else "(negative)"))
        if "least" in r:
            print("    least time between consecutive contacts > %s, widest gap or time enclosure %.1e, contacts per pair %s" % (
                down(r["least"], 6), float(r["wide"]), "".join(str(c) for c in r["counts"])))
    passed = lambda k: all(r["why"][k] is None for _, r in recs.values())
    claim(1, passed(1), "exact mirror-symmetric masses exist next to the stored decimals, all intermediate ones in (1/3, 1)")
    claim(2, passed(2), "for these exact masses the mirrored word ends with velocities exactly (0,...,0,1)")
    claim(3, passed(3), "the stored positive rational gaps produce exactly this word, with all contact times distinct")
    # Claim 4 needs one record that passes all three tests
    full = [r["lo"] for _, r in recs.values() if not failed(r)]
    claim(4, full and max(full) > Q(3343050, 10**7), "supremum of the least intermediate mass > %s (largest certified minimum)" % (
        down(max(full), 10) if full else "?"))
    ok5 = True
    fam = three_body()
    for name, E in [(k, q[0]) for k, q in recs.items()] + [("known three-particle chain (n = 2)", fam)]:
        ok, text = free_ok(E)
        ok5 = ok5 and ok
        print("  %s: free decimal simulation, %s" % (name, text))
    claim(5, ok5, "a separate decimal simulation, given only masses and gaps, finds the same order and final velocities")

    ok6 = interval_selftest()
    print("  interval self-test against exact fractions:", ok6)
    D, r = recs[list(RECORDS)[0]]
    ok6 = ok6 and not failed(r)
    # every altered copy must fail exactly the tests named here, and no other test
    for want, text, E in controls(D):
        q = report(E)
        got = failed(q)
        ok6 = ok6 and got == want
        print("  control %-36s fails %s%s" % (text, got, " (%s)" % q["why"][got[0]] if got else ""))
    if "masses" in r:
        M, d, w = spread(r["n"], r["masses"]), r["n"] // 2, r["full"]
        P = len(D["prefix"])
        for text, word in (("middle contact left out", w[:P] + w[P + 1:]), ("last contact left out", w[:-1])):
            try:
                test_velocities(r["n"], M, word)
                why = None
            except Reject as e:
                why = str(e)
            ok6 = ok6 and why is not None
            print("  control %-36s fails test 2 (%s)" % (text, why))
    a, b = report(fam, floor=Q(1, 5)), report(fam)
    five = (a["masses"][0] + TWO) * (a["masses"][0] + TWO) if "masses" in a else ZERO
    print("  known three-particle chain: failed tests with floor 1/5: %s, root box holds sqrt(5)-2: %s, failed tests with floor 1/3: %s" % (
        failed(a), five.has(5), failed(b)))
    ok6 = ok6 and failed(a) == [] and five.has(5) and failed(b) == [1]
    claim(6, ok6, "arithmetic self-test and negative controls, each control fails the expected test")
    ok = all(results.values()) and len(results) == 6
    print("ALL CLAIMS PASS" if ok else "SOME CLAIM FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
