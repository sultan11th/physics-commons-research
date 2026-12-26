# Second, independent ridge enumeration for heavy facets (python/numpy, own double description, own canonical form).
# usage: python3 -I heavy.py SRC_DIR LIST PROCS OUT_PREFIX idx,idx,... [H classes, comma separated: use the separation rule of proof.md, 5.6] [prefix of files with start facets PREFIX_IDX.known]
import sys; sys.path.insert(0, sys.argv[1])
from core import *
import multiprocessing as mp
NP = int(sys.argv[3]); LIGHT = 48; TRY = 82; LIMIT = 4000; W = np.array([0x9E3779B97F4A7C15, 0xBF58476D1CE4E5B9, 0x94D049BB133111EB, 0xD6E8FEB86659FD93, 0xA0761D6478BD642F, 0xE7037ED1A0B428DB], np.uint64)
T0 = time.time()
# group elements act on R^30: coordinates (h_1..h_5,a), each block by a signed permutation g of lam, blocks permuted with signs
AP = [(p, s) for p in PERMS for s in SGN]                                     # block h -> h[[0]+1+p]*(1,s)
APX = np.array([[0] + [1 + q for q in p] for p, s in AP]); ASX = np.array([[1, *s] for p, s in AP])
BPX = np.array([p for p in itertools.permutations(range(5)) for s in range(32)]); BSX = np.array([[1 - 2 * (s >> k & 1) for k in range(5)] for p in range(120) for s in range(32)])
G0 = 0; assert APX[0].tolist() == [0, 1, 2, 3, 4] and (ASX[0] == 1).all() and (BPX[0] == np.arange(5)).all() and (BSX[0] == 1).all()
GEN_A = {i for i in range(384) if (APX[i] == np.arange(5)).all() or (ASX[i] == 1).all()}; GEN_B = [m for m in range(3840) if (BPX[m] == np.arange(5)).all() or (BSX[m] == 1).all()]
VKEY = {tuple(v): i for i, v in enumerate(VT)}
def act(g, m, X):                                                             # X n x 30
    Y = X.reshape(len(X), 6, 5)[:, :, APX[g]] * ASX[g]; Y = Y.copy(); H = Y[:, BPX[m]] * BSX[m][None, :, None]; Y[:, :5] = H; return Y.reshape(len(X), 30)
def vperm(g, m): return np.array([VKEY[tuple(v)] for v in act(g, m, VT)])      # vertex i -> vertex
def mix(X):
    h = np.zeros(X.shape[:-1], np.uint64)
    for i in range(X.shape[-1]): h = (h ^ X[..., i].astype(np.uint64)) * W[i % 6]; h ^= h >> np.uint64(29)
    return h
def transporters(c, d):
    """all (g,m) with act(g,m,c) = d"""
    out = []; D = d.reshape(6, 5); C = c.reshape(6, 5)
    for g in range(384):
        Y = C[:, APX[g]] * ASX[g]
        if not (Y[5] == D[5]).all(): continue
        ok = np.ones(3840, bool)
        for k in range(5): ok &= (Y[BPX[:, k]] * BSX[:, k, None] == D[k]).all(1)
        out += [(g, m) for m in np.nonzero(ok)[0]]
    return out

