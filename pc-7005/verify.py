#!/usr/bin/env python3
"""Checker for: the soft-limit bootstrap of the de Sitter n-site chain symbol has a one-dimensional solution space.
Standard library and numpy. Run: python3 -I verify.py   (from inside this folder)
Notation follows proof.md. A letter is a pair (p,q) with p<q. A word is a tuple of letters.
An element of the free algebra T is a dict word -> integer. All arithmetic is exact, except that the ranks of Claim 5
are computed modulo a prime (a rank modulo a prime is at most the rational rank, so those dimensions are upper bounds)."""
import itertools, random, sys, time
from fractions import Fraction as Fr
from functools import lru_cache
import numpy as np

T0 = time.time()
RESULTS = {}
def report(k, ok, text):
    RESULTS[k] = RESULTS.get(k, True) and bool(ok)
    print("  check for claim %d: %s  %s  [%.0f s]" % (k, "ok" if ok else "NOT OK", text, time.time() - T0), flush=True)

# ---------------------------------------------------------------- basic data
def L_(a, b): return (a, b) if a < b else (b, a)
def letters(N): return [(p, q) for p in range(N) for q in range(p + 1, N)]
def good(l): return l[0] % 2 == 0 and l[1] % 2 == 1          # first-entry letters (both boundary energies with plus sign)
def node(x): return (x + 1) // 2
def add(d, w, c):
    v = d.get(w, 0) + c
    if v: d[w] = v
    else: d.pop(w, None)

# ---------------------------------------------------------------- PART A. certificates for the upper bound
# A certificate is a list of (coefficient, item). Items (each lies in the space N of proof.md):
#   ('rel', u, l, m, v)       u [l,m] v,                    l and m disjoint letters
#   ('rel3', u, a, b, c, v)   u [t_ab, t_ac + t_bc] v,      a, b, c distinct points
#   ('bad', w)                a word whose first letter is bad
#   ('soft', i, gens)         a product of generators of C_i, a generator is a tuple of one or two letters
def expand(item, n):
    """Validate an item from its definition and expand it in the free algebra."""
    d = {}; k = item[0]
    inrange = lambda w: all(0 <= l[0] < l[1] <= 2 * n - 1 for l in w)
    if k == 'rel':
        _, u, l, m, v = item
        assert len({*l, *m}) == 4 and inrange(u + (l, m) + v)
        add(d, u + (l, m) + v, 1); add(d, u + (m, l) + v, -1)
    elif k == 'rel3':
        _, u, a, b, c, v = item
        assert len({a, b, c}) == 3 and inrange(u + (L_(a, b), L_(a, c), L_(b, c)) + v)
        for y in (L_(a, c), L_(b, c)):
            add(d, u + (L_(a, b), y) + v, 1); add(d, u + (y, L_(a, b)) + v, -1)
    elif k == 'bad':
        assert inrange(item[1]) and not good(item[1][0]); add(d, item[1], 1)
    elif k == 'soft':
        _, i, gens = item
        assert 1 <= i <= n - 1
        o, e = 2 * i - 1, 2 * i
        for g in gens:
            assert inrange(g)
            if len(g) == 1: assert g[0] == (o, e) or not ({o, e} & set(g[0]))
            else:
                assert len(g) == 2
                (x,), (y,) = set(g[0]) - {o}, set(g[1]) - {e}
                assert x == y and x not in (o, e) and o in g[0] and e in g[1]
        for w in itertools.product(*gens): add(d, w, 1)
    else: raise AssertionError
    return d

def check_certificate(w, c, cert, n):
    """Exact identity in the free algebra: w = c * path word + sum of items."""
    d = {}
    add(d, tuple(w), 1)
    if c: add(d, tuple((2 * k, 2 * k + 1) for k in range(n)), -c)
    for a, item in cert:
        for x, y in expand(item, n).items(): add(d, x, -a * y)
    return not d

def tail(cert, v):
    out = []
    for a, it in cert:
        if it[0] in ('rel', 'rel3'): it = it[:-1] + (it[-1] + v,)
        elif it[0] == 'bad': it = ('bad', it[1] + v)
        else: it = ('soft', it[1], it[2] + tuple((l,) for l in v))
        out.append((a, it))
    return out
def scale(cert, s): return [(a * s, it) for a, it in cert]

def move_front(w, pred):
    """Commute all letters with pred to the front (they must be disjoint from the ones they pass)."""
    w = list(w); cert = []; k = 0
    for j in range(len(w)):
        if pred(w[j]):
            for s in range(j, k, -1):
                cert.append((1, ('rel', tuple(w[:s - 1]), w[s - 1], w[s], tuple(w[s + 1:]))))
                w[s - 1], w[s] = w[s], w[s - 1]
            k += 1
    return tuple(w), cert

def swap3(u, a, b, d, v):
    """u t_ab t_da v = u t_da t_ab v + u t_da t_db v - u t_db t_da v + certificate."""
    x, f, g = L_(a, b), L_(a, d), L_(b, d)
    # [t_da, t_ab + t_db] = f x + f g - x f - g f, hence x f = f x + f g - g f - relation
    return [(1, u + (f, x) + v), (1, u + (f, g) + v), (-1, u + (g, f) + v)], [(-1, ('rel3', u, a, d, b, v))]

