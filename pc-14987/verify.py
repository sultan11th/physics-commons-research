#!/usr/bin/env python3
"""Checks for: which lower bounds on the singular orbit force lambda*exp(z) to be non-ergodic.
Run: python3 -I verify.py     (numpy and mpmath, one core, about one minute)

The six claims are proved in proof.md. This program is not a proof of the asymptotic theorems.
It checks supporting statements (exact counting inequalities, lemmas on sample inputs, one true map)
and runs negative controls that must fail. Lemma 12 and the gaps between labels in Lemma 13 are not
tested here, because their scales are iterated exponentials. They rest on the written proof alone.
"""
import math, random, sys
from fractions import Fraction as F
import numpy as np
import mpmath as mp

random.seed(20261226)
RNG = np.random.default_rng(20261226)
results = {}
def report(n, checks, text):
    ok = all(c[1] for c in checks)
    for name, c, info in checks:
        print("   [%s] %s  %s" % ("ok" if c else "BAD", name, info))
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text)); sys.stdout.flush()
    results[n] = ok

# ---------------------------------------------------------------- common functions
def L(r): return mp.log(mp.log(r))
def M(j, r):                      # M_0(r)=r, M_{j+1}(r)=exp(L(r) M_j(L(r)))
    if j == 0:
        if r < mp.e: raise ValueError("domain")
        return mp.mpf(r)
    q = L(r)
    return mp.exp(q*M(j-1, q))
def h0(s):                        # density of e^t cos(phi)
    s = np.abs(np.asarray(s, float)); out = np.full(s.shape, (1-1/math.e)/math.pi)
    a = (s > 1e-9) & (s <= 1); b = (s > 1) & (s < math.e)
    out[a] = (np.arcsin(s[a])-np.arcsin(s[a]/math.e))/(math.pi*s[a])
    out[b] = np.arccos(s[b]/math.e)/(math.pi*s[b])
    out[s >= math.e] = 0
    return out

