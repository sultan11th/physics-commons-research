"""Checks for: a two-step Copy Lemma inequality that no single GMAXE instance certifies.
Run inside out/:  python3 -I verify.py      (standard library only, exact integers only)"""
import itertools, json, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
results = {}
def report(n, ok, text):
    results[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)
    print("  [time after claim %d: %.0fs]" % (n, time.time() - T0), file=sys.stderr, flush=True)

# ------------------------------------------------------------------ the matroid f and the inequality
N13 = "ABCabcopqrstu"
LINES13 = ["ABpstu", "oaA", "obB", "ocCs", "abp", "acqt", "bcru", "ACq", "BCr"]
L = "ABpstu"
def plane_rank(points, lines):
    ls = [frozenset(x) for x in lines]
    def f(S):
        S = frozenset(S)
        if len(S) <= 2: return len(S)
        return 2 if any(S <= l for l in ls) else 3
    return f
f13 = plane_rank(N13, LINES13)
# (coefficient, set): the inequality is  sum coefficient * h(set) >= 0
def star():
    d = {}
    def h(s, k): d[frozenset(s)] = d.get(frozenset(s), 0) + k
    # upper bounds (right side)
    for k, a, b, s in ((3,"cCs","ocs","s"), (3,"cqt","act","t"), (3,"CqA","oaA","A"), (1,"cru","bcu","u"), (1,"CrB","obB","B")):
        h(a, k); h(b, k); h(s, -k)
    # lower bounds (left side)
    h("c",-2); h("c"+L,-2); h(L,2); h("o",-2); h("C"+L,-2); h(L,2); h("a",-1); h("q"+L,-1); h(L,1)
    h("pqr",-1); h("a"+L,-1); h(L,1); h("abp",1); h("ab",-1)
    h("cCq",-4); h("c"+L,-4); h(L,4); h("cCr",-1); h("c"+L,-1); h(L,1)
    return {s: k for s, k in d.items() if k}
STAR = star()
def value(rank): return sum(k * rank(s) for s, k in STAR.items())

def is_polymatroid(ground, rank):
    """all elemental Shannon inequalities, exact"""
    g = list(ground); n = len(g); full = (1 << n) - 1
    tab = [rank([g[i] for i in range(n) if m >> i & 1]) for m in range(1 << n)]
    if tab[0] != 0: return False
    if any(tab[full] < tab[full ^ (1 << i)] for i in range(n)): return False
    for i, j in itertools.combinations(range(n), 2):
        a, b = 1 << i, 1 << j; ab = a | b
        for m in range(1 << n):
            if not m & ab and tab[m|a] + tab[m|b] < tab[m|ab] + tab[m]: return False
    return True

def claim1():
    ok = all(len(set(x) & set(y)) <= 1 for x, y in itertools.combinations(LINES13, 2))
    ok &= is_polymatroid(N13, f13)
    v = value(f13)
    # negative control: declaring p,q,r collinear removes the violation
    # (the family is then still a linear space), and a pair of lines sharing two points is rejected
    des = plane_rank(N13, LINES13 + ["pqr"])
    bad = plane_rank(N13, LINES13 + ["ABC"])
    ctrl = value(des) == 0 and is_polymatroid(N13, des) and not is_polymatroid(N13, bad)
    report(1, ok and v == -1 and ctrl, "f is a rank 3 matroid on 13 points, inequality value at f = %d, number of terms = %d, controls %s" % (v, len(STAR), ctrl))

