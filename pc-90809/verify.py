#!/usr/bin/env python3
"""Checks for: sums of lowest eigenvalues of (id x Phi)(psi psi*) for positive trace-preserving Phi.
Run: python3 -I verify.py   (numpy and sympy, one core). Exit code 0 only if every claim passes.
Convention: C[i,p,j,q] = <p|Phi(E_ij)|q>, tau_ij = Tr Phi(E_ij), W = (S x 1) C (S x 1), S = diag(s)."""
import sys, itertools, time
from fractions import Fraction as Fr
import numpy as np, sympy as sp
T0 = time.time(); TOL = 1e-8; ok_all = True
rng = np.random.default_rng(20261224)
cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)

def report(n, ok, text):
    global ok_all; ok_all &= bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'} {text}", flush=True)

# ---------- maps ----------
def from_vectors(d, e):
    """co-CP pieces d[a,i,:] (C_ij = d_j d_i*) and CP pieces e[a,i,:] (C_ij = e_i e_j*)."""
    return np.einsum('ajp,aiq->ipjq', d, d.conj()) + np.einsum('aip,ajq->ipjq', e, e.conj())
def tau_of(C): return np.einsum('ipjp->ij', C)
def isqrt(t):
    l, U = np.linalg.eigh(t); return U @ np.diag(l ** -.5) @ U.conj().T
def normalise(C):
    R = isqrt(tau_of(C)); return np.einsum('ab,bpcq,cd->apdq', R, C, R)
def rand_decomposable(m, n):
    na, nb = rng.integers(1, m + 1), rng.integers(0, 3)
    d, e = cg(na, m, n), cg(nb, m, n) * rng.choice([1e-2, .3, 1.])
    if rng.random() < .3: d = d * (rng.random((na, m, 1)) < .7)
    C = from_vectors(d, e) + 1e-6 * np.einsum('ij,pq->ipjq', np.eye(m), np.eye(n))
    return normalise(C)
def choi_type(m, q):
    """tau_{m,q}(X) = (m-q) eps(X) + sum_{p=1..q} eps(S^p X S^p*) - X, positive for 1<=q<=m-2 (q=1, m=3: Choi)."""
    C = np.zeros((m,) * 4, complex)
    for i in range(m):
        for j in range(m):
            C[i, i, j, j] -= 1
        C[i, i, i, i] += m - q
        for p in range(1, q + 1): C[i, (i + p) % m, i, (i + p) % m] += 1
    return C
def breuer_hall(m):
    U = np.zeros((m, m))
    for i in range(0, m, 2): U[i, i + 1], U[i + 1, i] = 1, -1
    C = np.zeros((m,) * 4, complex)
    for i in range(m):
        for j in range(m):
            E = np.zeros((m, m)); E[i, j] = 1
            C[i, :, j, :] = (i == j) * np.eye(m) - E - U @ E.T @ U.T
    return C
def rand_nondec(m):
    """filtered Choi-type or Breuer-Hall map, sometimes mixed with a decomposable one. Positive by construction."""
    B = breuer_hall(m) if (m % 2 == 0 and rng.random() < .4) else choi_type(m, rng.integers(1, m - 1))
    z = rng.choice([.05, .3, 1.]); X, Y = np.eye(m) + z * cg(m, m), np.eye(m) + z * cg(m, m)
    C = np.einsum('ab,pq,bqcr,dc,er->apde', X, Y, B, X.conj(), Y.conj(), optimize=True)
    if rng.random() < .3: C = C + rng.choice([.05, .5]) * from_vectors(cg(1, m, m), cg(1, m, m))
    elif rng.random() < .6: C = C + rng.choice([5., 50., 500.]) * from_vectors((np.eye(m) + .2 * cg(m, m))[None], np.zeros((0, m, m)))   # near the transposition
    return normalise(C)
def block_positive_sample(C, N=3000):
    m, n = C.shape[:2]; x, y = cg(N, m), cg(N, n)
    x /= np.linalg.norm(x, axis=1)[:, None]; y /= np.linalg.norm(y, axis=1)[:, None]
    return np.einsum('ai,ap,ipjq,aj,aq->a', x.conj(), y.conj(), C, x, y, optimize=True).real.min()

# ---------- quantities ----------
def eigs(C, s):
    m, n = C.shape[:2]; W = np.einsum('i,ipjq,j->ipjq', s, C, s).reshape(m * n, m * n)
    return np.linalg.eigvalsh((W + W.conj().T) / 2)