# ---------------------------------------------------------------- claim 1: forcing half
def dist(t, S): return min(abs(t-s) for s in S)
def claim1():
    ch = []
    # Lemma 10 on random data (u small enough for floats), S with doubling and clip zones
    def trial(clip=True, K=None):
        S = [0.0]; Z = []
        y = random.uniform(5, 50)
        while y < 1e12:
            b = random.uniform(4, y/2); S.append(y)
            Z.append((y, min(math.sqrt(y), math.exp(min(700, math.sqrt(b)))/b)))
            y *= 2*math.exp(random.expovariate(0.4))
        while True:
            u1 = math.exp(random.uniform(1, 26))
            if random.random() < .5: u1 = random.choice(S[1:])-math.exp(random.uniform(0, 10))
            if u1 >= math.e and not any(y <= u1 < y+z for y, z in Z): break
        d = dist(u1, S)
        if d < 1e-6: return None
        C1 = random.uniform(1, 3); K0 = math.exp(random.uniform(0, 12)) if K is None else K
        lo = max(math.log(d/C1), math.log(math.log(u1)/C1), 0); hi = math.log(d*K0)
        if hi < lo: return None
        u = random.uniform(lo, hi)
        E = min(u1/2, math.exp(random.uniform(-5, 26)))
        t = u1+random.choice([-1, 1])*E*random.choice([1, random.random()])
        if t < math.e: return None
        ds = 0.0 if any(y <= t < y+z/2 for y, z in Z) else dist(t, S)
        D = math.log(ds+math.log(t)); base = math.log(8*C1*K0)
        bound = base+max(0, math.log(E/math.log(u1)))
        if E <= math.exp(u)/(2*K0): bound = base
        return abs(D-u)-bound
    v = [x for x in (trial() for _ in range(200000)) if x is not None]
    ch.append(("decoder inequality (Lemma 10)", len(v) > 50000 and max(v) <= 1e-9,
               "%d random cases, largest excess %.3f" % (len(v), max(v))))
    # clip zones: an upper error (decoded value too large) is followed by a lower error (Lemma 11.4)
    bad = tot = 0
    for _ in range(100000):
        y = math.exp(random.uniform(12, 26)); lb = math.log(y)+random.uniform(0, 5)
        z = min(math.sqrt(y), math.exp(math.sqrt(lb**2))/lb**2)
        u1 = y-math.exp(random.uniform(0, 6)); e = random.uniform(-1, 1)*0.49*z
        t = u1+e
        ds = 0 if y <= t < y+z/2 else min(abs(t-y), t)
        if ds > 2*(y-u1)+2*math.log(y):
            tot += 1; bad += t >= u1
    ch.append(("overestimates come from below (Lemma 11.4)", tot > 1000 and bad == 0, "%d cases" % tot))
    # Lemma 3
    s = np.linspace(-3, 3, 1200001); h = h0(s)
    t = RNG.random(2000000); c = np.exp(t)*np.cos(2*np.pi*RNG.random(2000000))
    hist, ed = np.histogram(c, bins=60, range=(-3, 3), density=True)
    dev = np.max(np.abs(hist-h0((ed[1:]+ed[:-1])/2))[np.abs(np.abs((ed[1:]+ed[:-1])/2)-1) > .1])
    tv = np.abs(np.diff(h)).sum()
    ch.append(("density of Re (Lemma 3)", abs(h.sum()*(s[1]-s[0])-1) < 1e-5 and h.max() < .4 and tv < 1.6 and dev < .01,
               "sup %.4f, variation %.4f, histogram deviation %.4f" % (h.max(), tv, dev)))
    # counting inequality (4.8) and admissibility of the tops, exact, random configurations
    worst = F(0); okadm = True; n = 0
    for _ in range(4000):
        N = 160; B = sorted(random.sample(range(N), random.randint(1, 60))); A = {}; dl = {}
        for j in B:                 # random A_j, then the least violation-free depth range
            for _t in range(200):
                dj = random.randint(8, 14); a = random.randint(dj-1, dj+25)
                if not any(j+a+1-dj < l <= j+a-3 for l in B): A[j], dl[j] = a, dj; break
        B2 = [j for j in B if j in A]
        if not B2: continue
        # J_j must avoid the set used: B2 is a subset of B, so it does
        star = {j: max(l for l in B2 if l <= j+A[j]+1-dl[j]) for j in B2}
        reps = {}
        for j in B2:
            if star[j] not in reps or dl[j] < dl[reps[star[j]]]: reps[star[j]] = j
        lhs = sum(F(1, 2**A[j]) for j in B2); rhs = 4*sum(F(1, 2**dl[j]) for j in reps.values())
        worst = max(worst, lhs/rhs); n += 1
        # heights: H(top) = 2(j+A)+0.9 .. +3.3, worst case for every third one
        r = [reps[k] for k in sorted(reps)]
        for a, b in zip(r, r[3:]):
            okadm &= F(9, 10)+2*(b+A[b]-dl[b]) >= 2*(a+A[a])+F(33, 10)+1
    ch.append(("label counting (4.8), exact", worst <= 1 and okadm, "%d configurations, worst ratio %.4f" % (n, float(worst))))
    # negative control: without the separation property (B_iota avoids J_j) the count is false
    B = range(200); lhs = sum(F(1, 2**7) for j in B); rhs = 4*F(1, 2**8)   # one value j*, all A=7
    ch.append(("negative control: counting without separation fails", lhs > rhs, "%.3f > %.3f" % (lhs, rhs)))
    # two-step decoding of the start level for the model chain with exact big numbers
    mp.mp.prec = 80000
    y = [mp.mpf(v) for v in (3, 5, 9, 40, 2500, 23000)]; y.append(mp.exp(mp.mpf(50000)))
    b = [mp.mpf(0)]
    for v_ in y: b.append(b[-1]+v_)
    S = [mp.mpf(0)]+[y[i] for i in range(len(y)) if y[i] >= 2*b[i] and i > 0]
    def step(m, u):
        t = mp.mpf(random.getrandbits(64))/2**64
        ph = 2*mp.pi*mp.mpf(random.getrandbits(64))/2**64
        w = (y[m] if m else 0)+mp.exp(u+t)*mp.cos(ph)
        X = mp.floor(w)
        if X > 0: return 0, X
        k = next(i for i in range(1, len(b)) if b[i] >= -X)
        return k, b[k]+X
    def D(t): return mp.log(dist(t, S)+mp.log(t)) if t > mp.e else mp.mpf(0)
    def run(V, target=None):
        good = 0; T = 40
        for _ in range(T):
            m, u = step(0, mp.mpf(V))
            if u < 20: continue
            m, u2 = step(m, u)
            if u2 < 20: continue
            good += abs(D(D(u2))-(V if target is None else target)) <= 2.2
        return good/T
    g1, g2, g3 = run(4.5), run(9), run(4.5, 9)
    mp.mp.prec = 200
    ch.append(("two-step decoding of the start level within 2.2", min(g1, g2) >= .7 and g3 < .2,
               "V=4.5: %.2f, V=9: %.2f, negative control (V=4.5 read as 9): %.2f" % (g1, g2, g3)))
    report(1, ch, "supporting checks for claim 1 (decoder, density, counting step (4.8)). Proof: proof.md, Section 4")

