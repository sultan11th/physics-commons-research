"""Checks for the resolution law of the two margin ice line model.
Run: python3 -I verify.py        (all claims, one line each)
     python3 -I verify.py 3      (one claim only)
Floating point evidence for the lemmas of proof.md, plus exact symbolic checks of the closed formulas.
The proof itself does not use any number printed here."""
import sys, math
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp, quad
from scipy.special import k0, eval_legendre

PI = math.pi
T0 = lambda d: (d / 12) ** (1 / 3)                         # polar fold
SC = lambda d: 1 / (3 * PI * d ** 3 * math.log(1 / d) ** 2)  # proposed scale for N


def tab(al, n):
    """P_j(cos al), its al-derivative, C_j(al) = int_{cos al}^1 S P_j dx, for j = 0..n"""
    al = np.atleast_1d(np.asarray(al, float)); x = np.cos(al); s = np.sin(al)
    P = np.zeros((n + 1, len(al))); P[0] = 1; P[1] = x
    for j in range(1, n):
        P[j + 1] = ((2 * j + 1) * x * P[j] - j * P[j - 1]) / (j + 1)
    j = np.arange(n + 1.0)[:, None]; lam = j * (j + 1); S = 1 - x * x / 2
    D = np.zeros_like(P); D[1:] = j[1:] * (x * P[1:] - P[:-1]) / s
    C = np.zeros_like(P)
    C[3:] = (-(S - 5 / lam[3:]) * s * D[3:] + s * s * x * P[3:]) / (lam[3:] - 6)
    for i, f in enumerate((lambda y: y - y ** 3 / 6, lambda y: y * y / 2 - y ** 4 / 8,
                           lambda y: -y / 2 + 7 * y ** 3 / 12 - 3 * y ** 5 / 20)):
        C[i] = f(1.0) - f(x)
    return P, D, C


def wts(n, d):
    j = np.arange(n + 1.0); return (2 * j + 1) / (2 * (1 + d * d * j * (j + 1)))


def Ufun(d):
    return (lambda a: 5 / 6 + (1 - np.cos(a) ** 2 / 2 - 5 / 6) / (1 + 6 * d * d),
            lambda a: np.sin(a) * np.cos(a) / (1 + 6 * d * d))


def field(al, n, d):
    """matrices over the grid: E(a,b), dE/da, dE/db for all pairs (rows a, columns b)"""
    P, D, C = tab(al, n); W = wts(n, d); sg = (-1.0) ** np.arange(n + 1); U, Up = Ufun(d)
    s = np.sin(al) * (1 - np.cos(al) ** 2 / 2)
    G = 0.5 * (W[:, None] * P * C).sum(0); dG = 0.5 * (W[:, None] * (D * C + s * P * P)).sum(0)
    PW = (P * (0.5 * W * sg)[:, None]).T; DW = (D * (0.5 * W * sg)[:, None]).T
    return ((U(al) - G)[:, None] - PW @ C, (Up(al) - dG)[:, None] - DW @ C, -(PW @ P) * s[None, :])


def sym_curve(al, n, d):
    """F(a)=E(a,a), F'(a), and the antisymmetric test E_1-E_2, equal margins"""
    P, D, C = tab(al, n); W = wts(n, d); sg = (-1.0) ** np.arange(n + 1); U, Up = Ufun(d)
    s = np.sin(al) * (1 - np.cos(al) ** 2 / 2); e = 0.5 * W * (1 + sg)
    F = U(al) - (e[:, None] * P * C).sum(0)
    dF = Up(al) - (e[:, None] * (D * C + s * P * P)).sum(0)
    E2 = -0.5 * ((W * sg)[:, None] * P * P).sum(0) * s
    return F, dF, dF - 2 * E2


def riccati(d):
    r = solve_ivp(lambda t, p: (1 - p * p - d * p / np.tan(t)) / d, [1e-3 * d, PI - d], [5e-4],
                  method='Radau', rtol=1e-10, atol=1e-12, dense_output=True)
    return lambda a: r.sol(a)[0]


