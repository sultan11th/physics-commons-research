#!/usr/bin/env python3
"""Checks for: a degenerate ground level and first excited level of six spinless fermions
that no one-body potential splits at first order.   Run: python3 -I verify.py  (needs numpy)
Exact integer arithmetic everywhere except CLAIM 6, which is an independent floating-point test."""
import itertools, json, os, sys, time
from collections import Counter
from fractions import Fraction as Fr
from functools import lru_cache
from math import factorial
import numpy as np

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
ALL = {}
def claim(n, ok, text):
    ALL[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}  [{time.time()-T0:.0f} s]", flush=True)
def info(*a): print("   ", *a, flush=True)

# ---------------------------------------------------------------- permutations and characters
N = 6
PERMS = list(itertools.permutations(range(N)))
def mul(a, b): return tuple(a[b[i]] for i in range(N))
def inverse(a):
    r = [0]*N
    for i, x in enumerate(a): r[x] = i
    return tuple(r)
def ctype(p):
    seen, out = set(), []
    for i in range(len(p)):
        n = 0
        while i not in seen: seen.add(i); i = p[i]; n += 1
        if n: out.append(n)
    return tuple(sorted(out, reverse=True))
def sign(p): return (-1)**sum(c-1 for c in ctype(p))
def generated(gens):
    e = tuple(range(N)); G = {e}; st = [e]
    while st:
        x = st.pop()
        for g in gens:
            y = mul(g, x)
            if y not in G: G.add(y); st.append(y)
    return G
@lru_cache(None)
def chi(lam, mu):                       # Murnaghan-Nakayama rule on beta numbers
    if not mu: return int(sum(lam) == 0)
    k, L = mu[0], len(lam)
    beta = [lam[i]+L-1-i for i in range(L)]; t = 0
    for i, b in enumerate(beta):
        c = b-k
        if c >= 0 and c not in beta:
            nb = sorted(beta[:i]+[c]+beta[i+1:], reverse=True)
            t += (-1)**sum(c < x < b for x in beta)*chi(tuple(nb[j]-(L-1-j) for j in range(L)), mu[1:])
    return t
def partitions(n, m=None):
    m = m or n
    if n == 0: yield (); return
    for a in range(min(n, m), 0, -1):
        for r in partitions(n-a, a): yield (a,)+r
IRREPS = list(partitions(N))
CLASSES = Counter(ctype(p) for p in PERMS)
def fixed_dim(K, lam):                  # multiplicity of lam in Ind_K 1
    q = Fr(sum(chi(lam, ctype(k)) for k in K), len(K)); assert q.denominator == 1
    return int(q)
def sgn_mult(lams):                     # multiplicity of sgn in the tensor product
    t = 0
    for c, n in CLASSES.items():
        p = n*(-1)**sum(x-1 for x in c)
        for l in lams: p *= chi(l, c)
        t += p
    assert t % 720 == 0
    return t//720
TRIV, R, M, Q5 = (6,), (2, 2, 2), (4, 2), (5, 1)

s, t = (5, 0, 4, 2, 1, 3), (2, 0, 4, 5, 3, 1)
K1 = generated([s, t])
K2 = {p for p in PERMS if {p[0], p[1], p[2]} in ({0, 1, 2}, {3, 4, 5})}
ind1 = {l: fixed_dim(K1, l) for l in IRREPS if fixed_dim(K1, l)}
ind2 = {l: fixed_dim(K2, l) for l in IRREPS if fixed_dim(K2, l)}
info("orders", len(K1), len(K2), " Ind_K1 1 =", ind1, " Ind_K2 1 =", ind2)
info("class counts K1", dict(sorted(Counter(map(ctype, K1)).items())))
info("class counts K2", dict(sorted(Counter(map(ctype, K2)).items())))
tab_triv = [sgn_mult([R]*k) for k in range(5)]
tab_M = [sgn_mult([R]*k+[M]) for k in range(5)]
info("sgn in [222]^k, k=0..4:", tab_triv, "   sgn in [222]^k x [42], k=0..4:", tab_M)
ok = (len(K1) == 120 and len(K2) == 72 and ctype(s) == ctype(t) == (6,)
      and ind1 == {TRIV: 1, R: 1} and ind2 == {TRIV: 1, M: 1}
      and tab_triv == [0]*5 and tab_M == [0, 0, 0, 0, 3])
