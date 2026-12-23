"""Checks every claim of proof.md. Run: python3 -I verify.py  (numpy needed, a few seconds).
One copy: exact rational arithmetic.  Two copies: Newton-Kantorovich test with rigorous rounding bounds."""
import json, os, sys, time
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
U0 = 2.0 ** -53
T0 = time.time()

# ---------------------------------------------------------------- the model (exact)
def tri(v):
    M = [[Fr(0)] * 4 for _ in range(4)]; k = 0
    for i in range(4):
        for j in range(i, 4):
            M[i][j] = M[j][i] = Fr(v[k]); k += 1
    return M
GU = tri([-6, -8, -12, -16, 10, 0, 12, 10, 4, -14])
GV = tri([-12, 8, 4, -12, -4, 4, 4, -12, 8, 28])
P_A = Fr(1, 100)
B = ([[Fr(1, 2), Fr(2, 5)], [Fr(2, 5), Fr(1, 2)]], [[Fr(1, 2), Fr(0)], [Fr(0), Fr(-1, 2)]], [[Fr(0), Fr(6)], [Fr(6), Fr(0)]])
A = ([[Fr(int(i == j), 4) for j in range(4)] for i in range(4)],
     [[(GU[i][j] - 2 * GV[i][j]) / 40 for j in range(4)] for i in range(4)],
     [[(2 * GU[i][j] + GV[i][j]) / 2 for j in range(4)] for i in range(4)])
def dsum(b, a):
    M = [[Fr(0)] * 6 for _ in range(6)]
    for i in range(2):
        for j in range(2): M[i][j] = (1 - P_A) * b[i][j]
    for i in range(4):
        for j in range(4): M[2 + i][2 + j] = P_A * a[i][j]
    return M
S, D1, D2 = (dsum(B[k], A[k]) for k in range(3))

# ---------------------------------------------------------------- exact helpers
def mul(X, Y): return [[sum((x * y for x, y in zip(r, c) if x and y), Fr(0)) for c in zip(*Y)] for r in X]
def add(X, Y, s=1): return [[x + s * y for x, y in zip(r, q)] for r, q in zip(X, Y)]
def scal(c, X): return [[c * x for x in r] for r in X]
def tr2(X, Y): return sum((x * y for r, q in zip(X, zip(*Y)) for x, y in zip(r, q)), Fr(0))
def tr(X): return sum(X[i][i] for i in range(len(X)))
def is_sym(X): return all(X[i][j] == X[j][i] for i in range(len(X)) for j in range(i))
def pd(X):
    """exact test: symmetric X is positive definite (all pivots of Gaussian elimination positive)"""
    if not is_sym(X): return False
    X = [list(r) for r in X]; n = len(X)
    for k in range(n):
        if X[k][k] <= 0: return False
        for i in range(k + 1, n):
            if X[i][k]:
                f = X[i][k] / X[k][k]
                for j in range(i, n): X[i][j] -= f * X[k][j]
                # keep the upper part, and mirror what later columns need
        for i in range(k + 1, n):
            for j in range(i, n): X[j][i] = X[i][j]
    return True
def rat(M): return [[Fr(x) for x in r] for r in M]

# ---------------------------------------------------------------- one copy
def nh_upper(c):
    """exact value of an NH-feasible point (X1, X2, L), or None"""
    X = [rat(c['X1']), rat(c['X2'])]; De = rat(c['Delta'])
    if not all(map(is_sym, X)): return None
    for i in range(2):
        if tr2(S, X[i]) != 0: return None
        for j, D in enumerate((D1, D2)):
            if tr2(D, X[i]) != (1 if i == j else 0): return None
    C = add(mul(X[0], X[1]), mul(X[1], X[0]), -1); n = 6; h = Fr(1, 2)
    big = [[De[i][j] for j in range(n)] + [-h * C[i][j] for j in range(n)] for i in range(n)]
    big += [[h * C[i][j] for j in range(n)] + [De[i][j] for j in range(n)] for i in range(n)]
    if not pd(big): return None
    return sum(tr2(S, add(mul(x, x), De)) for x in X)