def dead(w, r):
    """Fact D. w has all points in a set whose extreme point is r (type R minimum or type L maximum) and uses r."""
    k = next(j for j, l in enumerate(w) if r in l)
    if k == 0: return [(1, ('bad', w))]
    x, y, u, v = w[k - 1], w[k], w[:k - 1], w[k + 1:]
    if not set(x) & set(y): return [(1, ('rel', u, x, y, v))] + dead(u + (y, x) + v, r)
    a = (set(x) & set(y)).pop(); b = (set(x) - {a}).pop()
    terms, cert = swap3(u, a, b, r, v)
    for s, t in terms: cert = cert + scale(dead(t, r), s)
    return cert

def double(wK, i, deadpt, rest):
    """wK rest lies in N, where the letters of rest avoid node i or are doubled there, and deadpt is the dead point of node i in wK.
    rest is a tuple of generators."""
    live = 4 * i - 1 - deadpt
    restw = [tuple(g) for g in rest]
    if any(deadpt in l for l in wK):
        c = dead(wK, deadpt); out = []
        for v in itertools.product(*restw): out += tail(c, v)
        return out
    gens = []
    for l in wK:
        if live in l:
            o = l[0] + l[1] - live
            gens.append((L_(o, 2 * i - 1), L_(o, 2 * i)))
        else: gens.append((l,))
    cert = [(1, ('soft', i, tuple(gens) + tuple(restw)))]
    for x in itertools.product(*gens):
        if x != wK:
            c = dead(x, deadpt)
            for v in itertools.product(*restw): cert += scale(tail(c, v), -1)
    return cert

def components(w, g0, g1):
    comp = {g: g for g in range(g0, g1 + 1)}
    for l in w:
        a, b = comp[node(l[0])], comp[node(l[1])]
        if a != b:
            for g in comp:
                if comp[g] == b: comp[g] = a
    return comp

def reduce_word(w, a, b):
    """w: word on the chain with points a..b (a even, b odd), length at most the number of sites m.
    Returns (c, cert) with w = c * path + cert."""
    m = (b - a + 1) // 2; g0, g1 = node(a), node(b)
    if m == 1 and len(w) == 1: return 1, []
    if len(w) == 0 and m == 0: return 1, []
    comp = components(w, g0, g1)
    K = lambda g, cp: [h for h in cp if cp[h] == cp[g]]
    if len(set(comp.values())) > 1:                                     # Step 1
        for rep in sorted(set(comp.values())):
            k = K(rep, comp)
            if g0 not in k and k != [g1]: i, pt = min(k), 2 * min(k) - 1; break
            if g1 not in k and k != [g0]: i, pt = max(k), 2 * max(k); break
        ks = set(k)
        w2, cert = move_front(w, lambda l: node(l[0]) in ks)
        q = sum(node(l[0]) in ks for l in w)
        return 0, cert + double(w2[:q], i, pt, [(l,) for l in w2[q:]])
    # spanning tree. Position of the letter that first joins the end nodes
    pos = next(j for j in range(len(w)) if (lambda cp: cp[g0] == cp[g1])(components(w[:j + 1], g0, g1)))
    if pos < len(w) - 1:                                                # Step 2
        x, f, u, v = w[pos], w[pos + 1], w[:pos], w[pos + 2:]
        if not set(x) & set(f):
            c, cert = reduce_word(u + (f, x) + v, a, b)
            return c, [(1, ('rel', u, x, f, v))] + cert
        p = (set(x) & set(f)).pop(); q = (set(x) - {p}).pop(); d = (set(f) - {p}).pop()
        terms, cert = swap3(u, p, q, d, v); c = 0
        for s, t in terms:
            c1, e1 = reduce_word(t, a, b); c += s * c1; cert = cert + scale(e1, s)
        return c, cert
    last = w[-1]; comp = components(w[:-1], g0, g1)                     # Step 3
    k, k2 = K(g0, comp), K(g1, comp); j, i = max(k), min(k2); ks = set(k)
    w2, cert = move_front(w[:-1], lambda l: node(l[0]) in ks); cert = tail(cert, (last,))
    q = sum(node(l[0]) in ks for l in w[:-1]); wK, wK2 = w2[:q], w2[q:]
    swapped = lambda t: tail(move_front(wK + wK2, lambda l: node(l[0]) not in ks)[1], t)
    ends = {node(last[0]): last[0], node(last[1]): last[1]}
    if i != g1 and i not in ends:
        return 0, cert + swapped((last,)) + double(wK2, i, 2 * i - 1, [(l,) for l in wK + (last,)])
    if j != g0 and j not in ends:
        return 0, cert + double(wK, j, 2 * j, [(l,) for l in wK2 + (last,)])
    pj, pi = ends[j], ends[i]; sign = 1
    wi, wj = (2 * i - 1, 2 * j) if i < j else (2 * i - 1, 2 * j)        # wanted lifts in both cases c and d
    if pi != wi:
        g = (L_(pj, 2 * i - 1), L_(pj, 2 * i))
        cert = cert + scale(swapped((g[0],)) + swapped((g[1],)) + double(wK2, i, 2 * i - 1, [(l,) for l in wK] + [g]), sign)
        sign = -sign; pi = wi
    if pj != wj:
        g = (L_(pi, 2 * j - 1), L_(pi, 2 * j))
        cert = cert + scale(double(wK, j, 2 * j, [(l,) for l in wK2] + [g]), sign)
        sign = -sign; pj = wj
    t = L_(pi, pj)
    if j != g0 and any(2 * j in l for l in wK): return 0, cert + scale(tail(dead(wK, 2 * j), wK2 + (t,)), sign)
    if i != g1 and any(2 * i - 1 in l for l in wK2):
        return 0, cert + scale(swapped((t,)) + tail(dead(wK2, 2 * i - 1), wK + (t,)), sign)
    if i < j:                                                           # case c, t is bad and commutes to the front
        w3, e = move_front(wK + wK2 + (t,), lambda l: l == t)
        return 0, cert + scale(e + [(1, ('bad', w3))], sign)
    c1, e1 = reduce_word(wK, a, 2 * j - 1) if j > g0 else (1, [])       # case d
    c2, e2 = reduce_word(wK2, 2 * i, b) if i < g1 else (1, [])
    cert = cert + scale(tail(e1, wK2 + (t,)), sign)
    pK = tuple((x, x + 1) for x in range(a, 2 * j - 1, 2)); pK2 = tuple((x, x + 1) for x in range(2 * i, b, 2))
    if c1:
        e = move_front(pK + wK2, lambda l: l[0] >= 2 * i)[1]
        cert = cert + scale(tail(e, (t,)) + tail(e2, pK + (t,)), sign * c1)
    if c1 * c2:
        cert = cert + scale(sort_commuting(pK2 + pK + (t,)), sign * c1 * c2)
    return sign * c1 * c2, cert

