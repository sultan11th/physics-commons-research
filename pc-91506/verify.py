#!/usr/bin/env python3
"""Checks for the written proof in proof.md.  Run: python3 -I verify.py   (standard library only)

Sites of the triangular lattice are integer pairs (a,b), position a + b*exp(i*pi/3).
|z|^2 = a^2+ab+b^2 is an integer, so every comparison with an integer radius is exact.
All random instances use fixed seeds.  The program tests finite consequences of the lemmas.
The theorem itself rests on the written proof, and the output says so.
"""
import sys, random, time, heapq
from collections import deque
from fractions import Fraction as Fr

NB = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
def nsq(a, b): return a*a + a*b + b*b
def nbrs(z): return [(z[0]+d[0], z[1]+d[1]) for d in NB]
def ball(w, r):
    """sites z with |z-w| < r"""
    return [(w[0]+a, w[1]+b) for a in range(-2*r, 2*r+1) for b in range(-2*r, 2*r+1) if nsq(a, b) < r*r]
def dist2(z, w): return nsq(z[0]-w[0], z[1]-w[1])

def components(S):
    S = set(S); out = []
    while S:
        q = [S.pop()]; c = set(q)
        while q:
            for y in nbrs(q.pop()):
                if y in S: S.remove(y); c.add(y); q.append(y)
        out.append(c)
    return out

# ---------------------------------------------------------------- six arms, tested without the proof
def disjoint_two(S, inn, out):
    """True iff S contains two vertex disjoint paths from inn to out (unit vertex capacities, max flow)."""
    used_next, used_prev = {}, {}
    on = set()
    for _ in range(2):
        # states: (v,'i') entry side, (v,'o') exit side
        par = {}; q = deque()
        for v in S:
            if v in inn and not (v in on and used_prev.get(v) == 'S'):
                par[(v, 'i')] = None; q.append((v, 'i'))
        end = None
        while q:
            st = q.popleft(); v, side = st
            if side == 'i':
                if v not in on:
                    nx = [(v, 'o')]
                else:                      # occupied vertex: may only go back along the flow
                    p = used_prev[v]; nx = [] if p == 'S' else [(p, 'o')]
            else:
                if v in out and used_next.get(v) != 'T': end = st; break
                nx = [(y, 'i') for y in nbrs(v) if y in S and used_next.get(v) != y]
                if v in on: nx.append((v, 'i'))
            for t in nx:
                if t not in par: par[t] = st; q.append(t)
        if end is None: return False
        # recover walk and update the flow as a set of arcs
        walk = [end]
        while par[walk[-1]] is not None: walk.append(par[walk[-1]])
        walk.reverse()
        arcs = {(used_prev[v], v) for v in on} | {(v, 'T') for v in on if used_next[v] == 'T'}
        def toggle(x, y):
            if (y, x) in arcs: arcs.remove((y, x))
            else: arcs.add((x, y))
        toggle('S', walk[0][0])
        for (v, s), (u, t) in zip(walk, walk[1:]):
            if v != u: toggle(v, u)
        toggle(walk[-1][0], 'T')
        used_next = {x: y for x, y in arcs if x != 'S'}
        used_prev = {y: x for x, y in arcs if y != 'T'}
        on = set(used_prev)
    return True

def six_arms(occ, w, r, R):
    """Six disjoint arms with cyclic colours v o v v o v in {r<=|z-w|<R}.  True by convention if R<r+2.
    Two occupied arms with a vacant crossing on both sides lie in different occupied crossing clusters C1, C2.
    Then the annulus without C1 and C2 has exactly two components that touch both ends, one per gap,
    and each has to carry two disjoint vacant crossings.  Conversely this gives the six arms."""
    if R < r+2: return True
    A = {z for z in ball(w, R) if dist2(z, w) >= r*r}
    inn = {z for z in A if any(dist2(y, w) < r*r for y in nbrs(z))}
    out = {z for z in A if any(dist2(y, w) >= R*R for y in nbrs(z))}
    cr = [c for c in components(z for z in A if z in occ) if c & inn and c & out]
    for i in range(len(cr)):
        for j in range(i):
            gaps = [g for g in components(A - cr[i] - cr[j]) if g & inn and g & out]
            if len(gaps) == 2 and all(disjoint_two({z for z in g if z not in occ}, inn, out) for g in gaps):
                return True
    return False