def cover(Y, T1, T2, R, lamR, limit=200000):
    """exact proof that Y - 2 x1 T1 - 2 x2 T2 + |x|^2 R > 0 for all real x. lamR: a rational with R >= lamR.
    returns number of squares used, or 0 if the proof fails"""
    n = len(Y)
    if not pd(Y) or not pd(add(R, [[(lamR - Fr(1, 10**9)) * (i == j) for j in range(n)] for i in range(n)], -1)): return 0
    lam = lamR - Fr(1, 10**9)
    t2 = tr2(T1, T1) + tr2(T2, T2)
    r = 1
    while (lam * r / 2) ** 2 < t2: r *= 2        # |x| >= r  =>  |x|^2 lam >= 2|x| sqrt(t2)
    stack = [(Fr(0), Fr(0), Fr(r))]; used = 0
    fl = lambda M: np.array([[float(x) for x in q] for q in M]); fY, f1, f2, fR = map(fl, (Y, T1, T2, R))
    while stack:
        a, b, h = stack.pop(); used += 1
        if used > limit: return 0
        fa, fb, fh = float(a), float(b), float(h)
        # affine part at the four corners. A float test only decides when the exact test is worth trying.
        P = fY - 2 * fa * f1 - 2 * fb * f2 + (fa * fa + fb * fb) * fR
        ok = min(np.linalg.eigvalsh(P - 2 * fh * (s * (f1 - fa * fR) + t * (f2 - fb * fR)))[0] for s in (1, -1) for t in (1, -1)) > 1e-9
        if ok:
            P = add(add(add(Y, scal(2 * a, T1), -1), scal(2 * b, T2), -1), scal(a * a + b * b, R))
            G1 = add(T1, scal(a, R), -1); G2 = add(T2, scal(b, R), -1)
            ok = all(pd(add(add(P, scal(2 * h * s, G1), -1), scal(2 * h * t, G2), -1)) for s in (1, -1) for t in (1, -1))
        if not ok:
            if h < Fr(1, 2**14): return 0
            k = h / 2; stack += [(a + s * k, b + t * k, k) for s in (1, -1) for t in (1, -1)]
    return used

def mi_lower(c, YA=None):
    """exact lower bound on C_MI(1) from multiplier a and matrices Y_B, Y_A, or None"""
    a = rat(c['a']); tot = 2 * (a[0][0] + a[1][1]); cells = []
    for (R, d1, d2), Y, w, lam in ((B, rat(c['YB']), 1 - P_A, Fr(1, 10)), (A, YA or rat(c['YA']), P_A, Fr(1, 4))):
        T = [add(scal(a[i][0], d1), scal(a[i][1], d2)) for i in range(2)]
        k = cover(Y, T[0], T[1], R, lam)
        if not k: return None, cells
        cells.append(k); tot -= w * tr(Y)
    return tot, cells

# ---------------------------------------------------------------- two copies: matrices with error bounds (mid, rad)
# For float products |fl(XY) - XY| <= g(n) |X||Y| with g(n) = n u/(1 - n u), whatever the summation order.
# Bounds themselves are multiplied by UP to absorb their own rounding. No underflow occurs at these magnitudes, TINY covers it.
UP = 1 + 1e-9; TINY = 1e-290
def g(n): return (n + 4) * U0 / (1 - (n + 4) * U0)
def two_copy_sectors():
    f = lambda M: np.array([[float(x) for x in r] for r in M])   # correctly rounded, relative error <= u
    s, d1, d2 = f(S), f(D1), f(D2); n = 6
    def ops(V, W):   # V: list of (i, j, sign) basis vectors (e_ij + sign e_ji)/norm
        out = []
        for terms in ([(s, s)], [(d1, s), (s, d1)], [(d2, s), (s, d2)]):
            M = np.zeros((len(V), len(V))); Ab = M.copy()
            for x, (i, j, e) in enumerate(V):
                for y, (k, l, e2) in enumerate(W):
                    c = (0.5 if i == j else np.sqrt(0.5)) * (0.5 if k == l else np.sqrt(0.5))
                    for p, q in terms:
                        for v in (p[i, k] * q[j, l], e2 * p[i, l] * q[j, k], e * p[j, k] * q[i, l], e * e2 * p[j, l] * q[i, k]):
                            M[x, y] += c * v; Ab[x, y] += c * abs(v)
            out.append((M, UP * 20 * U0 * Ab + TINY * 0))
        return out
    sy = [(i, j, 1) for i in range(n) for j in range(i, n)]; an = [(i, j, -1) for i in range(n) for j in range(i + 1, n)]
    return [ops(sy, sy), ops(an, an)]

