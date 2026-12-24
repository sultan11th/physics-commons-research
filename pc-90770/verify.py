#!/usr/bin/env python3
"""Numerical checks of the six claims in README.md / proof.md. Run: python3 -I verify.py
The theorem is proved in proof.md. This program does not test the theorem itself. It is floating point evidence, not
part of the proof. Claims 1, 2, 4: the statement of the lemma is tested on instances. Claims 3 and 5: ONLY auxiliary
operator bounds used in the proofs are tested, not the absence of a moment and not the existence of the limits.
Claim 6: ONLY U = 0 and the order U^2 are tested. PASS means that these tests passed. Needs numpy only. Exit 0 iff all claims pass."""
import sys
import numpy as np
PI = np.pi
OK = {}

def report(n, ok, text):
    OK[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)

def Nfree(e, Del):
    return 0.5 - np.arctan(e / Del) / PI

# ---------- exact diagonalization tools (Jordan-Wigner) ----------
def cops(M):
    sz = np.diag([1., -1.]); a = np.array([[0, 1.], [0, 0]]); out = []
    for j in range(M):
        m = np.array([[1.]])
        for i in range(M):
            m = np.kron(m, sz if i < j else (a if i == j else np.eye(2)))
        out.append(m)
    return out

def heat(H):
    w, V = np.linalg.eigh(H); w0 = w[0]
    return lambda x: (V * np.exp(-x * (w - w0))) @ V.T

# ---------- claim 1: order with and without spin flips ----------
S = 3
C = cops(2 * S); NN = [c.T @ c for c in C]
C1 = cops(S); N1 = [c.T @ c for c in C1]

def H2(e, U, b, v, t):
    H = np.zeros((4 ** S,) * 2)
    for s in (0, 1):
        o = s * S
        H += (e - (b if s == 0 else -b)) * NN[o]
        for j in range(S - 1):
            H -= (v if j == 0 else t[j - 1]) * (C[o + j].T @ C[o + j + 1] + C[o + j + 1].T @ C[o + j])
    return H + U * NN[0] @ NN[S]

def H1(e, v, t):
    H = e * N1[0]
    for j in range(S - 1):
        H = H - (v if j == 0 else t[j - 1]) * (C1[j].T @ C1[j + 1] + C1[j + 1].T @ C1[j])
    return H

def corr(E, beta, ops):
    ops = sorted(ops, key=lambda x: -x[0])
    M = E(beta - ops[0][0] + ops[-1][0]) @ ops[0][1]
    for (t1, _), (t2, o2) in zip(ops, ops[1:]):
        M = M @ E(t1 - t2) @ o2
    return np.trace(M)

def claim1():
    rng = np.random.default_rng(11)
    sm = C[S].T @ C[0]; sp = sm.T
    hu = [sum(NN[:j + 1]) for j in range(S)]
    hs = hu + [-sum(NN[S:S + j + 1]) for j in range(S)]
    mincov = mincovins = minsand = 1.0; control = 0
    for tr in range(80):
        e = rng.uniform(-3, 2); U = rng.uniform(0, 6); b = rng.uniform(-.5, .5)
        v = rng.uniform(.3, 2); t = rng.uniform(.3, 1.5, S); beta = rng.uniform(2, 10)
        E = heat(H2(e, U, b, v, t)); T = rng.uniform(.1, .5) * beta
        Z = np.trace(E(beta)); ins = [(T, sp), (0., sm)]; Zi = corr(E, beta, ins)
        for A in hs:
            for B in hs:
                t1, t2 = rng.uniform(0, beta, 2)
                c0 = corr(E, beta, [(t1, A), (t2, B)]) / Z - corr(E, beta, [(t1, A)]) * corr(E, beta, [(t2, B)]) / Z ** 2
                ci = (corr(E, beta, ins + [(t1, A), (t2, B)]) / Zi
                      - corr(E, beta, ins + [(t1, A)]) * corr(E, beta, ins + [(t2, B)]) / Zi ** 2)
                mincov = min(mincov, c0); mincovins = min(mincovins, ci)
        for en, sg in ((e - b, 1), (e - b + U, -1)):
            F = heat(H1(en, v, t)); d = C1[0]
            for j in range(S):
                t1 = rng.uniform(0, beta)
                f = corr(F, beta, [(T, d.T), (0., d), (t1, sum(N1[:j + 1]))]) / corr(F, beta, [(T, d.T), (0., d)])
                g = corr(E, beta, ins + [(t1, hu[j])]) / Zi
                minsand = min(minsand, sg * (f - g))
        if tr < 20:   # negative control: attractive interaction violates the order
            En = heat(H2(e, -abs(U) - 1, b, v, t)); Zn = np.trace(En(beta))
            c = corr(En, beta, [(.3 * beta, hs[0]), (0., hs[S])]) / Zn - np.trace(En(beta) @ hs[0]) * np.trace(En(beta) @ hs[S]) / Zn ** 2
            control += c < -1e-9
    ok = mincov > -1e-10 and mincovins > -1e-10 and minsand > -1e-10 and control >= 15
    report(1, ok, f"min covariance {mincov:.1e}, with spin flips {mincovins:.1e}, min sandwich margin {minsand:.1e}; "
                  f"control U<0 violates the order in {control}/20 cases")