info("negative control, five [222] factors and no [42]: multiplicity", sgn_mult([R]*5), "(simple level, not degenerate)")
ok &= sgn_mult([R]*5) == 1
claim(1, ok, "low clusters are [6]+[222] and [6]+[42], and sgn occurs only when all five factors are excited, 3 times")

# ---------------------------------------------------------------- CLAIM 2: scalar action, exact over the integers
def specht(lam):
    """Integer matrices of S_6 on the Specht module, computed from polytabloids in the span of tabloids."""
    def rows(tab): return tuple(frozenset(r) for r in tab)
    def standard():
        out = []
        def rec(tab, k):
            if k == N: out.append([list(r) for r in tab]); return
            for i in range(len(lam)):
                if len(tab[i]) < lam[i] and (i == 0 or len(tab[i-1]) > len(tab[i])):
                    tab[i].append(k); rec(tab, k+1); tab[i].pop()
        rec([[] for _ in lam], 0)
        return out
    def polytabloid(tab):
        cols = [[tab[i][j] for i in range(len(tab)) if len(tab[i]) > j] for j in range(lam[0])]
        v = Counter()
        for ch in itertools.product(*[list(itertools.permutations(c)) for c in cols]):
            m, sg = {}, 1
            for c, d in zip(cols, ch):
                for a, b in zip(c, d): m[a] = b
            sg = sign(tuple(m[i] for i in range(N)))
            v[rows([[m[x] for x in r] for r in tab])] += sg
        return v
    st = standard(); vec = [polytabloid(x) for x in st]
    keys = sorted({k for v in vec for k in v}, key=lambda k: [sorted(r) for r in k]); ix = {k: i for i, k in enumerate(keys)}
    B = np.zeros((len(keys), len(st)), dtype=np.int64)
    for j, v in enumerate(vec):
        for k, c in v.items(): B[ix[k], j] = c
    Bf = np.linalg.pinv(B.astype(float))
    reps = {}
    for p in PERMS:
        PB = np.zeros_like(B)
        for k in keys: PB[ix[tuple(frozenset(p[x] for x in r) for r in k)]] = B[ix[k]]
        X = np.rint(Bf @ PB).astype(np.int64)
        assert (B @ X == PB).all()      # exact: X is the matrix of p
        reps[p] = X
    return reps
REP = {l: specht(l) for l in (R, M, Q5)}
S5 = [p for p in PERMS if p[5] == 5]
rng = np.random.default_rng(7)
def commuting(lam):                     # random integer operator commuting with S_5
    d = REP[lam][PERMS[0]].shape[0]; X = rng.integers(-3, 4, (d, d))
    return sum(REP[lam][p] @ X @ REP[lam][inverse(p)] for p in S5)
def is_scalar(X): return (X == X[0, 0]*np.eye(len(X), dtype=X.dtype)).all()
PR = 536870909                          # prime below 2^29
def apply(mats, v):                     # tensor product of matrices applied to a tensor, mod PR
    for j, A in enumerate(mats):
        v = np.moveaxis(np.tensordot(A % PR, v, axes=(1, j)) % PR, 0, j)
    return v
def rank_mod(A):
    A = A.copy() % PR; r = 0
    for c in range(A.shape[1]):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        A[[r, r+nz[0]]] = A[[r+nz[0], r]]
        A[r] = A[r]*pow(int(A[r, c]), -1, PR) % PR
        for i in range(len(A)):
            if i != r and A[i, c]: A[i] = (A[i]-A[i, c]*A[r]) % PR
        r += 1
        if r == len(A): break
    return r
def project(lams, v):                   # sum over S_6 of sgn(p) (tensor of rep matrices), mod PR
    out = np.zeros_like(v)
    for p in PERMS: out = (out + sign(p)*apply([REP[l][p] for l in lams], v)) % PR
    return out