def bases(n):
    iu = np.triu_indices(n); ia = np.triu_indices(n, 1)
    Sb = np.zeros((len(iu[0]), n, n)); Ab = np.zeros((len(ia[0]), n, n)); k = np.arange(len(iu[0])); q = np.arange(len(ia[0]))
    Sb[k, iu[0], iu[1]] = 1; Sb[k, iu[1], iu[0]] = 1; Ab[q, ia[0], ia[1]] = 1; Ab[q, ia[1], ia[0]] = -1
    return iu, ia, Sb, Ab

def two_copy_check(c, verbose=False, step=False):
    """Kantorovich test for the square quadratic system of proof.md, Section 4. returns dict or None"""
    a = np.array(c['a']); secs = two_copy_sectors(); data = []; off = 4
    for (R, d1, d2), z in zip(secs, c['sectors']):
        n = len(R[0]); iu, ia, Sb, Ab = bases(n); ns, na = len(Sb), len(Ab)
        X1 = np.zeros((n, n)); X2 = X1.copy(); N = X1.copy()
        for M, v in ((X1, z['X1']), (X2, z['X2'])): M[iu] = v; M.T[iu] = v
        N[ia] = z['N']; N.T[ia] = -np.array(z['N'])
        data.append((R, d1, d2, n, iu, ia, Sb, Ab, ns, na, X1, X2, N, off)); off += 2 * ns + na
    n_all = off; J = np.zeros((n_all, n_all)); Jr = J.copy(); F = np.zeros(n_all); Fa = F.copy(); d = np.ones(n_all); q = np.zeros(n_all)
    F[[0, 3]] = -1; Fa[[0, 3]] = 1; tsz = 0
    for R, d1, d2, n, iu, ia, Sb, Ab, ns, na, X1, X2, N, o in data:
        o1, o2, o3 = o, o + ns, o + 2 * ns
        s1, s2, s3 = slice(o1, o1 + ns), slice(o2, o2 + ns), slice(o3, o3 + na)
        up = lambda M: M[..., iu[0], iu[1]]; ua = lambda M: M[..., ia[0], ia[1]]
        aS, aA = abs(Sb), abs(Ab); ab = abs; gn = UP * g(2 * n + 8)
        # residuals and their absolute versions
        for (sl, Xi, Xo, sg, i) in ((s1, X1, X2, 1, 0), (s2, X2, X1, -1, 1)):
            F[sl] = up((R[0] @ Xi + Xi @ R[0]) / 2 + sg * (N @ Xo - Xo @ N) / 2 - a[i, 0] * d1[0] - a[i, 1] * d2[0])
            m = (ab(R[0]) @ ab(Xi) + ab(Xi) @ ab(R[0])) / 2 + (ab(N) @ ab(Xo) + ab(Xo) @ ab(N)) / 2 + ab(a[i, 0] * d1[0]) + ab(a[i, 1] * d2[0])
            e = (R[1] @ ab(Xi) + ab(Xi) @ R[1]) / 2 + ab(a[i, 0]) * d1[1] + ab(a[i, 1]) * d2[1]
            Fa[sl] = up(m) + up(e) / gn
            # Jacobian
            for (tl, L, sgn, aL, eL) in ((sl, R[0], 1, ab(R[0]), R[1]), (s2 if i == 0 else s1, sg * N, -1, ab(N), 0 * N)):
                J[sl, tl] = up((L @ Sb + sgn * (Sb @ L)) / 2).T
                Jr[sl, tl] = up(gn * (aL @ aS + aS @ aL) + (eL @ aS + aS @ eL)).T
            J[sl, s3] = up(sg * (Ab @ Xo - Xo @ Ab) / 2).T; Jr[sl, s3] = up(gn * (aA @ ab(Xo) + ab(Xo) @ aA)).T
            for j, D in enumerate((d1, d2)):
                J[sl, 2 * i + j] = -up(D[0]); Jr[sl, 2 * i + j] = up(D[1])
                w = np.where(iu[0] == iu[1], 1., 2.)
                J[2 * i + j, sl] = w * up(D[0]); Jr[2 * i + j, sl] = w * up(D[1])
                F[2 * i + j] += np.sum(w * up(D[0]) * up(Xi)); Fa[2 * i + j] += np.sum(w * up(ab(D[0])) * up(ab(Xi))) + np.sum(w * up(D[1]) * up(ab(Xi))) / (UP * g(600))
        F[s3] = ua(X1 @ X2 - X2 @ X1); Fa[s3] = ua(ab(X1) @ ab(X2) + ab(X2) @ ab(X1))
        J[s3, s1] = ua(Sb @ X2 - X2 @ Sb).T; Jr[s3, s1] = 2 * ua(gn * (aS @ ab(X2) + ab(X2) @ aS)).T
        J[s3, s2] = ua(X1 @ Sb - Sb @ X1).T; Jr[s3, s2] = 2 * ua(gn * (aS @ ab(X1) + ab(X1) @ aS)).T
        # scales of the unknowns: 1 for a, X. sqrt(R_kk R_ll) for N_kl
        sr = np.sqrt(np.diag(R[0])); dN = np.outer(sr, sr); np.fill_diagonal(dN, 0); d[s3] = ua(dN)
        O = np.ones((n, n)); q[s1] = q[s2] = up((dN @ O + O @ dN) / 2) * UP; q[s3] = 2 * n * UP
    Frad = UP * g(600) * Fa + TINY
    # equilibrate rows, then approximate inverse (its accuracy is tested, not assumed)
    rs = 1 / np.max(abs(J) * d, axis=1); Ai = d[:, None] * np.linalg.inv(rs[:, None] * J * d) * rs
    aA_ = abs(Ai); E = Ai @ J; E[np.diag_indices(n_all)] -= 1
    Er = UP * (g(n_all) * (aA_ @ abs(J)) + aA_ @ Jr) + 4 * U0 * (1 + abs(E)) * np.eye(n_all)
    alpha = float(np.max((abs(E) + Er) @ d / d)) * UP
    eta = float(np.max((abs(Ai @ F) + UP * g(n_all) * (aA_ @ abs(F)) + aA_ @ Frad) / d)) * UP
    kappa = float(np.max(aA_ @ q / d)) * UP
    if step: return -(Ai @ F)
    if verbose: print('   unknowns %d  alpha %.2e  eta %.2e  kappa %.2e' % (n_all, alpha, eta, kappa))
    if not (alpha < .5 and np.isfinite(eta)): return None
    r = 4 * eta
    if not (Fr(eta) + Fr(alpha) * Fr(r) + Fr(kappa) * Fr(r) ** 2 <= Fr(r) and Fr(alpha) + 2 * Fr(kappa) * Fr(r) < 1): return None
    # dual feasibility for every N in the ball: [[R, N], [-N, R]] > 0, exact elimination after subtracting the row sums of the radii
    for R, d1, d2, n, iu, ia, Sb, Ab, ns, na, X1, X2, N, o in data:
        sr = np.sqrt(np.diag(R[0])); rad = R[1] + r * np.outer(sr, sr) * UP
        M = [[Fr(x) for x in row] for row in np.block([[R[0], N], [-N, R[0]]])]
        for i in range(2 * n):
            M[i][i] -= Fr(float(2 * UP * np.sum(rad[i % n])))
            for j in range(i): M[i][j] = M[j][i]
        if not pd(M): return None
    gap = min(np.min(np.diff(np.linalg.eigvalsh(t[10]))) for t in data)
    return dict(r=r, lo=Fr(a[0, 0]) + Fr(a[1, 1]) - 2 * Fr(r), hi=Fr(a[0, 0]) + Fr(a[1, 1]) + 2 * Fr(r), n=n_all, alpha=alpha, spec=gap)

