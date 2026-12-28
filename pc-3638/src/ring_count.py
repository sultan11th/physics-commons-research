"""Independent count of translation invariant local charges of range at most k on a ring of N sites.
Matrices act on random vectors modulo a prime. No commutator rule for words is used. usage: ring_count.py N k"""
import sys, random, itertools
import numpy as np
P = 2147483629
N, k = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(4)
st = [s for s in range(1 << N) if s & ((s >> 1) | ((s & 1) << (N-1))) == 0]
B = np.array(st); ix = -np.ones(1 << N, dtype=np.int64); ix[B] = np.arange(len(B))
def strings(n): return [s for s in range(1 << n) if s & (s >> 1) == 0]
def op(terms):
    """list of (coef, in, out, n): sum over sites of |out><in| on n sites"""
    def act(v):
        r = np.zeros_like(v)
        for c, i, o, n in terms:
            m = (1 << n) - 1
            for j in range(N):
                loc = ((B >> j) | (B << (N - j))) & m
                sel = np.nonzero(loc == i)[0]
                rot = ((o << j) | (o >> (N - j))) & ((1 << N) - 1); msk = ((m << j) | (m >> (N - j))) & ((1 << N) - 1)
                t = ix[(B[sel] & ~msk) | rot]; ok = t >= 0
                np.add.at(r, t[ok], c*v[sel[ok]] % P)
        return r % P
    return act
def H(d):
    """five-site density: diagonal a,b,g,d,e and flips x, hops h, written as matrix units on five sites"""
    T = []
    for s in strings(5):
        n = [(s >> i) & 1 for i in range(5)]
        c = d['a']*n[0] + d['b']*n[0]*n[2] + d['g']*n[0]*n[3] + d['d']*n[0]*n[4] + d['e']*n[0]*n[2]*n[4]
        if c % P: T.append((c % P, s, s, 5))
    for i, o, c in ((0, 2, d['x']), (2, 0, d['x'])): T.append((c, i, o, 3)) if c else None
    for i, o, c in ((2, 4, d['h']), (4, 2, d['h'])): T.append((c, i, o, 4)) if c else None
    return op(T)
def basis(k):
    """matrix units on k sites, all of them (an overcomplete set for the translation sums)"""
    S = strings(k)
    return [(1, i, o, k) for i in S for o in S if (i & 1) == (o & 1) and (i >> (k-1)) == (o >> (k-1))]
def rank(M):
    M = [list(map(int, r)) for r in M]; r = 0
    M = np.array(M, dtype=np.int64)
    for c in range(M.shape[1]):
        p = np.nonzero(M[r:, c])[0]
        if len(p) == 0: continue
        p = p[0] + r; M[[r, p]] = M[[p, r]]; M[r] = M[r]*pow(int(M[r, c]), -1, P) % P
        o = np.nonzero(M[:, c])[0]; o = o[o != r]
        M[o] = (M[o] - (M[o, c][:, None]*M[r][None, :]) % P) % P
        r += 1
        if r == M.shape[0]: break
    return r
E_ = basis(k); ops = [op([e]) for e in E_]
vs = [rng.integers(0, P, len(B)) for _ in range(2)]
pick = rng.choice(len(B), min(len(B), 700), replace=False)
W = np.array([np.concatenate([o(v)[pick] for v in vs]) for o in ops])
rk = rank(W); r = lambda: int(rng.integers(2, P)); z = dict(a=0, b=0, g=0, d=0, e=0, x=0, h=0)
b = r(); a = (pow(b, -1, P) - b) % P
cases = {'golden': dict(z, x=1, a=a, b=b), 'PXP': dict(z, x=1), 'c=0 generic': dict(z, x=1, a=r(), b=r()), 'c!=0': dict(z, x=1, a=r(), b=r(), g=r()),
 'd!=0': dict(z, x=1, a=r(), b=r(), g=r(), d=r(), e=r()), 'd=0,e!=0': dict(z, x=1, a=r(), b=r(), g=r(), e=r()), 'hop+flip c=0': dict(z, x=1, a=r(), b=r(), h=r()),
 'hop+flip c!=0': dict(z, x=1, a=r(), b=r(), g=r(), h=r()), 'hop, c!=0': dict(z, a=r(), b=r(), g=r(), h=r()), 'row 5': dict(z, a=r(), b=r(), h=r())}
print('N', N, 'dim', len(B), 'range', k, 'independent densities', rk, flush=True)
for name, d in cases.items():
    h = H(d); hv = [h(v) for v in vs]
    C = np.array([np.concatenate([((h(o(v)) - o(w)) % P)[pick] for v, w in zip(vs, hv)]) for o in ops])
    print('  %-16s charges of range at most %d including the identity: %d' % (name, k, rk - rank(C)), flush=True)