class Face:
    def __init__(s, I, chain):
        """I sorted vertex indices, chain: extra functionals that fix the group when the barycentre is not enough"""
        s.I = I; bar = VT[I].sum(0); s.fix = [bar]
        els = transporters(bar, bar); inI = np.zeros(512, bool); inI[I] = True
        pm = [vperm(*e) for e in els]; good = [inI[p[I]].all() for p in pm]
        if not all(good):                                                      # add chain functionals, group = stabiliser of all of them
            s.fix = [bar] + chain; k = [all((act(*e, c[None])[0] == c).all() for c in chain) for e in els]
            els = [e for e, q in zip(els, k) if q]; pm = [p for p, q in zip(pm, k) if q]; assert all(inI[p[I]].all() for p in pm)
        s.els, s.pm = els, np.array(pm); s.alice = sorted({e[0] for e in els}); s.orb = s.pm.min(0)
        # labels of the block columns of the fixed functionals after each alice element
        lab = {}; s.lab = []
        for g in s.alice:
            row = []
            for y in range(5):
                col = np.concatenate([c.reshape(6, 5)[y][APX[g]] * ASX[g] for c in s.fix]); nz = np.nonzero(col)[0]; sg = 0 if not len(nz) else int(np.sign(col[nz[0]]))
                row.append((lab.setdefault(tuple(col * (sg or 1)), len(lab)), sg))
            s.lab.append(row)
        Bi, s.rank = lin_basis(I); s.pos = np.full(512, -1); s.pos[I] = np.arange(len(I))
    def canon(s, SL):
        """slack rows on I -> exact canonical rows (n x 35) and 64 bit hashes used only for ordering and lookup"""
        X = prim(SL @ VT[s.I]) .reshape(len(SL), 6, 5); best = None
        for g, row in zip(s.alice, s.lab):
            Y = X[:, :, APX[g]] * ASX[g]; H = Y[:, :5].copy(); L = np.zeros((len(SL), 5, 1), I64)
            for y, (l, sg) in enumerate(row):
                H[:, y] = H[:, y] * sg if sg else signfix(H[:, y]); L[:, y] = l
            H = np.concatenate([L, H], 2); k = mix(H); o = np.argsort(k, 1); H = np.take_along_axis(H, o[..., None], 1); k = np.take_along_axis(k, o, 1)
            h = mix(np.concatenate([mix(Y[:, 5])[:, None], k], 1)); E = np.concatenate([Y[:, 5], H.reshape(len(SL), 30)], 1)
            if best is None: best, bh = E, h
            else: lt = h < bh; best = np.where(lt[:, None], E, best); bh = np.minimum(h, bh)
        assert np.abs(best).max() < 2**31; return best.astype(np.int32), bh

def lin_basis(I):
    b = basis(U[I][None])[0]; return b, len(b)
def express(I, b):
    """integers C, D>0 with D*U[I] = C*U[I[b]], checked exactly"""
    A = U[I]; AB = A[b]; c = basis(AB.T[None])[0]; assert len(c) == len(b); Q = AB[:, c]; det = int(round(np.linalg.det(Q.astype(float))))
    adj = np.rint(np.linalg.inv(Q.astype(float)) * det).astype(I64); assert det != 0 and (Q @ adj == det * np.eye(len(b), dtype=I64)).all()
    C = A[:, c] @ adj * (1 if det > 0 else -1); assert (C @ AB == abs(det) * A).all(); return C, abs(det)
def cross(I, w, SLs):
    """w: slack of a facet g of the face I. SLs(b): slack rows on the basis b of g, for facets of g. Returns neighbours of g in I as slack rows on I"""
def simplicial_start(Tg, r):
    b = basis(U[Tg][None])[0]; assert len(b) == r; C, D = express(Tg, b); return b, prim(C.T)
def facets_direct(Tg, r, limit=None):
    """facets of the face with vertices Tg (rank r): slack rows on Tg"""
    b, S0 = simplicial_start(Tg, r); R, Z = dd(S0, b, np.setdiff1d(np.arange(len(Tg)), b), limit); return R
def rotate(F, w, Tgpos, R):
    """neighbours, inside the face F, of its facet with slack w across the facets (slack rows R on F.I[Tgpos])"""
    I = F.I; Tg = I[Tgpos]; b = basis(U[Tg][None])[0]; out = np.nonzero(w > 0)[0]; full = np.concatenate([Tgpos[b], out[:1]]); C, D = express(I, full)
    assert len(full) == F.rank; G = R[:, b] @ C[:, :-1].T; ra = G[:, out] / w[out]; k = ra.argmin(1); j = np.arange(len(k)); gn, sn = G[j, out[k]], w[out][k]
    assert np.abs(G).max() < 2**40 and w.max() < 2**20; N = prim(G * sn[:, None] - gn[:, None] * w); assert N.min() >= 0; return N

class Store:
    def __init__(s): s.h = np.empty(0, np.uint64); s.i = np.empty(0, I64); s.K = np.empty((0, 35), np.int32)
    def known(s, K, h):
        if not len(s.h): return np.zeros(len(h), bool)
        p = np.minimum(np.searchsorted(s.h, h), len(s.h) - 1); return (s.h[p] == h) & (s.K[s.i[p]] == K).all(1)
    def add(s, K, h): 
        n = len(s.K); s.K = np.concatenate([s.K, K]); H = np.concatenate([s.h, h]); J = np.concatenate([s.i, n + np.arange(len(h))]); o = np.argsort(H, kind='stable'); s.h, s.i = H[o], J[o]