def scalar_test(lams, m):
    """sgn space of dimension m, random commuting T_j: (dimension right, compression scalar, scalar = prod tr/dim)"""
    dims = [REP[l][PERMS[0]].shape[0] for l in lams]
    B = []
    while len(B) < m:
        w = project(lams, rng.integers(0, PR, dims))
        if rank_mod(np.array([b.ravel() for b in B]+[w.ravel()])) == len(B)+1: B.append(w)
    extra = project(lams, rng.integers(0, PR, dims))
    dim_ok = rank_mod(np.array([b.ravel() for b in B]+[extra.ravel()])) == m
    Ts = [commuting(l) for l in lams]
    s = 720
    for T, d in zip(Ts, dims): s = s*(int(np.trace(T)) % PR)*pow(d, -1, PR) % PR
    img = [project(lams, apply(Ts, b)) for b in B]
    k = tuple(np.argwhere(B[0])[0]); lam = int(img[0][k])*pow(int(B[0][k]), -1, PR) % PR
    scalar = all((w == lam*b % PR).all() for w, b in zip(img, B))
    return dim_ok, scalar, scalar and lam == s
hom = all((REP[l][mul(p, q)] == REP[l][p] @ REP[l][q]).all() for l in REP for p in (s, t, (1, 0, 2, 3, 4, 5)) for q in PERMS)
char_ok = all(np.trace(REP[l][p]) == chi(l, ctype(p)) for l in REP for p in PERMS)
schur = all(is_scalar(commuting(R)) for _ in range(20))
nonsc = not is_scalar(commuting(M))
irr = Fr(sum(chi(R, ctype(p))**2 for p in S5), 120)
res = [scalar_test([R]*4+[M], 3) for _ in range(2)]
CTRL = [R, R, Q5, M]                    # two factors that are not rectangles
ctrl = scalar_test(CTRL, sgn_mult(CTRL))
info("reps are homomorphisms:", hom, " characters agree:", char_ok, " norm of [222] on S_5:", irr)
info("operators commuting with S_5: scalar on [222]:", schur, "  non-scalar on [42]:", nonsc)
info("sgn space of [222]^4 x [42]: (dimension 3, compression scalar, value = product of tr/dim) =", res)
info("negative control, [222]^2 x [51] x [42], dimension", sgn_mult(CTRL), ": compression scalar =", ctrl[1], "(must be False)")
claim(2, hom and char_ok and irr == 1 and schur and nonsc and all(map(all, res)) and ctrl[0] and not ctrl[1],
      "one-particle operators act as scalars on the 3-dimensional sgn space")

# ---------------------------------------------------------------- CLAIM 3: ring puzzle
A = list(range(6)); ring = [0]*6+[1]*6+[2]*6          # sites 0-5 = A, 6-11 = B^s, 12-17 = B^t
def edges_of(gs): return [(a, 6+6*r+k) for r, g in enumerate(gs) for k in range(6) for a in (k, g[k])]
def compat(a, b): return a != b and not (ring[a] and ring[b] and ring[a] != ring[b])
def puzzle(gs):
    nb = {i: [] for i in range(18)}
    for a, b in edges_of(gs): nb[a].append(b); nb[b].append(a)
    start = tuple(A); seen = {start}; st = [start]
    while st:
        c = st.pop()
        for i in range(6):
            for b in nb[c[i]]:
                if all(j == i or (compat(c[j], b) and compat(c[j], c[i])) for j in range(6)):
                    d = c[:i]+(b,)+c[i+1:]
                    if d not in seen: seen.add(d); st.append(d)
    return seen
E = edges_of([s, t])
comp = puzzle([s, t]); home = {c for c in comp if max(c) < 6}
nsets = sum(all(compat(a, b) for a, b in itertools.combinations(c, 2)) for c in itertools.combinations(range(18), 6))
info("distinct edges", len(set(E)), " labelled component", len(comp), " allowed unlabelled configurations", nsets, " return set", len(home))
c1 = len(set(E)) == 24 and home == K1 and len(comp) == nsets*120
g2 = (1, 2, 3, 4, 5, 0)
ctrl_home = {c for c in puzzle([g2, g2]) if max(c) < 6}
info("negative control, both rings equal: return group order", len(ctrl_home), "(6, not 120)")
claim(3, c1 and len(ctrl_home) == 6, "the ring puzzle returns to the home sites exactly with the group K1 of order 120, 6 components")

