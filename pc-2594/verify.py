# Exact ridge enumeration and canonical forms for the (4,5,2,2) local polytope. numpy only.
import itertools, lzma, re, sys, time
from math import comb, gcd, factorial
import numpy as np
I64 = np.int64
if hasattr(np, 'bitwise_count'):
    popc = np.bitwise_count
else:
    _T = np.array([bin(i).count('1') for i in range(65536)], np.uint8)
    def popc(x):
        return _T[x & 65535] + _T[(x >> 16) & 65535] + _T[(x >> 32) & 65535] + _T[(x >> 48)]

# ---- vertices.  index 16*b+l.  VT = coordinates (-beta_y*(1,lam)) for y=1..5, then (1,lam);  U = 0/1 coordinates
LAM = np.array(list(itertools.product([-1, 1], repeat=4)))
BET = np.array(list(itertools.product([-1, 1], repeat=5)))
M5 = np.hstack([np.ones((16, 1), int), LAM])
VT = np.array([np.concatenate([-b * m for b in be] + [m]) for be in BET for m in M5])          # 512 x 30
A01, B01 = (LAM + 1) // 2, (BET + 1) // 2
U = np.array([np.concatenate([[1], a, b, np.outer(a, b).ravel()]) for b in B01 for a in A01])  # 512 x 30
# slack values at 30 fixed vertices determine a functional: f = REC @ slack[SPT] / 32
def _rec():
    pts = [(0, 0)] + [(1 << i, 0) for i in range(4)] + [(0, 1 << j) for j in range(5)] + [(1 << i, 1 << j) for i in range(4) for j in range(5)]
    idx = np.array([16 * b + a for a, b in pts]); inv = np.linalg.inv(VT[idx].astype(float)) * 32
    R = np.rint(inv).astype(I64); assert (VT[idx] @ R == 32 * np.eye(30, dtype=int)).all(); return idx, R
SPT, REC = _rec()

def read_list(path):
    C, R = [], []
    for l in lzma.open(path, 'rt'):
        if '<=' not in l: continue
        c = np.zeros(80, I64); lhs, r = l.split('<=')
        for s, n, i in re.findall(r'([+-]?)\s*(\d*)p(\d+)', lhs): c[int(i)] += (-1 if s == '-' else 1) * (int(n) if n else 1)
        C.append(c); R.append(int(r))
    return np.array(C), np.array(R)

def table():
    """512 x 80 matrix of the deterministic tables p(ab|xy), index 20(2a+b)+5x+y, in the vertex order used here"""
    P = np.zeros((512, 80), I64)
    for i in range(512):
        a, b = A01[i & 15], B01[i >> 4]
        for x in range(4):
            for y in range(5): P[i, 20 * (2 * a[x] + b[y]) + 5 * x + y] = 1
    return P

def prim(X):
    g = np.gcd.reduce(np.abs(X), axis=1); return X // g[:, None]

def functionals(slack):
    """primitive functionals (n x 30) from slack rows (n x 512)"""
    F = slack[:, SPT] @ REC.T; F = prim(F); return F

# ---- canonical form under the group of order 4! 5! 2^9 (384 signed permutations of lam, times signed permutations of the h_y)
PERMS = np.array(list(itertools.permutations(range(4)))); SGN = np.array(list(itertools.product([1, -1], repeat=4)))
def packh(h):
    k = np.zeros(h.shape[:-1], I64)
    for i in range(5): k = k * 4096 + (h[..., i] + 2048)
    return k
def signfix(h):
    s = np.zeros(h.shape[:-1], h.dtype)
    for i in range(5): s = np.where(s == 0, np.sign(h[..., i]), s)
    return h * np.where(s < 0, -1, 1)[..., None]