# ---------- claim 2: displaced charge below one, uniformly in D ----------
def leg(n, a, b):
    x, w = np.polynomial.legendre.leggauss(n)
    return a + (b - a) * (x + 1) / 2, w * (b - a) / 2

def chain(e, Del, D, M):
    j = np.arange(1, M)
    off = np.concatenate([[np.sqrt(2 * D * Del / PI)], D * j / np.sqrt(4. * j * j - 1)])
    h = np.diag(off, 1); h = h + h.T; h[0, 0] = e
    return h

def proj(h):
    w, V = np.linalg.eigh(h); V = V[:, w < 0]
    return V @ V.T

def charge(e, e2, Del, D, r):
    th, wt = leg(60, 0., 18.); lw, ww = leg(400, -12., 12.); om = D * np.exp(lw)
    ch = np.cosh(th); tot = 0.
    for o, w in zip(om, ww * om):
        y = o / D; x = y + np.sqrt(1 + y * y) * ch; X = np.outer(x, x)
        Sr = 1 - (2 * Del / (PI * D)) * (wt @ (r * (X - r) / (X + r) ** 2) @ wt)
        L = 1j * (2 * Del / PI) * np.arctan(D / o)
        tot += w * Sr * (1 / (1j * o - e + L) - 1 / (1j * o - e2 + L)).real / PI
    return tot

def claim2():
    worst_formula = worst_limit = 0.; vmax = 0.
    for (e, U, Del, D) in [(-1, 2, .5, 1.), (-1.5, 4, .3, 20.), (.3, 3, 1., 3.)]:
        dg = []; r = 1 - 1 / 25.
        for m in (400, 800):       # the error of the truncated chain is of order 1/m at fixed parity
            P0 = proj(chain(e, Del, D, m)); P1 = proj(chain(e + U, Del, D, m)); k = r ** np.arange(len(P0))
            dg.append(k @ np.diag(P0 - P1)); vmax = max(vmax, .5 * np.sum((k[:, None] - k[None, :]) ** 2 * P0 ** 2))
        worst_formula = max(worst_formula, abs(2 * dg[1] - dg[0] - charge(e, e + U, Del, D, r)))
        worst_limit = max(worst_limit, abs(charge(e, e + U, Del, D, 1 - 1e-6) - (Nfree(e, Del) - Nfree(e + U, Del))))
    Pb = proj(chain(0., 1., 1., 1201)[1:, 1:]); i = np.arange(len(Pb))
    pm = (np.abs(Pb) * np.abs(i[:, None] - i[None, :]))[:500, :500].max()
    control = Nfree(-1, 1e-9) - Nfree(1, 1e-9)       # free spin: hybridization -> 0, the charge reaches 1
    ok = worst_formula < 2e-3 and worst_limit < 1e-4 and pm <= 1 and vmax < 1 and control > 1 - 1e-6
    report(2, ok, f"formula vs diagonalization {worst_formula:.1e}, limit error {worst_limit:.1e}, max|P_ij||i-j| {pm:.3f}, "
                  f"variance <= {vmax:.3f}; control free spin gives {control:.6f}")