# ---------------------------------------------------------------- CLAIM 4: generic embedding in R^3
def pair_allowed(E1, u, E2, w):
    """is (x,y) in P, for x at parameter u on edge E1 and y at parameter w on edge E2"""
    px = (E1[int(u)],) if u in (0, 1) else E1; py = (E2[int(w)],) if w in (0, 1) else E2
    return (len(px) == 1 or len(py) == 1) and all(compat(p, q) for p in px for q in py)
def degenerate_check(E, L):
    """The triples (E1,E2,E3) with a repeated edge, where Cramer's rule does not apply. Exact, with fractions.
    Solve x - y = sg (x' - c) after L, with x = a1+s d1, y = a2+t d2, x' = a3+r d3 and s,t,r in [0,1].
    The solution set is empty, a point or a segment. It lies in P if its midpoint does: at the midpoint one particle
    is on a site, its parameter is affine and extremal there, hence constant, and P contains whole closed edges."""
    P = [tuple(int(z) for z in p) for p in L]
    sub = lambda p, q: tuple(x-y for x, y in zip(p, q))
    cr = lambda p, q: (p[1]*q[2]-p[2]*q[1], p[2]*q[0]-p[0]*q[2], p[0]*q[1]-p[1]*q[0])
    dot = lambda p, q: sum(x*y for x, y in zip(p, q))
    n = sols = outside = triple_equal = 0
    for i, j, k in itertools.product(range(len(E)), repeat=3):
        if i != j and i != k and j != k: continue
        d1, d2, d3 = (sub(P[e[1]], P[e[0]]) for e in (E[i], E[j], E[k]))
        for c in range(18):
            if not (compat(c, E[k][0]) and compat(c, E[k][1])): continue
            for sg in (1, -1):
                n += 1
                base = sub(sub(P[E[i][0]], P[E[j][0]]), tuple(sg*z for z in sub(P[E[k][0]], P[c])))
                rhs = tuple(-z for z in base); col = [d1, tuple(-z for z in d2), tuple(-sg*z for z in d3)]
                if i == j == k:                 # one direction only: solvable only if rhs is parallel to it
                    triple_equal += 1
                    if cr(rhs, d1) == (0, 0, 0): outside += 1      # would need a closer look, does not occur
                    continue
                if i == j: free, bas, ker = 0, (1, 2), (1, 1, 0)
                elif i == k: free, bas, ker = 0, (1, 2), (1, 0, sg)
                else: free, bas, ker = 1, (0, 2), (0, 1, -sg)
                assert all(sum(ker[m]*col[m][z] for m in range(3)) == 0 for z in range(3))
                A1, A2 = col[bas[0]], col[bas[1]]; nrm = cr(A1, A2); den = dot(nrm, nrm); assert den
                if dot(rhs, nrm): continue      # rhs not in the plane of the two directions
                p0 = [Fr(0)]*3; p0[bas[0]] = Fr(dot(cr(rhs, A2), nrm), den); p0[bas[1]] = Fr(dot(cr(A1, rhs), nrm), den)
                lo, hi = Fr(-10**9), Fr(10**9)
                for m in range(3):
                    if ker[m] == 0:
                        if not 0 <= p0[m] <= 1: lo, hi = Fr(1), Fr(0)
                    else:
                        b = sorted((-p0[m]/ker[m], (1-p0[m])/ker[m])); lo = max(lo, b[0]); hi = min(hi, b[1])
                if lo > hi: continue
                mid = [p0[m]+ker[m]*(lo+hi)/2 for m in range(3)]
                assert all(sum(mid[m]*col[m][z] for m in range(3)) == rhs[z] for z in range(3))
                sols += 1; outside += not pair_allowed(E[i], mid[0], E[j], mid[1])
    return dict(deg_systems=n, deg_solutions=sols, deg_outside=outside, deg_equal=triple_equal)