def R(s, k): return sum(sorted((s[i] * s[j] for i, j in itertools.combinations(range(len(s)), 2)), reverse=True)[:k])
def delta(b): return b * (np.sqrt(b * b + 8) - b - 2) / 2
def rand_s(m):
    s = np.sort(rng.random(m) ** rng.choice([.3, 1, 3]))[::-1] + 1e-3
    if rng.random() < .4: s[:-1] = s[0]
    if rng.random() < .1: s[-1] = 0
    return s / np.linalg.norm(s)
SIZES = [(3, 2), (3, 3), (3, 4), (3, 5), (4, 3), (4, 4), (5, 3), (5, 5)]

# ===== CLAIM 1: k=1, k=K, and the reduction step, for positive maps =====
def claim1():
    w1 = wK = red = -9.; bp = 9.; cnt = 0
    for t in range(700):
        if t % 2: m, n = SIZES[t // 2 % len(SIZES)]; C = rand_decomposable(m, n)
        else: m = n = 3 + t // 2 % 3; C = rand_nondec(m); bp = min(bp, block_positive_sample(C))
        K = m * (m - 1) // 2; s = rand_s(m); w = eigs(C, s); cnt += 1
        w1 = max(w1, -w[0] - s[0] * s[1])
        if K <= m * n: wK = max(wK, -w[:K].sum() - R(s, K))
        k = min(K - 1, m * n); E = [p for p in itertools.combinations(range(m), 2) if p != (m - 2, m - 1)]
        i = rng.integers(0, m - 2); s2 = s.copy(); s2[i] = s[m - 2] + rng.random() * (s[i] - s[m - 2])
        RE = lambda v: sum(v[a] * v[c] for a, c in E)
        F = lambda v: -eigs(C, v)[:k].sum()
        red = max(red, (F(s) - RE(s)) - (F(s2) - RE(s2)))
    return max(w1, wK, red) < TOL and bp > -TOL, f"k=1, k=K and the reduction step on {cnt} positive maps: largest excess {max(w1, wK, red):.1e}, least product value {bp:.1e}"

# ===== CLAIM 2: the operator inequality behind Theorem A (exact) =====
def claim2():
    # (a) exact identity <phi|W + b tau x 1|phi> = 2|S(z'+bz)|^2-(1-b)|z'|^2+b(1-b)|z|^2 on random Gaussian integers
    r = np.random.default_rng(5); good = True
    G = lambda: (Fr(int(r.integers(-4, 5))), Fr(int(r.integers(-4, 5))))
    mul = lambda x, y: (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0]); con = lambda x: (x[0], -x[1])
    add = lambda x, y: (x[0] + y[0], x[1] + y[1]); sc = lambda c, x: (c * x[0], c * x[1])
    def ip(x, y):
        t = (Fr(0), Fr(0))
        for a, c in zip(x, y): t = add(t, mul(con(a), c))
        return t
    ten = lambda x, y: [[mul(a, c) for c in y] for a in x]
    for _ in range(40):
        m, n = int(r.integers(3, 5)), int(r.integers(2, 4)); b = Fr(int(r.integers(0, 8)), 7); s = [Fr(1)] * (m - 1) + [b]
        d = [[G() for _ in range(n)] for _ in range(m)]; y = [[G() for _ in range(n)] for _ in range(m)]
        lhs = (Fr(0), Fr(0))
        for i in range(m):
            for j in range(m):
                lhs = add(lhs, sc(s[i] * s[j], mul(ip(y[i], d[j]), ip(d[i], y[j]))))
                lhs = add(lhs, sc(b, mul(ip(d[i], d[j]), ip(y[i], y[j]))))
        zp = [[(Fr(0), Fr(0))] * n for _ in range(n)]
        for i in range(m - 1):
            t = ten(y[i], d[i]); zp = [[add(zp[p][q], t[p][q]) for q in range(n)] for p in range(n)]
        z = ten(y[-1], d[-1]); v = [[add(zp[p][q], sc(b, z[p][q])) for q in range(n)] for p in range(n)]
        nr = lambda M: sum(x[0] ** 2 + x[1] ** 2 for row in M for x in row)
        Sv = [[sc(Fr(1, 2), add(v[p][q], v[q][p])) for q in range(n)] for p in range(n)]
        good &= lhs == (2 * nr(Sv) - (1 - b) * nr(zp) + b * (1 - b) * nr(z), 0)
    # (b) the scalar identities used in the proof
    b, dl, ep, X, Y, U, U1, c, c1 = sp.symbols('b delta epsilon X Y U U1 c c1', positive=True)
    good &= sp.simplify((1 + b) * (X - 2 * b * Y / (1 + b)) ** 2 - 2 * b**2 * (1 - b) / (1 + b) * Y**2 - (2 * (X - b * Y) ** 2 - (1 - b) * X**2)) == 0
    good &= sp.simplify(b * (X - Y) ** 2 - b * (1 - b) * Y**2 - ((X - b * Y) ** 2 - (1 - b) * X**2)) == 0
    q0 = -b**2 * (1 - b) / (1 + b) * (U * c + dl**2) - b * (1 - b) * (U1 * c + c1 * U + 2 * dl * ep) + b**2 * (U1 * c1 + ep**2) + b * (1 - b) * (U + U1) * (c + c1)
    q1 = b * (1 - b) / (1 + b) * (U * c - dl**2) + b * (U1 * c1 - ep**2) + b * ((1 - b) * dl - (1 + b) * ep) ** 2 / (1 + b)
    good &= sp.simplify(q0 - q1) == 0
    # (c) floating check of the operator inequality and of Tr A0
    low, tr = 9., 0.
    for _ in range(300):
        m, n = SIZES[rng.integers(len(SIZES))]; bb = rng.random(); d = cg(1, m, n)
        if rng.random() < .3: d[0, 1] = cg(1)[0] * d[0, 0]
        if rng.random() < .2: d[0, 0] = 0
        s = np.r_[np.ones(m - 1), bb]; C = from_vectors(d, np.zeros((0, m, n))); A, e = A0_of(d[0])
        t = tau_of(C); M = np.einsum('i,ipjq,j->ipjq', s, C, s) + bb * np.einsum('ij,pq->ipjq', t, np.eye(n)) + (1 - bb) * A
        low = min(low, np.linalg.eigvalsh(M.reshape(m * n, -1))[0] / np.trace(t).real)
        tr = max(tr, abs(np.einsum('ipip->', A).real - max(e - 1, 0) / 2 * np.trace(t[:-1, :-1]).real))
    return good and low > -TOL and tr < TOL, f"exact identities hold, least eigenvalue of W+b tau x 1+(1-b)A0 is {low:.1e}, trace formula error {tr:.1e}"
