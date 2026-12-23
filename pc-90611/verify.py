#!/usr/bin/env python3
"""Exact checks for the claims in README.md. Standard library only. Run: python3 -I verify.py"""
import sys, os, json, math, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(sys.argv[0]))
OK = {}
def claim(n, ok, text):
    OK[n] = OK.get(n, True) and ok
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)
def control(ok, text):
    OK['c'] = OK.get('c', True) and ok
    print(f"CONTROL: {'PASS' if ok else 'FAIL'}  {text}", flush=True)

def rho_upper(d, N=60):
    """rational upper bound of rho(d)=d+(1-d)log(1-d)=sum_{j>=2} d^j/(j(j-1))"""
    if d >= 1: return F(1)
    s = F(0); q = d
    for j in range(2, N + 1):
        q *= d; s += q / (j * (j - 1))
    return min(s + q * d / (N * (N + 1) * (1 - d)), F(1))
def rho_lower(d, N=60):
    s = F(0); q = d
    for j in range(2, N + 1):
        q *= d; s += q / (j * (j - 1))
    return s

# ---------- planarity by Wagner's theorem (small graphs only) ----------
def planar(n, edges):
    start = frozenset(frozenset(e) for e in edges if e[0] != e[1])
    seen = set(); stack = [start]
    while stack:
        g = stack.pop()
        if g in seen: continue
        seen.add(g)
        nb = {}
        for e in g:
            a, b = tuple(e); nb.setdefault(a, set()).add(b); nb.setdefault(b, set()).add(a)
        v4 = [v for v in nb if len(nb[v]) >= 4]
        for c in itertools.combinations(v4, 5):
            if all(b in nb[a] for a, b in itertools.combinations(c, 2)): return False
        v3 = [v for v in nb if len(nb[v]) >= 3]
        for c in itertools.combinations(v3, 3):
            if len((nb[c[0]] & nb[c[1]] & nb[c[2]]) - set(c)) >= 3: return False
        if len(g) < 9: continue
        for e in g:
            a, b = tuple(e)
            stack.append(frozenset(frozenset(a if x == b else x for x in f) for f in g if f != e))
    return True

def comp(n, edges, w, s):
    adj = [[] for _ in range(n)]
    for i, (a, b) in enumerate(edges):
        if w >> i & 1: adj[a].append(b); adj[b].append(a)
    seen = {s}; st = [s]
    while st:
        for y in adj[st.pop()]:
            if y not in seen: seen.add(y); st.append(y)
    return seen

# ---------- left-first DFS in a drawing with straight edges ----------
class Disc:
    """inner vertices with coordinates, root with stub point, exits = (inner vertex, leaf point)"""
    def __init__(s, pos, inner, root, stub, exits, circle=None):
        s.n = len(pos); s.pos = list(pos) + [p for _, p in exits]
        s.edges = list(inner) + [(u, s.n + i) for i, (u, _) in enumerate(exits)]
        s.root = root; s.stub = stub; s.leaves = [s.n + i for i in range(len(exits))]
        cx = sum(p[0] for p in pos) / len(pos); cy = sum(p[1] for p in pos) / len(pos)
        ang = lambda p: math.atan2(p[1] - cy, p[0] - cx)
        a0 = ang(stub)
        s.rank = {l: (a0 - ang(s.pos[l])) % (2 * math.pi) for l in s.leaves}   # clockwise from the stub
        s.inc = {v: [] for v in range(len(s.pos))}
        for i, (a, b) in enumerate(s.edges): s.inc[a].append((i, b)); s.inc[b].append((i, a))
        s.order = {}
        for v in range(len(s.pos)):
            px, py = s.pos[v]; A = lambda q: math.atan2(q[1] - py, q[0] - px)
            for par in ([None] if v == root else []) + [y for _, y in s.inc[v]]:
                r = A(stub) if par is None else A(s.pos[par])
                s.order[v, par] = [t for t in sorted(s.inc[v], key=lambda t: (r - A(s.pos[t[1]])) % (2 * math.pi)) if t[1] != par]
    def run(s, w):
        """returns [(edge, state)], {leaf: number of revealed edges at discovery}"""
        hist = []; disc = {s.root}; tau = {}
        def go(v, par):
            for i, y in s.order[v, par]:
                if y in disc: continue
                st = w >> i & 1; hist.append((i, st))
                if st:
                    disc.add(y)
                    if y >= s.n: tau[y] = len(hist)
                    else: go(y, v)
        go(s.root, None)
        return hist, tau

