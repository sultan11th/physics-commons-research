#!/usr/bin/env python3
"""Checks for 'Equal spacing of the cross tower with exponential tails'.
Standard library only, exact integer and rational arithmetic. Run: python3 -I verify.py
PASS means: the finite statement or the finite sample named in the line was checked. The theorem for all L rests on proof.md."""
import sys, random, math
from fractions import Fraction as F
from collections import defaultdict
NB = ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))
ok_all = True
def claim(n, ok, text):
    global ok_all
    ok_all &= bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'} {text}", flush=True)

class Torus:
    def __init__(s, L):
        s.L = L; s.n = L * L; s.full = (1 << s.n) - 1
        s.T = [sum(1 << s.i(c % L + a, c // L + b) for a, b in NB) for c in range(s.n)]
        s.adj = [[s.i(c % L + a, c // L + b) for a, b in NB[1:]] for c in range(s.n)]
        s.adj8 = [[s.i(c % L + a, c // L + b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b] for c in range(s.n)]
    def i(s, x, y): return (y % s.L) * s.L + x % s.L
    def box(s, c, r): return [s.i(c % s.L + a, c // s.L + b) for a in range(-r, r + 1) for b in range(-r, r + 1)]
    def occ(s, P):
        o = 0
        for c in P:
            assert not o & s.T[c]
            o |= s.T[c]
        return o

def packings_by_vacancies(t, vmax):
    """all packings with at most vmax vacancies, by branching on the first undecided site"""
    out = []
    def rec(i, occ, dec, v, P):
        while i < t.n and (dec >> i) & 1: i += 1
        if i == t.n: out.append((occ, tuple(P))); return
        if v < vmax: rec(i + 1, occ, dec | 1 << i, v + 1, P)
        for c in [i] + t.adj[i]:
            if not t.T[c] & dec: rec(i + 1, occ | t.T[c], dec | t.T[c], v, P + [c])
    rec(0, 0, 0, 0, [])
    return out

def state(packs, p):
    d = defaultdict(int)
    for occ, P in packs:
        if len(P) == p: d[occ] += 1
    return d

# ---------------------------------------------------------------- claim 1: multiplicity
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
def compose(p, q):
    r = [0]
    for c in reversed(p): r = padd(pmul(r, q), [c])
    return r
D = [[2], [0, 1]]
for _ in range(6): D.append(padd(pmul([0, 1], D[-1]), [-c for c in D[-2]]))
el = padd(padd([1], D[7]), compose(D[7], [-1, -1]))
while el[-1] == 0: el.pop()
c1 = D[7] == [0, -7, 0, 14, 0, -7, 0, 1] and len(el) == 7 and el[-1] == -7
mult = {}
for L, v in ((6, 36), (7, 49), (10, 10)):
    t = Torus(L); pk = packings_by_vacancies(t, v)
    d = defaultdict(int)
    for occ, P in pk: d[occ] += 1
    mult[L] = (len(pk), max(d.values()))
    c1 &= max(d.values()) <= 2 ** 24
claim(1, c1, f"multiplicity lemma: eliminant has degree 6 and leading coefficient -7 (exact). Largest multiplicity in full lists (L: packings, max) {mult}")

# ---------------------------------------------------------------- claim 2: rigidity of a covered 5x5 box
def coverings(m, need=None):
    sites = sorted(need if need is not None else [(x, y) for x in range(-m, m + 1) for y in range(-m, m + 1)], key=lambda s: (max(map(abs, s)), s))
    res = []
    def rec(i, occ, P):
        while i < len(sites) and sites[i] in occ: i += 1
        if i == len(sites): res.append(P); return
        x, y = sites[i]
        for a, b in NB:
            tile = {(x + a + u, y + b + v) for u, v in NB}
            if not tile & occ: rec(i + 1, occ | tile, P + [(x + a, y + b)])
    rec(0, set(), [])
    return res
phases = [(e, c) for e in (1, -1) for c in range(5)]
lat = lambda e, c, X, Y: frozenset((x, y) for x in X for y in Y if (x + 2 * e * y - c) % 5 == 0)
R5 = range(-2, 3); cov = coverings(2)
rest = {frozenset(c for c in P if max(map(abs, c)) <= 2) for P in cov}
c2 = len(cov) == 10 and rest == {lat(e, c, R5, R5) for e, c in phases} and len(rest) == 10
c2 &= len({lat(e, c, range(5), range(4)) for e, c in phases}) == 10 and len({lat(e, c, range(4), range(5)) for e, c in phases}) == 10
# control: a covered plus-shaped ball of radius 1 is not rigid
small = coverings(1, [(a, b) for a, b in NB])
neg2 = len({frozenset(c for c in P if max(map(abs, c)) <= 1) for P in small}) > 10 or len(small) > 10
claim(2, c2 and neg2, f"rigidity: a covered 5x5 box has exactly {len(cov)} tilings, the ten phases. They differ on 5x4 and 4x5 boxes. Control: covering one cross allows {len(small)} tile sets")

# ---------------------------------------------------------------- claim 3: swap identity and cancellation
def apply_phi(t, psi, x, omega, which):
    """partial bra on D_x, result: dict on the complement of D_x"""
    Dx = ball2(t, x); r = defaultdict(int)
    pats = [omega] if which == 1 else [omega & ~t.T[j] for j in [x] + t.adj[x] if t.T[j] & ~omega == 0]
    for occ, a in psi.items():
        for pat in pats:
            if occ & Dx == pat: r[occ & ~Dx] += a
    return dict(r)
def ball2(t, x):
    m = 0
    for j in [x] + t.adj[x]: m |= t.T[j]
    return m
rng = random.Random(3781); c3 = True; ntests = 0; nontriv = 0
for L, v in ((6, 36), (7, 49)):
    t = Torus(L); pk = packings_by_vacancies(t, v); pm = max(len(P) for _, P in pk)
    psi = [state(pk, p) for p in range(pm + 1)]
    x = t.i(3, 3); Dx = ball2(t, x); bits = [i for i in range(t.n) if Dx >> i & 1]
    omegas = set()
    for p in range(1, pm + 1):
        for occ in psi[p]:
            if occ >> x & 1: omegas.add(occ & Dx)
    omegas = sorted(omegas); rng.shuffle(omegas)
    for om in omegas[:12] + [Dx]:
        for p in range(pm):
            a, b = apply_phi(t, psi[p + 1], x, om, 1), apply_phi(t, psi[p], x, om, 0)
            c3 &= a == b; ntests += 1; nontriv += bool(a)
# control: a pattern in which x is vacant violates the identity
om0 = ball2(t, x) & ~(1 << x); bad = False
for occ in list(psi[pm - 1])[:400]:
    om = occ & Dx
    if not om >> x & 1 and om:
        if any(apply_phi(t, psi[p + 1], x, om, 1) != apply_phi(t, psi[p], x, om, 0) for p in range(pm)): bad = True; break
# two patches on L = 10: alternating sum over a random integer operator that misses one patch is zero, one that meets both is not
t = Torus(10); pk = packings_by_vacancies(t, 10); psi = {p: state(pk, p) for p in (18, 19, 20)}
x, y = t.i(2, 2), t.i(7, 2); Dx, Dy = ball2(t, x), ball2(t, y); c3 &= Dx & Dy == 0
def bras(o, z):
    return {1: [o], 0: [o & ~t.T[j] for j in [z] + t.adj[z] if t.T[j] & ~o == 0]}
def altsum(supp, seed, omx, omy):
    mask = sum(1 << i for i in supp); bx, by = bras(omx, x), bras(omy, y)
    w = defaultdict(int)
    for occ, a in psi[20].items():
        if occ & Dx == omx and occ & Dy == omy: w[occ & ~(Dx | Dy)] += a
    tot = 0; each = []
    for a in (0, 1):
        for b in (0, 1):
            s = 0; norm = 0
            byrest = defaultdict(list)
            for occ, am in psi[18 + a + b].items(): byrest[occ & ~mask].append((occ & mask, am))
            for z, wz in w.items():
                for u in bx[a]:
                    for v in by[b]:
                        o = z | u | v
                        norm += wz * psi[18 + a + b].get(o, 0)
                        for xi, am in byrest.get(o & ~mask, ()):
                            s += wz * am * random.Random(f"{seed},{o & mask},{xi}").randint(-9, 9)
            tot += (-1) ** (a + b) * s; each.append((s, norm))
    return tot, each
full = (Dx, Dy); miss = meet = 0; used = 0
for k in range(12):
    far = [i for i in range(t.n) if not Dx >> i & 1]; near = rng.sample([i for i in range(t.n) if Dy >> i & 1], 4)
    tot, each = altsum(rng.sample(far, 10) + near, k, *full); miss += tot != 0; used += any(s for s, _ in each)
    c3 &= len({n for _, n in each}) == 1 and each[0][1] > 0
    sx = rng.sample([i for i in range(t.n) if Dx >> i & 1], 7) + rng.sample([i for i in range(t.n) if Dy >> i & 1], 7)
    meet += altsum(sx, k, *full)[0] != 0
c3 &= miss == 0 and used > 0
claim(3, c3 and bad and meet > 0, f"swap identity exact in {ntests} cases ({nontriv} nonzero) on L=6,7. Two patches on L=10: {12 - miss}/12 random operators missing a patch cancel. Controls: vacant centre violates the identity, {meet}/12 operators meeting both patches do not cancel")

# ---------------------------------------------------------------- claim 4: clusters, filled sets, refilling
SEEDS = {24: [4261896,1065538,8654864,2163844,540705,4327688,1056834,8684048,2101380,590881,4210952,1183810,8422416,2367748,67649,4735504,135300,9471008,270594,2164808,541185,4329616,1082372,270625],
         22: [591940,2105600,295970,1052808,147969,526404,2171152,263170,1085576,131617,542724,2162960,266306,1065480,67617,270468,1081872,133185,532744,33826,1183872,16913]}
def phase_at(t, P, z):
    """phase of P in the covered 5x5 box at z, in coordinates relative to the site 0, None if it is no phase"""
    S = {(a, b) for a in R5 for b in R5 if t.i(z % t.L + a, z // t.L + b) in P}
    for e, c in phases:
        if S == lat(e, c, R5, R5): return (e, c)
def comps(items, adj):
    left = set(items); out = []
    while left:
        st = [left.pop()]; comp = set(st)
        while st:
            for j in adj(st.pop()):
                if j in left: left.discard(j); comp.add(j); st.append(j)
        out.append(comp)
    return out
def boxed(t, K):
    """(x0,y0,w,h) of a bounding box if K has an empty column and an empty row, else None"""
    r = []
    for co in ([k % t.L for k in K], [k // t.L for k in K]):
        s = sorted(set(co)); gaps = [((s[(i + 1) % len(s)] - s[i]) % t.L or t.L, s[(i + 1) % len(s)]) for i in range(len(s))]
        g, st = max(gaps); r.append((st, t.L - g + 1))
    return r if all(w <= t.L // 2 for _, w in r) else None
def check_packing(t, P, stat):
    P = set(P); occ = t.occ(P); U = [i for i in range(t.n) if not occ >> i & 1]
    N = set(j for u in U for j in t.box(u, 2)); good = True
    for K in comps(N, lambda j: t.adj8[j]):
        bb = boxed(t, K)
        if bb is None: stat['big'] += 1; continue
        stat['small'] += 1
        outside = comps(set(range(t.n)) - K, lambda j: t.adj[j])
        (x0, w), (y0, h) = bb; ref = t.i(x0 - 1, y0 - 1)
        O = next(c for c in outside if ref in c); hull = set(range(t.n)) - O
        bd = {j for z in hull for j in t.adj[z]} - hull
        good &= not bd & N
        ph = set()
        for z in bd:
            p = phase_at(t, P, z)
            if p is None: good = False; continue
            dx, dy = (z % t.L - x0 + 3) % t.L, (z // t.L - y0 + 3) % t.L
            ph.add((p[0], (p[1] + dx + 2 * p[0] * dy) % 5))
        good &= len(ph) == 1
        e, c = ph.pop()
        new = {z for z in hull if ((z % t.L - x0 + 3) % t.L + 2 * e * ((z // t.L - y0 + 3) % t.L) - c) % 5 == 0}
        P2 = (P - hull) | new; o2 = 0
        for z in P2: good &= not o2 & t.T[z]; o2 |= t.T[z]
        U2 = {i for i in range(t.n) if not o2 >> i & 1}
        good &= U2 == set(U) - hull and len(set(U) & hull) % 5 == 0
        own = len(set(U) & K); nested = any(u in hull and u not in K for u in U)
        good &= own % 5 == 0 and not (nested and own < 10)
        stat['nested'] += nested; stat['own5'] += own == 5; stat['own10+'] += own >= 10
    return good
stat = defaultdict(int); c4 = True; trials = 0
for L in (20, 22, 24, 30):
    t = Torus(L)
    base = {y * L + x for y, r in enumerate(SEEDS[L]) for x in range(L) if r >> x & 1} if L in SEEDS else {t.i(x, y) for x in range(L) for y in range(L) if (x + 2 * y) % 5 == 0}
    for k in range(150):
        P = set(base)
        for _ in range(rng.randint(1, 3)):
            z = rng.randrange(t.n); B = set(t.box(z, rng.randint(1, 3)))
            P -= B; cand = list(set(t.box(z, 4))); rng.shuffle(cand); occ = t.occ(P)
            for c in cand:
                if not occ & t.T[c]: P.add(c); occ |= t.T[c]
        c4 &= check_packing(t, P, stat); trials += 1
    for k in range(25):
        P = set(base) - set(rng.sample(sorted(base), rng.randint(1, 4)))
        c4 &= check_packing(t, P, stat); trials += 1
# a ring of holes around a hole: nested components
t = Torus(60); base = {t.i(x, y) for x in range(60) for y in range(60) if (x + 2 * y) % 5 == 0}
P = {c for c in base if not (9 <= max(abs(c % 60 - 30), abs(c // 60 - 30)) <= 11) and c != t.i(30, 30)}
c4 &= check_packing(t, P, stat); trials += 1
# control: refilling with a wrong phase must create overlaps or new vacancies
t = Torus(20); base = {t.i(x, y) for x in range(20) for y in range(20) if (x + 2 * y) % 5 == 0}
hull = set(t.box(t.i(10, 10), 4)); wrong = (base - hull) | {z for z in hull if (z % 20 + 2 * (z // 20)) % 5 == 1}
o = 0; clash = False
for z in wrong: clash |= bool(o & t.T[z]); o |= t.T[z]
# explicit packings with about 2L vacancies for L = 3, 4 mod 5 (Lemma 11), and r L for L = r mod 5, r = 0, 1, 2
def wall_centres(r, vertical):
    for n in range(-6, 14):
        for u in range(5):
            k = n + 2 * u if vertical else u + 2 * n
            if (n <= 1 and k % 5 == 0) or (n >= 4 and (k - (r if vertical else 2 * r)) % 5 == 0) or (n, u) == ((2, 4) if vertical else (2, 1)): yield n, u
for r in (3, 4):
    for vertical in (True, False):
        o = [(n + a, (u + b) % 5) for n, u in wall_centres(r, vertical) for a, b in NB]
        c4 &= len(o) == len(set(o)) and sum((n, u) not in set(o) for n in range(-4, 12) for u in range(5)) == 5
wall_const = defaultdict(set)
for L in list(range(23, 75)):
    t = Torus(L); r = L % 5; P = set()
    if r <= 2: P = {t.i(x, y) for x in range(L) for y in range(L) if (x + 2 * y) % L % 5 == 2 and (x + 2 * y) % L < L - r}
    else:
        for n, u in wall_centres(r, True): P |= {t.i(L - 3 + n, y) for y in range(8, L - 8) if (y + 3 * (L - 3) - u) % 5 == 0}
        for n, u in wall_centres(r, False): P |= {t.i(x, L - 3 + n) for x in range(8, L - 8) if (x + 2 * (L - 3) - u) % 5 == 0}
        P |= {t.i(x, y) for x in range(2, L - 3) for y in range(2, L - 3) if (x + 2 * y) % 5 == 0}
    v = t.n - bin(t.occ(P)).count('1')     # occ() raises an error if two tiles overlap
    wall_const[r].add(v - (2 * L if r > 2 else r * L))
c4 &= all(len(x) == 1 for x in wall_const.values())
claim(4, c4 and clash and stat['own10+'] > 0 and stat['nested'] > 0, f"clusters: {trials} random packings, {dict(stat)}. Boundary of each filled small cluster has one phase, refilling removes exactly its vacancies, all counts are multiples of 5. Explicit packings for L=23..74 have V - v_L L = {({r: list(x)[0] for r, x in sorted(wall_const.items())})}. Control: a wrong phase overlaps")

# ---------------------------------------------------------------- claim 5: factorised local count used in Lemma 18
def exact_covers(t, target, lim=10 ** 6):
    res = []
    def rec(left, P):
        if not left: res.append(frozenset(P)); return
        # branch on the uncovered site with the fewest options among the first ones
        best = None; m = left; k = 0
        while m and k < 40:
            i = (m & -m).bit_length() - 1; m &= m - 1; k += 1
            o = [c for c in [i] + t.adj[i] if t.T[c] & ~left == 0]
            if best is None or len(o) < len(best): best = o
            if len(best) <= 1: break
        for c in best: rec(left & ~t.T[c], P + [c])
    rec(target, [])
    return res
L = 22; R = 7; t = Torus(L); org = t.i(10, 10); at = lambda a, b: t.i(10 + a, 10 + b)
star = {at(a, b) for a in range(-R - 1, R + 2) for b in range(-R - 1, R + 2) if (a + 2 * b) % 5 == 0 and any(max(abs(a + u), abs(b + v)) <= R for u, v in NB)}
LR = sum(1 << at(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1))
instances = []
for Y in ([(a, b) for a in R5 for b in R5], [(a, b) for a in range(-3, 4) for b in range(-3, 3)]):
    Ym = sum(1 << at(a, b) for a, b in Y); g = {}
    for k in range(5):
        P = set(star); occ = t.occ(P); cand = list(range(t.n)); rng.shuffle(cand)
        for c in cand:
            if not occ & t.T[c]: P.add(c); occ |= t.T[c]
        zeta = occ & ~LR; w = len(exact_covers(t, occ)); tab = {}
        if k == 0:
            cells = [1 << at(a, b) for a, b in Y]; trial = {}
            picks = set()
            for c in range(t.n):
                if t.T[c] & ~Ym == 0: picks.add(t.T[c])
            while len(picks) < 120: picks.add(sum(rng.sample(cells, 5)))
            trial[len(Y)] = sorted(picks)
        for h in trial[len(Y)]: tab[h] = F(len(exact_covers(t, occ & ~h)), w)
        instances.append((w, tab == g if k else True)); g = tab
    nz = sum(v > 0 for v in g.values()); instances.append((nz, nz > 0 and all(v.denominator == 1 for v in g.values())))
c5 = all(b for _, b in instances)
claim(5, c5, f"local count of Lemma 18: for 2 regions Y and 5 random exteriors each, (number of tilings with a 5-site hole in Y)/w is an integer that does not depend on the exterior (L=22, R=7)")

# ---------------------------------------------------------------- claim 6: constants, and counts on small tori
def exp_lower(q, n=60):
    s = term = F(1)
    for k in range(1, n): term = term * q / k; s += term
    return s
# log(120 e) < 5.79  <=>  120 < exp(4.79)
c6 = exp_lower(F(479, 100)) > 120 and not exp_lower(F(478, 100)) > 121
c6 &= (F(2237, 1000)) ** 2 > 5 and 13 * (1 + F(2237, 1000)) ** 2 < 137 and all(F(m, 2) - k * F(579, 200) > F(17, 1000) * m for m, k in ((12, 2), (6, 1)))
c6 &= -F(1, 10) + F(1, 80) + F(1, 40) < -F(1, 20) and F(376, 25) > 15 and F(1, 25 * 375) == F(15, 375 ** 2)
def counts(L):
    """A_p for all p by transfer over rows (states: last two rows of centres)"""
    full = (1 << L) - 1; rot = lambda a, k: ((a << k) | (a >> (L - k))) & full
    rows = [a for a in range(full + 1) if not a & rot(a, 1) and not a & rot(a, 2)]
    wide = {a: a | rot(a, 1) | rot(a, L - 1) for a in rows}
    nb = {a: [b for b in rows if not wide[a] & b] for a in rows}; pop = {a: bin(a).count('1') for a in rows}
    tot = defaultdict(int)
    for a in rows:
        if a and a != min(rot(a, k) for k in range(L)): continue
        m = len({rot(a, k) for k in range(L)})
        for b in nb[a]:
            st = {(a, b): {pop[a] + pop[b]: 1}}
            for _ in range(L - 2):
                new = {}
                for (u, v), poly in st.items():
                    for c in nb[v]:
                        if not c & u:
                            d = new.setdefault((v, c), {}); k = pop[c]
                            for q, n in poly.items(): d[q + k] = d.get(q + k, 0) + n
                st = new
            for (u, v), poly in st.items():
                if not wide[v] & a and not u & a and not v & b:
                    for q, n in poly.items(): tot[q] += m * n
    return [tot[p] for p in range(max(tot) + 1)]
print("   L  p_max  V_min  max_q log(A_q/A_(q+1))/L   (last column: information only, rounded to nearest, not part of a claim)")
for L in range(6, 11):
    A = counts(L); pm = len(A) - 1
    c6 &= all(a > 0 for a in A) and L * L - 5 * pm <= 4 * L - 4 and A[1] == L * L
    c6 &= all((q + 1) * A[q + 1] <= (L * L - 5 * q) * A[q] for q in range(pm))
    c6 &= all(A[pm - i] >= math.comb(pm, i) for i in range(pm + 1))
    if L in (6, 7):
        t = Torus(L); pk = packings_by_vacancies(t, L * L); ref = [0] * (pm + 1)
        for _, P in pk: ref[len(P)] += 1
        c6 &= ref == A
    if L == 10: c6 &= pm == 20 and A[20] == 10
    print(f"  {L:2d}  {pm:4d}  {L*L-5*pm:4d}   {max(math.log(A[q]/A[q+1]) for q in range(pm))/L:.4f}", flush=True)
claim(6, c6, "constants: log(120e) < 5.79, 13(1+sqrt5)^2 < 137, mu/2 - v_L*5.79/2 > 0.017 mu at mu = 12 (v_L=2) and mu = 6 (v_L=1) and the exponents of section 6 (exact rationals). Exact counts for L=6..10 satisfy V_min <= 4L-4 and the counting inequalities")
print("ALL PASS" if ok_all else "SOME CLAIM FAILED")
sys.exit(0 if ok_all else 1)