def canon(F):
    """n x 30 primitive functionals -> n x 6 integer keys, equal exactly for equivalent rows"""
    assert np.abs(F).max() < 2048
    n = len(F); H = F[:, :25].reshape(n, 5, 5).astype(I64); a = F[:, 25:].astype(I64)
    s = np.where(a[:, 1:] < 0, -1, 1); a1 = a[:, 1:] * s; o = np.argsort(-a1, axis=1, kind='stable')
    a1 = np.take_along_axis(a1, o, 1); H1 = np.take_along_axis(H[:, :, 1:] * s[:, None, :], np.broadcast_to(o[:, None, :], (n, 5, 4)), 2)
    H = np.concatenate([H[:, :, :1], H1], 2); key = np.empty((n, 6), I64); key[:, 0] = packh(np.concatenate([a[:, :1], a1], 1))
    eq = (a1[:, 0] == a1[:, 1]) * 1 + (a1[:, 1] == a1[:, 2]) * 2 + (a1[:, 2] == a1[:, 3]) * 4 + (a1 == 0).sum(1) * 8
    for t in np.unique(eq):
        r = np.nonzero(eq == t)[0]; c = a1[r[0]]; best = None; Hr = H[r]
        for p in PERMS:
            if not (c[p] == c).all(): continue            # same pattern of ties for all rows of this type
            for s in SGN:
                if (s[c != 0] < 0).any(): continue
                h = Hr[:, :, [0] + [1 + q for q in p]] * np.array([1, *s]); k = np.sort(packh(signfix(h)), 1)
                if best is None: best = k; continue
                d = k != best; f = np.argmax(d, 1); q = np.arange(len(r)); lt = k[q, f] < best[q, f]; best[lt] = k[lt]
        key[r, 1:] = best
    return key

class Classes:
    def __init__(self, keys):
        v = self.void(keys); self.o = np.argsort(v); self.s = v[self.o]
    @staticmethod
    def void(k): return np.ascontiguousarray(k).view([('', I64)] * k.shape[1]).ravel()
    def find(self, keys):
        v = self.void(keys); i = np.minimum(np.searchsorted(self.s, v), len(self.s) - 1); return np.where(self.s[i] == v, self.o[i], -1)

# ---- double description on the slack table of a face
def basis(A):
    """A (m,n,30) 0/1 rows of rank r: greedy independent rows (float elimination, only a proposal, checked exactly later)"""
    W = A.transpose(0, 2, 1).astype(float).copy(); m, d, n = W.shape; used = np.zeros((m, d), bool); B = [[] for _ in range(m)]; q = np.arange(m)
    for j in range(n):
        c = np.where(used, 0, np.abs(W[:, :, j])); i = c.argmax(1); ok = np.nonzero(c[q, i] > 1e-6)[0]
        if not len(ok): continue
        ii = i[ok]; pr = W[ok, ii] / W[ok, ii, j][:, None]; W[ok] -= W[ok][:, :, j][:, :, None] * pr[:, None, :]; W[ok, ii] = pr; used[ok, ii] = True
        for k in ok: B[k].append(j)
    return B

class TooBig(Exception): pass