def A0_of(d):
    m, n = d.shape; U, sv, _ = np.linalg.svd(d[:-1].T); e = int((sv > 1e-10 * max(sv.max(), 1e-300)).sum()) if sv.max() > 0 else 0
    PE = U[:, :e] @ U[:, :e].conj().T
    L = np.zeros((n, n, m, n), complex)              # phi=(y_i) -> antisymmetric part of Pi_E x Pi_E sum_{i<m} y_i x d_i
    for i in range(m - 1): L[:, :, i, :] = np.einsum('pr,q->pqr', PE, d[i])
    L = (L - L.transpose(1, 0, 2, 3)) / 2; L = L.reshape(n * n, m * n)
    return (L.conj().T @ L).reshape(m, n, m, n), e

# ----- Theorem A, k = K-1, decomposable maps, all m, n, and equality for the transposition (part of claim 2) -----
def theoremA():
    worst = -9.; cnt = 0
    for t in range(1600):
        m, n = SIZES[t % len(SIZES)]; K = m * (m - 1) // 2
        if K - 1 > m * n: continue
        C = rand_decomposable(m, n); s = rand_s(m); worst = max(worst, -eigs(C, s)[:K - 1].sum() - R(s, K - 1)); cnt += 1
    exact = True                                     # transposition: (e_i f_j - e_j f_i) has eigenvalue -s_i s_j, exact
    for m in (3, 4, 5):
        s = [Fr(m + 2 - i, 3) for i in range(m)]
        W = lambda i, p, j, q: s[i] * s[j] * (1 if (p == j and q == i) else 0)
        for i, j in itertools.combinations(range(m), 2):
            for a in range(m):
                for p in range(m):
                    exact &= W(a, p, i, j) - W(a, p, j, i) == -s[i] * s[j] * (((a, p) == (i, j)) - ((a, p) == (j, i)))
    return worst < TOL and exact, f"{cnt} decomposable maps, largest excess over R_(K-1) {worst:.1e}, equality for the transposition exact"

# ===== CLAIM 3: Theorem E, k = 1, 2, K-2, K-1, K, maps of contractive type =====
def genchoi(a, b, c):
    """2 x generalized Choi map: diagonal a x_ii + b x_{i+1} + c x_{i+2}, off-diagonal -x_ij (exact integers or fractions)."""
    C = np.zeros((3,) * 4, dtype=object)
    for i in range(3):
        for j in range(3): C[i, i, j, j] = a if i == j else -1
        C[i, (i + 2) % 3, i, (i + 2) % 3] = b; C[i, (i + 1) % 3, i, (i + 1) % 3] = c
    return C
