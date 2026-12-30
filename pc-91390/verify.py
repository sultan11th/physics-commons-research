#!/usr/bin/env python3
"""Checker for the third term of p_c(Q_n, r).  Run: python3 -I verify.py  (from inside out/).  Needs mpmath and numpy.
Part A checks the finite certificates of certificate.json with interval arithmetic (Propositions F1 and F2 of proof.md).
Part B checks the combinatorial lemmas exactly on small cubes.  Limits n -> infinity rest on the written proof."""
import json, os, random, sys, time
from itertools import combinations
import numpy as np
from fractions import Fraction as Fr
from mpmath import iv, mp, mpf
iv.dps = 60; mp.dps = 60

def I(x):
    if isinstance(x, Fr): return iv.mpf(x.numerator) / iv.mpf(x.denominator)
    return iv.mpf(x)
def lo(x): return mpf(x.a)
def hi(x): return mpf(x.b)
def pt(x): return iv.mpf([x, x])

def phi(t):
    """(1+t)log(1+t)-t for an interval t inside [-1/100, 1/100]: seven series terms plus a remainder"""
    b = max(abs(lo(t)), abs(hi(t))); assert b <= mpf(1) / 100
    s = iv.mpf(0); w = t
    for i in range(2, 9):
        w = w * t; s += (w if i % 2 == 0 else -w) / (i * (i - 1))
    rem = hi(2 * pt(b) ** 9 / 72)
    return s + iv.mpf([-rem, rem])

def tail(N, k, p, want, c=8):
    """want='lo': lower bound of P(Bin(N,p)>=k).  want='hi': upper bound.  Needs k > Np. Returns an mpf."""
    D = p.denominator; a = p.numerator; Q = D - a            # p = a/D, 1-p = Q/D
    U = k * D - N * a                                        # u = k-Np = U/D exactly
    assert 0 < U and k < N
    iD = I(D); A = I(N * a) / iD; B = I(N * Q) / iD          # Np and N(1-p)
    sig = lo(iv.sqrt(A * I(Q) / iD)); y = lo(I(U) / iD) / sig
    g = max(1, int(sig / (c * max(y, mpf(1)))))
    tau = lambda j: I(U + j * D + Q) / (I(k + j + 1) * I(Q))
    def logpmf(j):
        """enclosure of log P(Bin(N,p)=k+j)"""
        u = I(U + j * D) / iD; k1 = I(k + j); k2 = I(N - k - j)
        st = iv.mpf([lo(1 / (12 * I(N) + 1) - 1 / (12 * k1) - 1 / (12 * k2)), hi(1 / (12 * I(N)) - 1 / (12 * k1 + 1) - 1 / (12 * k2 + 1))])
        return st - A * phi(u / A) - B * phi(-u / B) - iv.log(2 * iv.pi * k1 * k2 / I(N)) / 2
    tot = iv.mpf(0); j = 0; first = None
    while True:
        lb = logpmf(j); b = iv.exp(lb)
        if first is None: first = lo(lb)
        if first - hi(lb) > 14:
            if want == 'hi': tot += b / tau(j)
            break
        if want == 'lo':
            t = pt(hi(tau(j + g - 1))); assert hi(t) < 1
            tot += b * (1 - iv.exp(-g * t)) / t
        else:
            t = pt(lo(tau(j))); assert hi(t) < mpf(1) / 2
            tot += b * (1 - iv.exp(-g * (t + t * t))) / t
        j += g
    return lo(tot) if want == 'lo' else hi(tot)