# ---------------------------------------------------------------- claim 2: non-forcing half
def exit_tv(Rv, eu, nmax):
    """TV distance to uniform[0,R] of v=b_n-Xi, Xi>0, conditional on a left turn, plateau of nmax entries."""
    N = 400; v = (np.arange(N)+.5)*Rv/N; tot = np.zeros(N)
    top = min(nmax, int(math.e*eu/Rv)+2)
    for n in range(1, top+1): tot += h0((n*Rv-v)/eu)/eu
    mass = tot.sum()*Rv/N
    return np.abs(tot*2-1/Rv).sum()*Rv/N, mass
def claim2():
    ch = []; mp.mp.prec = 300
    ok = True; info = []
    for r0 in (32, 40, 75, 200):          # Lemma 16 for k=1,2,3 in logarithmic coordinates
        r0 = mp.mpf(r0); w0 = r0**2; t0 = mp.exp(r0/2); lr1 = t0-2*r0*w0; lw1 = 3*r0*w0
        ok &= 4*r0*w0 <= t0 and 2*mp.log(lr1) <= r0 <= 3*mp.log(lr1)
        ok &= lw1 <= lr1-mp.log(100) and lw1 <= lr1/16 and lw1 >= 6*mp.log(lr1)
        r1 = mp.exp(lr1); w1 = mp.exp(lw1)      # log t1 = r1/2, log r2 = t1-2 r1 w1, log w2 = 3 r1 w1
        lt1 = r1/2; ok &= mp.log(4*r1*w1) <= lt1
        ok &= mp.log(2*r1*w1)-lt1 <= -10**5; q2 = lt1-mp.mpf(10)**-9   # lt1-1e-9 <= q2=loglog r2 <= lt1
        lw2 = 3*r1*w1; ok &= 2*lt1 <= r1 and r1 <= 3*q2
        ok &= lw2 <= q2**2-mp.log(100)               # log M_1(r2) = q2^2
        ok &= mp.log(lw2) <= lt1-mp.log(17) and lw2 >= 6*lt1
        # k=3: log w3 = 3 r2 w2 <= log M_2(r3)-log 100, q3 = loglog r3 >= r2/2-1, log M_2(r3)=q3 M_1(q3)
        lhs = mp.log(3)+lw2                     # after dividing by r2
        rhs = -mp.log(3)+(q2*(1-mp.mpf(10)**-9))**2   # q3 >= r2/3 and loglog q3 >= q2(1-1e-9)
        ok &= lhs+1 <= rhs
        info.append(int(r0))
    ch.append(("width recursion (Lemma 16), k=1,2,3", bool(ok), "r_0 in %s" % info))
    # exit law of a plateau does not depend on the entry level
    ok = True; txt = []
    Rv = 50.0
    for ratio in (20, 100, 500, 2500):
        ds = []
        for f in (1, 1.7, 2.9, 7.3):
            eu = Rv*ratio*f; d, mass = exit_tv(Rv, eu, 10**9)
            ds.append(d*eu/Rv); ok &= d <= 2*1.6*Rv/eu+1e-3 and abs(mass-.5) < Rv/eu
        txt.append("%d: %.2f" % (ratio, max(ds)))
    ch.append(("merging on a plateau, TV <= 2 Var R e^{-u}", ok, "scaled TV per ratio e^u/R  "+", ".join(txt)))
    d, mass = exit_tv(Rv, Rv*500, 20)
    ch.append(("negative control: a short plateau does not merge", d > .5, "TV %.3f with 20 entries at ratio 500" % d))
    d1, _ = exit_tv(Rv, Rv*.1, 10**9)
    ch.append(("negative control: no overshoot, no merging", d1 > .5, "TV %.3f at ratio 0.1" % d1))
    # index walk on the stretch: P(visit p-1 with a left turn) >= 1/4, exact
    p = [F(0)]*60; p[0] = F(1)
    for i in range(1, 60): p[i] = (p[i-1]+(p[i-2] if i > 1 else 0))/2
    ch.append(("index walk visits p-1 with probability >= 1/2, exact", min(p) >= F(1, 2), "minimum %s" % min(p)))
    # oscillation recursion: divergence of sum 2^{-l} is what is needed
    o = 1.0
    for i in range(1, 2*10**6): o *= 1-2.0**-5/i
    o2 = 1.0
    for i in range(1, 10**6): o2 *= 1-2.0**-5/i**2
    ch.append(("oscillation recursion", o < .66 and o2 > .9, "divergent %.3f (still decreasing), summable %.3f" % (o, o2)))
    report(2, ch, "supporting checks for claim 2 (widths, plateau merging, index walk). Proof: proof.md, Sections 5 to 8")