# ------------------------------------------------------------------ the two-step copy certificate
S1_new = {"o'":"o", "a'":"a", "b'":"b", "c'":"c"}
S2_new = {"a''":"a'", "q''":"q"}
S2_over = {"c", "c'", "o'", "C"}
def equality_legal(e):
    kind = e[1]
    if kind == "iso1":        # h(S') = h(S) for S' inside copies + L
        S, T = e[2], e[3]
        return all(x in S1_new or x in L for x in S) and sorted(S1_new.get(x, x) for x in S) == sorted(T)
    if kind == "ind1":        # I(copies ; N minus L | L) = 0
        return set(e[2]) == set(S1_new) and set(e[3]) == set(N13) - set(L) and set(e[4]) == set(L)
    if kind == "iso2":
        S, T = e[2], e[3]
        return all(x in S2_new or x in S2_over for x in S) and sorted(S2_new.get(x, x) for x in S) == sorted(T)
    if kind == "ind2":        # the second new block is independent of any set of old variables outside, given the over set
        old = set(N13) | set(S1_new)
        return set(e[2]) == set(S2_new) and set(e[3]) <= old - S2_over and set(e[4]) == S2_over
    return False
def certificate_ok(c):
    known = set(N13) | set(S1_new) | set(S2_new)
    d = {}
    def h(s, k):
        s = frozenset(s)
        assert s <= known
        if s: d[s] = d.get(s, 0) + k
    def mi(k, a, b, c_): h(a + c_, k); h(b + c_, k); h(a + b + c_, -k); h(c_, -k)
    for k, a, b, c_ in c["shannon"]:
        if not (isinstance(k, int) and k > 0): return False
        mi(k, a, b, c_)
    for e in c["equalities"]:
        if not isinstance(e[0], int) or not equality_legal(e): return False
        if e[1].startswith("iso"): h(e[2], e[0]); h(e[3], -e[0])
        else: mi(e[0], *e[2:])
    return {s: k for s, k in d.items() if k} == STAR
def claim2():
    c = json.load(open(os.path.join(HERE, "certificate.json")))
    ok = certificate_ok(c)
    ctrl = 0; tot = 0
    for part in ("shannon", "equalities"):          # every single item is needed: dropping or changing one must fail
        for i in range(len(c[part])):
            for mode in (0, 1):
                e = json.loads(json.dumps(c))
                if mode: e[part][i][0] += 1
                else: del e[part][i]
                tot += 1; ctrl += not certificate_ok(e)
    report(2, ok and ctrl == tot, "exact identity with %d Shannon terms and %d copy equalities (two steps), %d of %d corrupted certificates rejected"
           % (len(c["shannon"]), len(c["equalities"]), ctrl, tot))

# ------------------------------------------------------------------ the inequality on linear (entropic) polymatroids
PR = 10007
def rank_mod(rows, p=PR):
    rows = [r[:] for r in rows]; rk = 0
    if not rows: return 0
    for col in range(len(rows[0])):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col] % p), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][col], -1, p)
        for i in range(rk + 1, len(rows)):
            t = rows[i][col] * inv % p
            if t: rows[i] = [(x - t * y) % p for x, y in zip(rows[i], rows[rk])]
        rk += 1
        if rk == len(rows): break
    return rk
def cross(u, v, p=PR): return [(u[1]*v[2]-u[2]*v[1]) % p, (u[2]*v[0]-u[0]*v[2]) % p, (u[0]*v[1]-u[1]*v[0]) % p]
def claim3():
    rnd = random.Random(5); worst = None; cnt = 0
    for _ in range(1500):
        dim = rnd.randint(2, 6)
        p = rnd.choice([2, 3, PR])
        sp = {}
        pool = [[rnd.randrange(p) for _ in range(dim)] for _ in range(rnd.randint(3, 9))]
        for x in N13:
            sp[x] = [rnd.choice(pool) if rnd.random() < .7 else [rnd.randrange(p) for _ in range(dim)] for _ in range(rnd.randint(1, 2))]
        v = value(lambda S: rank_mod([r for x in S for r in sp[x]], p)); cnt += 1
        worst = v if worst is None else min(worst, v)
    # true Desargues configurations: tight
    tight = 0
    for _ in range(50):
        o, A, B, C = [[rnd.randrange(PR) for _ in range(3)] for _ in range(4)]
        def on(u, v): k = rnd.randrange(1, PR); return [(x + k*y) % PR for x, y in zip(u, v)]
        a, b, c = on(o, A), on(o, B), on(o, C)
        AB = cross(A, B)
        q = cross(cross(A, C), cross(a, c)); r = cross(cross(B, C), cross(b, c)); pp = cross(AB, cross(a, b))
        s = cross(AB, cross(o, C)); t = cross(AB, cross(a, c)); u = cross(AB, cross(b, c))
        P = dict(A=A,B=B,C=C,a=a,b=b,c=c,o=o,p=pp,q=q,r=r,s=s,t=t,u=u)
        tight += value(lambda S: rank_mod([P[x] for x in S])) == 0
    report(3, worst >= 0 and tight == 50, "smallest value on %d random linear polymatroids = %d, value 0 on %d of 50 Desargues configurations" % (cnt, worst, tight))