# ---------- claim 3: exact operator estimates behind the Goldstone argument ----------
def claim3():
    rng = np.random.default_rng(5); r1 = r2 = 0.; dc = 0.; comm = 0.
    M = 4; c = cops(2 * M); up = c[:M]; dn = c[M:]
    for tr in range(12):
        eps = rng.uniform(-2, 1); U = rng.uniform(0, 5); g = rng.uniform(.2, 1.5); k = np.array([-rng.uniform(.2, 1), rng.uniform(.2, 1), rng.uniform(1, 2)])
        H = U * up[0].T @ up[0] @ dn[0].T @ dn[0]
        for s in (up, dn):
            H = H + eps * s[0].T @ s[0] + sum(k[j] * s[j + 1].T @ s[j + 1] + g * (s[j + 1].T @ s[0] + s[0].T @ s[j + 1]) for j in range(3))
        w, V = np.linalg.eigh(H); Om = V[:, 0]
        for j in (1, 2):
            r1 = max(r1, np.linalg.norm(up[j + 1] @ Om) * k[j] / g)
            for l in (1, 2):
                r2 = max(r2, np.linalg.norm(dn[l + 1] @ up[j + 1] @ Om) * k[j] * k[l] / g ** 2)
        kap = rng.normal(size=(3, 3)); kap = kap + kap.T
        T = dn[0].T @ up[0] + sum(kap[i, j] * dn[i + 1].T @ up[j + 1] for i in range(3) for j in range(3))
        cb = sum((k[i] - k[j]) * kap[i, j] * dn[i + 1].T @ up[j + 1] for i in range(3) for j in range(3))
        rv = 1 - kap.sum(axis=1)
        rhs = cb + g * sum(rv[i] * (dn[i + 1].T @ up[0] - dn[0].T @ up[i + 1]) for i in range(3))
        comm = max(comm, np.abs(H @ T - T @ H - rhs).max())
    for D in (1., 10., 1000.):                    # double commutator of the diagonal charge, times rho
        for rho in (5., 50., 500.):
            r = 1 - 1 / (rho * D); j = np.arange(0, int(60 * rho * D) + 2)
            t = np.where(j == 0, np.sqrt(2 * D / PI), D * np.maximum(j, 1) / np.sqrt(4. * np.maximum(j, 1) ** 2 - 1))
            dc = max(dc, rho * np.sum(t * (r ** j - r ** (j + 1)) ** 2))
    ok = r1 <= 1 + 1e-9 and r2 <= 1 + 1e-9 and comm < 1e-10 and dc < 2
    report(3, ok, f"[auxiliary bounds only, the absence of a moment is not tested] |c(k)Om| k/g <= {r1:.3f}, |c(k')c(k)Om| kk'/g^2 <= {r2:.3f}, commutator formula error {comm:.1e}, "
                  f"rho*double commutator <= {dc:.3f}")

# ---------- claim 4: phase identity for an arbitrary path of the other spin ----------
def ident(beta, Del, eps, R, D, modes, N):
    n = np.arange(-N, N); w = (2 * n + 1) * PI / beta
    Lam = -1j * (2 * Del / PI) * np.arctan(D / np.abs(w)) * np.sign(w) if np.isfinite(D) else -1j * Del * np.sign(w)
    A = np.diag(1j * w - eps - Lam).astype(complex); d = n[:, None] - n[None, :]
    for k, a in modes.items():
        A = A - (a * (d == k) + (np.conj(a) * (d == -k) if k else 0))
    G = np.linalg.inv(A); u = np.where(w > 0, np.exp(-np.clip(w, 0, None) * R), 0)
    lhs = 1 - 2j * Del * (u @ G @ u) / (u @ u)
    W = (2 * PI / beta) * np.exp(-2 * PI * np.abs(d) * R / beta)
    s1, l1 = np.linalg.slogdet(A + 1j * W); s0, l0 = np.linalg.slogdet(A)
    return lhs, -s1 / s0 * np.exp(l1 - l0)

def claim4():
    rng = np.random.default_rng(3); worst = 0.; ctrl = 9.; exact = 0.
    for tr in range(3):
        beta = rng.uniform(8, 14); Del = rng.uniform(.4, 1.); eps = rng.uniform(-1.5, -.4); R = rng.uniform(.5, 1.5)
        modes = {0: rng.uniform(0, .5)}
        for k in range(1, 5):
            modes[k] = .5 * (rng.normal() + 1j * rng.normal())
        for D in (4., 16., np.inf):
            a = [ident(beta, Del, eps, R, D, modes, N) for N in (150, 300, 600)]
            rhs = (8 * a[2][1] - 6 * a[1][1] + a[0][1]) / 3        # Richardson in the frequency cutoff
            err = abs(a[2][0] - rhs)
            if np.isfinite(D):
                worst = max(worst, err / (np.exp(4 * Del / D) - 1))
            if not np.isfinite(D):
                exact = max(exact, err); ctrl = min(ctrl, abs(a[2][0] - np.conj(rhs)))
    ok = worst < 1 and exact < 1e-3 and ctrl > .05
    report(4, ok, f"error/(e^(4 Delta/D)-1) <= {worst:.3f} for finite D, error {exact:.1e} at D=inf; control (conjugate phase) misses by {ctrl:.2f}")

