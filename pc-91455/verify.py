"""Verifier. Run: python3 -I verify.py (needs numpy). Reads certificate.json. Notation and proofs: proof.md"""
import sys, numpy as np, json, time
from math import pi, sqrt, exp, log, cos, sin
np.seterr(all="ignore")
TAU0 = pi ** -0.25
VIEW = np.lib.stride_tricks.sliding_window_view

# ---------- kernel functions ----------
def zq(z):                       # z/(1-exp(-z)), increasing
    return np.where(z < 1e-9, 1 + z / 2, z / -np.expm1(-np.maximum(z, 1e-9)))
def c2m(z):                      # z*coth(z/2)-2, increasing, >= 0. series sum 2*B_2n z^2n/(2n)! for z<1/2 (no cancellation)
    y = np.minimum(z, .5) ** 2; ser = y * (1 / 6 + y * (-1 / 360 + y * (1 / 15120 + y * (-1 / 604800 + y * (1 / 23950080 + y * (-691 / 653837184000 + y / 37362124800))))))
    return np.where(z < .5, ser, z / np.tanh(np.maximum(z, .5) / 2) - 2)
def gr(t, b, k):                 # g(b/t)/g(b/k), increasing in t
    return np.exp(b / k - b / t) * (zq(b / t) / zq(b / k)) ** 2
def BB(t, b, k):                 # B_b(t)/g(b/k)
    return np.exp(b / k - b / t) * zq(b / t) * t / zq(b / k) ** 2