# ------------------------------------------------------------------ Theorem 2: the Markov extension g, built as in proof.md
class Instance:
    """f simple rank 3 (points Np, long lines), M with phi, transversals.  mode: 'proof' or a deliberately wrong variant"""
    def __init__(s, Np, lines, transversals, mode="proof"):
        s.f = plane_rank(Np, lines); s.lines = [frozenset(l) for l in lines if len(l) >= 3]
        s.orig_T = [frozenset(t) for t in transversals]; s.M0 = sorted(set().union(*s.orig_T)); s.mode = mode
        s.identify(); s.split(); s.build()
    def cl(s, S):
        S = frozenset(S)
        if len(S) < 2: return S
        for l in s.lines:
            if len(S & l) >= 2: return l if S <= l else None      # None = everything
        return S if len(S) == 2 else None
    def identify(s):                       # step 1
        par = {x: x for x in s.M0}
        def find(x):
            while par[x] != x: x = par[x]
            return x
        changed = True
        while changed:
            changed = False
            Ts = sorted({frozenset(find(x) for x in t) for t in s.orig_T}, key=sorted)
            for T, U in itertools.combinations(Ts, 2):
                I = [x[0] for x in T & U]; c = s.cl(I)
                if c is None: c = {x[0] for x in T}
                a = {x[0]: x for x in T}; b = {x[0]: x for x in U}
                for n in sorted(c):
                    if find(a[n]) != find(b[n]): par[find(a[n])] = find(b[n]); changed = True
                if changed: break
        s.pi = {x: find(x) for x in s.M0}
        s.T = sorted({frozenset(s.pi[x] for x in t) for t in s.orig_T}, key=sorted); s.M = sorted(set(s.pi.values()))
        s.real_lines = sorted({frozenset(x for x in T if x[0] in l) for T in s.T for l in s.lines}, key=sorted)
        s.adj = {x: set() for x in s.M}
        for T in s.T:
            for x in T: s.adj[x] |= T - {x}
    def low(s, D): return len(D) <= 2 or any(D <= l for l in s.real_lines)
    @staticmethod
    def comps(V, adj):
        V = set(V); out = []
        for v in sorted(V):                # sorted: the choices must not depend on hash order
            if v not in V: continue
            V.discard(v); st = [v]; c = {v}
            while st:
                for y in adj[st.pop()] & V: V.discard(y); c.add(y); st.append(y)
            out.append(c)
        return out
    def split(s):                          # step 2, nodes (V, H), tree edges (i, j, D)
        nodes = [(set(s.M), {x: set(v) for x, v in s.adj.items()})]; edges = []; i = 0
        while i < len(nodes):
            V, H = nodes[i]; found = None
            cand = [()] + [(x,) for x in V] + list(itertools.combinations(sorted(V), 2))
            for l in s.real_lines:
                w = sorted(l & V)
                for k in range(3, len(w) + 1): cand += list(itertools.combinations(w, k))
            cand = sorted(set(cand), key=lambda c: (len(c), c))
            for D in cand:
                cs = s.comps(V - set(D), H)
                if len(cs) >= 2: found = (set(D), cs[0]); break
            if found is None: i += 1; continue
            D, A = found
            def sub(U):
                h = {x: H[x] & U for x in U}
                for x in D: h[x] = h[x] | (D - {x})
                return (U, h)
            nodes[i] = sub(A | D); nodes.append(sub(V - A)); j = len(nodes) - 1
            edges = [(j if a == i and not DD <= A | D else a, j if b == i and not DD <= A | D else b, DD) for a, b, DD in edges]
            edges.append((i, j, D))
        s.nodes = nodes; s.edges = edges
    def build(s):                          # steps 3, 4: free planes, evaluated lazily; a line object may live in several nodes
        s.kind = []; s.pl = {}             # pl: line id -> set of points;  nl: node -> list of line ids
        s.on = {}                          # on: point -> set of lines through it
        s.nl = [set() for _ in s.nodes]; s.npts = [set(V) for V, _ in s.nodes]; s.cnt = 0
        for i, (V, H) in enumerate(s.nodes):
            if s.low(V): k = min(len(V), 2)
            elif len(V) == 3 and not any(V <= T for T in s.T): k = 3 if s.mode == "triangles_as_planes" else 2
            else: k = 3
            s.kind.append(k)
            if k == 2: s.newline([i], V)
            if k == 3:
                for l in s.real_lines:
                    if len(l & V) >= 2: s.newline([i], l & V)
        s.Le = []
        for i, j, D in s.edges:
            if len(D) < 2: s.Le.append(None); continue
            x, y = sorted(D)[:2]
            a, b = s.join(i, x, y), s.join(j, x, y)
            if a != b:
                s.pl[a] |= s.pl[b]
                for z in s.pl[b]: s.on[z].discard(b); s.on[z].add(a)
                for k in range(len(s.nodes)):
                    if b in s.nl[k]: s.nl[k].remove(b); s.nl[k].add(a)
                s.Le = [a if z == b else z for z in s.Le]; del s.pl[b]
            s.Le.append(a)
        s.shared = [set() for _ in s.nodes]
        for (i, j, D), l in zip(s.edges, s.Le):
            if l is not None: s.shared[i].add(l); s.shared[j].add(l)
        s.memo = {}
    def newline(s, nodes, pts):
        s.cnt += 1; s.pl[s.cnt] = set(pts)
        for z in pts: s.on.setdefault(z, set()).add(s.cnt)
        for i in nodes: s.nl[i].add(s.cnt)
        return s.cnt
    def join(s, i, x, y):
        for l in sorted(s.on.get(x, ())):
            if l in s.nl[i] and y in s.pl[l]: return l
        return s.newline([i], (x, y))
    def meet(s, i, l, m):
        c = s.pl[l] & s.pl[m]
        if c: return next(iter(c))
        s.cnt += 1; p = ("new", s.cnt); s.pl[l].add(p); s.pl[m].add(p); s.on[p] = {l, m}; return p
    def rank(s, S):                        # rank of a subset of the original M
        S = frozenset(s.pi[x] for x in S)
        if S in s.memo: return s.memo[S]
        pts = set(S); full = set(); fl = set()        # points, full nodes, full lines
        n = len(s.nodes)
        while True:
            size = (len(pts), len(full), len(fl))
            for i in range(n):
                if i in full: fl |= s.shared[i]; continue
                here = {x for x in pts if x in s.npts[i] or not s.nl[i].isdisjoint(s.on.get(x, ()))}
                Fl = sorted(l for l in fl if l in s.nl[i])
                if not Fl and len(here) >= 2:
                    x, y = sorted(here, key=str)[:2]; l = s.join(i, x, y); fl.add(l); Fl = [l]
                if Fl:
                    if s.kind[i] == 2: full.add(i); continue
                    if len(Fl) >= 2 or any(x not in s.pl[Fl[0]] for x in here): full.add(i); continue
                    for m in sorted(s.shared[i]):
                        if m != Fl[0]: pts.add(s.meet(i, Fl[0], m))
                    pts |= {x for x in s.pl[Fl[0]] if x in s.pi}
                elif s.kind[i] <= 1 and here: full.add(i)
            for i in full: pts |= s.npts[i]
            for l in fl: pts |= {x for x in s.pl[l] if not (isinstance(x, tuple) and x[0] == "new")}
            if size == (len(pts), len(full), len(fl)): break
        tot = 0
        for i in range(n):
            if i in full: tot += s.kind[i]
            elif not s.nl[i].isdisjoint(fl): tot += 2
            else: tot += len({x for x in pts if x in s.npts[i] or not s.nl[i].isdisjoint(s.on.get(x, ()))})
        for (i, j, D), l in zip(s.edges, s.Le):
            if l is None: tot -= len(pts & D)
            else: tot -= 2 if l in fl else len(pts & s.pl[l])
        s.memo[S] = tot
        return tot
    # ---- tests, on the ORIGINAL instance
    def restricts(s):
        for T in s.orig_T:
            t = sorted(T)
            subs = range(1 << len(t)) if len(t) <= 8 else [random.getrandbits(len(t)) for _ in range(300)]
            for m in subs:
                S = [x for k, x in enumerate(t) if m >> k & 1]
                if s.rank(S) != s.f([x[0] for x in S]): return False
        return True
    def markov_failures(s, limit, rnd):
        """conditional independence for all (or for sampled) D: components of the graph minus D are independent given D"""
        adj = {x: set() for x in s.M0}
        for T in s.orig_T:
            for x in T: adj[x] |= T - {x}
        n = len(s.M0); bad = tested = 0; rM = s.rank(s.M0)
        if 1 << n <= limit: it = range(1 << n)
        else: it = (sum(1 << i for i in range(n) if rnd.random() < q) for q in (rnd.choice((.15, .3, .45, .6)) for _ in range(limit)))
        for m in it:
            D = [s.M0[i] for i in range(n) if m >> i & 1]; cs = s.comps(set(s.M0) - set(D), adj)
            if len(cs) < 2: continue
            tested += 1; rD = s.rank(D)
            if sum(s.rank(list(c) + D) - rD for c in cs) != rM - rD: bad += 1
        return bad, tested