def sort_commuting(w):
    w = list(w); cert = []
    for _ in w:
        for s in range(len(w) - 1):
            if w[s] > w[s + 1]:
                cert.append((1, ('rel', tuple(w[:s]), w[s], w[s + 1], tuple(w[s + 2:])))); w[s], w[s + 1] = w[s + 1], w[s]
    return cert

# ---------------------------------------------------------------- PART B. the explicit element F_n
def bracket(s, i, odd=True):
    m = len(s); x, y = s[i], s[i + 1]; u = s[i - 1] if i else None; v = s[i + 2] if i + 2 < m else None
    if i % 2 == 0: br = [(x, y, 1), (u, v, 1), (u, y, -1), (x, v, -1)]
    else: br = [(u, x, -1), (y, v, -1), (u, y, 1), (x, v, 1)] if odd else []
    return [((p, q), e) for p, q, e in br if p is not None and q is not None]
@lru_cache(None)
def F(s, odd=True):
    if not s: return {(): 1}
    r = {}
    for i in range(len(s) - 1):
        for w, c in F(s[:i] + s[i + 2:], odd).items():
            for l, e in bracket(s, i, odd): add(r, w + (l,), c * e)
    return r

def os2(a, b, out, c):
    """Add c * omega_a ^ omega_b to out in the basis omega_ij ^ omega_kl with j<l of the Orlik-Solomon algebra."""
    if a == b: return
    if a[1] > b[1]: a, b, c = b, a, -c
    if a[1] < b[1]: add(out, (a, b), c); return
    l = a[1]; i, j = a[0], b[0]
    if i > j: i, j, c = j, i, -c
    # Arnold relation for i<j<l: w_il w_jl = w_ij w_jl - w_ij w_il
    add(out, ((i, j), (j, l)), c); add(out, ((i, j), (i, l)), -c)

def integrable(f, n, slice_):
    """Exact integrability at every pair of neighbouring slots. slice_=True: affine slice z_0=0, z_{2n-1}=1, words without the
    constant letter, forms omega_l - omega_const (pullback of the slice forms). slice_=False: all 2n points free."""
    C = (0, 2 * n - 1)
    for k in range(n - 1):
        r = {}
        for w, c in f.items():
            d = r.setdefault((w[:k], w[k + 2:]), {})
            os2(w[k], w[k + 1], d, c)
            if slice_: os2(w[k], C, d, -c); os2(C, w[k + 1], d, -c)
        if any(r.values()): return False
    return True
def soft_ok(f, i):
    r = {}; m = lambda x: 2 * i - 1 if x == 2 * i else x
    for w, c in f.items(): add(r, tuple((m(p), m(q)) for p, q in w), c)   # the letter (2i-1,2i) becomes a formal symbol
    return not r