G_ = {}
def uniq(N, K, h):
    _, i = np.unique(h, return_index=True); return N[i].astype(np.int32), K[i], h[i]
def work(rows):
    """all neighbours of the given facets. Facets whose double description grows beyond LIMIT are returned as hard and solved by recursion"""
    F, st = G_['F'], G_['st']; buf = [np.empty((0, len(F.I)), I64)]; hard = []
    for q in rows:
        w = G_['SL'][q].astype(I64); Tp = np.nonzero(w == 0)[0]
        try: R = facets_direct(F.I[Tp], F.rank - 1, LIMIT if len(Tp) > LIGHT else None)
        except TooBig: hard.append(q); continue
        buf.append(rotate(F, w, Tp, R))
    N = np.concatenate(buf); 
    if not len(N): return N.astype(np.int32), np.empty((0, 35), np.int32), np.empty(0, np.uint64), hard
    K, h = F.canon(N); N, K, h = uniq(N, K, h); m = ~st.known(K, h); return N[m], K[m], h[m], hard
def work2(a):
    F, st = G_['F'], G_['st']; q, js = a; w = G_['SL'][q].astype(I64); Tp = np.nonzero(w == 0)[0]; R = np.concatenate([G_['Q'][j] for j in js]) if False else G_['Q'][js].astype(I64)
    outs = []
    for c in G_['cos']: N = rotate(F, w, Tp, R[:, c]); K, h = F.canon(N); outs.append(uniq(N, K, h)); 
    N, K, h = [np.concatenate(x) for x in zip(*outs)]; _, i = np.unique(h, return_index=True); N, K, h = N[i], K[i], h[i]; m = ~st.known(K, h); return N[m], K[m], h[m], []
def run(fn, tasks, F, st, SL, **kw):
    G_.update(F=F, st=st, SL=SL, **kw)
    if len(tasks) <= 1: res = [fn(t) for t in tasks]
    else:
        with mp.get_context('fork').Pool(min(NP, len(tasks))) as p: res = p.map(fn, tasks, chunksize=1 if len(tasks) < 40 * NP else 10)
    N, K, h = [np.concatenate([r[t] for r in res]) for t in range(3)]; _, i = np.unique(h, return_index=True); return N[i], K[i], h[i], sum([r[3] for r in res], [])
P31 = 2**31 - 1
def ranks(T):
    """ranks modulo the prime 2^31-1 of a list of vertex index arrays, batched elimination"""
    if not len(T): return np.zeros(0, int)
    n = max(map(len, T)); M = np.zeros((len(T), 30, n), I64)
    for i, t in enumerate(T): M[i, :, :len(t)] = U[t].T
    m = len(T); used = np.zeros((m, 30), bool); q = np.arange(m)
    for j in range(n):
        c = (M[:, :, j] != 0) & ~used; ok = np.nonzero(c.any(1))[0]
        if not len(ok): continue
        i = c[ok].argmax(1); piv = M[ok, i, j]; inv = np.array([pow(int(x), P31 - 2, P31) for x in piv]) if (piv != 1).any() else np.ones(len(piv), I64)
        row = M[ok, i] * inv[:, None] % P31; f = M[ok][:, :, j].copy(); f[np.arange(len(ok)), i] = 0; M[ok] = (M[ok] - f[:, :, None] * row[:, None, :]) % P31; M[ok, i] = row; used[ok, i] = True
    return used.sum(1)
def work_sep(q):
    """separation rule: facet q of F lies in a processed facet. Only its facets V = q cap h that lie in more than codim(F) facets from H are looked at"""
    F, st, HS = G_['F'], G_['st'], G_['HS']; cod = 30 - F.rank; w = G_['SL'][q].astype(I64); Tp = np.nonzero(w == 0)[0]; S = F.I[Tp]; Z = HS[:, S] == 0; c = Z.sum(1)
    e = (np.empty((0, len(F.I)), np.int32), np.empty((0, 35), np.int32), np.empty(0, np.uint64))
    k = np.nonzero((c >= F.rank - 2) & (c < len(S)))[0]
    if not len(k): return (*e, [])
    _, u = np.unique(np.packbits(Z[k], 1), axis=0, return_index=True); k = k[u]; con = Z.astype(np.float32) @ Z[k].T.astype(np.float32) == c[k][None]; m2 = con.sum(0) > cod; k, con = k[m2], con[:, m2]
    k = k[[((HS[con[:, x]] == 0).all(0).sum() == c[k[x]]) for x in range(len(k))]] if len(k) else k      # the intersection of all h in H through V is V itself
    k = k[ranks([S[Z[x]] for x in k]) == F.rank - 2] if len(k) else k
    if not len(k): return (*e, [])
    N = rotate(F, w, Tp, HS[k][:, S].astype(I64)); K, h = F.canon(N); N, K, h = uniq(N, K, h); m = ~st.known(K, h); return N[m], K[m], h[m], []