def embed_check(L):
    """L: 18 integer points in R^3. Exact test that the linear map e_a -> L[a] is injective on every span of the proof,
    and exact list of leaks (pairs not allowed upstairs whose difference is an allowed difference)."""
    I = np.eye(18, dtype=np.int64); L = np.array(L, dtype=np.int64)
    Ea = np.array(E); m = len(Ea)
    def injective(V):                   # V: (n,3,18) integer vectors, compare rank upstairs with rank of the image
        W = V @ L
        G = V @ V.transpose(0, 2, 1)
        def det3(X): return (X[:, 0, 0]*(X[:, 1, 1]*X[:, 2, 2]-X[:, 1, 2]*X[:, 2, 1])
                             - X[:, 0, 1]*(X[:, 1, 0]*X[:, 2, 2]-X[:, 1, 2]*X[:, 2, 0])
                             + X[:, 0, 2]*(X[:, 1, 0]*X[:, 2, 1]-X[:, 1, 1]*X[:, 2, 0]))
        def rank(gram, d3):
            two = np.zeros(len(gram), bool)
            for i, j in ((0, 1), (0, 2), (1, 2)): two |= gram[:, i, i]*gram[:, j, j]-gram[:, i, j]**2 != 0
            one = (gram[:, [0, 1, 2], [0, 1, 2]] != 0).any(1)
            return np.where(d3, 3, np.where(two, 2, np.where(one, 1, 0)))
        up = rank(G, det3(G) != 0); dn = rank(W @ W.transpose(0, 2, 1), det3(W) != 0)
        return bool((up == dn).all()), len(V)
    d = I[Ea[:, 1]]-I[Ea[:, 0]]; a = I[Ea[:, 0]]
    ok, cnt = True, 0
    def test(v1, v2, v3):
        nonlocal ok, cnt
        r, n = injective(np.stack([v1, v2, v3], 1)); ok &= r; cnt += n
    i, j = [x.ravel() for x in np.meshgrid(range(m), range(m), indexing="ij")]
    test(d[i], d[j], a[i]-a[j])                                               # (W1) injective on the skeleton
    for b in range(18):                                                       # (W2) one of the two particles on site b
        for c in range(18):
            test(d[i], d[j], a[i]+I[c]-I[b]-a[j]); test(d[i], d[j], a[i]+a[j]-I[b]-I[c])
    for k in range(m): test(d[i], d[j], np.broadcast_to(d[k], (m*m, 18)))     # (W3) leaks stay away
    # exact leak list by Cramer's rule: x - y = +-(x' - c), x in e_i, y in e_j, x' in e_k, c compatible with e_k
    if not ok: return ok, cnt, None         # flattened control: stop here
    deg = degenerate_check(E, L)
    leaks, bad, closest, regular, singular = 0, 0, Fr(1), 0, 0
    dL, aL = d @ L, a @ L
    def det(p, q, r): return np.einsum("ni,ni->n", p, np.cross(q, r))
    for k in range(m):
        for c in range(18):
            if not (compat(c, E[k][0]) and compat(c, E[k][1])): continue
            for sg in (1, -1):
                v1, v2, v3 = dL[i], -dL[j], np.broadcast_to(-sg*dL[k], (m*m, 3)); rhs = -(aL[i]-aL[j]-sg*(aL[k]-L[c]))
                D = det(v1, v2, v3); regular += int((D != 0).sum()); singular += int((D == 0).sum()); S = det(rhs, v2, v3); T = det(v1, rhs, v3); Q = det(v1, v2, rhs)
                f = np.where(D < 0, -1, 1); D, S, T, Q = D*f, S*f, T*f, Q*f
                hit = np.nonzero((D > 0) & (S >= 0) & (S <= D) & (T >= 0) & (T <= D) & (Q >= 0) & (Q <= D))[0]
                for h in hit:
                    u, w = Fr(int(S[h]), int(D[h])), Fr(int(T[h]), int(D[h]))
                    ex, ey = E[i[h]], E[j[h]]
                    if 0 < u < 1 and 0 < w < 1: leaks += 1; closest = min(closest, u, 1-u, w, 1-w); continue
                    # a particle sits on a site: the pair must be allowed upstairs
                    px = (ex[int(u)],) if u in (0, 1) else ex; py = (ey[int(w)],) if w in (0, 1) else ey
                    if not all(compat(p, q) for p in px for q in py): bad += 1
    return ok, cnt, dict(leaks=leaks, bad=bad, closest=closest, regular=regular, singular=singular, **deg)
