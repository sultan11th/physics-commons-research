"""verify.py for PC-90131: UBB for controlled gates in every local dimension d.

Run from inside the deliverable folder (out/ here, released as submission/) as:
    python3 -I verify.py
It finds certs/ relative to its own path, so it also runs from any other folder.
Standard library + numpy only. All checks that are part of a proof use exact
rational (Gaussian-rational) arithmetic. Floating point is used only to produce
an approximate inverse Y of a Jacobian; every inequality is then checked exactly.

Conventions. vec(A) = sum_ij A_ij |i>|j>. A controlled gate is
U = sum_i |i><i| (x) V_i. Then U vec(A) = vec(B) where row i of B is V_i applied to
row i of A (rows read as column vectors). A is unitary iff its rows are orthonormal.

Certificates (files in certs/) contain exact unitaries V_i = N_i / q_i (N_i Gaussian
integers) and dyadic approximate solutions. Nothing here reruns a search.
"""
import json
import math
import os
import sys
from fractions import Fraction as Fr

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- Gaussian rationals
# a complex number is a pair (re, im) of Fractions


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def csub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cconj(a):
    return (a[0], -a[1])


CZERO = (Fr(0), Fr(0))
CONE = (Fr(1), Fr(0))


def csum(it):
    s = CZERO
    for z in it:
        s = cadd(s, z)
    return s


def mat_from_cert(N, q):
    """N: list of rows of [re, im] integer pairs, q: positive integer."""
    return [[(Fr(e[0], q), Fr(e[1], q)) for e in row] for row in N]


