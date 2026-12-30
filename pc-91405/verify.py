#!/usr/bin/env python3
"""Checks for: the weak-disorder cost of the least steep Oslo ricepile is 1/18.

Run:  python3 -I verify.py
Every test uses integers or exact fractions, except the last comparison of claim 6 (exponentials,
tested with a rational bound).  The limit theorem itself rests on proof.md.  This program tests the
finite statements (lemmas) that the proof uses, on complete enumerations and on random instances.
"""
import itertools
import sys
from fractions import Fraction as Fr

import numpy as np
import sympy as sp

INF = 10**6
RESULTS = {}


def report(n, ok, text):
    RESULTS[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)


def cdiv(a, b):
    return -((-a) // b)


# ---------------------------------------------------------------- basic path recursion
def free_step(prev, kmax):
    """new[r] = min{k in 0..kmax : prev[r-k] <= k}.  prev = least outgoing speeds."""
    n = len(prev)
    new = np.full(n, INF, dtype=np.int64)
    for k in range(min(kmax, n - 1), -1, -1):
        hit = prev[: n - k] <= k
        new[k:][hit] = k
    return new


def field_step(prev, kmax):
    """free_step for fields: negative heights carry the label 1, so r = (r-k)+k is allowed for all k > r."""
    return np.minimum(free_step(prev, kmax), np.arange(1, len(prev) + 1))


def exact_speeds(mk, L, H, keep_after_stop=True):
    """Exact least incoming and outgoing speeds at every point.  mk[i][r] marks, r = 0..H.
    Returns (inc, out, stop).  Drops to speed 0 are recorded as stops and not used further."""
    out = np.full(H + 1, INF, dtype=np.int64)
    out[0] = 0
    INC, OUT = [None], [out]
    stop = False
    for i in range(1, L + 1):
        inc = free_step(out, cdiv(H, i) + 1)
        m = mk[i][: H + 1] & (inc < INF)
        m[0] = False
        if np.any(m & (inc == 1)):
            stop = True
        out = inc.copy()
        out[m & (inc >= 2)] -= 1
        INC.append(inc)
        OUT.append(out)
    return INC, OUT, stop


# ---------------------------------------------------------------- claim 2: the criterion
def relax(L, xi, rng):
    """Direct relaxation.  xi[i][r] bit used as threshold 1+xi at site i when r topplings remain."""
    n = [0] + [i * (2 * L + 1 - i) // 2 for i in range(1, L + 1)]
    z = [0] + [2] * L + [0]
    u = [0] * (L + 1)
    while True:
        act = [i for i in range(1, L + 1)
               if u[i] <= n[i] and z[i] > 1 + (xi[i][n[i] - u[i]] if u[i] < n[i] else 0)]
        if not act:
            return z[1:L + 1], u
        i = act[int(rng.integers(len(act)))]
        z[i] -= 1 if i == L else 2
        if i > 1:
            z[i - 1] += 1
        if i < L:
            z[i + 1] += 1
        u[i] += 1


def profile_exists(L, xi, n):
    """Brute force: a nonzero r with 0 <= r <= n and 2r_i-r_{i-1}-r_{i+1} <= xi(i,r_i)."""
    for r in itertools.product(*[range(n[i] + 1) for i in range(1, L + 1)]):
        if not any(r):
            continue
        q = (0,) + r + (r[-1],)
        if all(2 * q[i] - q[i - 1] - q[i + 1] <= (xi[i][q[i]] if q[i] else 0)
               for i in range(1, L + 1)):
            return True
    return False


def to_marks(L, xi, H):
    mk = np.zeros((L + 1, H + 1), dtype=bool)
    for i in range(1, L + 1):
        for r, b in enumerate(xi[i]):
            if b:
                mk[i][r] = True
    return mk


def claim2(rng):
    ok = True
    info = []
    known = {1: Fr(1, 2), 2: Fr(3, 32), 3: Fr(84, 2**14)}
    for L in (1, 2, 3):
        n = [0] + [i * (2 * L + 1 - i) // 2 for i in range(1, L + 1)]
        N = sum(n)
        good = 0
        for bits in range(2**N):
            xi, s = [None], bits
            for i in range(1, L + 1):
                row = [0]
                for _ in range(n[i]):
                    row.append(s & 1)
                    s >>= 1
                xi.append(row)
            z, u = relax(L, xi, rng)
            success = all(v == 1 for v in z)
            _, _, stop = exact_speeds(to_marks(L, xi, n[L]), L, n[L])
            ok &= (success != stop) and (success == (u[1:] == n[1:]))
            if L <= 2 or bits % 37 == 0:
                ok &= profile_exists(L, xi, n) == stop
            good += success
        ok &= Fr(good, 2**N) == known[L]
        info.append("P_%d(1/2)=%d/2^%d" % (L, good, N))
    trials = fails = 0
    for L in range(4, 11):
        n = [0] + [i * (2 * L + 1 - i) // 2 for i in range(1, L + 1)]
        for t in range(120):
            p = [0.01, 0.02, 0.04, 0.3][t % 4]
            xi = [None] + [[0] + [int(x) for x in rng.random(n[i]) < p] for i in range(1, L + 1)]
            z1, u1 = relax(L, xi, rng)
            z2, u2 = relax(L, xi, rng)
            _, _, stop = exact_speeds(to_marks(L, xi, n[L]), L, n[L])
            ok &= z1 == z2 and u1 == u2 and (all(v == 1 for v in z1) != stop)
            trials += 1
            fails += stop
    # negative control: reading the stacks from the wrong end must break the equivalence
    L, bad = 3, 0
    n = [0, 3, 5, 6]
    for _ in range(300):
        xi = [None] + [[0] + [int(x) for x in rng.random(n[i]) < 0.15] for i in range(1, L + 1)]
        rev = [None] + [[0] + xi[i][1:][::-1] for i in range(1, L + 1)]
        z, _ = relax(L, xi, rng)
        _, _, stop = exact_speeds(to_marks(L, rev, n[L]), L, n[L])
        bad += (all(v == 1 for v in z) == stop)
    ok &= bad > 0 and 0 < fails < trials
    report(2, ok, "ramp criterion = relaxation on all stacks L<=3 (%s) and %d random stacks 4<=L<=10 "
           "(%d with a ramp). Control with reversed stacks: %d mismatches."
           % (", ".join(info), trials, fails, bad))


# ---------------------------------------------------------------- claim 3: upper half
def bfun(j, B):
    return Fr(j) * (2 * B - j) / (2 * (B - j))


def forbidden_pairs(L, a, u, V):
    """All (j,r,h,v) of condition (F) in proof.md."""
    B = a * L
    b = [Fr(0)] + [bfun(j, B) for j in range(1, L + 1)]
    for j in range(1, L):
        d = b[j] / (B - j)                      # b'(j)-1
        for v in range(u, V + 1):
            lo = (b[j] * v).__floor__() + 1
            hi = (b[j] * (v + 1)).__floor__()
            for r in range(lo, hi + 1):
                s = r - b[j] * v
                h = 1
                while j + h <= L and h * d * v < s:
                    yield j, r, h, v
                    h += 1


def claim3(rng):
    ok = True
    tested = hadramp = 0
    for L, a, u in ((10, Fr(3, 2), 1), (14, Fr(3, 2), 1), (14, Fr(2), 1), (14, Fr(6, 5), 1), (16, Fr(2), 2)):
        n = [0] + [i * (2 * L + 1 - i) // 2 for i in range(1, L + 1)]
        H = n[L]
        B = a * L
        pairs = [q for q in forbidden_pairs(L, a, u, n[1]) if q[1] + q[2] * q[3] <= H]
        for t in range(60):
            mk = rng.random((L + 1, H + 1)) < [0.3, 0.5, 0.9][t % 3]
            mk[0] = False
            mk[:, 0] = False
            for i in range(1, L + 1):
                mk[i, n[i] + 1:] = False
                mk[i, : int((bfun(i, B) * (u + 1)).__floor__()) + 1] = False
            before = exact_speeds(mk, L, H)[2]
            order = rng.permutation(len(pairs))
            for q in order:
                j, r, h, v = pairs[q]
                if mk[j, r] and mk[j + h, r + h * v]:
                    if rng.random() < 0.5:
                        mk[j, r] = False
                    else:
                        mk[j + h, r + h * v] = False
            after = exact_speeds(mk, L, H)[2]
            ok &= not after
            tested += 1
            hadramp += before
    worst = Fr(0)
    for L, a, u, V in ((10, Fr(6, 5), 2, 9), (20, Fr(11, 10), 3, 12), (30, Fr(101, 100), 4, 9)):
        cnt = sum(1 for _ in forbidden_pairs(L, a, u, V))
        bound = ((a / 4 - Fr(1, 12)) * L**3 + 2 * a * L**2) * sum(Fr(1, v) for v in range(u, V + 1))
        ok &= cnt <= bound
        worst = max(worst, cnt / bound)
    ok &= hadramp > 0 and worst <= Fr(3, 10)
    report(3, ok, "no ramp on %d stacks after clearing low marks and forbidden pairs (control: %d of them had "
           "a ramp before the pairs were cleared). Pair count at most 0.30 times its bound in 3 cases."
           % (tested, hadramp))


# ---------------------------------------------------------------- claim 4: generated fields
class Field:
    """Generated barrier field of proof.md, section 4.  Heights 0..H, rows of h heights."""

    def __init__(self, mk, L, h, m, j0, H0, H1, tmax, Hdom, rng=None):
        self.L, self.h, self.m, self.W, self.j0 = L, h, m, m * h, j0
        self.H0, self.H1, self.tmax = H0, H1, tmax
        A = Hdom // h
        self.H = H = A * h - 1
        self.A = A
        j1 = L // h
        self.last = j1 * h
        rows = np.arange(A)
        cap = lambda j: -((-(rows + 1)) // j)
        extra = {}
        self.G = {}
        self.pairs = []                          # marked pairs used by the rule
        self.altered_top = 0
        beta = cap(j0)
        self.beta = {j0: beta}
        kmax = int(cap(j0).max()) + 1
        W = self.W
        for j in range(j0, j1):
            g = np.repeat(beta, h)
            self.G[j * h] = g
            for s in range(1, h):
                g = field_step(g, kmax)
                i1 = j * h + s
                self.G[i1] = g
                for r1 in np.nonzero(mk[i1][H0:H1])[0] + H0:
                    k = int(g[r1])
                    for t in range(W, tmax + 1):
                        i2, r2 = i1 + t, r1 + (k - 1) * t
                        if i2 > L or r2 >= H1:
                            break
                        if not mk[i2][r2]:
                            continue
                        jj = cdiv(i2 + W + h, h)
                        if jj * h > L:
                            continue
                        self.pairs.append((i1, int(r1), k, t))
                        if k == 2:
                            continue                 # a stop, nothing to add
                        T, dl = jj * h - i1, jj * h - i2
                        assert W + h <= dl < W + 2 * h
                        lo, mid, hi = r1 + (k - 1) * T - dl, r1 + (k - 1) * T, r1 + k * T
                        e = extra.setdefault(jj, np.full(A, INF, dtype=np.int64))
                        a = cdiv(int(lo), h)
                        while (a + 1) * h - 1 <= hi and a < A:
                            val = k - 1 if (a + 1) * h - 1 <= mid else k
                            e[a] = min(e[a], val)
                            a += 1
            tr = field_step(beta, kmax)
            new = np.minimum(cap(j + 1), tr)
            if j + 1 in extra:
                new = np.minimum(new, extra[j + 1])
            if rng is not None and j % 3 == 0:       # synthetic field: a run of low speeds with a staircase above it
                for _ in range(3):
                    a = int(rng.integers(H0 // h, H1 // h))
                    v = int(rng.integers(2, max(3, int(new[a]) + 1)))
                    a1 = a + m + int(rng.integers(0, 6))
                    while v < kmax and a < A:
                        new[a:a1] = np.minimum(new[a:a1], v)
                        a, a1, v = a1, a1 + m + int(rng.integers(0, 2)), v + 1
            diff = np.nonzero(new < cap(j + 1))[0]
            if len(diff):
                self.altered_top = max(self.altered_top, int(diff[-1]))
            beta = new
            self.beta[j + 1] = beta
        self.G[j1 * h] = np.repeat(beta, h)
        self.kmax = kmax


def check_C(G, cols, top, kmax):
    ok = True
    for i in cols:
        if i + 1 in G:
            ok &= bool(np.all(G[i + 1][:top] <= field_step(G[i], kmax)[:top]))
    return ok


def check_U(g, W, top):
    return all(bool(np.all(g[s:top] <= g[: top - s] + 1)) for s in range(1, W + 1))


def check_I(g, W, top):
    """every component of {g <= k} inside [0,top) that ends before top has at least W points,
    and consecutive ups are at least W apart."""
    ok = True
    d = np.diff(g[:top])
    ups = np.nonzero(d > 0)[0]
    ok &= bool(np.all(d <= 1)) and (len(ups) < 2 or int(np.diff(ups).min()) >= W)
    for k in range(int(g[:top].min()), int(g[:top].max())):
        inside = np.concatenate(([0], (g[:top] <= k).astype(int), [0]))
        e = np.diff(inside)
        st, en = np.nonzero(e == 1)[0], np.nonzero(e == -1)[0]
        ok &= bool(np.all((en - st >= W) | (en == top)))
    return ok


CASES = [  # L, h, m, j0, H0, H1, tmax, p
    (60, 2, 3, 8, 60, 330, 26, 0.10), (60, 2, 3, 8, 60, 330, 26, 0.20),
    (72, 3, 2, 7, 72, 360, 30, 0.10), (72, 3, 2, 7, 72, 360, 30, 0.05),
    (64, 2, 2, 8, 64, 400, 24, 0.12), (75, 3, 3, 9, 80, 380, 30, 0.12),
    (60, 4, 2, 5, 70, 330, 18, 0.20), (60, 2, 5, 9, 64, 330, 20, 0.25),
]


def make_fields(rng, reps, synthetic=False):
    out = []
    for c in CASES:
        L, h, m, j0, H0, H1, tmax, p = c
        for _ in range(reps):
            Hdom = 6 * H1
            mk = rng.random((L + 1, Hdom + 1)) < p
            mk[0] = False
            mk[:, 0] = False
            if synthetic:
                mk[:] = False
            out.append((c, mk, Field(mk, L, h, m, j0, H0, H1, tmax, Hdom, rng if synthetic else None)))
    return out


PLANT = (120, 2, 2, 8, 120, 960, 24)       # L, h, m, j0, H0, H1, tmax


def planted_fields(rng, n):
    """Real mark stacks with steep falls.  Chains of marked pairs are planted: each pair starts at the lower
    edge of the run made by the previous one.  The field is then generated by the ordinary rules."""
    L, h, m, j0, H0, H1, tmax = PLANT
    W, out = m * h, []
    for _ in range(n):
        Hdom = 6 * H1
        mk = np.zeros((L + 1, Hdom + 1), dtype=bool)
        for k0 in range(4, 8):
            i = 2 * int(rng.integers(17, 25)) + 1
            r = k0 * i - int(rng.integers(0, 4))
            for _depth in range(3):
                F = Field(mk, L, h, m, j0, H0, H1, tmax, Hdom)
                k = int(F.G[i][r])
                t = W + int(rng.integers(0, 2))
                jj = cdiv(i + t + W + h, h)
                if k < 3 or jj * h + 1 > L - 20:
                    break
                mk[i][r] = mk[i + t][r + (k - 1) * t] = True
                T, dl = jj * h - i, jj * h - i - t
                low = cdiv(r + (k - 1) * T - dl, h) * h        # lowest height of the new run
                i, r = jj * h + 1, low + k - 1 + int(rng.integers(0, 2))
        out.append((PLANT + (0,), mk, Field(mk, L, h, m, j0, H0, H1, tmax, Hdom)))
    return out


def claim4(fields):
    ok = True
    pts = npairs = lowered = 0
    for (L, h, m, j0, H0, H1, tmax, p), mk, F in fields:
        band = np.zeros_like(mk)
        band[:, H0:H1] = mk[:, H0:H1]
        INC, OUT, _ = exact_speeds(band, L, F.H)
        top = F.H + 1
        ok &= F.altered_top < F.A - 1
        for i, g in F.G.items():
            ref = OUT[i] if i % h == 0 else INC[i]
            ok &= bool(np.all(ref[:top] <= g))              # no speed is claimed that is not attainable
            ok &= bool(np.all(g[i:] >= 2))
            ok &= bool(np.all(g * i <= np.arange(top) + h + i))   # g <= (r+h)/i + 1
            ok &= check_U(g, F.W, top) and check_I(g, F.W, top)
            pts += top
            lowered += int(np.sum(g < -((-np.arange(top)) // i)))
        ok &= check_C(F.G, sorted(F.G), top, F.kmax)
        for i1, r1, k, t in F.pairs:                        # Lemma: a marked pair forces g <= k-1
            T = t + F.W + 2 * h
            q = r1 + (k - 1) * T - h
            if k >= 3 and i1 + T in F.G and q < top:
                ok &= F.G[i1 + T][q] <= k - 1
                npairs += 1
    # negative control: lowering one row by one below the exact speed must be caught
    (L, h, m, j0, H0, H1, tmax, p), mk, F = fields[0]
    band = np.zeros_like(mk)
    band[:, H0:H1] = mk[:, H0:H1]
    _, OUT, _ = exact_speeds(band, L, F.H)
    g = F.G[F.last].copy()
    tight = np.nonzero(OUT[F.last][: F.H + 1] == g)[0]
    g[tight[len(tight) // 2]] -= 1
    ctrl = not np.all(OUT[F.last][: F.H + 1] <= g)
    ok &= ctrl and npairs > 1000 and lowered > 1000
    report(4, ok, "%d generated fields, %d points. All speeds attainable, properties (C),(U),(I), caps, and %d "
           "marked pairs obeyed. Control (one speed too low) rejected: %s." % (len(fields), pts, npairs, ctrl))


# ---------------------------------------------------------------- claim 5: regularisation, calibration
def regularise(g, J, W):
    n = len(g)
    best = g.copy()
    for s in range(1, min(n, int(g.max()) * W // J + 2)):
        cand = np.full(n, INF, dtype=np.int64)
        cand[: n - s] = g[s:] + cdiv(J * s, W)
        best = np.minimum(best, cand)
    return best


def calibration(G, h, W, tmax, box, rng, shift=True):
    """Integer weights w(i,r,t).  Returns (S, A, E, D, Ebound_ok).  Identity: S = A - E + D
    with E, D >= 0 (E: k > G(X), D: k < G(X)), hence S >= A - E."""
    i0, i1, r0, r1 = box
    H = len(next(iter(G.values())))
    c = rng.integers(1, 6, size=3)
    rr = np.arange(H)

    def w(i, r, t):
        ti = max(0, min(i - i0, i1 - i)) if i0 <= i <= i1 else 0
        tr = np.maximum(0, np.minimum(r - r0, r1 - r))
        return ti * np.minimum(tr, 40) * max(0, int(c[0]) * (tmax - t) + int(c[1]))

    S = A = E = D = 0
    eok = True
    for t in range(W, tmax + 1, 3):
        T = t + W + 2 * h
        for i in range(i0, i1 + 1):
            g, tg = G[i], G[i + T]
            sel = np.arange(r0, r1 + 1)
            k0 = g[sel]
            ww = w(i, sel, t)
            q = sel + (k0 - 1) * T - h
            S += int(np.sum(ww * (tg[q] >= k0)))
            q2 = sel + k0 * T - h
            e1 = tg[q2] >= k0 + 1
            E += int(np.sum(ww * e1))
            for k in range(2, int(k0.max())):
                D += int(np.sum(ww * ((k0 > k) & (tg[sel + (k - 1) * T - h] <= k - 1))))
            for extra in (2, 3, 5):                       # larger k never contribute
                q3 = sel + (k0 + extra - 1) * T - h
                eok &= bool(np.all(tg[q3] <= k0 + extra - 1))
            lo, hi = int((sel + k0 * T).min()), int((sel + k0 * T).max())
            eok &= int(np.sum(e1)) <= h * (int(tg[: hi + 1].max()) + 2 + Fr(hi - lo + 1 + h, W))
        for i in range(i0, i1 + T + 1):
            if i not in G:
                continue
            g = G[i]
            gm = int(g[: r1 + 1 + (int(G[i0][: r1 + 1].max()) + 2) * T].max())
            wy = w(i, rr, t)
            A += int(np.sum(w(i - T, rr - T + h, t)))      # k = 2
            for k in range(3, gm + 1):
                A += int(np.sum((g >= k) * (w(i - T, rr - (k - 1) * T + h, t) - wy)))
    return S, A, E, D, eok


def claim5(real, planted, synthetic, rng):
    fields = real + planted + synthetic
    tags = ["random"] * len(real) + ["planted"] * len(planted) + ["synthetic"] * len(synthetic)
    acts, loss = dict.fromkeys(tags, 0), dict.fromkeys(tags, 0)     # points with G < g, fields with E > 0
    ok = True
    nbad = npts = ncal = maxdeg = 0
    npos = 0
    for idx, ((L, h, m, j0, H0, H1, tmax, p), mk, F) in enumerate(fields):
        W = F.W
        J = [2, 3][idx % 2] if tags[idx] == "planted" else [2, 3, 5, 8][idx % 4]
        GJ = {i: regularise(g, J, W) for i, g in F.G.items()}
        top = F.H + 1 - (F.kmax * W // J + 2)
        for i, g in F.G.items():
            q = GJ[i]
            ok &= bool(np.all(q <= g)) and bool(np.all(q[i:top] >= 2))
            ok &= check_U(q, W, top) and check_I(q, W, top)
            for s in range(1, 3 * W, 2):
                ok &= bool(np.all(q[: top - s] <= q[s:top] + cdiv(J * s, W)))      # (D)
            for a, b in ((H0, H1), (0, top), (H0 + 17, H0 + 90)):
                bad = int(np.sum(q[a:b] < g[a:b]))
                ok &= bad * J <= W * (2 * int(g[a:b].max()) + Fr(2 * (b - a), W))
                nbad += bad
                acts[tags[idx]] += bad
                npts += b - a
        ok &= check_C(GJ, sorted(GJ), top, F.kmax)
        # degree of second marks
        for t0 in range(3):
            i = int(rng.integers(j0 * h + tmax, F.last - W - 2 * h))
            for z in rng.integers(H0, H1, size=40):
                ks = set()
                for t in range(W, tmax + 1):
                    for k in range(2, F.kmax):
                        r = z - (k - 1) * t
                        if r < H0:
                            break
                        T = t + W + 2 * h
                        if i - t >= j0 * h and GJ[i - t][r] == k and GJ[i - t + T][r + (k - 1) * T - h] >= k:
                            ks.add(k)
                if ks:
                    ok &= max(ks) - min(ks) <= 1 + cdiv(J * tmax, W)
                    maxdeg = max(maxdeg, max(ks) - min(ks))
        if idx % 2 == 0 or tags[idx] == "planted":
            low = H0 + 200 if tags[idx] == "planted" else H0
            box = (j0 * h, F.last - (tmax + W + 2 * h), low, low + 150)
            if box[1] - box[0] >= 2:                         # room for columns
                for G in (F.G, GJ):
                    S, A, E, D, eok = calibration(G, h, W, tmax, box, rng)
                    ok &= eok and S == A - E + D and D >= 0
                    ncal += 1
                    npos += E > 0
                    loss[tags[idx]] += E > 0
    # negative control: a field without property (C) violates the inequality
    (L, h, m, j0, H0, H1, tmax, p), mk, F = fields[0]
    fake = {i: np.where(np.arange(F.H + 1) >= 0, 2 + 3 * ((i // 7) % 2), 0) for i in F.G}
    box = (j0 * h, F.last - (tmax + F.W + 2 * h), H0, H0 + 150)
    S, A, E, D, eok = calibration(fake, h, F.W, tmax, box, rng)
    ctrl = not (eok and S >= A - E)
    ok &= ctrl and ncal >= 20 and nbad > 1000 and min(acts["planted"], acts["synthetic"]) > 0
    ok &= loss["planted"] > 0
    report(5, ok, "regularised fields keep (C),(U),(I),(D), bad points within the bound (%d of %d), spread of k at a "
           "second mark at most %d. Calibration identity exact on %d weighted fields (%d with offset loss). Control (not closed) fails: %s. "
           "Points moved by the regularisation: %s. Fields with offset loss: %s."
           % (nbad, npts, maxdeg, ncal, npos, ctrl, acts, loss))


# ---------------------------------------------------------------- claim 6: decoupling inequality
def exp_upper(x):
    """rational upper bound of exp(x), x a Fraction, |x| <= 20: exp(-y) <= 1/sum_{n<=60} y^n/n!."""
    y, s, term = abs(x), Fr(1), Fr(1)
    for n in range(1, 61):
        term = term * y / n
        s += term
    if x <= 0:
        return 1 / s
    return s + term * 2       # tail: ratio y/61 < 1/2


def exp_lower(x):
    return 1 / exp_upper(-x)


def claim6(rng):
    ok = True
    cnt = 0
    for t in range(40):
        n = 9
        pr = Fr(int(rng.integers(1, 6)), 10)
        allp = list(itertools.combinations(range(n), 2))
        sz = int(rng.integers(3, 14))
        S = [allp[i] for i in rng.choice(len(allp), size=sz, replace=False)]
        prob = Fr(0)
        for bits in range(2**n):
            if any((bits >> a) & 1 and (bits >> b) & 1 for a, b in S):
                continue
            c = bin(bits).count("1")
            prob += pr**c * (1 - pr) ** (n - c)
        mu = pr**2 * len(S)
        delta = sum(pr ** len(set(A) | set(B)) for A in S for B in S if A != B and set(A) & set(B))
        ok &= prob <= exp_upper(-mu + delta / 2)
        cnt += 1
    # negative control: without the overlap term the bound is false (star of 60 pairs, p = 1/5)
    pr, s = Fr(1, 5), 60
    star = 1 - pr + pr * (1 - pr) ** s
    ctrl = star > exp_upper(-pr**2 * s)
    ok &= ctrl
    report(6, ok, "P(no marked pair) <= exp(-mu+Delta/2) on %d random pair systems, exact enumeration. "
           "Control: exp(-mu) alone is violated by a star: %s." % (cnt, ctrl))


# ---------------------------------------------------------------- claim 1: constants
def claim1():
    x, y, b, a = sp.symbols("x y b a", positive=True)
    f = 2 * x - x**2
    l = f / (2 * y)
    F = l - b * sp.diff(l**2 / 2, x) - b**2 / 2 * sp.diff(l**2 / 2, y)      # continuum cost density
    bstar = sp.solve(sp.diff(F, b), b)
    ok = len(bstar) == 1 and sp.simplify(bstar[0] - y * sp.diff(f, x) / f) == 0
    ok &= sp.simplify(sp.diff(F, b, 2) - 2 * (f**2 / (8 * y**3))) == 0
    Fmin = sp.simplify(F.subs(b, bstar[0]))
    ok &= sp.simplify(Fmin * y - (f / 2 - sp.diff(f, x) ** 2 / 8)) == 0
    c = sp.integrate(sp.expand(sp.simplify(Fmin * y)), (x, 0, 1))
    ok &= c == sp.Rational(1, 6)
    lower = sp.Rational(1, 3) * c
    upper = sp.limit((a / 4 - sp.Rational(1, 12)) / 3, a, 1)
    ok &= lower == upper == sp.Rational(1, 18)
    # the curve of the upper half is the optimal curve of the lower half: b/y = f'/f
    bx = x * (2 - x) / (2 * (1 - x))
    ok &= sp.simplify(1 / bx - sp.diff(f, x) / f) == 0
    ctrl = sp.integrate(sp.expand(f / 2 - sp.diff(f, x) ** 2 / 4), (x, 0, 1)) != c      # wrong second-order term
    ok &= bool(ctrl)
    report(1, ok, "constants only: density minimum integrates to %s, lower half %s, upper half %s. "
           "The limit theorem itself is proved in proof.md, not by this program." % (c, lower, upper))


def main():
    rng = np.random.default_rng(20261229)
    claim1()
    claim2(rng)
    claim3(rng)
    fields = make_fields(rng, 3)
    planted = planted_fields(rng, 6)
    claim4(fields + planted)
    claim5(fields[::3], planted, make_fields(rng, 2, synthetic=True), rng)
    claim6(rng)
    good = len(RESULTS) == 6 and all(RESULTS.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
