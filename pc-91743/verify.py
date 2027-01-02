#!/usr/bin/env python3
"""Checks for: duration of the single source sandpile avalanche on Z^2.
Run: python3 -I verify.py   (needs numpy and scipy, about one minute on one core)
All comparisons use integers. The theorems are proved for all sizes in proof.md.
This program tests every inequality of the proof on finite instances."""
import sys, time, random
from math import isqrt
import numpy as np
from scipy.optimize import linear_sum_assignment

T0 = time.time()
RESULT = {}

def claim(k, ok, text):
    RESULT[k] = bool(ok)
    print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {text}  [{time.time()-T0:.0f} s]", flush=True)

def nbsum(a):
    """sum over the four neighbours, zero outside the array"""
    b = np.zeros_like(a)
    b[1:] += a[:-1]; b[:-1] += a[1:]; b[:, 1:] += a[:, :-1]; b[:, :-1] += a[:, 1:]
    return b

def rounds(s, watch=None, W=None):
    """parallel toppling in an open box, only sites of the 0/1 array W topple if W is given. Returns rounds, odometer, list of (m_t), watch(t, unstable) is called"""
    s = s.copy(); u = np.zeros_like(s); ms = []
    while True:
        z = (s >= 4).astype(np.int64)
        if W is not None: z = z*W
        m = int(z.sum())
        if m == 0:
            return len(ms), u, ms, s
        if watch is not None:
            watch(len(ms), z, u)
        ms.append(m); u += z; s += nbsum(z) - 4*z

def KR(R):
    return 16*(R+1)*(2*R+1)**2

def smt_ok(ms, start, K):
    """S_t^2 <= K^2 m_t for all rounds t >= start, S_t = topplings still missing"""
    S = sum(ms[start:]); worst = 0.0
    for m in ms[start:]:
        if S*S > K*K*m:
            return False, None
        worst = max(worst, S/(K*m**0.5)); S -= m
    return True, worst

# ---------------------------------------------------------------- single source
def single(n, L):
    """parallel avalanche of n grains at the origin, box [-L,L]^2, no toppling may reach the margin"""
    s = np.zeros((2*L+1, 2*L+1), dtype=np.int32); s[L, L] = n
    u = np.zeros_like(s); ms = []; first = None; late7 = True; refl = True
    while True:
        z = (s >= 4).astype(np.int32); m = int(np.count_nonzero(z))
        if first is None and not z[L, L]: first = len(ms)   # rounds before the first pause of the origin
        if first is not None and s.max() > 7: late7 = False  # grains <= 7 from the first pause on
        if m == 0: break
        ms.append(m); u += z; s += nbsum(z) - 4*z
        if n <= 400 or len(ms) % 997 == 0:
            refl = refl and reflections(u, L)
    assert u[0].max() == 0 and u[-1].max() == 0 and u[:, 0].max() == 0 and u[:, -1].max() == 0
    return len(ms), u, ms, s, first, late7, refl and reflections(u, L)

def reflections(u, L):
    """u(x) >= u(reflection of x) for the lines used in Lemma 1: unit steps along the axes, and x1+x2=k, k>=0"""
    q = u[L:, L:]
    if (q[1:] > q[:-1]).any() or (q[:, 1:] > q[:, :-1]).any(): return False
    idx = np.arange(-L, L+1); X, Y = np.meshgrid(idx, idx, indexing='ij')
    for k in range(0, L+1):
        A, B = k-Y, k-X
        ok = (X+Y > k) & (abs(A) <= L) & (abs(B) <= L)
        if (u[X[ok]+L, Y[ok]+L] > u[A[ok]+L, B[ok]+L]).any(): return False
    return True

