#!/usr/bin/env python3
"""Checker for: step free energy and (001) facet of the 3D Ising model below beta_c(2).
Run inside this folder:  python3 -I verify.py      (reads certificate.json)
Needs numpy and mpmath.  Exit code 0 only if every claim passes.

Floating point.  Every partition function is a sum of products of positive numbers, evaluated with
positive additions and multiplications only.  Section 8 of proof.md derives the allowances used here:
  EZ   relative error of a partition function computed by the transfer method
  EL   absolute error of rlog on arguments with binary exponent at most 200
  EE   relative error of rexp on [-700, 0]
"""
import os; os.environ.setdefault('OMP_NUM_THREADS', '1')
import sys, json, time, math, itertools
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
mp.mp.dps = 50
U = 2.0**-53
EZ, EL, EE = 4e-13, 1e-13, 1e-14
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()

# ---------------------------------------------------------------- elementary functions with proved error
LN2 = float(mp.log(2)); SQ = math.sqrt(0.5)
def rlog(x):
    x = np.asarray(x, float)
    if not (np.isfinite(x).all() and (x > 0).all()): raise ValueError('rlog domain')
    m, e = np.frexp(x); lo = m < SQ; m = np.where(lo, 2*m, m); e = np.where(lo, e-1, e)
    if np.abs(e).max() > 200: raise ValueError('rlog range')
    t = (m-1)/(m+1); s = t*t; p = np.zeros_like(s)
    for k in range(12, -1, -1): p = p*s + 1.0/(2*k+1)
    return e*LN2 + 2*t*p
def rexp(x):
    x = np.asarray(x, float)
    if not ((x <= 0).all() and (x >= -700).all()): raise ValueError('rexp range')
    n = np.rint(x/LN2); hi = 0.693147180369123816490; lo = 1.90821492927058770002e-10     # hi has 33 bits, n*hi exact
    r = (x-n*hi)-n*lo; p = np.ones_like(r)
    for k in range(16, 0, -1): p = p*r/k + 1.0
    return np.ldexp(p, n.astype(int))
def qval(b):
    """double nearest to exp(-2 b), b rational"""
    return float(mp.exp(-2*mp.mpf(b.numerator)/b.denominator))
BC2 = mp.log(1+mp.sqrt(2))/2
BC2_UP = Fr(int(mp.ceil(BC2*10**15)), 10**15)
def frac(x): return Fr(x[0], x[1]) if isinstance(x, list) else Fr(x)
def down(x, d): return math.floor(x*10**d)/10**d

# ---------------------------------------------------------------- truncated second difference of log Z on a W x L box
def dext(W, L):
    d = np.zeros((L, W), int); d[0] += 1; d[-1] += 1; d[:, 0] += 1; d[:, -1] += 1; return d
def powers(q, n=8):
    out = [np.ones_like(q)]
    for _ in range(n-1): out.append(out[-1]*q)
    return np.stack(out, 0)
def sweep(v, rows, W, q, pw, first):
    """add rows (N, r, W) of field exponents; v has shape (N, nb, 2^W); bit = 1 means spin minus"""
    N, nb = rows.shape[0], len(q); Q = q[None, :, None, None]
    for r in range(rows.shape[1]):
        for c in range(W):
            v = v.reshape(N, nb, 1 << (W-1-c), 2, 1 << c); s0 = v[:, :, :, 0, :]; s1 = v[:, :, :, 1, :]
            if first: p, m = s0, s0
            else: p, m = s0+Q*s1, Q*s0+s1
            n = np.stack([p, m*pw[rows[:, r, c]][:, :, None, None]], axis=3)
            if c:
                n = n.reshape(N, nb, 1 << (W-1-c), 2, 2, 1 << (c-1)); n[:, :, :, 0, 1, :] *= Q; n[:, :, :, 1, 0, :] *= Q
            v = n
        v = v.reshape(N, nb, 1 << W); first = False
    return v