def refine(c, times=3):
    """floating-point Newton steps on a stored point. Nothing is assumed about the result, it is tested afterwards"""
    c = json.loads(json.dumps(c))
    for _ in range(times):
        h = two_copy_check(c, step=True); c['a'] = (np.array(c['a']) + h[:4].reshape(2, 2)).tolist(); o = 4
        for z in c['sectors']:
            for k in ('X1', 'X2', 'N'): z[k] = (np.array(z[k]) + h[o:o + len(z[k])]).tolist(); o += len(z[k])
    return c

# ---------------------------------------------------------------- a nearby model that is not a direct sum (supports claim 5)
def solve(G, b):
    G = [list(r) + [t] for r, t in zip(G, b)]; n = len(G)
    for k in range(n):
        G[k] = [t / G[k][k] for t in G[k]]
        for i in range(n):
            if i != k: G[i] = [x - G[i][k] * t for x, t in zip(G[i], G[k])]
    return [r[n] for r in G]
def commutant_dim(Ms):
    """exact dimension of the space of matrices commuting with every matrix in Ms (1 means irreducible)"""
    n = len(Ms[0]); rows = []
    for M in Ms:                      # entry (i, j) of ZM - MZ, unknown Z_kl has index k n + l
        for i in range(n):
            for j in range(n):
                r = [Fr(0)] * (n * n)
                for k in range(n): r[i * n + k] += M[k][j]; r[k * n + j] -= M[i][k]
                rows.append(r)
    rank = 0
    for c in range(n * n):
        p = next((i for i in range(rank, len(rows)) if rows[i][c]), None)
        if p is None: continue
        rows[rank], rows[p] = rows[p], rows[rank]; q = rows[rank]
        for i in range(rank + 1, len(rows)):
            if rows[i][c]:
                f = rows[i][c] / q[c]; rows[i] = [x - f * y if y else x for x, y in zip(rows[i], q)]
        rank += 1
    return n * n - rank