def rand_contractive(m, n):
    """sum of pieces A -> Phi0(A . A*) with Phi0 Choi or Breuer-Hall, and decomposable pieces, normalised on the first factor."""
    q = 4 if n == 4 else 3; C = np.zeros((m, n, m, n), complex)
    for _ in range(rng.integers(1, 4)):
        if n == 4: B = breuer_hall(4) / 2
        else:
            a = rng.random(); s, p = 2 - a, (1 - a) ** 2; r = np.sqrt(s * s - 4 * p); b, c = (s + r) / 2, (s - r) / 2       # b c = (1-a)^2, a+b+c = 2
            B = genchoi(a, *((b, c) if rng.random() < .5 else (c, b))).astype(float) / 2
        X = cg(m, q) * rng.choice([.2, 1.]); C = C + np.einsum('ab,bqcr,dc->aqdr', X, B, X.conj())
    if m > 3 or rng.random() < .5: C = C + rng.choice([.05, .5, 3.]) * from_vectors(cg(2, m, n), cg(int(rng.integers(0, 2)), m, n))
    return normalise(C + 1e-6 * np.einsum('ij,pq->ipjq', np.eye(m), np.eye(n)))
def E3(s):                                                                   # Corollary H, s_1 >= s_2 >= ...
    if s[3] == 0: return 0.
    sg = min(s[0], s[1] * s[2] / s[3])
    return 0. if sg - s[3] < 1e-13 else s[3] * (sg - s[1]) * (sg - s[2]) / (sg - s[3])
def prop_I():                                                                # exact: filtered Choi map, trace preserving, not of contractive type
    Ch = genchoi(1, 1, 0); q = sp.Rational; A2 = [q(2, 17), q(2, 5), q(1, 10)]; B = [1, 2, 4]; h = lambda e: q(Fr(e).numerator, Fr(e).denominator)
    C0 = [[[[h(Ch[i, p, j, r]) / 2 for r in range(3)] for j in range(3)] for p in range(3)] for i in range(3)]
    C = lambda i, p, j, r: sp.sqrt(A2[i] * A2[j]) * B[p] * B[r] * C0[i][p][j][r]
    ok = all(sum(C(i, p, j, p) for p in range(3)) == (i == j) for i in range(3) for j in range(3))
    ok &= sp.nsimplify((C(1, 1, 1, 1) + C(2, 2, 2, 2) - C(1, 1, 2, 2) - C(2, 2, 1, 1)) / 2) == q(8, 5)                    # <v|C|v> = 8/5 > 1
    r = sp.symbols('r', positive=True); th = sp.symbols('h1:4', real=True)
    F0 = lambda x, y: sp.simplify(sp.expand(sum(sp.conjugate(x[i] * y[p]) * C0[i][p][j][l] * x[j] * y[l] for i in range(3) for p in range(3) for j in range(3) for l in range(3))))
    ex = [sp.exp(sp.I * a) for a in th]; ok &= F0(ex, [1 / e for e in ex]) == 0                                              # zeros of the form
    for i in range(3):
        x = [0] * 3; y = [0] * 3; x[i] = y[i] = 1; x[(i + 1) % 3] = r; y[(i + 1) % 3] = 1 / r; ok &= sp.simplify(F0(x, y) - r**2 / 2) == 0
    return bool(ok)