def fourZ(W, L, x, y, fld, q):
    """Z with field 0 or 2 beta (fx, fy in {0,1}) at x and y, plus ring, field 2 beta where fld = 1 and 0 where fld = 0.
    A minus spin with field f*beta gets q^f, a frustrated bond gets q, so Z is normalized by exp(beta*(bonds+fields))."""
    q = np.asarray(q); nb = len(q); pw = powers(q); d = dext(W, L); t = d[None]+2*fld; (x0, y0), (x1, y1) = x, y
    assert y1 > y0
    t[:, y0, x0] = d[y0, x0]; t[:, y1, x1] = d[y1, x1]; N = len(t)
    u, iu = np.unique(t[:, :y0+1].reshape(N, -1), axis=0, return_inverse=True); iu = iu.ravel()
    F = sweep(np.ones((len(u), nb, 1 << W)), u.reshape(len(u), y0+1, W), W, q, pw, True)
    w, iw = np.unique(t[:, y1:][:, ::-1].reshape(N, -1), axis=0, return_inverse=True); iw = iw.ravel()
    B = sweep(np.ones((len(w), nb, 1 << W)), w.reshape(len(w), L-y1, W), W, q, pw, True)
    bit = np.arange(1 << W); q2 = pw[2][None, :, None]; Q = q[None, :, None, None]
    mx = np.where((bit >> x0 & 1)[None, None] == 1, q2, 1.0); my = np.where((bit >> x1 & 1)[None, None] == 1, q2, 1.0)
    out = {}
    for fx in (0, 1):
        v = F*mx if fx else F; im = iu
        if y1-y0 > 1:
            key = np.concatenate([iu[:, None], t[:, y0+1:y1].reshape(N, -1)], 1)
            um, im = np.unique(key, axis=0, return_inverse=True); im = im.ravel()
            v = sweep(v[um[:, 0]], um[:, 1:].reshape(len(um), y1-y0-1, W), W, q, pw, False)
        K = len(v)
        for c in range(W):
            v = v.reshape(K, nb, 1 << (W-1-c), 2, 1 << c); s0 = v[:, :, :, 0, :]; s1 = v[:, :, :, 1, :]
            v = np.stack([s0+Q*s1, Q*s0+s1], axis=3)
        v = v.reshape(K, nb, 1 << W)
        for fy in (0, 1):
            BB = B*my if fy else B; o = np.empty((N, nb))
            for s in range(0, N, 4096): o[s:s+4096] = np.einsum('ijk,ijk->ij', v[im[s:s+4096]], BB[iw[s:s+4096]])
            out[fx, fy] = o
    return out
def dlow(W, L, x, y, fld, ba, bb, eps):
    """rigorous lower bound, for all beta in [ba, bb], of the integral of the truncated two point function over
    the two fields in [0, 2 beta] (difference of convex functions, Section 8.1)"""
    Z = fourZ(W, L, x, y, fld, [qval(b) for b in (ba, bb, ba-eps, bb+eps)]); r = float((bb-ba)/(2*eps))
    C1 = rlog(Z[1, 1]*Z[0, 0]); C2 = rlog(Z[1, 0]*Z[0, 1]); mid = .5*(C2[:, 0]+C2[:, 1])
    lo = np.minimum.reduce([C1[:, 0]-C2[:, 0], C1[:, 1]-C2[:, 1], C1[:, 0]+r*(C1[:, 0]-C1[:, 2])-mid, C1[:, 1]-r*(C1[:, 3]-C1[:, 1])-mid])
    return lo - (4+4*r)*(2*EZ+EL+1e-13)