def nearby(c1, c2, delta=Fr(1, 10**8)):
    """add delta times full real symmetric integer matrices to S, D1, D2 and certify the new model from scratch"""
    global S, D1, D2
    keep = S, D1, D2
    E = []
    for k in range(3):
        M = [[Fr((3 * min(i, j) + 5 * max(i, j) + (k + 2) * i * j + k) % 7 - 3) for j in range(6)] for i in range(6)]
        t = tr(M) / 6; E.append([[M[i][j] - t * (i == j) for j in range(6)] for i in range(6)])
    try:
        S, D1, D2 = (add(m, scal(delta, e)) for m, e in zip(keep, E)); full = commutant_dim([S, D1, D2]) == 1
        X = [rat(c1['X1']), rat(c1['X2'])]; Ds = (D1, D2, S); G = [[tr2(p, q) for q in Ds] for p in Ds]
        for i in range(2):
            for t, D in zip(solve(G, [Fr(int(i == j)) - tr2(D, X[i]) for j, D in enumerate(Ds)]), Ds): X[i] = add(X[i], scal(t, D))
        hi = nh_upper(dict(X1=X[0], X2=X[1], Delta=c1['Delta']))
        a = rat(c1['a']); Y = dsum(rat(c1['YB']), rat(c1['YA'])); T = [add(scal(a[i][0], D1), scal(a[i][1], D2)) for i in range(2)]
        cells = cover(Y, T[0], T[1], S, Fr(24, 10000)); lo = 2 * (a[0][0] + a[1][1]) - tr(Y) if cells else None
        t = two_copy_check(refine(c2))
        ok = full and pd(S) and tr(S) == 1 and tr(D1) == tr(D2) == 0 and hi is not None and lo is not None and lo > hi and t is not None
        return ok, hi, lo, t, cells
    finally: S, D1, D2 = keep

