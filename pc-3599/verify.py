#!/usr/bin/env python3
"""Checker for the equal-charge quasihole theorems (chiral hierarchy, m odd >= 3, p_j even >= 2).
Exact integer and modular arithmetic only. Run: python3 -I verify.py"""
import sys, itertools, random, time
from fractions import Fraction as Fr
import numpy as np

P = 2**31 - 1            # prime, products of residues fit in int64
T0 = time.time()

# ---------- model ----------
def kmat(m, p):
    n = len(p) + 1
    S = [sum(x - 2 for x in p[:a]) for a in range(n)]
    return [[m + S[a] if a == b else m - 1 + S[min(a, b)] for b in range(n)] for a in range(n)]

def mv(K, v): return [sum(x * y for x, y in zip(r, v)) for r in K]
def dot(u, v): return sum(x * y for x, y in zip(u, v))

def solve(K, b):
    n = len(K); A = [[Fr(x) for x in K[i]] + [Fr(b[i])] for i in range(n)]
    for i in range(n):
        q = next(r for r in range(i, n) if A[r][i] != 0); A[i], A[q] = A[q], A[i]
        A[i] = [x / A[i][i] for x in A[i]]
        for r in range(n):
            if r != i and A[r][i] != 0: A[r] = [x - A[r][i] * y for x, y in zip(A[r], A[i])]
    return [A[i][n] for i in range(n)]

def det(M):
    A = [[Fr(x) for x in r] for r in M]; n = len(A); d = Fr(1)
    for i in range(n):
        q = next((r for r in range(i, n) if A[r][i] != 0), None)
        if q is None: return Fr(0)
        if q != i: A[i], A[q] = A[q], A[i]; d = -d
        d *= A[i][i]
        for r in range(i + 1, n):
            f = A[r][i] / A[i][i]
            A[r] = [x - f * y for x, y in zip(A[r], A[i])]
    return d

def period(m, p):
    n = len(p) + 1; R = [0] * n; R[-1] = 1
    for a in range(n - 2, -1, -1): R[a] = R[a + 1] + (p[a] - 2) * sum(R[a + 1:])
    return R, R[0] + (m - 1) * sum(R)

def family(m, p, J, Y=None):
    """vectors l^j and base sizes N^j, j = 0..J-1"""
    K = kmat(m, p); n = len(K); M = J * p[0]
    if Y is None: Y = (m + J) * M
    V0 = [Y + K[a][a] + a for a in range(n)]
    N = [[M - j, j] + [0] * (n - 2) for j in range(J)]
    return K, M, Y, V0, N, [[v - x for v, x in zip(V0, mv(K, Nj))] for Nj in N]

def rising(x, k):
    r = 1
    for i in range(1, k + 1): r *= x + i
    return r

# ---------- leading-monomial walk, by brute force over states ----------
def walk(K, N, l, steps, weight=rising, supply=True):
    """Largest exponent sequence of length `steps` and its signed coefficients.
    Returns (exponents, {remaining sizes: coefficient})."""
    n = len(K); cur = {tuple(N): 1}; seq = []
    for _ in range(steps):
        best = None; new = {}
        for S, c in cur.items():
            KS = mv(K, S)
            for a in range(n):
                if supply and S[a] == 0: continue
                E = KS[a] + l[a] - K[a][a] - a
                if best is None or E > best: best, new = E, {}
                if E == best:
                    S2 = S[:a] + (S[a] - 1,) + S[a + 1:]
                    new[S2] = new.get(S2, 0) + (-1) ** (sum(S[:a]) % 2) * c * weight(E, a)
        seq.append(best); cur = new
    return seq, cur