pos = lambda M: np.clip(np.linalg.eigvalsh(M), 0, None).sum()
def lemma8_excess(C, m, n, p, b):                                            # left side minus right side of Lemma 8, largest over k
    w = eigs(C, np.array([1.] * p + [b] * (m - p))); return max(-w[:k].sum() - (1 - b) * (p * (p - 1) // 2) - b * k for k in range(1, m * n + 1))
def lemma13_excess(H, p, q, n, a, t):                                        # left side minus right side of Lemma 13
    sv = np.repeat([1.] * p + [a] + [t] * q, n); Hp = H[:(p + 1) * n, :(p + 1) * n].copy(); Hp[p * n:, p * n:] = 0
    return pos(sv[:, None] * H * sv - t * np.eye(len(sv))) - (1 - a) * pos(H[:p * n, :p * n]) - (a - t) * pos(Hp)
def claim3():
    b, v, t, u = sp.symbols('b v t u', real=True); mu = (1 - b) * v + b; z = lambda e: sp.expand(e) == 0
    # Lemma 8, all cases: v = nu, t = -<r|C|r>, |j|^2 <= (1-v)(1-t) and <= (1+v)(1+t)
    good = z((mu - v) * (mu - b**2 * t) - b**2 * (1 - v) * (1 - t) - b * (1 - v) * (1 - b) * (v + b * t))
    g = (1 - v) * (mu - b**2 * t) - b * (1 + v) * (1 + t)
    good &= z(sp.diff(g, t) + b**2 * (1 - v) + b * (1 + v)) and z(g.subs(t, -v) - (1 - v) * (1 - b)**2 * v) and z((mu - v) * (mu - b**2 * t) - b**2 * (1 + v) * (1 + t) - b * g)
    good &= z((b - v) * (1 - b * t) - b * (1 - v) * (1 - t) - (1 - b) * (b * t - v)) and z((b - v) * (1 - b * t) - b * (1 + v) * (1 + t) + (1 + b) * (b * t + v))
    # Lemma 13, step 1: -P <= G <= P by exact factorisations, and the interpolation identity
    T, U, A = sp.symbols('T U A', positive=True); L = T + (1 - T) * U; ka = (1 - T) * (1 + T**2 * (1 - U) / (T + U)); y = lambda e: sp.cancel(sp.together(e)) == 0
    P_ = sp.Matrix([[L - ka * U, T * L], [T * L, L]]); G_ = sp.Matrix([[1 - ka, T], [T, T**2]]); Ym, Xp = P_ - G_, P_ + G_
    good &= y(Ym[0, 0] - T**2 * (1 - T) * (1 - U)**2 / (T + U)) and y(Ym[1, 1] - (1 - T) * (T + U)) and y(Ym.det()) and y(Xp[1, 1] - T - T**2 - (1 - T) * U)
    good &= y(Xp[0, 0] - T * (T + T**2 + 2 * U + T * (1 - T) * U**2) / (T + U)) and y(Xp.det() - 2 * U * T * (1 - T)**2 * (1 + T) * (T + U - T * U) / (T + U))
    et = (A - T) / (1 - T); good &= y((1 - et) * T**2 + et - A**2 - et * (1 - T) * (1 - A)) and y(P_[0, 0].subs(U, 1) - T)
    # Corollary H: the sum of the pieces, the form of E, and its maximum at g = (sqrt 5 - 1)/2
    c = sp.symbols('c', positive=True); e2 = (c - T) / (1 - T); g = sp.symbols('g', positive=True); h = g**2 * (1 - g) / (1 + g); g0 = (sp.sqrt(5) - 1) / 2
    good &= y(3 * T + (A - T) + (c - T) + (A - T) * (c - T) / (1 - T) - (A + c + A * c) - T * (1 - A) * (1 - c) / (1 - T))
    s1, x_, y_ = sp.symbols('s1 x_ y_'); s2, s3 = s1 - x_, s1 - y_; good &= sp.expand(s1**2 + s2**2 + s3**2 - s1 * s2 - s1 * s3 - s2 * s3 - (x_**2 + y_**2 - x_ * y_)) == 0
    good &= y(et + (1 - et) * T**2 - A**2 - (A - T) * (1 - A)) and y(et + (1 - et) * T - A) and y((1 - T) * et * e2 - (A - T) * (c - T) / (1 - T))   # Theorem G: means of zeta_i and of the diagonal blocks
    good &= y(sp.diff(h, g) + 2 * g * (g**2 + g - 1) / (1 + g)**2) and sp.simplify(h.subs(g, g0) - (5 * sp.sqrt(5) - 11) / 2) == 0 and bool((5 * sp.sqrt(5) - 11) / 2 < sp.Rational(902, 10000))
    # examples: C0 <= 1 and tau0 = 1, exact characteristic polynomials
    x, a = sp.symbols('x a'); M = sp.Matrix(3, 3, lambda i, j: (a if i == j else -1)) / 2
    good &= z(M.charpoly(x).as_expr() - (x - (a + 1) / 2)**2 * (x - (a - 2) / 2))
    Ch = genchoi(1, 1, 0); good &= all(sum(Ch[i, p, j, p] for p in range(3)) == 2 * (i == j) for i in range(3) for j in range(3))
    BH = np.rint(breuer_hall(4).real).astype(int); H = BH.reshape(16, 16); I = np.eye(16, dtype=int)                       # 2 C0, spectrum in {-2, 0, 2}
    good &= not (H @ (H - 2 * I) @ (H + 2 * I)).any() and (np.einsum('ipjp->ij', BH) == 2 * np.eye(4, dtype=int)).all()
    for q in range(3, 7):                              # (q-1) C0 = gamma_{q,l}: spectrum in {q-l, -l, 1, 0}, blocks have trace (q-1) delta_ij, exact integers
        for l in range(1, q - 1):
            G4 = np.rint(choi_type(q, l).real).astype(int); G = G4.reshape(q * q, q * q); I = np.eye(q * q, dtype=int)
            good &= not (G @ (G - I) @ (G - (q - l) * I) @ (G + l * I)).any() and (np.einsum('ipjp->ij', G4) == (q - 1) * np.eye(q, dtype=int)).all()
    # the Choi map is not decomposable: PPT matrix r (mu = 2) with Tr C0 r < 0, exact
    r = np.zeros((3,) * 4, dtype=object)
    for i in range(3):
        for j in range(3): r[i, i, j, j] += 1
        r[i, (i + 1) % 3, i, (i + 1) % 3] += 2; r[i, (i + 2) % 3, i, (i + 2) % 3] += Fr(1, 2)
    psd = lambda M: sp.Matrix(9, 9, [sp.Rational(str(e)) for e in M.reshape(-1)]).is_positive_semidefinite
    nd = psd(r) and psd(r.transpose(0, 3, 2, 1)) and (Ch.reshape(9, 9) * r.reshape(9, 9)).sum() < 0
    worst = top = lem = g3 = ga = em = -9.; cnt = 0
    for t_ in range(2400):
        m, n = [(3, 3), (3, 4), (4, 3), (4, 4), (5, 3), (5, 4), (4, 2), (6, 3)][t_ % 8]; K = m * (m - 1) // 2
        dec = n == 2 or t_ % 3 == 0; C = rand_decomposable(m, n) if dec else rand_contractive(m, n); s = rand_s(m)
        if rng.random() < .3: s[rng.integers(1, m):] *= rng.random(); s = s / np.linalg.norm(s)
        w = eigs(C, s); cnt += 1
        worst = max(worst, max(-w[:k].sum() - R(s, k) for k in (1, 2, K - 2, K - 1, K) if 1 <= k <= m * n))
        us = s / s[0]
        for tt in (*(rng.random(3) * .98 + .01), .5, us[1] * us[2]):         # Theorem G for all k
            if .001 < tt < .999:
                d_ = np.clip(us - tt, 0, None); ub = (d_.sum()**2 - (d_**2).sum()) / 2 / (1 - tt); ga = max(ga, max(-w[:k].sum() - s[0]**2 * (k * tt + ub) for k in range(1, m * n + 1)))
        if m >= 4: g3 = max(g3, -w[:3].sum() - R(s, 3) - E3(s)); em = max(em, E3(s) / s[0]**2)
    un = -9.
    for t_ in range(40000):                            # R_3 + E <= |s|^2 (never weaker than the known bound -1), E <= 0.0902 s_1^2
        s = np.sort(rng.random(4 + t_ % 3) ** (.2, 1, 3)[t_ % 5 % 3])[::-1]; s[3:] *= t_ % 7 > 0; un = max(un, (R(s, 3) + E3(s)) / (s @ s) - 1); em = max(em, E3(s) / s[0]**2)
    for t_ in range(1200):                             # Lemma 8 itself, C <= 1 (pieces without CP part)
        m, n = [(3, 3), (4, 3), (5, 3), (4, 4)][t_ % 4]; e = cg(int(rng.integers(2, 5)), m, n); C = normalise(from_vectors(e, np.zeros((0, m, n))))
        top = max(top, np.linalg.eigvalsh(C.reshape(m * n, -1))[-1] - 1); p = int(rng.integers(1, m)); bb = rng.random()
        lem = max(lem, lemma8_excess(C, m, n, p, bb))
    l13 = -9.
    for t_ in range(3000):                             # Lemma 13 on random contractions (reflections and general ones) with H_(p+1,p+1) <= 0
        p, q, n = int(rng.integers(1, 4)), int(rng.integers(0, 3)), int(rng.integers(1, 4)); N = (p + 1 + q) * n; H = cg(N, N); H = H + H.conj().T; ew, ev = np.linalg.eigh(H)
        if t_ % 2: H = (ev * np.where(rng.random(N) < rng.random(), 1., -1.)) @ ev.conj().T
        sl = slice(p * n, (p + 1) * n); ew, ev = np.linalg.eigh(H[sl, sl]); H[sl, sl] = (ev * np.minimum(ew, 0)) @ ev.conj().T; H = H / np.abs(np.linalg.eigvalsh(H)).max()
        a_ = rng.random(); th = a_ * rng.random(); l13 = max(l13, lemma13_excess(H, p, q, n, a_, th))
    return good and nd and prop_I() and max(worst, top, lem, l13, g3, ga, un) < TOL and em < .0902, f"algebra of Lemmas 8, 13, Theorem G, Corollary H and the examples (Choi, cyclic-shift, Breuer-Hall) exact, Choi map not decomposable and class proper (exact), {cnt} maps of contractive type, k in (1,2,K-2,K-1,K): largest excess {worst:.1e}, Lemma 8 excess {lem:.1e}, Lemma 13 excess {l13:.1e}, Theorem G (all k) excess {ga:.1e}, Corollary H (k=3) excess {g3:.1e}, R_3+E-|s|^2 at most {un:.1e}|s|^2, largest E/s_1^2 {em:.4f}"

# ===== CLAIM 4: Theorem B, k = K-1, all positive maps =====
def claim4():
    b, a, T, s0, m = sp.symbols('b a T s0 m', positive=True); ka = (sp.sqrt(b**2 + 8) - b) / 2
    good = sp.simplify(ka**2 + b * ka - 2) == 0
    k = sp.symbols('k', positive=True)
    lhs = -s0 + b * (k * (s0 + m - 2 - a) + (T + a) / k) - b**2 * T - (m - 2) * b
    rhs = -(1 - b * k) * s0 - (a - T) * (b / k - b**2) + a * b * (2 - b * k - k**2) / k + (m - 2) * b * (k - 1)
    good &= sp.simplify(lhs - rhs) == 0
    # delta = (2-k^2)(k-1)/k <= 467/5000 on 1<=k<=sqrt 2 : p(k) = (467/5000) k - (2-k^2)(k-1) has no root in [1,3/2] and p(1)>0
    p = sp.Poly(sp.Rational(467, 5000) * k - (2 - k**2) * (k - 1), k)
    good &= p.count_roots(1, sp.Rational(3, 2)) == 0 and p.eval(1) > 0
    p2 = sp.Poly(sp.Rational(933, 10000) * k - (2 - k**2) * (k - 1), k); good &= p2.count_roots(1, sp.Rational(3, 2)) == 2
    worst = ratio = -9.; bp = 9.; cnt = 0
    for t in range(1500):
        mm = 3 + t % 3; C = rand_nondec(mm); s = rand_s(mm); K = mm * (mm - 1) // 2
        if t % 10 == 0: bp = min(bp, block_positive_sample(C))
        F = -eigs(C, s)[:K - 1].sum(); bb = s[-1] / s[-2]; worst = max(worst, F - R(s, K - 1) - (mm - 2) * s[-2] ** 2 * delta(bb)); ratio = max(ratio, F / R(s, K - 1)); cnt += 1
    return good and worst < TOL and bp > -TOL, f"algebra exact, 0<=delta<=0.0934, {cnt} filtered Choi-type and Breuer-Hall maps, largest excess {worst:.1e} (largest F/R seen {ratio:.4f})"

# ===== CLAIM 5: m = 3 (all k), the state version, and the reduction of Proposition F =====
def propF():
    b, z, e, v, k, T, mu = sp.symbols('b z e v k T mu'); q = lambda x: sp.simplify(sp.expand(x)) == 0
    f = lambda mu, v, k: (mu - v) * (mu + b**2 * k) - b**2 * (1 - v) * (1 + k)                                             # condition (4)
    good = q(f((1 - b) * z + b, z - e, z + e) / b**2 - (1 - b)**2 / b * z * (1 - z) - e * ((1 - b)**2 / b + (1 - b) * (1 + b**2) / b**2 * z))
    good &= q(f(mu, v, T) - f(mu, v, k) - b**2 * (k - T) * (1 - mu)) and q(f(b, v, k) / b - (1 - b) * (-v - b * k)) and q(f(1, v, k) - (1 - v) * (1 - b**2))
    worst = 9.                                       # (E1) on random maps of contractive type: (1+M[w]) M - X X* >= 0 on w-perp, M = C_aa + 1, X = C_a3
    for t in range(600):
        n = 2 + t % 3; C = rand_decomposable(3, n) if n == 2 or t % 2 else rand_contractive(3, n); H = C.reshape(3 * n, -1); d = 2 * n
        M = H[:d, :d] + np.eye(d); X = H[:d, d:]; w = np.linalg.eigh(M)[1][:, 0] if t % 3 else cg(d); w = w / np.linalg.norm(w); B = np.linalg.svd(np.eye(d) - np.outer(w, w.conj()))[0][:, :d - 1]
        worst = min(worst, np.linalg.eigvalsh(B.conj().T @ ((1 + (w.conj() @ M @ w).real) * M - X @ X.conj().T) @ B)[0])
    return good, worst
def claim5():
    worst = -9.; st = -9.; cnt = 0; neg = 0
    for t in range(1500):
        n = 2 + t % 4; C = rand_contractive(3, n) if n in (3, 4) and t % 8 > 3 else rand_decomposable(3, n); s = rand_s(3); w = eigs(C, s); cnt += 1
        worst = max(worst, max(-w[:k].sum() - R(s, k) for k in (1, 2, 3)))
    for t in range(1500):                            # states on C^m x C^n, Tr_B rho has eigenvalues s_i^2
        m, n = [(3, 2), (3, 3), (3, 4), (4, 4)][t % 4]; r = rng.integers(1, 5); G = cg(m * n, r) * (rng.random((m * n, r)) < rng.choice([.4, 1.]))
        rho = G @ G.conj().T; rho = rho / max(np.trace(rho).real, 1e-12)
        q = rho.reshape(m, n, m, n); w = np.linalg.eigvalsh(q.transpose(0, 3, 2, 1).reshape(m * n, -1))
        s = np.sqrt(np.clip(np.linalg.eigvalsh(np.einsum('ipjp->ij', q)), 0, None))[::-1]; K = m * (m - 1) // 2
        st = max(st, max(-w[:k].sum() - R(s, k) for k in ((1, 2, 3) if m == 3 else (1, 2, K - 2, K - 1, K))))
        if (m, n) == (3, 2): neg = max(neg, -w[w < 0].sum() - s[0] * (s[1] + s[2]))
    good, e1 = propF()
    return good and max(worst, st, neg) < TOL and e1 > -TOL, f"Proposition F algebra exact, (E1) least margin on 600 maps {e1:.1e}. m=3, all k: {cnt} maps of contractive type, excess {worst:.1e}. 1500 states: excess {st:.1e}, qutrit-qubit negativity excess {neg:.1e}"

# ===== CLAIM 6: negative controls, each of these must break =====
def claim6():
    m = 3; s = np.array([.7, .6, .387298]); flip = from_vectors(np.eye(3)[None].astype(complex), np.zeros((0, 3, 3)))
    c1 = -eigs(flip, s)[:2].sum() > .999 * R(s, 2) + 1e-6                             # constant below 1 fails
    bad = 2 * flip - np.einsum('ij,pq->ipjq', np.eye(3), np.eye(3)) / 3               # trace preserving, not positive
    c2 = np.allclose(tau_of(bad), np.eye(3)) and block_positive_sample(bad) < -.1 and -eigs(bad, s)[:2].sum() > R(s, 2) + delta(s[2] / s[1]) * s[1] ** 2 + .1
    b = .5; sb = np.array([1, 1, b]); M = np.einsum('i,ipjq,j->ipjq', sb, flip, sb).reshape(9, 9) + b * np.eye(9)
    A, _ = A0_of(np.eye(3).astype(complex)); A = A.reshape(9, 9)
    c3 = np.linalg.eigvalsh(M)[0] < -.4 and np.linalg.eigvalsh(M + .9 * (1 - b) * A)[0] < -.01 and np.linalg.eigvalsh(M + (1 - b) * A)[0] > -TOL
    C = flip.copy(); C[2, :, 2, :] = 0                                               # one diagonal block removed: k=1 bound can fail
    c4 = block_positive_sample(C) < -.01
    c5 = lemma8_excess(1.5 * flip, 3, 3, 2, b) > .1 and lemma8_excess(flip, 3, 3, 2, b) < TOL    # Lemma 8 needs tau = 1 and C <= 1: operator of norm 1.5
    c6 = lemma13_excess(np.diag([0., 1.]), 1, 0, 1, .8, .3) > .1 and lemma13_excess(np.diag([0., -1.]), 1, 0, 1, .8, .3) < TOL    # Lemma 13 needs H_(p+1,p+1) <= 0
    return c1 and c2 and c3 and c4 and c5 and c6, f"smaller constant {c1}, non-positive map {c2}, missing A0 {c3}, damaged block {c4}, norm above 1 {c5}, wrong sign of a diagonal block {c6} (True = detected)"

def claim2A():
    (o1, t1), (o2, t2) = claim2(), theoremA(); return o1 and o2, t1 + '. Theorem A: ' + t2
for n, f in enumerate((claim1, claim2A, claim3, claim4, claim5, claim6), 1): report(n, *f())
print(f"{'ALL CLAIMS PASS' if ok_all else 'SOME CLAIM FAILED'}, {time.time() - T0:.0f} s, numpy {np.__version__}, sympy {sp.__version__}")
sys.exit(0 if ok_all else 1)