def physical(X, Y):
    """Symbol of the chain wavefunction from the recursion (4.2) with the shifted arguments (4.3) of arXiv:2605.06542.
    X, Y: lists of linear forms (tuples of fractions in X_1..X_n,Y_1..Y_{n-1}). Letters are linear forms. One site: the letter X_1."""
    n = len(X); zero = (Fr(0),) * len(X[0])
    lin = lambda *t: tuple(sum((c * v[k] for c, v in t), Fr(0)) for k in range(len(zero)))
    if n == 1: return {(X[0],): 1}
    y = [zero] + list(Y) + [zero]; out = {}; h = Fr(1, 2)
    def put(sign, A, C, num, den):
        for w, c in physical(tuple(A), tuple(C)).items():
            for l in num: add(out, w + (l,), sign * c)
            for l in den: add(out, w + (l,), -sign * c)
    for i in range(n):                                                   # site i+1, left energy y[i], right energy y[i+1]
        pp, pm, mp, mm = [lin((1, X[i]), (a, y[i]), (b, y[i + 1])) for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
        left = lambda: (list(X[:i - 1]) + [lin((1, X[i - 1]), (1, X[i]))] + list(X[i + 1:]), list(Y[:i - 1]) + list(Y[i:]))
        right = lambda: (list(X[:i]) + [lin((1, X[i]), (1, X[i + 1]))] + list(X[i + 2:]), list(Y[:i]) + list(Y[i + 1:]))
        if i == 0:
            put(1, [lin((1, X[1]), (1, Y[0]))] + list(X[2:]), Y[1:], [pm], [pp]); put(-1, *right(), [pm], [pp])
        elif i == n - 1:
            put(1, list(X[:-2]) + [lin((1, X[-2]), (1, Y[-1]))], Y[:-1], [mp], [pp]); put(-1, *left(), [mp], [pp])
        else:
            A = list(X[:i - 1]) + [lin((1, X[i - 1]), (h, pm)), lin((1, X[i + 1]), (h, mp))] + list(X[i + 2:])
            put(1, A, list(Y[:i - 1]) + [lin((-h, mm))] + list(Y[i + 1:]), [pm, mp], [pp, mm])
            put(-1, *right(), [pm], [pp]); put(-1, *left(), [mp], [pp])
    return out
def physical_letters(n):
    """The z-letters as linear forms in X_1..X_n,Y_1..Y_{n-1} (after multiplication by X), and the starting data."""
    dim = 2 * n - 1; unit = lambda k: tuple(Fr(int(j == k)) for j in range(dim))
    X = tuple(unit(k) for k in range(n)); Y = tuple(unit(n + k) for k in range(n - 1)); z = [(Fr(0),) * dim]
    for i in range(1, n + 1):
        S = tuple(Fr(int(j < i)) for j in range(dim))
        z += [S] if i == n else [tuple(a + b for a, b in zip(S, Y[i - 1])), tuple(a - b for a, b in zip(S, Y[i - 1]))]
    return X, Y, {(p, q): tuple(b - a for a, b in zip(z[p], z[q])) for p, q in letters(2 * n)}
def crossing(a, b): return a[0] < b[0] < a[1] < b[1] or b[0] < a[0] < b[1] < a[1]

# ---------------------------------------------------------------- PART C. independent linear algebra on words (no braid algebra)
PR = 2147483629
def rref(M):
    M = M % PR; piv = []; r = 0
    for c in range(M.shape[1]):
        nz = np.nonzero(M[r:, c])[0]
        if not len(nz): continue
        k = r + nz[0]
        if k != r: M[[r, k]] = M[[k, r]]
        M[r] = M[r] * pow(int(M[r, c]), PR - 2, PR) % PR
        idx = np.nonzero(M[:, c])[0]; idx = idx[idx != r]
        M[idx] = (M[idx] - M[idx, c][:, None] * M[r][None, :]) % PR
        piv.append(c); r += 1
        if r == M.shape[0]: break
    return M[:r], piv
def nullspace(M, cols):
    if M.shape[0] == 0: return np.eye(cols, dtype=np.int64)
    R, piv = rref(M); free = [c for c in range(cols) if c not in set(piv)]
    B = np.zeros((len(free), cols), dtype=np.int64)
    for k, c in enumerate(free):
        B[k, c] = 1; B[k, piv] = (-R[:, c]) % PR
    return B
def tables(n, W):
    """Dimensions at each weight: (i)+(ii), then +(iii), then (i)+(ii)+(iv), (i)-(iv), and without one soft limit."""
    C = (0, 2 * n - 1); L = [l for l in letters(2 * n) if l != C]; nl = len(L); ix = {l: k for k, l in enumerate(L)}
    form = {}; keys = {}
    for a in L:
        for b in L:
            d = {}; os2(a, b, d, 1); os2(a, C, d, -1); os2(C, b, d, -1); form[a, b] = d
            for k in d: keys.setdefault(k, len(keys))
    prev = np.ones((1, 1), dtype=np.int64); full = prev; pd = 1; out = []
    for w in range(1, W + 1):
        if w == 1:
            B = np.array([[int(L[k] == l) for k in range(nl)] for l in L if good(l)], dtype=np.int64)
        else:
            # B_prev[e, e'*nl+a]. unknown x[e,b]. one equation for each (e', basis 2-form)
            E = np.zeros((pd * len(keys), dimw * nl), dtype=np.int64)
            for e in range(dimw):
                for col in np.nonzero(Bp[e])[0]:
                    e1, a = divmod(int(col), nl); v = int(Bp[e, col])
                    for b in range(nl):
                        for k, c in form[L[a], L[b]].items():
                            r = e1 * len(keys) + keys[k]; E[r, e * nl + b] = (E[r, e * nl + b] + c * v) % PR
            B = nullspace(E[np.any(E, axis=1)], dimw * nl)
        dimp = 1 if w == 1 else dimw
        new = np.zeros((B.shape[0], nl ** w), dtype=np.int64)            # expand in words
        for e in range(dimp):
            for b in range(nl):
                c = B[:, e * nl + b]
                if c.any(): new[:, b::nl] = (new[:, b::nl] + c[:, None] * full[e][None, :] % PR) % PR
        pd, dimw, Bp, full = dimp, B.shape[0], B, new
        words = list(itertools.product(range(nl), repeat=w))
        refl = [ix[(2 * n - 1 - l[1], 2 * n - 1 - l[0])] for l in L]
        def index(t):
            r = 0
            for x in t: r = r * nl + x
            return r
        flip = np.array([index([refl[x] for x in t]) for t in words])
        cond_flip = (full - full[:, flip]) % PR
        conds = []
        for i in range(1, n):
            mm = lambda x: 2 * i - 1 if x == 2 * i else x
            cl = [(mm(p), mm(q)) for p, q in L]; img = {}; tgt = [img.setdefault(tuple(cl[x] for x in t), len(img)) for t in words]
            S = np.zeros((full.shape[0], len(img)), dtype=np.int64)
            for col, t in enumerate(tgt): S[:, t] = (S[:, t] + full[:, col]) % PR
            conds.append(S)
        def dim(cs):
            M = np.concatenate(cs, axis=1).T; M = M[np.any(M, axis=1)]
            return dimw - (len(rref(M)[1]) if len(M) else 0)
        out.append((dimw, dim([cond_flip]), dim(conds), dim(conds + [cond_flip]), dim(conds[1:]) if n > 2 else dimw))
    return out

P31 = 2**31 - 1
def eliminate(rows):
    """Sparse elimination. rows: iterable of dict column -> value. Returns pivots dict column -> row (pivot = largest column)."""
    piv = {}
    for r in sorted(rows, key=len):
        r = {k: v % P31 for k, v in r.items() if v % P31}
        while r:
            c = max(r); q = piv.get(c)
            if q is None:
                s = pow(r[c], P31 - 2, P31); piv[c] = {k: v * s % P31 for k, v in r.items()}; break
            f = r[c]
            for k, v in q.items():
                x = (r.get(k, 0) - f * v) % P31
                if x: r[k] = x
                else: r.pop(k, None)
    return piv

def words_table(n):
    """Second program for the dimensions, without words of full length, so that n=4 is fast. Integrability of the last two slots is
    imposed through the coefficients of dz_i ^ dz_j at random points (z_0=0, z_{2n-1}=1). The number of conditions found is
    compared with the known number of independent products. Ranks are modulo 2^31-1. A smaller rank can only enlarge the space, so
    the dimensions are upper bounds for the rational ones."""
    N = 2 * n; rnd = random.Random(11 * n)
    L = [(p, q) for p in range(N) for q in range(p + 1, N) if (p, q) != (0, N - 1)]; nl = len(L); ix = {l: k for k, l in enumerate(L)}
    # wedge data: for letters a<b the vector of all dz_i^dz_j coefficients at random points
    # expected number of independent products: second Betti number of the space, the t^2 coefficient of prod_{k=2}^{2n-1} (1+kt)
    ks = range(2, N); want = (sum(ks) ** 2 - sum(k * k for k in ks)) // 2
    npts = want // ((N - 2) * (N - 3) // 2) + 6; pts = [[0] + [rnd.randrange(2, P31) for _ in range(N - 2)] + [1] for _ in range(npts)]
    wedge = {}
    for a in range(nl):
        for b in range(nl):
            d = {}
            for t, z in enumerate(pts):
                c = pow((z[L[a][1]] - z[L[a][0]]) * (z[L[b][1]] - z[L[b][0]]) % P31, P31 - 2, P31)
                for i, si in ((L[a][1], 1), (L[a][0], -1)):
                    for j, sj in ((L[b][1], 1), (L[b][0], -1)):
                        if i == j or i in (0, N - 1) or j in (0, N - 1): continue
                        k = (t, min(i, j), max(i, j)); d[k] = (d.get(k, 0) + si * sj * (1 if i < j else -1) * c) % P31
            wedge[a, b] = {k: v for k, v in d.items() if v}
    # replace the point evaluations by coordinates in their row space (same kernel, fewer equations)
    cols = {}
    for ab, d in wedge.items():
        for k, v in d.items(): cols.setdefault(k, {})[ab[0] * nl + ab[1]] = v
    basis = eliminate(cols.values()); wed = {}
    assert len(basis) == want, "the sample points do not see all conditions"
    for c in sorted(basis):                                             # reduced echelon form, which is sparser
        r = basis[c]
        for k in [k for k in r if k != c and k in basis]:
            f = r[k]
            for j, v in basis[k].items():
                x = (r.get(j, 0) - f * v) % P31
                if x: r[j] = x
                else: r.pop(j, None)
    for m, row in enumerate(basis.values()):
        for ab, v in row.items(): wed.setdefault(divmod(ab, nl), []).append((m, v))
    print("   n=%d: %d letters, %d independent conditions on pairs, %d integrable pairs" % (n, nl, len(basis), nl * nl - len(basis)), flush=True)
    refl = [ix[(N - 1 - q, N - 1 - p)] for p, q in L]
    merged = []
    for i in range(1, n):
        m = lambda x: 2 * i - 1 if x == 2 * i else x
        names = {}; merged.append([names.setdefault((m(p), m(q)), len(names)) for p, q in L])
    res = []; B = None; dim = 1; flip = [{0: 1}]; Q = [[{0: 1}] for _ in range(1, n)]
    for w in range(1, n + 1):
        if w == 1: new = [{k: 1} for k, l in enumerate(L) if l[0] % 2 == 0 and l[1] % 2 == 1]
        else:
            eq = {}
            for e, row in enumerate(B):
                for ca, v in row.items():
                    e1, a = divmod(ca, nl)
                    for b in range(nl):
                        for m, c in wed.get((a, b), ()):
                            r = eq.setdefault((e1, m), {}); k = e * nl + b; r[k] = (r.get(k, 0) + c * v) % P31
            piv = eliminate(eq.values()); free = [c for c in range(dim * nl) if c not in piv]
            # kernel by substitution in increasing order of the pivot column
            sol = {c: {c: 1} for c in free}
            for c in sorted(piv):
                s = {}
                for k, v in piv[c].items():
                    if k != c:
                        for f, x in sol[k].items(): s[f] = (s.get(f, 0) - v * x) % P31
                sol[c] = {f: x for f, x in s.items() if x}
            ker = {f: {} for f in free}
            for c, s in sol.items():
                for f, x in s.items(): ker[f][c] = x
            new = [ker[f] for f in free]
        # free column of each basis vector gives coordinates in the basis
        coord = {(k if w > 1 else next(iter(new[k]))): j for j, k in enumerate(free)} if w > 1 else {next(iter(r)): j for j, r in enumerate(new)}
        nf = []
        for row in new:                                                 # reversal in the new basis
            s = {}
            for cb, v in row.items():
                e, b = divmod(cb, nl)
                for e2, x in flip[e].items():
                    j = coord.get(e2 * nl + refl[b])
                    if j is not None: s[j] = (s.get(j, 0) + v * x) % P31
            nf.append(s)
        conds = []
        for i in range(n - 1):                                          # soft limit: image of each basis vector, then compressed
            rows = []; nm = max(merged[i]) + 1
            for row in new:
                s = {}
                for cb, v in row.items():
                    e, b = divmod(cb, nl)
                    for q, x in Q[i][e].items():
                        k = q * nm + merged[i][b]; s[k] = (s.get(k, 0) + v * x) % P31
                rows.append({k: x for k, x in s.items() if x})
            tr = {}
            for e, r in enumerate(rows):
                for k, x in r.items(): tr.setdefault(k, {})[e] = x
            comp = list(eliminate(tr.values()).values())                # independent linear conditions on the coefficients
            Qi = [{} for _ in new]
            for m, r in enumerate(comp):
                for e, x in r.items(): Qi[e][m] = x
            Q[i] = Qi; conds.append(comp)
        fl = {}
        for e, r in enumerate(nf):
            for j, x in r.items(): fl.setdefault(j, {})[e] = x
        for e in range(len(new)):
            r = fl.setdefault(e, {}); r[e] = (r.get(e, 0) - 1) % P31
        fl = list(fl.values()); d = len(new); D = lambda c: d - len(eliminate(c)); soft = [r for c in conds for r in c]
        print("   n=%d weight %d: (i)+(ii) %d, (i)-(iii) %d, (i)+(ii)+(iv) %d, (i)-(iv) %d, without the limit Y_1 -> 0: %d   [%.0f s]" % (
            n, w, d, D(fl), D(soft), D(soft + fl), D([r for c in conds[1:] for r in c]), time.time() - T0), flush=True)
        res.append((d, D(fl), D(soft), D(soft + fl), D([r for c in conds[1:] for r in c])))
        B, dim, flip = new, d, nf
    return res

# ================================================================ run
def full4(part, parts):
    """Optional long run: exact certificates for all 28^4 words of weight 4 at n=4 (python3 -I verify.py full4 PART PARTS)."""
    fn = F(tuple(range(8))); ok = True; cnt = nz = 0
    for k, w in enumerate(itertools.product(letters(8), repeat=4)):
        if k % parts != part: continue
        c, cert = reduce_word(w, 0, 7); cnt += 1; nz += c != 0
        ok &= check_certificate(w, c, cert, 4) and c == fn.get(w, 0)
    print("n=4 part %d of %d: %d words, %d nonzero multiples, all certificates exact and equal to F_4: %s" % (part, parts, cnt, nz, ok))
def big(n):
    """Optional long run: all conditions on F_n in exact integer arithmetic (python3 -I verify.py element N)."""
    full = F(tuple(range(2 * n))); C = (0, 2 * n - 1); f = {w: c for w, c in full.items() if C not in w}
    R = lambda l: (2 * n - 1 - l[1], 2 * n - 1 - l[0])
    res = [("integrable", integrable(f, n, True)), ("first entry", all(good(w[0]) for w in f)), ("soft limits", all(soft_ok(f, i) for i in range(1, n))),
           ("path coefficient 1", f.get(tuple((2 * k, 2 * k + 1) for k in range(n))) == 1),
           ("reversal", all(f.get(tuple(map(R, w)), 0) == c for w, c in f.items())),
           ("neighbours compatible", not any(crossing(a, b) for w in f for a, b in zip(w, w[1:]))),
           ("no letter -2Y_i/X", not any(l[0] % 2 == 1 and l[1] == l[0] + 1 for w in f for l in w))]
    print("n=%d: F_n has %d words. %s" % (n, len(f), ", ".join("%s: %s" % r for r in res)))
def main():
    if len(sys.argv) == 3 and sys.argv[1] == "element": return big(int(sys.argv[2]))
    if len(sys.argv) == 3 and sys.argv[1] == "words": return words_table(int(sys.argv[2])) and None
    if len(sys.argv) == 4 and sys.argv[1] == "full4": return full4(int(sys.argv[2]), int(sys.argv[3]))
    rnd = random.Random(7005)
    # ---- Claim 1 and 2
    neg = 0
    for n in (2, 3):
        ok = True; cnt = nz = 0; fn = F(tuple(range(2 * n)))
        for w in itertools.product(letters(2 * n), repeat=n):
            c, cert = reduce_word(w, 0, 2 * n - 1)
            ok &= check_certificate(w, c, cert, n) and c == fn.get(w, 0); cnt += 1; nz += c != 0
            if cert and neg < 50:                                        # negative control: damaged certificates must fail
                neg += 1; bad = [(cert[0][0] + 1, cert[0][1])] + cert[1:]
                ok &= not check_certificate(w, c, bad, n) and not check_certificate(w, c + 1, cert, n)
        report(1, ok, "n=%d: all %d words of weight n are integer multiples of the path word modulo N (exact certificates), %d multiples nonzero, equal to F_n" % (n, cnt, nz))
    def tree_word(n):
        while True:
            w = []; comp = list(range(n + 1))
            while len(w) < n:
                l = rnd.choice(LL[n]); a, b = comp[node(l[0])], comp[node(l[1])]
                if a != b: comp = [a if x == b else x for x in comp]; w.append(l)
            return tuple(w)
    LL = {n: letters(2 * n) for n in range(2, 8)}
    for n, N1 in ((4, 3000), (5, 600), (6, 60)):
        ok = True; nz = 0; fn = F(tuple(range(2 * n))) if n < 6 else None
        sup = sorted(fn) if fn else None
        for t in range(N1):
            w = tree_word(n) if t % 3 else (rnd.choice(sup) if sup else tuple(rnd.sample([(2 * k, 2 * k + 1) for k in range(n)], n)))
            if t % 3 == 2: w = tuple(rnd.choice(LL[n]) for _ in range(n))
            c, cert = reduce_word(w, 0, 2 * n - 1); nz += c != 0
            ok &= check_certificate(w, c, cert, n) and (fn is None or c == fn.get(w, 0))
        report(1, ok, "n=%d: %d random words (tree words, uniform words, support of F_n), exact certificates, %d nonzero multiples%s" % (n, N1, nz, ", equal to F_n" if fn else ""))
    ok = True; cnt = 0
    for n in (2, 3, 4):
        for w0 in range(0, n):
            for w in itertools.product(letters(2 * n), repeat=w0):
                c, cert = reduce_word(w, 0, 2 * n - 1); cnt += 1; ok &= c == 0 and check_certificate(w, c, cert, n)
    report(2, ok, "all %d words of weight below n lie in N, n=2,3,4 (exact certificates), so the space is zero there" % cnt)
    # ---- Claim 3: the element F_n
    def e(p, x, y, q): return [(x, y, 1), (p, q, 1), (p, y, -1), (x, q, -1)]
    def r(p, x, y, q): return [(p, x, 1), (y, q, 1), (p, y, -1), (x, q, -1)]
    def wedge(A, B, s, out, drop):
        for a, b, c in A:
            for g, h, d in B:
                if not {a, b, g, h} & drop: os2(L_(a, b), L_(g, h), out, s * c * d)
    ok = True; u, v = 0, 5
    for drop in (set(), {u}, {v}, {u, v}):
        d = {}; wedge(e(u, 3, 4, v), e(u, 1, 2, 3), 1, d, drop); wedge(e(u, 1, 2, v), e(2, 3, 4, v), 1, d, drop); wedge(e(u, 1, 4, v), r(1, 2, 3, 4), -1, d, drop); ok &= not d
        d = {}; wedge(e(u, 3, 4, v), e(u, 1, 2, 3), 1, d, drop); wedge(e(u, 1, 2, v), e(2, 3, 4, v), 1, d, drop); wedge(e(u, 1, 4, v), r(1, 2, 3, 4), 1, d, drop); ok &= bool(d)
    d = {}; wedge(r(u, 3, 4, v), r(u, 1, 2, 3), 1, d, set()); wedge(r(u, 1, 2, v), r(2, 3, 4, v), 1, d, set()); wedge(r(u, 1, 4, v), e(1, 2, 3, 4), -1, d, set()); ok &= not d
    report(3, ok, "local identities (E) in all four boundary cases and (O) hold in the Orlik-Solomon algebra, a flipped sign fails")
    red = {}
    for n in range(2, 6):
        full = F(tuple(range(2 * n))); C = (0, 2 * n - 1); f = red[n] = {w: c for w, c in full.items() if C not in w}
        ok = integrable(full, n, False) and integrable(f, n, True) and all(good(w[0]) for w in f)
        ok &= all(soft_ok(f, i) for i in range(1, n)) and f.get(tuple((2 * k, 2 * k + 1) for k in range(n))) == 1
        report(3, ok, "n=%d: F_n (%d words without the constant letter) is integrable, has good first entries, vanishes in all soft limits, path coefficient 1" % (n, len(f)))
    z = lambda k: {(0, 1): '1+', (2, 3): '2+', (0, 2): '1-', (1, 3): '2-'}[k]
    pub = {('1+', '2-'): 1, ('1+', '2+'): -1, ('2+', '1-'): 1, ('2+', '1+'): -1}
    report(3, {tuple(map(z, w)): -c for w, c in red[2].items()} == pub, "F_2 is minus the published two-site symbol")
    ok = True
    for n in range(2, 6):
        X, Y, form = physical_letters(n); const = form[0, 2 * n - 1]
        ph = {w: c for w, c in physical(X, Y).items() if const not in w}
        ok &= ph == {tuple(form[l] for l in w): (-1) ** (n - 1) * c for w, c in red[n].items()}
    report(3, ok, "n=2..5: the symbol from the recursion (4.2) of arXiv:2605.06542 for the physical function equals (-1)^(n-1) F_n, word by word")
    bad3 = {w: c for w, c in F(tuple(range(6)), False).items() if (0, 5) not in w}
    report(3, not integrable(bad3, 3, True), "negative control: the recursion without its odd terms is not integrable at n=3")
    # ---- Claim 4: consequences
    for n in range(2, 6):
        f = red[n]; R = lambda l: (2 * n - 1 - l[1], 2 * n - 1 - l[0])
        ok = all(f.get(tuple(map(R, w)), 0) == c for w, c in f.items())
        ok &= not any(crossing(a, b) for w in f for a, b in zip(w, w[1:]))
        ok &= not any(l[0] % 2 == 1 and l[1] == l[0] + 1 for w in f for l in w)
        report(4, ok, "n=%d: F_n is reversal invariant, neighbouring letters are compatible, no letter -2Y_i/X occurs" % n)
    # ---- Claim 5: independent linear algebra
    t2 = tables(2, 2); t3 = tables(3, 3)
    print("   columns: (i)+(ii), (i)-(iii), (i)+(ii)+(iv), (i)-(iv), (i)+(ii)+(iv) without the limit Y_1 -> 0")
    print("   n=2 weights 1..2:", t2); print("   n=3 weights 1..3:", t3)
    ok = t2[1][:4] == (5, 3, 1, 1) and t3[2][:4] == (102, 54, 1, 1) and t2[0][2] == 0 and t3[0][2] == 0 and t3[1][2] == 0
    report(5, ok, "direct linear algebra on words gives 5,3,1 (n=2) and 102,54,1 (n=3), 1 without reversal, 0 in lower weight")
    report(5, t2[1][4] > 1 and t3[2][4] > 1, "negative control: without one soft limit the dimension is %d (n=2) and %d (n=3)" % (t2[1][4], t3[2][4]))
    w2, w3, w4 = words_table(2), words_table(3), words_table(4)
    ok = w2[:2] == t2 and w3[:3] == t3 and w4[3][:4] == (2736, 1385, 1, 1) and all(r[2] == 0 for r in w4[:3])
    report(5, ok, "a second program agrees for n=2,3 and gives 2736,1385,1 at n=4, 1 without reversal, 0 in lower weight")
    good_all = all(RESULTS.get(k) for k in range(1, 6))
    text = {1: "every weight-n word is an integer multiple of the path word modulo N, so the dimension is at most 1 (certificates for n=2..6, proof for all n)",
            2: "in weight below n the space is zero (certificates for n=2,3,4, proof for all n)",
            3: "F_n satisfies (i), (ii), (iv) and is nonzero, so the dimension is exactly 1 (exact for n=2..5, proof for all n)",
            4: "reversal invariance, neighbour compatibility and absence of the letters -2Y_i/X are automatic (exact for n=2..5, proof for all n)",
            5: "independent linear algebra reproduces 5,3,1 and 102,54,1, and 2736,1385,1, and gives 1 without reversal (n=2,3,4)"}
    for k in range(1, 6): print("CLAIM %d: %s  %s" % (k, "PASS" if RESULTS.get(k) else "FAIL", text[k]))
    sys.exit(0 if good_all else 1)
if __name__ == "__main__": main()
