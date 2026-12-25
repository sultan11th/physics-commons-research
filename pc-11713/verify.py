#!/usr/bin/env python3
"""Checks for the nodal-loop recursion of the right isosceles triangle.
Run: python3 -I verify.py   (needs numpy and scipy, one core, under a minute)
     python3 -I verify.py 2 5   runs only the claims named (for example to run them side by side)
Exact integer arithmetic everywhere except in the two places that look at the trigonometric functions themselves
(check of the turning data in claim 1, contour tracing in claim 5). Those two are floating point tests, not proofs."""
import sys, random, time
from fractions import Fraction as Q
from math import gcd
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

T0 = time.time()
ok_all = True
def report(c, ok, text):
    global ok_all
    ok_all &= bool(ok)
    print(f"CLAIM {c}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)
def info(t): print("   " + t, flush=True)

# ---------- the recursion of the problem, literally ----------
def F(n, k, l, bump=1):
    """bump=1 is the stated recursion. bump=0 is a wrong recursion used as a negative control."""
    if n == 1 or k == 0: return Q(0)
    r = 2*k+1
    if r < n: return (n//r)*(l*k+(2*l+1)*k*k) + F(n % r, k, l, bump)
    if r > 2*n: return Q((k//n)*(2*l+1)*(n*n-n), 2) + F(n, k % n, l, bump)
    return (l+Q(1, 2))*(2*k*k+n*n-n-2*n*k+k) + Q(k, 2) + F(r-n, n-k-1, l+bump, bump)

# ---------- exact loop count of a zigzag from the definition ----------
def loops(T, unit):
    """T = lifted values at the ends and turning points (integers), one turn = unit.
    Counts circle components of {x>y, u(x)-u(y) in unit*Z} by cutting along the laps into straight segments."""
    N = len(T)-1
    ends = {}; segs = []
    for i in range(N):
        a0, a1 = min(T[i], T[i+1]), max(T[i], T[i+1])
        ta0, ta1 = (i, i+1) if T[i] < T[i+1] else (i+1, i)          # index of the low and of the high end
        for j in range(i+1):
            b0, b1 = min(T[j], T[j+1]), max(T[j], T[j+1])
            tb0, tb1 = (j, j+1) if T[j] < T[j+1] else (j+1, j)
            lo = -((b1-a0)//unit); hi = (a1-b0)//unit
            for n in range(lo, hi+1):
                if i == j and (n == 0 or (n > 0) != (T[i+1] > T[i])): continue   # diagonal cell: keep x>y only
                A, B = max(a0, b0+n*unit), min(a1, b1+n*unit)
                if A >= B: continue
                e = []
                for a, xs, ys in ((A, ta0, tb0), (B, ta1, tb1)):
                    onx = a == T[xs]; ony = a-n*unit == T[ys]
                    if onx and ony:
                        assert xs == ys                             # only a diagonal corner may lie on the set
                        e.append(None)
                    elif onx: e.append(('x', xs, j, n))
                    else: e.append(('y', i, ys, n))
                s = len(segs); segs.append(e)
                for z in e:
                    if z is not None: ends.setdefault(z, []).append(s)
    par = list(range(len(segs)))
    def find(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    openc = set()
    for z, l in ends.items():
        assert len(l) <= 2
        if len(l) == 2: par[find(l[0])] = find(l[1])
    for s, e in enumerate(segs):
        if any(z is None or len(ends[z]) == 1 for z in e): openc.add(find(s))
    return len({find(s) for s in range(len(segs))} - openc)

# ---------- the model zigzag (r,n) of the proof ----------
def taus(r, n):
    t = [(-r+2*n*s+r) % (2*r)-r for s in range(r+1)]; t[0] = -r; t[r] = r
    return t
def model(r, n):
    """unit 8r, eta(t)=1/4+t/(8r). Returns lifted values and codes."""
    t = taus(r, n); eta = lambda a: 2*r+a
    u = [eta(r)]
    for s in range(r):
        w = 2*n+t[s]-t[s+1]; assert w % (2*r) == 0 and w >= 0
        L = 8*r*(w//(2*r))+eta(abs(t[s]))+eta(abs(t[s+1]))
        u.append(u[-1]-L if s % 2 == 0 else u[-1]+L)
    return u, t
def L(r, n): return loops(model(r, n)[0], 8*r)

# ---------- claim 1: turning data of sin(mx)/sin(nx) ----------
def claim1(M):
    pairs = 0; gap = 1.0; bad = 0
    for m in range(2, M+1):
        for n in range(1, m):
            if gcd(m, n) > 1 or (m+n) % 2 == 0: continue
            pairs += 1; r = m-n; t = taus(r, n)
            W = lambda x: m*np.cos(m*x)*np.sin(n*x)-n*np.sin(m*x)*np.cos(n*x)
            g = np.linspace(0, np.pi, 400*m+1)[1:-1]; w = W(g)      # sign changes of W on a grid, nothing from the proof
            c = np.nonzero(w[:-1]*w[1:] < 0)[0]
            if len(c) != r-1: bad += 1; continue
            lo, hi = g[c].copy(), g[c+1].copy()
            for _ in range(60):
                mid = (lo+hi)/2; s = W(lo)*W(mid) > 0
                lo = np.where(s, mid, lo); hi = np.where(s, hi, mid)
            x = (lo+hi)/2; f = np.sin(m*x)/np.sin(n*x)
            sg = [(-1)**s for s in range(1, r)]
            if any(f[i]*sg[i] <= 0 for i in range(r-1)): bad += 1; continue
            # order of |f| equals order of |tau|, all sizes between 1 and m/n
            H = {}
            for i in range(r-1): H.setdefault(abs(t[i+1]), []).append(abs(f[i]))
            v = [1.0]+[H[a] for a in sorted(H)]+[m/n]
            if any(len(a) != 2 or abs(a[0]-a[1]) > 1e-9 for a in v[1:-1]): bad += 1; continue
            q = [1.0]+[a[0] for a in v[1:-1]]+[m/n]
            d = min(q[i+1]-q[i] for i in range(len(q)-1)); gap = min(gap, d)
            if d < 1e-8: bad += 1; continue
            # poles in each lap
            xs = [0]+list(x)+[np.pi]; pol = np.arange(1, n)*np.pi/n
            p = [int(((pol > xs[s]) & (pol < xs[s+1])).sum()) for s in range(r)]
            if p != [(2*n+t[s]-t[s+1])//(2*r) for s in range(r)]: bad += 1
    return pairs, bad, gap

# ---------- claim 2: the three lemmas on random zigzags ----------
def rand_zigzag(rng, N, unit, longlaps):
    """random lifted values, all distinct mod unit, laps longer than one turn if longlaps"""
    while True:
        T = [rng.randrange(unit)]; s = rng.choice((1, -1))
        for i in range(N):
            T.append(T[-1]+s*(rng.randrange(1, 3*unit)+(unit if longlaps else 0))); s = -s
        if len({t % unit for t in T}) == N+1: return T
def in_arc(v, a, b, unit):          # v in the open arc run through from min(a,b) up to max(a,b), length below one turn
    a, b = min(a, b), max(a, b)
    return 0 < (v-a) % unit < b-a
def cancel_inner(T, j, unit):       # remove turning points j, j+1. returns new list and predicted loss
    loss = sum(in_arc(T[s], T[j], T[j+1], unit) for s in range(1, len(T)-1) if s not in (j, j+1))
    return T[:j]+T[j+2:], loss
def cancel_first(T, unit, wrong=False):
    rg = range(2, len(T)-1) if wrong else range(2, len(T)-1, 2)
    return T[1:], sum(in_arc(T[s], T[0], T[1], unit) for s in rg)
def cancel_last(T, unit):
    S, l = cancel_first(T[::-1], unit); return S[::-1], l
def shorten(T, unit):               # unit even
    h = unit//2
    return [t-h if (T[s+1] < t if s+1 < len(T) else T[s-1] < t) else t+h for s, t in enumerate(T)]
def claim2(trials):
    rng = random.Random(11713); c = [0, 0, 0]; bad = [0, 0, 0]; wrong = 0
    while min(c) < trials:
        unit = 2*rng.randrange(20, 60); N = rng.randrange(2, 9)
        if c[2] < trials:
            T = rand_zigzag(rng, N, unit, True); S = shorten(T, unit)
            pred = (N//2)*((N-1)//2)                       # pairs of inner turning points of opposite type
            c[2] += 1; bad[2] += loops(T, unit) != loops(S, unit)+pred
        T = rand_zigzag(rng, N, unit, False)
        Ls = [abs(T[i+1]-T[i]) for i in range(N)]; D = min(Ls)
        if D >= unit: continue
        for j in range(N):
            if Ls[j] != D: continue
            if 1 <= j <= N-2:
                S, l = cancel_inner(T, j, unit); c[0] += 1; bad[0] += loops(T, unit) != loops(S, unit)+l
            else:
                S, l = (cancel_first if j == 0 else cancel_last)(T, unit)
                c[1] += 1; bad[1] += loops(T, unit) != loops(S, unit)+l
                if j == 0: wrong += loops(T, unit) != loops(S, unit)+cancel_first(T, unit, True)[1]
    return c, bad, wrong

# ---------- claims 3 and 4: reduction steps ----------
def same_type(T, ut, S, us):
    """same zigzag up to a homeomorphism of the circle: circular order of all values (up to reflection), directions, floors"""
    if len(T) != len(S): return False
    if (T[1] > T[0]) != (S[1] > S[0]): S = [-x for x in S]
    if [abs(T[i+1]-T[i])//ut for i in range(len(T)-1)] != [abs(S[i+1]-S[i])//us for i in range(len(S)-1)]: return False
    def order(V, u):
        o = sorted(range(len(V)), key=lambda i: (V[i]-V[0]) % u); return o
    return order(T, ut) == order(S, us)
def reduce_step(r, n):
    """performs the step of the proof on the model. returns (kind, loss, new zigzag, target pair)"""
    T, t = model(r, n); unit = 8*r; k = (r-1)//2
    if n > r:
        assert min(abs(T[i+1]-T[i]) for i in range(r)) > unit
        return 1, k*k, shorten(T, unit), unit, (r, n-r)
    tot = 0; idx = list(range(r+1))
    if r > 2*n: low = [s for s in range(r) if -2*n < t[s] < 0]
    else: low = [s for s in range(1, r-1) if t[s] < r-2*n]
    D = 4*r+2*n
    for s in low:
        assert all(abs(T[i+1]-T[i]) >= D for i in range(len(T)-1))
        j = idx.index(s); assert idx[j+1] == s+1 and abs(T[j+1]-T[j]) == D
        T, l = cancel_inner(T, j, unit); tot += l; idx = idx[:j]+idx[j+2:]
    if r > 2*n:
        assert len(low) == n and tot == n*(n-1)//2
        return 2, tot, T, unit, (r-2*n, n)
    g, c = r-n, 2*n-r; k2 = (c-1)//2
    assert len(low) == g-1 and tot == (g-1)*(g-2)//2+(g-1)*(c+1)
    T, l1 = cancel_first(T, unit); T, l2 = cancel_last(T, unit); assert (l1, l2) == (k2+1, k2)
    assert min(abs(T[i+1]-T[i]) for i in range(len(T)-1)) > unit
    return 3, tot+l1+l2+k2*k2, shorten(T, unit), unit, (c, g)

# ---------- claim 5: contour tracing on phi itself ----------
def contour_loops(m, n, N):
    """marching squares on phi at midpoints of an N grid inside the triangle. counts closed contours. no proof input"""
    t = (np.arange(N)+.5)*np.pi/N; a, b = np.sin(m*t), np.sin(n*t)
    P = np.outer(a, b)-np.outer(b, a) > 0                    # P[i,j]: x=t_i, y=t_j
    i, j = np.nonzero(np.tril(np.ones((N-1, N-1), bool), -2))   # cells with all corners in x>y
    s00, s10, s01, s11 = P[i, j], P[i+1, j], P[i, j+1], P[i+1, j+1]
    c = (s00 != s10).astype(int)+(s01 != s11)+(s00 != s01)+(s10 != s11)
    k = c > 0; i, j, s00, s10, s01, s11, c = (z[k] for z in (i, j, s00, s10, s01, s11, c))
    bot, top, lef, rig = i*N+j, i*N+j+1, N*N+i*N+j, N*N+(i+1)*N+j   # edge names
    two = c == 2; E = np.stack([bot, top, lef, rig]); on = np.stack([s00 != s10, s01 != s11, s00 != s01, s10 != s11])
    o2 = on[:, two]; e2 = E[:, two]; first = o2.argmax(0); last = 3-o2[::-1].argmax(0); z = np.arange(two.sum())
    A = [e2[first, z]]; B = [e2[last, z]]
    f = c == 4
    if f.any():
        xc, yc = (i[f]+1)*np.pi/N, (j[f]+1)*np.pi/N
        mid = np.sin(m*xc)*np.sin(n*yc)-np.sin(n*xc)*np.sin(m*yc) > 0
        join = mid == s00[f]                                   # centre joined to corner 00: contours cut off 10 and 01
        bo, to, le, ri = (q[f] for q in (bot, top, lef, rig))
        A += [bo, to]; B += [np.where(join, ri, le), np.where(join, le, ri)]
    A, B = np.concatenate(A), np.concatenate(B)
    if len(A) == 0: return 0
    u, inv = np.unique(np.concatenate([A, B]), return_inverse=True); q = len(A)
    nc, lab = connected_components(coo_matrix((np.ones(q), (inv[:q], inv[q:])), shape=(len(u), len(u))), directed=False)
    deg = np.bincount(inv, minlength=len(u)); op = np.zeros(nc, bool); op[lab[deg == 1]] = True
    return int((~op).sum())

if __name__ == '__main__':
    SEL = {int(a) for a in sys.argv[1:]} or {1, 2, 3, 4, 5}
    if 1 in SEL:
        p, b, g = claim1(40)
        report(1, b == 0, f"turning data (signs, order of heights, poles per lap) of sin(mx)/sin(nx) for all {p} pairs m<=40, smallest gap {g:.1e}")

    if 2 in SEL:
        c, b, w = claim2(3000)
        report(2, b == [0, 0, 0] and w > 0, f"cancellation, end-lap and shortening lemmas on {c} random zigzags, failures {b}")
        info(f"negative control: end-lap rule that counts all turning points fails {w} times (must be > 0)")

    if 3 in SEL:
        cnt = [0]*4; bad = 0
        for r in range(1, 46, 2):
            for n in range(1, 46):
                if gcd(r, n) > 1: continue
                if r == 1 or n == 1:
                    cnt[0] += 1; bad += L(r, n) != 0
                    if r == 1: continue
                kind, loss, T, unit, (r2, n2) = reduce_step(r, n); cnt[kind] += 1
                S, _ = model(r2, n2)
                bad += not same_type(T, unit, S, 8*r2)
                bad += L(r, n) != L(r2, n2)+loss
        report(3, bad == 0, f"steps S1, S2, S3 on the model: losses, order types and direct counts, cases {cnt[1:]}, base cases {cnt[0]}, failures {bad}")

    if 4 in SEL:
        bad = 0; cc = 0
        for k in range(0, 60):
            for n in range(1, 90):
                if gcd(n, 2*k+1) > 1: continue
                f0 = F(n, k, 0); cc += 1; bad += f0.denominator != 1 or f0 < 0
                bad += any(F(n, k, l) != f0+l*(n-1)*k for l in (1, 2, 3, 7))
                if n < 2*k+1 < 2*n:
                    g, c = 2*k+1-n, 2*n-2*k-1; k2 = n-k-1; a = g-1; b_ = c+1
                    bad += Q(a*(a-1), 2)+a*b_+(b_-1)+k2*k2 != Q(2*k*k+n*n-n-2*n*k+2*k, 2)+a*k2
        report(4, bad == 0, f"F(n,k,l) = F(n,k,0) + l(n-1)k and the case 3 algebra on {cc} pairs (n,k), failures {bad}")

    if 5 in SEL:
        bad = 0; pc = 0; ctrl = 0
        for m in range(2, 71):
            for n in range(1, m):
                if gcd(m, n) > 1 or (m+n) % 2 == 0: continue
                k = (m-n-1)//2; v = L(m-n, n); pc += 1; bad += v != F(n, k, 0); ctrl += v != F(n, k, 0, 0)
        bad2 = 0; p2 = 0; big = 0
        small = [(m, n) for m in range(2, 17) for n in range(1, m) if gcd(m, n) == 1 and (m+n) % 2]
        for (m, n) in small+[(19, 12), (21, 8), (23, 10), (24, 7), (25, 16), (26, 11), (28, 17), (33, 14)]:
                v = contour_loops(m, n, 3000); p2 += 1; f = F(n, (m-n-1)//2, 0); big = max(big, f)
                if v != f: bad2 += 1; info(f"contour count differs at {(m, n)}: {v} against {f}")
        report(5, bad == 0 and bad2 == 0 and ctrl > 0, f"I(m,n) = F(n,(m-n-1)/2,0): exact count on the model zigzag Z(m-n,n) for {pc} pairs m<=70, contour tracing of phi for {p2} pairs m<=33 (up to {big} loops)")
        info(f"negative control: recursion with l in place of l+1 in the last case is wrong for {ctrl} pairs (must be > 0)")

    print(f"time {time.time()-T0:.0f} s", flush=True)
    print("ALL PASS" if ok_all else "SOME CLAIM FAILED")
    sys.exit(0 if ok_all else 1)
