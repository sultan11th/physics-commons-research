"""Checks for: the constraint group C of a planon-modular fracton order is the Pontryagin dual of W_1.
Run: python3 -I verify.py     (numpy only, exact arithmetic modulo p or modulo n)
Everything in Part A starts from stabilizer matrices only. Nothing in it uses the theorem."""
import itertools, sys, time
import numpy as np

T0 = time.time()
OK = {}


def report(k, good, text):
    OK[k] = bool(good)
    print("CLAIM %d: %s  %s" % (k, "PASS" if good else "FAIL", text), flush=True)


# ---------- linear algebra over GF(p) ----------
def rref(A, p):
    A = np.array(A, dtype=np.int64) % p
    piv, r = [], 0
    for c in range(A.shape[1]):
        if r == A.shape[0]:
            break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        k = r + nz[0]
        if k != r:
            A[[r, k]] = A[[k, r]]
        A[r] = A[r] * pow(int(A[r, c]), -1, p) % p
        rows = np.nonzero(A[:, c])[0]
        rows = rows[rows != r]
        A[rows] = (A[rows] - np.outer(A[rows, c], A[r])) % p
        piv.append(c)
        r += 1
    return A[:r], piv


def rank(A, p):
    A = np.array(A, dtype=np.int64)
    return 0 if A.size == 0 else len(rref(A, p)[1])


def nullspace(A, p):
    R, piv = rref(A, p)
    n = A.shape[1]
    free = [c for c in range(n) if c not in set(piv)]
    N = np.zeros((len(free), n), dtype=np.int64)
    for i, c in enumerate(free):
        N[i, c] = 1
        N[i, piv] = (-R[:, c]) % p
    return N


def solve(A, b, p):
    R, piv = rref(np.concatenate([A, b.reshape(-1, 1)], axis=1), p)
    n = A.shape[1]
    if n in piv:
        return None
    x = np.zeros(n, dtype=np.int64)
    x[piv] = R[:, n]
    return x