def mmul(X, Y):
    n, k, m = len(X), len(Y), len(Y[0])
    Z = [[CZERO] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            s = CZERO
            for t in range(k):
                s = cadd(s, cmul(X[i][t], Y[t][j]))
            Z[i][j] = s
    return Z


def mdag(X):
    return [[cconj(X[j][i]) for j in range(len(X))] for i in range(len(X[0]))]


def is_exact_unitary(X):
    d = len(X)
    P = mmul(X, mdag(X))
    return all(P[i][j] == (CONE if i == j else CZERO) for i in range(d) for j in range(d))


# ---------------------------------------------------------------- real quadratic systems
# An equation is [const, lin, quad]: const Fraction, lin {l: coef}, quad {(l,m): coef} with
# l <= m, meaning const + sum lin_l x_l + sum quad_lm x_l x_m.


def new_eq(const=Fr(0)):
    return [Fr(const), {}, {}]


def addlin(eq, l, c):
    if c != 0:
        eq[1][l] = eq[1].get(l, Fr(0)) + c


def addquad(eq, l, m, c):
    if c != 0:
        key = (l, m) if l <= m else (m, l)
        eq[2][key] = eq[2].get(key, Fr(0)) + c


def add_bilinear(eq_re, eq_im, c, z, w):
    """Add c * z * conj(w) to (eq_re, eq_im); z, w are (re_index, im_index) of complex unknowns.
    eq_re or eq_im may be None (part not needed)."""
    cr, ci = c
    x, y = z
    u, v = w
    # c z conj(w) = (cr + i ci)((xu + yv) + i (yu - xv))
    if eq_re is not None:
        addquad(eq_re, x, u, cr)
        addquad(eq_re, y, v, cr)
        addquad(eq_re, y, u, -ci)
        addquad(eq_re, x, v, ci)
    if eq_im is not None:
        addquad(eq_im, y, u, cr)
        addquad(eq_im, x, v, -cr)
        addquad(eq_im, x, u, ci)
        addquad(eq_im, y, v, ci)


def controlled_system(V):
    """Equations (without gauge) for: rows a_i of A orthonormal, rows V_i a_i orthonormal (off-diagonal).
    Unknown A_ij has real index 2(i d + j), imaginary index 2(i d + j) + 1."""
    d = len(V)
    var = lambda i, j: (2 * (i * d + j), 2 * (i * d + j) + 1)
    eqs = []
    for i in range(d):
        for k in range(i, d):
            er = new_eq(-1 if i == k else 0)
            ei = new_eq() if i < k else None
            for j in range(d):
                add_bilinear(er, ei, CONE, var(i, j), var(k, j))
            eqs.append(er)
            if ei is not None:
                eqs.append(ei)
    for i in range(d):
        for k in range(i + 1, d):
            G = mmul(mdag(V[k]), V[i])  # (B B^dag)_ik = sum_{j,m} G_mj A_ij conj(A_km)
            er, ei = new_eq(), new_eq()
            for j in range(d):
                for m in range(d):
                    add_bilinear(er, ei, G[m][j], var(i, j), var(k, m))
            eqs.append(er)
            eqs.append(ei)
    return eqs


def controlled_gauge(d, xhat):
    """Im(sum_j conj(Ahat_ij) A_ij) = 0 for each row i (fixes the phase of each row)."""
    eqs = []
    for i in range(d):
        e = new_eq()
        for j in range(d):
            ir, ii = 2 * (i * d + j), 2 * (i * d + j) + 1
            addlin(e, ii, xhat[ir])
            addlin(e, ir, -xhat[ii])
        eqs.append(e)
    return eqs


def phase_system(W):
    """Unknown z in C^d (index 2j, 2j+1): |z_j|^2 = 1 for all j, |(W z)_i|^2 = 1 for i >= 1."""
    d = len(W)
    eqs = []
    for j in range(d):
        e = new_eq(-1)
        add_bilinear(e, None, CONE, (2 * j, 2 * j + 1), (2 * j, 2 * j + 1))
        eqs.append(e)
    for i in range(1, d):
        e = new_eq(-1)
        for j in range(d):
            for m in range(d):
                c = cmul(W[i][j], cconj(W[i][m]))
                add_bilinear(e, None, c, (2 * j, 2 * j + 1), (2 * m, 2 * m + 1))
        eqs.append(e)
    return eqs


def phase_gauge(xhat):
    e = new_eq()
    addlin(e, 1, xhat[0])
    addlin(e, 0, -xhat[1])
    return [e]


def eval_f(eqs, x):
    out = []
    for c, lin, quad in eqs:
        s = c
        for l, a in lin.items():
            s += a * x[l]
        for (l, m), a in quad.items():
            s += a * x[l] * x[m]
        out.append(s)
    return out


def eval_J(eqs, x):
    n = len(x)
    J = []
    for c, lin, quad in eqs:
        row = [Fr(0)] * n
        for l, a in lin.items():
            row[l] += a
        for (l, m), a in quad.items():
            if l == m:
                row[l] += 2 * a * x[l]
            else:
                row[l] += a * x[m]
                row[m] += a * x[l]
        J.append(row)
    return J


def lcm_den(vals):
    D = 1
    for v in vals:
        D = D * v.denominator // math.gcd(D, v.denominator)
    return D


def newton_kantorovich(eqs, xhat, tscale=60):
    """Exact check that f has a unique zero in the sup-norm ball B(xhat, r).
    T(delta) = delta - Y f(xhat + delta). With M = I - Y J(xhat), C = max_k sum |quad coefs|:
    ||T(0)|| <= eta := ||Y f(xhat)||, ||DT(delta)|| <= kappa(r) := ||M|| + 2 ||Y|| C r.
    If kappa(r) < 1 and eta + kappa(r) r <= r, T is a contraction of the ball into itself,
    and Y is invertible (||I - Y J|| < 1), so f has exactly one zero in the ball.
    Returns (ok, r, eta, normM)."""
    n = len(xhat)
    assert len(eqs) == n, (len(eqs), n)
    f0 = eval_f(eqs, xhat)
    J = eval_J(eqs, xhat)
    C = max(sum(abs(a) for a in q.values()) for _, _, q in eqs)
    Jf = np.array([[float(v) for v in row] for row in J])
    Yf = np.linalg.inv(Jf)
    S = 1 << tscale
    smax = np.max(np.abs(Yf))
    shift = max(0, int(math.ceil(math.log2(smax))) + 1)
    scale = 1 << (tscale - shift)  # Y = Yint / scale, Yint entries below 2^tscale in size
    Yint = np.array([[int(round(v * scale)) for v in row] for row in Yf], dtype=object)
    DJ = lcm_den([v for row in J for v in row])
    Jint = np.array([[int(v * DJ) for v in row] for row in J], dtype=object)
    M = -Yint.dot(Jint)
    for i in range(n):
        M[i, i] += scale * DJ
    normM = Fr(max(sum(abs(v) for v in M[i, :]) for i in range(n)), scale * DJ)
    Df = lcm_den(f0)
    fint = np.array([int(v * Df) for v in f0], dtype=object)
    Yfv = Yint.dot(fint)
    eta = Fr(max(abs(v) for v in Yfv), scale * Df)
    normY = Fr(max(sum(abs(v) for v in Yint[i, :]) for i in range(n)), scale)
    if normM >= 1:
        return False, None, eta, normM
    base = max(eta, Fr(1, 1 << 200))
    for k in range(1, 80):
        r = base * (Fr(2) ** k) / (1 - normM)
        kappa = normM + 2 * normY * C * r
        if kappa < 1 and eta + kappa * r <= r:
            return True, r, eta, normM
        if kappa >= 1:
            break
    return False, None, eta, normM


def dyadic_vec(vals):
    return [Fr(int(v[0]), 1 << int(v[1])) for v in vals]


def certify_controlled(cert):
    d = cert["d"]
    V = [mat_from_cert(N, q) for N, q in zip(cert["N"], cert["q"])]
    if not all(is_exact_unitary(Vi) for Vi in V):
        return None, "V not exactly unitary"
    base = controlled_system(V)
    sols = []
    for s in cert["solutions"]:
        xhat = dyadic_vec(s)
        eqs = base + controlled_gauge(d, xhat)
        ok, r, eta, normM = newton_kantorovich(eqs, xhat)
        sols.append((ok, r, xhat))
    return sols, "ok"


def row_projector_bounds(d, xhat, r):
    """Row projectors P_i = a_i a_i^dag of the exact solution lie within err of those of xhat.
    Each complex entry of A moves by at most 2r in modulus (|re| + |im| bound)."""
    A = [[(xhat[2 * (i * d + j)], xhat[2 * (i * d + j) + 1]) for j in range(d)] for i in range(d)]
    l1 = lambda z: abs(z[0]) + abs(z[1])
    P = {}
    err = {}
    for i in range(d):
        for j in range(d):
            for m in range(d):
                P[(i, j, m)] = cmul(A[i][j], cconj(A[i][m]))
                err[(i, j, m)] = 2 * r * (l1(A[i][m]) + 2 * r) + l1(A[i][j]) * 2 * r
    return P, err


def distinct_orbits(d, s1, s2):
    """True if the left-diagonal-phase orbits of the two exact solutions are certainly different."""
    (x1, r1), (x2, r2) = s1, s2
    P1, e1 = row_projector_bounds(d, x1, r1)
    P2, e2 = row_projector_bounds(d, x2, r2)
    for key in P1:
        diff = csub(P1[key], P2[key])
        lower = max(abs(diff[0]), abs(diff[1]))
        if lower > e1[key] + e2[key]:
            return True
    return False


# ---------------------------------------------------------------- claims


def claim1():
    """F = orthonormal frames in (CP^{d-1})^d is isotropic: omega vanishes on the orbit tangent
    vectors, exactly, at exact rational frames, d = 2..6. Orbit tangent space has dimension d(d-1).
    Negative control: a non-orthogonal tuple (a non-central moment level) gives omega != 0.
    Bookkeeping only (not a test): the values chi(F_d) = d * chi(F_{d-1}) = d! are printed from the
    recursion of proof.md Lemma 6. They are proved there and are not computed independently here."""
    with open(os.path.join(HERE, "certs", "frames.json")) as fh:
        data = json.load(fh)
    ok = True
    neg_nonzero = True
    for item in data:
        d = item["d"]
        Q = mat_from_cert(item["Q"], item["qQ"])
        X = mat_from_cert(item["X"], item["qX"])
        Y = mat_from_cert(item["Y"], item["qY"])
        if not is_exact_unitary(Q):
            return False, "frame not unitary"
        for M in (X, Y):  # anti-Hermitian
            if any(M[i][j] != (-M[j][i][0], M[j][i][1]) for i in range(d) for j in range(d)):
                return False, "X/Y not anti-Hermitian"

        def omega(cols, XX, YY):
            tot = Fr(0)
            for a in cols:
                Xa = [csum((cmul(XX[i][t], a[t]) for t in range(d))) for i in range(d)]
                Ya = [csum((cmul(YY[i][t], a[t]) for t in range(d))) for i in range(d)]
                ip = lambda u, v: csum((cmul(cconj(u[t]), v[t]) for t in range(d)))
                ax, ay = ip(a, Xa), ip(a, Ya)
                xi = [csub(Xa[t], cmul(ax, a[t])) for t in range(d)]
                eta = [csub(Ya[t], cmul(ay, a[t])) for t in range(d)]
                tot += ip(xi, eta)[1]
            return tot

        cols = [[Q[t][i] for t in range(d)] for i in range(d)]
        if omega(cols, X, Y) != 0:
            ok = False
        bad = [cols[0], cols[0]] + cols[2:]
        if omega(bad, X, Y) == 0:
            neg_nonzero = False
        # exact rank of X -> (P_i^perp X a_i)_i on a real basis of u(d)
        basis = []
        for j in range(d):
            for k in range(d):
                E = [[CZERO] * d for _ in range(d)]
                if j == k:
                    E[j][j] = (Fr(0), Fr(1))
                elif j < k:
                    E[j][k] = (Fr(1), Fr(0)); E[k][j] = (Fr(-1), Fr(0))
                else:
                    E[j][k] = (Fr(0), Fr(1)); E[k][j] = (Fr(0), Fr(1))
                basis.append(E)
        rows = []
        for E in basis:
            vec = []
            for a in cols:
                Ea = [csum((cmul(E[i][t], a[t]) for t in range(d))) for i in range(d)]
                ae = csum((cmul(cconj(a[t]), Ea[t]) for t in range(d)))
                xi = [csub(Ea[t], cmul(ae, a[t])) for t in range(d)]
                for z in xi:
                    vec += [z[0], z[1]]
            rows.append(vec)
        rank = exact_rank(rows)
        if rank != d * (d - 1):
            ok = False
    chi = [1]
    for d in range(2, 7):
        chi.append(d * chi[-1])  # bookkeeping: the recursion of Lemma 6, not a test
    msg = ("omega = 0 on T F exactly and dim T F = d(d-1) for d=2..6; negative control omega != 0: %s; "
           "[bookkeeping, not tested: chi(F_d) = d! = %s from the recursion proved in proof.md Lemma 6]") % (
        neg_nonzero, chi)
    return ok and neg_nonzero, msg


def exact_rank(rows):
    M = [r[:] for r in rows]
    rank, col = 0, 0
    ncol = len(M[0])
    while rank < len(M) and col < ncol:
        piv = next((i for i in range(rank, len(M)) if M[i][col] != 0), None)
        if piv is None:
            col += 1
            continue
        M[rank], M[piv] = M[piv], M[rank]
        p = M[rank][col]
        for i in range(len(M)):
            if i != rank and M[i][col] != 0:
                f = M[i][col] / p
                M[i] = [a - f * b for a, b in zip(M[i], M[rank])]
        rank += 1
        col += 1
    return rank


def claim2():
    """Theorem A instances: certified exact solutions for exact rational controlled gates, d = 2..6,
    and the calibration gate (controlled shift, d = 6) with the Fourier input, exactly in Z[w]."""
    with open(os.path.join(HERE, "certs", "controlled_one.json")) as fh:
        data = json.load(fh)
    ok = True
    parts = []
    for cert in data:
        sols, msg = certify_controlled(cert)
        if sols is None:
            return False, msg
        good = sols[0][0]
        ok = ok and good
        parts.append("d=%d %s r=%.1e" % (cert["d"], "certified" if good else "FAILED",
                                         float(sols[0][1]) if good else -1))
    # calibration gate: U|i,j> = |i, j+i mod 6>, input A_ij = w^{ij}/sqrt 6, w = exp(2 pi i/6).
    # B_ij = A_{i, j-i} = w^{i(j-i)}/sqrt 6. (B B^dag)_ik = (1/6) sum_j w^{e_j}, e_j = i(j-i) - k(j-k).
    # Evaluate sum_j x^{e_j mod 6} modulo the cyclotomic polynomial x^2 - x + 1 with integers.
    def red(coeffs):  # coeffs of x^0..x^5, reduce modulo x^2 - x + 1
        c = list(coeffs)
        for p in range(len(c) - 1, 1, -1):
            a = c[p]
            if a:
                c[p] = 0
                c[p - 1] += a  # x^p = x^{p-1} - x^{p-2}
                c[p - 2] -= a
        return c[0], c[1]

    calib = True
    for i in range(6):
        for k in range(6):
            co = [0] * 6
            for j in range(6):
                co[(i * (j - i) - k * (j - k)) % 6] += 1
            val = red(co)
            want = (6, 0) if i == k else (0, 0)
            calib = calib and (val == want)
    # identity input A = I: B_{i, 2i mod 6} = 1, so rows i and i+3 coincide and B B^dag != I.
    Bid = [[1 if j == (2 * i) % 6 else 0 for j in range(6)] for i in range(6)]
    gram = [[sum(Bid[i][j] * Bid[k][j] for j in range(6)) for k in range(6)] for i in range(6)]
    neg = gram != [[int(i == k) for k in range(6)] for i in range(6)]
    rank_rows = len(set(tuple(r) for r in Bid))
    parts.append("calibration Fourier input exact: %s, identity input fails (output rank %d): %s" % (
        calib, rank_rows, neg))
    return ok and calib and neg, "; ".join(parts)


def claim3():
    """Theorem B instances: at least d! certified, pairwise distinct solution orbits for one exact
    rational controlled gate at d = 3 (>= 6) and d = 4 (>= 24). The orbits come from a search, so the
    count is a lower bound on N. It illustrates N >= d! and cannot test the parity N = d! mod 2.
    Proposition D instances: for an exact rational diagonal gate at d = 3 and 4 all d! permutation
    frames are exact nondegenerate zeros.
    Numerical sanity check of the identity <V_j a_j, V_i a_i> = i eps delta_ij g_ij used in the proof of
    Proposition D, with g_ij = <a_j, H E(eps delta_ij H) a_i>, at a random frame (d = 4, eps = 0.37).
    Negative control: the formula without the factor H must fail."""
    with open(os.path.join(HERE, "certs", "controlled_many.json")) as fh:
        data = json.load(fh)
    ok = True
    parts = []
    for cert in data:
        d = cert["d"]
        sols, msg = certify_controlled(cert)
        if sols is None:
            return False, msg
        good = [(x, r) for (o, r, x) in sols if o]
        distinct = True
        for a in range(len(good)):
            for b in range(a + 1, len(good)):
                if not distinct_orbits(d, good[a], good[b]):
                    distinct = False
        need = math.factorial(d)
        this = distinct and len(good) >= need and len(good) == len(sols)
        ok = ok and this
        parts.append("d=%d: %d certified pairwise-distinct orbits (need >= %d, a lower bound from a search, "
                     "parity not tested)" % (d, len(good), need))
    # Proposition D check: exact rational diagonal gate V_i = diag(z_ik), z = ((m^2-n^2) + 2mn i)/(m^2+n^2),
    # n_ik = c_i * lam_k. Each of the d! permutation frames is an exact zero, and the Newton-Kantorovich
    # test (||I - YJ|| < 1) shows the Jacobian is invertible there, i.e. a transverse intersection point.
    from itertools import permutations
    for d in (3, 4):
        m, c, lam = 50, [1, 2, 3, 5][:d], [1, 2, 4, 7][:d]
        V = []
        for i in range(d):
            Vi = [[CZERO] * d for _ in range(d)]
            for k in range(d):
                n_ = c[i] * lam[k]
                Vi[k][k] = (Fr(m * m - n_ * n_, m * m + n_ * n_), Fr(2 * m * n_, m * m + n_ * n_))
            V.append(Vi)
        if not all(is_exact_unitary(Vi) for Vi in V):
            return False, "diagonal V not unitary"
        base = controlled_system(V)
        cnt = 0
        for sig in permutations(range(d)):
            xhat = [Fr(0)] * (2 * d * d)
            for i in range(d):
                xhat[2 * (i * d + sig[i])] = Fr(1)
            eqs = base + controlled_gauge(d, xhat)
            if any(v != 0 for v in eval_f(eqs, xhat)):
                continue
            good_, r, eta, normM = newton_kantorovich(eqs, xhat)
            cnt += int(good_)
        ok = ok and cnt == math.factorial(d)
        parts.append("diagonal gate d=%d: %d of %d permutation frames are exact nondegenerate zeros" % (
            d, cnt, math.factorial(d)))
    # Proposition D identity (numerical sanity check, floating point, not part of any certificate).
    rng = np.random.default_rng(5)
    dd, eps = 4, 0.37
    z = (rng.standard_normal((dd, dd)) + 1j * rng.standard_normal((dd, dd))) / np.sqrt(2)
    Aq, Ar = np.linalg.qr(z)
    Aq = Aq * (np.diag(Ar) / np.abs(np.diag(Ar)))
    lamv = np.array([0.3, -1.1, 0.8, 2.0])
    cv = np.array([0.5, -0.7, 1.3, 0.2])
    Hm = np.diag(lamv).astype(complex)

    def expm_diag(theta):  # exp(i theta H) for diagonal H
        return np.diag(np.exp(1j * theta * lamv))

    def Eser(Ym, terms=60):  # E(Y) = sum_k (iY)^k / (k+1)!
        out = np.zeros_like(Ym)
        P = np.eye(len(Ym), dtype=complex)
        for k in range(terms):
            out = out + P / math.factorial(k + 1)
            P = P @ (1j * Ym)
        return out

    Vn = [expm_diag(eps * cv[i]) for i in range(dd)]
    err_fix, err_old = 0.0, 0.0
    for i in range(dd):
        for j in range(i + 1, dd):
            ai, aj = Aq[i, :], Aq[j, :]
            dl = cv[i] - cv[j]
            lhs = np.vdot(Vn[j] @ aj, Vn[i] @ ai)
            Ed = Eser(eps * dl * Hm)
            g_fix = np.vdot(aj, Hm @ Ed @ ai)
            g_old = np.vdot(aj, Ed @ ai)
            err_fix = max(err_fix, abs(lhs - 1j * eps * dl * g_fix))
            err_old = max(err_old, abs(lhs - 1j * eps * dl * g_old))
    idok = err_fix < 1e-12 and err_old > 1e-6
    ok = ok and idok
    parts.append("Prop D identity with g = <a_j, H E a_i> holds to %.1e (numerical); negative control: "
                 "the formula without H is off by %.1e" % (err_fix, err_old))
    return ok, "; ".join(parts)


def claim4():
    """Theorem C instance: a gate preserving span{|ii>} with block W (exact rational, d = 6 and 10):
    certified phase vector z with W z a phase vector. Negative control: the same z is rejected for W^T."""
    with open(os.path.join(HERE, "certs", "phase.json")) as fh:
        data = json.load(fh)
    ok = True
    parts = []
    for cert in data:
        W = mat_from_cert(cert["N"], cert["q"])
        if not is_exact_unitary(W):
            return False, "W not unitary"
        xhat = dyadic_vec(cert["z"])
        good, r, eta, nm = newton_kantorovich(phase_system(W) + phase_gauge(xhat), xhat)
        ok = ok and good
        parts.append("d=%d %s r=%.1e" % (len(W), "certified" if good else "FAILED", float(r) if good else -1))
    # negative control: the certified z of the first instance, checked against W^T (a different gate)
    cert = data[0]
    W = mat_from_cert(cert["N"], cert["q"])
    Wt = [[W[j][i] for j in range(len(W))] for i in range(len(W))]
    xhat = dyadic_vec(cert["z"])
    bad, _, eta, _ = newton_kantorovich(phase_system(Wt) + phase_gauge(xhat), xhat)
    parts.append("negative control (W^T with the same z) rejected: %s (residual image %.2e)" % (not bad, float(eta)))
    return ok and not bad, "; ".join(parts)


def claim5():
    """Size of the new classes at d = 6 (supports the novelty statement).
    (a) Computed: the undressed controlled family {sum_i |i><i| (x) V_i} is an embedded copy of U(6)^6,
    of dimension 6^3 = 216. The Jacobian of this parametrisation has rank 216 (numerical, gap shown).
    (b) Bookkeeping only (a formula, not computed): the family {W (+) U'} (W on span{|ii>}, U' on its
    complement) is an embedded copy of U(6) x U(30), of dimension 36 + 900 = 936.
    (c) Bookkeeping only (a formula, not computed): the dressed diagonal and dressed
    generalized-Bell-diagonal families (the earlier classes) are smooth images of manifolds of
    dimension d^2 + 4 d^2 = 180 < 216 < 936.
    (d) Operator Schmidt rank (rank of the realigned matrix): a controlled gate has rank <= d by
    construction, a random W (+) U' has full rank d^2 = 36 (numerical, gap shown).
    Negative control: the same tangent-rank test on the diagonal family gives d^2 = 36, not 216."""
    d = 6
    rng = np.random.default_rng(7)

    def haar(n):
        z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
        qq, rr = np.linalg.qr(z)
        return qq * (np.diag(rr) / np.abs(np.diag(rr)))

    Vs = [haar(d) for _ in range(d)]
    cols = []  # tangent vectors V_i -> V_i H, H in a real basis of u(d)
    for i in range(d):
        for j in range(d):
            for k in range(j, d):
                for kind in range(1 if j == k else 2):
                    H = np.zeros((d, d), complex)
                    if j == k:
                        H[j, j] = 1j
                    elif kind == 0:
                        H[j, k], H[k, j] = 1, -1
                    else:
                        H[j, k], H[k, j] = 1j, 1j
                    T = np.zeros((d * d, d * d), complex)
                    T[i * d:(i + 1) * d, i * d:(i + 1) * d] = Vs[i] @ H
                    cols.append(np.concatenate([T.real.ravel(), T.imag.ravel()]))
    s = np.linalg.svd(np.array(cols).T, compute_uv=False)
    rank = int(np.sum(s > 1e-9 * s[0]))
    cols2 = []
    for t in range(d * d):
        T = np.zeros((d * d, d * d), complex)
        T[t, t] = 1j
        cols2.append(np.concatenate([T.real.ravel(), T.imag.ravel()]))
    rank2 = int(np.linalg.matrix_rank(np.array(cols2).T))

    def realign(U):  # R[(i,k),(j,l)] = <i j|U|k l>
        return U.reshape(d, d, d, d).transpose(0, 2, 1, 3).reshape(d * d, d * d)

    C = np.zeros((d * d, d * d), complex)
    for i in range(d):
        C[i * d:(i + 1) * d, i * d:(i + 1) * d] = Vs[i]
    sc = np.linalg.svd(realign(C), compute_uv=False)
    rc = int(np.sum(sc > 1e-9 * sc[0]))
    diag_idx = [i * d + i for i in range(d)]
    rest = [t for t in range(d * d) if t not in diag_idx]
    Wb, Ub = haar(d), haar(d * d - d)
    G = np.zeros((d * d, d * d), complex)
    G[np.ix_(diag_idx, diag_idx)] = Wb
    G[np.ix_(rest, rest)] = Ub
    unit_ok = np.allclose(G.conj().T @ G, np.eye(d * d))
    sg = np.linalg.svd(realign(G), compute_uv=False)
    rg = int(np.sum(sg > 1e-9 * sg[0]))
    bound = 5 * d * d
    dimC = d * d + (d * d - d) ** 2
    ok = (rank == d ** 3 and d ** 3 > bound and dimC > bound and rank2 == d * d and rc <= d
          and rg == d * d and unit_ok)
    return ok, ("controlled family dim %d (computed tangent rank, smallest sing. value %.3f); "
                "operator Schmidt rank (computed): controlled %d, W(+)U' %d (smallest sing. value %.3f); "
                "negative control: diagonal family tangent rank %d; "
                "[bookkeeping, formulas not computed: W(+)U' family dim %d, earlier families dim <= %d]") % (
        rank, s[d ** 3 - 1], rc, rg, sg[d * d - 1], rank2, dimC, bound)


def main():
    claims = [claim1, claim2, claim3, claim4, claim5]
    allok = True
    for n, c in enumerate(claims, 1):
        try:
            ok, msg = c()
        except Exception as e:  # report as failure
            ok, msg = False, "exception %r" % (e,)
        allok = allok and ok
        print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", msg), flush=True)
    print("ALL PASS" if allok else "SOME FAIL")
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