def stable_runs(n, d, m=None):
    """number of separate intervals of equal margins that pass both slope tests, n = 2N is the largest degree"""
    m = m or max(6000, 20 * n)
    al = (np.arange(m) + 0.5) * PI / 2 / m; ok = np.zeros(m, bool)
    for i in range(0, m, 2000):
        _, a, b = sym_curve(al[i:i + 2000], n, d); ok[i:i + 2000] = (a > 0) & (b > 0)
    return int(ok[0]) + int(np.sum(ok[1:] & ~ok[:-1]))


def predicted(d):
    """curvature balance for finite d, without replacing the logarithms by their leading terms.
    Continuum edge curve near the equator from the Riccati variable."""
    P = riccati(d); U, Up = Ufun(d); g = np.linspace(PI / 2 - min(1.2, 9 * d * math.log(1 / d)), PI / 2, 16001)
    p = P(g); q = P(PI - g)
    lnI = np.concatenate([[0], np.cumsum((p[1:] + p[:-1]) / 2 * np.diff(g))]) / d; lnI -= lnI[-1]
    W = 2 * d * p[-1]
    F = U(g) - (U(g) * p - d * Up(g)) / (2 * (p + q)) - 0.5 * np.exp(2 * lnI) * (U(g) * p - d * Up(g)) * d * np.sin(g) / W
    i = int(np.argmax(F)); h = 32 * (g[1] - g[0]); u = PI / 2 - g[i]
    F2 = (F[i + 32] - 2 * F[i] + F[i - 32]) / h ** 2
    v = (PI / 2 - g)[::-1]; slope = np.gradient(F[::-1], v[1] - v[0])          # dF/du of the continuum curve
    return u, F2, (1 - math.sin(u) ** 2 / 2) / (PI * d * d * math.sin(2 * u) * -F2), (v, slope)


def curvature(n, d, al):
    """second derivative of F(a)=E(a,a) by a central difference of the exact slope"""
    h = 2e-5; return (sym_curve(al + h, n, d)[1] - sym_curve(al - h, n, d)[1]) / (2 * h)


def model_last(d, u, curve, top):
    """last integer N for which F'(v) + A(v)/(4N) sin((4N+3)v) = 0 has more than one root v near u, F the continuum curve"""
    best = 0
    for N in range(5, top):
        v = np.linspace(max(.5 * u, u - 6 / N), min(1.6 * u, u + 6 / N), 20001); A = (1 - np.sin(v) ** 2 / 2) / (PI * d * d * N * np.sin(2 * v))
        f = np.interp(v, *curve) + A / (4 * N) * np.sin((4 * N + 3) * v)
        if np.sum(f[:-1] * f[1:] < 0) > 1: best = N
    return best


def lemma9_ratio(d, N):
    """largest |error|/(stated error bound with constant 1) in Lemma 9, for F_n'' and F_n', over several u"""
    v, sl = predicted(d)[3]; sl2 = np.gradient(sl, v[1] - v[0]); w2 = w1 = 0
    for u in np.linspace(max(3 / N, .8 * d), min(.7, .9 * v[-1]), 9):
        al = np.array([PI / 2 - u]); Su = 1 - math.sin(u) ** 2 / 2; th = (4 * N + 3) * u
        e2 = curvature(2 * N, d, al)[0] - np.interp(u, v, sl2) - Su * math.cos(th) / (PI * d * d * N * math.sin(2 * u))
        e1 = -sym_curve(al, 2 * N, d)[1][0] - np.interp(u, v, sl) - Su * math.sin(th) / (4 * PI * d * d * N * N * math.sin(2 * u))
        w2 = max(w2, abs(e2) / (1 / (d * d * N) + 1 / (d ** 4 * N ** 2) + 1 / (d * N * u) ** 2))
        w1 = max(w1, abs(e1) / (1 / (d * N) ** 2 + 1 / (d ** 4 * N ** 3) + 1 / (d * d * N ** 3 * u * u)))
    return w2, w1