def in_processed(q):
    """does the facet q of F lie in a listed facet outside H? All facets of P through it are enumerated"""
    F = G_['F']; S = F.I[G_['SL'][q] == 0]; m = 31 - F.rank
    if m > 9: return False
    b = basis(U[S][None])[0]; ext = basis(np.concatenate([U[S[b]], U])[None])[0]; add = np.array(ext[len(b):]) - len(b); assert len(b) + m == 30 == len(ext)
    C, D = express(np.arange(512), np.concatenate([S[b], add])); X = C[:, len(b):]; out = np.setdiff1d(np.arange(512), S); Y, i = np.unique(X[out], axis=0, return_index=True)
    pos = [int(np.nonzero((Y == X[a]).all(1))[0][0]) for a in add]; R, _ = dd(prim(Y.T), np.array(pos), np.setdiff1d(np.arange(len(Y)), pos))
    f = prim(R[:, pos] @ X.T); c = G_['cl'].find(canon(functionals(f)))
    if (c < 0).any(): print('UNLISTED FACET', f[c < 0][0].tolist(), flush=True)
    return bool(((c >= 0) & ~np.isin(c, G_['Hc'])).any())
def work_seed(a):
    """facets S cap S'' of S, for the images S = im[t] of one facet and the known facets S'' = rows of F, moved back to S"""
    F, SL = G_['F'], G_['SL']; r = F.rank; g, im, ps = G_['seed']; lo, hi = a; Z = SL[lo:hi] == 0; c = (Z.astype(np.float32) @ im.T.astype(np.float32)); x, t = np.nonzero((c >= r - 2) & (c < len(g))); out = []; fl = []; pos = np.full(512, -1); pos[g] = np.arange(len(g))
    for s in range(0, len(x), 2000):
        xs, ts = x[s:s + 2000], t[s:s + 2000]; T = [F.I[Z[i] & im[j]] for i, j in zip(xs, ts)]; ok = np.nonzero(ranks(T) == r - 2)[0]
        for o in ok:                                                          # ps[t] maps the image back to S
            row = np.empty(len(g), np.int32); v = np.nonzero(im[ts[o]])[0]; row[pos[ps[ts[o]][F.I[v]]]] = SL[lo + xs[o]][v]; out.append(row); fl.append(G_['fl'][lo + xs[o]])
    return (np.array(out, np.int32).reshape(len(out), len(g)), np.array(fl, bool))
def pmap(fn, tasks, **kw):
    G_.update(**kw)
    if len(tasks) <= 1: return [fn(t) for t in tasks]
    with mp.get_context('fork').Pool(min(NP, len(tasks))) as p: return p.map(fn, tasks, chunksize=1)
def work_flag(a):
    N = rotate(G_['full'], G_['wtop'], G_['F'].I, G_['SL'][a[0]:a[1]].astype(I64)); c = G_['cl'].find(canon(functionals(N))); return (c >= 0) & ~np.isin(c, G_['Hc'])
def orbits(F, SL, fl):
    K, h = F.canon(SL.astype(I64)); u, i, inv = np.unique(h, return_index=True, return_inverse=True); f = np.zeros(len(u), bool); np.logical_or.at(f, inv, fl); return SL[i], K[i], h[i], f
bank = {}
def orbit_size(F, z):                                                          # z: zero set of a facet of F, as vertex indices
    M = np.zeros((len(F.pm), 512), bool); np.put_along_axis(M, F.pm[:, z], True, 1); return len(np.unique(np.packbits(M, 1), axis=0))
