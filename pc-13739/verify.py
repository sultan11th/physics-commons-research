"""Checker for: flux proliferation and the charge-constrained quantum-double state rho_e.
Run from this folder: python3 -I verify.py      (numpy only, reads certificate_s3.json)
Claims 2, 3, 4 use exact integer or rational arithmetic. Claim 5 uses exact group arithmetic on random edge labels.
Claim 1 is a written proof. The program tests its identities on finite instances in floating point.
"""
import sys, json, itertools, functools, time
from fractions import Fraction as Fr
import numpy as np

T0 = time.time(); results = {}; MOD = 32749

# ---------------------------------------------------------------- finite groups
class Group:
    def __init__(s, gens):
        els = [tuple(range(len(gens[0])))]; seen = {els[0]}
        for e in els:
            for g in gens:
                h = tuple(e[k] for k in g)
                if h not in seen: seen.add(h); els.append(h)
        s.els = sorted(els); s.q = len(els); pos = {e: i for i, e in enumerate(s.els)}
        assert s.els[0] == tuple(range(len(gens[0])))
        s.mul = np.array([[pos[tuple(a[k] for k in b)] for b in s.els] for a in s.els])
        s.inv = np.argmin(s.mul, axis=1); s.classes = []; done = set()
        for a in range(s.q):
            if a in done: continue
            c = sorted({int(s.mul[s.mul[g, a], s.inv[g]]) for g in range(s.q)}); s.classes.append(c); done |= set(c)
    def closure(s, S):
        H = {0}; todo = [0]
        while todo:
            a = todo.pop()
            for b in S:
                c = int(s.mul[a, b])
                if c not in H: H.add(c); todo.append(c)
        return frozenset(H)
    def derived(s):
        return s.closure({int(s.mul[s.mul[a, b], s.inv[s.mul[b, a]]]) for a in range(s.q) for b in range(s.q)})
    def rank_ab(s):
        """minimal number of generators of G/[G,G], from the orders of G/([G,G]G^p)"""
        D = s.derived(); m = s.q // len(D); best = 0
        for p in range(2, m + 1):
            if m % p or any(p % r == 0 for r in range(2, p)): continue
            pw = set(D)
            for a in range(s.q):
                x = 0
                for _ in range(p): x = int(s.mul[x, a])
                pw.add(x)
            k = s.q // len(s.closure(pw)); r = 0
            while p ** r < k: r += 1
            assert p ** r == k; best = max(best, r)
        return best
def shiftgens(gens, off, tot):
    out = []
    for g in gens:
        p = list(range(tot))
        for i, x in enumerate(g): p[off + i] = off + x
        out.append(tuple(p))
    return out
def product(a, b):
    n, m = len(a[0]), len(b[0]); return shiftgens(a, 0, n + m) + shiftgens(b, n, n + m)
def cyc(n): return [tuple((i + 1) % n for i in range(n))]
def dih(n): return cyc(n) + [tuple((-i) % n for i in range(n))]
S3 = [(1, 0, 2), (1, 2, 0)]; S4 = [(1, 0, 2, 3), (1, 2, 3, 0)]; A4 = [(1, 2, 0, 3), (1, 0, 3, 2)]
Q8 = [(1, 2, 3, 0, 5, 6, 7, 4), (4, 7, 6, 5, 2, 1, 0, 3)]
def sl23():
    v = [(a, b) for a in range(3) for b in range(3) if (a, b) != (0, 0)]
    f = lambda m: tuple(v.index(((m[0]*a+m[1]*b) % 3, (m[2]*a+m[3]*b) % 3)) for a, b in v)
    return [f((1, 1, 0, 1)), f((1, 0, 1, 1))]
F20 = [(1, 2, 3, 4, 0), (0, 2, 4, 1, 3)]; A5 = [(1, 2, 0, 3, 4), (1, 2, 3, 4, 0)]