CERT = json.load(open(os.path.join(HERE, "points_R3.json")))["points"]
r4 = embed_check(CERT)
info("spans checked", r4[1], " all injective:", r4[0])
q4 = r4[2]
info("systems x - y = +-(x' - c): regular", q4["regular"], " singular", q4["singular"], " (singular ones solved separately:", str(q4["deg_systems"])+")")
info("regular: isolated leaks (both particles inside edges):", q4["leaks"], " forbidden pairs with a particle on a site:", q4["bad"],
     " closest leak parameter to an edge end: %.2e" % float(q4["closest"]))
info("singular (repeated edge): solution sets", q4["deg_solutions"], " not inside the allowed set:", q4["deg_outside"])
flat = [[p[0], p[1], 0] for p in CERT]
r4c = embed_check(flat)
info("negative control, points flattened into a plane: injective =", r4c[0], "(must be False)")
claim(4, r4[0] and q4["bad"] == 0 and q4["closest"] > 0 and q4["singular"] == q4["deg_systems"] and q4["deg_solutions"] > 0
      and q4["deg_outside"] == 0 and not r4c[0], "explicit integer points in R^3 carry the puzzle, leaks are isolated and away from sites")

# ---------------------------------------------------------------- CLAIM 5: annulus factor
rho = Fr(1, 100)                        # annulus 1-rho < |y| < 1+rho, near: |z| < 1/2, far: |z| > 2-tau
def annulus_ok(rho, tau, near):
    far = 2-tau
    if far <= 0: return False
    q = 4*(1+rho)**2-far**2             # far(i,k) gives |y_i+y_k|^2 < q
    return (2*near < far                # near+near is never far
            and far-near > near         # near+far is never near
            and 4*q < far**2            # far+far gives |y_i-y_l| < 2 sqrt(q) < 2-tau, so not far, so near
            and 2*(1-rho) > far)        # antipodal points at any allowed radii are far