# ---------- invariants of a cokernel over Z_n, n = p^k ----------
def coker_type(rows, ncols, p, k):
    """Z_n^ncols / row span: sorted list of exponents e>0 with a summand Z_{p^e}."""
    n = p ** k
    A = np.array(rows, dtype=np.int64).reshape(-1, ncols) % n
    out = []
    for e in range(k):
        while True:
            hit = np.argwhere(A % p ** (e + 1) != 0)
            if len(hit) == 0:
                break
            i, j = hit[0]
            inv = pow(int(A[i, j]) // p ** e, -1, n)
            A[i] = A[i] * inv % n
            A = (A - np.outer(A[:, j] // p ** e, A[i])) % n
            A = np.delete(A, i, 0)
            A = np.delete(A, j, 1)
            out.append(e)
        if A.shape[1] == 0:
            break
    out += [k] * A.shape[1]
    return sorted(x for x in out if x > 0)


# ---------- Laurent polynomial vectors: dict {(component, (i,j,k)): coefficient} ----------
def add(a, b, c, p):
    r = dict(a)
    for m, v in b.items():
        w = (r.get(m, 0) + c * v) % p
        if w:
            r[m] = w
        else:
            r.pop(m, None)
    return r


def tr(a, t):
    return {(c, (e[0] + t[0], e[1] + t[1], e[2] + t[2])): v for (c, e), v in a.items()}


def box(lo, hi):
    return list(itertools.product(range(lo, hi + 1), repeat=3))


class Code:
    """stabs: list of Laurent vectors in P = R^{2q} (components 0..q-1 are X, q..2q-1 are Z)."""

    def __init__(s, name, p, q, stabs, planes, g, N):
        s.name, s.p, s.q, s.stabs, s.planes, s.g, s.N = name, p, q, stabs, planes, g, N
        s.t = len(stabs)
        # syndrome of the basis Pauli v_c at the origin: generator i translated by tau has commutator with v_c
        s.syn = []
        for c in range(2 * q):
            d = {}
            for i, st in enumerate(stabs):
                for (cc, e), v in st.items():
                    if cc == (c + q) % (2 * q):
                        sg = 1 if cc < q else -1
                        key = (i, (-e[0], -e[1], -e[2]))
                        d[key] = (d.get(key, 0) + sg * v) % p
            s.syn.append({k: v for k, v in d.items() if v})

    def M(s, v):
        r = {}
        for (c, e), a in v.items():
            r = add(r, tr(s.syn[c], e), a, s.p)
        return r

    def sigma(s, l):
        r = {}
        for (i, e), a in l.items():
            r = add(r, tr(s.stabs[i], e), a, s.p)
        return r

    def commuting(s):
        return all(not s.M(st) for st in s.stabs)


def lin(cols, p, target=None):
    """matrix with the given sparse columns, and optionally the right-hand side"""
    idx = {}
    for c in cols + ([target] if target is not None else []):
        for k in c:
            idx.setdefault(k, len(idx))
    A = np.zeros((max(1, len(idx)), len(cols)), dtype=np.int64)
    for j, c in enumerate(cols):
        for k, v in c.items():
            A[idx[k], j] = v
    if target is None:
        return A % p
    b = np.zeros(A.shape[0], dtype=np.int64)
    for k, v in target.items():
        b[idx[k]] = v
    return A % p, b % p


def find_planons(C, plane, eb, vb):
    """all e supported in the box eb with (t_i-1)e = M v_i, v_i in the box vb. Returns loops l with sigma(l)=(t2-1)v1-(t1-1)v2"""
    p, (t1, t2) = C.p, plane
    eb_, vb_ = box(*eb), box(*vb)
    cols, lab = [], []
    for i in range(C.t):
        for e in eb_:
            x = {(i, e): 1}
            c = {}
            for w, t in enumerate((t1, t2)):
                for (a, b), v in add(tr(x, t), x, -1, p).items():
                    c[(w, a, b)] = v
            cols.append(c)
            lab.append(("e", i, e))
    for w in range(2):
        for c0 in range(2 * C.q):
            for e in vb_:
                cols.append({(w, a, b): (-v) % p for (a, b), v in tr(C.syn[c0], e).items()})
                lab.append((w, c0, e))
    K = nullspace(lin(cols, p), p)
    ne = C.t * len(eb_)
    K = rref(K, p)[0]
    K = K[np.any(K[:, :ne] != 0, axis=1)]
    res = []
    for row in K:
        e, v = {}, [{}, {}]
        for j in np.nonzero(row)[0]:
            if lab[j][0] == "e":
                e[(lab[j][1], lab[j][2])] = int(row[j])
            else:
                v[lab[j][0]][(lab[j][1], lab[j][2])] = int(row[j])
        res.append((e, v))
    return res


def loops_of(C, vs, plane, lb):
    """for each pair v the l in L = R^t with sigma(l) = (t2-1)v1-(t1-1)v2 (None if l does not fit in the box lb)"""
    p, (t1, t2) = C.p, plane
    ws = [add(add(tr(v[0], t2), v[0], -1, p), add(tr(v[1], t1), v[1], -1, p), -1, p) for v in vs]
    lab = [(i, e) for i in range(C.t) for e in lb]
    n = len(lab)
    R, piv = rref(lin([tr(C.stabs[i], e) for i, e in lab] + ws, p), p)
    bad = [r for r, c in enumerate(piv) if c >= n]
    good = [(r, c) for r, c in enumerate(piv) if c < n]
    out = []
    for k in range(len(ws)):
        if any(R[r, n + k] for r in bad):
            out.append(None)
            continue
        l = {lab[c]: int(R[r, n + k]) for r, c in good if R[r, n + k]}
        assert add(C.sigma(l), ws[k], -1, p) == {}
        out.append(l)
    return out


def normal(plane):
    return tuple(int(x) for x in np.cross(plane[0], plane[1]))


class Plane:
    """orientation with basis t1,t2, completed by t3 to a basis of T. Planons are taken fixed by t1^m, t2^m."""

    def __init__(s, t1, t2, t3, m, g, N):
        B = np.array([t1, t2, t3]).T
        d = int(round(np.linalg.det(B)))
        assert abs(d) == 1
        if int(round(np.linalg.det(np.array([t1, t2, g])))) < 0:   # common orientation: det(t1,t2,g) > 0
            t1, t2 = t2, t1
            B = np.array([t1, t2, t3]).T
        s.inv = np.rint(np.linalg.inv(B)).astype(int)
        assert np.array_equal(s.inv @ B, np.eye(3, dtype=int))
        s.t1, s.t2, s.m = tuple(m * x for x in t1), tuple(m * x for x in t2), m
        gc = s.inv @ np.array(g)
        assert gc[2] != 0 and N % m == 0
        s.L = abs(int(gc[2])) * N              # T/<t1^m,t2^m,g^N> = Z_L x Z_m x Z_m
        s.size = s.L * m * m

    def key(s, e, L=None):
        a, b, c = (int(x) for x in s.inv @ np.array(e))
        return (c if L is None else c % L, a % s.m, b % s.m)

    def num(s, k):
        return (k[0] * s.m + k[1]) * s.m + k[2]


def analyse(C, eb, vb, lb, mult, wbox, log=True):
    """C, W_1 and the pairing chi_x(q) = sum_a sum_k <g^{kN}(ux)_a, q_a>_a, all from the stabilizer matrices."""
    p, N = C.p, C.N
    NN = N * mult
    planes = [Plane(*pl, C.g, NN) for pl in C.planes]
    planons = []
    for a, P in enumerate(planes):
        cand = find_planons(C, (P.t1, P.t2), eb, vb)
        rows, keep = [], []
        for (e, v), l in zip(cand, loops_of(C, [v for _, v in cand], (P.t1, P.t2), box(*lb))):
            assert l is not None, "loop outside the box"
            lam = {}
            for (j, pos), c in l.items():
                lam[(j, P.key(pos))] = (lam.get((j, P.key(pos)), 0) + c) % p
            lam = {k: c for k, c in lam.items() if c}
            if lam:
                keep.append((e, v, lam))
        cols = [k[2] for k in keep]
        if cols:
            piv = rref(lin(cols, p), p)[1]           # loops independent over GF(p)
            # drop a candidate if its loop charge is a combination of translates of the kept ones (no periodicity used)
            gens = []
            hs = [k[0] for j in piv for (_, k) in cols[j]]
            H = max(hs) - min(hs) + 2
            for j in sorted(piv, key=lambda j: len(cols[j])):
                shifted = [{(i, (k[0] + c, (k[1] + x) % P.m, (k[2] + y) % P.m)): v for (i, k), v in lam.items()}
                           for (_, _, lam) in gens for c in range(-H, H + 1) for x in range(P.m) for y in range(P.m)]
                if shifted:
                    A, b = lin(shifted, p, cols[j])
                    if solve(A, b, p) is not None:
                        continue
                gens.append(keep[j])
            planons.append(gens)
        else:
            planons.append([])
    # plane charges of the translated elementary excitations, on the finite quotient modulo g^NN
    S2 = NN * int(np.lcm.reduce([P.L // NN for P in planes]))
    blocks = []
    pos = list(itertools.product(range(S2), repeat=3))
    for P, gens in zip(planes, planons):
        blk = np.zeros((C.t * len(pos), len(gens) * P.size), dtype=np.int64)
        for gi, (_, _, lam) in enumerate(gens):
            for (j, k), c in lam.items():
                for si, s in enumerate(pos):
                    ks = P.key(s)        # <tau p, s e_j> = lam[j, s - tau]
                    kk = ((ks[0] - k[0]) % P.L, (ks[1] - k[1]) % P.m, (ks[2] - k[2]) % P.m)
                    blk[j * len(pos) + si, gi * P.size + P.num(kk)] += c
        blocks.append(blk % p)
    rk = [rank(b, p) for b in blocks]
    dimC = sum(rk) - rank(np.concatenate(blocks, axis=1), p)
    # W_1 = E / (im M + planons), on the torus T/S2 T
    def vec(x):
        r = np.zeros(C.t * S2 ** 3, dtype=np.int64)
        for (i, e), c in x.items():
            r[i * S2 ** 3 + ((e[0] % S2) * S2 + e[1] % S2) * S2 + e[2] % S2] += c
        return r % p
    gensW = [tr(s, t) for s in C.syn for t in pos] + [tr(e, t) for gens in planons for (e, _, _) in gens for t in pos]
    # columns ordered from far to near, so that the free columns (a basis of W_1) sit near the origin
    near = lambda c: sum(d * d for d in (c // S2 // S2 % S2, c // S2 % S2, c % S2))
    order = sorted(range(C.t * S2 ** 3), key=lambda c: (-near(c % S2 ** 3), c))
    RW, piv = rref(np.array([vec(x) for x in gensW])[:, order], p)
    pivset = {order[c] for c in piv}
    dimW = C.t * S2 ** 3 - len(piv)
    # representatives of a basis of W_1: elementary excitations at the non-pivot positions
    reps = []
    for c in range(C.t * S2 ** 3):
        if c not in pivset:
            i, r = divmod(c, S2 ** 3)
            reps.append({(i, (r // S2 // S2, r // S2 % S2, r % S2)): 1})
    # pairing chi
    chi = None
    if reps and wbox:
        cols, lab = [], []
        for a, gens in enumerate(planons):
            for gi, (e, _, _) in enumerate(gens):
                for t in box(*wbox):
                    cols.append(tr(e, t)); lab.append((a, gi, t))
        np_ = len(cols)
        cols += [tr(s, t) for s in C.syn for t in box(*wbox)]
        gN = tuple(N * x for x in C.g)
        rows = []
        for x in reps:
            A, b = lin(cols, p, add(tr(x, gN), x, -1, p))
            sol = solve(A, b, p)
            assert sol is not None, "ux not written by planons in this box"
            row = []
            for a, (P, gens) in enumerate(zip(planes, planons)):
                # functional on the charge vectors of orientation a: coefficient of (gi, tau) summed over g^{kN}
                f = np.zeros(len(gens) * P.size, dtype=np.int64)
                for j in np.nonzero(sol[:np_])[0]:
                    aa, gi, t = lab[j]
                    if aa == a:
                        for k in range(mult):
                            tt = tuple(t[d] + k * gN[d] for d in range(3))
                            f[gi * P.size + P.num(P.key(tt, P.L))] += sol[j]
                row.append(f % p)
            rows.append(row)
        full = np.concatenate(blocks, axis=1)
        kills_S = all(not np.any(full @ np.concatenate(r) % p) for r in rows)
        M = np.array([np.concatenate([b @ f % p for b, f in zip(blocks, r)]) for r in rows])
        chi = (kills_S, rank(M, p))
    if log:
        print("   %-16s p=%d planons per orientation %s  dim C=%d  dim W_1=%d  pairing(kills pi(S), rank)=%s  [%.0fs]" % (
            C.name, p, [len(x) for x in planons], dimC, dimW, chi, time.time() - T0), flush=True)
    return dimC, dimW, chi


# ---------- codes ----------
def xcube(p, N=1):
    def poly(c, fac, sg=1):
        r = {(c, (0, 0, 0)): sg % p}
        for (ax, s) in fac:                      # multiply by (1 - x_ax^s)
            r = add(r, tr(r, tuple(s if d == ax else 0 for d in range(3))), -1, p)
        return r
    cube = {**poly(0, [(1, 1), (2, 1)]), **poly(1, [(0, 1), (2, 1)]), **poly(2, [(0, 1), (1, 1)])}
    v1 = {**poly(3, [(0, -1)]), **poly(4, [(1, -1)], -1)}
    v2 = {**poly(4, [(1, -1)]), **poly(5, [(2, -1)], -1)}
    X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    return Code("X-cube", p, 3, [cube, v1, v2], [(Y, Z, X, 1), (Z, X, Y, 1), (X, Y, Z, 1)], (1, 1, 1), N)


FCC = np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1]]).T          # columns: basis of the even sublattice


def fcc(v):
    c = np.linalg.solve(FCC, np.array(v, dtype=float))
    r = tuple(int(round(x)) for x in c)
    assert np.array_equal(FCC @ np.array(r), np.array(v))
    return r


def chamon(m=2, N=2):
    st = {}
    for ax in range(3):
        for s in (1, -1):
            d = [1, 0, 0]
            d[ax] += s                           # stabilizer centred at (1,0,0), qubits on the even sublattice
            e = fcc(d)
            if ax != 2:
                st[(0, e)] = 1
            if ax != 0:
                st[(1, e)] = 1
    pl = []
    for n in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
        vs = [v for v in itertools.product((-1, 0, 1), repeat=3) if sum(map(abs, v)) == 2]
        inp = [v for v in vs if np.dot(v, n) == 0]
        out = [v for v in vs if np.dot(v, n) == 2][0]
        t1 = inp[0]
        t2 = [v for v in inp if np.any(np.cross(v, t1))][0]
        pl.append((fcc(t1), fcc(t2), fcc(out), m))
    return Code("Chamon", 2, 1, [st], pl, (1, 1, -1), N)


def checkerboard(m=1, N=1):
    xs, zs = {}, {}
    for d in itertools.product((0, 1), repeat=3):
        par = sum(d) % 2
        e = fcc(d if par == 0 else (d[0] - 1, d[1], d[2]))
        xs[(par, e)] = 1
        zs[(2 + par, e)] = 1
    pl = []
    for t1, t2, t3 in (((0, 1, 1), (0, 1, -1), (1, 1, 0)), ((1, 0, 1), (1, 0, -1), (1, 1, 0)), ((1, 1, 0), (1, -1, 0), (1, 0, 1))):
        pl.append((fcc(t1), fcc(t2), fcc(t3), m))
    return Code("checkerboard", 2, 2, [xs, zs], pl, (0, 1, 1), N)


# ---------- composite n: elimination over Z_n, n = p^k ----------
def val(x, p, k):
    v = np.full(x.shape, k)
    for e in range(k - 1, -1, -1):
        v[x % p ** (e + 1) != 0] = e
    return v


def elim_n(A, p, k, ncols):
    """row operations only, pivots of least valuation in the first ncols columns. Returns matrix and [(row, col, e)]"""
    n = p ** k
    A = np.array(A, dtype=np.int64) % n
    piv, r = [], 0
    for e in range(k):
        c = 0
        while c < ncols and r < A.shape[0]:
            hit = np.nonzero(A[r:, c] % p ** (e + 1))[0]
            if len(hit) == 0:
                c += 1
                continue
            i = r + hit[0]
            A[[r, i]] = A[[i, r]]
            A[r] = A[r] * pow(int(A[r, c]) // p ** e, -1, n) % n
            rows = np.nonzero(A[:, c])[0]
            rows = rows[(rows > r)]
            A[rows] = (A[rows] - np.outer(A[rows, c] // p ** e, A[r])) % n
            piv.append((r, c, e))
            r += 1
            c += 1
    return A, piv


def solve_n(cols, rhs, p, k):
    """solutions x of cols*x = b over Z_n for each sparse b in rhs (None if there is none)"""
    n, nc = p ** k, len(cols)
    M = lin(cols + rhs, n)
    A, piv = elim_n(M, p, k, nc)
    out = []
    for j in range(len(rhs)):
        b = A[:, nc + j].copy()
        x = np.zeros(nc, dtype=np.int64)
        ok = not np.any(b[len(piv):])
        for r, c, e in reversed(piv):
            if not ok:
                break
            s = int(b[r] - A[r, :nc] @ x) % n
            if s % p ** e:
                ok = False
            x[c] = s // p ** e
        if ok:
            ok = not np.any((M[:, :nc] @ x - M[:, nc + j]) % n)
        out.append(x if ok else None)
    return out


def order_exp(rows, p, k):
    """log_p of the order of the subgroup of Z_n^m spanned by the rows"""
    rows = np.array(rows, dtype=np.int64)
    return k * rows.shape[1] - sum(coker_type(rows, rows.shape[1], p, k))


def quotient_type(V, U, p, k):
    """type of (span V)/(span U) for U inside V: |p^i V + U| / |U| for all i"""
    base = order_exp(U, p, k)
    ord_ = [order_exp(np.concatenate([p ** i * V, U]), p, k) - base for i in range(k)] + [0]
    # ord_[i]-ord_[i+1] = number of summands of exponent > i
    cnt = [ord_[i] - ord_[i + 1] for i in range(k)] + [0]
    return sorted(e for e in range(1, k + 1) for _ in range(cnt[e - 1] - cnt[e]))


def xcube_composite(p, k):
    """X-cube over Z_n from its stabilizers. Candidate planons (1-x_a) * (small combination of elementary excitations)."""
    n = p ** k
    C = xcube(n)
    assert C.commuting()
    S2 = 2
    pos = list(itertools.product(range(S2), repeat=3))
    vb, lb = box(-1, 2), box(-2, 4)
    planons, blocks, off = [], [], 0
    combos = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1), (0, 1, n - 1), (0, 1, 2)]
    for pl in C.planes:
        P = Plane(*pl, C.g, S2)
        ax = int(np.nonzero(np.array(normal(pl)))[0][0])
        ea = tuple(int(d == ax) for d in range(3))
        cols = [tr(s, e) for s in C.syn for e in vb]
        xs = []
        for cb in combos:
            x = {(i, (0, 0, 0)): c for i, c in enumerate(cb) if c}
            xs.append(add(x, tr(x, ea), -1, n))
        rhs = [add(tr(x, t), x, -1, n) for x in xs for t in (P.t1, P.t2)]
        sol = solve_n(cols, rhs, p, k)
        good = [i for i in range(len(xs)) if sol[2 * i] is not None and sol[2 * i + 1] is not None]
        lab = [(c, e) for c in range(6) for e in vb]
        ws = []
        for i in good:
            v = [{lab[j]: int(s[j]) for j in np.nonzero(s)[0]} for s in (sol[2 * i], sol[2 * i + 1])]
            ws.append(add(add(tr(v[0], P.t2), v[0], -1, n), add(tr(v[1], P.t1), v[1], -1, n), -1, n))
        ll = [(i, e) for i in range(3) for e in lb]
        ls = solve_n([tr(C.stabs[i], e) for i, e in ll], ws, p, k)
        assert all(l is not None for l in ls)
        blk = np.zeros((3 * len(pos), len(good) * P.size), dtype=np.int64)
        for gi, l in enumerate(ls):
            for j in np.nonzero(l)[0]:
                (i, e), c = ll[j], int(l[j])
                kk = P.key(e)
                for si, s in enumerate(pos):
                    ks = P.key(s)
                    blk[i * len(pos) + si, gi * P.size + P.num(((ks[0] - kk[0]) % P.L, 0, 0))] += c
        blocks.append(blk % n)
        planons += [xs[i] for i in good]
    zero = [np.zeros_like(b) for b in blocks]
    V = np.concatenate([np.concatenate([blocks[j] if j == a else zero[j] for j in range(3)], axis=1) for a in range(3)])
    typeC = quotient_type(V, np.concatenate(blocks, axis=1), p, k)

    def vec(x):
        r = np.zeros(3 * S2 ** 3, dtype=np.int64)
        for (i, e), c in x.items():
            r[i * 8 + (e[0] % 2) * 4 + (e[1] % 2) * 2 + e[2] % 2] += c
        return r % n
    typeW = coker_type([vec(tr(x, t)) for x in C.syn + planons for t in pos], 24, p, k)
    print("   X-cube           n=%d  type of C %s  type of W_1 %s  [%.0fs]" % (n, [p ** e for e in typeC], [p ** e for e in typeW], time.time() - T0), flush=True)
    return typeC, typeW


# ---------- glued layers: Q_a = G_a[t,1/t], S = {q : (q_a(1))_a in W}, W a subgroup of G = sum_a G_a ----------
# planon q_a = (t-1) q0, <q_a, q'> = constant coefficient of omega_a(q0, conj q'), omega_a alternating and perfect.
def span_set(gens, n, d):
    S = {(0,) * d}
    for g in gens:
        S = {tuple((s[i] + c * g[i]) % n for i in range(d)) for s in S for c in range(n)}
    return S


def type_of(elems, zero_test, n):
    """group type of a finite quotient from the numbers of elements killed by each divisor: returns {m: #killed}"""
    return tuple(sum(1 for x in elems if zero_test(tuple(m * c % n for c in x))) for m in range(1, n + 1) if n % m == 0)


def glued(n, k, gens):
    """k orientations, G_a = Z_n^2 with omega((f,h),(f',h')) = f h' - h f'. Returns data of the glued theory.
    proof.md Section 6: Q_a/S_a = pr_a(W), C = (sum_a pr_a W)/W, W_1 = W, and (D) holds iff W equals its annihilator."""
    d = 2 * k
    W = span_set(gens, n, d)
    pure = all(sum(any(w[2 * a:2 * a + 2]) for a in range(k)) != 1 for w in W)       # no element of W in one G_a
    perp = [x for x in itertools.product(range(n), repeat=d)
            if all(sum(x[2 * a] * y[2 * a + 1] - x[2 * a + 1] * y[2 * a] for a in range(k)) % n == 0 for y in gens)]
    pr = [sorted({w[2 * a:2 * a + 2] for w in W}) for a in range(k)]
    G = [sum(c, ()) for c in itertools.product(*pr)]
    tC = tuple(c // len(W) for c in type_of(G, lambda x: x in W, n))
    tW = type_of(W, lambda x: not any(x), n)
    return dict(D=(set(perp) == W), pure=pure, C=tC, W1=tW, oC=len(G) // len(W), oW=len(W))


def random_isotropic(rng, n, k, maximal):
    d = 2 * k
    om = lambda x, y: sum(x[2 * a] * y[2 * a + 1] - x[2 * a + 1] * y[2 * a] for a in range(k)) % n
    gens = []
    for _ in range(400):
        x = tuple(int(c) for c in rng.integers(0, n, d))
        m = int(rng.choice([c for c in range(1, n) if n % c == 0]))
        x = tuple(m * c % n for c in x)
        if any(x) and all(om(x, y) == 0 for y in gens) and x not in span_set(gens, n, d):
            gens.append(x)
            if len(span_set(gens, n, d)) >= (n ** k if maximal else n ** (k - 1)):
                break
    return gens


def main():
    print("Part A. C, W_1 and the explicit pairing computed from stabilizer matrices only")
    runs = [
        (xcube(2), ((0, 1), (-1, 2), (-2, 4), 2, (-1, 2)), 3),
        (xcube(3), ((0, 1), (-1, 2), (-2, 4), 3, (-1, 3)), 3),
        (xcube(5), ((0, 1), (-1, 2), (-2, 4), 2, (-1, 3)), 3),
        (checkerboard(1, 2), ((0, 1), (-1, 2), (-3, 3), 1, (-2, 3)), 6),
        (chamon(2, 2), ((0, 2), (-3, 4), (-5, 6), 1, (-3, 4)), 4),
    ]
    good2 = good3 = True
    for C, args, want in runs:
        assert C.commuting()
        c, w, chi = analyse(C, *args)
        good3 &= c == w == want
        good2 &= chi == (True, c)
    for p, k in ((2, 2), (2, 3), (3, 2)):
        tc, tw = xcube_composite(p, k)
        good3 &= tc == tw == [k, k, k]

    print("Part B. glued layers, all groups enumerated")
    rng = np.random.default_rng(4933)
    nD = nDbad = nN = nNdiff = 0
    for n, k, trials in ((2, 3, 60), (2, 4, 30), (3, 3, 30), (4, 3, 30), (6, 2, 20)):
        for t in range(trials):
            r = glued(n, k, random_isotropic(rng, n, k, t % 3 != 0))
            if not r["pure"]:
                continue
            if r["D"]:
                nD += 1
                nDbad += r["C"] != r["W1"]
            else:
                nN += 1
                nNdiff += r["C"] != r["W1"]
    for n in (2, 3, 4, 5, 6):            # the X-cube charge data
        r = glued(n, 3, [(1, 0, 1, 0, 1, 0), (0, 1, 0, n - 1, 0, 0), (0, 0, 0, 1, 0, n - 1)])
        nD += 1
        nDbad += not (r["D"] and r["pure"] and r["C"] == r["W1"] and r["oC"] == n ** 3)
    print("   condition (D) true: %d theories, C and W_1 differ in %d.  (D) false: %d theories, C and W_1 differ in %d" % (nD, nDbad, nN, nNdiff))

    bad = []
    for n in (2, 3, 4, 5, 6):            # negative control: fractons kept, of the lineons only the planons kept
        r = glued(n, 3, [(1, 0, 1, 0, 1, 0)])
        bad.append(r["pure"] and not r["D"] and r["oC"] == n ** 2 and r["oW"] == n and r["C"] != r["W1"])
    print("   negative control (constraint violated), n=2..6: groups differ and (D) is false:", bad)

    print()
    report(1, nD >= 40 and nDbad == 0, "Theorem 1 (written proof). Tested: C and W_1 have the same type in all %d enumerated theories with condition (D)" % nD)
    report(2, good2, "Tested only: the explicit pairing of Theorem 1 kills pi(S) and has full rank on 5 codes. Theorem 2, (EDP) => (D), and Lemmas 5, 6 are NOT tested, they rest on the written proof")
    report(3, good3, "Theorem 3 (written proof). Tested: C = W_1 from stabilizers of X-cube (n=2,3,4,5,8,9), checkerboard (n=2), Chamon (n=2)")
    report(4, all(bad), "Abstract theory with C=Z_n^2 and W_1=Z_n violates condition (D) (tested n=2..6, proof in the text). Negative control rejected")
    print("time %.0f s" % (time.time() - T0))
    return 0 if all(OK.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