def upper_ok(n, r, p, K, J, q, eta, l, log=None):
    """True if the certificate proves P_p(percolation) > 1/2 (Proposition F1).
    The tests 2r <= n, l <= n/4 and 4 M_1 <= r are stronger than F1 needs. They imply l <= n-r and M_1 < n."""
    if not (0 < p < 1 and 2 * r <= n and K >= 2 and J >= 1 and q >= 16 and q % 4 == 0 and 0 < eta < 1): return False
    M = lambda k: (K - k) * (J + 1) + q
    if M(1) * 4 > r: return False
    def step(N, t):                                   # lower bound of P(Bin(N,p) >= t)
        if t <= 0: return mpf(1)
        u = Fr(t) - N * p
        if u > 0: return tail(N, t, p, 'lo')
        d = -u                                        # P(Bin < t) <= Var/d^2
        if d == 0: return mpf(0)
        return max(mpf(0), lo(1 - I(N * p * (1 - p) / d ** 2)))
    om = step(n - M(1), r + M(1)); k = 1; hist = [om]
    while k < K:
        N = n - M(k + 1); t = r + M(k + 1)
        if om <= 0: return False
        o = pt(om)
        x = 2 * (-iv.log(o)) / J
        if hi(x) > 1: return False
        x = pt(max(hi(x), mpf(0)))
        nu = hi((1 / (I(N - J) * o) + x + x * x) / I(eta) ** 2)
        if nu >= 1: return False
        s = int(lo((1 - I(eta)) * I(N - J) * o))         # any integer 0 <= s <= (1-eta)(N-J)om is allowed in F1
        assert 0 <= s <= N
        om = lo((1 - pt(nu)) * pt(step(N - s, t - s))); k += 1; hist.append(om)
    if log is not None: log.extend(hist)
    beta = hi(1 - pt(om))
    if not beta < 1: return False
    beta = max(beta, mpf(10) ** -50)
    if 3 * (n // q) * q < 4 * r: return False
    # log of the bound on P(vertex inactive at round K+1)
    lf = iv.log(I(n) / q) + q * iv.log(iv.mpf(2)) + I(Fr(q, 4)) * iv.log(pt(beta))
    Kp = K + 1
    if not 1 <= l <= n // 4: return False
    # witness set: product_{j<l} (n-r+1-j)/(j+1) >= n^2 (n+1)^(2K')
    size = l * iv.log(I(n - r + 1 - l)) - sum((iv.log(iv.mpf(j)) for j in range(1, l + 1)), iv.mpf(0))
    if not lo(size - 2 * iv.log(I(n)) - 2 * Kp * iv.log(I(n + 1))) > 0: return False
    # 2^n * (n^l f)^(n^2) < 1/2   <=>  n log 2 + log 2 + n^2 (l log n + lf) < 0
    tot = I(n + 1) * iv.log(iv.mpf(2)) + I(n) ** 2 * (l * iv.log(I(n)) + lf)
    return bool(hi(tot) < 0)

def lower_ok(n, r, p, g1, d, ell, s):
    """True if the certificate proves P_p(percolation) < 1/2 (Proposition F2)"""
    if not (0 < p <= Fr(1, 2) and ell >= 2 and 1 <= s < g1 and d > ell and n >= 4 * ell + 6): return False
    g0 = g1 + (ell - 1) * d
    if g0 + s >= r: return False
    k = r - g0 - s
    if not Fr(k) > (n - s) * p: return False
    pi = pt(tail(n - s, k, p, 'hi')) * I(1 - p)
    lb = pt(min(mpf(0), hi(s * iv.log(I(n) * pi / I(g1 - s)))))     # log of the bound on P(0 in B_1)
    if not hi(lb) < 0: return False
    size = (ell - 1) * iv.log(I(Fr(d - ell, ell)))
    if not lo(size - iv.log(I(n)) - 4 * iv.log(I(n + 1))) > 0: return False
    PF = I(p) + pi + (ell - 1) * iv.exp((ell - 2) * iv.log(I(n)) + lb)
    ln = I(n) * (iv.log(iv.mpf(2)) + (ell - 1) * iv.log(I(n)) + lb)  # log of the bound on P(B_ell nonempty)
    if not hi(ln) < -10: return False
    return bool(hi(PF ** 2 + iv.exp(pt(max(hi(ln), mpf(-1000))))) < mpf(1) / 2)

# ---------------------------------------------------------------- Part A: certificates
def theta(n, r, p):
    """enclosure of sqrt(Lam)*(lam/sqrt(v)-sqrt(Lam)), lam=r-np, v=r(1-r/n), Lam=log(n^2/r)"""
    L = iv.sqrt(iv.log(I(Fr(n * n, r))))
    return L * (I(Fr(r) - n * p) / iv.sqrt(I(Fr(r) * (1 - Fr(r, n)))) - L)

def theta_star(n, r):
    return 1 - iv.log(2 * iv.pi) / 2 + iv.log(I(1 - Fr(r, n))) / 2

def delta_e(n, r, p):
    """enclosure of e*n*(1-p)*P(Bin(n,p)>=r)*z/sigma, where z/sigma=(r-np)/(np(1-p))"""
    P = iv.mpf([tail(n, r, p, 'lo'), tail(n, r, p, 'hi')])
    return iv.exp(iv.mpf(1)) * n * I(1 - p) * P * I((Fr(r) - n * p) / (n * p * (1 - p)))

# name: printed enclosure of theta_c, defined by p_c = r/n - (sqrt(v)/n)(sqrt(Lam) + theta_c/sqrt(Lam))
PRINTED = {
    'sqrt_1e30': ('0.06669', '0.08380'),
    'sqrt_1e40': ('0.07191', '0.07985'),
    'sqrt_1e60': ('0.07923', '0.08046'),
    'sqrt_1e100': ('0.07971', '0.08094'),
    'sqrt_1e300': ('0.08020', '0.08131'),
    'sqrt_1e1000': ('0.08048', '0.08152'),
    'fifth_1e60': ('-0.03461', '-0.03343'),
    'low_1e200': ('0.07989', '0.08095'),
    'half_1e40': ('-0.27915', '-0.27063'),
    'half_1e60': ('-0.26991', '-0.26880'),
    'half_1e200': ('-0.26723', '-0.26612'),
}

def frac(s):
    a, b = s.split('/'); return Fr(int(a), int(b))

def load():
    sys.set_int_max_str_digits(0)
    with open('certificate.json') as f: return json.load(f)

def check_cert(c):
    n, r = int(c['n']), int(c['r']); pm, pp = frac(c['p_minus']), frac(c['p_plus'])
    lw, up = c['lower'], c['upper']
    args_l = (int(lw['g1']), int(lw['d']), int(lw['ell']), int(lw['s']))
    args_u = (int(up['K']), int(up['J']), int(up['q']), frac(up['eta']), int(up['l']))
    ok = pm < pp and lower_ok(n, r, pm, *args_l) and upper_ok(n, r, pp, *args_u)
    # theta is decreasing in p, so p_minus <= p_c <= p_plus gives theta(p_plus) <= theta_c <= theta(p_minus)
    a, b = lo(theta(n, r, pp)), hi(theta(n, r, pm))
    return ok, a, b, (n, r, pm, pp, args_l, args_u)

def inside(a, b, printed):
    A, B = Fr(printed[0]), Fr(printed[1])
    return lo(I(A)) <= hi(I(A)) <= a and b <= lo(I(B))

# ---------------------------------------------------------------- tests of the enclosure functions
def test_enclosures(rng):
    ok = True
    with mp.workdps(90):
        ts = [mpf(1) / 100, -mpf(1) / 100, mpf(0)] + [mpf(rng.choice([-1, 1])) * mpf(10) ** (-rng.uniform(2, 40)) for _ in range(300)]
        for t in ts:
            t = mpf(mp.nstr(t, 30))
            e = phi(iv.mpf([t, t])); v = (1 + t) * mp.log1p(t) - t
            ok &= bool(lo(e) - mpf(10) ** -70 <= v <= hi(e) + mpf(10) ** -70)
        for _ in range(12):
            N = rng.randrange(4 * 10 ** 6, 10 ** 7); p = Fr(rng.randrange(150, 851), 1000)
            sig = float(N * p * (1 - p)) ** .5
            k = int(N * p) + 1 + int(rng.choice([0, rng.uniform(0, 1), rng.uniform(1, 6)]) * sig)
            P = mpf(p.numerator) / p.denominator
            b = mp.exp(mp.loggamma(N + 1) - mp.loggamma(k + 1) - mp.loggamma(N - k + 1) + k * mp.log(P) + (N - k) * mp.log(1 - P))
            s = mpf(0); j = k; rho = P / (1 - P)
            with mp.workdps(30):
                while b > s * mpf(10) ** -12: s += b; b = b * (N - j) / (j + 1) * rho; j += 1
            a, c = tail(N, k, p, 'lo'), tail(N, k, p, 'hi')
            ok &= bool(a <= s * (1 + mpf(10) ** -9) and s * (1 - mpf(10) ** -9) <= c and c - a < s * mpf('0.12'))
    return ok

# ---------------------------------------------------------------- Part B: exact checks on Q_4 (all 65536 initial sets)
class Cube4:
    def __init__(self):
        self.n = 4; self.size = 1 << 16
        cfg = np.arange(self.size, dtype=np.uint32)
        self.A = [((cfg >> v) & 1).astype(bool) for v in range(16)]
        self.wt = sum(a.astype(np.int64) for a in self.A)
        self.memo = {}
    def W(self, k, t, v, D):
        if k == 0: return np.zeros(self.size, bool)
        key = (k, t, v, D)
        if key not in self.memo:
            c = np.zeros(self.size, np.int8)
            for i in D: c += self.A[v ^ (1 << i)] | self.W(k - 1, t, v ^ (1 << i), tuple(x for x in D if x != i))
            self.memo[key] = c >= t
        return self.memo[key]
    def P(self, ev, p):
        """exact probability (Fraction) of an event given as a boolean array, or the mean of an integer array"""
        w = np.bincount(self.wt, weights=ev.astype(np.float64), minlength=17)      # integers below 2^53, exact
        return sum(int(x) * p ** j * (1 - p) ** (16 - j) for j, x in enumerate(w))
    def process(self, t, K):
        cur = self.A; out = [cur]
        for _ in range(K):
            cur = [cur[v] | (sum(cur[v ^ (1 << i)].astype(np.int8) for i in range(4)) >= t) for v in range(16)]; out.append(cur)
        return out

def binom_tail(N, k, p):
    from math import comb
    return sum(comb(N, j) * p ** j * (1 - p) ** (N - j) for j in range(max(k, 0), N + 1))

def test_upward():
    C = Cube4(); full = (0, 1, 2, 3); ok = True; ctl = False; cnt = 0
    ps = [Fr(1, 10), Fr(3, 10), Fr(1, 2)]
    for t in range(1, 5):
        true = C.process(t, 4)
        for k in range(1, 5):
            for m in range(1, 5):
                for D in combinations(full, m):
                    w = C.W(k, t, 0, D)
                    ok &= not np.any(w & ~true[k][0]); cnt += 1                         # Lemma 2(a)
                    for g in range(1, m + 1):
                        for G in combinations(D, g):
                            rest = tuple(x for x in D if x not in G)
                            ok &= not np.any(w & ~C.W(k, t - g, 0, rest)); cnt += 1      # Lemma 2(c)
                            ctl |= bool(np.any(w & ~C.W(k, t, 0, rest)))                 # control: threshold not lowered
    for t in range(1, 5):
        for k in range(0, 4):
            ch = [C.W(k, t, 1 << i, tuple(x for x in full if x != i)) for i in full]
            S = sum(c.astype(np.int64) for c in ch); W1 = C.W(k + 1, t, 0, full)
            for p in ps:
                g1 = C.P(C.W(k, t - 1, 0, (0, 1)), p) if k else Fr(0)                    # w_k(N-2, t-1)
                ok &= C.P(S * (S - 1), p) <= 12 * g1 ** 2; cnt += 1                      # second moment in Lemma 4
                for s0 in range(0, 5):                                                  # Lemma 3
                    ok &= C.P(W1, p) >= C.P(S >= s0, p) * binom_tail(4 - s0, t - s0, p); cnt += 1
                for i, j in combinations(full, 2):                                      # Lemma 2(d)
                    R = tuple(x for x in full if x not in (i, j))
                    a, b = C.W(k, t, 1 << i, R), C.W(k, t, 1 << j, R)
                    ok &= C.P(a & b, p) == C.P(a, p) * C.P(b, p); cnt += 1
    for c in range(1, 5):                                                               # Lemma 6
        H = [~C.A[1 << i] & (sum(C.A[(1 << i) ^ (1 << j)].astype(np.int8) for j in full) >= c) for i in full]
        for s in range(1, 5):
            for J in combinations(full, s):
                ev = np.logical_and.reduce([H[i] for i in J])
                for p in ps: ok &= C.P(ev, p) <= ((1 - p) * binom_tail(4 - s, c - s, p)) ** s; cnt += 1
    return ok, ctl, cnt

# ---------------------------------------------------------------- layered closed set and witness counts on Q_8..Q_10
def nb(x, n):
    idx = np.arange(1 << n); return sum(x[idx ^ (1 << i)].astype(np.int64) for i in range(n))

def outward(y, layers, n):
    """sizes of T_0={y}, T_{j+1}= neighbours of T_j at distance j+1 from y that lie in layers[j]"""
    T = {y}; out = []
    for j, L in enumerate(layers):
        T = {u ^ (1 << i) for u in T for i in range(n) if bin((u ^ (1 << i)) ^ y).count('1') == j + 1 and L[u ^ (1 << i)]}
        out.append(len(T))
    return out

def sets(A, n, r, g0, g1, d, ell):
    H = ~A & (nb(A, n) >= r - g0); B = [nb(H, n) >= g1]
    for _ in range(ell - 1): B.append(nb(B[-1], n) >= d)
    return H, B

def test_closed(seed, want=300):
    """Lemma 8 on random instances with B_ell empty and A_0 < F < everything.  Returns (all closed, number, control)"""
    rng = np.random.default_rng(seed); ok = True; closed = 0; ctl = False
    for _ in range(20000):
        if closed >= want: break
        n = int(rng.integers(8, 11)); A = rng.random(1 << n) < rng.uniform(.05, .35)
        r = int(rng.integers(4, n)); g1 = int(rng.integers(1, 4)); d = int(rng.integers(1, 5)); ell = int(rng.integers(2, 4))
        for g0 in (g1 - 1 + (ell - 1) * (d - 1), max(0, g1 - 2)):
            H, B = sets(A, n, r, g0, g1, d, ell)
            if B[-1].any(): continue
            F = A | H
            for x in B[:-1]: F = F | x
            if F.all() or not (F & ~A).any(): continue
            isclosed = not np.any(~F & (nb(F, n) >= r))
            if g0 >= g1 - 1 + (ell - 1) * (d - 1): ok &= isclosed; closed += 1
            elif not isclosed: ctl = True                                               # control: gap too small
    return ok, closed, ctl

def test_witness(seed, trials=300):
    """outward witness counts of Lemma 7 (layers) and Lemma 5 (inactive vertices)"""
    rng = np.random.default_rng(seed); ok = True; wit = 0; stab = 0
    for _ in range(trials):
        n = int(rng.integers(8, 11)); A = rng.random(1 << n) < rng.uniform(.02, .45)
        r = int(rng.integers(3, n)); g1 = int(rng.integers(1, 5)); d = int(rng.integers(1, 5)); ell = int(rng.integers(2, 5))
        H, B = sets(A, n, r, g1 + (ell - 1) * d, g1, d, ell)
        ys = np.flatnonzero(B[ell - 1])
        if len(ys):
            T = outward(int(ys[0]), [B[ell - 2 - j] for j in range(ell - 1)], n); lb = Fr(1); wit += 1
            for j, sz in enumerate(T): lb = lb * max(d - j, 0) / (j + 1); ok &= sz >= lb
        X = [A]
        for _j in range(6): X.append(X[-1] | (nb(X[-1], n) >= r))
        for l in (1, 2, 3):
            ys = np.flatnonzero(~X[2 + l])
            if len(ys):
                T = outward(int(ys[0]), [~X[2 + l - 1 - j] for j in range(l)], n); lb = Fr(1); stab += 1
                for j, sz in enumerate(T): lb = lb * max(n - r + 1 - j, 0) / (j + 1); ok &= sz >= lb
    return ok, wit, stab

# ----------------------------------------------------------------
def main():
    t0 = time.time(); rng = random.Random(9013666); res = {}
    C_lo, C_hi = '-0.08106146679532726', '-0.08106146679532725'
    Cst = iv.log(2 * iv.pi) / 2 - 1
    okC = lo(I(Fr(C_lo))) < lo(Cst) and hi(Cst) < hi(I(Fr(C_hi)))
    print('constant C = -(1-log(2 pi)/2) lies in [%s, %s]: %s' % (C_lo, C_hi, okC))
    enc = test_enclosures(rng); print('enclosure functions against 90 digit values and direct sums:', enc)
    certs = {c['name']: c for c in load()}; assert set(certs) == set(PRINTED)
    good = {}; dist = {}; crit = {}; keep = {}
    from multiprocessing import Pool                                     # at most 4 workers, the result does not depend on it
    with Pool(min(4, os.cpu_count() or 1)) as pool: jobs = pool.map(check_cert, [certs[x] for x in PRINTED], chunksize=1)
    for name, (ok, a, b, data) in zip(PRINTED, jobs):
        keep[name] = data
        good[name] = bool(ok and inside(a, b, PRINTED[name]))
        n, r, pm, pp = data[:4]; ts = theta_star(n, r)
        dist[name] = max(abs(a - hi(ts)), abs(b - lo(ts)), abs(a - lo(ts)), abs(b - hi(ts)))
        em, ep = delta_e(n, r, pm), delta_e(n, r, pp); crit[name] = (lo(em), hi(ep))
        print('%-10s theta_c in [%s, %s]  limit value %s  e*delta(p-)=%s  e*delta(p+)=%s  %s'
              % ((name,) + PRINTED[name] + (mp.nstr(mpf(ts.mid), 7), mp.nstr(mpf(em.mid), 5), mp.nstr(mpf(ep.mid), 5), 'ok' if good[name] else 'FAILED')), flush=True)
    # negative controls: exchanged densities must be rejected by both checks
    neg = True
    for name in ('sqrt_1e30', 'half_1e60'):
        n, r, pm, pp, al, au = keep[name]
        neg &= not lower_ok(n, r, pp, *al) and not upper_ok(n, r, pm, *au)
    print('negative control, exchanged densities rejected:', neg)
    up, c1, cnt = test_upward(); print('exact lemma checks on Q_4: %s (%d checks), control with unlowered threshold fails: %s' % (up, cnt, c1))
    clo, ncl, c2 = test_closed(1); print('closed sets on Q_8..Q_10: %s in %d nontrivial cases, control with a small gap fails: %s' % (clo, ncl, c2))
    wit, nw, ns = test_witness(2); print('witness counts on Q_8..Q_10: %s in %d layered and %d inactive cases' % (wit, nw, ns))
    lay = clo and wit and min(ncl, nw, ns) >= 100
    base = enc and neg and up and c1 and lay and c2
    sq = [x for x in PRINTED if x.startswith('sqrt')]
    # D_m/b_m = -theta_c*sqrt(1-1/m)
    ds = {}
    for x in sq:
        m = keep[x][1]; f = iv.sqrt(I(1 - Fr(1, m))); A, B = PRINTED[x]
        w = -iv.mpf([lo(I(Fr(A))), hi(I(Fr(B)))]) * f; ds[x] = w
    lim = {'sqrt_1e30': '0.015', 'sqrt_1e40': '0.0095', 'sqrt_1e60': '0.002', 'sqrt_1e100': '0.0015', 'sqrt_1e300': '0.001', 'sqrt_1e1000': '0.0009'}
    near = all(dist[x] < mpf(lim[x]) for x in sq)
    line = lambda i, ok, s: print('CLAIM %d: %s (%s)  %s' % (i, 'PASS' if ok else 'FAIL', 'full check, given F1 and F2' if i == 4 else 'finite checks only, limit not machine checked', s))
    res[1] = okC and near and base and all(good[x] for x in sq)
    line(1, res[1], 'tested: digits of C, and theta_c is within ' + ', '.join(lim[x] for x in sq) + ' of -C at m = ' + ', '.join(x[5:] for x in sq) + '. The limit m -> infinity is proved in proof.md, Theorem 1.')
    res[2] = base and good['low_1e200'] and good['fifth_1e60'] and dist['low_1e200'] < mpf('0.0013') and dist['fifth_1e60'] < mpf('0.0045')
    line(2, res[2], 'tested: theta_c within 0.0013 and 0.0045 of theta* at (n,r) = (1e200,1e60) and (5e60,1e60), and the lemmas on small cubes. The limit is proved in proof.md, Theorem 2.')
    res[3] = base and all(good.values()) and all(a < 1 + mpf('0.02') and b > 1 - mpf('0.02') and a < b for a, b in crit.values()) and all(abs(crit[x][i] - 1) < mpf('0.02') for x in crit for i in (0, 1))
    line(3, res[3], 'tested: e*delta is within 0.02 of 1 at both certified densities in every case. The sharp criterion delta = 1/e in the limit is proved in proof.md, Theorem 3.')
    res[4] = base and all(good[x] and hi(ds[x]) < 0 for x in sq)
    line(4, res[4], 'tested: the printed enclosures of theta_c, and D_m < 0, at m = ' + ', '.join(x[5:] for x in sq) + '.')
    hf = [x for x in PRINTED if x.startswith('half')]
    # majority form: p_c = 1/2 - sqrt(log n/n)/2 - kappa/sqrt(n log n), kappa -> (2-log 2pi)/4
    ks = []
    for x in hf:
        n, r, pm, pp = keep[x][:4]; ln = iv.log(I(n)); k = [(I(Fr(1, 2) - q) * iv.sqrt(I(n)) - iv.sqrt(ln) / 2) * iv.sqrt(ln) for q in (pp, pm)]
        ks.append((lo(k[0]), hi(k[1])))
    KP = {'half_1e40': ('0.03391', '0.03815'), 'half_1e60': ('0.03845', '0.03901'), 'half_1e200': ('0.03971', '0.04027')}
    kl = (2 - iv.log(2 * iv.pi)) / 4
    res[5] = base and all(good[x] for x in hf) and all(inside(a, b, KP[x]) for x, (a, b) in zip(hf, ks)) and lo(kl) > mpf('0.0405307') and hi(kl) < mpf('0.0405308')
    line(5, res[5], 'tested: kappa enclosures ' + ', '.join('%s: [%s, %s]' % ((x[5:],) + KP[x]) for x in hf) + ' for r = n/2, limit value in [0.0405307, 0.0405308]. The limit is proved in proof.md, Corollary 4.')
    print('time %.0f s' % (time.time() - t0)); return 0 if all(res.values()) else 1

if __name__ == '__main__':
    sys.exit(main())