# ---------------------------------------------------------------- claim 3: regular depth
def claim3():
    ch = []; worstA = F(0); worstB = F(0); n = 0
    for trial in range(120):
        K = 300; d = [1]*(K+1); cur = 1; rate = random.choice([0.01, .03, .1, .3])
        for k in range(1, K+1):
            if random.random() < rate: cur += random.randint(1, 3)
            d[k] = min(cur, max(1, k//4))
        for k in range(1, K+1): d[k] = max(d[k], d[k-1])
        k0 = 8
        w = [F(1, 2**d[k]*(d[k]+1)) for k in range(K+1)]
        best = [F(0)]*(K+1); pre = [F(0)]*(K+1)   # best admissible sum with last member k, integer heights
        for k in range(1, K+1):
            low = k-2*d[k]
            if low >= k0:
                best[k] = F(1, 2**d[k])+(pre[low-1] if low >= 1 else 0)
            pre[k] = max(pre[k-1], best[k])
        SA = sum(w[k0+1:]); worstA = max(worstA, pre[K]/SA)
        # greedy sequence of part (B)
        ks = [k0]
        while True:
            nx = next((k for k in range(ks[-1]+1, K+1) if k-2*d[k] >= ks[-1]+1), None)
            if nx is None: break
            ks.append(nx)
        SB = sum(w[ks[0]:ks[-1]]); g = sum(F(1, 2**d[k]) for k in ks)
        worstB = max(worstB, SB/(4*g)); n += 1
    ch.append(("part (A): best admissible sum <= sum 2^-d/(d+1), exact", worstA <= 1, "%d depth functions, worst ratio %.3f" % (n, float(worstA))))
    ch.append(("part (B): sum 2^-d/(d+1) <= 4 greedy sum, exact", worstB <= 1, "worst ratio %.3f" % float(worstB)))
    # negative control: overlapping intervals (gap condition dropped) break part (A)
    K = 300; dd = 6; s_all = F(K, 2**dd); s_w = F(K, 2**dd*(dd+1))
    ch.append(("negative control: without the gap condition (A) fails", s_all > s_w, "ratio %d" % (s_all/s_w)))
    # M_j: elasticity in [0,1], M_{j+1}<M_j<=r, M_j>=log r
    ok = True; mp.mp.prec = 300; c = 0
    def psi(j, v):                    # psi_j(v)=log M_j(e^v)
        if j == 0: return v
        return mp.log(v)*mp.exp(psi(j-1, mp.log(mp.log(v))))
    for _ in range(600):
        j = random.randint(0, 2)      # v=exp(q) with q=loglog r in D_{j-1}
        q = mp.mpf(random.uniform(1, 1e4)) if j == 0 else mp.mpf(random.uniform(2.72, 1e6))
        if j == 2: q = mp.exp(mp.exp(mp.mpf(random.uniform(2.72, 3.0))))
        v = mp.exp(q)
        h = v*mp.mpf(10)**-30; a = psi(j, v); el = (psi(j, v+h)-a)/h
        ok &= abs(el-mp.mpf(1)/2) <= mp.mpf(1)/2+mp.mpf(10)**-20 and a <= v and a >= mp.log(v)*(1-mp.mpf(10)**-40)
        if j: ok &= a < psi(j-1, v)
        c += 1
    ch.append(("Lemma 1 for M_0, M_1, M_2", bool(ok) and c > 300, "%d random arguments" % c))
    report(3, ch, "supporting checks for claim 3 (both sum comparisons, Lemma 1). Proof: proof.md, Section 9")

# ---------------------------------------------------------------- claims 4 and 5: explicit speeds
def claim4():
    mp.mp.prec = 300; ch = []; ok = True; m = mp.inf; cnt = 0
    for C in (0.5, 1, 2, 4):
        for lq1 in (3*C+3, 4*C+4, 12*C+6):          # q1 = loglog q, log q1 = lq1
            q1 = mp.exp(mp.mpf(lq1)); lq = mp.exp(q1) if q1 < 10**7 else None
            if lq is None: continue
            # loglog nu solves s - C log s = log q
            s = lq
            for _ in range(200): s = lq+C*mp.log(s)
            ok &= s <= lq+C*mp.log(2*lq)            # log nu <= q (2 log q)^C
            # M_j(r)=exp(q M_{j-1}(q)), log M_{j-1}(q)=q1 M_{j-2}(q1) with M_{j-2}(q1)>=log q1 for every j>=2
            margin = q1*mp.log(q1)-C*mp.log(2*lq); m = min(m, margin); ok &= margin > 0
            for j in (2, 3):
                try: ok &= q1*M(j-2, q1) >= q1*mp.log(q1)*(1-mp.mpf(10)**-40)
                except ValueError: pass
            cnt += 1
    ch.append(("N_G(r) < M_j(r) for all admissible j >= 2", bool(ok) and cnt >= 8, "%d pairs (C,r), least margin %.1f" % (cnt, float(m))))
    ok = all(mp.mpf(a)*x >= x/mp.log(x) for a in (.5, .1, .02) for x in (mp.exp(1/mp.mpf(a))*f for f in (1, 2, 1e3, 1e30)))
    ch.append(("exp(exp(n^a)) lies above the C=1 speed for log n >= e^{1/a}", bool(ok), ""))
    s1 = sum(F(1, 2**math.ceil(2*math.log2(k))) for k in range(2, 20000))
    ch.append(("sum 2^-d for d=ceil(2 log2 k) converges", s1 <= 1, "partial sum %.4f <= sum k^-2" % float(s1)))
    # negative control: the slower speed of claim 5 must violate N_G < M_3
    q1 = mp.exp(mp.exp(mp.mpf(6))); ctl = q1**2 < q1*M(1, q1)
    ch.append(("negative control: the speed of claim 5 is not below M_3", not ctl, ""))
    report(4, ch, "supporting checks for claim 4 (comparison of N_G with M_j at sample points). Proof: proof.md, Section 9")
def claim5():
    mp.mp.prec = 300; ch = []; ok = True
    for eps in (1, .5, .2, .1, .05):
        s0 = 2.72                               # M_1(q1) needs loglog q1 >= e
        while np.any(np.arange(s0, s0+30, .01)**2 > eps*np.exp(np.arange(s0, s0+30, .01))-math.log(2)): s0 += .1
        for s in (s0, s0+1, s0+3):                  # s = loglog q1
            q1 = mp.exp(mp.exp(mp.mpf(s)))
            ok &= q1*M(1, q1) <= q1**(1+mp.mpf(eps))/2
    ch.append(("N_G(r) >= M_3(r)", bool(ok), "eps in 1, .5, .2, .1, .05"))
    # (log n)^beta below the speed: (1-beta) e^tau >= tau^2 with tau=logloglog n
    ok = all((1-be)*math.exp(t) >= t*t for be in (.1, .5, .9, .99) for t in np.arange(9.5, 60, .1))
    ch.append(("E_3((log n)^beta) lies below", ok, "tau >= 9.5, beta <= .99"))
    # critical depth: partial sums over dyadic blocks in x=log2 k
    def block(eps, a, b, shift=0):   # sum over k in [2^x,2^(x+1)) ~ ln2/( (log2 x)^(1+eps) x )
        x = np.arange(a, b, dtype=float); return float((math.log(2)/(x*np.log2(x)**(1+eps))).sum())
    div = [block(0, 2**(2**i), 2**(2**(i+1))) for i in range(1, 5)]
    con = [block(1, 2**(2**i), 2**(2**(i+1))) for i in range(1, 5)]
    ch.append(("critical depth: equal doubling blocks without eps, geometric decay with eps=1",
               min(div[1:]) > .8*div[1] and all(con[i+1] < .65*con[i] for i in range(1, 3)), "%s / %s" % (["%.3f" % v for v in div], ["%.3f" % v for v in con])))
    q1 = mp.exp(mp.exp(mp.mpf(6)))
    ch.append(("negative control: the speed of claim 4 (C=3) is below M_3", 3*(q1+1) < q1*M(1, q1), ""))
    report(5, ch, "supporting checks for claim 5 (comparison of N_G with M_3 at sample points, block sums). Proof: proof.md, Section 9")

# ---------------------------------------------------------------- claim 6: true maps
def claim6():
    ch = []; mp.mp.prec = 2600
    Y = [5, 9, 30, 30, 30, 30, 90, 90, 200, 200]; Y += [300]*3
    k = [int(mp.ceil(mp.exp(v)/(2*mp.pi))) for v in Y]; n = len(k)
    # truncated contraction: the last coordinate is set to 0 and drops out at the rate of the contraction
    lk = [mp.log(mp.mpf(v)/k[0]) for v in k]
    xi = [lk[min(i+1, n-1)] for i in range(n)]
    for _ in range(900):
        z1 = mp.log(1+xi[0]/(2j*mp.pi*k[0]))
        new = [lk[i+1]+mp.log(1+xi[i+1]/(2j*mp.pi*k[i+1]))-z1 for i in range(n-1)]+[xi[n-1]]
        dlt = max(abs(a-b_) for a, b_ in zip(new, xi)); xi = new
        if dlt < mp.mpf(2)**-2500: break
    s = [2j*mp.pi*k[i]+xi[i] for i in range(n)]; lam = s[0]
    z = mp.mpc(0); err = 0; orb = [z]
    for i in range(n-1):
        z = lam*mp.exp(z); orb.append(z); err = max(err, abs(z-s[i])/abs(s[i]))
    ybad = max(abs(mp.log(abs(orb[i+1]))-Y[i])-(3+Y[i+1])*mp.exp(-Y[i])*7 for i in range(n-1))
    ch.append(("prescribed orbit (Lemma 15), true forward orbit of 0", err < mp.mpf(10)**-60 and ybad < 0,
               "%d iterates, relative error %s, max |s_n| = e^%d" % (n-1, mp.nstr(err, 3), max(Y))))
    c = mp.log(abs(lam)); y = [mp.log(abs(orb[i])) for i in range(1, n)]; b = [mp.mpf(0)]
    for v in y: b.append(b[-1]+v)
    worst = 0; worst2 = 0; cnt = 0
    for _ in range(400):
        nn = random.randint(1, 9)
        tau = random.uniform(3, float(y[nn-1])-1)
        x = b[nn-1]+tau; t = mp.mpf(random.random()); ph = mp.mpf(random.random())*2*mp.pi
        w = mp.mpc(-x+t, ph+2*mp.pi*random.randint(-50, 50)); z = w; sh = 0
        for i in range(nn+1):
            z = lam*mp.exp(z)
            if i < nn: sh = max(sh, abs(z-orb[i]))
        ex = b[nn]-x+c+t
        dv = abs(mp.log(abs(z-orb[nn]))-ex)
        arg = mp.arg((z-orb[nn])/(lam*mp.exp(w)*mp.fprod(orb[1:nn+1])))
        worst = max(worst, float(max(dv, abs(arg))*mp.exp(tau))); worst2 = max(worst2, float(sh*mp.exp(tau)))
        cnt += 1
    la = float(abs(lam))
    ch.append(("landing law (Lemma 6), distortion <= C e^{-tau}", worst < 5*la*math.e and worst2 < 5*la*math.e,
               "%d landings, max distortion*e^tau %.2f, max shadowing*e^tau %.2f, |lambda|=%.1f" % (cnt, worst, worst2, la)))
    # negative control: landing predicted at the wrong index
    x = b[4]+10; w = mp.mpc(-x+.3, 1.1); z = w
    for i in range(6): z = lam*mp.exp(z)
    good = abs(mp.log(abs(z-orb[5]))-(b[5]-x+c+.3)); wrong = abs(mp.log(abs(z-orb[5]))-(b[4]-x+c+.3))
    ch.append(("negative control: wrong landing index is rejected", good < .1 and wrong > 5, "%.2g against %.2f" % (good, wrong)))
    # boxes: exact mass count of an annulus, error of order e^{-u}
    vals = []
    for u in (4, 5, 6):
        R0, R1 = math.exp(u), math.exp(u+1); X = np.arange(-int(R1)-1, int(R1)+1)
        Kk = np.arange(-int(R1/6.28)-2, int(R1/6.28)+2); g = 6; tv = 0
        gx = (np.arange(g)+.5)/g
        for kk in Kk:
            xx = X[:, None, None]+gx[None, :, None]; yy = 2*math.pi*(kk+gx[None, None, :]); r2 = xx**2+yy**2
            dens = np.where((r2 >= R0**2) & (r2 < R1**2), 1/(2*math.pi*r2), 0)
            tv += (np.abs(dens-dens.mean(axis=(1, 2), keepdims=True)).sum())*2*math.pi/g**2
        vals.append(tv*R0)
    ch.append(("boxes against annuli (Lemma 4), TV*e^u bounded", max(vals) < 12 and max(vals)/min(vals) < 1.3, "%s" % ["%.2f" % v for v in vals]))
    report(6, ch, "supporting checks for claim 6 (one true map in high precision, boxes). Proof: proof.md, Sections 2 and 5")

only = [int(a) for a in sys.argv[1:]]       # optional: run some claims only (then the exit code is 1)
for i, fn in enumerate((claim1, claim2, claim3, claim4, claim5, claim6), 1):
    if not only or i in only: fn()
print("PASS means that the supporting checks passed. The theorems are proved in proof.md, not by this program.")
print("ALL PASS" if all(results.values()) and len(results) == 6 else "SOME CLAIM FAILED")
sys.exit(0 if all(results.values()) and len(results) == 6 else 1)