def vertex_rule(F, SL, done, pend, cache=None):
    """Lemma 7 in proof.md. True if no further facet of F can exist. All images of the unprocessed facets under the group are counted"""
    I = F.I; r = F.rank; n = len(I); pos = np.full(512, -1); pos[I] = np.arange(n); PM = pos[F.pm[:, I]]; Zp = SL[pend] == 0
    rep = PM.min(0); reps = np.unique(rep); osz = np.bincount(rep, minlength=n); images = []; cnt = np.zeros(n, I64)
    inv = np.argsort(PM, 1)
    if len(pend) * len(PM) > 400000: return False                              # too many images, go on processing first
    for q, z in zip(pend, Zp):
        M = cache.get(q) if cache is not None else None
        if M is None: M = np.unique(np.packbits(z[inv], 1), axis=0)
        if cache is not None: cache[q] = M
        images.append(M); cnt += np.unpackbits(M, 1, count=n).sum(0, dtype=I64)
    A = np.concatenate(images); cov = (SL[done] == 0).any(0); cov = np.bincount(rep, cov, n) > 0; B = np.zeros(n, bool)
    for v in reps:
        if cov[v]:
            if cnt[v] < r - 2: continue
            X = A[(A[:, v >> 3] >> (7 - (v & 7))) & 1 == 1]; assert len(X) == cnt[v]
            if np.unpackbits(np.bitwise_and.reduce(X, 0), count=n).sum() != 1: continue
        B |= rep == v
    b = np.nonzero(B)[0]; G_['B'] = len(b)
    return len(b) < r - 1 or lin_basis(I[b])[1] < r - 1 or bool((SL[:, b] == 0).all(1).any())