POOL = [("123", []), ("123", []), ("123", []), ("1234", []), ("1234", ["123"]), ("12345", ["123", "145"]), ("123456", ["124", "235", "136"]),
        ("1234567", ["124", "235", "346", "457", "561", "672", "713"]), ("abcop", ["abp"]), (N13, LINES13)]
def random_instance(rnd, mode="proof", pool=POOL):
    Np, lines = rnd.choice(pool); n = len(Np)
    k = rnd.randint(2, 5) if n > 4 else rnd.randint(3, 11)
    cop = {3: 5, 4: 4}.get(n, 3); base = [tuple((x, 0) for x in Np)]
    for _ in range(k - 1):
        t = dict(rnd.choice(base)); 
        ch = rnd.sample(Np, rnd.randint(1, n)) if rnd.random() < .7 else rnd.sample(Np, rnd.randint(max(1, n - 2), n))
        for x in ch: t[x] = rnd.randrange(cop)
        base.append(tuple(t.items()))
    return Instance(Np, lines, base, mode)
def from_graph(edges, mode="proof"):
    """vertices (colour, index) with colours 1,2,3; every edge becomes a transversal of U_{3,3} with a private third point"""
    T = []
    for k, (x, y) in enumerate(edges):
        z = ({"1","2","3"} - {x[0], y[0]}).pop(); T.append([x, y, (z, 1000 + k)])
    I = Instance("123", [], T, mode); I.core = sorted({v for e in edges for v in e}); return I