c5 = annulus_ok(rho, Fr(3, 100), Fr(1, 2))
pairs = {n: n*(n-1)//2+(6-n)*(5-n)//2 for n in range(4)}
c5 &= pairs[3] == 6 and min(pairs[n] for n in range(3)) == 7
info("near pairs for splits 0-6, 1-5, 2-4, 3-3:", [pairs[n] for n in range(4)])
info("negative control, wide annulus rho=3/10:", annulus_ok(Fr(3, 10), Fr(61, 100), Fr(1, 2)), "(must be False)")
rr = np.random.default_rng(3); viol = nq = 0
for _ in range(200000):                 # random triples near the allowed set
    th = rr.uniform(0, 2*np.pi)+np.pi*rr.integers(0, 2, 3)+rr.normal(0, .15, 3)
    y = rr.uniform(.99, 1.01, 3)*np.exp(1j*th)
    z = [abs(y[0]-y[1]), abs(y[1]-y[2]), abs(y[0]-y[2])]
    if all(q < .5 or q > 1.97 for q in z): nq += 1; viol += sum(q > 1.97 for q in z) % 2
info("random allowed triples", nq, " violating the two-cluster rule:", viol)
claim(5, c5 and viol == 0 and nq > 1000 and not annulus_ok(Fr(3, 10), Fr(61, 100), Fr(1, 2)),
      "near is an equivalence relation with at most two classes, 3-3 splits have the fewest near pairs")

# ---------------------------------------------------------------- CLAIM 6: independent end-to-end test on random lattice models
MS = 4                                  # one factor: six particles on 4 lattice points, random symmetric Hamiltonian
IDX = np.array(list(itertools.product(range(MS), repeat=N)))
POW = MS**np.arange(N-1, -1, -1)
PINDEX = {p: (IDX[:, list(p)] @ POW) for p in PERMS}  # (R(p) f)(y) = f(y o p)
def lattice_level(lam, rng):
    """lowest level of a random S_6-invariant lattice Hamiltonian inside the lam-isotypic part: orthonormal basis"""
    v = rng.normal(size=MS)*2; w = rng.normal(size=(MS, MS)); w = w+w.T; hop = rng.normal(size=(MS, MS)); hop = hop+hop.T
    V = v[IDX].sum(1)+sum(w[IDX[:, i], IDX[:, j]] for i, j in itertools.combinations(range(N), 2))
    def H(f):
        g = V[:, None]*f; F = f.reshape((MS,)*N+(-1,))
        for i in range(N): g = g+np.moveaxis(np.tensordot(hop, F, axes=(1, i)), 0, i).reshape(g.shape)
        return g
    dim = chi(lam, (1,)*N)
    ssyt = int(sum(n*chi(lam, c)*MS**len(c) for c, n in CLASSES.items()))//720
    f = rng.normal(size=(MS**N, dim*ssyt+5)); g = np.zeros_like(f)
    for p in PERMS: g += chi(lam, ctype(p))*f[PINDEX[p]]
    U, S, _ = np.linalg.svd(g, full_matrices=False); U = U[:, S > 1e-8*S[0]]
    assert U.shape[1] == dim*ssyt
    e, Z = np.linalg.eigh(U.T @ H(U))
    assert e[dim-1]-e[0] < 1e-9 < e[dim]-e[0]   # one copy of the irrep
    return U @ Z[:, :dim]
def end_to_end(lams, seed, trials=4):
    rng = np.random.default_rng(seed)
    F = [lattice_level(l, rng) for l in lams]; dims = [f.shape[1] for f in F]
    mats = {p: [f.T @ f[PINDEX[p]] for f in F] for p in PERMS}
    m = sgn_mult(lams)
    def ap(ms, x):
        for j, a in enumerate(ms): x = np.moveaxis(np.tensordot(a, x, axes=(1, j)), 0, j)
        return x
    vecs = []
    for _ in range(m+1):
        x = rng.normal(size=dims); vecs.append(sum(sign(p)*ap(mats[p], x) for p in PERMS).ravel()/720)
    Q, S, _ = np.linalg.svd(np.array(vecs).T, full_matrices=False)
    assert S[m] < 1e-9*S[0] < S[m-1]
    Q = Q[:, :m]; dev = 0
    for _ in range(trials):             # one-body potential u = product of random functions, acting on particle 6
        T = [f.T @ (rng.normal(size=MS)[IDX[:, 5]][:, None]*f) for f in F]
        G = np.array([Q.T @ ap(T, Q[:, b].reshape(dims)).ravel() for b in range(m)])
        G = G/np.linalg.norm([np.prod([np.linalg.norm(x, 2) for x in T])])
        dev = max(dev, np.abs(G-np.trace(G)/m*np.eye(m)).max())
    return m, dev
good = [end_to_end([R]*4+[M], sd) for sd in (11, 12)]
badc = end_to_end(CTRL, 13)
info("random lattice models, [222]^4 x [42]: (multiplicity, largest deviation from a scalar) =", [(m, f"{x:.1e}") for m, x in good])
info("negative control, [222]^2 x [51] x [42]: multiplicity", badc[0], f" deviation {badc[1]:.1e} (must be large)")
claim(6, all(m == 3 and x < 1e-11 for m, x in good) and badc[0] == 2 and badc[1] > 1e-5,
      "antisymmetric states built from random lattice factors share one density and have zero transition densities")

print("ALL CLAIMS PASS" if len(ALL) == 6 and all(ALL.values()) else "SOME CLAIM FAILED")
sys.exit(0 if len(ALL) == 6 and all(ALL.values()) else 1)