def solve(I, chain, depth, seeds=None):
    """slack rows on I of facet representatives of the face I under F.els, all facets covered"""
    bar = VT[I].sum(0); key = (len(I), tuple(sorted(np.bincount(I & 15, minlength=16))), tuple(sorted(np.bincount(I >> 4, minlength=32))))
    for F0, S0 in bank.get(key, []):
        for e in transporters(F0.fix[0], bar):
            p = vperm(*e)
            if (np.sort(p[F0.I]) == I).all():                                   # move the solution: vertex v of F0 -> p[v]
                q = np.argsort(p[F0.I]); inv = np.argsort(p); F = Face.__new__(Face); F.I = I; F.rank = F0.rank; F.pm = p[F0.pm[:, inv]]; F.moved = True; return F, S0[:, q]
    F = Face(I, chain); st = Store(); pad = '  ' * depth; t0 = time.time()
    # start facet: greedy, a facet of I from the double description of successive smaller faces
    HS = G_.get('HS')
    if seeds is None:
        w = start(F)
        if HS is not None:                                                     # add all facets I cap h with h in H
            X = HS[:, I]; c = (X == 0).sum(1); X = np.unique(prim(X[(c >= F.rank - 1) & (c < len(I))]), axis=0); w = np.concatenate([w, X[ranks([I[x == 0] for x in X]) == F.rank - 1]])
        if G_.get('known') is not None:                                        # candidate rows from a file, each one is tested: nonnegative on I and zero set of rank F.rank-1
            X = prim(G_['known'] @ VT[I].T); assert X.min() >= 0; T = [I[x == 0] for x in X]; assert all(r == F.rank - 1 for c in pmap(ranks, [T[i:i + 2000] for i in range(0, len(T), 2000)]) for r in c); w = np.concatenate([w, X]); print('loaded', len(X), flush=True)
        K, h = F.canon(w); w, K, h = uniq(w, K, h); fl = np.zeros(len(w), bool)
    else: w, K, h, fl = orbits(F, *seeds)
    SL = w.astype(np.int32); st.add(K, h); flagged = depth > 0; triedsep = np.zeros(len(w), bool); linked = triedsep.copy(); nseed = len(w); done = np.zeros(len(w), bool); leave = []; leaveN = -1; inc = (SL == 0).sum(1); hard = inc > TRY
    print(f'{pad}[{depth}] face inc {len(I)} rank {F.rank} group {len(F.els)} t {time.time()-T0:.0f}', flush=True); lp = time.time()
    while True:
        pend = np.nonzero(~done)[0]; tot = 0
        if not len(pend): break
        if done.any() and len(pend) < 4000 and vertex_rule(F, SL, done, pend): break
        pend = pend[np.lexsort((inc[pend], hard[pend]))]
        if HS is not None and inc[pend[0]] > (LIGHT if depth == 0 else 36):
            if not flagged:
                flagged = True; nseed = len(SL); fl = np.concatenate(pmap(work_flag, [(i, min(i + 1000, len(SL))) for i in range(0, len(SL), 1000)], F=F, SL=SL)); print(f'[0] flags set, known orbits {nseed}', flush=True)
            if depth > 0 or hard[pend[0]]:
                m = pend[~fl[pend] & ~linked[pend]]; linked[m] = True
                if len(m): fl[m] = pmap(in_processed, list(m), F=F, SL=SL)
            m = pend[fl[pend] & ~triedsep[pend]]
            if len(m):
                N, K, h, hd = run(work_sep, list(m), F, st, SL); triedsep[m] = True; done[m] = True; done[hd] = False
                if len(N): st.add(K, h); SL = np.concatenate([SL, N]); inc = np.concatenate([inc, (N == 0).sum(1)]); done = np.concatenate([done, np.zeros(len(N), bool)]); hard = np.concatenate([hard, (N == 0).sum(1) > TRY]); fl = np.concatenate([fl, np.zeros(len(N), bool)]); triedsep, linked = [np.concatenate([x, np.zeros(len(N), bool)]) for x in (triedsep, linked)]
                continue
        if not hard[pend[0]]:
            li = inc[pend[0]] <= LIGHT; m = pend[~hard[pend]]; m = m[(inc[m] <= LIGHT) == li][:NP * (400 if li else 40)][::-1]
            k = max(1, min(40, len(m) // (3 * NP))) if li else 1; tasks = [m[i:i + k] for i in range(0, len(m), k)]
            if li and len(m) < 12: tasks = [m]
            N, K, h, hd = run(work, tasks, F, st, SL); done[m] = True; done[hd] = False; hard[hd] = True
        else:
            # order only: leave out a set of heavy faces that already satisfies the vertex rule and process the others first
            if len(pend) <= 300 and len(pend) * len(F.pm) <= 100000 and leaveN != len(SL):
                leaveN = len(SL); leave = []; cache = {}
                for x in pend[::-1]:
                    if vertex_rule(F, SL, np.ones(len(SL), bool), np.array(leave + [x]), cache): leave.append(x)
            q = next((x for x in pend if x not in leave), pend[0]); w = SL[q].astype(I64); g = I[w == 0]; sd = None
            if HS is not None:
                gset = np.zeros(512, bool); gset[g] = True; im, ti = np.unique(gset[F.pm[:, I]], axis=0, return_index=True)
                res = pmap(work_seed, [(i, min(i + 500, len(SL))) for i in range(0, len(SL), 500)], F=F, SL=SL, fl=fl, seed=(g, im, F.pm[ti])); sd = (np.concatenate([r[0] for r in res]), np.concatenate([r[1] for r in res]) | fl[q])
            Q, S = solve(g, chain + [prim((w @ VT[I])[None])[0]], depth + 1, sd)
            inI = np.zeros(512, bool); inI[g] = True; sub = {tuple(p[g]) for p in F.pm if inI[p[g]].all()}; pos = np.full(512, -1); pos[g] = np.arange(len(g))
            # coset representatives of the elements of Q's group that come from F's group
            cos, seen = [], set(); mults = [np.array(s_) for s_ in sub]
            for p in Q.pm:
                t_ = tuple(p[g])
                if t_ in seen: continue
                pp = np.full(512, -1); pp[g] = p[g]; cos.append(np.argsort(pos[p[g]]))
                full = {}
                for s_ in mults: sp = np.full(512, -1); sp[g] = s_; seen.add(tuple(sp[p[g]]))
            k = max(1, min(4000 // len(cos) + 1, len(S) // (3 * NP) + 1)); tasks = [(q, np.arange(i, min(i + k, len(S)))) for i in range(0, len(S), k)]
            N, K, h, _ = run(work2, tasks, F, st, SL, Q=S, cos=cos); done[q] = True
        if len(N): st.add(K, h); SL = np.concatenate([SL, N]); inc = np.concatenate([inc, (N == 0).sum(1)]); done = np.concatenate([done, np.zeros(len(N), bool)]); hard = np.concatenate([hard, (N == 0).sum(1) > TRY]); fl = np.concatenate([fl, np.zeros(len(N), bool)]); triedsep, linked = [np.concatenate([x, np.zeros(len(N), bool)]) for x in (triedsep, linked)]
        if time.time() - lp > 20: lp = time.time(); print(f'{pad}[{depth}] t {time.time()-T0:.0f} orbits {len(SL)} pending {(~done).sum()} hard {((~done) & hard).sum()}', flush=True)
    print(f'{pad}[{depth}] closed inc {len(I)} orbits {len(SL)} (known at start {nseed}) unprocessed {(~done).sum()} time {time.time()-t0:.0f}', flush=True)
    bank.setdefault(key, []).append((F, SL)); return F, SL
POOL = []
class Light:
    def __init__(s, I): s.I = I; s.rank = lin_basis(I)[1]
def start(F, depth=0):
    """slack rows of some facets of the face F. Positivity and CHSH facets that cut F in a facet, then neighbours of the smallest one"""
    if not POOL:
        gens = [(g, 0) for g in range(384) if g in GEN_A] + [(G0, m) for m in GEN_B]
        for f in G_['FN2']:                                                    # orbit of the functional under generators of the group
            seen = {tuple(f)}; new = [tuple(f)]
            while new:
                X = np.array(new); new = []
                for g, m in gens:
                    for y in map(tuple, act(g, m, X)):
                        if y not in seen: seen.add(y); new.append(y)
            POOL.append(np.array(sorted(seen)))
        POOL[:] = [np.concatenate(POOL)]; assert len(POOL[0]) == 560
    I = F.I
    if len(I) <= 40 and depth: return facets_direct(I, F.rank)[:3]
    N = POOL[0] @ VT[I].T; z = (N == 0).sum(1); o = np.argsort(z, kind='stable'); o = o[(z[o] >= F.rank - 1) & (z[o] < len(I))]
    w = next(prim(N[q][None]) for q in o if lin_basis(I[N[q] == 0])[1] == F.rank - 1)
    T = np.nonzero(w[0] == 0)[0]
    if len(T) > 34: w = np.concatenate([w, rotate(F, w[0], T, start(Light(I[T]), depth + 1))])
    return w[np.argsort((w == 0).sum(1), kind='stable')][:3]

if __name__ == '__main__':
    C, R = read_list(sys.argv[2]); SLK = prim(R[:, None] - C @ table().T); FN = functionals(SLK); cl = Classes(canon(FN)); G_['FN2'] = FN[:2]
    full = Face.__new__(Face); full.I = np.arange(512); full.rank = 30; G_.update(cl=cl, full=full)
    if len(sys.argv) > 6:
        Hc = [int(x) for x in sys.argv[6].split(',')]; start(Light(np.nonzero(SLK[0] == 0)[0])); HP = [POOL[0]]
        for c in Hc:
            if c > 1:
                seen = {tuple(FN[c])}; new = [tuple(FN[c])]
                while new:
                    X = np.array(new); new = []
                    for g, m in [(g, 0) for g in GEN_A] + [(G0, m) for m in GEN_B]:
                        for y in map(tuple, act(g, m, X)):
                            if y not in seen: seen.add(y); new.append(y)
                HP.append(np.array(sorted(seen)))
        assert 0 in Hc and 1 in Hc; G_['HS'] = (np.concatenate(HP) @ VT.T).astype(np.int16); G_['Hc'] = np.array(Hc); print('facets in H:', len(G_['HS']), flush=True)
    for idx in map(int, sys.argv[5].split(',')):
        if len(sys.argv) > 7: G_['known'] = np.loadtxt(f'{sys.argv[7]}_{idx}.known', dtype=I64)
        t0 = time.time(); w = SLK[idx]; I = np.nonzero(w == 0)[0]; G_['wtop'] = w; assert 'HS' not in G_ or idx in G_['Hc']; F, SL = solve(I, [], 0)
        nb = np.concatenate([rotate(full, w, I, SL[i:i + 5000].astype(I64)) for i in range(0, len(SL), 5000)]); c = cl.find(canon(functionals(nb)))
        zs = SL == 0; size = np.zeros(len(SL), I64); PM = F.pm; pos = np.full(512, -1); pos[I] = np.arange(len(I)); ph = np.random.default_rng(5).integers(0, 2**63, 512).astype(np.uint64)
        for i in range(len(SL)): size[i] = len(np.unique(ph[PM[:, I[zs[i]]]].sum(1)))
        np.savetxt(f'{sys.argv[4]}_{idx}.txt', np.stack([c, size], 1), '%d')
        print(f'DONE idx {idx} inc {len(I)} group {len(PM)} ridge orbits {len(SL)} ridges {size.sum()} neighbour classes {len(np.unique(c))} MISSING {(c<0).sum()} t {time.time()-t0:.0f}', flush=True)