def core_failures(I, limit, rnd):
    """all (or sampled) D inside the core vertices"""
    adj = {x: set() for x in I.M0}
    for T in I.orig_T:
        for x in T: adj[x] |= T - {x}
    n = len(I.core); rM = I.rank(I.M0); bad = tested = 0
    for m in (range(1 << n) if 1 << n <= limit else (rnd.getrandbits(n) & (rnd.getrandbits(n) | rnd.getrandbits(n)) for _ in range(limit))):
        D = [I.core[i] for i in range(n) if m >> i & 1]; cs = I.comps(set(I.M0) - set(D), adj)
        if len(cs) < 2: continue
        tested += 1; rD = I.rank(D); bad += sum(I.rank(list(c) + D) - rD for c in cs) != rM - rD
    return bad, tested
def nested_graph(rnd, size):
    """properly 3-coloured graph with many separating nonadjacent pairs: edges are replaced by two-terminal pieces"""
    cnt = itertools.count(); new = lambda c: (c, next(cnt))
    def other(*c): return rnd.choice(sorted({"1","2","3"} - set(c)))
    def piece(x, y, depth):
        """list of edges joining x to y"""
        k = rnd.random()
        if depth == 0 or k < .15:
            if x[0] != y[0]: return [(x, y)]
            z = new(other(x[0])); return [(x, z), (z, y)]
        go = lambda u, v: [(u, v)] if u[0] != v[0] and rnd.random() < .6 else piece(u, v, depth - 1)
        if k < .4: z = new(rnd.choice("123")); return go(x, z) + go(z, y)                          # series
        if k < .55: return piece(x, y, depth - 1) + piece(x, y, depth - 1)                         # parallel
        if k < .85: u, v = new(rnd.choice("123")), new(rnd.choice("123")); return go(x, u) + go(x, v) + go(y, u) + go(y, v) + go(u, v)   # K4 minus xy
        w = [new(rnd.choice("123")) for _ in range(3)]                                             # wheel-like piece
        return go(x, w[0]) + go(x, w[1]) + go(y, w[1]) + go(y, w[2]) + go(w[0], w[1]) + go(w[1], w[2]) + go(w[0], w[2])
    while True:
        x, y = new(rnd.choice("123")), new(rnd.choice("123"))
        E = list(dict.fromkeys(piece(x, y, 2) + piece(x, y, 2)))
        if len({v for e in E for v in e}) <= size: return E
