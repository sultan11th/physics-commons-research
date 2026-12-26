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