# ---------- the same coefficient from the nested determinant formula ----------
def nested(m, p, Etop):
    n = len(p) + 1; R, c = period(m, p); q = [0] + [x - 2 for x in p]
    layers = []; a = 0
    while a < n:
        b = a + 1
        while b < n and q[b] == 0: b += 1
        layers.append(list(range(a, b))); a = b
    # value sequence (largest exponent word) of the groups >= start of a layer, in the frame of that layer
    def values(k):
        L = layers[k]; own = [R[L[0]] - i for i in range(R[L[0]])]      # integers R..1, final value 0
        if k + 1 == len(layers): return own, []
        o2, r2 = values(k + 1)
        inner = sorted([v for v in o2 for _ in layers[k + 1]] + r2, reverse=True)
        cnt = len(inner); Q = q[layers[k + 1][0]]
        return own, [v + Q * (cnt - i - 0) for i, v in enumerate(inner)]
    own, rest = values(0)
    seq = sorted([v for v in own for _ in layers[0]] + rest, reverse=True)
    tot = len(seq); shift = Etop - (m - 1) * tot - seq[0]
    pts = [(m - 1) * (tot - i) + v + shift for i, v in enumerate(seq)]
    f = {b: [Fr(rising(x, b)) for x in pts] for b in range(n)}
    prod = Fr(1); dets = []
    for k, L in enumerate(layers):
        own, rest = values(k); pos = 0; g = {b: [] for g_ in [0] for b in f if b > L[-1]}
        for v in own:
            r = rest.count(v); assert r <= 1
            I = range(pos, pos + len(L) + r); pos += len(L) + r
            if r:
                for b in g: g[b].append(det([[f[a][i] for i in I] for a in L + [b]]))
            else:
                dets.append(det([[f[a][i] for i in I] for a in L])); prod *= dets[-1]
        assert k + 1 == len(layers) or set(rest) <= set(own)
        f = g
    return pts, prod, dets

# ---------- exact evaluation of the correlators modulo P (independent of the walk) ----------
def comb(e,k):
    r=1
    for i in range(k): r=r*(e-i)
    f=1
    for i in range(2,k+1): f*=i
    return r//f
def psi_series(K, N, l, Z, order):
    """Z: array (samples, electrons). Returns array (samples, order+1): Taylor coefficients in eta at 0 of the
    antisymmetrized one-hole function (2), modulo P, for any integer hole vector l. Sum over all assignments of electrons
    to groups. Derivatives are taken with nilpotent variables. Does not use the walk."""
    ns,ne=Z.shape; out=np.zeros((ns,order+1),dtype=np.int64); lab0=[a for a in range(len(K)) for _ in range(N[a])]
    inv=lambda b: np.array([pow(int(x),P-2,P) for x in b],dtype=np.int64)
    D={(i,j):(Z[:,i]-Z[:,j])%P for i in range(ne) for j in range(i+1,ne)}; I0=[inv(Z[:,i]) for i in range(ne)]; ID={k:inv(v) for k,v in D.items()}
    def powv(b,ib,e):
        x=b if e>=0 else ib; e=abs(e); r=np.ones_like(b)
        while e:
            if e&1: r=r*x%P
            x=x*x%P; e>>=1
        return r
    for lab in distinct(lab0):
        iv=sum(lab[i]>lab[j] for i in range(ne) for j in range(i+1,ne)); dv=[i for i in range(ne) if lab[i]]
        shape=[lab[i]+1 for i in dv]; T=np.zeros([ns,order+1]+shape,dtype=np.int64); T[(slice(None),0)+(0,)*len(dv)]=1
        ax={i:2+t for t,i in enumerate(dv)}
        def mul(T,b,ib,te,e):
            if e==0: return T
            U=T; tot=np.zeros_like(T); k=0
            while U.any() and not (e>=0 and k>e):
                w=powv(b,ib,e-k)*(comb(e,k)%P)%P
                tot=(tot+U*w.reshape([ns]+[1]*(T.ndim-1)))%P
                X=np.zeros_like(U)
                for a,sg in te:
                    s1=[slice(None)]*T.ndim; s2=[slice(None)]*T.ndim; s1[a]=slice(1,None); s2[a]=slice(None,-1)
                    X[tuple(s1)]=(X[tuple(s1)]+sg*U[tuple(s2)])%P
                U=X; k+=1
            return tot
        for i in range(ne):
            T=mul(T,Z[:,i],I0[i],([(ax[i],1)] if i in ax else [])+([(1,-1)] if order else []),l[lab[i]])
            for j in range(i+1,ne):
                T=mul(T,D[i,j],ID[i,j],([(ax[i],1)] if i in ax else [])+([(ax[j],-1)] if j in ax else []),K[lab[i]][lab[j]])
        fac=1
        for i in dv: fac=fac*rising(0,lab[i])%P       # reduced, so the product with residues stays below 2^62
        out=(out+(-1)**iv*fac*T[(slice(None),slice(None))+tuple(s-1 for s in shape)])%P
    return out
def distinct(lab):
    """distinct arrangements of a multiset"""
    if not lab: yield (); return
    for a in sorted(set(lab)):
        r = list(lab); r.remove(a)
        for t in distinct(r): yield (a,) + t