def six_arms_star(occ, w, m1, m2):
    """exists integer s in [m1,m2] with six arms in (m1,s) and in (s+2,m2)"""
    s = m1
    while s < m2 and six_arms(occ, w, m1, s+1): s += 1      # monotone in s
    return six_arms(occ, w, s+2, m2)

# ---------------------------------------------------------------- geometry of the proof, exact
def in_cone60(a, b):      # half opening 60 degrees: Im >= |z| cos 60
    return b >= 0 and 3*b*b >= nsq(a, b)
def in_cone75(a, b):      # half opening 75 degrees: Im^2 >= |z|^2 (2-sqrt3)/4
    N = nsq(a, b); u = 2*N - 3*b*b
    return b >= 0 and (u <= 0 or 3*N*N >= u*u)
def im_ge(b, q):          # b*sqrt(3)/2 >= q  for a rational q >= 0
    return b >= 0 and 3*b*b*Fr(1, 4) >= q*q
def sup_ge(z, q): return abs(2*z[0]+z[1]) >= 2*q or im_ge(z[1], q)
def sup_gt(z, q): return abs(2*z[0]+z[1]) > 2*q or (z[1] > 0 and Fr(3*z[1]*z[1], 4) > q*q)
def in_D(z, x, y, n):
    if z[1] < 1: return False
    for p in (x, y):
        a, b = z[0]-p[0], z[1]-p[1]
        if in_cone75(a, b) and nsq(a, b) < Fr(n*n, 16): return True
    return im_ge(z[1], Fr(n, 32)) and sup_ge(z, Fr(3*n, 2)) and not sup_gt(z, Fr(5*n, 2))
def in_bulk(z, n):
    return im_ge(z[1], Fr(n, 16)) and sup_ge(z, Fr(7*n, 4)) and not sup_gt(z, Fr(9*n, 4))