def ring_instance(mode):
    """K4 minus the edge xy on x,y,u,v, together with a path x z y"""
    x, y, u, v, z = ("1",0), ("1",1), ("2",0), ("3",0), ("2",1)
    return from_graph([(x,u),(x,v),(y,u),(y,v),(u,v),(x,z),(z,y)], mode)
def claim4():
    rnd = random.Random(int(os.environ.get("SEED", "1"))); random.seed(2)
    ninst = int(os.environ.get("NINST", "200"))
    bad = tested = shan = tri = virt = multi = lineSep = 0; ok = True; wrong = 0
    for it in range(ninst):
        I = random_instance(rnd)
        ok &= I.restricts()
        b, t = I.markov_failures(4096 if len(I.M0) <= 12 else 1500, rnd); bad += b; tested += t
        tri += any(len(V) == 3 and I.kind[i] == 2 and not I.low(V) for i, (V, H) in enumerate(I.nodes))
        virt += any(len(D) == 2 and max(D) not in I.adj[min(D)] for _, _, D in I.edges)
        lineSep += any(len(D) >= 3 for _, _, D in I.edges); multi += len(I.nodes) >= 3
        if len(I.M0) <= 10: shan += 1; ok &= is_polymatroid(I.M0, I.rank)
        if b or not ok: print("  problem at instance", it, sorted(map(sorted, I.orig_T))); break
    # graphs with many separating nonadjacent pairs (the hard case of the proof)
    nb = nt = nv = npl = nfail = 0; ngraph = int(os.environ.get("NGRAPH", "150"))
    for it in range(ngraph):
        E = nested_graph(rnd, 13); I = from_graph(E)
        ok &= I.restricts(); b, t = core_failures(I, 1024, rnd); nb += b; nt += t
        vp = [e for e in I.edges if len(e[2]) == 2 and max(e[2]) not in I.adj[min(e[2])]]
        nv += bool(vp); npl += any(I.kind[i] == 3 and I.kind[j] == 3 for i, j, _ in vp)
        if it < 40: nfail += core_failures(from_graph(E, "triangles_as_planes"), 1024, rnd)[0] > 0
        if b: print("  problem at graph", it, E); break
    # named instance: the transversals of two successive full copies of the 13-point matroid
    def copy_step(Ts, over, tag):
        new = [[x if x in over else (x[0], x[1] + tag) for x in T] for T in Ts]
        return Ts + new
    T1 = copy_step([[(x, 0) for x in N13]], {(x, 0) for x in L}, 1)
    T2 = copy_step(T1, {("c",0),("c",1),("o",1),("C",0)}, 2)
    big = Instance(N13, LINES13, T2)
    ok &= big.restricts(); bb, bt = big.markov_failures(4000, rnd)
    r1, r2 = core_failures(ring_instance("proof"), 1024, rnd), core_failures(ring_instance("triangles_as_planes"), 1024, rnd)
    report(4, ok and bad == 0 and nb == 0 and bb == 0 and bt > 0 and r1[0] == 0 and r2[0] > 0 and nfail > 0,
           "Theorem 2 construction, exact tests")
    print("   random instances %d: %d failures in %d separations, %d full Shannon checks, all restrictions equal f: %s" % (ninst, bad, tested, shan, ok))
    print("     (with separating nonadjacent pairs %d, triangle nodes %d, line separators of size >= 3: %d, at least 3 nodes: %d)" % (virt, tri, lineSep, multi))
    print("   nested graphs %d: %d failures in %d separations (with nonadjacent pairs %d, two planes glued along such a pair %d)" % (ngraph, nb, nt, nv, npl))
    print("   two successive full copies of f13 as one instance, |M| = %d: %d failures in %d sampled separations" % (len(big.M0), bb, bt))
    print("   control, triangles as planes: ring instance %d failures of %d (correct rule: %d), %d of 40 nested graphs fail" % (r2[0], r2[1], r1[0], nfail))