def growth_ok(D):
    m = len(D.edges); bad = 0; cnt = 0; last = {}
    runs = [D.run(w) for w in range(1 << m)]
    for w in range(1 << m):
        t = runs[w][1]; last[w] = max(t, key=D.rank.get) if t else None
    for w in range(1 << m):
        f = last[w]
        if f is None: continue
        for k, (i, st) in enumerate(runs[w][0]):
            if k >= runs[w][1][f]: break
            if not st:
                cnt += 1; bad += last[w | 1 << i] != f
    return bad, cnt, runs, last

def grid(a, b): 
    pos = [(x, y) for y in range(b) for x in range(a)]; ed = []
    for y in range(b):
        for x in range(a):
            if x + 1 < a: ed.append((y * a + x, y * a + x + 1))
            if y + 1 < b: ed.append((y * a + x, y * a + a + x))
    return pos, ed

def claim1():
    rng = random.Random(1)
    p1, e1 = grid(3, 2); p2, e2 = grid(3, 3)
    insts = {
      '3x2 grid with diagonal, 4 exits': Disc(p1, e1 + [(1, 3)], 0, (-1, -.6), [(3, (-1, 1.8)), (4, (1, 3)), (5, (3, 1.7)), (2, (3.3, -.8))]),
      '3x3 grid, root mid-side, 3 exits': Disc(p2, e2, 1, (1, -2), [(3, (-2, 1)), (8, (3.5, 3.4)), (2, (3.6, -1.3))]),
    }
    for name, D in insts.items():
        bad, cnt, runs, last = growth_ok(D)
        m = len(D.edges); extra = 2 if m <= 12 else 0     # extra edges lie outside the explored region
        M = m + extra; tests = 0; ok = bad == 0 and cnt > 0; worst = F(0)
        for trial in range(12 if extra else 2):
            num, den = rng.choice([(1, 2), (1, 3), (2, 3), (3, 4)])
            wt = [num ** bin(w).count('1') * (den - num) ** (M - bin(w).count('1')) for w in range(1 << M)]
            tot = den ** M
            cg = [rng.randint(0, 3) for _ in range(M)]; base = rng.randint(0, 2); thr = rng.randint(0, 6)
            g = [0] * (1 << M)
            for w in range(1 << M):
                s = sum(cg[i] for i in range(M) if w >> i & 1)
                g[w] = base + (s if s >= thr else 0) if trial else 1
            Dm = {}; eps = F(0)
            for l in D.leaves:
                c = [rng.randint(0, 3) for _ in range(M)]; c[D.leaves.index(l) + m - len(D.leaves)] = rng.choice([0, 0, 1])
                t = rng.randint(1, max(2, sum(c) // 2))
                Dm[l] = [sum(c[i] for i in range(M) if w >> i & 1) < t for w in range(1 << M)]
                eps = max(eps, F(sum(wt[w] for w in range(1 << M) if Dm[l][w]), tot))
            if not 0 < eps < 1: continue
            # X_f at discovery: exact conditional probability given the revealed history
            cellP = {}; cellD = {}; mask = (1 << m) - 1; key = {}
            for v in range(1 << m):
                for l, tm in runs[v][1].items():
                    key[v, l] = (l, tuple(runs[v][0][:tm]))
            for w in range(1 << M):
                for l in runs[w & mask][1]:
                    k = key[w & mask, l]; cellP[k] = cellP.get(k, 0) + wt[w]
                    if Dm[l][w]: cellD[k] = cellD.get(k, 0) + wt[w]
            mean = F(0); H = 0; Fail = 0
            for w in range(1 << M):
                v = w & mask; f = last[v]
                if f is None: continue
                k = key[v, f]; H += g[w] * wt[w]; mean += F(g[w] * wt[w] * cellD.get(k, 0), cellP[k])
                if all(Dm[l][w] for l in runs[v][1]): Fail += g[w] * wt[w]
            d = F(Fail, H); tests += 1
            ok &= mean <= eps * H and rho_upper(d) <= eps
            worst = max(worst, rho_upper(d) / eps)
        claim(1, ok and tests > 0, f"weighted planar bound, {name}: growth lemma on {cnt} edge flips ({bad} failures), mean estimate and rho(d)<=eps exact in {tests} random weighted cases, largest rho(d)/eps = {float(worst):.3f}")
    grd = all(rho_lower(F(i, 100)) >= F(i, 100) ** 2 / 2 for i in range(100))
    claim(1, grd, "psi(eps) <= sqrt(2 eps) (rho(d) >= d^2/2 on a grid of 100 rational points, proof by power series)")

# ---------- Theorem B on concrete graphs ----------
def regions(n, edges, B, Z):
    out = {}
    for z in Z:
        allowed = (set(range(n)) - set(B) - set(Z)) | {z}
        idx = [i for i, (a, b) in enumerate(edges) if a in allowed and b in allowed]
        K = comp(n, [edges[i] for i in idx], (1 << len(idx)) - 1, z)
        inner = [i for i in idx if edges[i][0] in K]
        ex = [i for i, (a, b) in enumerate(edges) if (a in K and b in B) or (b in K and a in B)]
        M = {a if a in K else b for a, b in (edges[i] for i in ex)}
        plus = [edges[i] for i in inner] + [(u, n) for u in M | {z}]
        out[z] = (inner, ex, plus)
    return out

def theoremB(num, name, n, edges, o, B, Z, trials, seed, k1_nonplanar):
    rng = random.Random(seed); m = len(edges); N = 1 << m
    reg = regions(n, edges, B, Z)
    pl = all(planar(n + 1, reg[z][2]) for z in Z)
    single = planar(n + 1, regions(n, edges, B, [o])[o][2])
    adjZ = comp(n, [e for e in edges if e[0] not in Z and e[1] not in Z], (1 << m) - 1, o)
    meets = o in Z or not (adjZ & set(B))
    reach = []; cnt = []; cover = True
    for w in range(N):
        C = comp(n, edges, w, o); reach.append([b for b in B if b in C]); c = 0
        for z in Z:
            if z in C:
                inner, ex, _ = reg[z]; mk = sum(1 << i for i in inner); Kz = comp(n, edges, w & mk, z)
                c += any(w >> i & 1 and (edges[i][0] in Kz or edges[i][1] in Kz) for i in ex)
        cnt.append(c); cover &= (c > 0) == bool(reach[-1])
    k = len(Z); ok = pl and meets and cover and (not single) == k1_nonplanar; done = 0; worst = F(0); mx = (0, 0)
    pop = [bin(w).count('1') for w in range(N)]
    for t in range(trials):
        num_, den = rng.choice([(1, 2), (1, 3), (1, 4), (2, 3)])
        wt = [num_ ** pop[w] * (den - num_) ** (m - pop[w]) for w in range(N)]; tot = den ** m
        # adversarial marks: smallest decreasing events containing a chosen bad set
        c = [rng.randint(0, 2) + (t % 3 == 0) for _ in range(m)]; thr = rng.randint(1, max(1, sum(c) // 2))
        few = rng.randint(1, len(B))
        bad = [bool(reach[w]) and len(reach[w]) <= few and sum(c[i] for i in range(m) if w >> i & 1) <= thr for w in range(N)]
        Dm = {}; eps = F(0)
        for b in B:
            a = [bad[w] and b in reach[w] for w in range(N)]
            for i in range(m):
                bit = 1 << i
                for w in range(N):
                    if not w & bit and a[w | bit]: a[w] = True
            Dm[b] = a; eps = max(eps, F(sum(wt[w] for w in range(N) if a[w]), tot))
        if not 0 < eps < 1: continue
        H = sum(wt[w] for w in range(N) if reach[w]); EN = F(sum(wt[w] * cnt[w] for w in range(N)), H)
        d = F(sum(wt[w] for w in range(N) if reach[w] and all(Dm[b][w] for b in reach[w])), H)
        done += 1; ok &= EN <= k and rho_upper(d / EN) <= eps
        worst = max(worst, rho_upper(d / EN) / eps); mx = max(mx, (float(d / eps), float(eps)))
    claim(num, ok and done > 0, f"{name}: k={k}, exit regions planar={pl}, planar with Z={{o}} alone={single}, H = union of exit events on all {N} configurations={cover}, delta<=psi(eps)E[N|H] exact for {done} adversarial mark families, largest rho/eps={float(worst):.3f}")

def claim2():
    K4 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    e = K4 + [(2, 4), (2, 5), (4, 5), (4, 6), (5, 7), (1, 6), (3, 7), (6, 7)]
    theoremB(2, "K4 core, three separating vertices, boundary vertices adjacent", 8, e, 0, [6, 7], [1, 2, 3], 9, 2, True)
def claim3():
    tri = lambda a: [(a, a + 1), (a + 1, a + 2), (a, a + 2)]
    e = tri(0) + tri(3) + tri(6) + [(i, i + 3) for i in range(6)]
    theoremB(3, "nested triangles, o on the outer face, B on the inner face, curve through 3 vertices", 9, e, 0, [7, 8], [0, 3, 6], 7, 3, True)

# ---------- stress test of the constant: Badalov's trees (k=1) ----------
def leafcount(h):
    """integer weights c[j] and denominator: law of the number of root-connected leaves, depth h, p=1/2"""
    c, den = [0, 1], 1
    for _ in range(h):
        a = c[:]; a[0] += den                      # one branch: edge closed, or open and then c
        sq = [0] * (2 * len(a) - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(a): sq[i + j] += x * y
        c, den = sq, 4 * den * den
    return c, den

def trees():
    # direct enumeration at depth 2 (6 edges): D_b = fewer than K leaves other than b are joined to the path from o to b
    ed = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]; par = {1: 0, 2: 0, 3: 1, 4: 1, 5: 2, 6: 2}; L = [3, 4, 5, 6]
    c, den = leafcount(2); ok = True
    for K in (1, 2, 3):
        H = fail = 0; mark = dict.fromkeys(L, 0)
        for w in range(64):
            C = comp(7, ed, w, 0); R = [b for b in L if b in C]; H += bool(R); D = {}
            for b in L:
                on = {(par[b], b), (0, par[b])}; w2 = w | sum(1 << i for i, e in enumerate(ed) if e in on)
                D[b] = len([x for x in L if x != b and x in comp(7, ed, w2, 0)]) < K; mark[b] += D[b]
            fail += bool(R) and all(D[b] for b in R)
        ok &= H == F(64 * (den - c[0]), den) and fail == F(64 * sum(c[1:K + 1]), den)
        ok &= all(F(x, 64) == F(sum(j * c[j] for j in range(1, K + 1)), den) for x in mark.values())
    out = []
    for h in (3, 6, 9):
        c, den = leafcount(h); best = (F(0), 0, 0); run = mean = 0
        for K in range(1, 2 ** h):
            run += c[K]; mean += K * c[K]; eps = F(mean, den); d = F(run, den - c[0])
            if eps > F(1, 2): break
            ok &= rho_upper(d) <= eps
            best = max(best, (rho_lower(d) / eps, float(eps), float(d)))
        out.append(f"depth {h}: {float(best[0]):.3f} (eps={best[1]:.4f}, delta={best[2]:.4f})")
    claim(2, ok, "k=1 stress test on Badalov's binary trees, exact, formula confirmed by enumeration at depth 2, largest rho(delta)/eps over eps<=1/2: " + ", ".join(out))

# ---------- certificate for the K4 core ----------
class Bad(Exception): pass
CE = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (1, 4), (2, 5), (3, 6)]; EX = (4, 5, 6); HALF = F(1, 2)
def walk(cert, visit=None):
    """independent check of conditions (mean), (monotone), (mass), (end). visit(history) gets the leaves of the tree"""
    adj = {v: set() for v in range(7)}
    for a, b in CE: adj[a].add(b); adj[b].add(a)
    n = [0]
    def rec(tree, S, tested, found, mass, w):
        # weights in the file are multiplied by the probability mass of the random choices made so far
        n[0] += 1
        need = lambda c, t: None if c else (_ for _ in ()).throw(Bad(t))
        for f in w: need(w[f] >= 0, 'negative weight')
        def avail(v): return [u for u in S if u in adj[v] and (u, v) not in tested]
        reach = set(S); ch = True
        while ch:
            ch = False
            for v in range(7):
                if v not in reach and any(u in adj[v] and (u, v) not in tested for u in reach): reach.add(v); ch = True
        for f in w: need(f in reach or w[f] == 0, 'weight on an unreachable exit')
        live = [f for f in w if f in reach]
        if not live: need(tree == [], 'steps after the end'); return
        need(sum(F(o[1]) for o in tree) == mass, 'choice probabilities')
        acc = dict.fromkeys(live, F(0))
        for v, ms, g1, g0, t1, t0 in tree:
            ms = F(ms); need(ms > 0 and v not in S and avail(v), 'illegal step')
            q = 1 - HALF ** len(avail(v)); a = {f: F(g1[str(f)]) for f in live}; z = {f: F(g0[str(f)]) for f in live}
            for f in live: need(a[f] >= z[f], 'monotonicity'); acc[f] += q * a[f] + (1 - q) * z[f]
            tt = tested | {(u, v) for u in avail(v)}
            rec(t0, S, tt, found, ms, z)
            if v in EX:
                need(sum(a.values()) == ms if not found else sum(a.values()) <= ms, 'mass')
                rec(t1, S | {v}, tt, True, ms, {f: a[f] for f in live if f != v})
            else: rec(t1, S | {v}, tt, found, ms, a)
        for f in live: need(acc[f] == w[f], 'mean')
    root = {int(k): F(x) for k, x in cert['root'].items()}
    need = set(root) == set(EX)
    if not need: raise Bad('root')
    rec(cert['tree'], frozenset([0]), frozenset(), False, F(1), root)
    return n[0], sum(root.values())

def claim45():
    cert = json.load(open(os.path.join(HERE, 'k4_certificate.json')))
    N = 1 << 9; conf = [comp(7, CE, w, 0) for w in range(N)]; h = F(sum(1 for C in conf if C & set(EX)), N)
    try: nodes, tot = walk(cert); ok = tot == h
    except Bad as x: nodes, tot, ok = 0, 0, False; print('  certificate error:', x)
    k5 = planar(5, [e for e in CE if max(e) < 4] + [(4, i) for i in range(4)])
    line5 = (5, ok and not k5, f"exact monotone weight for the K4 core at p=1/2: {nodes} histories checked, total start weight {tot} = P(H) = {h}, K_o^+ = K5 planar={k5}")
    # Theorem C on the certificate: E[Y 1_H] <= eps P(H) and rho(delta) <= eps for random decreasing marks
    rng = random.Random(4); good = True; done = 0; worst = F(0)
    for t in range(60):
        Dm = {}; eps = F(0)
        for f in EX:
            c = [rng.randint(0, 3) for _ in CE]; c[f + 2] = 0; thr = rng.randint(1, max(1, sum(c) * 2 // 3))
            Dm[f] = [sum(c[i] for i in range(9) if w >> i & 1) < thr for w in range(N)]; eps = max(eps, F(sum(Dm[f]), N))
        if not 0 < eps < 1: continue
        def rec(tree, S, cfg, Y):
            """returns E[Y 1_H] restricted to cfg, following the (random) choices of the certificate"""
            if not tree: return F(len(cfg), N) * Y if Y is not None else F(0)
            r = F(0); ms = sum(F(o[1]) for o in tree)
            for v, m_, _, _, t1, t0 in tree:
                es = [i for i, (a, b) in enumerate(CE) if (a == v and b in S) or (b == v and a in S)]
                op = [w for w in cfg if any(w >> i & 1 for i in es)]; cl = [w for w in cfg if not any(w >> i & 1 for i in es)]
                y = Y
                if v in EX:
                    x = F(sum(Dm[v][w] for w in op), len(op)); y = x if Y is None else min(x, Y)
                r += F(m_) / ms * (rec(t1, S | {v}, op, y) + rec(t0, S, cl, Y))
            return r
        EY = rec(cert['tree'], frozenset([0]), range(N), None)
        d = F(sum(1 for w in range(N) if conf[w] & set(EX) and all(Dm[f][w] for f in EX if f in conf[w])), N) / h
        done += 1; good &= EY <= eps * h and rho_upper(d) <= eps; worst = max(worst, rho_upper(d) / eps)
    claim(4, good and done > 0, f"sufficient criterion followed on the certificate: E[Y 1_H]<=eps P(H) and rho(delta)<=eps exact in {done} random mark families, largest rho/eps={float(worst):.3f}")
    claim(*line5)
    # controls
    c2 = json.loads(json.dumps(cert)); c2['tree'][0][2]['5'] = str(F(c2['tree'][0][2]['5']) + F(1, 1024))
    try: walk(c2); r = False
    except Bad: r = True
    control(r, "a certificate with one changed number is rejected")

def controls():
    s3 = math.sqrt(3) / 2
    D = Disc([(0, 0), (0, 1), (s3, -.5), (-s3, -.5)], [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3), (1, 3)], 0, (.3, .9 * .3),
             [(1, (0, 2)), (2, (2 * s3, -1)), (3, (-2 * s3, -1))])
    bad, cnt, _, _ = growth_ok(D)
    control(bad > 0, f"origin inside the K4 core (not on the outer face): the growth lemma fails for {bad} of {cnt} flips")
    n = 24; P = lambda N, s: F(sum(math.comb(N, j) for j in s), 2 ** N)
    eps = P(3 * n, range(n)); h = P(5 * n, range(2 * n, 5 * n + 1)); d = P(5 * n, range(2 * n, 3 * n)) / h
    control(rho_lower(d) > eps, f"Flammant's Proposition 2.5 with n={n} (events that are not connections): eps={float(eps):.2e}, delta={float(d):.4f} violates the bound")

claim1(); claim2(); trees(); claim3(); claim45(); controls()
allok = all(OK.values()) and set(OK) == {1, 2, 3, 4, 5, 'c'}
print('ALL PASS' if allok else 'SOME CHECK FAILED'); sys.exit(0 if allok else 1)
