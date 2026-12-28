#!/usr/bin/env python3
"""Exact check of the certificate for  inf eta_g = (3+sqrt5)/8  over quadruples of qutrit POVMs.

Run inside this folder:  python3 -I verify.py      (numpy is the only package used)

A "graph" is a directed multigraph on the nodes 0,1,2,3,4 without loops.  For unit vectors v_1..v_4 in C^3 an
edge (i,j) with i,j>=1 stands for the number <v_i|v_j>, an edge (0,j) for the column |v_j>, an edge (i,0) for the
row <v_i|.  Loops (i,i), i>=1, are 1 and are dropped.  A loop at 0 is the identity matrix and is dropped too.  In the
graphs of the parent every node has as many incoming as outgoing edges (node 0 at most one), so the 3x3 matrix
valued function depends only on the projectors Q_i=|v_i><v_i|.
Three rules are used (proved in proof.md, Section 3).
  POVM rule   : a node y>=1 with exactly one incoming edge (u,y) and one outgoing edge (y,w) may be replaced by the
                edge (u,w) with factor 1/3.  The difference has zero sum over any rank-one POVM in position y.
  DET rule    : sum over sigma in S_4 of sign(sigma) prod_t (b_t, k_sigma(t)) times any rest is zero (dimension 3).
  AVERAGE rule: symmetrised functions do not change when nodes are permuted or all edges are reversed (adjoint).
Numbers of the field Q(sqrt5) are pairs (p,q) meaning p+q*sqrt5.
"""
import json, math, sys, time, itertools, functools
from fractions import Fraction as Fr
from operator import itemgetter
import numpy as np
if hasattr(sys, 'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
T0 = time.time()
FAILED = []
def report(n, ok, text):
    print('CLAIM %d: %s  %s  [%.0fs]' % (n, 'PASS' if ok else 'FAIL', text, time.time() - T0), flush=True)
    if not ok: FAILED.append(n)
def info(text): print('   ' + text, flush=True)

# ------------------------------------------------------------------ graphs
PAIRS = [(i, j) for i in range(5) for j in range(5) if i != j]
POS = {p: t for t, p in enumerate(PAIRS)}
def graph(edges):
    """tuple of 20 multiplicities from a list of edges, loops dropped"""
    g = [0] * 20
    for i, j in edges:
        if i != j: g[POS[i, j]] += 1
    return tuple(g)
def edge_list(g): return [PAIRS[t] for t in range(20) for _ in range(g[t])]
OUT = [[POS[y, j] for j in range(5) if j != y] for y in range(5)]
INN = [[POS[i, y] for i in range(5) if i != y] for y in range(5)]
def degree(g, y):
    o = sum(g[t] for t in OUT[y]); i = sum(g[t] for t in INN[y])
    if o != i: raise ValueError('unbalanced graph')
    return o
def relabel_getter(s, rev):
    """getter for the graph with node i renamed s[i] (s[0]=0), edges reversed if rev"""
    inv = [s.index(i) for i in range(5)]
    return itemgetter(*[POS[(inv[j], inv[i]) if rev else (inv[i], inv[j])] for i, j in PAIRS])
S4 = [(0,) + p for p in itertools.permutations((1, 2, 3, 4))]
S3 = [s for s in S4 if s[1] == 1]
GET4 = [relabel_getter(s, r) for s in S4 for r in (0, 1)]
GET3 = [relabel_getter(s, r) for s in S3 for r in (0, 1)]
TO_ONE = [relabel_getter(s, 0) for s in [(0, 1, 2, 3, 4), (0, 2, 1, 3, 4), (0, 2, 3, 1, 4), (0, 2, 3, 4, 1)]]  # site z -> 1
def reduce_graph(g, first):
    """POVM rule at the nodes first..4 as long as possible.  returns (number of factors 1/3, graph)"""
    k = 0; again = True
    while again:
        again = False
        for y in range(first, 5):
            if degree(g, y) == 1:
                u = [PAIRS[t][0] for t in INN[y] if g[t]][0]; w = [PAIRS[t][1] for t in OUT[y] if g[t]][0]
                e = [p for p in edge_list(g) if y not in p] + [(u, w)]
                g = graph(e); k += 1; again = True
    return k, g
@functools.lru_cache(None)
def normal3(g):
    k, h = reduce_graph(g, 2); return k, min(f(h) for f in GET3)
@functools.lru_cache(None)
def normal4(g):
    k, h = reduce_graph(g, 1); return k, min(f(h) for f in GET4)

# ------------------------------------------------------------------ DET rule: elimination in the span of normal forms
def sign(p): return -1 if sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p))) % 2 else 1
PERM3 = [(p, sign(p)) for p in itertools.permutations(range(3))]
PERM4 = [(p, sign(p)) for p in itertools.permutations(range(4))]
def det_relations(maxdeg=3):
    """all DET relations  (bras, kets, rest)  whose graphs have degree <= maxdeg at nodes 1..4 and one line through 0"""
    rel = []
    for br in itertools.combinations(range(5), 4):
        for kt in itertools.combinations(range(5), 4):
            out0 = [int(i in br) for i in range(5)]; in0 = [int(i in kt) for i in range(5)]
            # node 0 has exactly one outgoing and one incoming edge (or the identity = loop at 0)
            starts = [None] if 0 in br else [0, 1, 2, 3, 4]        # target of the edge leaving 0 in the rest, 0 = loop
            ends = [None] if 0 in kt else [0, 1, 2, 3, 4]
            for a in starts:
                for b in ends:
                    if (a == 0) != (b == 0): continue
                    rest = []; o = out0[:]; n = in0[:]
                    if a: rest.append((0, a)); n[a] += 1
                    if b: rest.append((b, 0)); o[b] += 1
                    room = [2 * maxdeg - o[i] - n[i] for i in range(5)]
                    if min(room[1:]) < 0: continue
                    inner = [(i, j) for i in range(1, 5) for j in range(1, 5) if i != j]
                    def rec(t, o, n, room, e):
                        if t == 12:
                            if o[1:] == n[1:]: rel.append((br, kt, tuple(rest + e)))
                            return
                        i, j = inner[t]
                        for m in range(min(room[i], room[j]) + 1):
                            o2 = o[:]; n2 = n[:]; r2 = room[:]
                            o2[i] += m; n2[j] += m; r2[i] -= m; r2[j] -= m
                            rec(t + 1, o2, n2, r2, e + [(i, j)] * m)
                    rec(0, o, n, room, [])
    return rel