# ---------------------------------------------------------------- claim 1: tests of the identities in the proof of Theorem A
def coords(q, n):
    N = q ** n; return [np.arange(N) // q ** (n - 1 - i) % q for i in range(n)]
def ix(X, q):
    r = 0
    for x in X: r = r * q + x
    return r
def fixed_point(G, C, n, tol=1e-13):
    """long-time limit of the Lindblad noise with jumps K_I, K_I^*, on the full space L2(G^n), started at y=(1,..,1)"""
    y = coords(G.q, n); N = G.q ** n
    perms = []
    for i in range(n):
        for j in range(i, n):
            perms.append([ix([G.mul[c, a] if i <= l <= j else a for l, a in enumerate(y)], G.q) for c in C])
    def matrix(P):
        A = np.zeros((N, N))
        for p in P: A[p, np.arange(N)] += 1 / len(P)        # L_I(c) delta_y = delta_{c y}
        return A
    K = [matrix(P) for P in perms]
    # the state stays in the conjugation-invariant space, use an orthonormal basis of it
    orb = np.min([ix([G.mul[G.mul[g, a], G.inv[g]] for a in y], G.q) for g in range(G.q)], axis=0)
    reps, lab = np.unique(orb, return_inverse=True); B = np.zeros((N, len(reps))); B[np.arange(N), lab] = 1
    B /= np.sqrt(B.sum(0)); k = [B.T @ a @ B for a in K]
    assert max(np.abs(a @ B - B @ b).max() for a, b in zip(K, k)) < 1e-12
    rho = np.outer(B[0], B[0]); half = sum(a.T @ a + a @ a.T for a in k) / 2
    for it in range(200000):
        L = sum(a @ rho @ a.T + a.T @ rho @ a for a in k) - half @ rho - rho @ half
        rho = rho + L / (2 * len(k))
        if np.abs(L).max() < tol: break
    return B @ rho @ B.T, y, perms
def pw(G, g, k):
    x = 0
    for _ in range(k): x = int(G.mul[x, g])
    return x

def claim1():
    rng = np.random.default_rng(1); ok = True
    for name, gens, size, n in (('S3', S3, 3, 3), ('D5', dih(5), 5, 2), ('A4', A4, 4, 2)):
        G = Group(gens); q = G.q; C = next(c for c in G.classes if len(c) == size and len(G.closure(c)) == q)
        rho, y, perms = fixed_point(G, C, n); N = q ** n; idx = np.arange(N)
        L = lambda g: ix([G.mul[g[l], y[l]] for l in range(n)], q)            # delta_y -> delta_{g y}
        R = lambda g: ix([G.mul[y[l], g[l]] for l in range(n)], q)
        ev = lambda p: rho[idx, p].sum()                                       # tr(rho U), U delta_y = delta_{p(y)}
        tuples = list(itertools.product(range(q), repeat=n))
        if len(tuples) > 300: tuples = [tuples[0]] + [tuples[i] for i in rng.choice(len(tuples), 300, replace=False)]
        e1 = max(abs(ev(L(g)) - (not any(g))) for g in tuples)                 # traciality on left multiplications
        e2 = max(abs(ev(R(g)) - (not any(g))) for g in tuples)                 # right multiplications
        # commutation with P_I = average of L_I(g) over ALL g in G
        e3 = 0
        for i in range(n):
            for j in range(i, n):
                P = np.zeros((N, N))
                for g in range(q): P[L([g if i <= l <= j else 0 for l in range(n)]), idx] += 1 / q
                e3 = max(e3, np.abs(P @ rho - rho @ P).max())
        # the final inequality for block {1}, M = n-1, all operators X on that site: norm distance of reduced states
        r1 = rho.reshape(q, N // q, q, N // q).trace(axis1=1, axis2=3)
        dist = np.abs(np.linalg.eigvalsh(r1 - np.eye(q) / q)).sum(); bound = 2 * (q - 1) / np.sqrt(n - 1)
        good = max(e1, e2, e3) < 1e-7 and dist <= bound; ok &= good
        print('  Theorem A instance %s, n=%d: trace identities %.0e %.0e, commutation with P_I %.0e, reduced distance %.4f <= %.4f: %s' % (name, n, e1, e2, e3, dist, bound, good))
    # Lemma 4 (local values of rho_e) on random gauge-invariant observables, exact
    G = Group(S3); q = 6; Zc = [sum(int(G.mul[g, h] == G.mul[h, g]) for h in range(q)) for g in range(q)]
    r = 9; d = 1; good = True
    for c in G.classes:                          # X = projector on y_1 in the class c
        num = sum(sum(1 for h in c if G.mul[g, h] == G.mul[h, g]) * Zc[g] ** (r - d) for g in range(q)); den = sum(z ** r for z in Zc)
        good &= abs(Fr(num, den) - Fr(len(c), q)) <= Fr(2 * q, 2 ** (r - d))
    print('  local values of rho_e within 2|G|2^-(r-d) of the normalized trace (S3, r=9, exact):', good)
    # Proposition A': one-sided ribbons of length <= 2 commute with a projector X that tells v from rho_e (S3, 4 sites, l = 2, exact integers)
    G = Group(S3); y = coords(6, 4); idx = np.arange(1296)
    order = [next(k for k in range(1, 7) if pw(G, g, k) == 0) for g in range(6)]; chi = np.array([{1: 2, 2: 0, 3: -1}[o] for o in order])
    X = np.kron(np.kron(np.kron(np.ones((6, 6), int), np.outer(chi, chi)), np.ones((6, 6), int)), np.eye(6, dtype=int)).astype(float)      # 216 X, integers stored in float64, all products stay below 2^53
    def K(C, i, j):
        P = np.zeros((1296, 1296))
        for c in C: P[ix([G.mul[c, y[l]] if i <= l <= j else y[l] for l in range(4)], 6), idx] += 1
        return P
    short = all(not (X @ K(C, i, j) - K(C, i, j) @ X).any() for C in G.classes[1:] for i in range(4) for j in range(i, min(4, i + 2)))
    longer = any((X @ K(C, 1, 3) - K(C, 1, 3) @ X).any() for C in G.classes[1:])
    prop = short and longer and (X @ X == 216 * X).all() and Fr(int(X[0, 0]), 216) == Fr(4, 216) and Fr(int(np.trace(X)), 216 * 1296) == Fr(1, 216); ok &= bool(prop)
    print("  Proposition A' (S3, range 2, exact): X commutes with all ribbons of length <= 2 and not with length 3, weight 4/216 in v, 1/216 in the trace state:", bool(prop))
    # negative control: 3-cycles of S3 do not generate, the commutation with P_I must fail
    G = Group(S3); C = next(c for c in G.classes if len(c) == 2); rho, y, _ = fixed_point(G, C, 2); idx = np.arange(36)
    P = np.zeros((36, 36))
    for g in range(6): P[ix([G.mul[g, y[0]], y[1]], 6), idx] += 1 / 6
    bad = np.abs(P @ rho - rho @ P).max(); print('  negative control, 3-cycles: commutator with P_I = %.3f (must be nonzero)' % bad)
    return ok and good and bad > 0.01

# ---------------------------------------------------------------- claim 2: necessity
def claim2():
    ok = True
    for name, gens in (('S3', S3), ('D4', dih(4)), ('Q8', Q8), ('A4', A4), ('D6', dih(6)), ('SL(2,3)', sl23()), ('S4', S4)):
        G = Group(gens); q = G.q; line = []
        for c in G.classes[1:]:
            N = G.closure(c)
            assert all(int(G.mul[G.mul[g, a], G.inv[g]]) in N for a in N for g in range(q))
            # exact reachable fluxes on 3 plaquettes under all ribbons: x_i -> x_i c', x_j -> x_j c'' with c' in C, c'' in C^-1
            reach = {0}; todo = [0]; S = set(c) | {int(G.inv[a]) for a in c}
            while todo:
                a = todo.pop()
                for b in S:
                    x = int(G.mul[a, b])
                    if x not in reach: reach.add(x); todo.append(x)
            ok &= frozenset(reach) == N
            if len(N) < q:
                # weight of {x_1 in N} in rho_e on r free loops, exact, and the resulting gap
                Zg = [[h for h in range(q) if G.mul[g, h] == G.mul[h, g]] for g in range(q)]; r = 12
                w = Fr(sum(len(N & set(z)) * len(z) ** (r - 1) for z in Zg), sum(len(z) ** r for z in Zg))
                ok &= abs(w - Fr(len(N), q)) <= Fr(2 * q, 2 ** (r - 1)) and Fr(len(N), q) <= Fr(1, 2)
                line.append('|C|=%d stuck in %d/%d' % (len(c), len(N), q))
            else: line.append('|C|=%d generates' % len(c))
        print('  %-8s %s' % (name, ', '.join(line)))
    return ok

# ---------------------------------------------------------------- claim 3: number of species
def claim3():
    ok = True
    for name, gens in (('S3', S3), ('D4', dih(4)), ('Q8', Q8), ('D5', dih(5)), ('D6', dih(6)), ('A4', A4), ('F20', F20), ('SL(2,3)', sl23()), ('S4', S4), ('A5', A5),
                       ('S3xS3', product(S3, S3)), ('S3xZ3', product(S3, cyc(3))), ('D4xZ2', product(dih(4), cyc(2))), ('A4xZ2', product(A4, cyc(2)))):
        G = Group(gens); cl = G.classes[1:]; r = max(1, G.rank_ab()); k = 0; found = None
        while found is None:
            k += 1
            for S in itertools.combinations(cl, k):
                if len(G.closure(set().union(*S))) == G.q: found = S; break
        good = k == r and k < len(cl); ok &= good
        print('  %-8s order %2d, nontrivial flux species %2d, least number needed %d, max(1,d(G/[G,G])) = %d: %s' % (name, G.q, len(cl), k, r, good))
    return ok

# ---------------------------------------------------------------- claim 4: S3, windows of four plaquettes
def rank_mod(M):
    M = np.array(M, dtype=np.int64) % MOD; r = 0; piv = []
    for c in range(M.shape[1]):
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0: continue
        k = r + nz[0]; M[[r, k]] = M[[k, r]]; M[r] = M[r] * pow(int(M[r, c]), -1, MOD) % MOD
        o = np.nonzero(M[:, c])[0]; o = o[o != r]; M[o] = (M[o] - np.outer(M[o, c], M[r])) % MOD
        piv.append(c); r += 1
        if r == len(M): break
    return r, M[:r]
def rank_exact(rows):
    """exact rank over the rationals"""
    rows = [[Fr(int(x)) for x in r] for r in rows]; r = 0
    for c in range(len(rows[0]) if rows else 0):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None: continue
        rows[r], rows[k] = rows[k], rows[r]
        for i in range(r + 1, len(rows)):
            if rows[i][c]:
                f = rows[i][c] / rows[r][c]; rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r
def s3_window(C, cert, G):
    """returns dict of exact facts used in the proof of Theorem C"""
    q = 6; mul, inv = G.mul, G.inv; X3 = coords(6, 3); pr = mul[mul[X3[0], X3[1]], X3[2]]; out = {}
    Good = np.array(cert['Good'], dtype=np.int64); Perp = np.array(cert['orthogonal_complement_of_Good'], dtype=np.int64)
    out['good basis: 96 + 120 = 216, orthogonal'] = Good.shape == (96, 216) and Perp.shape == (120, 216) and not (Good @ Perp.T).any() and rank_mod(Good)[0] == 96 and rank_mod(Perp)[0] == 120
    out['good graded by the product'] = all(not ((Good * (pr == s)) @ Perp.T).any() for s in range(6))
    out['good conjugation invariant'] = all(not (Good[:, ix([mul[mul[inv[g], x], g] for x in X3], 6)] @ Perp.T).any() for g in range(6))
    for t in (0, C[0], next(i for i in range(1, 6) if i not in TR3)):
        X = X3 + [mul[inv[pr], t]]; sig = {}
        for j in (1, 2):                       # sigma_{j+1}: (x_j, x_{j+1}) -> (x_j x_{j+1} x_j^-1, x_j), zero-based sites j, j+1
            Y = list(X); a, b = X[j], X[j + 1]; Y[j] = mul[mul[a, b], inv[a]]; Y[j + 1] = a
            s = ix(Y[:3], 6); z = np.empty_like(s); z[s] = np.arange(216); sig[j] = s; sig[-j] = z
        fam = []
        for st, word in cert['ribbons']:
            F = []
            for c in C:
                Y = list(X); Y[st - 1] = mul[X[st - 1], c]; Y[st] = mul[inv[c], X[st]]; p = ix(Y[:3], 6)
                for j in word: p = sig[j][p[sig[-j]]]
                F.append(p)
            fam.append(F)
        act = lambda V: [sum(V[:, p] for p in F) for F in fam]
        iota = Good[:, ix([mul[X[0], X[1]], X[2], X[3]], 6)]
        W = np.array(cert['W'][str(t if t in (0,) else (1 if t in TR3 else 3))], dtype=np.int64)
        rW = rank_mod(W)[0]
        # lower bound for the module generated by iota(Good): rank modulo a prime
        V = rank_mod(iota)[1]
        while True:
            r, U = rank_mod(np.vstack([V] + act(V)))
            if r == len(V): break
            V = U
        inside = not (iota @ W.T).any()          # with exact_invariance: module lies in the complement of W
        full = r + rW == 216
        sweep = all(not ((Good * (pr == s)) @ W.T).any() for s in range(6))
        out['sweep condition, total flux %d' % t] = bool(inside and full and sweep)
    # psi and the final step
    Z3 = [i for i in range(6) if i not in TR3]; psi = np.zeros(216, dtype=np.int64)
    for a in Z3:
        for b in Z3:
            c = int(inv[mul[a, b]]); psi[36 * a + 6 * b + c] = 2 if a == b == c else -1
    av = sum(Good[:, ix([mul[mul[inv[g], x], g] for x in X3], 6)] for g in range(6)) * (pr == 0)
    nz = [r for r in av if r.any()]
    out['good meets H_3 in the line of psi'] = bool(nz) and all((r * 2 == psi * r[0]).all() for r in nz) and not (Perp @ psi).any()
    out['weight of the flux-free state in good is 2/9'] = Fr(int(psi[0]) ** 2, int(psi @ psi)) == Fr(2, 9)
    Psi = lambda a, b: psi[36 * inv[mul[a, b]] + 6 * a + b]
    out['neighbouring blocks connected'] = bool((Good @ Psi(X3[1], X3[2])).any() and (Good @ Psi(X3[0], X3[1])).any())
    # rank one: on H_3 (orbits) the three ribbons vanish together only on psi
    orb = np.min([ix([mul[mul[g, x], inv[g]] for x in X3], 6) for g in range(6)], axis=0); reps = sorted({int(o) for o in orb[pr == 0]}); lab = {o: i for i, o in enumerate(reps)}
    ks = []
    for kind in range(3):
        A = [[0] * len(reps) for _ in reps]
        for o in reps:
            a, b, c = o // 36, o // 6 % 6, o % 6
            for g in C:
                if kind == 0: p = (mul[a, g], mul[inv[g], b], c)
                elif kind == 1: p = (a, mul[b, g], mul[inv[g], c])
                else: h = mul[mul[inv[b], g], b]; p = (mul[a, g], b, mul[inv[h], c])
                assert mul[mul[p[0], p[1]], p[2]] == 0
                A[lab[o]][lab[int(orb[36 * p[0] + 6 * p[1] + p[2]])]] += 1
        ks += A
    K0 = np.array(ks); out['joint kernel of three ribbons on H_3 is the line of psi'] = rank_exact(ks) == len(reps) - 1 and not (K0 @ psi[reps]).any()
    out['orbits on three sites'] = len(reps) == 11
    return out
TR3 = None
def claim4():
    global TR3
    G = Group(S3); TR3 = [i for i, e in enumerate(G.els) if sum(e[k] == k for k in range(3)) == 1]
    cert = json.load(open('certificate_s3.json')); f = s3_window(TR3, cert, G)
    for k, v in f.items(): print('  %-58s %s' % (k, v))
    inv_ok = exact_invariance(G, cert); print('  complement W invariant under all ribbons (exact rational)     ', inv_ok)
    b = all(Fr(7, 9) ** ((N - 1) // 3) + 6 * Fr(5, 9) ** ((N - 1) // 3) < x for N, x in ((50, Fr(19, 1000)), (100, Fr(26, 10 ** 5)), (200, Fr(7, 10 ** 8))))
    print('  (7/9)^m+6(5/9)^m < 0.019, 0.00026, 7e-8 for N = 50, 100, 200:', b); inv_ok &= b
    bd = lambda N: Fr(7, 9) ** ((N - 1) // 3) + 6 * Fr(5, 9) ** ((N - 1) // 3); b1 = all(bd(N) > 1 for N in range(5, 13)) and bd(13) < 1        # decreasing in m
    print('  the bound is above 1 for N = 5, ..., 12 and below 1 from N = 13 on:', b1); inv_ok &= b1
    # negative control: a corrupted certificate must fail
    bad = json.loads(json.dumps(cert)); bad['Good'][0] = [1] + [0] * 215; g = s3_window(TR3, bad, G); print('  negative control, one basis vector replaced by a point mass: accepted =', all(g.values()))
    return all(f.values()) and inv_ok and not all(g.values())
def exact_invariance(G, cert):
    """W is in reduced echelon form up to scaling: solve for coefficients at pivot columns with integers and compare exactly"""
    mul, inv = G.mul, G.inv; X3 = coords(6, 3); pr = mul[mul[X3[0], X3[1]], X3[2]]
    for t in (0, 1, 3):
        W = np.array(cert['W'][str(t)], dtype=object); piv = []
        for i, w in enumerate(W):
            c = next(k for k in range(216) if w[k]); assert all(W[l][c] == 0 for l in range(len(W)) if l != i); piv.append(c)
        den = 1
        for i, c in enumerate(piv): den = den * int(abs(W[i][c])) // int(np.gcd(den, int(abs(W[i][c]))))
        X = X3 + [mul[inv[pr], t]]; sig = {}
        for j in (1, 2):
            Y = list(X); a, b = X[j], X[j + 1]; Y[j] = mul[mul[a, b], inv[a]]; Y[j + 1] = a
            s = ix(Y[:3], 6); z = np.empty_like(s); z[s] = np.arange(216); sig[j] = s; sig[-j] = z
        for st, word in cert['ribbons']:
            U = 0
            for c in TR3:
                Y = list(X); Y[st - 1] = mul[X[st - 1], c]; Y[st] = mul[inv[c], X[st]]; p = ix(Y[:3], 6)
                for j in word: p = sig[j][p[sig[-j]]]
                U = U + W[:, p]
            co = np.array([[U[r][c] * (den // int(W[i][c])) for i, c in enumerate(piv)] for r in range(len(W))], dtype=object)
            if (co.dot(W) != U * den).any(): return False
    return True

# ---------------------------------------------------------------- claim 5: ribbons on the lattice
def spiral(n):
    x = y = 0; out = [(0, 0)]; d = 0; step = 1; D = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    while len(out) < n:
        for _ in range(2):
            for _ in range(step):
                x += D[d][0]; y += D[d][1]; out.append((x, y))
            d = (d + 1) % 4
        step += 1
    return out[:n]
def snake(L, H): return [(x if y % 2 == 0 else L - 1 - x, y) for y in range(H) for x in range(L)]
def claim5():
    G = Group(S4); q = G.q; mul = lambda *a: int(functools.reduce(lambda u, v: G.mul[u, v], a, 0)); inv = lambda a: int(G.inv[a]); rng = np.random.default_rng(7); ok = True
    C = next(c for c in G.classes if len(c) == 6 and len(G.closure(c)) == q); cls = {g: k for k, c in enumerate(G.classes) for g in c}
    for name, path, m in (('spiral, 5x5 plaquettes', spiral(26), 9), ('row by row, 5x4 plaquettes', snake(5, 5)[:21], 9)):
        x0 = min(p[0] for p in path); y0 = min(p[1] for p in path); path = [(a - x0 + 1, b - y0 + 1) for a, b in path]; n = len(path) - 1      # torus m x m
        V = lambda a, b: (a % m, b % m); edges = {}
        for a in range(m):
            for b in range(m): edges[(V(a, b), V(a + 1, b))] = 1; edges[(V(a, b), V(a, b + 1))] = 1
        # corners of plaquette (a,b): lower left (a,b). s = left of the direction of travel, t = right
        def crossed(p, r):
            dx, dy = r[0] - p[0], r[1] - p[1]; a, b = p
            return {(1, 0): (V(a+1, b+1), V(a+1, b)), (-1, 0): (V(a, b), V(a, b+1)), (0, 1): (V(a, b+1), V(a+1, b+1)), (0, -1): (V(a+1, b), V(a, b))}[(dx, dy)]
        e = [crossed(path[l], path[l + 1]) for l in range(n)]; key = lambda s, t: (s, t) if (s, t) in edges else (t, s)
        ek = [key(*x) for x in e]; assert len(set(ek)) == n
        bd = lambda p: [V(*p), V(p[0], p[1]+1), V(p[0]+1, p[1]+1), V(p[0]+1, p[1])]            # clockwise
        pedges = lambda p: {key(bd(p)[i], bd(p)[(i + 1) % 4]) for i in range(4)}
        GD = set().union(*(pedges(p) for p in path[:n])); TD = GD - set(ek); VD = {v for x in GD for v in x}
        count = {}
        for p in path[:n]:
            for x in pedges(p): count[x] = count.get(x, 0) + 1
        base = next(v for x in sorted(GD) if count[x] == 1 for v in x)
        def grow(par, tree, start):
            todo = list(start)
            while todo:
                v = todo.pop()
                for x in tree.get(v, []):
                    if x not in par: par[x] = v; todo.append(x)
        adj = lambda S: {v: [a if b == v else b for a, b in S if v in (a, b)] for v in {w for x in S for w in x}}
        par = {base: None}; grow(par, adj(TD), [base]); tree_ok = set(par) == VD and len(TD) == len(VD) - 1
        # extend to a spanning tree of the whole torus, never using a crossed edge
        A = adj(set(edges) - set(ek)); todo = sorted(par); T = set(TD)
        while todo:
            v = todo.pop(0)
            for x in A[v]:
                if x not in par: par[x] = v; T.add(key(v, x)); todo.append(x)
        free = [x for x in edges if x not in T and x not in set(ek)]
        def vp(v):
            r = [v]
            while par[r[-1]] is not None: r.append(par[r[-1]])
            return r[::-1]                                                                       # base -> v
        def hol(g, P):
            r = 0
            for a, b in zip(P, P[1:]): r = mul(r, g[(a, b)] if (a, b) in g else inv(g[(b, a)]))
            return r
        def loops(g):
            Y = [mul(hol(g, vp(s)), hol(g, [s, t]), inv(hol(g, vp(t)))) for s, t in e]; Z = [mul(hol(g, vp(s)), g[(s, t)], inv(hol(g, vp(t)))) for s, t in free]; return Y, Z
        rank_ok = n + len(free) == len(edges) - m * m + 1 and not (set(free) & GD)
        bad = {'loops': 0, 'other fluxes': 0, 'conjugacy': 0, 'pair': 0, 'far': 0}
        def tau(i, l):
            a, b = vp(e[i][0]), vp(e[l][0]); k = 0
            while k < min(len(a), len(b)) and a[k] == b[k]: k += 1
            return a[k-1:][::-1] + b[k:]                                                        # tree path s_i -> s_l
        allp = [(a, b) for a in range(m) for b in range(m)]
        for trial in range(60):
            g = {x: int(rng.integers(q)) for x in edges}; i = int(rng.integers(n)); j = int(rng.integers(i, n)); c = int(rng.choice(C)); g2 = dict(g)
            near = set().union(*(pedges(p) for p in path[i:j + 2]))
            for l in range(i, j + 1):
                P = tau(i, l); bad['far'] += any(key(a, b) not in near for a, b in zip(P, P[1:])); t = hol(g, P); cc = mul(inv(t), c, t); s, r = e[l]
                if (s, r) in g2: g2[(s, r)] = mul(cc, g[(s, r)])
                else: g2[(r, s)] = mul(g[(r, s)], inv(cc))
            Y, Z = loops(g); Y2, Z2 = loops(g2); a = hol(g, vp(e[i][0])); h = mul(a, c, inv(a))
            bad['loops'] += not (Z == Z2 and all(Y2[l] == (mul(h, Y[l]) if i <= l <= j else Y[l]) for l in range(n)))
            # plaquette fluxes: only the two ends change, by one element of C and one of C^-1
            F = lambda g, p: hol(g, bd(p) + bd(p)[:1])
            for p in allp:
                if p not in (path[i], path[j + 1]): bad['other fluxes'] += cls[F(g, p)] != cls[F(g2, p)]           # the flux is the class, the based holonomy may be conjugated
            for l in range(1, n):                                                               # y_{l-1}^-1 y_l is conjugate to the flux of p_l
                f = F(g, path[l]); w = mul(inv(Y[l - 1]), Y[l]); bad['conjugacy'] += cls[w] != cls[f]
            g0 = {x: 0 for x in edges}                                                          # flux-free start: exactly the pair C, C^-1
            for l in range(i, j + 1):
                s, r = e[l]
                if (s, r) in g0: g0[(s, r)] = c
                else: g0[(r, s)] = inv(c)
            bad['pair'] += not (F(g0, path[i]) in C and inv(F(g0, path[j + 1])) in C and all(F(g0, p) == 0 for p in allp if p not in (path[i], path[j + 1])))
        # negative control: the same edges multiplied WITHOUT transport along the path is not a uniform left multiplication
        g = {x: int(rng.integers(q)) for x in edges}; g2 = dict(g); c = C[0]
        for s, r in e:
            if (s, r) in g2: g2[(s, r)] = mul(c, g[(s, r)])
            else: g2[(r, s)] = mul(g[(r, s)], inv(c))
        Y, _ = loops(g); Y2, _ = loops(g2); control = len({mul(a, inv(b)) for a, b in zip(Y2, Y)}) > 1
        good = control and not any(bad.values())
        if not good: print('  ', bad)
        print('  %s on a %dx%d torus: tree %s, loop basis %s, 60 random ribbons act as y_l -> h y_l, stay near their path, make one pair: %s' % (name, m, m, tree_ok, rank_ok, good)); ok &= tree_ok and rank_ok and good
    return ok and lattice17(json.load(open('certificate_s3.json'))['ribbons'])

# ---- lattice form of the 17 ribbons of Theorem C
def fred(w):
    o = []
    for a in w:
        if o and o[-1][0] == a[0] and o[-1][1] == -a[1]: o.pop()
        else: o.append(a)
    return tuple(o)
def fsub(w, m):                                    # substitute words into a word, letters 0..4 are E_0..E_4, 'c' is the class element
    o = ()
    for a, s in w: v = m.get(a, ((a, 1),)); o += v if s > 0 else tuple((b, -r) for b, r in reversed(v))
    return fred(o)
def ribbon_words(st, word):
    """E_l -> word in E_0..E_4 and c, for sigma K_st sigma^-1, from E_j -> E_{j+1} E_j^-1 E_{j-1} (sigma_j) and E_st -> E_st c"""
    sg = {}
    for j in (1, 2): sg[j] = {j + 1: ((j + 2, 1), (j + 1, -1), (j, 1))}; sg[-j] = {j + 1: ((j, 1), (j + 1, -1), (j + 2, 1))}
    comp = lambda p, r: {l: fsub(p.get(l, ((l, 1),)), r) for l in (1, 2, 3)}                      # p after r
    m = {st: ((st, 1), ('c', 1))}
    for j in word: m = comp(comp(sg[j], m), sg[-j])
    return comp(m, {})
def box(n):
    """closed surface of an n x n x n cube: plaquettes with corners counterclockwise from outside, and a closed plaquette path through all of them"""
    F = []
    for ax in range(3):
        u, v = (ax + 1) % 3, (ax + 2) % 3
        for side in (0, n):
            for a in range(n):
                for b in range(n):
                    c = []
                    for da, db in ((0, 0), (1, 0), (1, 1), (0, 1)):
                        w = [0] * 3; w[ax] = side; w[u] = a + da; w[v] = b + db; c.append(tuple(w))
                    F.append(tuple(c if side else c[::-1]))
    ed = lambda f: [(f[k], f[(k + 1) % 4]) for k in range(4)]; own = {x: k for k, f in enumerate(F) for x in ed(f)}
    nb = [[own[(b, a)] for a, b in ed(f)] for f in F]; path = [0]; used = {0}
    def go():
        if len(path) == len(F): return path[0] in nb[path[-1]]
        for x in sorted((x for x in nb[path[-1]] if x not in used), key=lambda x: sum(y not in used for y in nb[x])):
            path.append(x); used.add(x)
            if go(): return True
            path.pop(); used.discard(x)
        return False
    assert go()
    return [F[k] for k in path]
# the table of section 6 of proof.md: new values of E_1, E_2, E_3 (capital C is the inverse of c, a prime is an inverse, - means unchanged) and the pair
TABLE = '''1c|-|-|12  -|2c|-|23  -|-|3c|34
1c|2c|-|13  -|2c|3c|24  1c|2c|3c|14
1c|1c1'2|-|13  -|2c|2c2'3|24  1c|1c1'2|1c1'3|14
1c|2c|2c2'3|14  1c|1c1'2|32'1c1'2|14
1c|3C3'2c|-|12  1c|1c1'23'1C1'3|-|12
-|2c|4C4'3c|23  -|2c|2c2'34'2C2'4|23
-|1C1'2c|3c|34  -|12'3c3'21'3C3'2|12'3c3'21'3|34'''
def table_words():
    out = {}
    for row in TABLE.split():
        *ws, pair = row.split('|'); key = []
        for l, w in zip((1, 2, 3), ws):
            o = []
            for ch in w if w != '-' else str(l):
                if ch == "'": o[-1] = (o[-1][0], -1)
                else: o.append(('c', 1) if ch == 'c' else ('c', -1) if ch == 'C' else (int(ch), 1))
            key.append((l, tuple(o)))
        out[tuple(key)] = {int(pair[0]), int(pair[1])}
    return out
def lattice17(ribbons):
    G = Group(S3); C = next(c for c in G.classes if len(c) == 3); cls = {g: k for k, c in enumerate(G.classes) for g in c}; rng = np.random.default_rng(11); allok = True
    mul = lambda *a: int(functools.reduce(lambda u, v: G.mul[u, v], a, 0)); inv = lambda a: int(G.inv[a])
    W = [(st, tuple(w), ribbon_words(st, w)) for st, w in ribbons]; ncr = [max(sum(a == 'c' for a, _ in w[l]) for l in (1, 2, 3)) for _, _, w in W]
    print('  17 ribbons as words in the crossing holonomies: %d distinct, %d cross no edge twice, %d wind and cross one edge twice' % (len({tuple(sorted(w.items())) for _, _, w in W}), ncr.count(1), ncr.count(2)))
    tab = table_words(); same = set(tab) == {tuple(sorted(w.items())) for _, _, w in W} and len(tab) == 17; print('  they are the 17 rows of the table in proof.md:', same); allok &= same
    allok &= len(W) == 17 and ncr.count(1) == 11 and ncr.count(2) == 6
    def braided(st, word, x, c):                    # the same operator from its definition on the four fluxes
        def s(j, x):
            x = list(x); a, b = x[abs(j)], x[abs(j) + 1]
            x[abs(j)], x[abs(j) + 1] = (mul(a, b, inv(a)), a) if j > 0 else (b, mul(inv(b), a, b)); return x
        for j in reversed(word): x = s(-j, x)
        x = list(x); x[st - 1] = mul(x[st - 1], c); x[st] = mul(inv(c), x[st])
        for j in word: x = s(j, x)
        return x
    for n in (1, 2):
        P = box(n); N = len(P); ed = lambda f: [(f[k], f[(k + 1) % 4]) for k in range(4)]; E = sorted({tuple(sorted(x)) for f in P for x in ed(f)})
        e = []                                       # e_l from the left end s_l to the right end t_l, between p_l and p_{l+1}
        for l in range(N): a, b = next(x for x in ed(P[l]) if x[::-1] in ed(P[(l + 1) % N])); e.append((b, a))
        key = lambda a, b: (a, b) if a < b else (b, a); val = lambda g, a, b: g[(a, b)] if a < b else inv(g[(b, a)])
        hol = lambda g, p: mul(*[val(g, a, b) for a, b in zip(p, p[1:])]) if len(p) > 1 else 0
        rest = [x for x in E if x not in {key(*x) for x in e}]
        def tree(root):
            par = {root: None}; todo = [root]
            while todo:
                v = todo.pop()
                for a, b in rest:
                    for p, r in ((a, b), (b, a)):
                        if p == v and r not in par: par[r] = v; todo.append(r)
            return par
        TL, TR = tree(e[0][0]), tree(e[0][1]); V = {v for x in E for v in x}
        trees = not set(TL) & set(TR) and set(TL) | set(TR) == V and len(rest) == len(V) - 2 and all(s in TL and t in TR for s, t in e)
        def root(par, v):
            r = [v]
            while par[r[-1]] is not None: r.append(par[r[-1]])
            return r[::-1]
        def side(k, left):                           # path along the boundary of p_k from the end of e_{k-1} to the end of e_k
            f = P[k % N]; i = f.index(e[(k - 1) % N][0 if left else 1]); stop = e[k % N][0 if left else 1]; r = [f[i]]
            while r[-1] != stop: i += -1 if left else 1; r.append(f[i % 4])
            return r
        def local(j, a, b, left):                    # from the end of e_{j+a} to the end of e_{j+b} along the plaquettes in between
            if a > b: return local(j, b, a, left)[::-1]
            r = [e[(j + a) % N][0 if left else 1]]
            for k in range(a + 1, b + 1): r += side(j + k, left)[1:]
            return r
        ends = lambda g: ([hol(g, root(TL, s)) for s, _ in e], [hol(g, root(TR, t)) for _, t in e])
        def fluxes(g): A, B = ends(g); H = [mul(A[l], val(g, *e[l]), inv(B[l])) for l in range(N)]; return [mul(inv(H[l - 1]), H[l]) for l in range(N)]
        flux = lambda g, f: hol(g, list(f) + [f[0]])
        def apply(g, j, w, c, transport=True):       # window p_{j+1}..p_{j+4}, letters 0..4 are e_j..e_{j+4}, c sits at the right end of e_{j+1}
            g2 = dict(g); near = {key(*x) for k in range(1, 5) for x in ed(P[(j + k) % N])}; used = set()
            def seg(a, b, left):
                p = local(j, a, b, left); used.update(key(*x) for x in zip(p, p[1:])); return hol(g, p) if transport else 0
            for l in (1, 2, 3):
                if w[l] == ((l, 1),): continue
                h = 0; at = l; left = True           # start at the left end of e_l
                for a, s in w[l]:
                    if a == 'c': h = mul(h, seg(at, 1, False), c if s > 0 else inv(c)); at = 1; left = False
                    else:
                        h = mul(h, seg(at, a, s > 0)); used.add(key(*e[(j + a) % N])); v = val(g, *e[(j + a) % N]); h = mul(h, v if s > 0 else inv(v)); at = a; left = s < 0
                h = mul(h, seg(at, l, False)); s, t = e[(j + l) % N]
                if s < t: g2[(s, t)] = h
                else: g2[(t, s)] = inv(h)
            return g2, used <= near
        bad = dict(form=0, range=0, gauge=0, pair=0); ctl = 0; tests = 0
        for j in range(N):
            for st, word, w in W:
                g = {x: int(rng.integers(6)) for x in E}; c = int(rng.choice(C)); g2, near = apply(g, j, w, c); tests += 1
                X = fluxes(g); bt = ends(g)[1][(j + 1) % N]; cb = mul(bt, c, inv(bt)); want = list(X); four = [(j + k) % N for k in (1, 2, 3, 4)]
                for k, x in zip(four, braided(st, word, [X[k] for k in four], cb)): want[k] = x
                bad['form'] += fluxes(g2) != want; bad['range'] += not near or any(g[x] != g2[x] for x in E if x not in {key(*e[(j + l) % N]) for l in (1, 2, 3)})
                g3, _ = apply(g, j, w, c, False); ctl += fluxes(g3) != want
                u = {v: int(rng.integers(6)) for v in V}; tr = lambda g: {(a, b): mul(u[a], x, inv(u[b])) for (a, b), x in g.items()}
                bad['gauge'] += sorted(tuple(sorted(tr(apply(g, j, w, c)[0]).items())) for c in C) != sorted(tuple(sorted(apply(tr(g), j, w, c)[0].items())) for c in C)
                u = {v: int(rng.integers(6)) for v in V}; f0, _ = apply(tr({x: 0 for x in E}), j, w, c)       # random flux-free configuration
                hit = [k for k in range(N) if flux(f0, P[k]) != 0]; bad['pair'] += not (len(hit) == 2 and {four.index(k) + 1 if k in four else 0 for k in hit} == tab[tuple(sorted(w.items()))] and all(flux(f0, P[k]) in C for k in hit))
        good = trees and not any(bad.values()) and ctl > tests // 4; allok &= good
        if not good: print('  ', trees, bad, ctl, tests)
        print('  cube surface with N=%d plaquettes, closed path through all: two trees %s, all %d windows x 17 ribbons agree with the braided form, use edges of 4 plaquettes, are gauge invariant, make one pair: %s (control without transport fails in %d of %d)' % (N, trees, N, good, ctl, tests))
    return allok

names = {1: 'Theorem A, one-sided noise of a normally generating set of species is close to rho_e in the bulk, with an error that vanishes only for unbounded ribbon length (written proof, identities tested on instances)',
         2: 'Theorem B, species with a proper normal closure never give rho_e (written proof, exact check for 7 groups)',
         3: 'Theorem B, least number of species = max(1, d(G/[G,G])), fewer than all (written proof, exact check for 14 groups)',
         4: 'Theorem C, S3 transposition ribbons in windows of 4 plaquettes: exact certificate for the finite conditions of the proof',
         5: 'one-sided ribbons of Theorem A and the 17 local ribbons of Theorem C have the stated lattice form and create one pair of the species (random exact tests)'}
for k, f in ((1, claim1), (2, claim2), (3, claim3), (4, claim4), (5, claim5)):
    print('Checking claim %d' % k, flush=True)
    results[k] = bool(f())
print()
for k in names: print('CLAIM %d: %s  %s' % (k, 'PASS' if results[k] else 'FAIL', names[k]))
print('time %.0f s' % (time.time() - T0))
sys.exit(0 if all(results.values()) else 1)