# ---------- claim 5: tilted traces: Hoelder bound and removal of the cutoff ----------
def claim5():
    rng = np.random.default_rng(9); ratio = 0.; wr = 0.
    d = C[0]; Hs = []
    for tr in range(25):
        e = rng.uniform(-2, 1); U = rng.uniform(0, 5); v = rng.uniform(.3, 2); t = rng.uniform(.3, 1.5, S)
        H = H2(e, U, 0., v, t); E = heat(H); l = rng.uniform(.5, 2); del_ = rng.uniform(0, 1.)
        s = NN[0] - NN[S]; F = np.diag(np.exp(del_ * np.diag(s)))      # f = delta*s at the middle of the block
        T = E(l / 2) @ F @ E(l / 2); N = 8; TN2 = np.linalg.matrix_power(T, N - 2); Z = np.trace(TN2 @ T @ T)
        for _ in range(8):
            a = rng.uniform(0, l / 2); q = rng.uniform(0, l / 2)
            X = E(a) @ d @ E(l / 2 - a) @ F @ E(l / 2); Y = E(l / 2) @ F @ E(q) @ d.T @ E(l / 2 - q)
            ratio = max(ratio, abs(np.trace(TN2 @ X @ Y)) / Z / np.exp(4 * del_))
        nc = np.linalg.norm(H @ d - d @ H, 2)
        for tau in (.01, .05, .2):
            if tau < l / 2:
                X = lambda A, B: np.trace(TN2 @ T @ E(l / 2) @ F @ E(l / 2 - tau) @ A @ E(tau) @ B)
                wr = max(wr, abs((X(d, d.T) + X(d.T, d)) / Z - 1) / (2 * tau * nc * np.exp(4 * del_)))
    # rate: int_0^inf e^{-D tau} min(1, tau (1+sqrt D)) d tau <= (1+sqrt D)/D^2, integrable at infinity
    x, w = leg(4000, 0., 60.); rate = max(np.sum(w * np.exp(-x) * np.minimum(1, x / D * (1 + np.sqrt(D)))) / D / ((1 + np.sqrt(D)) / D ** 2) for D in (1., 1e2, 1e4, 1e6))
    ok = ratio <= 1 and wr <= 1 and rate <= 1 + 1e-6
    report(5, ok, f"[auxiliary bounds only, the existence of the limits is not tested] tilted correlator/bound <= {ratio:.3f}, |W(tau)-1|/bound <= {wr:.3f}, rate ratio <= {rate:.4f}")

# ---------- claim 6: final rule, U=0 exactly and to second order in U at D=infinity ----------
def second(e, Del):
    th, wt = leg(300, 0., PI / 2); E = np.tan(th) ** 2; wE = wt * 2 * np.tan(th) / np.cos(th) ** 2
    rho = lambda x: Del / PI / ((x - e) ** 2 + Del ** 2)
    u, wu = leg(1200, -24., 18.); tau = np.exp(u); wtau = wu * tau
    ex = np.exp(-np.outer(tau, E)); gp = ex @ (wE * rho(E)); gm = ex @ (wE * rho(-E))
    sp = -gp ** 2 * gm; sm = gm ** 2 * gp
    Sg = lambda w: np.sum(wtau * (np.exp(1j * w * tau) * sp + np.exp(-1j * w * tau) * sm))
    S0 = np.sum(wtau * (sp + sm))
    z, wz = leg(500, -14., 5.); om = np.exp(z)
    G0 = 1 / (1j * om - e + 1j * Del); Sw = np.array([Sg(o) for o in om])
    dn = np.sum(wz * om * (G0 ** 2 * Sw).real) / PI                      # second order change of n from Sigma_2
    pred = -Del / PI / (e ** 2 + Del ** 2) * S0                          # N'(e) Sigma_2(i0)
    return dn, pred, abs(Sw[0].imag), S0

def claim6():
    w0 = 0.
    for e, Del in ((-1.3, .7), (.4, .2)):                               # U = 0: Sigma = 0, n = N(e) by the spectral integral
        x, w = leg(4000, 0., 1.); y = x / (1 - x) ; n = np.sum(w / (1 - x) ** 2 * Del / PI / ((y + e) ** 2 + Del ** 2))
        w0 = max(w0, abs(n - Nfree(e, Del)))
    err = im = 0.; ctrl = 9.
    for e, Del in ((-.7, .5), (.4, 1.), (1.5, .6), (-.25, .3)):
        dn, pred, i0, S0 = second(e, Del)
        err = max(err, abs(dn - pred) / abs(pred)); im = max(im, i0 / abs(S0)); ctrl = min(ctrl, abs(dn + pred) / abs(pred))
    ok = w0 < 1e-6 and err < 3e-3 and im < 1e-3 and ctrl > 1
    report(6, ok, f"[U=0 and order U^2 only] U=0 error {w0:.1e}; order U^2: relative error of the rule {err:.1e}, |Im Sigma_2(i0+)/Sigma_2(0)| {im:.1e}; "
                  f"control (sign of Re Sigma flipped) misses by {ctrl:.2f}")

if __name__ == "__main__":
    allc = (claim1, claim2, claim3, claim4, claim5, claim6)
    pick = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5, 6]      # optional: run only some claims
    for i in pick:
        allc[i - 1]()
    good = len(OK) == len(set(pick)) and all(OK.values())
    print(("ALL CLAIMS PASS (numerical tests of the scope stated in each line, not a test of the theorem)" if len(set(pick)) == 6 else "SELECTED CLAIMS PASS") if good else "SOME CLAIM FAILED")
    sys.exit(0 if good else 1)