def dd(S0, basis_cols, order_cols, limit=None):
    """extreme rays of a pointed cone of dimension r = len(basis_cols), given as slack rows.
    S0: r x n, the r rays of the simplicial cone of the basis rows. Returns the slack rows and the zero masks (python/uint64 words)."""
    r, n = S0.shape; w = (n + 63) // 64; R = S0.copy(); Z = np.zeros((r, w), np.uint64)
    bit = np.zeros((n, w), np.uint64)
    for i in range(n): bit[i, i >> 6] = np.uint64(1) << np.uint64(i & 63)
    for i in range(r):
        for k in range(r):
            if k != i: Z[i] |= bit[basis_cols[k]]
    rem = list(order_cols)
    while rem:
        X = R[:, rem]; c = ((X > 0).sum(0).astype(float) * (X < 0).sum(0)).argmin(); j = rem.pop(int(c)); v = R[:, j]
        Z[v == 0] |= bit[j]; N = np.nonzero(v < 0)[0]
        if not len(N): continue
        P = np.nonzero(v > 0)[0]; newR, newZ = [R[v >= 0]], [Z[v >= 0]]; step = max(1, 2000000 // len(N))
        for s in range(0, len(P), step):
            Ps = P[s:s + step]; C = Z[Ps][:, None, :] & Z[N][None, :, :]; pc = popc(C[..., 0]).astype(np.int32)
            for t in range(1, w): pc = pc + popc(C[..., t])
            x, y = np.nonzero(pc >= r - 2); C = C[x, y]
            if not len(x): continue
            good = np.zeros(len(x), bool); st2 = max(1, 4000000 // (len(Z) * w))
            for q in range(0, len(x), st2):
                c2 = C[q:q + st2, None, :]; sup = ((Z[None] & c2) == c2) if w > 1 else ((Z[None, :, 0] & c2[..., 0]) == c2[..., 0])[..., None]
                good[q:q + st2] = sup.all(2).sum(1) == 2
            x, y, C = x[good], y[good], C[good]
            if not len(x): continue
            ra, rb = R[Ps[x]], R[N[y]]; va, vb = v[Ps[x]], -v[N[y]]; g = np.gcd(va, vb)
            assert max(np.abs(ra).max(), np.abs(rb).max()) < 2**30 and max(va.max(), vb.max()) < 2**30
            Q = ra * (vb // g)[:, None] + rb * (va // g)[:, None]; newR.append(prim(Q)); newZ.append(C | bit[j])
        R = np.concatenate(newR); Z = np.concatenate(newZ)
        if limit and len(R) > limit: raise TooBig
    return R, Z

def ridges(Fs, SL, Ts):
    """Fs: functionals of m facets with equal incidence n, SL slack rows (m x 512), Ts tight vertices (m x n).
    Yields for each facet the slack rows (on 30 fixed vertices) of all neighbouring facets, and the zero patterns."""
    A = U[Ts]; m, n, _ = A.shape; B = basis(A)
    if any(len(b) != 29 for b in B): raise ValueError('rank')
    B = np.array(B); v0 = np.argmax(SL > 0, 1); q = np.arange(m)[:, None]
    MM = np.concatenate([A[q, B], U[v0][:, None, :]], 1); det = np.rint(np.linalg.det(MM.astype(float))).astype(I64)
    adj = np.rint(np.linalg.inv(MM.astype(float)) * det[:, None, None]).astype(I64)
    if not (MM @ adj == det[:, None, None] * np.eye(30, dtype=I64)).all() or (det == 0).any(): raise ValueError('inverse')
    adj *= np.sign(det)[:, None, None]
    E = U[None].astype(float) @ adj[:, :, :].astype(float)                     # exact: small integers
    E = np.rint(E).astype(I64)
    for i in range(m):
        Ci = E[i][Ts[i]]                                                       # n x 30, last column 0 on the face (rank 29)
        if Ci[:, 29].any(): raise ValueError('rank')
        S0 = prim(Ci[:, :29].T); S0 = S0.astype(I64); bs = B[i]; rest = np.setdiff1d(np.arange(n), bs)
        R, Z = dd(S0, bs, rest)
        # the functional with slack R on the face and slack 0 at v0, on all vertices (times |det|)
        G = R[:, bs].astype(float) @ E[i][:, :29].T.astype(float)
        assert float(np.abs(R).max()) * float(np.abs(E[i]).max()) * 29 * float(SL[i].max()) < 2**51   # all float products below are exact integers
        out = np.nonzero(SL[i] > 0)[0]; so = SL[i][out].astype(float); ra = G[:, out] / so; k = ra.argmin(1); jj = np.arange(len(k))
        gn, sn = G[jj, out[k]], so[k]
        new = np.rint(G[:, SPT] * sn[:, None] - gn[:, None] * SL[i][SPT].astype(float))
        assert np.abs(new).max() < 2**45
        yield prim(new.astype(I64)), R, Z

# =====================================================================================================================
def stab_order(F):
    """order of the stabiliser of each row in the group of order 4! 5! 2^9, by direct count over the 384 maps of lam"""
    n = len(F); H = F[:, :25].reshape(n, 5, 5); a = F[:, 25:]; k0 = np.sort(packh(signfix(H)), 1); cnt = np.zeros(n, I64)
    for p in PERMS:
        for s in SGN:
            ix = [0] + [1 + q for q in p]; sg = np.array([1, *s]); r = np.nonzero((a[:, ix] * sg == a).all(1))[0]
            if len(r): cnt[r] += (np.sort(packh(signfix(H[r][:, :, ix] * sg)), 1) == k0[r]).all(1)
    zero = (H == 0).all(2).sum(1); m = np.ones(n, I64)
    run = np.ones(n, I64)
    for j in range(1, 5): run = np.where(k0[:, j] == k0[:, j - 1], run + 1, 1); m *= run          # product of factorials of multiplicities
    return cnt * m * 2**zero

def light_closure(ids, F, SL, inc, cl, log=None):
    """all ridges of the given representatives: returns arrays (i, class of neighbour)"""
    I_, J_, buf, own = [], [], [], []; size = 0
    def flush():
        X = np.concatenate(buf); return np.concatenate(own), cl.find(canon(prim(X @ REC.T)))
    for n in np.unique(inc[ids]):
        K = ids[inc[ids] == n]
        for s in range(0, len(K), 500):
            k = K[s:s + 500]; T = np.nonzero(SL[k] == 0)[1].reshape(len(k), n)
            for i, (new, _, _) in zip(k, ridges(F[k], SL[k], T)): buf.append(new); own.append(np.full(len(new), i)); size += len(new)
            if size > 150000: a, b = flush(); I_.append(a); J_.append(b); buf, own, size = [], [], 0
        if log and n % 5 == 0: log(f'  incidence {n} done')
    if size: a, b = flush(); I_.append(a); J_.append(b)
    return np.concatenate(I_), np.concatenate(J_)

def tally(i, j, n=49358):
    u, c = np.unique(i.astype(I64) * n + j, return_counts=True); return u // n, u % n, c

def reciprocity(i, j, c, size, done, n=49358):
    """i, j, c: number c of ridges of representative i that lead to class j. For classes i, j with both sides known, checks size_i c_ij = size_j c_ji.
    Returns the number of failing ordered pairs and the number of pairs checked"""
    both = done[j]; k = i[both] * n + j[both]; v = size[i[both]] * c[both]; kt = j[both] * n + i[both]; o = np.argsort(k); k, v, kt = k[o], v[o], kt[o]
    p = np.minimum(np.searchsorted(k, kt), len(k) - 1); return int(((k[p] != kt) | (v[p] != v)).sum()), len(k)

def heavy_local(h, F, SL, nb, cl):
    """nb: slack rows (512) of facets G such that h and G share a ridge R. Checks the step used in the closure proof of the face h: every facet of R
    leads, inside h, to a ridge of h whose other facet is listed. Returns (steps, missing)"""
    I = np.nonzero(SL[h] == 0)[0]; steps = miss = 0
    for g in nb:
        R = I[g[I] == 0]; b = basis(U[R][None])[0]
        if len(b) != 28: raise ValueError('not a ridge')
        # basis of R, one vertex of h off R, one vertex off h
        v1 = I[g[I] > 0][0]; v0 = np.nonzero(SL[h] > 0)[0][0]; full = np.concatenate([R[b], [v1, v0]]); M = U[full]; d = int(round(np.linalg.det(M.astype(float))))
        adj = np.rint(np.linalg.inv(M.astype(float)) * d).astype(I64)
        if d == 0 or not (M @ adj == d * np.eye(30, dtype=I64)).all(): raise ValueError('inverse')
        E = U @ adj * (1 if d > 0 else -1); S0 = prim(E[R][:, :28].T); X, _ = dd(S0, b, np.setdiff1d(np.arange(len(R)), b)); Y = X[:, b] @ E[:, :28].T
        out = I[g[I] > 0]; t = Y[:, out] / g[out]; k = t.argmin(1); q = np.arange(len(k)); Y = prim(Y * g[out[k]][:, None] - Y[q, out[k]][:, None] * g)      # facet of h
        if Y[:, I].min() < 0: raise ValueError('sign')
        out = np.nonzero(SL[h] > 0)[0]; w = SL[h][out]; t = Y[:, out] / w; k = t.argmin(1); Z = prim(Y * w[k][:, None] - Y[q, out[k]][:, None] * SL[h])
        c = cl.find(canon(functionals(Z))); steps += len(c); miss += int((c < 0).sum())
    return steps, miss
# ---- every ridge orbit of rows 1 and 2
def relabel(e, X):
    """e = 3840 g + 32 p + s encodes a relabeling: g acts on Alice's settings (signed permutation of lambda), p and s permute Bob's settings and flip them"""
    P5 = np.array(list(itertools.permutations(range(5)))); AX = np.array([[0] + [1 + q for q in p] for p in PERMS for s in SGN]); AS = np.array([[1, *s] for p in PERMS for s in SGN])
    g, m = e // 3840, e % 3840; Y = X.reshape(-1, 6, 5)[np.arange(len(X))[:, None, None], np.arange(6)[None, :, None], AX[g][:, None]] * AS[g][:, None]
    H = np.take_along_axis(Y[:, :5], P5[m // 32][:, :, None], 1) * (1 - 2 * (((m % 32)[:, None] >> np.arange(5)) & 1))[:, :, None]; return np.concatenate([H, Y[:, 5:]], 1).reshape(-1, 30)

def rank_at_least(Z, t):
    """Z: 0/1 matrix, one vertex set per row. For each row, is the rank of its vertices >= t? The Gram matrix sum u u^T has the same rank over the rationals.
    Its rank modulo a prime is a lower bound, so True is a proof"""
    iu = np.triu_indices(30); UU = (U[:, iu[0]] * U[:, iu[1]]).astype(np.float32); p = 33554393; out = np.zeros(len(Z), bool)       # entries <= 512, exact in float32
    for a in range(0, len(Z), 4000):
        G = np.zeros((len(Z[a:a + 4000]), 30, 30)); w = (Z[a:a + 4000].astype(np.float32) @ UU).astype(float); G[:, iu[0], iu[1]] = w; G[:, iu[1], iu[0]] = w; n = np.arange(len(G)); free = np.ones((len(G), 30), bool); rk = np.zeros(len(G), int)
        for c in range(30):                                                    # one pivot per column, row r_i -> piv r_i - f r_p modulo p. Products stay below 2^51
            col = np.where(free, G[:, :, c], 0); q = (col != 0).argmax(1); piv = col[n, q]; has = piv != 0; rk += has; row = G[n, q]; f = col.copy(); f[n, q] = 0; f[~has] = 0; pv = np.where(has, piv, 1)
            A = G * pv[:, None, None]; A -= f[:, :, None] * row[:, None]; A -= p * np.floor(A / p); A[A >= p] -= p; A[A < 0] += p; assert A.min() >= 0 and A.max() < p; keep = ~free; A[keep] = 0; A[n[has], q[has]] = 0; free[n[has], q[has]] = False; G = A
        out[a:a + 4000] = rk >= t
    return out

def rows_check(k, j, e, F, SL, size):
    """tests each stored ridge orbit of row k: the neighbour is a relabeled listed facet, it is another facet, the common vertices have rank 28, the orbits under
    the stabiliser of row k are different. Returns (all fine, tally of the ridges per neighbouring orbit)"""
    I = np.nonzero(SL[k] == 0)[0]; N = relabel(e, F[j].astype(I64)); T = SL[k][None]; Z = np.empty((len(j), 512), bool); ok = True
    for a in range(0, len(j), 20000):
        S = N[a:a + 20000] @ VT.T; ok &= S.min() >= 0; Z[a:a + 20000] = S == 0
    ok &= (Z.sum(1) >= 29).all(); Z[:, SL[k] != 0] = False; ok &= (Z.sum(1) < len(I)).all(); ok &= rank_at_least(Z, 28).all()
    st = np.array([x for x in stabiliser(F[k])]); pos = np.full(512, -1); pos[I] = np.arange(len(I)); PM = pos[st[:, I]]; assert (PM >= 0).all() and len(PM) == factorial(4) * factorial(5) * 512 // size[k]
    # hash of the image of a ridge under each stabiliser element: sum of weights, exact in double precision. Different hashes prove different sets, equal ones are compared
    w = np.random.default_rng(1).integers(0, 2**44, len(I)).astype(float); W = w[PM].T; ZI = Z[:, I]; top = np.empty(len(j)); cnt = np.zeros(len(j), I64)
    for a in range(0, len(j), 5000):
        B = ZI[a:a + 5000]; H = B.astype(float) @ W; top[a:a + 5000] = H.max(1); r, g = np.nonzero(H == (B @ w)[:, None]); same = np.zeros(len(r), bool)
        for x in range(0, len(r), 200000): q = slice(x, x + 200000); im = np.zeros((len(r[q]), len(I)), bool); np.put_along_axis(im, PM[g[q]], B[r[q]], 1); same[q] = (im == B[r[q]]).all(1)
        cnt[a:a + 5000] += np.bincount(r[same], minlength=len(B))
    ok &= len(np.unique(top)) == len(top) and (cnt > 0).all() and (len(PM) % cnt == 0).all(); return bool(ok), np.bincount(j, len(PM) // cnt, len(F)).astype(I64)

def stabiliser(f):
    """vertex permutations of the relabelings that fix the functional f"""
    key = np.full(2**9, -1); lam = np.array([1, 2, 4, 8]); bet = np.array([1, 2, 4, 8, 16]); L4 = (VT[:, 26:] > 0); B5 = -VT[:, [0, 5, 10, 15, 20]] > 0; key[(L4 @ lam) + 16 * (B5 @ bet)] = np.arange(512)
    for g in range(384):
        e = 3840 * g + np.arange(3840); m = e[(relabel(e, np.broadcast_to(f.astype(I64), (3840, 30))) == f).all(1)]
        if len(m):
            for V in relabel(np.repeat(m, 512), np.tile(VT, (len(m), 1))).reshape(len(m), 512, 30): yield key[((V[:, 26:] > 0) @ lam) + 16 * ((-V[:, [0, 5, 10, 15, 20]] > 0) @ bet)]
import multiprocessing as mp
JOB = None
def job(t):
    F, SL, inc, cl, rows, size = JOB
    return rows_check(t[1], *rows[t[1]], F, SL, size) if t[0] == 'row' else light_closure(t[1], F, SL, inc, cl)


# optional mode: python3 -I verify.py --heavy PROCESSES [SECONDS]. Enumerates the 111 heavy facets other than rows 1 and 2 again by plain double description of the whole facet, without
# symmetry, recursion or stopping rule, and compares with the stored table. Order: number of stored ridges. It stops after SECONDS (default 1800) and reports the rows that are done
def heavy_row(h):
    F, SL, inc, cl, z = JOB; t = time.time(); i, j = light_closure(np.array([h]), F, SL, inc, cl); _, u, c = tally(i, j); m = z['h'] == h
    return h, int(inc[h]), len(i), int((j < 0).sum()), bool(u.tolist() == z['j'][m].tolist() and (c == z['c'][m]).all()), time.time() - t
def heavy_mode(procs, seconds):
    import os
    global JOB; end = time.time() + seconds; here = os.path.dirname(os.path.abspath(__file__)); C, R = read_list(os.path.join(here, 'list_4522.out.xz')); SL = prim(R[:, None] - C @ table().T); F = functionals(SL); inc = (SL == 0).sum(1)
    z = dict(np.load(os.path.join(here, 'heavy_ridges.npz'))); JOB = (F, SL, inc, Classes(canon(F)), z); todo = sorted((int(h) for h in np.nonzero(inc > 60)[0] if h > 2), key=lambda h: (z['c'][z['h'] == h].sum(), h))
    print(f'{len(todo)} heavy rows, plain double description, {procs} process(es), at most {seconds} s', flush=True); n = good = rid = 0
    with mp.get_context('fork').Pool(procs) as pool:
        it = pool.imap_unordered(heavy_row, todo)
        while n < len(todo):
            try: h, v, r, miss, eq, t = it.next(timeout=max(0.01, end - time.time()))
            except mp.TimeoutError: break
            n += 1; good += eq and miss == 0; rid += r; print(f'row {h}: {v} vertices, {r} ridges, unlisted neighbours {miss}, equal to the stored table {eq}, {t:.0f} s', flush=True)
    print(f'HEAVY {"PASS" if good == n > 0 else "FAIL"}  {n} of {len(todo)} rows done, {rid} ridges, {n - good} rows with an unlisted neighbour or a difference to the stored table', flush=True); return 0 if good == n > 0 else 1

# =====================================================================================================================
def main():
    if len(sys.argv) > 2 and sys.argv[1] == '--heavy': return heavy_mode(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 1800)
    import os
    here = os.path.dirname(os.path.abspath(__file__)); t0 = time.time(); ok_all = True
    def log(s): print(f'[{time.time()-t0:6.1f} s] {s}', flush=True)
    def claim(n, ok, text):
        nonlocal ok_all; ok_all &= bool(ok); print(f'CLAIM {n}: {"PASS" if ok else "FAIL"}  {text}', flush=True)
    # ---- claim 1
    C, R = read_list(os.path.join(here, 'list_4522.out.xz')); SL = R[:, None] - C @ table().T; valid = SL.min() == 0 and (SL.min(1) == 0).all()
    SL = prim(SL); F = functionals(SL); same = (prim(F @ VT.T) == SL).all(); inc = (SL == 0).sum(1); n = len(F)
    K = canon(F); distinct = len(np.unique(K, axis=0)); cl = Classes(K); heavy = np.nonzero(inc > 60)[0]; light = np.nonzero(inc <= 60)[0]
    def rank(I):
        b = basis(U[I][None])[0]; X = U[I]; c = basis(X[b].T[None])[0]; Q = X[b][:, c]; d = int(round(np.linalg.det(Q.astype(float)))); adj = np.rint(np.linalg.inv(Q.astype(float)) * d).astype(I64)
        assert d != 0 and float(np.abs(X).max()) * float(np.abs(adj).max()) * len(b)**2 < 2**53 and (Q @ adj == d * np.eye(len(b), dtype=I64)).all() and (X[:, c] @ adj @ X[b] == d * X).all(); return len(b)
    hr = all(rank(np.nonzero(SL[h] == 0)[0]) == 29 for h in heavy); st = stab_order(F); G = factorial(4) * factorial(5) * 2**9; size = G // st; div = (G % st == 0).all()
    log(f'{n} rows, incidence {inc.min()} to {inc.max()}, {len(light)} light rows (incidence at most 60), {len(heavy)} heavy rows')
    # rank 29 of the light rows is certified inside ridges() by an exact inverse, which raises an exception otherwise
    # control: the rows with an idle Bob setting are the four by four facets. With the party swap there are 175 of them (known complete list)
    idle = np.nonzero((F[:, :25].reshape(-1, 5, 5) == 0).all(2).any(1))[0]; prs = set()
    X = np.zeros((len(idle), 30), I64)
    for r, i in enumerate(idle):
        H = F[i, :25].reshape(5, 5); y = [k for k in range(5) if H[k].any()]; W = np.zeros((5, 5), I64); W[0] = F[i, 25:]; W[1:1 + len(y)] = -H[y]; W = W.T; X[r, 25:] = W[0]; X[r, :20] = -W[1:].ravel()
    a, b = cl.find(canon(F[idle])), cl.find(canon(X)); prs = {tuple(sorted(p)) for p in zip(a.tolist(), b.tolist())}; four = (b >= 0).all() and len(prs) == 175
    # facets that use at most X settings of Alice and Y of Bob are the facets of L(X,Y,2,2). Published complete counts for smaller scenarios must come out
    B6 = F.reshape(n, 6, 5) != 0; mx = B6[:, :, 1:].any(1).sum(1); my = B6[:, :5].any(2).sum(1)
    def count(X, Y): return sum(int(size[k]) * comb(X, int(mx[k])) * comb(Y, int(my[k])) // (comb(4, int(mx[k])) * comb(5, int(my[k]))) for k in np.nonzero((mx <= X) & (my <= Y))[0])
    small = {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}; got = {k: count(*k) for k in small}; four = four and got == small
    log(f'four by four part: {len(idle)} classes, {len(prs)} up to the party swap (known: 175)'); log(f'facets of the smaller scenarios inside the list: {got}, equal to the published complete counts: {got == small}')
    # ---- claim 2
    # the light rows and rows 1, 2 are independent tasks. With one core they run one after the other
    global JOB; zr = np.load(os.path.join(here, 'rows_1_2.npz')); rows = {k: (zr[f'j{k}'].astype(I64), zr[f'e{k}'].astype(I64)) for k in (1, 2)}; cores = min(4, len(os.sched_getaffinity(0)) if hasattr(os, 'sched_getaffinity') else 1); o_ = light[np.argsort(inc[light], kind='stable')]
    JOB = (F, SL, inc, cl, rows, size); tasks = [('row', 1), ('row', 2)] + [('light', c) for c in np.array_split(o_, 40)[::-1]]
    if cores > 1:
        with mp.get_context('fork').Pool(cores) as pool: res = pool.map(job, tasks, chunksize=1)
    else: res = [job(t) for t in tasks]
    log(f'light rows and rows 1 and 2 done, {cores} process(es)'); i, j = (np.concatenate([r[t] for r in res[2:]]) for t in (0, 1)); rowres = {1: res[0], 2: res[1]}
    miss = int((j < 0).sum()); cnt = np.bincount(i, minlength=n)
    claim(1, valid and same and hr and div and distinct == n == 49358 and four and (cnt[light] >= 29).all(), f'{n} rows are facets (valid, rank 29) in {distinct} different orbits, {size.sum()} facets in total')
    claim(2, miss == 0 and len(i) == 3727032 and set(np.unique(i)) == set(light.tolist()), f'all {len(i)} ridges of the {len(light)} light representatives lead to listed orbits, missing {miss}')
    # ---- claim 3
    z = np.load(os.path.join(here, 'heavy_ridges.npz')); hh, hj, hc = (z[k].astype(I64) for k in 'hjc'); I, J, N = tally(i, j); done = np.zeros(n, bool); done[light] = True; done[hh] = True
    needed = set(heavy.tolist()) - {0}; pos_is_0 = inc[0] == 384 and size[0] == 80
    bad, pairs = reciprocity(np.concatenate([I, hh]), np.concatenate([J, hj]), np.concatenate([N, hc]), size, done)
    log(f'{len(np.unique(hh))} heavy facets with {hc.sum()} ridges, reciprocity checked on {pairs} ordered pairs of orbits, failures {bad}')
    r12 = True
    for k in (1, 2):
        good, T = rowres[k]; m = hh == k; T2 = np.zeros(n, I64); T2[hj[m]] = hc[m]; good = good and (T == T2).all(); r12 &= bool(good)
        log(f'row {k}: all {len(rows[k][0])} stored ridge orbits tested (listed neighbour, rank 28, different orbits), {T.sum()} ridges, equal to the table: {bool(good)}')
    r12 &= [len(rows[k][0]) for k in (1, 2)] == [276383, 221871]
    steps = ms = 0
    for h in sorted(needed): s, m = heavy_local(h, F, SL, z['rows'][z['rh'] == h].astype(I64) @ VT.T, cl); steps += s; ms += m
    log(f'{len(z["rh"])} stored heavy ridges, {steps} neighbour steps, missing {ms}')
    full = []; tm = time.time()
    for h in sorted(needed, key=lambda h: (hc[hh == h].sum(), h)):
        if time.time() - tm > 15 or len(full) == 40: break
        a, b = light_closure(np.array([h]), F, SL, inc, cl); _, u, c = tally(a, b); m = hh == h; full.append((u.tolist() == hj[m].tolist() and (c == hc[m]).all()))
    log(f'{len(full)} heavy facets enumerated again in full here, equal to the stored table: {all(full)}')
    claim(3, r12 and bad == 0 and ms == 0 and all(full) and len(full) > 0 and (hj >= 0).all() and needed <= set(hh.tolist()), f'tests of the stored ridge data of the {len(needed)} heavy facets other than positivity: all stored neighbour orbits are listed, the counts are reciprocal, all 498254 stored ridge orbits of rows 1 and 2 are ridges to listed orbits, '
          f'and a full enumeration of {len(full)} of the {len(needed)} facets gives the stored table')
    # ---- claim 4: a sign matrix is u v^T or has a 2 x 2 minor pattern with product -1, and such a box violates a listed CHSH facet
    E = 1 - 2 * ((np.arange(2**20)[:, None] >> np.arange(20)) & 1).reshape(-1, 4, 5).astype(np.int8); rank1 = (E == E[:, :, :1] * E[:, :1, :] * E[:, :1, :1]).all((1, 2)); frus = np.zeros(2**20, bool)
    for x in range(4):
        for x2 in range(x):
            for y in range(5):
                for y2 in range(y): frus |= E[:, x, y] * E[:, x, y2] * E[:, x2, y] * E[:, x2, y2] < 0
    f = F[1]; chsh = inc[1] == 256 and size[1] == 480; best = 0                    # smallest slack of the listed CHSH row on boxes with marginals 1/2 and correlations +-1
    H = f[:25].reshape(5, 5); slack = f[25] - sum(np.abs(H[y][1:]).sum() for y in range(5)); lin = not H[:, 0].any() and not f[26:].any()
    claim(4, pos_is_0 and chsh and lin and (frus == ~rank1).all() and rank1.sum() == 2**8 and slack < 0, f'finite step of Lemma 3 (the rest of the lemma is proved by hand in proof.md): every sign matrix without product form ({int(frus.sum())} of {2**20}) has a frustrated 2 x 2 block, CHSH slack there {slack} < 0')
    # ---- claim 5: consequence, plus negative controls of the test
    j2_, e2_ = rows[2]; e4 = e2_.copy(); e4[:2000] = np.roll(e4[:2000], 1); nc4 = not rows_check(2, j2_[:2000], e4[:2000], F, SL, size)[0] and rows_check(2, j2_[:2000], e2_[:2000], F, SL, size)[0]
    drop = 40000; keep = np.arange(n) != drop; c2 = Classes(K[keep]); pick = np.unique(i[j == drop])[:3]; _, j2 = light_closure(pick, F, SL, inc, c2); nc1 = (j2 < 0).any()
    c3 = hc.copy(); c3[np.nonzero(done[hj] & (hj != hh))[0][0]] += 1; nc2 = reciprocity(np.concatenate([I, hh]), np.concatenate([J, hj]), np.concatenate([N, c3]), size, done)[0] > 0
    R3 = R.copy(); R3[5] -= 1; nc3 = (R3[5] - C[5] @ table().T).min() < 0
    log(f'negative controls: list without row {drop} is rejected {bool(nc1)}, altered ridge count is rejected {nc2}, tightened inequality is rejected {bool(nc3)}, wrong relabelings of stored ridges are rejected {bool(nc4)}')
    claim(5, ok_all and nc1 and nc2 and nc3 and nc4, f'(conditional) claims 1 to 4 hold and the 4 negative controls are rejected. Completeness of the list follows by proof.md from claims 1 to 4 and the enumerations of the 113 heavy facets. '
          f'This run does not prove those enumerations. To repeat them use the command lines in runs/commands.txt, and for the 111 heavy facets other than rows 1 and 2 also verify.py --heavy')
    log('finished'); return 0 if ok_all else 1

if __name__ == '__main__':
    sys.exit(main())