def claim5():
    """one full copy of f over any D exists: it is the instance with two transversals sharing D"""
    ok = True; cnt = shannon = 0; rnd = random.Random(3); random.seed(4)
    flats = [""] + list(N13) + LINES13 + [x + y for x, y in itertools.combinations(N13, 2) if not any(x in l and y in l for l in LINES13)] + [N13]
    for D in flats:
        A = [(x, 0) for x in N13]; B = [(x, 0 if x in D else 1) for x in N13]
        I = Instance(N13, LINES13, [A, B]); cnt += 1
        for _ in range(500):       # sampled elemental Shannon inequalities, small sets preferred since the rank is at most 6
            S = rnd.sample(I.M0, rnd.randint(2, min(9, len(I.M0)))); i, j, K = S[0], S[1], S[2:]
            ok &= I.rank(K + [i]) + I.rank(K + [j]) >= I.rank(K + [i, j]) + I.rank(K) and I.rank(K + [i]) >= I.rank(K); shannon += 2
        b, t = I.markov_failures(100, rnd); ok &= b == 0
        ok &= I.restricts() and I.rank(I.M0) == 6 - f13(D) and I.rank([(x, 0) for x in D]) == f13(D)
    neg = value(f13) < 0
    report(5, ok and neg and results.get(2) and results.get(4), "f has a full copy over each of its %d flats, so one copy step cannot prove the inequality, two steps do (Theorem 2, here sampled: %d Shannon inequalities, 300 restriction values per transversal)" % (cnt, shannon))

if __name__ == "__main__":
    claim1(); claim2(); claim3(); claim4(); claim5()
    sys.exit(0 if len(results) == 5 and all(results.values()) else 1)