def claim1():
    """limit law: one stable branch above the last index, two at it, curvature formula and balance"""
    ok = True; out = []; errs = []
    last = {0.1: 16, 0.07: 40, 0.05: 114}
    for d, M in last.items():
        two = stable_runs(2 * M, d); top = [stable_runs(2 * k, d) for k in range(M + 1, int(3 * SC(d)) + 2, 1 if d > .06 else 3)]
        u, F2, bal, curve = predicted(d); mod = model_last(d, u, curve, int(1.3 * bal)); L = math.log(1 / d); er = 0
        for N in range(int(1.2 * SC(d)), int(1.2 * SC(d)) + 12):
            A = (1 - math.sin(u) ** 2 / 2) / (PI * d * d * N * math.sin(2 * u))
            er = max(er, abs(curvature(2 * N, d, np.array([PI / 2 - u]))[0] - F2 - A * math.cos((4 * N + 3) * u)) / L)
        errs.append(er)
        out.append('d=%g curvature formula at the maximum: error/L %.4f, must be below d L = %.4f' % (d, er, d * L))
        out.append('      last N with two stable branches %d, balance %.1f (information only: leading order integer phase model %d)' % (M, bal, mod))
        ok &= two == 2 and max(top) == 1 and M <= bal and er < d * L
    ok &= errs[2] < errs[1] < errs[0]
    ctl = stable_runs(2 * 16, .1) == 1; out.append('negative control: N=16 at d=0.1 must break "at most one branch": %s' % (not ctl)); ok &= not ctl
    for d, N in ((.05, 95), (.05, 300), (.03, 400), (.02, 2000)):
        a, b = lemma9_ratio(d, N); ok &= max(a, b) < 1
        out.append('Lemma 9 at d=%g N=%d: error over stated bound %.4f (second derivative), %.4f (first derivative), must be below 1' % (d, N, a, b))
    # balance at very small d in closed form: 3u/4 = exp(-2u/d)/(2d), curvature -(3/4 + exp(-2u/d)/d^2)
    r = []
    for k in (3, 10, 100, 1000, 10000):
        L = k * math.log(10); z = brentq(lambda z: math.log(1.5 * z) + 2 * z - 2 * L, 1, 2 * L)
        r.append((1 / (2 * PI * z * (0.75 + 1.5 * z))) * L * L * 3 * PI)
    out.append('balance*3pi/H at d=10^-3,-10,-100,-1000,-10000: ' + ' '.join('%.4f' % v for v in r))
    ok &= abs(r[-1] - 1) < 1e-3 and all(abs(r[i + 1] - 1) < abs(r[i] - 1) for i in range(4))
    return ok, out


def claim2():
    """polar lemma: dE/da < 0 for a <= 0.9 (d/12)^(1/3), every opposite margin"""
    worst = -9; ok = True
    for d in (0.1, 0.07, 0.05, 0.035):
        al = np.unique(np.concatenate([np.geomspace(1e-6, .9 * T0(d), 120), np.linspace(.9 * T0(d), 1.565, 150)]))
        for f in (1, 1.7, 4):
            n = 2 * math.ceil(f * SC(d)); E1 = field(al, n, d)[1]; k = al <= .9 * T0(d); a = al[k]
            nr = np.minimum(a / d ** 2 * (1 + np.log(np.maximum(1, np.minimum(d / a, n * d)))), d / a ** 2)
            worst = max(worst, (E1[k] / nr[:, None]).max())
    ok = worst < -0.005
    d = .05; al = np.linspace(1.15 * T0(d), 1.2 * T0(d), 5)      # negative control: beyond the fold the sign changes
    ctl = field(al, 2 * math.ceil(2 * SC(d)), d)[1].max() > 0
    out = ['largest normalized slope %.4f (must be negative), control beyond the fold positive: %s' % (worst, ctl)]
    for d, N in ((.05, 18), (.03, 61)):      # information: kappa near 0.02, d not yet small enough for this kappa
        al = np.unique(np.concatenate([np.linspace(.5, 1, 200) * .9 * T0(d), np.linspace(.9 * T0(d), 1.565, 150)]))
        E1 = field(al, 2 * N, d)[1]; bad = al[(E1 > 0).any(1)]
        out.append('information only: d=%g N=%d, kappa=%.3f, slope first positive at %.3f of the fold, so d_0 depends on kappa' % (d, N, N * d ** 3 * math.log(1 / d) ** 2, bad.min() / T0(d)))
    return ok and ctl, out


