#!/usr/bin/env python3
"""Certified bound A' for ordered CSA/DF sums (self-contained, numpy only).  See proof.md.
Usage: python3 -I verify.py                               full check, one line per claim
       python3 -I verify.py --one 19                      one file with a line per fragment
       python3 -I verify.py --supplement P450.json RU.json  checks for the two files that are not shipped
       (add --pad F to any call to multiply every rounding allowance by F)
       python3 -I verify.py --file PATH N ETA POLICY_JSON  any other file of the same schema"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(_v, "1")
import sys, json, lzma, itertools, hashlib, time, math
import numpy as np

PAD = 1.0                  # option --pad F multiplies every rounding allowance by F (robustness test)
if "--pad" in sys.argv: _i = sys.argv.index("--pad"); PAD = float(sys.argv[_i + 1]); del sys.argv[_i:_i + 2]
UU = PAD * 2.0 ** -53
UP = 1.0 + 1e-9 * PAD            # inflation of every reported scalar (dominates scalar rounding)
def fro(M): return float(np.sqrt(np.sum(np.abs(M) ** 2))) * UP
def gam(n): return 4.0 * (n + 4) * UU     # safe for real and complex products, any summation order

class Ball:
    """Exact matrix known up to Frobenius radius r around the float array m."""
    __slots__ = ("m", "r")
    def __init__(s, m, r=0.0): s.m = m; s.r = float(r)
    def norm(s): return fro(s.m) + s.r
def bmul(A, B, inner):     # A @ B, stacks allowed: Frobenius norms over the whole stack
    a, b = fro(A.m), fro(B.m)
    return Ball(A.m @ B.m, (a * B.r + A.r * b + A.r * B.r + gam(inner) * a * b) * UP)
def badd(A, B, sg=1.0):
    m = A.m + sg * B.m
    return Ball(m, (A.r + B.r + 2 * UU * fro(m)) * UP)

class Space:
    """Constants and orthonormal bases of traceless symmetric / antisymmetric real N x N matrices."""
    def __init__(s, N, eta):
        s.N, s.eta = N, eta
        s.v = (2 * eta - eta % 2 - eta ** 2 / N) * UP
        s.C = (eta * (N + 2 - eta / 2) - eta ** 2 / N) * UP
        s.nu = eta / N
        s.iu = np.triu_indices(N, 1)
        s.x = 2 * (gam(N) * math.sqrt(N) + 8 * UU * math.sqrt(N) + 16 * UU)   # rounding of one unit coefficient vector
        H = np.zeros((N - 1, N))
        for k in range(1, N): H[k - 1, :k] = 1 / math.sqrt(k * (k + 1)); H[k - 1, k] = -k / math.sqrt(k * (k + 1))
        s.H = Ball(H, 8 * UU * math.sqrt(N))
        s.ns, s.na = N - 1 + len(s.iu[0]), len(s.iu[0])
    def cs(s, X):          # coefficients of (stack of) symmetric matrices, trace dropped
        N = s.N; d = np.diagonal(X.m, axis1=-2, axis2=-1)
        o = X.m[..., s.iu[0], s.iu[1]] * math.sqrt(2)
        m = np.concatenate([d @ s.H.m.T, o], -1)
        return Ball(m, (X.r + (gam(N) * math.sqrt(N) + s.H.r + 4 * UU) * fro(X.m)) * UP)
    def ca(s, X):
        m = X.m[..., s.iu[0], s.iu[1]] * math.sqrt(2)
        return Ball(m, (X.r + 4 * UU * fro(m)) * UP)
    def ms(s, c):
        N = s.N; X = np.zeros(c.m.shape[:-1] + (N, N)); o = c.m[..., N - 1:] / math.sqrt(2)
        X[..., s.iu[0], s.iu[1]] = o; X[..., s.iu[1], s.iu[0]] = o
        i = np.arange(N); X[..., i, i] = c.m[..., :N - 1] @ s.H.m
        return Ball(X, (c.r + (gam(N) * math.sqrt(N) + s.H.r + 4 * UU) * fro(c.m)) * UP)
    def ma(s, c):
        N = s.N; X = np.zeros(c.m.shape[:-1] + (N, N)); o = c.m / math.sqrt(2)
        X[..., s.iu[0], s.iu[1]] = o; X[..., s.iu[1], s.iu[0]] = -o
        return Ball(X, (c.r + 4 * UU * fro(c.m)) * UP)
    # ---- one-body ranges on the sector -------------------------------------------------
    def hi(s, g):          # max of sum g_j n_j, 0<=n_j<=2 integer, sum n_j = eta (last axis)
        t = np.sort(g, -1)[..., ::-1]; k = s.eta // 2
        r = 2 * t[..., :k].sum(-1)
        return r + t[..., k] if s.eta % 2 else r
    def rng(s, g):         # (half range, centre) of sum g_j (n_j - nu)
        g = np.asarray(g); m = s.nu * g.sum(-1); a = s.hi(g) - m; b = s.hi(-g) + m
        return (a + b) / 2 * UP + 1e-14 * PAD * np.abs(g).sum(-1), (a - b) / 2
    def absmax(s, g):
        g = np.asarray(g); m = s.nu * g.sum(-1)
        return np.maximum(s.hi(g) - m, s.hi(-g) + m) * UP + 1e-14 * PAD * np.abs(g).sum(-1)
    def eigs(s, X):        # eigenvalues of a stack of Hermitian matrices with an individual error bound
        e, V = np.linalg.eigh(X); N = s.N; Vh = np.conj(np.swapaxes(V, -1, -2))
        f = lambda M: np.sqrt((np.abs(M) ** 2).sum((-1, -2)))
        nx = f(X); d = f(Vh @ V - np.eye(N)) + gam(N) * N * 1.01
        res = f(X - (V * e[..., None, :]) @ Vh) + 3 * gam(N) * N * 1.01 * (nx + np.abs(e).max(-1))
        return e, (res + d * np.abs(e).max(-1)) * 1.001
    def one(s, X, herm=True, half=True):   # norm or half range of the one-body operator of a Ball matrix
        M = X.m if herm else 1j * X.m
        e, err = s.eigs(M[None]); f = s.rng(e)[0] if half else s.absmax(e)
        return (float(f[0]) + s.eta * 2 * (float(err[0]) + X.r)) * UP
    def caps(s, X, extra): # bound on <(X_k)^2> for a stack of nearly unit Hermitian matrices
        e, err = s.eigs(X); return (s.absmax(e) + 2 * s.eta * (err + extra)) ** 2 * UP
    # ---- two-body bounds ----------------------------------------------------------------
    @staticmethod
    def lp(lam, cap, tot):
        k = np.nonzero(lam > 0)[0]; k = k[np.argsort(-lam[k])]
        c = np.cumsum(cap[k]); x = np.minimum(cap[k], np.maximum(0, tot - np.concatenate([[0], c[:-1]])))
        return float((lam[k] * x).sum()) * UP
    def dec(s, W):         # W = Q diag(lam) Q^T + E ; returns lam, Q, |E|_F incl. radius, orthogonality defect
        lam, Q = np.linalg.eigh(W.m); n = len(lam); o = np.argsort(-np.abs(lam)); lam = lam[o]; Q = Q[:, o]
        sn = math.sqrt(n) * 1.01
        E = fro(W.m - (Q * lam) @ Q.T) + 3 * gam(n) * sn * fro(lam) + W.r
        return lam, Q, E * UP, (fro(Q.T @ Q - np.eye(n)) + gam(n) * sn * sn) * UP
    def capvec(s, X, n, m, d):
        c = np.full(n, s.v * (1 + 3 * d)); c[:m] = np.minimum(c[:m], s.caps(X, s.x)); return c
    def symdec(s, W, m=150):
        lam, Q, E, d = s.dec(W); m = min(m, len(lam)); L = s.ms(Ball(Q[:, :m].T.copy()))
        return dict(lam=lam, Q=Q, E=E, d=d, L=L, cap=s.capvec(L.m, len(lam), m, d))
    def half(s, S, k0=0):  # half range of 1/2 sum_{k>=k0} lam_k X_k^2 + residual
        l, c, t = S["lam"][k0:], S["cap"][k0:], s.C * (1 + S["d"])
        return (.25 * (s.lp(l, c, t) + s.lp(-l, c, t)) + .5 * s.C * S["E"]) * UP
    def coup(s, C, m=90):  # norm of 1/2 sum C_sa {X_s, Y_a}
        u, sg, w = np.linalg.svd(C.m, full_matrices=False); n = len(sg); sn = math.sqrt(n) * 1.01
        E = fro(C.m - (u * sg) @ w) + 3 * gam(n) * sn * fro(sg) + C.r
        d = fro(u.T @ u - np.eye(n)) + fro(w @ w.T - np.eye(n)) + 2 * gam(s.ns) * sn * sn; m = min(m, n)
        X = (s.ms(Ball(u[:, :m].T.copy())).m + 1j * s.ma(Ball(w[:m].copy())).m) / math.sqrt(2)
        return (.5 * s.lp(sg, s.capvec(X, n, m, d), s.C * (1 + d)) + s.C * E) * UP
    def two(s, Ws, Wa, m=90):  # norm of 1/2 sum Ws XX + 1/2 sum Wa H'H' (H' = i Y)
        a, b = s.dec(Ws), s.dec(Wa); m1, m2 = min(m, s.ns), min(m, s.na)
        c1 = s.capvec(s.ms(Ball(a[1][:, :m1].T.copy())).m, s.ns, m1, a[3])
        c2 = s.capvec(1j * s.ma(Ball(b[1][:, :m2].T.copy())).m, s.na, m2, b[3])
        l = np.concatenate([a[0], b[0]]); c = np.concatenate([c1, c2]); t = s.C * (1 + a[3] + b[3])
        return (.5 * max(s.lp(l, c, t), s.lp(-l, c, t)) + .5 * s.C * (a[2] + b[2])) * UP
    # ---- commutators --------------------------------------------------------------------
    def br(s, A, B): return badd(bmul(A, B, s.N), bmul(B, A, s.N), -1.0)
    def adG(s, G, W, T):   # [G, B] = 1/2 sum C {X_s,Y_a} + E(t)
        C = s.ca(s.br(G, s.ms(W))); return C, s.br(G, T)
    def nD(s, D): return (s.coup(D[0]) + s.one(D[1], False, False)) * UP
    def adD(s, L, D):      # norm of [L, D] for symmetric L
        C, t = D
        Ws = s.cs(s.br(L, s.ma(C))); Ws = badd(Ws, Ball(Ws.m.T, Ws.r))
        Wa = s.ca(s.br(L, s.ms(Ball(C.m.T.copy(), C.r)))); Wa = badd(Wa, Ball(Wa.m.T, Wa.r)); Wa.m = -Wa.m
        return (s.two(Ws, Wa) + s.one(s.br(L, t), True, False)) * UP

# ---------------------------------------------------------------------------------------------
def load(path, sp):
    """Fragments as (U ball, alpha, beta, coefficient radius). Decimal input is read to nearest double."""
    raw = open(path, "rb").read(); raw = lzma.decompress(raw) if path.endswith(".xz") else raw
    d = json.loads(raw); N = sp.N; iu = np.triu_indices(N, 1); iU = np.triu_indices(N); out = []; I = np.eye(N)
    for f in d["fragments"]:
        K = np.zeros((N, N)); k = f["K"]
        if k is not None:
            if isinstance(k[0], list):
                for i, j, x in k: K[i, j] = float(int(x))
            else: K[iu] = [float(int(x)) for x in k]
        K = (K - K.T) / float(int(f["Q"])); S = np.array(f["s"], float)[:, None]
        U = np.linalg.solve((I + K).T, (S * (I - K)).T).T
        nk = fro(K) + math.sqrt(N)
        r = fro(U @ (I + K) - S * (I - K)) + (gam(N) * fro(U) + 8 * UU * (1 + fro(U))) * nk
        a = np.zeros(N)
        for i, x in f["alpha"]: a[i] = float(x)
        b = np.zeros((N, N)); B = f["beta"]
        if isinstance(B, dict):
            g = np.array([float(x) for x in B["g"]]); b = float(B["w"]) * np.outer(g, g)
        elif B and isinstance(B[0], list):
            for i, j, x in B: b[i, j] = b[j, i] = float(x)
        elif B: b[iU] = [float(x) for x in B]; b = b + b.T - np.diag(np.diag(b))
        out.append((Ball(U, r * UP), a, b))
    return out, hashlib.sha256(raw).hexdigest(), cstep(d["fragments"], N)

def cstep(fr, N):
    """Rotations per step, exact zero pattern, formula of the problem statement."""
    C = []
    for f in fr:
        B = f["beta"]; nz = lambda x: float(x) != 0; iU = list(zip(*np.triu_indices(N)))
        if isinstance(B, dict): g = [i for i in range(N) if nz(B["g"][i])]; b = [(i, j) for i in g for j in g if i <= j]
        elif B and isinstance(B[0], list): b = [(min(i, j), max(i, j)) for i, j, x in B if nz(x)]
        else: b = [ij for ij, x in zip(iU, B or []) if nz(x)]
        al = [i for i, x in f["alpha"] if nz(x)]; k = len(set(al) | {i for ij in b for i in ij}); g = k * N - k * (k + 1) // 2
        cg = 0 if f["K"] is None else 2 * min(N * (N - 1) // 2, 2 * g)
        C.append(cg + 4 * sum(i != j for i, j in b) + sum(i == j for i, j in b) + 2 * len(al))
    return 2 * sum(C) - C[-1]

def frag(sp, a, b):
    """H = const + sum_i mu_i/2 (g_i.y - c_i)^2 + Lam.y + R, |R| half range <= eR ; y = n - nu."""
    N = sp.N; P = np.eye(N) - 1.0 / N; q = P @ b @ P; q = (q + q.T) / 2
    mu, g = np.linalg.eigh(q); o = np.argsort(-np.abs(mu)); mu = mu[o]; g = g[:, o]
    l = a + sp.nu * b.sum(1); h, c = sp.rng(g.T); Lam = l + g @ (mu * c)
    nb = fro(b); E = fro(q - (g * mu) @ g.T) + 12 * gam(N) * N * nb
    eR = (.5 * sp.v * E + math.sqrt(sp.v) * 8 * gam(N) * N * (fro(a) + nb * (sp.nu * N + sp.eta))) * UP
    d = fro(g.T @ g - np.eye(N)) + gam(N) * N * 1.03
    return dict(l=l, mu=mu, g=g, h=h, c=c, Lam=Lam, eR=eR, cap=sp.absmax(g.T) ** 2 * UP, d=d)
def hfrag(sp, F, i0=0, lin=None):   # half range of modes i>=i0 plus the linear form lin
    # uncentred squares: cap on <(g_i.y)^2>, sum <= v ; linear part passed explicitly
    m, c, t = F["mu"][i0:], F["cap"][i0:], sp.v * (1 + F["d"])
    return (.25 * (sp.lp(m, c, t) + sp.lp(-m, c, t)) + (float(sp.rng(lin)[0]) if lin is not None else 0.) + F["eR"]) * UP

def witness(sp, fr, S, T):
    """Lower bound on ||[H_a, B_a]|| from <Phi|[H_a,B_a]|Phi_i^x>, Phi closed shell in the fragment basis."""
    if sp.eta % 2: return 0.0
    U, a, b = fr; N = sp.N; k = sp.eta // 2; o = np.argsort(np.diag(U.m.T @ T.m @ U.m) + 1e-3 * a); U0 = U.m[:, o]
    n = np.zeros(N); n[o[:k]] = 2; E = lambda n: a @ n + .5 * n @ b @ n
    Ls = np.einsum("pi,kpq,qj->kij", U0, sp.ms(Ball(S["Q"].T.copy())).m, U0, optimize=True); oo = Ls[:, :k, :k]; ov = Ls[:, :k, k:]
    F = (U0.T @ T.m @ U0)[:k, k:] + np.einsum("k,kij->ij", S["lam"] * 2 * np.trace(oo, axis1=1, axis2=2), ov) \
        + .5 * np.einsum("k,kij,kjx->ix", S["lam"], ov, Ls[:, k:, k:], optimize=True) - .5 * np.einsum("k,kij,kjx->ix", S["lam"], oo, ov, optimize=True)
    best = 0.
    for i in range(k):
        for x in range(N - k):
            m = n.copy(); m[o[i]] -= 1; m[o[k + x]] += 1; best = max(best, math.sqrt(2) * abs((E(n) - E(m)) * F[i, x]))
    return best - 1e-5 * (1 + best)

def bound(frs, sp, pol, log=None):
    """A' = sum_a X_a/12 + Y_a/24.  pol: L2 = fragments with direct double commutators, K = tail modes used
    there, L1 = fragments with mode-resolved single commutators, m = fragment modes, step = tail stride."""
    M = len(frs); N = sp.N; F = [frag(sp, a, b) for _, a, b in frs]
    hs = [hfrag(sp, f, 0, f["l"]) for f in F]
    W = Ball(np.zeros((sp.ns, sp.ns))); T = Ball(np.zeros((N, N))); hB = None; tot = 0.0; rows = []
    I = np.eye(N)
    for a in range(M - 2, -1, -1):
        U, al, b = frs[a + 1]
        # rows of Y: traceless coefficients of u_k u_k^T
        X = Ball(U.m.T[:, :, None] * U.m.T[:, None, :], (2 * U.r * (1 + U.r) + 2 * UU * math.sqrt(N)) * UP)
        Y = sp.cs(X); W = badd(W, bmul(Ball(Y.m.T, Y.r), bmul(Ball(b, UU * fro(b)), Y, N), N))
        W.m = (W.m + W.m.T) / 2
        l = F[a + 1]["l"]; T = badd(T, bmul(Ball(U.m * l, (U.r + 2 * UU * math.sqrt(N)) * fro(l) + math.sqrt(N) * gam(N) * N * (fro(al) + fro(b))), Ball(U.m.T, U.r), N))
        T.m = (T.m + T.m.T) / 2
        lev = 2 if a < pol["L2"] else 1 if a < pol["L1"] else 0
        cheap = hB + hs[a + 1] if hB is not None else hs[a + 1]
        if lev or (M - 2 - a) % pol["step"] == 0:
            S = sp.symdec(W); hT = sp.one(T); hB = min(cheap, (sp.half(S) + hT) * UP)
        else: hB = cheap
        f = F[a]; Ua = frs[a][0]; ha = hs[a]
        if a == 0 and pol.get("wit"): pol["low"] = witness(sp, frs[0], S, T)
        if ha == 0: continue
        B1 = 2 * ha * hB; Xa = 2 * hB * B1; Ya = 2 * ha * B1
        if lev:
            def G1(g): return bmul(Ball(Ua.m * g, (Ua.r + 2 * UU * math.sqrt(N)) * fro(g)), Ball(Ua.m.T, Ua.r), N)
            nz = int(np.sum(np.abs(f["mu"]) > 1e-9 * max(1e-300, abs(f["mu"][0])))); m = min(pol["m"] if lev == 2 else pol["m1"], nz)
            items = [(abs(f["mu"][i]), float(f["h"][i]), f["g"][:, i]) for i in range(m)]
            hR = hfrag(sp, f, m, f["g"][:, m:] @ -(f["mu"][m:] * f["c"][m:]) )
            D = []; DL = None
            for mu, h, g in items: d = sp.adG(G1(g), W, T); D.append((d, sp.nD(d)))
            GL = G1(f["Lam"]); d = sp.adG(GL, W, T); DL = (d, sp.nD(d))
            single = sum(mu * h * x[1] for (mu, h, g), x in zip(items, D)) + DL[1] + 2 * hR * hB
            B1 = min(B1, single * UP); Xa = min(Xa, 2 * hB * B1); Ya = min(Ya, 2 * ha * B1)
            if lev == 2:
                lead = (GL, DL, None) if m == 0 else (G1(items[0][2]), D[0], items[0])
                G, (d, nd), it = lead; K = min(pol["K"], len(S["L"].m)); run = 0.; tau = T; lam = S["lam"]
                for k in range(K):
                    L = Ball(S["L"].m[k], S["L"].r); e, err = sp.eigs(L.m[None]); hl, cl = sp.rng(e)
                    hl = float(hl[0]) + 2 * sp.eta * (float(err[0]) + L.r); cl = float(cl[0])
                    run += abs(lam[k]) * hl * sp.adD(L, d); tau = badd(tau, Ball(lam[k] * cl * L.m, 4 * UU * abs(lam[k] * cl) * L.norm() + abs(lam[k] * cl) * L.r))
                P = (run + sp.adD(tau, d) + 2 * sp.half(S, K) * nd) * UP
                P = min(P, 2 * hB * nd); GG = sp.adD(G, d)
                if it is None: Xl, Yl, B1l, hl0 = P, GG, nd, float(sp.rng(f["Lam"])[0])
                else:
                    mu, h, _ = it; Xl = mu * (h * P + nd * nd); Yl = mu * mu * h * h * GG; B1l = mu * h * nd; hl0 = mu * h * h / 4
                rest = (single - B1l) * UP + 1e-13 * PAD * single
                Xa = min(Xa, (Xl + 2 * hB * rest) * UP)
                hRR = sum(mu * h * h / 4 for mu, h, _ in items[1:]) + (float(sp.rng(f["Lam"])[0]) if it is not None else 0.) + hR
                Ya = min(Ya, (Yl + 2 * (hl0 + hRR) * rest + 2 * hRR * B1l) * UP)
        c = (Xa / 12 + Ya / 24) * UP; tot = (tot + c) * (1 + 1e-15); rows.append((a, lev, hB, ha, B1, Xa / 12, Ya / 24))
        if log and (lev or a % 20 == 0): print("a %3d lev %d hB %.3f ha %.3f B1 %.3f X/12 %.3f Y/24 %.3f cum %.2f rW %.1e %.0fs" % (rows[-1] + (tot, W.r, time.time() - log)), flush=True)
    return tot, rows, W.r

# ------------------------------ exact small systems ------------------------------------------
def sector(N, eta):
    st = [sum(1 << i for i in c) for c in itertools.combinations(range(2 * N), eta)]; ix = {x: i for i, x in enumerate(st)}
    E = np.zeros((N, N, len(st), len(st)))
    for p in range(N):
        for q in range(N):
            for sg in (0, 1):
                P, Q = 2 * p + sg, 2 * q + sg
                for i, x in enumerate(st):
                    if x >> Q & 1:
                        y = x ^ (1 << Q); z = bin(x & ((1 << Q) - 1)).count("1")
                        if not y >> P & 1: E[p, q, ix[y | 1 << P], i] += (-1) ** (z + bin(y & ((1 << P) - 1)).count("1"))
    return E
def nrm(X): return float(np.linalg.norm(X, 2))
def expm(H, t): e, V = np.linalg.eigh(H); return (V * np.exp(-1j * t * e)) @ V.T
def small_tests(seed, trials, shrink=1.0):
    """Compare every bound with exact matrices. Returns (violations, comparisons, smallest A'/exact ratio)."""
    rng = np.random.default_rng(seed); bad = cnt = 0; worst = 1e9; low = 0
    pols = [dict(L2=9, K=3, L1=9, m=2, m1=2, step=1, wit=1), dict(L2=0, K=0, L1=9, m=9, m1=9, step=1),
            dict(L2=0, K=0, L1=0, m=0, m1=0, step=2), dict(L2=9, K=5, L1=9, m=9, m1=9, step=1)]
    for N, eta in ((2, 1), (2, 2), (2, 3), (3, 2), (3, 3), (3, 4), (3, 5), (4, 3), (4, 4)):
        E = sector(N, eta); s = Space(N, eta); s.v *= shrink; s.C *= shrink
        for trial in range(trials):
            frs = []; H = []
            for m in range(rng.integers(2, 5)):
                U = np.linalg.qr(rng.normal(size=(N, N)) if trial % 2 else np.eye(N) + .2 * rng.normal(size=(N, N)))[0]
                a = rng.normal(size=N) * rng.choice([0, 1]); kind = rng.integers(3); b = rng.normal(size=(N, N)); b = b + b.T
                if kind == 0: g = rng.normal(size=N); b = np.outer(g, g) * rng.normal()
                if kind == 1: b = b * 0; a = rng.normal(size=N)
                frs.append((Ball(U, 1e-14), a, b)); n = np.einsum("pj,qj,pqxy->jxy", U, U, E)
                H.append(np.einsum("j,jxy->xy", a, n) + .5 * np.einsum("jk,jxy,kyz->xz", b, n, n))
            for pol in pols:
                A, rows, _ = bound(frs, s, pol)
                for r in rows:
                    a = r[0]; B = sum(H[a + 1:]); D = B @ H[a] - H[a] @ B; e = np.linalg.eigvalsh(B)
                    for x, y in ((r[2], (e[-1] - e[0]) / 2), (r[4], nrm(D)), (r[5] * 12, nrm(B @ D - D @ B)), (r[6] * 24, nrm(H[a] @ D - D @ H[a]))):
                        cnt += 1; bad += x < y * (1 - 1e-9) - 1e-11
                    if a == 0 and pol.get("wit"): cnt += 1; w = pol.pop("low", 0.); pol["low"] = 0.; bad += w > nrm(D) + 1e-9; low += w > 1e-3
                for t, rr in ((.02, 1), (.3, 1), (.3, 3), (1., 1), (1., 3)):
                    S = expm(H[-1], t / rr)
                    for h in H[-2::-1]: S = expm(h, t / rr / 2) @ S @ expm(h, t / rr / 2)
                    er = nrm(np.linalg.matrix_power(S, rr) - expm(sum(H), t)); b_ = A * t ** 3 / rr ** 2
                    cnt += 1; bad += er > b_ + 1e-11
                    if er > 1e-8: worst = min(worst, b_ / er)
    return bad, cnt, worst, low

# ------------------------------ public files -------------------------------------------------
# name: file, N, eta, sha256, A lower endpoint, r, upper residual endpoint, R (from the public verifier reports), policy
CASES = {
 "14": ("data/sub14.json.xz", 36, 54, "d8152e2a212c488bbd4a05c63f2fc081e93efae7194069964a66eb5649bc6fac", 9584.925647557913, 2538, 0.00011095968465778213, 5985276570,
        dict(L2=6, K=30, L1=30, m=1, m1=1, step=8)),
 "19": ("data/sub19.json.xz", 36, 54, "f7ccea0ed53427405d00e2a00988bb3d06a50297bef117b361a7aa3da6eddd7d", 5542.875630450527, 1922, 9.857032465890946e-05, 3298228880,
        dict(L2=5, K=30, L1=20, m=18, m1=5, step=6)),
 "20": ("data/sub20.json.xz", 54, 54, "5c1af70d06e4f3ac3baa73df18cc364015c8882f3072bf4810b4b4f96681475f", 54836.622943182236, 6331, 0.00023162997321490167, 57417586356,
        dict(L2=4, K=8, L1=12, m=5, m1=4, step=25)),
}
SUPP = {
 "21": (58, 63, "b9d12fa556bdbbe5d723f05cf525801ae155c13b63f4e3257c22a36675643402", 70116.00162909042, 7146, 0.00022678358319321094, 89800537716),
 "22": (56, 64, "7250ae84695aac9864bee2f89f686a6bb2e5ec384b6d289aaf367ffb0c0f14f3", 15441.072547881007, 3370, 0.0002401556013315026, 36016726720),
}
def run(name, log=False, **over):
    p, N, eta, sha, A, r, eps, R, pol = CASES[name]; pol = dict(pol, wit=1, **over); t = time.time(); sp = Space(N, eta)
    fr, h, cs = load(p, sp); Ap, rows, _ = bound(fr, sp, pol, t if log else None)
    rp = math.ceil(math.sqrt(Ap / (0.0016 - eps)) * UP)
    o = dict(name=name, M=len(fr), sha=h == sha, Ap=Ap, A=A, ratio=Ap / A * UP, cs=cs, csok=cs * r == R, rp=rp, Rp=rp * cs, low=pol["low"], sec=time.time() - t)
    print("  file #%s: M=%d hash_ok=%s A'<=%.4f A>=%.4f A'/A<=%.5f, ||[H_1,B_1]||>=%.4f, C_step=%d (R/r matches: %s), steps %d -> %d, rotations at the same budget with A' (not a v2 score) %d  [%.0f s]"
          % (name, o["M"], o["sha"], Ap, A, o["ratio"], o["low"], cs, o["csok"], r, rp, o["Rp"], o["sec"]), flush=True)
    return o
def up2(x): return math.ceil(x * 100) / 100        # reported values are rounded up
def ok(o): return o["sha"] and o["csok"] and 2 * o["Ap"] <= o["A"] and o["low"] > 0

def main():
    a = sys.argv[1:]
    if a and a[0] == "--one": run(a[1], True); return 0
    if a and a[0] == "--supplement":   # P450 has odd eta, where the closed-shell witness does not apply
        good = True
        for name, path in zip(("21", "22"), a[1:3]):
            N, eta, *q = SUPP[name]; CASES[name] = (path, N, eta, *q, dict(L2=4, K=8, L1=14, m=5, m1=4, step=25)); o = run(name)
            g = o["sha"] and o["csok"] and 2 * o["Ap"] <= o["A"] and (eta % 2 == 1 or o["low"] > 0); good &= bool(g)
            print("SUPPLEMENT %s: %s  A' <= %.2f <= A/2" % (name, "PASS" if g else "FAIL", up2(o["Ap"])), flush=True)
        return 0 if good and len(a) == 3 else 1
    if a and a[0] == "--file":     # --file PATH N eta POLICY_JSON
        sp = Space(int(a[2]), int(a[3])); fr, h, cs = load(a[1], sp); print("sha256", h, "fragments", len(fr), "C_step", cs)
        print("A' <=", bound(fr, sp, json.loads(a[4]), time.time())[0]); return 0
    res = []
    def claim(n, good, txt): res.append(bool(good)); print("CLAIM %d: %s  %s" % (n, "PASS" if good else "FAIL", txt), flush=True)
    b, c, w, low = small_tests(11, 5)
    nb = small_tests(11, 2, 0.25)[0]
    print("  negative control: with the constants v and C divided by 4 the same comparison finds %d violations (must be > 0)" % nb)
    claim(1, b == 0 and low > 0 and nb > 0, "inequality tested on exact matrices: %d comparisons, %d violations, smallest A'|t|^3/r^2 over exact error %.4f" % (c, b, w))
    o14 = run("14"); claim(2, ok(o14), "Fe4S4 file #14: A' <= %.2f <= A/2" % (up2(o14["Ap"])))
    o19 = run("19"); claim(3, ok(o19), "Fe4S4 file #19: A' <= %.2f <= A/2" % (up2(o19["Ap"])))
    o20 = run("20"); claim(4, ok(o20), "FeMoco file #20: A' <= %.2f <= A/2" % (up2(o20["Ap"])))
    s = run("19", L2=0); g = s["Ap"] / o19["Ap"]
    claim(5, g > 1.5, "on #19 the direct double-commutator step lowers the bound from %.2f to %.2f (factor > %s)" % (up2(s["Ap"]), up2(o19["Ap"]), 1.5))
    claim(6, o19["Rp"] < 10 ** 9 and o19["csok"], "file #19 meets the 0.0016 budget at t=1 with %d steps and %d < 10^9 rotations when A' replaces A (not a v2 score, the primary question stays open)" % (o19["rp"], o19["Rp"]))
    print("ALL PASS" if all(res) else "SOME CLAIM FAILED"); return 0 if all(res) else 1
if __name__ == "__main__": sys.exit(main())