def rank_mod(A):
    A = np.array(A, dtype=np.int64) % P; r = 0
    for c in range(A.shape[1]):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        i = r + nz[0]; A[[r, i]] = A[[i, r]]
        A[r] = A[r] * pow(int(A[r, c]), P - 2, P) % P
        for k in range(r + 1, A.shape[0]):
            if A[k, c]: A[k] = (A[k] - A[k, c] * A[r]) % P
        r += 1
        if r == A.shape[0]: break
    return r

def points(ns, ne, seed):
    rng = random.Random(seed)
    return np.array([[rng.randrange(1, P) for _ in range(ne)] for _ in range(ns)], dtype=np.int64)

def total_degree(K, N, l):
    n = len(K); q = dot(N, mv(K, N)) - sum(N[a] * (K[a][a] + 2 * a) for a in range(n))
    assert q % 2 == 0; return q // 2 + dot(l, N)

def kappa(N, l): return sum(N[a] * (l[a] - a) for a in range(len(N)))

FAILS = []
def report(k, ok, msg):
    print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {msg}  [{time.time()-T0:.0f}s]", flush=True)
    if not ok: FAILS.append(k)

PLIST = [(m,) + p for m in (3, 5, 7) for r in (1, 2, 3, 4) for p in itertools.product((2, 4, 6), repeat=r)]

# ---------- monomial coefficients of the full correlator by exact interpolation ----------
def inv_vandermonde(d):
    """matrix W with coefficient_k = sum_i W[k][i] f(x_i) for deg f <= d and nodes x_i = i+1, modulo P"""
    W = np.zeros((d + 1, d + 1), dtype=np.int64)
    for i in range(d + 1):
        c = [1]; den = 1
        for k in range(d + 1):
            if k != i:
                c = [((c[t - 1] if t else 0) - (k + 1) * (c[t] if t < len(c) else 0)) % P for t in range(len(c) + 1)]
                den = den * (i - k) % P
        iv = pow(den, P - 2, P)
        for k in range(d + 1): W[k, i] = c[k] * iv % P
    return W

def prefix_coefficients(K, N, l, d, k, rest, order):
    """all coefficients of z_1^{e_1}...z_k^{e_k}, 0 <= e_i <= d, at fixed values of the other electrons.
    Array of shape (d+1,)*k + (order+1,). Uses only the definition of the correlator."""
    grid = np.array(list(itertools.product(range(1, d + 2), repeat=k)), dtype=np.int64)
    Z = np.concatenate([grid, np.tile(np.array(rest, dtype=np.int64).reshape(1, -1), (len(grid), 1))], axis=1)
    A = psi_series(K, N, l, Z, order).reshape((d + 1,) * k + (order + 1,)); W = inv_vandermonde(d)
    for ax in range(k):
        B = np.moveaxis(A, ax, 0); C = np.zeros_like(B)
        for e in range(d + 1):
            for i in range(d + 1): C[e] = (C[e] + W[e, i] * B[i]) % P
        A = np.moveaxis(C, 0, ax)
    return A

def extraction_test(m, p, N, Yp, order=2):
    """compare the walk with the full polynomial of sizes N + R. Returns (agreement, walk coefficient)."""
    K = kmat(m, p); n = len(K); R, c = period(m, p)
    l = [Yp + K[a][a] + a - x for a, x in enumerate(mv(K, N))]; assert min(l) >= 0
    N2 = [x + y for x, y in zip(N, R)]; k = sum(R)
    seq, cur = walk(K, N2, l, k)
    C = cur[tuple(N)]; rest = [101 + 17 * i for i in range(sum(N))]
    d = Yp + c
    A = prefix_coefficients(K, N2, l, d, k, rest, order)
    want = psi_series(K, N, l, np.array([rest], dtype=np.int64), order)[0]
    ok = list(cur) == [tuple(N)] and want.any() and np.array_equal(A[tuple(seq)], C * want % P)
    ok &= all(not A[e].any() for e in itertools.product(range(d + 1), repeat=k) if e > tuple(seq))
    return bool(ok), C