# ---------- certified periodic solutions ----------
class Grid:
    def __init__(g, N, NB=4):
        g.N, g.NB, g.NK, g.Q, g.ND, g.h = N, NB, N // NB, N // 4, N // 2, 2 * pi / N
        h, Q = g.h, g.Q
        g.q2 = h * h / 12 * (1 + h * h / 50)     # >= 1-(h/2)cot(h/2): trapezoid error weight of a cell relative to int |sin v| or int |cos v|
        g.X = np.arange(N + 1) * h
        xl = np.arange(g.NK) * NB * h; xr = xl + NB * h; day = np.arange(g.NK) < g.NK // 2
        g.Kh = np.where(day, np.maximum(np.sin(xl), np.sin(xr)), 0.); g.Kl = np.where(day, np.minimum(np.sin(xl), np.sin(xr)), 0.)
        g.Kh[(g.NK // 4) - 1:(g.NK // 4) + 1] = 1.; g.Kl = np.maximum(g.Kl, 0.)
        g.Kp = np.where(day, np.maximum(abs(np.cos(xl)), abs(np.cos(xr))), 0.)
        m = np.arange(-Q, Q + 1); w = h * np.sin(m * h); w[0] /= 2; w[-1] /= 2; g.wF = w
        # int |sin v| over the N/2 cells of the window, distributed on blocks for every observer
        c = np.abs(np.cos(np.arange(-Q, Q) * h) - np.cos(np.arange(-Q + 1, Q + 1) * h))
        W = np.zeros((N, N)); i = np.arange(N)
        for a in range(2 * Q): W[i, (i - Q + a) % N] = c[a]
        g.WE = W.reshape(N, g.NK, NB).sum(2)
        # int |cos v| over the same cells
        c = np.sin(np.arange(-Q + 1, Q + 1) * h) - np.sin(np.arange(-Q, Q) * h)
        for a in range(2 * Q): W[i, (i - Q + a) % N] = c[a]
        g.WS = W.reshape(N, g.NK, NB).sum(2)
    def win(g, I):               # sum over the window of w*I, I has N entries
        return VIEW(np.concatenate([I[-g.Q:], I, I[:g.Q]]), 2 * g.Q + 1) @ g.wF
    def wabs(g, I):
        return VIEW(np.concatenate([I[-g.Q:], I, I[:g.Q]]), 2 * g.Q + 1) @ np.abs(g.wF)
GR = {}
def grid(N):
    if N not in GR: GR[N] = Grid(N)
    return GR[N]

def solve(mu, N):
    """tau'=mu*(K-tau^4), periodic. nodal values (N+1,m) and a certified bound of the sup error"""
    mu = np.asarray(mu, float); m = mu.size; h = 2 * pi / N; ND = N // 2; X = np.arange(N + 1) * h
    t0 = np.where(mu > 1, (TAU0 ** -3 + 6 * mu) ** (-1 / 3.), TAU0)
    out = np.empty((N + 1, m)); sx = np.sin(np.arange(2 * ND + 1) * h / 2)
    for it in range(14):
        t = t0.copy(); q = np.zeros(m); out[0] = t
        for i in range(ND):
            a = mu * sx[2 * i]; b = mu * sx[2 * i + 1]; c = mu * sx[2 * i + 2]
            t2 = t * t; k1 = a - mu * t2 * t2
            u = t + h / 2 * k1; u2 = u * u; k2 = b - mu * u2 * u2
            w = t + h / 2 * k2; w2 = w * w; k3 = b - mu * w2 * w2
            v = t + h * k3; v2 = v * v; k4 = c - mu * v2 * v2
            q += t2 * t + 4 * w2 * w + v2 * v
            t = t + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); out[i + 1] = t
        end = (t ** -3 + 3 * mu * pi) ** (-1 / 3.)
        r = end - t0
        if np.max(np.abs(r)) < 2e-14: break
        t0 = np.clip(t0 + r / (1 - np.exp(-4 * mu * q * h / 6) * (end / t) ** 4), t0 / 3, 1.0)
    out[ND:] = (out[ND][None] ** -3 + 3 * mu * (X[ND:] - pi)[:, None]) ** (-1 / 3.)
    P = out[:ND + 1]; S = mu * (np.sin(X[:ND + 1])[:, None] - P ** 4)
    p0, p1, s0, s1 = P[:-1], P[1:], S[:-1], S[1:]; dl = (p1 - p0) / h
    c2 = (3 * dl - 2 * s0 - s1) / h; c3 = (s0 + s1 - 2 * dl) / h ** 2; P3 = 6 * c3; y = h / 2
    pm = p0 + y * (s0 + y * (c2 + y * c3)); pm1 = s0 + y * (2 * c2 + 3 * y * c3); pm2 = 2 * c2 + 6 * c3 * y
    R2 = P3 + mu * np.sin((X[:ND] + h / 2)[:, None]) + mu * (12 * pm ** 2 * pm1 ** 2 + 4 * pm ** 3 * pm2)
    M2 = np.maximum(np.abs(2 * c2), np.abs(2 * c2 + 6 * c3 * h)); M1 = np.maximum(np.abs(s0), np.abs(s1)) + h / 2 * M2
    M0 = np.maximum(p0, p1) + h / 2 * M1; assert (np.minimum(p0, p1) > h * M1).all()     # so P>0 on every cell, and p1-p0 is exact in floating point
    R3 = mu * (1 + 4 * M0 ** 3 * np.abs(P3) + 36 * M0 ** 2 * M1 * M2 + 24 * M0 * M1 ** 3)
    L = 1.0001 * (h ** 3 / 8 * (np.abs(R2) + h / 2 * R3)).sum(0) + np.abs(out[-1] - out[0]) + 1e-12 * (1 + mu)
    return out, L / -np.expm1(-2 * mu) + L

def thgrid(e, n, th0=.04):
    d = min(.35, .9 / sqrt(1 + e)); q = np.linspace(0, 1, n + 1)
    th = (pi / 2 - d * np.sinh(np.arcsinh((pi / 2 - .25) / d) * q))[::-1]; th[-1] = pi / 2
    return np.concatenate([th0 * (.25 / th0) ** (np.arange(9) / 9.), th])

class Node: pass
def node(e, th, N):
    """solutions at one e on all latitudes th, with block bounds in x"""
    g = grid(N); h = g.h; NB, NK = g.NB, g.NK
    n = Node(); n.e = e; n.th = th; s = np.sin(th); s[-1] = 1.; n.s = s; m = len(th)
    q = s ** .25; tau, eta = solve(s ** .75 / e, N); n.T = (tau * q).T; n.eta = eta * q
    d = np.diff(th); n.d = d; w = np.zeros(m); w[:-1] += d / 2; w[1:] += d / 2; n.ws = w * s * s
    tx = n.T.max(1); q4 = 1 - 4 * h * (tx + n.eta) ** 3 / e
    assert q4.min() > .02
    n.dd = h * h * s / e / q4 + n.eta                       # overshoot past nodal values inside a cell
    n.Tmx = tx + n.dd; n.Tmn = n.T.min(1) - n.dd
    assert n.Tmn.min() > 0
    A = n.T[:, :N].reshape(m, NK, NB); E = n.T[:, NB::NB]
    n.bh = np.maximum(A.max(2), E) + n.dd[:, None]; n.bl = np.minimum(A.min(2), E) - n.dd[:, None]
    n.bl = np.maximum(n.bl, n.Tmn[:, None])
    sn = s[:, None]
    n.T1 = np.maximum(np.abs(sn * g.Kh - n.bl ** 4), np.abs(sn * g.Kl - n.bh ** 4)) / e       # |T'|
    n.T2 = (sn * g.Kp + 4 * n.bh ** 3 * n.T1) / e                                             # |T''|
    # |T_z| at the nodes th, z=ln mu:  T_z=T-Z, Z=Zc+Y, Y in [Phi-max Phi, Phi-min Phi]
    lam = 4 * n.T ** 3 / e; tr = lambda f: .5 * h * (f[:, 1:] + f[:, :-1])
    Lm = tr(lam).sum(1); Zc = tr(lam * n.T).sum(1) / Lm; f = lam * (n.T - Zc[:, None])
    ph = np.zeros_like(f); ph[:, 1:] = np.cumsum(tr(f), 1)
    am = n.Tmx - n.Tmn
    fp = n.T1 * (12 * n.bh ** 2 * am[:, None] + 4 * n.bh ** 3) / e                             # |f'| on blocks
    lp = 12 * n.bh ** 2 * n.T1 / e
    er = (h * h / 4 * NB * fp).sum(1) + 2 * pi * n.eta * (4 / e) * (4 * n.Tmx ** 3)            # error of Phi
    Llo = Lm - (h * h / 4 * NB * lp).sum(1) - 2 * pi * n.eta * 12 / e * n.Tmx ** 2
    tot = np.abs(ph[:, -1]) + er
    slack = 2 * (er + tot) + (h * h / 8 * fp).max(1) + np.where(Llo > 0, tot / np.maximum(Llo, 1e-9), 1e9) + n.eta
    up = ph.max(1)[:, None] - ph; dn = ph - ph.min(1)[:, None]
    v = np.maximum(np.abs(n.T - Zc[:, None] + up), np.abs(n.T - Zc[:, None] - dn))
    v = np.maximum(v[:, :N].reshape(m, NK, NB).max(2), v[:, NB::NB])
    v = v + slack[:, None] + h / 2 * (n.T1 + 4 * n.bh ** 3 / e * am[:, None])                  # between nodes: T_z'=T'-lam*T_z
    n.tz = np.minimum(np.minimum(v, am[:, None]), np.maximum(n.bh - n.Tmn[:, None], n.Tmx[:, None] - n.bl))
    n.am = am
    return n

class Box:
    """e in [e1,e2]. bounds of F'_b over the box, level measure, persistence"""
    def __init__(B, e1, e2, N=720, NTH=60, NM=300, Nt=400, th0=.04):
        B.g = g = grid(N); B.N = N; B.e1, B.e2 = e1, e2; B.dz = dz = log(e2 / e1) * (1 + 1e-12) if e2 > e1 else 0.
        th = thgrid(e1, NTH, th0); B.th = th; n1 = node(e1, th, N); n2 = node(e2, th, N) if e2 > e1 else n1
        B.ns = (n1, n2) if e2 > e1 else (n1,); s = n1.s; d = n1.d
        B.cap = th[0] ** 3 / 3; B.wc = d * s[1:] ** 2
        # cell data valid for th in [th_i,th_i+1], e in [e1,e2], x in block
        am = n1.am; zz = 3 * am + 3 * am ** 2 / n1.Tmn; pad = (dz * dz / 8 * zz)[:, None]
        Th = np.minimum(np.maximum(n1.bh, n2.bh) + pad, n1.Tmx[:, None]); Tl = np.maximum(np.minimum(n1.bl, n2.bl) - pad, n1.Tmn[:, None])
        B.Th = Th[1:]; B.Tl = Tl[:-1]
        amc = am[1:, None]; B.Tzz = 3 * amc + 3 * amc ** 2 / n1.Tmn[:-1, None]; dl = np.log(s[1:] / s[:-1])[:, None]
        t = np.maximum(n1.tz, n2.tz); t = np.maximum(t[1:], t[:-1])
        B.Tz = np.minimum(np.minimum(amc, np.maximum(B.Th - n1.Tmn[:-1, None], n1.Tmx[1:, None] - B.Tl)), t + dl / 8 * amc + (.75 * dl + dz) / 2 * B.Tzz)
        B.T1 = np.maximum(np.abs(s[1:, None] * g.Kh - B.Tl ** 4), np.abs(s[:-1, None] * g.Kl - B.Th ** 4)) / e1
        B.amc = amc; B.dl = dl; B.T1cap = max(s[0], n1.Tmx[0] ** 4) / e1
        B.kt = float('%.4g' % n1.T[-1][int(N * 5 / 6)]); B.kp = float('%.4g' % n1.Tmx[-1]); B.ks = (B.kt, B.kp)
        B.lv = levels(e1, e2, N, NM, Nt); B.F = {}
    def f(B, b):
        """for each normalisation k: lower and upper bound of F'_b/g(b/k) on observer cells [x_i,x_i+1], all e in the box"""
        if b in B.F: return B.F[b]
        g, dz = B.g, B.dz; h = g.h; o = {}
        c2 = np.cos(B.th[:-1, None]) ** 2; t2 = (B.ns[0].d * 1.0)[:, None] / np.tan(B.th[:-1, None]) / 2
        assert t2.max() < 1.0
        for k in B.ks:
            rc = gr(B.Th, b, k); Zc = b / B.Tl
            E4 = dz * dz / 8 * (rc * B.Tzz + rc * c2m(Zc) / B.Tl * B.Tz ** 2)
            tc = B.ns[0].Tmx[0]
            Tc = max(tc, max(k, TAU0) * B.ns[0].s[0] ** .25); rcap = float(gr(np.array(Tc), b, k))
            Es = B.wc @ E4
            lo = []; hi = []
            for n in B.ns:
                s4 = n.s ** .25; T0 = (k * s4)[:, None]; BT = BB(n.T[:, :g.N], b, k); B0 = BB(T0, b, k)
                F = g.win(n.ws @ (BT - B0)); R = 1e-11 * g.wabs(n.ws @ (BT + B0))
                rb = gr(n.bh, b, k); rT = rb * c2m(b / n.bl) / n.bl
                Eb = []
                for c in (k, TAU0):
                    t0 = c * s4; Yn = np.maximum(np.abs(n.bh - t0[:, None]), np.abs(n.bl - t0[:, None]))
                    a = np.maximum(Yn[1:], Yn[:-1]); Y = (a + .75 * t2 * B.amc) / (1 - t2 / 4)
                    Tu = np.maximum(B.Th, t0[1:, None]); TL = np.minimum(B.Tl, t0[:-1, None]); Z = b / TL; r = gr(Tu, b, k); p1 = c2m(Z); p = 1 + p1
                    D1 = .25 * Y * r * p + .75 * r * B.Tz
                    D2 = Y * r * np.maximum(p * p, Z) / 16 + 3 / 16 * r * p * B.Tz + .75 * (r * p1 / B.Tl * (B.Th / 4 + .75 * B.Tz) * B.Tz + r * (B.Tz / 4 + .75 * B.Tzz))
                    psi = c2 * (4 * Y * r + 4 * D1 + D2) + 2 * Y * r + D1
                    x2 = g.q2 * (rT * n.T1 ** 2 + rb * n.T2 + gr(np.maximum(n.bh, t0[:, None]), b, k) * Yn)
                    Eb.append((n.d ** 3 / 12) @ psi + n.ws @ (x2 + n.eta[:, None] * rb))
                E = (np.minimum(g.WE @ Eb[0], g.WE @ Eb[1]) + g.WS @ (n.ws @ (2 * g.q2 * rb * n.T1)) + 2 * B.cap * Tc * rcap) * (1 + 1e-9) + R
                lo.append(F - E); hi.append(F + E)
            Ez = (g.WE @ Es) * (1 + 1e-9) if dz else 0.
            lo = np.min(lo, 0) - Ez; hi = np.max(hi, 0) + Ez
            I1 = B.wc @ (rc * B.T1) + B.cap * rcap * B.T1cap                     # |I'| on blocks
            i = np.arange(g.N); K = g.NK; q = lambda j: I1[(j // g.NB) % K]
            loc = q(i + g.Q) + q(i + g.N - g.Q)
            fm = np.maximum(np.abs(lo), np.abs(hi)); fm = np.maximum(fm, np.roll(fm, -1))
            pd = h * h / 8 * 1.001 * (loc + fm)
            o[k] = (np.minimum(lo, np.roll(lo, -1)) - pd, np.maximum(hi, np.roll(hi, -1)) + pd)
        B.F[b] = o; return o

def levels(e1, e2, N, NM, Nt):
    """M_A(t) enclosures for all e in [e1,e2], A in [x_i,x_i+1], t in [ts_l,ts_l+1]"""
    g = grid(N); h = g.h; dz = log(e2 / e1) * (1 + 1e-12) if e2 > e1 else 0.
    u = np.linspace(0, 1, NM + 1); th = pi / 2 - (pi / 2 - .05) * (u * (.35 + .65 * u))[::-1]; th[-1] = pi / 2
    s = np.sin(th); s[-1] = 1.; q = s ** .25; L = []
    for e in ((e1, e2) if e2 > e1 else (e1,)):
        tau, eta = solve(s ** .75 / e, N); T = (tau * q).T; et = eta * q; q4 = 1 - 4 * h * (T.max(1) + et) ** 3 / e
        assert q4.min() > .02
        dd = h * h * s / e / q4 + et; L.append((T, dd))
    T, dd = L[0]; assert (T.min(1) > dd).all(); am = T.max(1) - T.min(1) + 2 * dd; pad = (dz * dz / 8 * (3 * am + 3 * am ** 2 / (T.min(1) - dd)))[:, None]
    lo = np.min([a - b[:, None] for a, b in L], 0) - pad; hi = np.max([a + b[:, None] for a, b in L], 0) + pad
    return measure(np.minimum(lo[:, :-1], lo[:, 1:]), np.maximum(hi[:, :-1], hi[:, 1:]), th, N, Nt)

def measure(cl, ch, th, N, Nt, ts=None):
    """cl,ch: bounds of T on latitude nodes th and x cells. T increases with th"""
    g = grid(N); h = g.h; Q = g.Q
    cl = np.maximum.accumulate(cl, 0); ch = np.minimum.accumulate(ch[::-1], 0)[::-1]
    if ts is None: ts = np.linspace(cl.min(), ch.max(), Nt + 1)
    ts = np.concatenate([[0.], ts]); Nt = len(ts) - 1
    G = np.append((pi / 2 - th) / 2 + np.sin(2 * th) / 4, 0.); G[len(th) - 1] = 0.
    GU = np.concatenate([[pi / 4], G[:len(th)]])                      # upper: index of first node with ch>t, minus one
    Wl = np.empty((Nt, N)); Wh = np.empty((Nt, N))
    for j in range(N):
        Wh[:, j] = GU[np.searchsorted(ch[:, j], ts[:-1], side='right')]
        Wl[:, j] = G[np.searchsorted(cl[:, j], ts[1:], side='right')]
    return ts, *msum(Wl, Wh, N)

CONV = {}
def msum(Wl, Wh, N):
    g = grid(N); h = g.h; Q = g.Q
    w = np.cos(np.arange(Q) * h) - np.cos(np.arange(1, Q + 1) * h); top = max(1e-300, Wh.max())
    def conv(W, off, ww):                                           # sum over a<Q of ww[a]*W[:,i+off+a], direct sums (no FFT)
        key = (N, off)
        if key not in CONV:
            C = np.zeros((N, N)); i = np.arange(N)
            for a in range(Q): C[(i + off + a) % N, i] = ww[a]
            CONV[key] = C
        return W @ CONV[key]
    def zero(W, off):                                               # True when the window holds only zeros
        c = np.concatenate([np.zeros((len(W), 1), int), np.cumsum(np.concatenate([W, W, W], 1) > 0, 1)], 1); i = np.arange(N) + N + off
        return c[:, i + Q] == c[:, i]
    r = 1e-12 * top
    def side(W, off, ww, up):
        S = conv(W, off, ww); S = S + r if up else np.maximum(S - r, 0.)
        return np.where(zero(W, off), 0., S)
    Rl, Rh = side(Wl, 0, w, 0), side(Wh, 0, w, 1); Ll, Lh = side(Wl, -Q, w[::-1], 0), side(Wh, -Q, w[::-1], 1)
    nx = lambda S: np.roll(S, -1, 1); pd = h * h / 8 * 2 * top
    Mlo = np.minimum(Rl - Lh, nx(Rl - Lh)) - pd; Mhi = np.maximum(Rh - Ll, nx(Rh - Ll)) + pd
    Mlo = np.where((Lh == 0) & (nx(Lh) == 0), np.maximum(Mlo, 0.), Mlo); Mhi = np.where((Rh == 0) & (nx(Rh) == 0), np.minimum(Mhi, 0.), Mhi)
    return Mlo, Mhi

def c0(X): return np.concatenate([np.zeros((1, X.shape[1])), np.cumsum(X, 0)])
def up_loss(dt, L1, L2, p, n):
    """F at weight exp(L1), sign +. p>=M^+, n>=M^-. loss for all weights between L1 and L2 (L2=None: no upper limit)"""
    G1 = np.exp(L1)[:, None]; P = c0(G1[1:] * dt * p)
    if L2 is None:
        bad = n > 0; Nt = len(dt); top = np.where(bad.any(0), Nt - np.argmax(bad[::-1], 0), 0); return P[top, np.arange(p.shape[1])] * (1 + 1e-9)
    G2 = np.exp(L2)[:, None]; r = np.exp(L1 - L2)[:, None]; a = c0(G2[1:] * dt * n); q = c0(G1[:-1] * dt * n)
    v = P + (r * (a[-1] - a) * (1 + 1e-9) - (q[-1] - q) * (1 - 1e-9)) + 1e-12 * (r * a[-1] + q[-1]); v = np.where(np.isfinite(v), v, np.inf)
    return v[1:].min(0) * (1 + 1e-9)
def dn_loss(dt, L1, L2, p, n):
    """F at weight exp(L2). loss for all weights between L1 (smaller b) and L2"""
    G1 = np.exp(L1)[:, None]; G2 = np.exp(L2)[:, None]; P = c0((G2[1:] * dt * p)[::-1])[::-1]
    r = np.exp(L2 - L1)[:, None]; a = c0(G1[1:] * dt * n); q = c0(G2[:-1] * dt * n)
    v = P + (r * a * (1 + 1e-9) - q * (1 - 1e-9)); v = np.where(np.isfinite(v), v, np.inf)
    return v[1:].min(0) * (1 + 1e-9)
def lgk(ts, b, k):
    if b == 0: return np.zeros(len(ts))
    t = np.maximum(ts, 1e-300); z = np.minimum(b / t, 1e300)
    return np.where(ts > 0, b / k - z + 2 * np.log(zq(z) / zq(b / k)), -np.inf)

def runs(ok, start, step):
    N = len(ok); i = start; c = 0
    while ok[i % N] and c < N: i += step; c += 1
    return i
class Prover(Box):
    def allb(B, b, neg=False, cols=None):
        """cells with F'>0 for every b'>=b, cells with F'<0 for every b'>=b. only cells cols are tried"""
        if cols is None: cols = np.arange(B.N)
        ts, Ml, Mh = B.lv; dt = np.diff(ts)[:, None]; P = np.zeros(B.N, bool); M = P.copy(); p = np.maximum(Mh[:, cols], 0); n = np.maximum(-Ml[:, cols], 0)
        for k in B.ks:
            L = lgk(ts, b, k); lo, hi = B.f(b)[k]; P[cols] |= lo[cols] > up_loss(dt, L, None, p, n)
            if neg: M[cols] |= -hi[cols] > up_loss(dt, L, None, n, p)
        return P, M
    def iv(B, b1, b2, neg=False, cols=None):
        """cells with F'>0 (neg: F'<0) for every b in [b1,b2]. only cells cols are tried"""
        if cols is None: cols = np.arange(B.N)
        ts, Ml, Mh = B.lv; dt = np.diff(ts)[:, None]; P = np.zeros(B.N, bool); p = np.maximum(Mh[:, cols], 0); n = np.maximum(-Ml[:, cols], 0)
        if neg: p, n = n, p
        for k in B.ks:
            L1, L2 = lgk(ts, b1, k), lgk(ts, b2, k); q = [(-B.f(b)[k][1] if neg else B.f(b)[k][0])[cols] for b in (b1, b2)]
            P[cols] |= (q[0] > up_loss(dt, L1, L2, p, n)) | (q[1] > dn_loss(dt, L1, L2, p, n))
        return P
    def arcP(B, P):
        """P arc around phi=-25deg: from 180+D to 360+A (degrees)"""
        u = B.N // 360; return (runs(P, (335 + 90) * u - 1, -1) + 1) / u - 270, runs(P, 65 * u, 1) / u - 90
    def arcN(B, M):
        u = B.N // 360; return (runs(M, 180 * u - 1, -1) + 1) / u - 90, runs(M, 180 * u, 1) / u - 270
AM = -20.                                       # gap closed by the analytic lemma on [AM, Af]
def prove(B, Af, b0=0., nodes=None, wmin=.02, Dmax=23., verbose=0):
    """Delta<=Dmax for all e in the box, b>=b0. nodes given: check, nodes None: search"""
    e = B.e1; sc = max(e, .3); P0, N0 = B.allb(0., True); cum = P0.copy(); Ah, Bl = B.arcN(N0)
    if not (Ah - Bl <= Dmax and Ah <= 90 and Bl >= -90 and Ah >= Af): return dict(ok=False, why='N', r=(Ah, Bl), e=e)
    left = lambda: np.nonzero(~cum & ~N0)[0]                        # cells still open (N0: F'<0 for all b)
    if b0 > 0: cum |= B.allb(b0, cols=left())[0]
    def D_A(P):
        D, A = B.arcP(P); return D, (max(A, Af) if A >= AM else A)
    b = b0; out = [b0]; step = .5 * sc; worst = 0; j = 1
    while True:
        D, A = D_A(cum)
        if D - A <= Dmax and A >= Af: return dict(ok=True, e=e, e2=B.e2, b=out, worst=worst, D=D, A=A)
        if nodes is not None and j >= len(nodes): return dict(ok=False, why='end', e=e)
        while True:
            b2 = nodes[j] if nodes is not None else float('%.4g' % (b + step)); D, A = D_A(cum | B.iv(b, b2, cols=left()))
            if verbose: print(b, b2, D, A)
            if D - A <= Dmax and A >= Af: break
            step /= 2
            if nodes is not None or step < wmin * sc: return dict(ok=False, why='iv', e=e, b=b, last=(D, A), D=D - A)
        worst = max(worst, D - A); out.append(b2); b = b2; step *= 2.2; j += 1; cum |= B.allb(b, cols=left())[0]
        if len(out) > 60 or b > 400 * sc + 50: return dict(ok=False, why='long', e=e, b=b, last=(D, A))

# ---------- floor: pointwise comparison T(A+v)>=T(A-v), 0<=v<=pi/2, and the check at AM ----------
def floor_from(lo, hi, dd, N, four_hi, guess=89.):
    """lo,hi: nodal bounds (N,) of tau (or V) for all parameters of the box, dd overshoot inside cells. four_hi: cell bounds of tau^4.
    returns the largest node angle A (degrees) with the pointwise comparison, and the truth of the check at AM"""
    g = grid(N); Q = g.Q; h = g.h; u = N // 360
    cl = np.minimum(lo, np.roll(lo, -1)) - dd; ch = np.maximum(hi, np.roll(hi, -1)) + dd; m = np.arange(Q)
    best = 0.                                              # A=0 is the lemma T(v)>T(-v)
    c1 = np.cos((m + 1) * h)
    for a in range(int(guess * u), 0, -1):
        i = a + Q; cr = (i + m) % N; cL = (i - m - 1) % N
        A_ = 2 * cos(a * h) * c1 - four_hi[cr] - four_hi[cL] > 1e-9        # derivative in v positive
        B_ = cl[cr] > ch[cL] + 1e-12
        c = Q if A_.all() else int(np.argmin(A_))
        if B_[c:].all(): best = a / u; break
    i = int(AM * u) + Q; j = i - Q
    ok = bool(lo[i % N] - hi[j % N] > 2 * dd + 1e-9 and lo[i % N] - hi[0] > 2 * dd + 1e-9)   # T(AM)>T(AM-90) and T(AM)>T(-90), so AM is past the minimum
    return best, ok
def floors(mus, N):
    """for each box [mus_i,mus_i+1] (increasing): certified A"""
    h = 2 * pi / N; tau, eta = solve(mus, N); T = tau.T[:, :N]; q4 = 1 - 4 * h * mus * (T.max(1) + eta) ** 3; assert q4.min() > .02
    dd = h * h * mus / q4 + eta; am = T.max(1) - T.min(1) + 2 * dd; assert (T.min(1) > dd).all(); dz = np.diff(np.log(mus)) * (1 + 1e-12); out = []
    for i in range(len(mus) - 1):
        pad = dz[i] ** 2 / 8 * (3 * am[i + 1] + 3 * am[i + 1] ** 2 / (T[i + 1].min() - dd[i + 1])); D = max(dd[i], dd[i + 1])
        lo = np.minimum(T[i], T[i + 1]) - pad; hi = np.maximum(T[i], T[i + 1]) + pad
        out.append(floor_from(lo, hi, D, N, (np.maximum(hi, np.roll(hi, -1)) + D) ** 4, min(89., (out[-1][0] if out else 88.) + 1.)))
    return out
# ---------- large e ----------
def Vbox(mu0, N, mu1=0.):
    """bounds on x cells of V-c, tau=tau0+mu*V, for all mu in (mu1,mu0]; also sup|V| and nodal bounds"""
    g = grid(N); h = g.h; phi = np.arange(N) * h - pi / 2                # nodes, phi in [-pi/2,3pi/2)
    p = np.where(phi > pi, phi - 2 * pi, phi); a = np.abs(p); hp = pi / 2
    U = np.sign(p) * (np.sin(np.minimum(a, hp)) - a / pi)
    P = np.where(a <= hp, 1 - np.cos(a) - a * a / (2 * pi), 1 + (a - hp) - a * a / (2 * pi)); P = P - .5 * (P.max() + P.min())
    um = sqrt(1 - 1 / pi ** 2) - np.arccos(1 / pi) / pi                  # sup |U|
    # |V|<=osc V (V has a zero). a priori osc V<=(1/2)int|V'|<=pi, then osc V<=2um+osc w, osc w<=pi*4*(tau0+mu*Vm)^3*mu*Vm
    Vm = pi
    for _ in range(60): Vm = min(Vm, 2 * um + pi * 4 * (TAU0 + mu0 * Vm) ** 3 * mu0 * Vm)
    Vm *= 1 + 1e-9
    oscw = pi * 4 * (TAU0 + mu0 * Vm) ** 3 * mu0 * Vm
    q = mu0 * (6 * TAU0 ** 2 * Vm ** 2 + 4 * TAU0 * mu0 * Vm ** 3 + mu0 ** 2 * Vm ** 4)        # |tau^4-tau0^4-4tau0^3 mu V|<=mu q
    rho = oscw + q / (4 * TAU0 ** 3)                                      # sup |V-U|: mean of V-U is mean V in [-q/(4tau0^3),0]
    err = mu0 * (4 * TAU0 ** 3 * rho + q); eps = pi / 2 * err
    W = -4 * TAU0 ** 3 * P
    lo = U + np.minimum(mu1 * W, mu0 * W) - eps; hi = U + np.maximum(mu1 * W, mu0 * W) + eps
    dd = h * h / 8 * (1 + mu0 * 4 * TAU0 ** 3 * um * 2)                   # |U''|<=1, |W1''|=4tau0^3|K-1/pi|<=4tau0^3(1-1/pi)<8tau0^3 um: chord error on cells
    return lo, hi, dd, um + rho
def Jpos(ts, Ml, Mh, K, Ka, Kb):
    """level weights with log slope in [Ka,Kb] (K=Ka or K=Kb). lower bound of J_K minus loss, for the sign +.  Kb None: no upper limit.
    second value: pivot index"""
    dt = np.diff(ts)[:, None]; E = np.exp(K * ts)[:, None]; p = np.maximum(Mh, 0); n = np.maximum(-Ml, 0)
    J = (dt * (E[:-1] * np.maximum(Ml, 0) - E[1:] * n)).sum(0) - 1e-11 * (dt * E[1:] * (p + n)).sum(0)
    ls = up_loss(dt, K * ts, None if Kb is None else Kb * ts, p, n) if K == Ka else dn_loss(dt, Ka * ts, K * ts, p, n)
    return J - ls
def large(E2, kn, s1, parts, N=1440, Nt=1000, Dmax=23., verbose=0):
    """all e>=E2 and all b. kn: nodes of k=sqrt(pi) b/e, kn[0]=0. s1: split latitude for each node.
    the parameter mu of every latitude lies in (0,1/E2], cut into slices. every positivity statement is intersected over the slices"""
    g = grid(N); u = N // 360; mu0 = 1 / E2; S = []
    for r in range(parts):
        lo, hi, dd, Vs = Vbox((r + 1) / parts * mu0, N, r / parts * mu0)
        cl = np.minimum(lo, np.roll(lo, -1)) - dd; ch = np.maximum(hi, np.roll(hi, -1)) + dd
        Af, okA = floor_from(lo, hi, dd, N, np.full(N, (TAU0 + (r + 1) / parts * mu0 * Vs) ** 4)); assert okA
        ts = np.linspace(cl.min(), ch.max(), Nt + 1); S.append((ts, *msum((cl[None] > ts[1:, None]) * 1., (ch[None] > ts[:-1, None]) * 1., N), Af))
    Af = min(q[3] for q in S); V = Vs                                              # sup|V| for the largest mu
    al = lambda K, Ka, Kb, sg=1: np.min([Jpos(t, Ml, Mh, K, Ka, Kb) if sg > 0 else Jpos(t, -Mh, -Ml, K, Ka, Kb) for t, Ml, Mh, _ in S], 0)
    AP = lambda P: ((runs(P, 425 * u - 1, -1) + 1) / u - 270, runs(P, 65 * u, 1) / u - 90)
    P0 = al(0., 0., None) > 0; N0 = al(0., 0., None, -1) > 0
    Ah = (runs(N0, 180 * u - 1, -1) + 1) / u - 90; Bl = runs(N0, 180 * u, 1) / u - 270
    x = mu0 * V / TAU0; f1 = (1 + x) ** -2; f2 = (1 - x) ** -2; f0 = 2 * mu0 / (TAU0 * (1 - x)); tm = max(q[0][-1] for q in S); osc = max(q[0][-1] - q[0][0] for q in S)
    I3 = lambda c, d: (cos(d) ** 3 / 3 - cos(d)) - (cos(c) ** 3 / 3 - cos(c)); wid = []; ok = True
    if AP(P0)[1] < AM: return False, None
    for j, k in enumerate(kn):
        P = P0
        if k > 0:
            s2 = .98; Kl = max(0., f1 * sqrt(s1[j]) * k - f0); G = al(Kl, Kl, None)
            br = .25 * log(s2 / s1[j]) - log((1 + x) / (1 - x)); z2 = k / (sqrt(pi) * mu0 * (TAU0 + mu0 * V)); assert br > 0 and z2 > 2
            neg = I3(0., np.arcsin(s1[j])) * 2 * osc * exp(-(z2 - 2) * br); posi = I3(np.arcsin(s2), pi / 2) * exp(-Kl * tm)
            P = P0 | (G * posi > neg * (1 + 1e-9))
        if j + 1 < len(kn):
            Kb = f2 * kn[j + 1]; A = AP(P0 | (al(Kb, 0., Kb) > 0))[1]; A = max(A, Af) if A >= AM else A
        else: A = Af
        ok &= A >= max(Af, 0.); wid.append(AP(P)[0] - A)
    if verbose: print('E2', E2, 'Vs', V, 'Af', Af, 'N', Ah, Bl, 'widths', wid)
    return bool(ok) and max(wid) <= Dmax and Ah - Bl <= Dmax and Ah <= 90 and Bl >= -90, max(wid)
# ---------- small e ----------
def small(ea, eb, N=1440, NT=60, Nt=400, verbose=0):
    """all e in (ea,eb], ea=0 allowed. uniform sub and super solutions"""
    u = N // 360; th = np.linspace(.12, pi / 2, NT + 1); s = np.sin(th); s[-1] = 1.
    lo, hi = enclose(ea / s ** .75, eb / s ** .75, N)
    q = s ** .25; lo = (lo * q).T; hi = (np.minimum(hi, 1.) * q).T
    ts, Ml, Mh = measure(np.minimum(lo[:, :-1], lo[:, 1:]), np.maximum(hi[:, :-1], hi[:, 1:]), th, N, Nt); dt = np.diff(ts)[:, None]
    R = 1e-11 * (dt * (np.abs(Ml) + np.abs(Mh))).sum(0)
    P = (dt * Ml).sum(0) - R > up_loss(dt, 0 * ts, None, np.maximum(Mh, 0), np.maximum(-Ml, 0))
    M = -(dt * Mh).sum(0) - R > up_loss(dt, 0 * ts, None, np.maximum(-Ml, 0), np.maximum(Mh, 0))
    D, A = (runs(P, 425 * u - 1, -1) + 1) / u - 270, runs(P, 65 * u, 1) / u - 90
    Ah, Bl = (runs(M, 180 * u - 1, -1) + 1) / u - 90, runs(M, 180 * u, 1) / u - 270
    if verbose: print(ea, eb, 'D', D, 'A', A, 'N', Ah, Bl)
    return D <= 23 and A >= AM and Ah - Bl <= 23 and Ah <= 90 and Bl >= -90
def enclose(eA, eB, N):
    """nodal bounds of tau for all eps in [eA,eB] (eA=0 allowed), columns"""
    g = grid(N); h = g.h; ND = N // 2; m = len(eB); sx = np.maximum(np.sin(np.arange(ND + 1) * h), 0.); sx[ND] = 0.
    def imp(z, k):                                   # w+a*w^4=z+a*k (backward Euler for eB v'=k-v^4)
        a = h / eB; w = np.maximum(z, k ** .25)
        for _ in range(12): w = w - (w + a * w ** 4 - z - a * k) / (1 + 4 * a * w ** 3)      # convex, Newton from above
        assert np.abs(w + a * w ** 4 - z - a * k).max() < 1e-13 * (1 + a.max())
        return w
    qa = h / np.maximum(eA, 1e-300)
    def low(z, k):                                   # K>=k on the cell
        return np.where(z ** 4 <= k, np.minimum(imp(np.minimum(z, k ** .25), k), k ** .25), np.maximum(k ** .25, z + qa * (k - z ** 4))) - 1e-11
    def upp(y, k):                                   # K<=k on the cell
        return np.where(y ** 4 >= k, imp(np.maximum(y, k ** .25), k), np.minimum(k ** .25, y + qa * (k - y ** 4))) + 1e-11
    lo = np.zeros((N + 1, m)); hi = np.ones((N + 1, m)); xn = np.arange(0, N - ND + 1) * h
    z = np.zeros(m); y = np.ones(m)
    for rep in range(2):
        lo[0] = z; hi[0] = y
        for i in range(ND):
            z = np.maximum(low(z, min(sx[i], sx[i + 1])), 0.); y = upp(y, 1. if i in (ND // 2 - 1, ND // 2) else max(sx[i], sx[i + 1]))
            lo[i + 1] = z; hi[i + 1] = y
        lo[ND:] = (np.maximum(z, 1e-99)[None] ** -3 + 3 * xn[:, None] / np.maximum(eA, 1e-300)) ** (-1 / 3.) * (1 - 1e-12)
        lo[ND + 1:] *= eA > 0                                    # eA=0: only tau>=0 is known at night
        hi[ND:] = (y[None] ** -3 + 3 * xn[:, None] / eB) ** (-1 / 3.) * (1 + 1e-12)
        z, y = lo[N], hi[N]
    lo[0] = z; hi[0] = np.maximum(hi[0], y)
    return lo, hi
def am_small(N=1440):
    """check at AM for every latitude with eps=1/mu<=1/39"""
    lo, hi = enclose(np.zeros(1), np.full(1, 1 / 39.), N); j = int((AM + 90) * (N // 360)); return bool(lo[j, 0] > hi[j + 3 * N // 4, 0] and lo[j, 0] > hi[N, 0])

def qhat(T, b):
    """-d/dw B_b(T) (w=b^2) up to a constant. derivative in T is h(b/T)/T^2, h=-G'"""
    if b == 0: return -1 / (12 * T)
    z = b / T; n = 1 / np.expm1(np.maximum(z, .5)); big = -(n - z * n * (1 + n) + .5) / (2 * b); y = z * z
    c = [1 / 12, -1 / 720, 1 / 30240, -1 / 1209600, 1 / 47900160, -691 / 1307674368000, 1 / 74724249600, -3617 / 10670622842880000, 43867 / 5109094217170944000]
    ser = 0.
    for i in range(len(c) - 1, -1, -1): ser = ser * y + (i + 1) * c[i]
    return np.where(z > 1., big, -ser / T)
def hh(z):                     # h(z)=-G'(z^2)=g(z)*(z coth(z/2)-2)/(2 z^2), decreasing, <=1/12
    zz = np.maximum(z, .3); a = np.exp(-zz) * zq(zz) ** 2 * c2m(zz) / (2 * zz * zz)
    return np.where(z > .3, np.minimum(a, 1 / 12.), 1 / 12.)
def ggp(z): return np.exp(-z) * zq(z) ** 2
class Strip(Prover):
    def gen(B, b, kind):
        """nodal values and errors of G1(A)=int s^2 int sin v C(T), and (kind B) of its A-derivative, C=B_b or qhat_b, raw normalisation"""
        g, dz = B.g, B.dz; h = g.h; th = B.th; ct = 1 / np.tan(th[:-1, None]); c2 = np.cos(th[:-1, None]) ** 2; t2 = B.ns[0].d[:, None] * ct / 2
        out = []
        def c12(Tl, Th):            # bounds of C' and |C''| on [Tl,Th]
            if kind == 'B':
                r = ggp(b / Th); return r, r * c2m(b / Tl) / Tl
            return hh(b / Th) / Tl ** 2, 1 / (6 * Tl ** 3)          # max(z|h'|,2h)<=1/6
        C1, C2 = c12(B.Tl, B.Th); Ec = dz * dz / 8 * (C1 * B.Tzz + C2 * B.Tz ** 2); Ez = B.wc @ Ec
        for n in B.ns:
            s4 = n.s ** .25; c = TAU0; T0 = (c * s4)[:, None]; f = (lambda T: BB(T, b, 1.) * float(ggp(np.array(b / 1.)))) if kind == 'B' else (lambda T: qhat(T, b))
            D = f(n.T[:, :g.N]) - f(T0); I = n.ws @ D; R = 1e-11 * (n.ws @ (np.abs(f(n.T[:, :g.N])) + np.abs(f(T0))))
            Yn = np.maximum(np.abs(n.bh - T0), np.abs(n.bl - T0)); a = np.maximum(Yn[1:], Yn[:-1]); Y = (a + .75 * t2 * B.amc) / (1 - t2 / 4)
            Tu = np.maximum(B.Th, T0[1:]); TL = np.minimum(B.Tl, T0[:-1]); u1, u2 = c12(TL, Tu); e1 = u1 + Tu * u2                 # (tC')' bound
            D1 = .25 * Y * e1 + .75 * u1 * B.Tz
            D2 = e1 * Tu / 8 + 3 / 16 * e1 * B.Tz + .75 * (u2 * (B.Th / 4 + .75 * B.Tz) * B.Tz + u1 * (B.Tz / 4 + .75 * B.Tzz))
            psi = c2 * (4 * Y * u1 + 4 * D1 + D2) + 2 * Y * u1 + D1
            v1, v2 = c12(n.bl, n.bh); x2 = g.q2 * (v2 * n.T1 ** 2 + v1 * n.T2 + c12(np.minimum(n.bl, T0), np.maximum(n.bh, T0))[0] * Yn); xc = n.ws @ (2 * g.q2 * v1 * n.T1)     # xc: the term with cos v
            pt = (n.d ** 3 / 12) @ psi + n.ws @ (n.eta[:, None] * v1)                  # error of I(x) at a point, without the cap
            out.append((I, pt + n.ws @ x2, pt, R, xc))
        # polar cap: |C(T)-C(T0)| for th<th0
        s0 = B.ns[0].s[0]; Tc = max(B.ns[0].Tmx[0], TAU0 * s0 ** .25)
        cb = Tc if kind == 'B' else None
        return out, Ez, cb, C1
    def capq(B):                    # |qhat(T)-qhat(T0)|<=(1/12)|1/T-1/T0| <= 1/(12 Tmin(s)), Tmin(s)>=s^(1/4)(pi^(3/4)+6 pi mu)^(-1/3), mu<=mu(th0)
        mu = B.ns[0].s[0] ** .75 / B.e1; c = (pi ** .75 + 6 * pi * mu) ** (1 / 3.); th0 = B.th[0]
        return c / 12 * th0 ** 2.75 / 2.75                                          # int th^2 th^(-1/4), s>=th*(1-th0^2/6)
    def nodal(B, b):
        """at one b: lower/upper nodal bounds (all e in the box) of Q(A), F''(A), and of |F'''|, |Q''| on cells"""
        g = B.g; h = g.h; N = g.N; Q = g.Q; o = {}
        co = np.abs(g.wF * 0 + h * np.cos(np.arange(-Q, Q + 1) * h)); co[0] /= 2; co[-1] /= 2
        WC = lambda I: VIEW(np.concatenate([I[-Q:], I, I[:Q]]), 2 * Q + 1) @ co
        ex = lambda E: np.maximum(np.repeat(E, g.NB), np.roll(np.repeat(E, g.NB), 1))      # block bound at nodes
        for kind in 'BQ':
            out, Ez, cb, C1 = B.gen(b, kind); cap = B.cap * cb if kind == 'B' else B.capq() * 1.01
            I1 = B.wc @ (C1 * B.T1) + (B.cap * B.T1cap if kind == 'B' else B.th[0] ** 1.5 / 1.5 / 12 * (pi ** .75 + 6 * pi * B.ns[0].s[0] ** .75 / B.e1) ** (2 / 3.) * B.T1cap * 1.02)
            i = np.arange(N); q = lambda j: I1[(j // g.NB) % g.NK]; loc = q(i + Q) + q(i + N - Q)
            L = []; H = []; L2 = []; H2 = []; mids = []
            for I, E, pt, R, xc in out:
                F = g.win(I); e = (g.WE @ E + g.WS @ xc) * (1 + 1e-9) + 2 * cap + g.wabs(R) + g.WE @ Ez * (1 + 1e-9); L.append(F - e); H.append(F + e); mids.append((F, e))
                if kind == 'B':
                    V = np.roll(I, -Q) + np.roll(I, Q) - WC(I); p = ex(pt + Ez) + R
                    e = (np.roll(p, -Q) + np.roll(p, Q)) * (1 + 1e-9) + 4 * cap + 1.01 * (g.h * g.NB) * VIEW(np.concatenate([E + xc + Ez] * 3), g.NK // 2 + 2)[g.NK - g.NK // 4 - 1 + i // g.NB].sum(1) + WC(R)
                    L2.append(V - e); H2.append(V + e)
            o[kind] = (np.min(L, 0), np.max(H, 0), loc, mids)
            if kind == 'B': o['2'] = (np.min(L2, 0), np.max(H2, 0))
        return o
def strip(B, bs, nw, verbose=0):
    """d(beta-alpha)/dw<0 for 0<=w<=bs^2 on the whole e box"""
    g = B.g; h = g.h; N = g.N; u = N // 360; bn = [sqrt(bs * bs * i / nw) for i in range(nw + 1)]; P0, N0 = B.allb(0., True)
    B.width0 = None; Tm = B.Tl; s = B.ns[0].s; dw = bs * bs / nw * (1 + 1e-12); V = [B.nodal(b) for b in bn]; worst = 0
    # w interpolation: |C_w| differences: int_{T0}^{T} |d_w^2 g|dt <= Y/(120 t^4), for qhat Y/(1008 t^6)
    n = B.ns[0]; T0 = TAU0 * s ** .25; TL = np.minimum(Tm, T0[:-1, None]); Y = np.maximum(np.abs(B.Th - T0[:-1, None]), np.abs(B.Tl - T0[1:, None]))
    wB = B.wc @ (Y / (120 * TL ** 4)) * dw ** 2 / 8; wQ = B.wc @ (Y / (1008 * TL ** 6)) * dw ** 2 / 8
    m0 = s[0] ** .75 / B.e1; cT = (pi ** .75 + 6 * pi * m0) ** (1 / 3.)                     # 1/T<=cT*s^(-1/4) below th0
    th0 = B.th[0]; cB = dw ** 2 / 8 / 120 * cT ** 4 * 1.02 * th0 ** 2.25 / 2.25; cQ = dw ** 2 / 8 / 1008 * cT ** 6 * 1.02 * th0 ** 1.75 / 1.75
    WB = g.WE @ wB + 2 * cB; WQ = g.WE @ wQ + 2 * cQ; r = np.repeat(wB, g.NB); r = np.maximum(r, np.roll(r, 1)); i = np.arange(N)
    WB2 = np.roll(r, -g.Q) + np.roll(r, g.Q) + 4 * cB + 1.01 * (h * g.NB) * VIEW(np.concatenate([wB] * 3), g.NK // 2 + 2)[g.NK - g.NK // 4 - 1 + i // g.NB].sum(1)
    for j in range(nw):
        b1, b2 = bn[j], bn[j + 1]; op = np.nonzero(~P0 & ~N0)[0]; P = P0 | B.iv(b1, b2, cols=op); M = N0 | B.iv(b1, b2, True, cols=op); D, A = B.arcP(P); Ah, Bl = B.arcN(M)
        ia = np.arange(int(round((A + 90) * u)), int(round((Ah + 90) * u))) % N; ib = np.arange(int(round((Bl + 270) * u)), int(round((D + 270) * u))) % N
        if j == 0: B.width0 = D - A                              # bound of Delta(e,0) for the box
        if not (0 <= A and Ah < Bl and D <= 90 and WB.max() < .04): return False, 'order', (A, Ah, Bl, D)
        if len(ia) == 0 or len(ib) == 0: return False, 'empty', (A, Ah, Bl, D)
        a, c = V[j], V[j + 1]
        cell = lambda x, up: np.maximum(x, np.roll(x, -1)) if up else np.minimum(x, np.roll(x, -1))
        def pd(K, W):                                        # observer cell (second derivative <= loc+|value|) and w interpolation
            v = np.maximum(np.maximum(np.abs(a[K][0]), np.abs(a[K][1])), np.maximum(np.abs(c[K][0]), np.abs(c[K][1]))); v = np.maximum(v, np.roll(v, -1)) + np.maximum(W, np.roll(W, -1))
            return h * h / 8 * 1.01 * (np.maximum(a[K][2], c[K][2]) + v) + np.maximum(W, np.roll(W, -1))
        pQ, pF = pd('Q', WQ), pd('B', WB)
        def comb(ix):                                        # sup over cells ix of Q-l*F', any l is allowed since F'=0 at the critical point
            best = None
            for l in np.linspace(-.6, .9, 31):
                H = max((cell(q_[0] - l * f_[0] + q_[1] + abs(l) * f_[1], 1) + pQ + abs(l) * pF)[ix].max() for z_ in (a, c) for q_, f_ in zip(z_['Q'][3], z_['B'][3]))
                best = H if best is None else min(best, H)
            return best
        fs = np.maximum(np.maximum(np.abs(a['B'][0]), np.abs(a['B'][1])), np.maximum(np.abs(c['B'][0]), np.abs(c['B'][1]))); p2 = h / 2 * (np.maximum(a['B'][2], c['B'][2]) + np.maximum(fs, np.roll(fs, -1)) + .05) + np.maximum(WB2, np.roll(WB2, -1))
        f2h = cell(np.maximum(a['2'][1], c['2'][1]), 1) + p2; f2l = cell(np.minimum(a['2'][0], c['2'][0]), 0) - p2
        qa = comb(ia); fa = -f2h[ia].max(); qb = -comb(ib); fb = f2h[ib].max(); fbl = f2l[ib].min()
        ok = fa > 0 and fbl > 0 and qb > 0 and (qb * fa > qa * fb * (1 + 1e-9) if not getattr(B, "flip", False) else qa * fb > qb * fa); worst = max(worst, qa * fb / (qb * fa) if ok else 9)
        if verbose: print('WQ %.1e pQa %.1e pQb %.1e WB2 %.1e'%(WQ[ib].max(),pQ[ia].max(),pQ[ib].max(),WB2[ib].max()),'Qerr %.1e Ferr %.1e'%(a['Q'][3][0][1][ib].max(),a['B'][3][0][1][ib].max()),end=' ')
        if verbose: print('b %.2f-%.2f a[%.2f,%.2f] b[%.2f,%.2f] Qa<%.5f |Fa|>%.4f |Qb|>%.5f Fb in[%.4f,%.4f] ratio %.2f' % (b1, b2, A, Ah, Bl, D, qa, fa, qb, fbl, fb, qa * fb / (qb * fa)), ok)
        if not ok: return False, 'ratio', (b1, b2)
    return True, worst, None

# ---------- driver ----------
def mugrid():
    return np.concatenate([np.exp(np.linspace(log(.01), log(1.5), 260))[:-1], np.exp(np.linspace(log(1.5), log(11), 400))[:-1], np.exp(np.linspace(log(11), log(40), 70))])
def floor_table(parts=4):
    """certified comparison angles A for all mu in (0,40], and the check at AM"""
    A0 = 90.; good = True
    for r in range(parts):
        m0 = (r + 1) / parts * .0101; lo, hi, dd, V = Vbox(m0, 1440, r / parts * .0101)     # overlaps the table, which starts at .01
        a, ok = floor_from(lo, hi, dd, 1440, np.full(1440, (TAU0 + m0 * V) ** 4)); good &= ok; A0 = min(A0, a)
    m = mugrid(); f = floors(m, 1440); good &= all(x[1] for x in f)
    return good, m, A0, [x[0] for x in f]
def floor(ft, e):
    _, m, A0, f = ft; return min([A0] + [f[i] for i in range(len(f)) if m[i] < 1 / e])
def lower_bar():
    """alpha(3/4,0)<A1 and beta(3/4,0)>B1 with B1-A1>=23.0. returns (A_lo,A_hi,B_lo,B_hi)"""
    B = Prover(.75, .75, N=3600, NTH=400, NM=60, Nt=60); lo, hi = B.f(0.)[B.kp]; D, A = B.arcP(lo > 0); Ah, Bl = B.arcN(hi < 0); return A, Ah, Bl, D
def run_box(q, ft):
    """one certificate box. outside the strip: Delta<=23 for all b. strip boxes: Delta<=23 for b>=bs and d Delta/d(b^2)<0 for b<=bs"""
    c = dict(q['cfg']); r = prove(Prover(q['e1'], q['e2'], **c), floor(ft, q['e1']), q['b'][0], q['b'])
    if not r['ok']: return False, False, 9.
    if q['b'][0] == 0: return True, None, r['worst']
    c = dict(q['strip']); nw = c.pop('nw'); X = Strip(q['e1'], q['e2'], NM=250, Nt=300, **c); s = strip(X, q['b'][0], nw); run_box.top = max(run_box.top, X.width0); return True, bool(s[0]), r['worst']
run_box.top = 0.                                # upper bound of Delta(e,0) over the strip boxes

def main():
    t0 = time.time(); C = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'certificate.json')); res = {}; el = lambda: '%.0f s' % (time.time() - t0)
    def say(n, ok, text): res[n] = bool(ok); print('CLAIM %d: %s  %s  [%s]' % (n, 'PASS' if ok else 'FAIL', text, el()), flush=True)
    # 1. the bar
    A, Ah, Bl, D = lower_bar()
    say(1, 0 <= A and D <= 90 and Ah < 90 and Bl - Ah >= 23.0 - 1e-9 and A < Ah and D > Bl, 'e=3/4, b=0: peak in (%.1f,%.1f) deg, trough in 180+(%.1f,%.1f) deg, so Delta(3/4,0)>23.0 deg' % (A, Ah, Bl, D))
    # 2. small e
    sm = C['small']; ok = sm[0] == 0 and all(x < y for x, y in zip(sm, sm[1:])); am = am_small()
    for x, y in zip(sm, sm[1:]): ok &= bool(small(x, y))
    ft = floor_table(); print('comparison table for the latitudes: %s, check at -20 deg: %s [%s]' % ('ok' if ft[0] else 'BAD', am, el()), flush=True)
    say(2, ok and am and ft[0], 'Delta(e,b)<=23.0 deg for 0<e<=%g and every b>=0 (%d boxes)' % (sm[-1], len(sm) - 1))
    # 3 and 4. boxes
    Bx = C['boxes']; cover = Bx[0]['e1'] <= sm[-1] and all(p['e2'] == q['e1'] for p, q in zip(Bx, Bx[1:])) and Bx[-1]['e2'] >= C['large']['E2']
    ok3 = cover and ft[0]; ok4 = True; ns = 0; wm = 0.; S = []; bad = []
    for j, q in enumerate(Bx):
        assert q['e2'] > q['e1'] and 1 / q['e1'] < 40
        a, b, w = run_box(q, ft); ok3 &= a; wm = max(wm, w)
        if b is None:
            if q['b'][0] != 0: ok3 = False
        else: ok4 &= b; ns += 1; S.append((q['e1'], q['e2'], q['b'][0]))
        if not a or b is False: bad.append(q['e1'])
        if j % 60 == 59: print('  %d of %d boxes [%s]' % (j + 1, len(Bx), el()), flush=True)
    ok4 &= all(p[1] == q[0] for p, q in zip(S, S[1:])) and len({x[2] for x in S}) == 1
    ea, eb, bs = S[0][0], S[-1][1], S[0][2]
    if bad: print('failed boxes', bad[:10])
    say(3, ok3, 'Delta(e,b)<=23.0 deg for %g<=e<=%g, b>=0, except on e in (%g,%g), 0<=b<%g (%d boxes)' % (Bx[0]['e1'], Bx[-1]['e2'], ea, eb, bs, len(Bx)))
    say(4, ok4, 'for e in [%g,%g] peak and trough are unique for 0<=b<=%g and Delta(e,b) decreases strictly in b there (%d boxes). Delta(e,0)<=%.2f deg there' % (ea, eb, bs, ns, run_box.top + .005))
    # 5. large e
    L = C['large']; ok5, w = large(L['E2'], L['k'], L['s1'], L['parts'])
    say(5, ok5 and Bx[-1]['e2'] >= L['E2'], 'Delta(e,b)<=23.0 deg for e>=%g and every b>=0 (largest width %.2f deg)' % (L['E2'], w))
    # negative controls
    q = min(Bx, key=lambda q: abs(log(q['e1'] * q['e2'] / .5625))); c = dict(q['cfg'])
    n1 = not prove(Prover(q['e1'], q['e2'], **c), floor(ft, q['e1']), 0.)['ok']                       # the bar 23.0 is false at e=3/4, b=0
    n2 = not small(.03, .5)                                                                          # box far too wide
    st = dict(q['strip']); nw = st.pop('nw'); X = Strip(q['e1'], q['e2'], NM=250, Nt=300, **st); X.flip = True; n3 = not strip(X, q['b'][0], nw)[0]      # reversed comparison
    nc = n1 and n2 and n3; print('negative controls rejected: Delta<=23.0 near e=3/4, b=0: %s, a too wide small-e box: %s, reversed strip comparison: %s' % (n1, n2, n3))
    say(6, nc and all(res[i] for i in range(1, 6)), 'the hypotheses 1 to 5 of the theorem in proof.md hold and the controls fail, so sup over (e,b) equals sup over (e,0)')
    return 0 if all(res.values()) else 1
if __name__ == "__main__": sys.exit(main())