ns = list(range(1, 401)) + [777, 1000, 1999, 3000, 5000, 10000, 20000, 30000, 60000]
ok1 = ok2 = ok4 = True; rows = []; control_early = None
for n in ns:
    L = isqrt(n)*2//5 + 3
    T, u, ms, s, first, late7, refl = single(n, L)
    c = int(u[L, L])
    idx = np.arange(-L, L+1); X, Y = np.meshgrid(idx, idx, indexing='ij')
    if n >= 4:
        R = int(np.maximum(abs(X), abs(Y))[u > 0].max())
        diamond = bool((u[abs(X)+abs(Y) <= R] > 0).all())
        ok1 &= refl and diamond and 4*(R+1)**2 <= n and c <= ((n+1)//2)*(R+1) and 16*c*c <= (n+1)**2*n
        ok2 &= first <= c and late7
        K = KR(R)
        good, worst = smt_ok(ms, first, K)     # from the first pause t_1 on, as in the proof
        ok4 &= good and T-first <= 2*K and K*K <= 64*n**3 and (T-c)**2 <= 256*n**3
        if n >= 1000: rows.append((n, T, c, R, worst))
        if n == 60000: control_early = smt_ok(ms, 0, K)[0]
    else:
        ok1 &= T == 0; ok4 &= T == 0
for r in rows:
    print("   n=%d rounds=%d u_n(0)=%d R=%d largest S_t/(K sqrt(m_t))=%.4f" % r)
claim(1, ok1, "n>=4(R+1)^2, the l1 ball of radius R topples, reflections, u_n(0)<=ceil(n/2)(R+1)<=(n+1)sqrt(n)/4: all n<=400 and 9 larger n up to 60000")
claim(2, ok2, "the first pause of the origin comes after at most u_n(0) rounds, from then on every site has at most 7 grains: same n")

# ---------------------------------------------------------------- interpolation lemma
def interpolate(Z, R):
    """integer function F = min of affine functions with slopes in {0..d}^2, corner at every point of Z. Values on [-R-1,R+1]^2"""
    m = len(Z); d = 0
    while (d+1)**2 < m+1: d += 1
    slopes = [(a, b) for a in range(d+1) for b in range(d+1)][:m+1]
    P = np.array(slopes, dtype=np.int64); A = np.array(Z, dtype=np.int64) @ P.T
    c = np.zeros(m+1, dtype=np.int64)
    for k in range(m+1):
        B = np.delete(A, k, axis=1); i, j = linear_sum_assignment(B); c[k] = B[i, j].sum()
    idx = np.arange(-R-1, R+2); X, Y = np.meshgrid(idx, idx, indexing='ij')
    F = (X[..., None]*P[:, 0] + Y[..., None]*P[:, 1] + c).min(axis=2)
    return F, d

def point_sets(R, rng):
    Q = [(a, b) for a in range(-R, R+1) for b in range(-R, R+1)]
    for m in sorted({1, 2, 3, 4, 8, 9, 15, 20, 40}):
        if m <= len(Q): yield rng.sample(Q, m)
    yield [(a, a) for a in range(-R, R+1)]
    yield [(a, 0) for a in range(-R, R+1)]
    yield [(a, b) for a in (-R, R) for b in (-R, R)]
    yield [(a, b) for a in range(min(R, 3)+1) for b in range(min(R, 3)+1)]

rng = random.Random(20424); ok3 = True; cnt = 0; bad_norm = 0
for R in (0, 1, 2, 5, 9, 14):
    for Z in point_sets(R, rng):
        Z = list(dict.fromkeys(Z)); m = len(Z); F, d = interpolate(Z, R)
        H = F - F.min()
        lap = (nbsum(F) - 4*F)[1:-1, 1:-1]
        good = d*d <= m and lap.max() <= 0 and all(lap[a+R, b+R] <= -1 for a, b in Z) and H.max() <= 4*(R+1)*d
        # odometer bound, worst admissible grains: 7 on Z, 3 elsewhere
        s = np.full((2*R+1, 2*R+1), 3, dtype=np.int64)
        for a, b in Z: s[a+R, b+R] = 7
        g = rounds(s)[1]
        good = good and bool((g <= 4*H[1:-1, 1:-1]).all()) and int(g.max())**2 <= 256*(R+1)**2*m
        ok3 &= good; cnt += 1
        # negative control: normalising on the box only makes H negative at an outer neighbour
        Hb = F - F[1:-1, 1:-1].min(); cross = np.concatenate([Hb[0, 1:-1], Hb[-1, 1:-1], Hb[1:-1, 0], Hb[1:-1, -1]])
        bad_norm += int(cross.min() < 0)
claim(3, ok3, f"interpolation lemma and odometer bound 16(R+1)sqrt(m): {cnt} point sets in boxes R=0..14")

# ---------------------------------------------------------------- general box theorem
ok5 = True; cnt5 = 0; cntW = 0
for R in (0, 1, 2, 3, 6, 10, 15):
    for kind in range(6):
        side = 2*R+1; nr = np.random.default_rng(1000*R+kind)
        if kind == 0: s = np.full((side, side), 7, dtype=np.int64)
        elif kind == 1: s = nr.integers(0, 8, (side, side))
        elif kind == 2: s = nr.integers(2, 5, (side, side))
        elif kind == 3: s = np.full((side, side), 3, dtype=np.int64); s[R, R] = 4
        elif kind == 4: s = np.full((side, side), 3, dtype=np.int64); s[0, 0] = 7
        else: s = np.where(nr.random((side, side)) < 0.02, 7, 3)
        s = s.astype(np.int64); T, u, ms, f = rounds(s)
        ok5 &= smt_ok(ms, 0, KR(R))[0] and T <= 2*KR(R); cnt5 += 1
        # only a subset W of the box topples: the disc of radius R, and a random subset
        idx = np.arange(-R, R+1); X, Y = np.meshgrid(idx, idx, indexing='ij')
        for W in ((X*X+Y*Y <= R*R).astype(np.int64), (nr.random((side, side)) < 0.9).astype(np.int64)):
            T, u, ms, f = rounds(s, W=W)
            ok5 &= smt_ok(ms, 0, KR(R))[0] and T <= 2*KR(R) and not (u*(1-W)).any(); cntW += 1
claim(4, ok4 and ok5, f"S_t<=K sqrt(m_t) in every round (single source: from the first pause on), duration<=2K in {cnt5} boxes and {cntW} subsets, and T(n)<=u_n(0)+16 n^(3/2) for all n tested")

# ---------------------------------------------------------------- sharpness
def ham_cycle(w):
    """Hamiltonian cycle of a w x w grid, w even, starting at the corner (0,0)"""
    p = [(0, j) for j in range(w)]
    for i in range(1, w):
        r = range(w-1, 0, -1) if i % 2 == 1 else range(1, w)
        p += [(i, j) for j in r]
    p += [(i, 0) for i in range(w-1, 0, -1)]
    return p

def slow_config(R, a, scramble=False):
    """box [-R,R]^2, block [-a+1,a]^2 with the ordered heights, threes elsewhere"""
    s = np.full((2*R+1, 2*R+1), 3, dtype=np.int64); w = 2*a
    path = [(i+R-a+1, j+R-a+1) for i, j in ham_cycle(w)]
    pos = {p: k for k, p in enumerate(path)}
    assert len(pos) == w*w and all(abs(p[0]-q[0])+abs(p[1]-q[1]) == 1 for p, q in zip(path, path[1:]+path[:1]))
    for p, k in pos.items():
        later = sum(1 for e in ((1, 0), (-1, 0), (0, 1), (0, -1)) if pos.get((p[0]+e[0], p[1]+e[1]), -1) > k)
        s[p] = 3 if scramble else later
    s[path[0]] = 4
    return s, path

ok6 = True; ctrl = []
for b in (1, 2, 3, 4, 5):
    R, a = 3*b, 2*b
    s, path = slow_config(R, a); I = np.array([p[0] for p in path]); J = np.array([p[1] for p in path])
    state = {'ok': s.max() == 4 and int((s == 4).sum()) == 1}
    def watch(t, z, u):
        v = u[I, J]
        if z[I, J].sum() > 1 or (v[1:] > v[:-1]).any() or v[0] > v[-1]+1: state['ok'] = False
    T, u, ms, f = rounds(s, watch)
    low = (R-a)*4*a*a
    ok6 &= state['ok'] and int(u[I, J].min()) >= R-a and T >= low == 16*b**3 and T <= 2*KR(R) and T >= 2*a*a*int(u[path[0]])
    Tc = rounds(slow_config(R, a, scramble=True)[0])[0]; ctrl.append(Tc < low)
    print(f"   R={R}: one site with 4 grains, others at most 3, duration {T} >= 16 b^3 = {low}. All threes instead: {Tc}")
claim(5, ok6, "slow configurations for R=3,6,9,12,15: at most one block site per round, duration >= (16/27) R^3 and >= (8/9) R^2 times the topplings of the source")

neg = {"normalising on the box only breaks nonnegativity at outer neighbours": bad_norm > 0,
       "S_t<=K sqrt(m_t) fails at n=60000 if the rounds before u_n(0) are included": control_early is False,
       "replacing the ordered block by threes destroys the slow duration (R>=6)": all(ctrl[1:])}
for k, v in neg.items(): print(f"NEGATIVE CONTROL {'rejected as expected' if v else 'NOT REJECTED'}: {k}")
allok = all(RESULT.values()) and len(RESULT) == 5 and all(neg.values())
print("ALL CLAIMS PASS" if allok else "SOME CHECK FAILED", f"({time.time()-T0:.0f} s)")
sys.exit(0 if allok else 1)