# ---------------------------------------------------------------- hyperedges
D9 = [(0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (3, 3)]
def image(p, k):
    a, b = p
    if k & 1: a = -a
    if k & 2: b = -b
    return (b, a) if k & 4 else (a, b)
def orbit(pts):
    out = set()
    for k in range(8):
        P = [image(p, k) for p in pts]; a = min(p[0] for p in P); b = min(p[1] for p in P)
        out.add(tuple(sorted((x-a, y-b) for x, y in P)))
    return out
def terms(shapes, dx, dy):
    """D_xy phi_Q = 1{T all +}+1{T all -} for Q = {x,y} u T, T nonempty, and 2 for T empty"""
    acc, const = {}, 0.0
    for pts, c in shapes:
        for O in orbit(pts):
            S = set(O)
            for p in O:
                if (p[0]+dx, p[1]+dy) in S:
                    T = frozenset((a-p[0], b-p[1]) for a, b in O if (a, b) != p and (a, b) != (p[0]+dx, p[1]+dy))
                    if T: acc[T] = acc.get(T, 0.0)+c
                    else: const += 2*c
    return const, acc
def upper(const, Tm, w, Mp, Mm, core):
    """upper bound of the hyperedge side when the sites Mp are +, the sites Mm are - and the others are free"""
    N = len(Mp); n0 = np.full(N, const); wp = np.zeros((N, core)); wm = np.zeros((N, core))
    for t, ww in zip(Tm, w):
        hp = (Mp & t) != 0; hm = (Mm & t) != 0; free = t & ~(Mp | Mm); und = free != 0
        n0[~(hp & hm) & (~und | (~hp & ~hm))] += ww
        for h, a, b in ((hp & ~hm & und, wp, wm), (hm & ~hp & und, wm, wp)):
            i = np.nonzero(h)[0]
            if len(i) == 0: continue
            sites = [k for k in range(core) if t >> k & 1]; f = free[i]; sc = np.full((len(i), len(sites)), -1e9)
            for j, k in enumerate(sites):
                ok = (f >> k & 1) == 1; sc[ok, j] = (b[i, k]-a[i, k])[ok]
            a[i, np.array(sites)[sc.argmax(1)]] += ww
    return n0+np.maximum(wp, wm).sum(1), np.minimum(wp, wm), wp+wm
def dominate(shapes, disp, box, ba, bb, eps, cap=3*10**6):
    """branch and bound proof of D_xy M_P >= sum c_Q D_xy phi_Q for all patterns and all beta in [ba, bb]
    returns (ok, nodes, smallest slack)"""
    dx, dy = disp; W, L = box; const, acc = terms(shapes, dx, dy); x0 = (W-1-dx)//2; y0 = (L-1-dy)//2
    near = lambda a, b: min(math.hypot(a, b), math.hypot(a-dx, b-dy)); rad = 3.2 if disp == (3, 3) else 2.3
    S = {p for T in acc for p in T} | {(i-x0, j-y0) for i in range(W) for j in range(L) if near(i-x0, j-y0) <= rad}
    S = sorted(S-{(0, 0), (dx, dy)}); core = len(S); ci = {p: i for i, p in enumerate(S)}; assert core < 62
    items = sorted(acc.items(), key=lambda z: -z[1])
    Tm = np.array([sum(1 << ci[p] for p in T) for T, _ in items], dtype=np.int64); w = np.array([c for _, c in items])
    big = max([const]+list(acc.values())); prox = np.array([math.exp(-near(*p)) for p in S])*big
    tot0 = np.array([sum(c for T, c in acc.items() if p in T) for p in S])
    cx = np.array([x0+p[0] for p in S]); cy = np.array([y0+p[1] for p in S])
    if min(cx.min(), cy.min()) < 0 or cx.max() >= W or cy.max() >= L: return False, 0, 0.0
    cache = {}
    def half(M):
        """field 0 on the sites of M, 2 beta on all other sites (allowed by GHS)"""
        new = np.array([m for m in np.unique(M).tolist() if m not in cache], dtype=np.int64)
        for s in range(0, len(new), 20000):
            nn = new[s:s+20000]; f = np.ones((len(nn), L, W), int); f[:, cy, cx] = 1-((nn[:, None] >> np.arange(core)) & 1)
            cache.update(zip(nn.tolist(), dlow(W, L, (x0, y0), (x0+dx, y0+dy), f, ba, bb, eps)))
        return np.array([cache[m] for m in M.tolist()])
    Mp = np.array([1 << int((tot0+prox).argmax())], dtype=np.int64); Mm = np.zeros(1, np.int64)      # global flip symmetry
    nodes, slack = 0, 9.0
    while len(Mp):
        nodes += len(Mp); d = half(Mp)+half(Mm); up, amb, tot = upper(const, Tm, w, Mp, Mm, core)
        fkg = up == 0; ok = (d-up > 1e-9) | fkg                                  # up = 0 is closed by FKG, D_xy M >= 0
        if (ok & ~fkg).any(): slack = min(slack, (d-up)[ok & ~fkg].min())
        Mp, Mm, amb, tot = Mp[~ok], Mm[~ok], amb[~ok], tot[~ok]
        if len(Mp) == 0: break
        und = ((Mp | Mm)[:, None] >> np.arange(core) & 1) == 0
        if not und.any(1).all() or nodes > cap: return False, nodes, float((d-up).min())
        b = np.int64(1) << np.where(und, 3*amb+tot+prox, -1).argmax(1).astype(np.int64)
        Mp, Mm = np.concatenate([Mp | b, Mp]), np.concatenate([Mm, Mm | b])
    return True, nodes, float(slack)

# ---------------------------------------------------------------- diamond decimation and torus criterion
SIT = [(a, b) for a in range(-3, 4) for b in range(-3, 4) if abs(a)+abs(b) <= 3]
INN = [p for p in SIT if abs(p[0])+abs(p[1]) <= 2]; BDY = [p for p in SIT if abs(p[0])+abs(p[1]) == 3]
hi = {p: i for i, p in enumerate(INN)}; bi = {p: i for i, p in enumerate(BDY)}
SIDE = [{(3, 0), (2, 1), (1, 2), (0, 3)}, {(0, 3), (-1, 2), (-2, 1), (-3, 0)}, {(-3, 0), (-2, -1), (-1, -2), (0, -3)}, {(0, -3), (1, -2), (2, -1), (3, 0)}]
REP = [((-3, 0), (-2, 0)), ((-2, -1), (-1, -1)), ((-2, -1), (-2, 0)), ((-2, 0), (-1, 0)), ((-1, -1), (-1, 0)), ((-1, 0), (0, 0))]
ORB = {frozenset((image(u, k), image(v, k))): i for i, (u, v) in enumerate(REP) for k in range(8)}
BONDS = [(p, q) for p in SIT for q in ((p[0]+1, p[1]), (p[0], p[1]+1)) if q in hi or q in bi]
assert len(BONDS) == 36 == len(ORB) and all(frozenset(e) in ORB for e in BONDS)
def folded(shapes, ba):
    """the potential of W_G as a combination of phi_S (Section 4.1), weights summed exactly in units of 2^-49"""
    acc = {}
    def add(S, n): S = frozenset(S); acc[S] = acc.get(S, 0)+n
    for pts, c in shapes:
        n = round(c*2**32); assert n == c*2**32 and len(pts) <= 16
        for O in orbit(pts):
            k = len(O)
            for dx in range(-7, 4):
                for dy in range(-7, 4):
                    Q = {(a+dx, b+dy) for a, b in O}; I = [p for p in Q if abs(p[0])+abs(p[1]) <= 3]
                    if len(I) < 2: continue
                    add(I, n << (17-(k-len(I))))
                    for g in SIDE:
                        J = Q & g
                        if len(J) >= 2: add(J, -(n << (16-(k-len(J)))))
    acc = {S: n/2**49 for S, n in acc.items() if n}
    for e in BONDS: acc[frozenset(e)] = acc.get(frozenset(e), 0.0)+2*ba
    return acc
def classes():
    x = np.arange(4096); best = x.copy()
    for k in range(8):
        y = np.zeros(4096, int)
        for i, p in enumerate(BDY): y |= ((x >> i) & 1) << bi[image(p, k)]
        best = np.minimum(best, np.minimum(y, 4095-y))
    return np.unique(best, return_inverse=True)
def logW(acc, reps):
    """log of the sum over the 13 inner spins, and an absolute error bound"""
    bm = np.array([sum(1 << bi[p] for p in S if p in bi) for S in acc]); hm = np.array([sum(1 << hi[p] for p in S if p in hi) for S in acc])
    w = np.array(list(acc.values())); out = []
    for b in reps:
        P = np.zeros(8192); M = np.zeros(8192); o = (bm & b) == bm; np.add.at(P, hm[o], w[o]); o = (bm & b) == 0; np.add.at(M, hm[o], w[o])
        for k in range(13):
            for A in (P, M): A = A.reshape(1 << (12-k), 2, 1 << k); A[:, 1, :] += A[:, 0, :]
        E = P+M[::-1]; m = E.max(); out.append(m+rlog(rexp(E-m).sum()))
    S = float(np.abs(w).sum())
    return np.array(out), (len(acc)+40)*4*U*S + 8300*U + 2*EE + EL + 1e-13
def second(R):
    mn, x = 9e9, np.arange(4096)
    for p in range(12):
        for q in range(p):
            z = x[(x >> p & 1 == 0) & (x >> q & 1 == 0)]; mn = min(mn, (R[z]+R[z | 1 << p | 1 << q]-R[z | 1 << p]-R[z | 1 << q]).min())
    return float(mn)
def decimate(shapes, ba, K):
    """lower bound of D_pq(log W_G - log W_K) over all pairs and patterns"""
    u, inv = classes(); G, e1 = logW(folded(shapes, ba), u); H, e2 = logW({frozenset(e): 2*K[ORB[frozenset(e)]] for e in BONDS}, u)
    return second((G-H)[inv])-4*(e1+e2)-1e-12
def torus(K):
    """lower bound of (Z00-Z01-Z10-Z11)/Z00 on the 18 site torus"""
    V, E = {}, []
    def red(p):
        a = p[0]+p[1]; b = p[0]-p[1]; n1 = -((3-a)//6); n2 = -((3-b)//6); a -= 6*n1; b -= 6*n2
        return ((a+b)//2, (a-b)//2), n1 % 2, n2 % 2
    for u, v in BONDS:
        A, a1, a2 = red(u); B, b1, b2 = red(v); E.append((V.setdefault(A, len(V)), V.setdefault(B, len(V)), a1 ^ b1, a2 ^ b2, K[ORB[frozenset((u, v))]]))
    assert len(V) == 18
    s = np.arange(1 << 18); sp = [1.0-2*(s >> i & 1) for i in range(18)]; Z = {}; top = sum(e[4] for e in E)
    for z in (0, 1):
        for w in (0, 1):
            e = np.zeros(1 << 18)
            for i, j, c1, c2, k in E: e += (-1)**(z*c1+w*c2)*k*sp[i]*sp[j]
            Z[z, w] = float(rexp(np.minimum(e-top-1e-12, 0)).sum())
    # relative error of each Z: exponent error 40*36*U*top < 1e-11, rexp, summation of 2^18 positive numbers
    err = 1e-11+EE+2**18*U
    return (Z[0, 0]*(1-err)-(Z[0, 1]+Z[1, 0]+Z[1, 1])*(1+err))/(Z[0, 0]*(1+err))

# ---------------------------------------------------------------- the claims
RES = {}
def claim(n, ok, text):
    RES[n] = bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}  [{time.time()-T0:.0f} s]", flush=True)

def patch_low(a, b):
    """lower bound of epsilon(beta) for beta in [a, b]"""
    n = np.arange(1 << 14); fr = [(i, j) for j in range(4) for i in range(4) if (i, j) not in ((1, 1), (1, 2))]
    f = np.zeros((1 << 14, 4, 4), int)
    for k, (i, j) in enumerate(fr): f[:, j, i] = n >> k & 1
    d = dlow(4, 4, (1, 1), (1, 2), f, a, b, Fr(1, 10**5)); return float((d+d[::-1]).min())/4
def axis_low(K):
    """rounded down value of 2K + log tanh K, increasing in K"""
    K = mp.mpf(K); return float(2*K+mp.log(mp.tanh(K)))-1e-15
def cover(start):
    """march over [start, beta_c(2)] with K(beta) > beta_c(2) on every step"""
    a, n, worst = start, 0, 9.0
    while a <= BC2_UP:
        gap = float(a)+patch_low(a, a)-float(BC2_UP)
        if gap <= 1e-7: return False, n, gap
        w = Fr(int(gap*.6*10**9)+1, 10**9); lo = patch_low(a, a+w); gap = float(a-BC2_UP)+lo-1e-15
        if gap <= 0: return False, n, gap
        worst = min(worst, gap); a += w; n += 1
    return True, n, worst

def planar_ratio(cells, J, minus):
    """r: ring spins - on `minus`, + elsewhere, over all +.  J(frozenset bond) gives the coupling.  Transfer over sites."""
    S = sorted(cells); idx = {p: i for i, p in enumerate(S)}
    def Z(neg):
        tot = np.zeros(1 << len(S)); s = np.arange(1 << len(S)); sp = [1.0-2*(s >> i & 1) for i in range(len(S))]
        for p in S:
            for q in ((p[0]+1, p[1]), (p[0]-1, p[1]), (p[0], p[1]+1), (p[0], p[1]-1)):
                k = J(frozenset((p, q)))
                if q in idx:
                    if q > p: tot += k*sp[idx[p]]*sp[idx[q]]
                else: tot += k*sp[idx[p]]*(-1.0 if q in neg else 1.0)
        return tot.max(), np.exp(tot-tot.max()).sum()
    a, b = Z(minus), Z(set()); return math.exp(a[0]-b[0])*a[1]/b[1]
def box3(Lx, Ly, N, beta, h):
    """log partition function in {0..Lx-1}x{0..Ly-1}x{-N..N-1} with boundary + at (x,z) iff z >= h(x)"""
    n = Lx*Ly; idx = {(i, j): i+Lx*j for i in range(Lx) for j in range(Ly)}; s = np.arange(1 << n); sp = [1.0-2*(s >> i & 1) for i in range(n)]
    intra = np.zeros(1 << n)
    for (i, j), k in idx.items():
        for q in ((i+1, j), (i, j+1)):
            if q in idx: intra += beta*sp[k]*sp[idx[q]]
    sg = lambda p, z: 1.0 if z >= h(p) else -1.0; q = math.exp(-2*beta); lg = 0.0
    v = np.exp(beta*sum(sg(p, -N-1)*sp[k] for p, k in idx.items()))
    for z in range(-N, N):
        e = intra.copy()
        for (i, j), k in idx.items():
            for p in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
                if p not in idx: e += beta*sg(p, z)*sp[k]
        v = v*np.exp(e); m = v.max(); v /= m; lg += math.log(m)
        if z < N-1:
            for k in range(n): v = v.reshape(-1, 2, 1 << k); v = np.stack([v[:, 0]+q*v[:, 1], q*v[:, 0]+v[:, 1]], 1)
            v = v.ravel(); lg += n*beta
    return lg+math.log((v*np.exp(beta*sum(sg(p, N)*sp[k] for p, k in idx.items()))).sum())
def finite_tests():
    """Theorem A(1) on small boxes against direct evaluation.  Returns (number of cases, largest lhs/rhs)."""
    worst, n = 0.0, 0; rng = np.random.default_rng(7)
    for beta in (.3, .4384, .6):
        eps = patch_low(Fr(str(beta)), Fr(str(beta)))
        for Lx, Ly in ((4, 4), (3, 3), (5, 2)):
            cells = {(i, j) for i in range(Lx) for j in range(Ly)}
            centre = {frozenset(e) for e in (((1, 1), (1, 2)), ((2, 1), (2, 2)), ((1, 1), (2, 1)), ((1, 2), (2, 2)))} if (Lx, Ly) == (4, 4) else set()
            J = lambda b: beta+eps if b in centre else beta
            ring = [(i, -1) for i in range(Lx)]+[(i, Ly) for i in range(Lx)]+[(-1, j) for j in range(Ly)]+[(Lx, j) for j in range(Ly)]
            tests = [lambda p: 1 if p[0] < 2 else 0, lambda p: 0 if p[0] < 2 else -1, lambda p: math.ceil(-(.7*p[0]+.3*p[1])+1)]
            rnd = {p: int(rng.integers(-1, 3)) for p in ring}; tests.append(lambda p: rnd.get(p, 0))
            for h in tests:
                top = max(abs(h(p)) for p in ring); N = top+2; lhs = math.exp(box3(Lx, Ly, N, beta, h)-box3(Lx, Ly, N, beta, lambda p: 0)); rhs = 1.0
                for k in range(1, top+1): rhs *= planar_ratio(cells, J, {p for p in ring if h(p) >= k})
                for k in range(0, -top, -1): rhs *= planar_ratio(cells, J, {p for p in ring if h(p) <= k-1})
                worst = max(worst, lhs/rhs); n += 1
    return n, worst

def self_test():
    """elementary functions and kernels against 50 digit arithmetic"""
    rng = np.random.default_rng(3); x = np.concatenate([np.exp(rng.uniform(-130, 130, 300)), [1.0, 1-2**-53, 1+2**-52, SQ, SQ*(1-1e-16), 2.0**-199, 2.0**199, .5, 2.0]])
    e1 = max(abs(mp.mpf(float(a))-mp.log(mp.mpf(float(b)))) for a, b in zip(rlog(x), x))
    y = np.concatenate([-rng.uniform(0, 700, 300), [0.0, -700.0, -1e-300, -1e-17, -.3465735902799726, -.3465735902799727]])
    e2 = max(abs(mp.mpf(float(a))/mp.exp(mp.mpf(float(b)))-1) for a, b in zip(rexp(y), y)); e3 = 0
    for W, L, X, Y in ((3, 4, (1, 1), (1, 2)), (4, 3, (1, 0), (2, 2)), (3, 4, (0, 0), (1, 3))):      # transfer method against enumeration at 50 digits
        fld = rng.integers(0, 2, (2, L, W)); b = Fr(4366, 10000); q = mp.exp(-2*mp.mpf(b.numerator)/b.denominator); Z = fourZ(W, L, X, Y, fld.copy(), [qval(b)]); d = dext(W, L)
        for i in range(2):
            for fx, fy in itertools.product((0, 1), repeat=2):
                f = d+2*fld[i]; f[X[1], X[0]] = d[X[1], X[0]]+2*fx; f[Y[1], Y[0]] = d[Y[1], Y[0]]+2*fy; s = np.arange(1 << W*L)
                sp = [(s >> k & 1) for k in range(W*L)]; e = sum(f[k//W, k % W]*sp[k] for k in range(W*L))
                e = e+sum(sp[k] ^ sp[k+1] for k in range(W*L) if k % W < W-1)+sum(sp[k] ^ sp[k+W] for k in range(W*(L-1)))
                ex = sum(int(c)*q**k for k, c in enumerate(np.bincount(e))); e3 = max(e3, abs(mp.mpf(float(Z[fx, fy][i, 0]))/ex-1))
    ok = e1 < EL and e2 < EE and e3 < EZ
    print(f"self test of rlog, rexp and the transfer method against 50 digits: errors {float(e1):.1e}, {float(e2):.1e}, {float(e3):.1e}: {'ok' if ok else 'BAD'}", flush=True)
    return ok

def main():
    cert = json.load(open(os.path.join(HERE, 'certificate.json'))); IV = cert['intervals']; good = self_test()
    # 1
    n, worst = finite_tests()
    claim(1, good and worst <= .9982 and n == 36, f"finite volume bound of Theorem A(1) tested on {n} small boxes, largest (left side)/(right side) = {worst:.6f} <= 0.9982 (the general statement rests on the written proof)")
    # 2
    ok, n, worst = cover(Fr(4384, 10000)); k1 = .4384+patch_low(Fr(4384, 10000), Fr(4384, 10000)); lo = down(k1-1e-15, 7); b2 = Fr(int(BC2*10**12), 10**12)      # b2 < beta_c(2) < b2 + 1e-12
    k2 = float(b2)+patch_low(b2, b2+Fr(1, 10**12)); lo2 = down(k2-1e-15, 7); t1, t2 = down(axis_low(str(lo)), 6), down(axis_low(str(lo2)), 5)
    claim(2, good and ok and lo >= .4407428 and t1 >= .000224 and lo2 >= .4429715 and t2 >= .00912,
          f"K(beta) > beta_c(2) on [0.4384, beta_c(2)] ({n} intervals), K(0.4384) >= {lo:.7f}, 2K+log tanh K >= {t1:.6f} there, K(beta_c(2)) >= {lo2:.7f} with 2K+log tanh K >= {t2:.5f}")
    neg = cover(Fr(4383, 10000))[0]
    # 3, 4, 5
    ends = [(frac(v['ba']), frac(v['bb'])) for v in IV]; b0 = frac(cert['b0'])
    chain = ends[0][0] == b0 and all(ends[i][1] == ends[i+1][0] for i in range(len(ends)-1)) and ends[-1][1] >= BC2_UP
    dom, dec, tor, nodes, sl, mdd, mt = True, True, True, 0, 9.0, 9.0, 9.0
    for v, (ba, bb) in zip(IV, ends):
        sh = [([tuple(p) for p in s['pts']], s['c_int']/2**32) for s in v['shapes']]; K = [k/1e8 for k in v['K_int']]
        dom &= all(c > 0 for _, c in sh) and all(max(a for a, _ in p) <= 3 and max(b for _, b in p) <= 3 and len(set(p)) == len(p) >= 2 and (min(a for a, _ in p), min(b for _, b in p)) == (0, 0) for p, _ in sh)
        occ = {tuple(sorted((abs(a[0]-b[0]), abs(a[1]-b[1])))) for p, _ in sh for a in p for b in p if a != b}; assert occ <= set(D9)
        for d in sorted(occ):
            box = v['box']['%d%d' % d]; dom &= box[0] <= 12+d[0] and box[1] <= 12+d[1]; r = dominate(sh, d, box, ba, bb, frac(v['eps'])); dom &= r[0]; nodes += r[1]; sl = min(sl, r[2])
            if not r[0]: print('   not dominated', float(ba), d, r)
        if len(sh) == 1:                                                         # nearest neighbour pairs only: K <= beta_a + c/2 directly
            c = Fr(v['shapes'][0]['c_int'], 2**32); dec &= len(set(v['K_int'])) == 1 and len(sh[0][0]) == 2 and occ == {(0, 1)} and Fr(v['K_int'][0], 10**8) <= ba+c/2
        else:
            m = decimate(sh, float(ba), K); mdd = min(mdd, m); dec &= m > 0
        t = torus(K); mt = min(mt, t); tor &= t > 0 and min(K) > 0
        print(f"   interval [{float(ba)}, {float(bb)}]: {len(sh)} shapes, torus margin {t:.3e}  [{time.time()-T0:.0f} s]", flush=True)
    claim(3, good and chain and dom and b0 == Fr(4366, 10000) and sl > 1e-9, f"hypothesis (H1) for all beta in [{float(b0)}, {float(ends[-1][1])}], {len(IV)} intervals, {nodes} nodes, smallest slack {sl:.2e} after subtracting the rounding allowance")
    claim(4, good and dec and mdd >= 4.86e-7, f"hypothesis (H2), smallest certified second difference {mdd:.3e} >= 4.86e-7 (pairs only: direct comparison)")
    claim(5, good and tor and mt >= 1.69e-4, f"hypothesis (H3), smallest certified (Z00-Z01-Z10-Z11)/Z00 = {mt:.3e} >= 1.69e-4")
    # negative controls
    v = IV[0]; sh = [([tuple(p) for p in s['pts']], s['c_int']/2**32) for s in v['shapes']]; K = [k/1e8 for k in v['K_int']]; ba, bb = ends[0]
    c1 = dominate([(p, 1.05*c) for p, c in sh], (0, 1), v['box']['01'], ba, bb, frac(v['eps']), 10**5)[0]
    c2 = decimate(sh, float(ba), [1.01*k for k in K]) > 0; c3 = torus([.99*k for k in K]) > 0
    ctl = not (neg or c1 or c2 or c3)
    print(f"NEGATIVE CONTROLS: {'PASS' if ctl else 'FAIL'} patch bound from 0.4383, weights times 1.05, couplings times 1.01 and torus couplings times 0.99 are all rejected", flush=True)
    allok = all(RES.values()) and len(RES) == 5 and ctl
    print('ALL CLAIMS PASS' if allok else 'SOME CLAIM FAILED', f"[{time.time()-T0:.0f} s]"); return 0 if allok else 1
if __name__ == '__main__': sys.exit(main())