# ---------- CLAIM 1: lattice data ----------
def claim1():
    ok = True; cnt = 0
    for m, *p in PLIST:
        n = len(p) + 1
        for J in (n, n + 2):
            K, M, Y, V0, N, l = family(m, p, J); R, c = period(m, p)
            ok &= all(det([r[:k] for r in K[:k]]) > 0 for k in range(1, n + 1))
            ok &= mv(K, R) == [c] * n and min(R) >= 1
            ch = [Fr(dot(R, x), c) for x in l]
            sp = [dot(x, solve(K, x)) / 2 for x in l]
            ok &= len(set(ch)) == 1 and ch[0] > 0 and ch[0] == sum(solve(K, l[0]))
            ok &= all((s - sp[0]).denominator == 1 for s in sp)
            ok &= all(sp[j] - sp[0] == p[0] * j * j // 2 - j * (M + p[0] - 1) for j in range(J)) and all(x > y for x, y in zip(sp, sp[1:]))
            ok &= len({tuple(x) for x in l}) == J and all(l[j][a] >= J * M + a or a == 0 and l[j][0] >= J * M for j in range(J) for a in range(n))
            ok &= all(x.denominator == 1 for j in range(J) for x in solve(K, [u - v for u, v in zip(l[j], l[0])]))
            qq = p[0] - 2; T = [total_degree(K, N[j], l[j]) for j in range(J)]
            for s in (0, 1, 3):
                Ns = [[x + s * y for x, y in zip(N[j], R)] for j in range(J)]
                Ts = [total_degree(K, Ns[j], l[j]) for j in range(J)]
                ok &= all(Ts[j] - Ts[0] == j * M - j * j - qq * j * (j - 1) // 2 for j in range(J))
                ok &= all(0 <= t - Ts[0] <= (J - 1) * M for t in Ts)
                ok &= all(2 * Ts[j] - sum(Ns[j]) * (Y + s * c) == kappa(Ns[j], l[j]) for j in range(J))
                ok &= all(mv(K, Ns[j])[a] + l[j][a] - K[a][a] - a == Y + s * c for j in range(J) for a in range(n))
            cnt += 1
    report(1, ok, f"lattice data, equal charge, one class, integer spin differences, equal flux: {cnt} families, n = 2..5")

# ---------- CLAIM 2: the walk lemma ----------
def claim2():
    ok = True; cnt = 0; big = 0; bl = 0
    cases = [x for x in PLIST if sum(period(x[0], x[1:])[0]) <= 400] + [(3, 2, 2, 2, 2, 2), (3, 4, 2, 2, 4, 2), (3, 2, 2, 4, 2, 2, 4)]
    for m, *p in cases:
        K = kmat(m, p); n = len(K); R, c = period(m, p)
        Y = random.Random(cnt).randrange(0, 50)
        l = [Y + K[a][a] + a for a in range(n)]                  # start at sizes R, end at sizes 0 with all E_a = Y
        seq, cur = walk(K, R, l, sum(R), supply=False)
        ok &= list(cur) == [(0,) * n]                            # unique content R
        pts, prod, dets = nested(m, p, Y + c)
        ok &= pts == seq and prod != 0 and abs(cur.get((0,) * n, 0)) == abs(prod)
        cnt += 1; big = max(big, sum(R)); bl += len(dets)
    # negative controls: m = 1 and missing derivatives must give zero
    z1 = z2 = True
    for p in ([2], [4], [2, 2], [4, 2]):
        K = kmat(1, p); R, c = period(1, p); l = [5 + K[a][a] + a for a in range(len(K))]
        z1 &= all(v == 0 for v in walk(K, R, l, sum(R), supply=False)[1].values())
        K = kmat(3, p); R, c = period(3, p); l = [5 + K[a][a] + a for a in range(len(K))]
        z2 &= all(v == 0 for v in walk(K, R, l, sum(R), weight=lambda E, a: 1, supply=False)[1].values())
    print(f"  negative controls: m = 1 gives zero: {z1}, derivatives removed gives zero: {z2}")
    # Lemma 3 and Corollary 6 on the full polynomial, expanded from the definition
    ext = []
    for m, p, N, Yp in [(3, [2], [1, 0], 0), (3, [2], [1, 1], 2), (3, [2], [2, 1], 5), (5, [2], [1, 1], 4), (3, [4], [1, 0], 0), (3, [2, 2], [1, 0, 0], 0), (3, [2, 2], [1, 1, 0], 2)]:
        good, C = extraction_test(m, p, N, Yp); ok &= good and C != 0; ext.append(C)
        if not good: print("  extraction failed", m, p, N)
    good, C = extraction_test(1, [2], [1, 0], 1); ok &= good and C == 0     # control: m = 1, coefficient zero although the inner correlator is not zero
    print(f"  leading coefficient of the full polynomial equals the walk value C = {ext}, larger prefixes vanish, m = 1 gives {C}")
    report(2, ok and z1 and z2, f"walk coefficient = +-product of {bl} nonzero nested determinants in {cnt} cases, longest word {big}")

# ---------- CLAIM 3: triangularity at the base sizes ----------
def part3a():
    ok = True; cnt = 0
    for m, *p in PLIST:
        n = len(p) + 1; J = n + 1; K, M, Y, V0, N, l = family(m, p, J); d = p[0] - 1
        for js in range(1, J):
            L = js + (js - 1) * d + 1; Mr = M - L
            seq, cur = walk(K, N[js], l[js], L)
            ok &= list(cur) == [(Mr,) + (0,) * (n - 1)] and abs(cur[(Mr,) + (0,) * (n - 1)]) == (m - 1) ** js
            ok &= Mr >= 1 and l[js][0] * Mr >= (J - 1) * M
            ok &= all(walk(K, N[j], l[j], L)[0] < seq for j in range(js))
            cnt += 1
    print(f"  leading prefix of generator j beats all smaller j, coefficient +-(m-1)^j: {cnt} cases: {ok}")
    return ok

# ---------- CLAIM 3, second part: independence of the full correlators, exact ranks ----------
def part3b():
    ok = True; txt = []
    # (m, p, J, s, highest order). These are the families of the theorem, evaluated from formula (2) without the walk.
    # The highest order exceeds the largest difference of total degrees, so rows of equal degree from all generators are compared.
    for m, p, J, s, order in [(3, [2], 2, 0, 6), (3, [2], 2, 1, 6), (3, [4], 2, 0, 9), (5, [2], 2, 0, 6), (3, [2], 3, 0, 10), (3, [2, 2], 3, 0, 10), (3, [2, 2], 3, 1, 10), (3, [4, 2], 2, 1, 9)]:
        K, M, Y, V0, N, l = family(m, p, J); R, c = period(m, p)
        Ns = [[x + s * y for x, y in zip(N[j], R)] for j in range(J)]
        ne = sum(Ns[0]); ns = J * (order + 1) + 4
        Z = points(ns, ne, 7)
        rows = np.concatenate([psi_series(K, Ns[j], l[j], Z, order).T for j in range(J)])
        r = rank_mod(rows); ok &= r == J * (order + 1) and order <= min(kappa(Ns[j], l[j]) for j in range(J))
        T = [total_degree(K, Ns[j], l[j]) for j in range(J)]; gap = max(T) - min(T); ok &= order >= gap + 1
        full = sum(1 for d in range(max(T) + 1) if all(0 <= t - d <= order for t in T)); ok &= full >= 2
        txt.append(f"m={m} p={p} J={J} s={s} sizes={Ns}: rank {r}/{J*(order+1)}, orders 0..{order}, largest degree gap {gap}, degrees with all generators {full}")
        # negative control: a repeated generator must lower the rank
        ok &= rank_mod(np.concatenate([rows, rows[:1]])) == r
    # negative control: one electron only. The generators are then derivatives of one another.
    K = kmat(3, [2]); V = [12, 13]; l1 = [v - k for v, k in zip(V, [3, 2])]; l2 = [v - k for v, k in zip(V, [2, 3])]
    Z = points(12, 1, 3)
    A = np.concatenate([psi_series(K, [1, 0], l1, Z, 3).T, psi_series(K, [0, 1], l2, Z, 3).T])
    r1 = rank_mod(A); ok &= r1 < 8
    print("  " + "\n  ".join(txt)); print(f"  negative control, one electron: rank {r1} of 8")
    return ok

# ---------- CLAIM 3, third part: all derivative orders up to kappa ----------
def part3c():
    ok = True; txt = []
    # The first case is the family of the theorem (J = 2, s = 0). The other three use smaller Y and other sizes with equal highest powers.
    cases = [(3, [2], None, None), (3, [2], [[3, 0], [2, 1]], 11), (3, [4], [[3, 0], [2, 1]], 11), (3, [2, 2], [[2, 1, 0], [2, 0, 1]], 12)]
    for m, p, sizes, Y in cases:
        thm = sizes is None
        if thm:
            K, M, Y, V0, sizes, l = family(m, p, 2); n = len(K)
        else:
            K = kmat(m, p); n = len(K); V0 = [Y + K[a][a] + a for a in range(n)]
            l = [[v - x for v, x in zip(V0, mv(K, S))] for S in sizes]
        order = max(dot(l[j], sizes[j]) for j in range(2)); Z = points(2 * order + 12, sum(sizes[0]), 5)
        F = [psi_series(K, sizes[j], l[j], Z, order).T for j in range(2)]
        T = [total_degree(K, sizes[j], l[j]) for j in range(2)]; kp = [kappa(sizes[j], l[j]) for j in range(2)]
        nz = [max(k for k in range(order + 1) if F[j][k].any()) for j in range(2)]
        ok &= all(nz[j] >= kp[j] and all(F[j][k].any() for k in range(kp[j] + 1)) for j in range(2))
        A = np.concatenate([F[j][:kp[j] + 1] for j in range(2)]); r = rank_mod(A); ok &= r == len(A)
        txt.append(f"{'theorem family' if thm else 'smaller Y'}, m={m} p={p} sizes={sizes} Y={Y}: orders up to {kp}, rank {r}/{len(A)}, highest nonzero order {nz}")
    print("  " + "\n  ".join(txt))
    return ok

def claim3():
    ok = part3a() & part3b() & part3c()
    report(3, ok, "large common charge, every K: triangular base, exact ranks above the degree gaps, all orders up to kappa_j")

# ---------- CLAIM 4: n generators at charge (p-1)e/q when p_1 = ... = p_(n-2) = 2, p_(n-1) = p ----------
def natural(K, m):
    """hole vectors l^a = (K - (m-1) t t^T) e_a"""
    n = len(K); return [[K[b][a] - (m - 1) for b in range(n)] for a in range(n)]

def natural_rank(m, p, Ns):
    K = kmat(m, p); n = len(K); L = natural(K, m); S = [[Ns[b] - (a == b) for b in range(n)] for a in range(n)]
    od = [dot(L[a], S[a]) for a in range(n)]; Z = points(sum(od) + n + 6, sum(S[0]), 3)
    A = np.concatenate([psi_series(K, S[a], L[a], Z, od[a]).T for a in range(n)])
    return rank_mod(A), len(A)

def poly_mul(f, g):
    h = {}
    for a, x in f.items():
        for b, y in g.items():
            k = tuple(i + j for i, j in zip(a, b)); h[k] = h.get(k, 0) + x * y
    return {k: v for k, v in h.items() if v}

def fischer(f, g):
    r = 0
    for k, v in f.items():
        if k in g:
            w = v * g[k]
            for e in k: w *= rising(0, e)
            r += w
    return r

def claim4():
    ok = True; cnt = 0
    for m in (3, 5, 7):
        for n in (2, 3, 4, 5):
            for last in (2, 4, 6, 8):
                p = [2] * (n - 2) + [last]; K = kmat(m, p); R, c = period(m, p); L = natural(K, m)
                ok &= R == [last - 1] * (n - 1) + [1] and all(dot(R, x) == last - 1 and min(x) >= 0 for x in L)
                ok &= L == [[(last - 1 if b == n - 1 else 1) if a == b else 0 for b in range(n)] for a in range(n)]
                sp = [dot(x, solve(K, x)) / 2 for x in L]; ok &= [x - sp[0] for x in sp] == [0] * (n - 1) + [(last - 2) // 2]
                ok &= all(x.denominator == 1 for a in range(n) for x in solve(K, [u - v for u, v in zip(L[a], L[0])]))
                cnt += 1
    print(f"  lattice data of the vectors at charge (p-1)e/q: {cnt} matrices: {ok}")
    for n, g in ((2, 2), (2, 4), (3, 2)):                       # Fischer identity behind the cluster lemma
        D = {(0,) * n: 1}
        for i in range(n):
            for j in range(i + 1, n):
                D = poly_mul(D, {tuple(int(t == i) for t in range(n)): 1, tuple(int(t == j) for t in range(n)): -1})
        pw = [{(0,) * n: 1}]
        for _ in range(g): pw.append(poly_mul(pw[-1], D))
        dd = {}
        for a, x in D.items():
            for b, y in pw[g].items():
                if all(j >= i for i, j in zip(a, b)):
                    v = x * y
                    for i, j in zip(a, b): v *= rising(0, j) // rising(0, j - i)
                    k = tuple(j - i for i, j in zip(a, b)); dd[k] = dd.get(k, 0) + v
        fo = fischer(dd, pw[g - 1]) == fischer(pw[g], pw[g]) > 0; ok &= fo
        print(f"  V(d)V^g for {n} variables, g={g}: nonzero, <V(d)V^g, V^(g-1)> = <V^g, V^g>: {fo}")
    good = [(3, [2], [2, 1]), (3, [2], [4, 3]), (5, [2], [3, 2]), (3, [2, 2], [3, 2, 1]), (3, [4], [4, 1]), (3, [4], [6, 2]), (5, [4], [4, 1]), (3, [6], [6, 1]), (3, [2, 4], [4, 3, 1])]
    for m, p, Ns in good:
        r, t = natural_rank(m, p, Ns); ok &= r == t == dot(Ns, [1] * (len(Ns) - 1) + [p[-1] - 1]) - (p[-1] - 1) + 1     # sum over a of l^a.(N*-e_a) + 1
        print(f"  m={m} p={p} N*={Ns}: charge {p[-1]-1}e/{period(m,p)[1]}, all nonzero orders, rank {r}/{t}")
    for m, p, Ns in [(3, [2], [1, 2]), (3, [2, 2], [1, 1, 1])]:  # controls: sizes that are not strictly decreasing
        r, t = natural_rank(m, p, Ns); ok &= r < t
        print(f"  negative control, too small and not strictly decreasing N*={Ns}: rank {r} of {t}")
    r, t = natural_rank(3, [4, 2], [6, 1, 1]); print(f"  observation only, outside the proved class: m=3 p=[4, 2] N*=[6, 1, 1], charge {period(3,[4,2])[0][0]}e/{period(3,[4,2])[1]}: rank {r}/{t}")
    report(4, ok, "n generators at charge (p-1)e/q for p_1=...=p_(n-2)=2, p_(n-1)=p. This is the smallest charge e/q when all p_j = 2")

# ---------- CLAIM 5: hole vectors with a negative entry are singular ----------
def laurent(K, N, l, rest, order, W):
    """coefficients in t of t^W * (Taylor coefficients in eta at 0) at z_1 = t, other electrons at the rows of rest"""
    n = len(K); D = W + max(mv(K, N)[a] + l[a] - K[a][a] - a for a in range(n) if N[a]); t = np.arange(1, D + 2, dtype=np.int64)
    Z = np.array([[x] + list(r) for r in rest for x in t], dtype=np.int64)
    F = psi_series(K, N, l, Z, order).reshape(len(rest), D + 1, order + 1)
    F = F * np.array([pow(int(x), W, P) for x in t], dtype=np.int64).reshape(1, -1, 1) % P
    V = inv_vandermonde(D); C = np.zeros((len(rest), D + 1, order + 1), dtype=np.int64)
    for e in range(D + 1):
        for i in range(D + 1): C[:, e] = (C[:, e] + V[e, i] * F[:, i]) % P
    return C

def pole_test(m, p, N, l):
    """leading Laurent coefficient at z_1 = eta against the reduced correlators, and nonzero"""
    K = kmat(m, p); n = len(K); neg = [a for a in range(n) if l[a] < 0]; W = max(a - l[a] for a in neg)
    rest = points(2, sum(N) - 1, 11); C = laurent(K, N, l, rest, 0, W + 1); want = np.zeros(2, dtype=np.int64)
    for a in neg:
        if a - l[a] == W:
            w = 1
            for i in range(a): w *= l[a] - i
            w *= (-1) ** (sum(N[:a]) + K[a][a] * (N[a] - 1))
            N1 = [x - (b == a) for b, x in enumerate(N)]; l1 = [x + K[b][a] for b, x in enumerate(l)]
            want = (want + w * psi_series(K, N1, l1, rest, 0)[:, 0]) % P
    return bool(want.any() and not C[:, 0].any() and np.array_equal(C[:, 1, 0], want)), W

def claim5():
    ok = True; txt = []
    # unit charge: c = q, gcd(|R|, c) = 1, and nonnegative vectors of charge e/q
    for m, *p in PLIST:
        R, c = period(m, p); K = kmat(m, p); n = len(K); ok &= det(K) == c and np.gcd(sum(R), c) == 1
        ones = sum(1 for x in R if x == 1); ok &= (ones == n) == all(x == 2 for x in p)
    for m, p, N, l in [(3, [4], [5, 2], [1, -2]), (3, [4], [6, 2], [1, -2]), (3, [4], [6, 1], [-1, 4]), (3, [4], [5, 2], [2, -5]), (5, [4], [4, 1], [1, -2]), (3, [6], [6, 1], [1, -4]),
                       (3, [4], [5, 2], [1, -1]), (3, [2, 4], [4, 3, 1], [1, 0, -2]), (3, [2, 4], [4, 2, 1], [-1, 1, 1]), (3, [2, 2], [3, 2, 1], [-1, -2, 4]), (3, [2, 2], [3, 2, 1], [0, -1, 2])]:
        good, W = pole_test(m, p, N, l); ok &= good; txt.append(f"p={p} l={l} N={N} order {W}")
        if not good: print("  pole test failed", m, p, N, l)
    print("  exact pole order at z_1 = eta, coefficient equal to the reduced correlators and nonzero:\n    " + "\n    ".join(txt))
    # combinations at level two: principal parts of all vectors with u != 0 and their derivatives are independent
    for m, p, N0, d, U in [(3, [4], [6, 2], 1, (-1, 1)), (3, [4], [6, 2], 2, (-1, 1)), (3, [4], [7, 2], 1, (-2, -1, 1)), (3, [6], [6, 1], 3, (-1, 1))]:
        K = kmat(m, p); vec = lambda u: [u, d - (p[0] - 1) * u]; siz = lambda u: [N0[0] - u, N0[1] + u]; order = 3
        T = {u: total_degree(K, siz(u), vec(u)) for u in U + (0,)}
        om = {u: (1 - vec(u)[1] if u > 0 else -u) for u in U}; g = lambda w: w * (d - 1) - p[0] * w * (w + 1) // 2
        ok &= len({om[u] + T[u] - g(u - 1 if u > 0 else u) for u in U}) == 1
        W = max(om.values()) + order; rest = points(8, sum(N0) - 1, 13); rows = []
        U2 = [u for u in U if min(siz(u)) >= 0]
        for u in U2:
            C = laurent(K, siz(u), vec(u), rest, order, W); rows += [C[:, :W, k].reshape(-1) for k in range(order + 1)]
        r = rank_mod(rows); ok &= r == len(rows)
        z = laurent(K, N0, vec(0), rest, order, W)[:, :W]; ok &= not z.any()          # control: (0,d) has no pole
        print(f"  m={m} p={p} charge {d}e/{period(m,p)[1]}: principal parts for u in {U2}, orders 0..{order}: rank {r}/{len(rows)}, vector (0,{d}) has no pole")
    for q1 in range(4, 12, 2):                                                          # nonnegative vectors below (p-1)e/q
        for d in range(1, q1): ok &= sum(1 for a in range(d + 1) for b in range(d + 1) if (q1 - 1) * a + b == d) == (1 if d < q1 - 1 else 2)
    report(5, ok, "vectors with a negative entry are singular. At level two with p>=4 there is one generator at each charge below (p-1)e/q, for example at e/11 for 4/11, and two at (p-1)e/q")


# ---------- CLAIM 6: m = 1 ----------
def claim6():
    ok = True
    for r in (1, 2, 3, 4):
        for p in itertools.product((2, 4, 6), repeat=r):
            R, c = period(1, p); ok &= sum(R) > c                 # filling |R|/c > 1
            R, c = period(3, p); ok &= sum(R) < c
    K = kmat(1, [2]); Z = points(5, 5, 9); l = [1, 1]
    # sizes (2,3) and (3,2): largest exponent below N_e - 1 = 4, so the correlator is zero
    for N in ([2, 3], [3, 2]):
        E = [mv(K, N)[a] + l[a] - K[a][a] - a for a in range(2)]
        ok &= max(E) < 4 and not psi_series(K, N, l, Z, 1).any()
    ok &= psi_series(kmat(3, [2]), [3, 2], l, Z, 1).any()          # control: m = 3 is not zero
    # size of the common charge at nu = 2/5
    l0 = family(3, [2], 2)[5][0]; R, c = period(3, [2]); ch = Fr(dot(R, l0), c); ok &= ch == Fr(27, 5) and l0 == [11, 16]
    report(6, ok, f"m = 1 has filling above 1 and its correlators vanish. Common charge of the general construction (claim 3) at nu = 2/5: {ch} e")

if __name__ == "__main__":
    for f in (claim1, claim2, claim3, claim4, claim5, claim6): f()
    print("ALL CLAIMS PASS" if not FAILS else f"FAILED: {FAILS}")
    sys.exit(1 if FAILS else 0)