def expand_relation(r):
    br, kt, rest = r; d = {}
    for p, s in PERM4:
        g = graph(list(rest) + [(br[t], kt[p[t]]) for t in range(4)]); d[g] = d.get(g, 0) + s
    return {g: c for g, c in d.items() if c}
def eliminate(relations, normal):
    """Gaussian elimination over Q.  returns a dict: graph -> {free graph: coefficient}, valid modulo the rules"""
    rows = set()
    for d in relations:
        v = {}
        for g, c in d.items():
            k, h = normal(g); v[h] = v.get(h, 0) + c * 3 ** (12 - k)
        v = {h: c for h, c in v.items() if c}
        if v:
            m = math.gcd(*v.values()); it = sorted(v.items()); m = m if it[0][1] > 0 else -m
            rows.add(tuple((h, c // m) for h, c in it))
    act = [dict((h, Fr(c)) for h, c in r) for r in sorted(rows, key=lambda r: (len(r), r))]
    col = {}
    for i, r in enumerate(act):
        for h in r: col.setdefault(h, set()).add(i)
    alive = set(range(len(act))); piv = {}
    while alive:
        i = min(alive, key=lambda i: (len(act[i]), i)); r = act[i]; alive.discard(i)
        if not r: continue
        h = min(r, key=lambda h: (len(col[h]), -sum(h), h)); pv = r[h]; r = {k: c / pv for k, c in r.items()}; piv[h] = r
        for k in r: col[k].discard(i)
        for k in list(col[h]):
            a = act[k]; f = a[h]
            for m, c in r.items():
                x = a.get(m, 0) - f * c
                if x: a[m] = x; col[m].add(k)
                else: a.pop(m, None); col[m].discard(k)
    L = {}
    def get(h):
        if h not in L:
            if h not in piv: L[h] = {h: Fr(1)}
            else:
                v = {}
                for k, c in piv[h].items():
                    if k != h:
                        for f, x in get(k).items(): v[f] = v.get(f, 0) - c * x
                L[h] = {f: x for f, x in v.items() if x}
        return L[h]
    sys.setrecursionlimit(20000)
    for h in list(piv): get(h)
    return get, len(piv)

# ------------------------------------------------------------------ amplitudes and their products
def amplitude(gen):
    """list of (sign, slots of epsilon or None, target of row index, target of mu, edges)"""
    out = []
    for t in gen:
        e = [(i, j) for i, j, m in t['edges'] for _ in range(m)]
        assert t['sign'] in (1, -1) and all(i in (1, 2, 3, 4) and j in (1, 2, 3, 4) for i, j in e)
        assert t['ket'] in (1, 2, 3, 4) if isinstance(t['ket'], int) else all(x in (0, 1, 2, 3, 4) for x in t['ket'][:2]) and all(x in (1, 2, 3, 4) for x in t['ket'][2])
        if isinstance(t['ket'], int): out.append((t['sign'], None, t['ket'], None, e))
        else:
            a, b, br = t['ket']                               # a: ket carrying the row index or 0, b: ket carrying mu or 0
            slots = ([] if a else ['r']) + ([] if b else ['m']) + list(br)
            assert len(slots) == 3
            out.append((t['sign'], slots, a, b, e))
    return out
def product(g, h):
    """A_g A_h^dagger summed over mu, as a dict graph -> integer.  Each pair (bra side, ket side) is one contraction."""
    s1, X, a, b, e = g; s2, Y, a2, b2, f = h
    base = e + [(j, i) for i, j in f]; res = {}
    if X is None:
        G = graph(base + [(0, a), (a2, 0)]); return {G: s1 * s2}
    for p, s in PERM3:
        pr = [(X[t], Y[p[t]]) for t in range(3)]              # epsilon epsilon-bar = det of contractions
        if a: pr.append(('r', a))
        if a2: pr.append((a2, 'r'))
        if b: pr.append(('m', b))
        if b2: pr.append((b2, 'm'))
        c = s
        if ('m', 'm') in pr: pr.remove(('m', 'm')); c *= 3
        else:
            u = [q for q in pr if q[1] == 'm']; w = [q for q in pr if q[0] == 'm']
            assert len(u) == 1 and len(w) == 1
            pr = [q for q in pr if 'm' not in q] + [(u[0][0], w[0][1])]
        G = graph(base + [(0 if x == 'r' else x, 0 if y == 'r' else y) for x, y in pr]); res[G] = res.get(G, 0) + c
    return {G: c * s1 * s2 for G, c in res.items() if c}

# ------------------------------------------------------------------ certificate
class Block: pass
def load(path='certificate.json'):
    J = json.load(open(path)); R = J['scale']; PD = int(J['pivot_denominator']); blocks = []
    LG = math.lcm(*[int(p[4]) for b in J['blocks'] for p in b['pivots']]); DY = R * PD * LG
    for b in J['blocks']:
        B = Block(); B.name = b['name']; B.role = b['role']; B.type = b['type']; k = b['size']; B.k = k
        B.gen = [amplitude(g) for g in b['generators']]; n = len(B.gen); B.n = n
        nz = [(r, c, Fr(p), Fr(q)) for r, c, p, q in b['N']]; B.dN = math.lcm(*[x.denominator for z in nz for x in z[2:]])
        B.N = (np.zeros((n, k), object), np.zeros((n, k), object))
        for r, c, p, q in nz: B.N[0][r, c] = int(p * B.dN); B.N[1][r, c] = int(q * B.dN)
        P = np.zeros((k, k), object); Q = np.zeros((k, k), object)
        for r in range(k):
            for c in range(r + 1): P[r, c] = P[c, r] = b['Y'][r][c] * PD * LG
        for r, c, x, y, g in b['pivots']:
            assert P[r, c] == 0
            f = LG // int(g); P[r, c] = P[c, r] = int(x) * f; Q[r, c] = Q[c, r] = int(y) * f
        B.Y = (P, Q); blocks.append(B)
    return blocks, DY
def mul(A, B): return (A[0].dot(B[0]) + 5 * A[1].dot(B[1]), A[0].dot(B[1]) + A[1].dot(B[0]))
def gram(B):
    """Phi = N Y N^T with entries scaled by dN^2 * DY"""
    return mul(mul(B.N, B.Y), (B.N[0].T, B.N[1].T))

# ------------------------------------------------------------------ positivity
SQ_BITS = 9000
SQRT5 = math.isqrt(5 << (2 * SQ_BITS))                        # SQRT5 <= sqrt5 * 2^SQ_BITS < SQRT5+1
def positive_definite(Y, DY, bits=220):
    """rigorous: encloses the entries, scales by powers of two, compares with G G^T + mu exactly in integers"""
    P, Q = Y; k = len(P); M = np.zeros((k, k), object); den = DY << SQ_BITS
    for r in range(k):
        for c in range(r + 1):
            p, q = int(P[r, c]), int(Q[r, c]); lo = (p << SQ_BITS) + q * (SQRT5 if q >= 0 else SQRT5 + 1)
            hi = (p << SQ_BITS) + q * (SQRT5 + 1 if q >= 0 else SQRT5)
            l = (lo << bits) // den; h = -((-hi << bits) // den)
            if h - l > 2: return False, 0
            M[r, c] = M[c, r] = l                             # true entry in [l, l+2] / 2^bits
    if any(M[r, r] <= 0 for r in range(k)): return False, 0
    e = [(bits - int(M[r, r]).bit_length()) // 2 for r in range(k)]      # diagonal scaling 2^e
    if min(e) < 0: s0 = -min(e)
    else: s0 = 0
    e = [x + s0 for x in e]; me = max(e)
    W = np.array([[int(M[r, c]) << (e[r] + e[c]) for c in range(k)] for r in range(k)], object)
    unit = bits + 2 * s0                                      # W / 2^unit is the scaled matrix, entry error <= 2^(1+2me-unit)
    F = np.array([[float(Fr(int(x), 1 << unit)) for x in r] for r in W])
    lam = np.linalg.eigvalsh(F)[0]
    if lam <= 0: return False, lam
    try: G = np.linalg.cholesky(F - lam / 2 * np.eye(k))
    except np.linalg.LinAlgError: return False, lam
    gb = 90; GI = np.array([[int(round(Fr(float(x)) * (1 << gb))) for x in r] for r in G], object); GG = GI.dot(GI.T)
    mu = int(Fr(float(lam / 2)) * (1 << unit)); worst = 0
    for r in range(k):
        s = 0
        for c in range(k):
            d = int(W[r, c]) - (int(GG[r, c]) << (unit - 2 * gb)) - (mu if r == c else 0); s += abs(d) + (1 << (1 + 2 * me))
        worst = max(worst, s)
    return worst < mu, lam                                    # then matrix = G G^T + mu + E with |E| < mu

# ------------------------------------------------------------------ the two identities
def collect(blocks, DY):
    """coefficient vectors (dicts normal form -> (p,q)) of the two identities, common scale returned"""
    LN = math.lcm(*[B.dN ** 2 for B in blocks]); K = 12; scale = DY * LN * 4 * 3 ** K
    V3, V4 = {}, {}
    def add(V, h, p, q):
        x = V.get(h)
        if x is None: V[h] = [p, q]
        else: x[0] += p; x[1] += q
    for B in blocks:
        P, Q = gram(B); f = LN // B.dN ** 2
        for r in range(B.n):
            for c in range(r + 1):
                p, q = int(P[r, c]) * f * (1 if r == c else 2), int(Q[r, c]) * f * (1 if r == c else 2)
                if not p and not q: continue
                tot = {}
                for g in B.gen[r]:
                    for h in B.gen[c]:
                        for G, m in product(g, h).items(): tot[G] = tot.get(G, 0) + m
                for G, m in tot.items():
                    if not m: continue
                    if B.role == 'parent':
                        for z in range(4):
                            k, h = normal3(TO_ONE[z](G)); w = m * 3 ** (K - k); add(V3, h, p * w, q * w)
                        k, h = normal4(G); w = 4 * m * 3 ** (K - k); add(V4, h, p * w, q * w)
                    else:
                        k, h = normal3(G); w = -4 * m * 3 ** (K - k); add(V3, h, p * w, q * w)
    return V3, V4, scale
def is_zero(V, get):
    """V modulo the rules.  denominators are cleared"""
    D = 1; use = {}
    for h in V:
        use[h] = get(h)
        for x in use[h].values(): D = math.lcm(D, x.denominator)
    R = {}
    for h, (p, q) in V.items():
        for f, x in use[h].items():
            n = x.numerator * (D // x.denominator); y = R.setdefault(f, [0, 0]); y[0] += p * n; y[1] += q * n
    return all(y == [0, 0] for y in R.values()), len(R)
ID = graph([]); Q1 = graph([(0, 1), (1, 0)])
def with_target(V, h, p, q, scale):
    """subtract (p+q sqrt5) * graph h, p and q fractions"""
    W = {k: list(v) for k, v in V.items()}; x = W.setdefault(h, [0, 0]); p, q = p * scale, q * scale
    assert p.denominator == 1 and q.denominator == 1
    x[0] -= int(p); x[1] -= int(q); return W

# ------------------------------------------------------------------ direct numerical evaluation (floats), shares no graph algebra
S5 = 5 ** .5; CC = (3 + S5) / 8
EPS = np.zeros((3, 3, 3))
for _p, _s in PERM3: EPS[_p] = _s
def fmat(A, D): return np.array([[float(Fr(int(p), D)) + S5 * float(Fr(int(q), D)) for p, q in zip(a, b)] for a, b in zip(*A)])
def direct_blocks(blocks, DY):
    out = []
    for B in blocks:
        # Phi = Z Z^T with Z = N G,  Y = G G^T
        Y = fmat(B.Y, DY); N = fmat(B.N, B.dN); out.append((B.role, B.gen, N @ np.linalg.cholesky(Y)))
    return out
def sos_value(gen, Z, V):
    """sum of A A^dagger at unit vectors V[:, :, 0..3], from the definition of the amplitudes"""
    S = len(V); G = np.einsum('sai,saj->sij', V.conj(), V); X = []
    for co in gen:
        t = 0
        for sg, slots, a, b, e in co:
            c = np.full(S, sg, complex)
            for i, j in e: c = c * G[:, i - 1, j - 1]
            if slots is None: M = V[:, :, a - 1][:, :, None]
            else:
                ops = [EPS]; idx = 'xyz'; sub = ['xyz']; o = {}
                for l, x in zip(idx, slots):
                    if x == 'r': o['r'] = l
                    elif x == 'm': o['m'] = l
                    else: sub.append('s' + l); ops.append(V[:, :, x - 1].conj())
                if a: sub.append('sr'); ops.append(V[:, :, a - 1])
                if b: sub.append('sm'); ops.append(V[:, :, b - 1])
                if len(slots) == 3 and slots[:2] == ['r', 'm']: pass
                M = np.einsum(','.join(sub) + '->s' + o.get('r', 'r') + o.get('m', 'm'), *ops)
            t = t + c[:, None, None] * M
        X.append(t)
    X = np.array(X); A = np.einsum('gk,gsam->ksam', Z, X); return np.einsum('ksam,ksbm->sab', A, A.conj())
def parent_value(db, V):
    F = 0
    for s in itertools.permutations(range(4)):
        for role, gen, Z in db:
            if role == 'parent': F = F + sos_value(gen, Z, V[:, :, list(s)])
    return F / 24
def random_povm(n, rng, base=None, eps=0.):
    v = rng.normal(size=(n, 3)) + 1j * rng.normal(size=(n, 3))
    if base is not None: v = base + eps * v
    S = v.T @ v.conj(); w, U = np.linalg.eigh(S); return v @ (U @ np.diag(w ** -.5) @ U.conj().T).T   # rows a: E_a=|v_a><v_a|
def marginal_test(db, povms):
    """returns (normalisation error, min over all marginals of the smallest eigenvalue of (marginal - c E)/tr E)"""
    ns = [len(p) for p in povms]; J = np.array(list(itertools.product(*[range(n) for n in ns])))
    wt = [np.sum(abs(p) ** 2, axis=1) for p in povms]; un = [p / np.sqrt(w)[:, None] for p, w in zip(povms, wt)]
    V = np.stack([un[x][J[:, x]] for x in range(4)], 2); w = np.prod([wt[x][J[:, x]] for x in range(4)], axis=0)
    F = parent_value(db, V) * w[:, None, None]; err = abs(F.sum(0) - np.eye(3)).max(); low = 9.
    for x in range(4):
        for a in range(ns[x]):
            E = np.outer(povms[x][a], povms[x][a].conj()); low = min(low, np.linalg.eigvalsh(F[J[:, x] == a].sum(0) - CC * E)[0] / wt[x][a])
    return err, low, np.linalg.eigvalsh(F)[:, 0].min()
def mub_vectors():
    w = np.exp(2j * np.pi / 3)
    return [np.eye(3, dtype=complex)] + [np.array([[w ** (b * r * r + a * r) for r in range(3)] for a in range(3)]) / 3 ** .5 for b in range(3)]

# ------------------------------------------------------------------ upper bound, exact in Q(omega)
def om(x, y): return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])      # (a+b w)(c+d w), w^2=-1-w
def oadd(x, y): return (x[0] + y[0], x[1] + y[1])
def mub_strings():
    """characteristic polynomials of S_j for the 81 strings, as tuples of coefficients"""
    pw = [(1, 0), (0, 1), (-1, -1)]; bas = [[[(int(i == j), 0) for i in range(3)] for j in range(3)]]
    for b in range(3): bas.append([[pw[(b * r * r + a * r) % 3] for r in range(3)] for a in range(3)])
    conj = lambda x: (x[0] - x[1], -x[1]); pro = []
    for x in range(4):
        d = Fr(1) if x == 0 else Fr(1, 3); pro.append([[[tuple(d * t for t in om(v[r], conj(v[c]))) for c in range(3)] for r in range(3)] for v in bas[x]])
    # each setting is a resolution of the identity into projectors
    for x in range(4):
        for r in range(3):
            for c in range(3): assert tuple(sum(p[r][c][t] for p in pro[x]) for t in (0, 1)) == (int(r == c), 0)
        for p in pro[x]:
            for r in range(3):
                for c in range(3):
                    s = (0, 0)
                    for k in range(3): s = oadd(s, om(p[r][k], p[k][c]))
                    assert s == p[r][c]
    cnt = {}
    for j in itertools.product(range(3), repeat=4):
        S = [[tuple(sum(pro[x][j[x]][r][c][t] for x in range(4)) for t in (0, 1)) for c in range(3)] for r in range(3)]
        tr = oadd(oadd(S[0][0], S[1][1]), S[2][2]); e2 = (0, 0)
        for a, b in ((0, 1), (0, 2), (1, 2)): m = om(S[a][b], S[b][a]); e2 = oadd(e2, oadd(om(S[a][a], S[b][b]), (-m[0], -m[1])))
        det = (0, 0)
        for p, s in PERM3: m = om(om(S[0][p[0]], S[1][p[1]]), S[2][p[2]]); det = oadd(det, (s * m[0], s * m[1]))
        assert tr[1] == e2[1] == det[1] == 0
        key = (1, -tr[0], e2[0], -det[0]); cnt[key] = cnt.get(key, 0) + 1
    return cnt

def main():
    print('Certificate check for: inf over qutrit POVM quadruples of eta_g = c = (3+sqrt5)/8 = 0.65450849...')
    blocks, DY = load()
    for B in blocks: info('block %s: role %s, amplitude type %d, %d generators, Gram matrix of size %d' % (B.name, B.role, B.type, B.n, B.k))
    # claim 1
    res = [positive_definite(B.Y, DY) for B in blocks]
    for B, (ok, lam) in zip(blocks, res): info('block %s: positive definite %s, smallest eigenvalue after diagonal scaling about %.1e' % (B.name, ok, lam))
    report(1, all(r[0] for r in res), 'the five Gram matrices over Q(sqrt5) are positive definite (integer arithmetic with outward rounding)')
    # rules
    rel = [expand_relation(r) for r in det_relations()]; info('%d determinant relations generated [%.0fs]' % (len(rel), time.time() - T0))
    get3, r3 = eliminate(rel, normal3); info('elimination for identity M: %d pivots [%.0fs]' % (r3, time.time() - T0))
    get4, r4 = eliminate(rel, normal4); info('elimination for identity N: %d pivots [%.0fs]' % (r4, time.time() - T0))
    V3, V4, sc = collect(blocks, DY); info('products collected: %d and %d normal forms [%.0fs]' % (len(V3), len(V4), time.time() - T0))
    W4 = with_target(V4, ID, Fr(1, 81), Fr(0), sc); okN, m4 = is_zero(W4, get4)
    report(2, okN, 'identity N: parent average - I/81 = 0 modulo the rules, exactly in Q(sqrt5), %d coordinates' % m4)
    W3 = with_target(V3, Q1, Fr(3, 8 * 27), Fr(1, 8 * 27), sc); okM, m3 = is_zero(W3, get3)
    report(3, okM, 'identity M: parent average - c Q_1/27 - sum of squares = 0 modulo the rules, exactly in Q(sqrt5), %d coordinates' % m3)
    # upper bound
    cnt = mub_strings(); info('characteristic polynomials of the 81 selected sums (coefficients: count): ' + ', '.join('%s: %d' % (tuple(int(t) for t in k), v) for k, v in cnt.items()))
    # x^3-4x^2+4x-1=(x-1)(x^2-3x+1), x^3-4x^2+4x=x(x-2)^2, and L=(3+sqrt5)/2 is the larger root of x^2-3x+1
    report(4, cnt == {(1, -4, 4, -1): 72, (1, -4, 4, 0): 9}, 'for the four bases 72 selected sums have polynomial (x-1)(x^2-3x+1) and 9 have x(x-2)^2, exactly (largest root L=(3+sqrt5)/2)')
    # direct evaluation
    db = direct_blocks(blocks, DY); rng = np.random.default_rng(20261228); M = mub_vectors(); worst = 9.; werr = 0.; wpos = 9.; tests = 0
    cases = [M, [m.conj() for m in M]] + [[random_povm(n, rng) for n in ns] for ns in [(3, 3, 3, 3)] * 12 + [(4, 3, 3, 3)] * 4 + [(4, 4, 4, 3), (5, 4, 3, 3), (6, 3, 3, 3), (5, 5, 3, 3), (9, 3, 3, 3)]]
    cases += [[random_povm(3, rng, M[x], e) for x in range(4)] for e in (.01, .05, .1, .2, .3)]
    for e in (0., .02, .1): a = random_povm(3, rng); b = random_povm(3, rng); cases += [[a, random_povm(3, rng, a, e), b, random_povm(3, rng, b, e)], [a, random_povm(3, rng, a, e), random_povm(3, rng, a, e), b], [M[0], random_povm(3, rng, M[0], e), M[1], M[2]]]
    vals = []
    for P in cases: err, low, pos = marginal_test(db, P); werr = max(werr, err); worst = min(worst, low); wpos = min(wpos, pos); tests += 1; vals.append(low)
    info('%d quadruples, among them the two orientations of the four bases.  Raw values: error of sum G %.1e, smallest marginal residual %.1e, smallest eigenvalue of a G_j/weight %.1e' % (tests, werr, worst, wpos))
    report(5, werr < 1e-9 and worst > -1e-9 and wpos > -1e-9 and abs(vals[0]) < 1e-9, 'floating-point test (not a proof) of the parent on %d quadruples: |sum G - I| < 1e-9, min eig(marginal - cE)/tr E > -1e-9, G_j > -1e-9' % tests)
    # negative controls
    n1 = is_zero(with_target(V3, Q1, Fr(3, 8 * 27) + Fr(1, 27 * 10 ** 6), Fr(1, 8 * 27), sc), get3)[0]
    h = next(iter(V3)); T = {k: list(v) for k, v in W3.items()}; T[max(T, key=sum)][0] += 1; n2 = is_zero(T, get3)[0]
    triv = lambda h: {h: Fr(1)}; n3 = is_zero(W3, triv)[0] or is_zero(W4, triv)[0]
    B = blocks[2]; Yb = (B.Y[0].copy(), B.Y[1].copy()); r = int(np.argmin([float(Fr(int(B.Y[0][i, i]), DY)) + S5 * float(Fr(int(B.Y[1][i, i]), DY)) for i in range(B.k)])); Yb[0][r, r] = 0; Yb[1][r, r] = 0; n4 = positive_definite(Yb, DY)[0]
    P = [random_povm(3, rng) for _ in range(4)]; bad = [(ro, g, Z * (1.001 if i == 0 else 1)) for i, (ro, g, Z) in enumerate(db)]; n5 = marginal_test(bad, P)[0] < 1e-9
    info('negative controls, each must be rejected: c+1e-6 %s, one coefficient changed %s, no determinant relations %s, damaged Gram matrix %s, rescaled block %s' % tuple('accepted' if x else 'rejected' for x in (n1, n2, n3, n4, n5)))
    report(6, not (n1 or n2 or n3 or n4 or n5), 'all negative controls are rejected')
    print('Claims 1 to 4 are the exact inputs of the written proof (proof.md).  Claims 5 and 6 are tests.')
    print('RESULT: %s' % ('ALL CLAIMS PASS' if not FAILED else 'FAILED CLAIMS %s' % FAILED)); return 1 if FAILED else 0
if __name__ == '__main__': sys.exit(main())