def claim3():
    """no stable pair with unequal margins: (E(a,b)-E(b,a))/(a-b) keeps one sign where the stability test passes"""
    out = []; ok = True
    for d in (0.1, 0.07, 0.05):
        for f in (1.6, 3):
            n = 2 * math.ceil(f * SC(d)); m = 1100
            al = np.unique(np.concatenate([np.linspace(.02, 1.5698, m), T0(d) * (1 + np.linspace(-.25, .25, 400))]))
            E, A, B = field(al, n, d); s = np.sin(al) * (1 - np.cos(al) ** 2 / 2)
            st = (A > 0) & (A.T > 0) & (A * A.T - B * B.T > 0); np.fill_diagonal(st, False)
            da = al[:, None] - al[None, :]; np.fill_diagonal(da, 1); Q = (E - E.T) / da
            mn = Q[st].min(); ok &= mn > 0 and st.sum() > 1000
            out.append('d=%g N=%d stable-test pairs %d, min quotient %.2e' % (d, n // 2, st.sum(), mn))
    return ok, out


def claim4():
    """closed formulas (exact, symbolic) and the expansion of the continuum edge temperature"""
    import sympy as sp
    x, y = sp.symbols('x y'); S = 1 - y ** 2 / 2; ok = True
    for j in range(3, 9):
        P = sp.legendre(j, x); l = j * (j + 1)
        rhs = (1 - x ** 2) / sp.Integer(l - 6) * ((1 - x ** 2 / 2 - sp.Rational(5, l)) * sp.diff(P, x) + x * P)
        ok &= sp.expand(sp.integrate(sp.expand(S * sp.legendre(j, y)), (y, x, 1)) - rhs) == 0
    out = ['formula for C_j exact for j=3..8: %s' % ok]
    for d in (0.05, 0.01, 0.002):
        P = riccati(d); U, Up = Ufun(d); e = lambda a: U(a) - (U(a) * P(a) - d * Up(a)) / (2 * (P(a) + P(PI - a)))
        al = np.array([8 * d, .9 * T0(d), T0(d), .5, 1.0, 1.4]); n = int(60 / d); p, _, c = tab(al, n)
        ser = np.abs(U(al) - .5 * (wts(n, d)[:, None] * p * c).sum(0) - e(al)).max()
        a0 = .75 * U(al) + d / 8 * U(al) / np.tan(al) + d / 4 * Up(al); c0 = (np.abs(e(al) - a0) * np.sin(al) ** 2 / d ** 2).max()
        fold = brentq(lambda a: e(a + 1e-3 * a) - e(a - 1e-3 * a), .6 * T0(d), 1.6 * T0(d)); h = .03 * fold
        e2 = (e(fold + h) - 2 * e(fold) + e(fold - h)) / h ** 2
        out.append('d=%g series-exact %.1e, scaled error %.4f, fold/(d/12)^(1/3) %.4f, curvature %.4f' % (d, ser, c0, fold / T0(d), e2))
        ok &= ser < 1e-6 and c0 < .05
    return ok and abs(fold / T0(d) - 1) < .03 and abs(e2 - 2.25) < .1, out


def claim5():
    """Sigma = (B I + d^2 B' I')/W = mean of Phi(gamma)(1-cos phi), and Phi >= d^-2 (K0(g/d)-K0(pi/2d))"""
    ok = True; worst = 0; low = 9
    for d in (0.2, 0.1, 0.05):
        P = riccati(d); n = int(4000 / 1); W = wts(n, d)
        r = solve_ivp(lambda t, z: [-P(PI - t) / d], [PI / 2, 1e-3 * d], [0.0], rtol=1e-10, atol=1e-12, dense_output=True)
        # Phi = c exp(z) with flux: -d^2 sin(g) Phi' -> 1 at the pole
        g0 = 1e-3 * d; q0 = P(PI - g0) if g0 >= d else None
        # q near the pole continued with the same Riccati equation run toward the pole
        rq = solve_ivp(lambda t, q: (q * q - 1 - d * q / np.tan(t)) / d, [2 * d, g0], [P(PI - 2 * d)], method='Radau', rtol=1e-10, atol=1e-12, dense_output=True)
        qf = lambda t: rq.sol(t)[0] if t < 2 * d else P(PI - t)
        rz = solve_ivp(lambda t, z: [-qf(t) / d], [PI / 2, g0], [0.0], rtol=1e-9, atol=1e-11, dense_output=True)
        c = 1 / (d * math.sin(g0) * qf(g0) * math.exp(rz.sol(g0)[0]))
        Phi = lambda g: c * math.exp(rz.sol(max(g, g0))[0]) + (math.log(g0 / g) / d ** 2 if g < g0 else 0)
        for a in (.3 * d, d, 3 * d):
            gam = lambda f: 2 * math.asin(math.sin(a) * math.sin(f / 2))
            rhs = quad(lambda f: Phi(gam(f)) * (1 - math.cos(f)), 0, PI, limit=100, epsrel=1e-7)[0] / PI
            p, q = P(a), qf(a); lhs = (1 - p * q) / (d * math.sin(a) * (p + q)); worst = max(worst, abs(lhs / rhs - 1))
        for g in np.linspace(.2 * d, 1.5, 12):
            low = min(low, Phi(g) * d * d / (k0(g / d) - k0(PI / 2 / d)))
    ok = worst < 1e-3 and low > .999
    return ok, ['relative error of the identity %.1e, min Phi/lower bound %.4f' % (worst, low)]


def full_check(n, d, a, h):
    """full linearization eigenvalues at two margin speeds, temperature signs on a grid; independent quadrature"""
    g, wg = np.polynomial.legendre.leggauss(n + 6); j = np.arange(n + 1.0); xa = math.cos(a)
    V = lambda x: np.array([eval_legendre(k, x) for k in range(n + 1)])
    y = xa * g; A = (2 * j + 1) / 4 * (V(g) @ (wg * (1 - g * g / 2)) + V(y) @ (xa * wg * (1 - y * y / 2)))
    l = 1 + d * d * j * (j + 1); t = A / l; z = np.cos((np.arange(20000) + .5) * PI / 20000); T = np.polynomial.legendre.legval(z, t)
    res = abs(np.polynomial.legendre.legval(xa, t) - h); out = np.abs(z) > xa; near = np.abs(np.abs(z) - xa) < 1e-6
    prof = np.all((T < h) == out) if not near.any() else np.all(((T < h) == out)[~near])
    dT = np.polynomial.legendre.legval(xa, np.polynomial.legendre.legder(t)); p = V(np.array([xa]))[:, 0]; pm = p * (-1.0) ** j; Sx = 1 - xa * xa / 2
    J = np.zeros((n + 3, n + 3)); J[:n + 1, :n + 1] = -np.diag(l)
    J[:n + 1, n + 1] = (2 * j + 1) / 4 * Sx * p; J[:n + 1, n + 2] = (2 * j + 1) / 4 * Sx * pm
    mx = []
    for r1, r2 in ((1, 1), (.1, 5)):
        J[n + 1, :n + 1] = r1 * p; J[n + 1, n + 1] = r1 * dT; J[n + 2, :n + 1] = r2 * pm; J[n + 2, n + 2] = r2 * dT
        mx.append(np.linalg.eigvals(J).real.max())
    return res < 1e-9 and bool(prof) and max(mx) < 0, max(mx)


def two_states(n, d):
    """search one h with two equal margin states of positive slope in a, close to the equator"""
    al = np.linspace(PI / 2 - 4 * d * math.log(1 / d), PI / 2 - .2 * d, 6000); F, dF, _ = sym_curve(al, n, d)
    mins = [i for i in range(len(al) - 1) if dF[i] < 0 <= dF[i + 1]]
    f = lambda a: sym_curve(np.array([a]), n, d)[0][0]
    for i in mins:
        left = [k for k in range(i) if dF[k] > 0 >= dF[k + 1]]
        if not left: continue
        k = left[-1]; hi = min(F[k], F[i:].max()); lo = F[i]; h = lo + .5 * (hi - lo)
        # rising branches (in a) below k and above i
        k0_ = k
        while F[k0_] > h: k0_ -= 1
        i0 = i
        while F[i0] < h: i0 += 1
        return h, brentq(lambda a: f(a) - h, al[k0_], al[k0_ + 1], xtol=1e-15), brentq(lambda a: f(a) - h, al[i0 - 1], al[i0], xtol=1e-15)
    return None


def claim6():
    """lower bound mechanism: explicit pairs of admissible states below the threshold, and tail lemma constants"""
    out = []; ok = True
    for d, n in ((.1, 30), (.1, 32), (.07, 80), (.05, 228)):
        r = two_states(n, d)
        if r is None: ok = False; out.append('d=%g N=%d no pair' % (d, n // 2)); continue
        h, a, b = r; ca, cb = full_check(n, d, a, h), full_check(n, d, b, h)
        out.append('d=%g N=%d h=%.10f margins %.7f %.7f admissible %s %s' % (d, n // 2, h, math.cos(a), math.cos(b), ca[0], cb[0])); ok &= ca[0] and cb[0]
    ctl = two_states(34, .1) is None; out.append('control: d=0.1 N=17 has no pair: %s' % ctl)
    # tail lemma: every partial sum n < j <= M, derivatives of total order r = 0..3, self part and cross part
    for d in (.1, .05):
        n = 2 * math.ceil(SC(d)); M = 12 * n; al = np.geomspace(1.5 / n, 1.55, 45); P, D, C = tab(al, M)
        j = np.arange(M + 1.0)[:, None]; lam = j * (j + 1); x, y = np.cos(al), np.sin(al); w = wts(M, d)
        s = y * (1 - x * x / 2); s1 = x * (1 - x * x / 2) + y * y * x
        s2 = -y * (1 - x * x / 2) + 3 * x * x * y - y ** 3
        D2 = -x / y * D - lam * P; D3 = D / y ** 2 - x / y * D2 - lam * D
        Pd = [P, D, D2, D3]; Cd = [C, s * P, s1 * P + s * D, s2 * P + 2 * s1 * D + s * D2]; bi = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]
        self_, cross = [], []
        for r in range(4):
            t = .5 * w[:, None] * sum(bi[r][k] * Pd[k] * Cd[r - k] for k in range(r + 1))
            self_.append((np.abs(np.cumsum(t[n + 1:], 0)) * d * d * al * n ** (3. - r)).max())
            c = 0
            for m in np.unique(np.geomspace(n + 1, M, 25).astype(int)):
                sg = (.5 * w * (-1.) ** np.arange(M + 1))[n + 1:m + 1, None]
                for k in range(r + 1):
                    z = np.abs((sg * Pd[k][n + 1:m + 1]).T @ Cd[r - k][n + 1:m + 1]); ga = PI - al[:, None] - al[None, :]
                    if r == 3: z = np.where(ga >= PI / 4, z, 0)
                    c = max(c, (z * d * d * n ** (3. - r) * ga * np.sqrt(al[:, None] / al[None, :])).max())
            cross.append(c)
        out.append('d=%g tail constants for r=0..3, self %s cross %s' % (d, ' '.join('%.2f' % v for v in self_), ' '.join('%.2f' % v for v in cross)))
        ok &= max(self_) < 3 and max(cross) < 3
    return ok and ctl, out


if __name__ == '__main__':
    C = [claim1, claim2, claim3, claim4, claim5, claim6]; pick = [int(a) for a in sys.argv[1:]] or range(1, 7); good = True
    for i in pick:
        r, out = C[i - 1](); good &= bool(r)
        print('CLAIM %d: %s  %s' % (i, 'PASS' if r else 'FAIL', C[i - 1].__doc__.strip().replace('\n', ' ')))
        for o in out: print('    ' + o)
    print('ALL PASS' if good else 'SOME FAIL'); sys.exit(0 if good else 1)