# ---------------------------------------------------------------- claims
def out(x, up, k=7):
    q = x * 10**k; v = -((-q.numerator) // q.denominator) if up else q.numerator // q.denominator
    return '%.*f' % (k, v / 10**k)
def main():
    global D2, U0
    res = []
    def say(n, ok, txt): res.append(ok); print('CLAIM %s: %s  %s  [%.0fs]' % (n, 'PASS' if ok else 'FAIL', txt, time.time() - T0), flush=True)
    c1 = json.load(open(os.path.join(HERE, 'cert_one_copy.json'))); c2 = json.load(open(os.path.join(HERE, 'cert_two_copies.json')))
    ok = pd(S) and tr(S) == 1 and all(is_sym(D) and tr(D) == 0 for D in (D1, D2)) and tr2(D1, D1) * tr2(D2, D2) > tr2(D1, D2) ** 2
    say(1, ok, 'dimension 6, S > 0, Tr S = 1, D1 and D2 traceless, Hermitian and linearly independent (exact)')
    hi = nh_upper(c1); say(2, hi is not None, 'C_NH(1) <= %s (exact feasible point)' % (out(hi, True) if hi is not None else 'none'))
    lo, cells = mi_lower(c1); ok = lo is not None and hi is not None and lo > hi
    say(3, ok, 'C_MI(1) >= %s, gap >= %s (exact, squares used %s)' % (out(lo, False), out(lo - hi, False), cells) if ok else 'no strict gap proved')
    t = two_copy_check(c2, True)
    say(4, t is not None, 'C_MI(2) = C_NH(2), common value in [%s, %s], root radius %.1e' % (out(t['lo'], False, 10), out(t['hi'], True, 10), t['r']) if t else 'no exact root proved')
    keep = U0; U0 = 1000 * keep; ts = two_copy_check(c2, True); U0 = keep
    print('ROUNDING STRESS TEST: %s  claim 4 also passes with every rounding constant multiplied by 1000' % ('PASS' if ts else 'FAIL'), flush=True)
    nb = nearby(c1, c2)
    print('NEARBY MODEL: %s  S, D1, D2 changed by 1e-8 times full matrices, irreducible (exact commutant dimension 1). ' % ('PASS' if nb[0] else 'FAIL') +
          ('C_NH(1) <= %s < %s <= C_MI(1) (squares %d), C_MI(2) = C_NH(2) in [%s, %s]' % (out(nb[1], True), out(nb[2], False), nb[4], out(nb[3]['lo'], False, 10), out(nb[3]['hi'], True, 10)) if nb[0] else str(nb[1:])), flush=True)
    say(5, t is not None and ok and ts is not None and nb[0], 'the Jacobian of the %s-dimensional system is invertible (defect %.1e < 1) and all inequalities are strict, so an open set of real six-level models behaves the same (argument in proof.md, Section 5)' % ((t['n'], t['alpha']) if t else (0, 9)))
    # negative controls: wrong inputs that must be refused
    ya = rat(c1['YA']); bad = mi_lower(c1, [[x * Fr(99, 100) if i == j else x for j, x in enumerate(r)] for i, r in enumerate(ya)])[0]
    n1 = bad is None
    cc = json.loads(json.dumps(c2)); cc['sectors'][0]['X1'][5] += 1e-2; n2 = two_copy_check(cc) is None
    c3 = json.load(open(os.path.join(HERE, 'control_two_copies.json')))
    keep = D2; D2 = scal(Fr(1, 4), D2); n3 = two_copy_check(c3, True) is None; D2 = keep
    cx = json.loads(json.dumps(c1)); cx['Delta'] = [[str(Fr(x) * Fr(99, 100)) for x in r] for r in cx['Delta']]; n4 = nh_upper(cx) is None
    print('NEGATIVE CONTROL: %s  lowered Y refused %s, perturbed root refused %s, model with D2/4 refused %s, lowered L refused %s' % ('PASS' if n1 and n2 and n3 and n4 else 'FAIL', n1, n2, n3, n4))
    ok = all(res) and len(res) == 5 and n1 and n2 and n3 and n4
    print('ALL PASS' if ok else 'SOME CHECK FAILED', '[%.0fs]' % (time.time() - T0)); return 0 if ok else 1
if __name__ == '__main__': sys.exit(main())