def check_geometry(n, ang=in_cone60, frac=8):
    """for the extreme positions of x: (G1), (G4), and the inclusion of every site of the ball in (G2)"""
    bad = 0; tested = 0
    for off in (-n//32, 0, n//32):
        x = (-2*n+off, 1); y = (2*n, 1); inD = membership(x, y, n)
        rmax = n//4
        for a, b in ball((0, 0), rmax):
            if not ang(a, b): continue
            u = (x[0]+a, 1+b); N = nsq(a, b)
            if 64*N >= n*n:                          # |u-x| >= n/8 : must lie in Bulk
                tested += 1; bad += not in_bulk(u, n)
            elif N >= 64:                            # B_{floor(m/8)}(u) in D
                k = 0
                while 64*(k+1)**2 <= N*(8//frac)**2: k += 1
                tested += 1
                bad += not all(inD(z) for z in full_ball(u, k))
        # lowest row of D is {x,y}
        low = [a for a in range(-4*n, 4*n+1) if in_D((a, 1), x, y, n)]
        tested += 1; bad += low != [x[0], y[0]]
    return bad, tested
_ball = {}
def full_ball(u, k):
    """all sites of B_k(u), the centre and the interior included"""
    if k not in _ball: _ball[k] = ball((0, 0), k)
    return ((u[0]+a, u[1]+b) for a, b in _ball[k])
def membership(x, y, n):
    memo = {}
    def f(z):
        if z not in memo: memo[z] = in_D(z, x, y, n)
        return memo[z]
    return f
def check_bulk_balls(n, rng, cnt=3000):
    x, y = (-2*n, 1), (2*n, 1); bad = t = 0; inD = membership(x, y, n)
    while t < cnt:
        b = rng.randint(1, 3*n); u = (rng.randint(-3*n, 3*n)-b//2, b)
        if not in_bulk(u, n): continue
        t += 1
        bad += not all(inD(z) for z in full_ball(u, n//32))
    return bad, t

# ---------------------------------------------------------------- deterministic lemma (Lemma 2)
def min_enh_path(amb, op, enh, I, O):
    """path in the open set op from I to O with the fewest enhanced sites, then the shortest"""
    dist = {}; par = {}; h = []
    for z in I:
        if z in op: dist[z] = (int(z in enh), 0); par[z] = None; h.append((dist[z], z))
    heapq.heapify(h)
    while h:
        d, z = heapq.heappop(h)
        if d > dist[z]: continue
        if z in O:
            p = [z]
            while par[p[-1]] is not None: p.append(par[p[-1]])
            return p
        for y in nbrs(z):
            if y in op:
                e = (d[0]+(y in enh), d[1]+1)
                if y not in dist or e < dist[y]: dist[y] = e; par[y] = z; heapq.heappush(h, (e, y))
    return None

def rooted_domain(M):
    """small version of the domain D of the proof: two 150 degree cones at x,y joined by a frame"""
    x, y = (-M, 1), (M, 1); H = set(); D = set(); I = set(); O = set()
    for b in range(1, 2*M+3):
        for a in range(-3*M, 3*M+1):
            re2 = 2*a+b
            if abs(re2) > 4*M: continue
            z = (a, b); H.add(z)
            low, high = not sup_ge(z, Fr(M, 2)), sup_gt(z, Fr(3*M, 2))
            if low: I.add(z)
            elif high: O.add(z)
            elif b >= 3 or any(in_cone75(a-p[0], b-p[1]) for p in (x, y)): D.add(z)
    return x, y, H, D, I, O

def lemma_instances(rng, count, M, p, q):
    """yields (omega in D, passage sites, path, D, Gamma-cluster chi) for rooted clusters that are crossed"""
    x, y, H, D, I, O = rooted_domain(M); made = 0
    while made < count:
        om = {z for z in D if rng.random() < p}; om |= {x, y}
        chi = {x}; st = [x]
        while st:
            for t in nbrs(st.pop()):
                if t in om and t not in chi: chi.add(t); st.append(t)
        if y not in chi: continue
        cb = chi | {t for z in chi for t in nbrs(z) if t in D}
        # sparse sigma that is crossed: the burnt sites of one random crossing, plus extra sites of density q
        # (kept away from the tips x, y, where balls inside D are small)
        tip = {z for z in cb if z[1] < M//2}
        wall = tip | {z for z in cb if rng.random() < 0.15}
        g0 = min_enh_path(H, H - wall, cb, I, O) or min_enh_path(H, H - tip, cb, I, O)
        if g0 is None: continue
        sg = {z for z in g0 if z in cb} | {z for z in cb if rng.random() < q}
        g = min_enh_path(H, (H - cb) | sg, sg, I, O)
        made += 1
        yield om, [z for z in g if z in sg], g, D, chi

def dist_to_complement(w, D):
    """largest integer R with B_R(w) inside D"""
    R = 1
    while all(z in D for z in ball(w, R+1)): R += 1
    return R

def test_lemma(rng, count, M, p, q, per):
    ann = bad = thick = 0; hitGamma = True
    for om, P, g, D, chi in lemma_instances(rng, count, M, p, q):
        hitGamma &= len(P) > 0
        cand = [z for z in P if z in D]
        cand += rng.sample(sorted(D), 4*per)
        done = 0
        for w in cand:
            R = dist_to_complement(w, D)
            if R < 3: continue
            ds = sorted({dist2(z, w) for z in P})
            for i, d in enumerate(ds):
                m1 = 1
                while m1*m1 <= d: m1 += 1
                m2 = R
                if i+1 < len(ds):
                    while m2*m2 > ds[i+1]: m2 -= 1
                if m1 > R: break
                if m2 < m1+5: continue
                ann += 1; done += 1; thick = max(thick, m2-m1)
                bad += not six_arms_star(om, w, m1, m2)
            if done > per: break
    return ann, bad, thick, hitGamma

def duality_test(rng, count):
    """(T2) for two straight crossings along lattice directions: exactly one of the two alternatives holds"""
    bad = first = second = 0
    for _ in range(count):
        r = rng.randint(1, 4); R = r+rng.randint(2, 9); k = rng.randint(1, 3); p = rng.uniform(0.3, 0.7)
        S = [z for z in ball((0, 0), R) if nsq(*z) >= r*r]
        c1 = {z for z in S if z[1] == 0 and z[0] > 0}
        d = NB[k]; c2 = {z for z in S if z[0]*d[1] == z[1]*d[0] and z[0]*d[0]+z[1]*d[1] > 0}
        sect = {z for z in S if z[1] > 0 and z[0]*d[1]-z[1]*d[0] > 0}       # strictly between the two rays
        U = {z for z in sect if rng.random() < p}
        a = any(any(nsq(*y) < r*r for z in c for y in nbrs(z)) and any(nsq(*y) >= R*R for z in c for y in nbrs(z))
                for c in components(U))
        t1 = {y for z in c1 for y in nbrs(z)}; t2 = {y for z in c2 for y in nbrs(z)}
        b = bool(t1 & c2 and k < 3) or any(c & t1 and c & t2 for c in components(sect - U))
        bad += a == b; first += a; second += b
    return bad, first, second

def control_lemma(rng, count, M, p, q):
    """wrong input: centres on chi that are not passage sites.  The six arm conclusion must fail for some."""
    n = f = 0
    for om, P, g, D, chi in lemma_instances(rng, count, M, p, q):
        for w in rng.sample(sorted(chi), 6):
            R = dist_to_complement(w, D)
            if w in P or R < 6: continue
            n += 1; f += not six_arms_star(om, w, 1, R)
    return n, f

# ---------------------------------------------------------------- stability induction (Theorem 3)
def check_dyadic():
    """inclusions and disjointness of the three annuli in the induction, exact, for all i<j<=40"""
    ok = True
    for j in range(1, 41):
        for i in range(0, j-8):
            for k in range(i+3, j-3):
                lo, hi = 2**k - 2**(k-1), 2**(k+1) + 2**(k-1)      # range of |z| in the small ball
                ok &= 2**(k-2) <= lo and hi <= 2**(k+2)            # disjoint from the two others
                ok &= 2**i <= lo and hi <= 2**j and i <= k-2 and k+2 <= j and k-1 < j
    # ring dropped by A6*: 2^k <= s < 2^(k+1) gives s+2 <= 2^(k+2)
    ok &= all(s+2 <= 4*2**(s.bit_length()-1) for s in range(1, 5000))
    return ok
def recursion(expo, d, J=60, c0=1.0, c1=1.0):
    """model with all constants 1, where the index 0 stands for the smallest radius r_0 of Theorem 3.
    worst case of the inductive inequality, P(F(2^i,2^j)) replaced by q, returned as sup q/((1+j-i)pi6)"""
    pi = lambda i, j: 2.0**(-expo*(j-i))
    q = {}; sup = 0.0
    for j in range(0, J+1):
        for i in range(j, -1, -1):
            if j-i <= 8: v = 1.0*(1+j-i)*pi(i, j)
            else:
                v = c0*(1+j-i)*pi(i, j) + c1*d*sum(4.0**k*q[0, k-1]*q[i, k-2]*q[k+2, j] for k in range(i+3, j-3))
            q[i, j] = v; r = v/((1+j-i)*pi(i, j)); sup = max(sup, r)
            if r > 1e12: return float('inf')
    return sup

# ---------------------------------------------------------------- pathwise comparison (Lemma 7)
def simulate(rng, W, Hh, delta, zeta, use_sigma=True):
    """forest fire with regrowth in a box.  After log 2 extra erasures of whole clusters that touch the far sides
    imitate fires from outside and the rule for infinite components.  Returns None or (comparisons, violations, atomic)."""
    from math import log
    tc = log(2); T = tc+delta
    F = [(a, b) for b in range(1, Hh+1) for a in range(-W-b//2, W-b//2+1)]; Fs = set(F)
    x = (0, 1)
    D = {z for z in F if in_cone75(z[0]-x[0], z[1]-x[1]) and nsq(z[0]-x[0], z[1]-x[1]) < Hh*Hh*Fr(3, 4)}
    ev = []
    for z in F:
        t = rng.expovariate(1)
        while t < T: ev.append((t, 0, z)); t += rng.expovariate(1)
    for a in range(-W, W+1):
        t = rng.expovariate(zeta)
        while t < T:
            if t > tc or abs(a) > 4: ev.append((t, 1, (a, 0)))
            t += rng.expovariate(zeta)
    for _ in range(3): ev.append((tc+delta*rng.random(), 2, None))
    ev.append((tc, 3, None)); ev.sort(key=lambda e: e[0])
    eta = set(); grown = set(); marks = set(); om = chi = None; tau = None; sig = set()
    comp = viol = 0; atomic = True; markok = True; enter = False
    def cluster(S, seeds):
        c = {z for z in seeds if z in S}; q = list(c)
        while q:
            for y in nbrs(q.pop()):
                if y in S and y not in c: c.add(y); q.append(y)
        return c
    for t, kind, z in ev:
        if om is not None and tau is not None:                 # left limit at t
            comp += 1
            up = lambda u: (u not in cb) or (use_sigma and u in sig)
            viol += any(not up(u) for u in eta)
        if kind == 0:
            eta.add(z); grown.add(z)
            if om is not None: sig.add(z)
        elif kind == 3:
            om = set(grown); markok &= (om - eta) <= marks and eta <= om
            if x not in om or enter: return None
            chi = cluster(om & D, [x]); markok &= chi <= eta
            cb = chi | {u for v in chi for u in nbrs(v) if u in D}
        else:
            if kind == 1: burn = cluster(eta, nbrs(z))
            else:
                far = [u for u in F if u in eta and (u[1] == Hh or abs(2*u[0]+u[1]) >= 2*W-2)]
                if not far: continue
                burn = cluster(eta, [rng.choice(far)])
            if om is None and kind == 1:                       # marks of the pure growth process
                S = cluster(grown, nbrs(z)); marks |= S
                enter |= bool(S & D)
            if om is not None and tau is None and burn & chi:
                atomic &= chi <= burn; tau = t
            eta -= burn
    if tau is None: return None
    return comp, viol, atomic and markok

def crossed(op, I, O):
    seen = {z for z in I if z in op}; q = list(seen)
    while q:
        z = q.pop()
        if z in O: return True
        for y in nbrs(z):
            if y in op and y not in seen: seen.add(y); q.append(y)
    return False

def burnt_frame(rng, M, delta):
    """end to end run: a rooted semicircuit is planted at log 2 (the event Arm, J of the proof, forced), no mark enters D,
    then some fire burns it.  Returns (static event NC holds, some left limit after tau is crossed)."""
    from math import log
    tc = log(2); T = tc+delta
    x, y, H, D, I, O = rooted_domain(M)
    core = {z for z in D if any(in_cone60(z[0]-p[0], z[1]-p[1]) for p in (x, y)) or z[1] >= 5}
    cost = {z for z in core if rng.random() < 0.5}
    G = min_enh_path(core, core, cost, [x], {y})
    ev = []; om = set(G); g0 = {}
    for z in H:
        t = rng.expovariate(1)
        if z in om: g0[z] = tc*rng.random(); t = tc+rng.expovariate(1); ev.append((g0[z], 0, z))
        while t < T: ev.append((t, 0, z)); t += rng.expovariate(1)
    om |= {z for t, k, z in ev if t <= tc and z in D}
    sig = {z for t, k, z in ev if t > tc}
    chi = {x}; st = [x]
    while st:
        for t in nbrs(st.pop()):
            if t in om and t not in chi: chi.add(t); st.append(t)
    cb = chi | {t for z in chi for t in nbrs(z) if t in D}
    NC = not crossed((H - cb) | (sig & H), I, O)
    s = min(delta, 0.05)
    ev += [(tc+s*rng.random(), 1, (x[0], 0))]                       # trigger below x
    ev += [(tc+delta*rng.random(), 1, (a, 0)) for a in range(-2*M, 2*M) if rng.random() < delta]
    ev.sort(key=lambda e: e[0])
    eta = set(); tau = None; cross = False
    for t, k, z in ev:
        if tau is not None and not cross: cross = crossed(eta, I, O)
        if k == 0: eta.add(z); continue
        burn = {u for u in nbrs(z) if u in eta}; q = list(burn)
        while q:
            for u in nbrs(q.pop()):
                if u in eta and u not in burn: burn.add(u); q.append(u)
        if tau is None and burn & chi: tau = t
        eta -= burn
    assert tau is not None and tau <= tc+s
    return NC, cross or crossed(eta, I, O)

def main():
    t0 = time.time(); res = {}
    rng = random.Random(91506)
    # sanity of the arm test on painted sectors
    def painted(col, R=9):
        s = set()
        for z in ball((0, 0), R):
            if z == (0, 0): continue
            a, b = z; k = 0
            for k in range(6):     # sector between directions k and k+1
                (p, q), (r, u) = NB[k], NB[(k+1) % 6]; det = p*u-q*r
                l, m = Fr(a*u-b*r, det), Fr(p*b-q*a, det)
                if l > 0 and m >= 0: break
            if col[k] == 'o': s.add(z)
        return s
    san = [six_arms(painted('vovvov'), (0, 0), 1, 9), six_arms(painted('vovovv'), (0, 0), 1, 9),
           six_arms(painted('vovvvv'), (0, 0), 1, 9), six_arms(painted('oovvov'), (0, 0), 1, 9)]
    print('arm test on painted sectors vovvov, vovovv, vovvvv, oovvov:', san)
    sane = san == [True, False, False, False]

    # CLAIM 1: pathwise comparison
    runs = comp = viol = 0; atom = True; r2 = random.Random(1)
    while runs < 150:
        o = simulate(r2, 14, 12, 0.35, 0.3)
        if o is None: continue
        runs += 1; comp += o[0]; viol += o[1]; atom &= o[2]
    cv = 0; cr = 0
    while cr < 20:
        o = simulate(r2, 14, 12, 0.35, 0.3, use_sigma=False)
        if o is None: continue
        cr += 1; cv += o[1] > 0
    expo_ok = Fr(3, 4)+Fr(1, 3) == Fr(13, 12) and Fr(13, 12)-Fr(1, 24) > 1 and Fr(6*6-1, 12) > 2 and Fr(180, 2*60)/3 == Fr(1, 2)
    ok1 = viol == 0 and atom and cv > 0 and expo_ok
    print(f'  pathwise comparison: {runs} forest-fire runs, {comp} left limits compared, {viol} violations, whole cluster erased at once: {atom}')
    print(f'  negative control (regrowth ignored): violated in {cv} of {cr} runs')
    print(f"CLAIM 1: {'PASS' if ok1 else 'FAIL'} (finite tests of the comparison Lemma 7 and the exponent arithmetic. The theorem rests on proof.md)")

    # CLAIM 2: deterministic lemma
    a1 = test_lemma(rng, 160, 28, 0.51, 0.01, 30); a2 = test_lemma(rng, 90, 44, 0.51, 0.01, 30)
    a3 = test_lemma(rng, 80, 28, 0.50, 0.0, 30)
    c = control_lemma(rng, 40, 28, 0.52, 0.02)
    tot = a1[0]+a2[0]+a3[0]; bad = a1[1]+a2[1]+a3[1]
    du = duality_test(random.Random(22), 3000)
    print(f'  duality (T2) on 3000 random sectors: {du[1]} crossed, {du[2]} blocked, {du[0]} violations')
    ok2 = sane and du[0] == 0 and min(du[1:]) > 300 and bad == 0 and tot > 1000 and c[1] > 0
    print(f'  six-arm lemma: 330 crossed rooted clusters, {tot} annuli of width at least 5, {bad} violations, thickest annulus {max(a1[2],a2[2],a3[2])}')
    print(f'  negative control (centres that are not passage sites): conclusion fails for {c[1]} of {c[0]}')
    print(f"CLAIM 2: {'PASS' if ok2 else 'FAIL'} (random instances. The lemma rests on proof.md)")

    # CLAIM 3: stability induction
    dy = check_dyadic(); s1 = recursion(35/12, 1e-7); s2 = recursion(35/12, 1e-7, J=90); s3 = recursion(1.9, 1e-7, J=150)
    ok3 = dy and s1 < 2 and s2 < 2 and s3 == float('inf')
    print(f'  dyadic inclusions for all i<j<=40: {dy}. Model recursion with exponent 35/12: sup ratio below 2 up to 2^60 and 2^90: {s1<2 and s2<2}')
    print(f'  negative control (exponent 1.9, below 2): recursion blows up: {s3 == float("inf")}')
    print(f"CLAIM 3: {'PASS' if ok3 else 'FAIL'} (inclusions exact, recursion in a model with all constants 1. Theorem 3 rests on proof.md)")

    # CLAIM 4: geometry of the rooted crossing bound, and every crossing uses a passage site
    g1 = check_geometry(256); g2 = check_geometry(512); b = check_bulk_balls(256, rng); b2 = check_bulk_balls(512, rng, 1000)
    ng = check_geometry(256, frac=2)          # radius m/2 instead of m/8: must leave D
    hit = a1[3] and a2[3] and a3[3]
    ok4 = g1[0] == g2[0] == b[0] == b2[0] == 0 and ng[0] > 0 and hit
    print(f'  exact inclusions, every site of every ball, at n=256, 512: {g1[1]+g2[1]+b[1]+b2[1]} tests, {g1[0]+g2[0]+b[0]+b2[0]} failures. Every crossing has a passage site: {hit}')
    print(f'  negative control (balls of radius m/2): {ng[0]} failures')
    print(f"CLAIM 4: {'PASS' if ok4 else 'FAIL'} (geometry of the bound. The probability estimate rests on proof.md)")

    # CLAIM 5: after the burning no cluster joins the inside to the outside, end to end
    r5 = random.Random(5); R = [burnt_frame(r5, 16, 0.10) for _ in range(150)]
    Rb = [burnt_frame(r5, 16, 1.2) for _ in range(40)]
    nc = sum(a for a, _ in R); v = sum(a and b for a, b in R+Rb); big = sum(b for _, b in Rb)
    sep = all(4*8**j < 8**(j+1) for j in range(60))
    ok5 = nc > 20 and v == 0 and big > 0 and sep
    print(f'  burnt frame: static event NC in {nc} of {len(R)} runs with delta=0.10. Runs with NC and a later crossing: {v}')
    print(f'  negative control (delta=1.2, far too large): a crossing appears in {big} of {len(Rb)} runs. Scale windows disjoint: {sep}')
    print(f"CLAIM 5: {'PASS' if ok5 else 'FAIL'} (finite end-to-end runs. The corollary rests on proof.md)")

    print(f'time below 600 s: {time.time()-t0 < 600}')
    sys.exit(0 if ok1 and ok2 and ok3 and ok4 and ok5 else 1)
if __name__ == '__main__': main()
