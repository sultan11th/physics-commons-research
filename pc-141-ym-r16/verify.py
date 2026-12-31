#!/usr/bin/env python3
"""Finite tests for proof.md (boundary independence of the continuum limit of the 2D O(3) lattice model, mixing, zero-free regions and analyticity).

The theorems are proved in proof.md. No program can test them for all sizes. This program tests, on finite systems,
the inequalities and identities on which the written proof rests, and its integer geometry and bookkeeping.
Run: python3 -I verify.py      Needs numpy.      Exit code 0 only if all claims pass.
"""
import itertools, math, sys, time
from fractions import Fraction as F
import numpy as np

T0 = time.time()
RESULT = {}
MARG = {}        # margins of Lemma 4(a) measured in the first two groups, reused in the group on Lemmas 1 to 4
def report(k, ok, text):
    RESULT[k] = bool(ok)
    print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {text}  [{time.time()-T0:.0f}s]", flush=True)
def note(s): print("   " + s, flush=True)

# ----------------------------------------------------------------------------------------------------------------
# XY model on a 4-cycle (the box of 2 x 2 sites), trapezoid rule in the angles, batches of environments
# ----------------------------------------------------------------------------------------------------------------
NT = 24
TH = 2 * np.pi * np.arange(NT) / NT
COSD = np.cos(TH[:, None] - TH[None, :])

def xy_cycle(Jr, site):
    """Jr: (B,4) couplings of edges 01,12,23,30. site: (B,4,NT) site weights. Returns Z (B,), marginals (B,4,NT),
    and pair law of sites 0,1 (B,NT,NT)."""
    K = np.exp(Jr[:, :, None, None] * COSD) / NT
    A = [K[:, e] * site[:, (e + 1) % 4][:, None, :] for e in range(4)]      # step from site e to e+1, weight of e+1
    marg = []
    for x in range(4):
        P = A[x] @ A[(x + 1) % 4] @ A[(x + 2) % 4] @ A[(x + 3) % 4]
        marg.append(np.einsum('bii->bi', P))
    Z = marg[0].sum(1)
    Q = (A[1] @ A[2] @ A[3]).transpose(0, 2, 1)                             # Q[0-state, 1-state]
    pair = A[0] * Q
    return Z, np.stack(marg, 1) / Z[:, None, None], pair / Z[:, None, None]

def sign_mean(m):
    """mean of sign(cos theta) for a smooth density given on the grid (Fourier, exact for band-limited densities)"""
    c = np.fft.rfft(m, axis=-1).real
    tot = 0
    for k in range(1, NT // 2, 2):
        tot = tot + 2 * c[..., k] * (2 / (np.pi * k)) * math.sin(k * math.pi / 2)
    return tot / c[..., 0]

# ----------------------------------------------------------------------------------------------------------------
# Lemmas 1 to 4: comparison and gap bounds
# ----------------------------------------------------------------------------------------------------------------
def ratio_3b(rng):
    """Lemma 3(b): two inside sites x-y, outside sites 0,1 next to x and 2,3 next to y, outside couplings 0-2 and 1-3 that differ from copy to copy, outside signs summed.
    log of (conditional density of (|s^3_x|,|s^3_y|)) / (density for boundary e_1) must increase in both variables. Returns the smallest step."""
    g = np.linspace(0, 1, 6); low = 9.; C, S = np.cos(TH), np.sin(TH)
    sg = np.array(list(itertools.product([1., -1.], repeat=4)))
    for t in range(16):
        be = [.5, 1., 2., 3.][t % 4]; J = be * rng.random(3); Jo = be * rng.random(4); Jc = be * rng.random((3, 2))
        mo = np.abs(rng.normal(size=(4, 3))) * rng.choice([0., 1.], size=(4, 3), p=[.4, .6]) + 1e-9; mo /= np.linalg.norm(mo, axis=1)[:, None]
        wo = [np.exp(Jc[i, 0] * sg[:, 0] * sg[:, 2] + Jc[i, 1] * sg[:, 1] * sg[:, 3]) for i in range(3)]
        hx = [sg[:, 0] * Jo[0] * mo[0, i] + sg[:, 1] * Jo[1] * mo[1, i] for i in range(3)]; hy = [sg[:, 2] * Jo[2] * mo[2, i] + sg[:, 3] * Jo[3] * mo[3, i] for i in range(3)]
        L = np.zeros((6, 6))
        for p, a in enumerate(g):
            for q, b in enumerate(g):
                ra, rb = math.sqrt(1 - a * a), math.sqrt(1 - b * b); k = J[0] * a * b
                zo = (wo[2] * 2 * (np.exp(k) * np.cosh(a * hx[2] + b * hy[2]) + np.exp(-k) * np.cosh(a * hx[2] - b * hy[2]))).sum()
                # XY part factors over cos and sin signs of the outside sites
                F = [np.einsum('k,kx,ky->xy', wo[i], np.exp(ra * np.outer(hx[i], c)), np.exp(rb * np.outer(hy[i], c))) for i, c in ((0, C), (1, S))]
                e = np.exp(J[0] * ra * rb * COSD)
                al = np.exp(ra * (Jo[0] + Jo[1]) * C)[:, None] * np.exp(rb * (Jo[2] + Jo[3]) * C)[None]
                L[p, q] = math.log(zo * (e * F[0] * F[1]).sum()) - math.log(4 * math.cosh(k) * (e * al).sum())
        low = min(low, np.diff(L, axis=0).min(), np.diff(L, axis=1).min())
    return low

def t_order(rng):
    worst = dict(phase=9., phase0=9., gap=9., b2=9., mono=9., ising=9.); neg = 0
    for t in range(150):
        be = rng.choice([.3, 1., 2., 3.]); J = be * rng.random((1, 4)); h = 2 * be * rng.random(4); ph = 2 * np.pi * rng.random(4)
        arb = np.exp(h[:, None] * np.cos(TH[None] - ph[:, None]))[None]
        al = np.exp(h[:, None] * np.cos(TH[None]))[None]
        fr = np.ones((1, 4, NT))
        _, ma, pa = xy_cycle(J, arb); _, m0, p0 = xy_cycle(J, al); _, mf, pf = xy_cycle(J, fr)
        worst['phase'] = min(worst['phase'], (p0 * COSD).sum() - (pa * COSD).sum(), ((m0 - ma) @ np.cos(TH)).min())
        # Lemma 1(a) with a phase in the observable: sup over phi0 of <cos(theta_x - phi0)> is the modulus of <exp(i theta_x)>
        worst['phase0'] = min(worst['phase0'], (m0 @ np.cos(TH) - np.abs(ma @ np.exp(1j * TH))).min())
        # even boundary: outside spin with fixed |cos|, |sin| and summed signs, independent for each site
        c, s = np.abs(np.cos(ph)), np.abs(np.sin(ph))
        un = (np.cosh(h[:, None] * c[:, None] * np.cos(TH)[None]) * np.cosh(h[:, None] * s[:, None] * np.sin(TH)[None]))[None]
        _, mu, pu = xy_cycle(J, un)
        csum = np.cos(TH[:, None] + TH[None])
        worst['gap'] = min(worst['gap'], (p0 * csum).sum() - abs((pu * COSD).sum() - (pf * COSD).sum()))
        worst['b2'] = min(worst['b2'], ((m0 @ np.cos(2 * TH)) - np.abs(mu @ np.cos(2 * TH))).min())
        _, m2, p2 = xy_cycle(1.1 * J, al)
        worst['mono'] = min(worst['mono'], ((m2 - m0) @ np.cos(2 * TH)).min(), (p2 * COSD).sum() - (p0 * COSD).sum())
        # Ising: |<s_A>_h| <= <s_A>_|h| on 5 sites, exact enumeration
        S = np.array(list(itertools.product([1, -1], repeat=5))); Jm = np.triu(be * rng.random((5, 5)), 1); hh = be * rng.normal(size=5)
        E = np.einsum('ki,ij,kj->k', S, Jm, S)
        w1, w2 = np.exp(E + S @ hh), np.exp(E + S @ np.abs(hh))
        for A in ((0,), (0, 1), (1, 2, 3), (0, 1, 2, 4)):
            pr = S[:, A].prod(1); worst['ising'] = min(worst['ising'], (pr @ w2) / w2.sum() - abs(pr @ w1) / w1.sum())
        # Lemma 4(b): <cos(x+y)> and <cos 2x> against connection probabilities of the aligned model
        px = sign_mean(m0)[0]; worst['conn_b'] = min(worst.get('conn_b', 9.), px[0] + px[1] - (p0 * csum).sum(), (px - m0[0] @ np.cos(2 * TH)).min())
        # negative control: with couplings of both signs the first inequality must fail for some instances
        Js = J * np.array([[1, -1, 1, 1]])
        _, _, q0 = xy_cycle(Js, al); _, _, qa = xy_cycle(Js, arb)
        neg += (q0 * COSD).sum() - (qa * COSD).sum() < -1e-6
    worst['ratio_3b'] = ratio_3b(np.random.default_rng(7)); worst.update({k: MARG[k] for k in ('aligned_gap', 'low', 'gap4')})     # Lemma 4(a), from the first two groups
    note("smallest margins: " + ", ".join(f"{k} {v:.2e}" for k, v in worst.items()) + f". Control with a negative coupling fails in {neg} of 150 cases")
    return min(worst.values()) > -1e-10 and neg > 0

# ----------------------------------------------------------------------------------------------------------------
# O(3) on the 2 x 2 box, all states (a, sign, theta) of a site, product quadrature
# ----------------------------------------------------------------------------------------------------------------
def o3_states(na=10):
    x, w = np.polynomial.legendre.leggauss(na); a = (x + 1) / 2; w = w / 2
    A, S, T = np.meshgrid(np.arange(na), [1, -1], TH, indexing='ij'); A = A.ravel()
    r = np.sqrt(1 - a[A] ** 2)
    v = np.stack([r * np.cos(T.ravel()), r * np.sin(T.ravel()), S.ravel() * a[A]], 1)
    return v, w[A] / (2 * NT)

def cyc_marg(Ks, Ds):
    """marginals of the four sites for edge matrices Ks[e] (site e to e+1) and site weights Ds[x]"""
    A = [Ks[e] * Ds[(e + 1) % 4][None, :] for e in range(4)]
    L, R = A[0] @ A[1], A[2] @ A[3]
    m0 = np.einsum('ij,ji->i', L, R); m2 = np.einsum('ij,ji->i', R, L)
    L, R = A[1] @ A[2], A[3] @ A[0]
    m1 = np.einsum('ij,ji->i', L, R); m3 = np.einsum('ij,ji->i', R, L)
    return [m / m.sum() for m in (m0, m1, m2, m3)]

def t_o3(rng):
    v, w = o3_states(); a2 = v ** 2; dot = v @ v.T
    worst = dict(aligned_gap=9., low=9., three_copy_up=9., three_copy_low=9., conn=9.); ctrl = 0; quad = 0.; n = 0
    for be in (.3, 1., 2., 3.):
        K = [np.exp(be * dot)] * 4
        mf = cyc_marg(K, [w] * 4); quad = max(quad, max(abs(m @ a2 - 1 / 3).max() for m in mf))
        # aligned boundary e_3: every site of the 2x2 box has two outside neighbours
        al = [w * np.exp(2 * be * v[:, 2])] * 4
        m = cyc_marg(K, al); p = [mm @ np.sign(v[:, 2]) for mm in m]; e = [mm @ a2 for mm in m]
        for x in range(4):
            worst['aligned_gap'] = min(worst['aligned_gap'], 1 / 3 + 2 / 3 * p[x] - e[x][2])
            worst['low'] = min(worst['low'], e[x][0] - (1 / 3 - p[x] / 3))
        lowv = e[0][0]                                                      # E (s^1)^2 under boundary e_3 = low value
        ctrl += e[0][2] > 1 / 3 + 1e-3 and e[0][2] - 1 / 3 > p[0] / 3          # the constant 2/3 cannot be replaced by 1/3
        for t in range(6):
            # outside: random moduli, signs summed. Outside pairs next to edges 01 and 23 have locked signs (strong coupling)
            mo = np.abs(rng.normal(size=(8, 3)) * rng.choice([.05, 1., 1.], size=(8, 3))); mo /= np.linalg.norm(mo, axis=1)[:, None]
            single = [w * np.prod(np.cosh(be * v * mo[x]), 1) for x in range(4)]
            KK = list(K)
            for e_, (x, y) in ((0, (0, 1)), (2, (2, 3))):
                f = 1.
                for i in range(3): f = f * np.cosh(be * (v[:, i][:, None] * mo[4 + x][i] + v[:, i][None, :] * mo[4 + y][i]))
                KK[e_] = K[e_] * f
            mm = cyc_marg(KK, single)
            for x in range(4):
                q = mm[x] @ a2; n += 1
                worst['three_copy_low'] = min(worst['three_copy_low'], q.min() - lowv)
                worst['three_copy_up'] = min(worst['three_copy_up'], 1 / 3 + 2 / 3 * p[x] - q.max())
    # Lemma 5 (connection probability against the one-point function) on a chain of 4 sites with a boundary spin at one end
    for be in (.3, 1., 2., 3.):
        Kc = np.exp(be * dot)
        f = [w * np.exp(be * v[:, 2])]
        for k in range(3): f.append(w * (Kc @ f[-1]))
        # site 3 (far end): law f[3]. site 2: f[2] times the free end
        l3 = f[3] / f[3].sum(); l2 = f[2] * (Kc @ w); l2 /= l2.sum()
        worst['conn'] = min(worst['conn'], 2 * be * (l2 @ v[:, 2]) - l3 @ np.sign(v[:, 2]))
    note("smallest margins: " + ", ".join(f"{k} {x:.2e}" for k, x in worst.items()) + f". {n} site laws with random outside moduli. Free symmetry error {quad:.1e}")
    note(f"control: with 1/3 in place of 2/3 the aligned bound fails for {ctrl} of 4 temperatures")
    MARG.update(aligned_gap=worst['aligned_gap'], low=worst['low'])
    return min(worst.values()) > -1e-9 and quad < 1e-9 and ctrl > 0

# ----------------------------------------------------------------------------------------------------------------
# O(4) on the 2 x 2 box. s = (rho u, rho' v). Sum over rho^2 at the 4 sites, two XY models for each choice
# ----------------------------------------------------------------------------------------------------------------
def t_o4(rng):
    nr = 7; x, w = np.polynomial.legendre.leggauss(nr); ph = (x + 1) * np.pi / 4; w = w * np.pi / 4 * 2 * np.sin(ph) * np.cos(ph); w /= w.sum()
    idx = np.array(list(itertools.product(range(nr), repeat=4))); rho = np.sin(ph)[idx]; rh2 = np.cos(ph)[idx]; W = w[idx].prod(1)
    nx = np.roll(np.arange(4), -1)
    worst = dict(gap4=9., order_up=9., order_low=9., sum_rule=9., ring_quenched=9.); viol = 0
    for be in (.5, 1., 2.):
        J1, J2 = be * rho * rho[:, nx], be * rh2 * rh2[:, nx]
        one = np.ones((len(idx), 4, NT))
        fld = lambda r, c: np.exp(c * be * r[:, :, None] * np.cos(TH)[None, None])
        Z1f, _, pf = xy_cycle(J1, one); Z2f, _, _ = xy_cycle(J2, one)
        Z1a, ma, pa = xy_cycle(J1, fld(rho, 2));
        Pal = W * Z1a * Z2f; Pal /= Pal.sum(); Pfr = W * Z1f * Z2f; Pfr /= Pfr.sum()
        s1 = (Pal[:, None] * rho ** 2 * (ma @ np.cos(TH) ** 2)).sum(0); p = (Pal[:, None] * sign_mean(ma)).sum(0)
        r2 = (Pal[:, None] * rho ** 2).sum(0)
        worst['gap4'] = min(worst['gap4'], (1 / 4 + 3 / 4 * p - s1).min(), (1 / 2 + p / 2 - r2).min())
        worst['sum_rule'] = min(worst['sum_rule'], 1e-6 - abs((Pfr[:, None] * rho ** 2).sum(0) - .5).max())
        # quenched ring bound: even outside against free, for each rho
        c = rng.random(4) * np.pi / 2
        un = np.cosh(2 * be * rho[:, :, None] * (np.cos(c)[:, None] * np.cos(TH)[None])[None]) * np.cosh(2 * be * rho[:, :, None] * (np.sin(c)[:, None] * np.sin(TH)[None])[None])
        _, _, pu = xy_cycle(J1, un); csum = np.cos(TH[:, None] + TH[None])
        worst['ring_quenched'] = min(worst['ring_quenched'], ((pa * csum).sum((1, 2)) - np.abs((pu * COSD).sum((1, 2)) - (pf * COSD).sum((1, 2)))).min(),
                                     (sign_mean(ma)[:, 0] + sign_mean(ma)[:, 1] - (pa * csum).sum((1, 2))).min())
        # order for rho when only rho is given outside: outside spins with modulus R in the first plane, free phases (Bessel I0)
        for t in range(3):
            R = rng.random(4); S = np.sqrt(1 - R ** 2)
            g1 = np.i0(2 * be * rho * R).prod(1); g2 = np.i0(2 * be * rh2 * S).prod(1)
            Q = W * Z1f * g1 * Z2f * g2; Q /= Q.sum(); m = (Q[:, None] * rho ** 2).sum(0)
            worst['order_up'] = min(worst['order_up'], (r2 - m).min()); worst['order_low'] = min(worst['order_low'], (m - (1 - r2)).min())
    # control: why O(4) needs the extra step. Star of proof.md, Remark 2: outside moduli on perpendicular axes, the ratio is not monotone
    be = 2.; kap = be * np.linspace(0, 1, 6)
    y = np.exp(kap[:, None, None] * COSD)
    pin = np.cosh(be * np.cos(TH)), np.cosh(be * np.sin(TH))
    out = np.prod([(y * (q / q.sum())).sum(2) for q in (pin[0], pin[0], pin[1], pin[1])], 0).mean(1); fre = ((y / NT).sum(2) ** 4).mean(1)
    rat = np.log(fre / out); viol = rat[-1]
    note("smallest margins: " + ", ".join(f"{k} {v:.2e}" for k, v in worst.items()))
    note(f"control: for the star with perpendicular outside axes log(Z_free/Z_out) increases from {rat[0]:.1e} to {viol:.4f}, so the naive high side is rejected")
    MARG.update(gap4=worst['gap4'])
    return min(worst.values()) > -1e-9 and viol > 1e-2

# ----------------------------------------------------------------------------------------------------------------
# Lemma 10: influence through a ring, Ising with random environment on a 9 x 9 box, transfer matrices
# ----------------------------------------------------------------------------------------------------------------
class Ising:
    """box of side m, environment M (m,m), couplings beta M M', boundary field H (m,m). Row transfer."""
    def __init__(s, m):
        s.m = m; s.S = np.array(list(itertools.product([1., -1.], repeat=m)))
    def run(s, Jh, Jv, H):
        m, S = s.m, s.S
        row = [np.exp((S[:, :-1] * S[:, 1:]) @ Jh[i] + S @ H[i]) for i in range(m)]
        def up(vec, J):                                       # product of single-site 2x2 kernels
            t = vec.reshape((2,) * m)
            for j in range(m):
                k = np.array([[np.exp(J[j]), np.exp(-J[j])], [np.exp(-J[j]), np.exp(J[j])]])
                t = np.moveaxis(np.tensordot(k, t, (1, j)), 0, j)
            return t.reshape(-1)
        f = [row[0]]; lg = 0.
        for i in range(1, m):
            c = f[-1].sum(); lg += math.log(c); f[-1] = f[-1] / c
            f.append(up(f[-1], Jv[i - 1]) * row[i])
        logZ = lg + math.log(f[-1].sum())
        b = np.ones(2 ** m); mag = np.zeros((m, m))
        for i in range(m - 1, -1, -1):
            q = f[i] * b; mag[i] = (q @ S) / q.sum()
            if i: b = up(row[i] * b, Jv[i - 1]); b /= b.sum()
        return logZ, mag

def t_ring(rng):
    m = 9; I = Ising(m); c = np.abs(np.arange(m) - 4); rad = np.maximum(c[:, None], c[None, :])
    nb = np.zeros((m, m)); nb[0] += 1; nb[-1] += 1; nb[:, 0] += 1; nb[:, -1] += 1
    worst = 9.; worst2 = 9.; nontriv = 0.; ctrl = 0
    for t in range(24):
        be = [.6, 1., 1.5][t % 3]
        M0 = rng.random((m, m)) ** .7; M1 = np.where(rad <= 1, rng.random((m, m)), M0)      # inside |x|<=1 changes
        zeta = rng.choice([-1., 1.], size=(m, m)) * rng.random((m, m))
        cut = np.zeros((m, m), bool)
        ring = np.argwhere(rad == 3);
        for k in rng.choice(len(ring), 3, replace=False): cut[tuple(ring[k])] = True          # three bad ring sites
        def coup(M, cutm):
            G = np.where(cutm, 0., M); return be * G[:, :-1] * G[:, 1:], be * G[:-1] * G[1:]
        def logG(M, cutm):
            Jh, Jv = coup(M, cutm); Mc = np.where(cutm, 0., M)
            return I.run(Jh, Jv, be * nb * Mc * zeta)[0] - I.run(Jh, Jv, 0 * nb)[0]
        no = np.zeros((m, m), bool)
        lhs = abs(logG(M1, no) - logG(M0, no))
        # right side: cutting cost + integral along the path of the magnetisation bound in the cut system with + boundary
        cost = 4 * be * 4 * cut.sum()
        steps = 8; tot = 0.
        for k in range(steps):
            M = M0 + (M1 - M0) * (k + .5) / steps; Jh, Jv = coup(M, cut)
            mag = I.run(Jh, Jv, be * nb * np.where(cut, 0., M))[1]
            d = np.abs(M1 - M0)
            bh = (d[:, :-1] * M[:, 1:] + d[:, 1:] * M[:, :-1]) * (mag[:, :-1] + mag[:, 1:]); bv = (d[:-1] * M[1:] + d[1:] * M[:-1]) * (mag[:-1] + mag[1:])
            tot += 2 * be * (bh.sum() + bv.sum()) / steps
            inner = mag[rad <= 2].max(); worst2 = min(worst2, mag[(rad == 3) & ~cut].sum() - inner)
        lhc = abs(logG(M1, cut) - logG(M0, cut))
        worst = min(worst, tot - lhc, cost + tot - lhs); nontriv = max(nontriv, lhs)
        ctrl += lhs > 1e-3 * tot                                                   # the left side is not zero by construction
    note(f"24 random environments: smallest margin {worst:.2e}, ring separation margin {worst2:.2e}, largest left side {nontriv:.3f}, control count {ctrl}")
    return worst > -1e-9 and worst2 > -1e-9 and ctrl > 0

# ----------------------------------------------------------------------------------------------------------------
# Proposition 9: integer geometry and constants (exact)
# ----------------------------------------------------------------------------------------------------------------
def sphere_cycle(r):
    return [(-r + i, -r) for i in range(2 * r)] + [(r, -r + i) for i in range(2 * r)] + [(r - i, r) for i in range(2 * r)] + [(-r, r - i) for i in range(2 * r)]

def t_twoscale():
    ok = True; mx = 0
    for r, l in ((40, 1), (60, 2), (100, 3), (200, 5), (333, 7), (750, 4), (800, 10)):
        cyc = sphere_cycle(r); ok &= len(set(cyc)) == 8 * r and all(max(abs(a), abs(b)) == r for a, b in cyc)
        cen = np.array(cyc[::l]); ok &= len(cen) <= 8 * r / l + 1
        C = np.array(cyc)
        ok &= all((np.abs(cen - p).max(1) <= l).any() for p in C)                               # blocks cover the ring
        mx = max(mx, max(int((np.abs(cen - z).max(1) <= 16 * l).sum()) for z in cen))
    ok &= mx <= 200
    bookkeeping = 0
    for K in (F(1), F(7), F(1000)):
        for c0 in (F(1), F(1, 10), F(1, 10 ** 6)):
            Cp = 400 * (2 * K + 2) / c0; H = 101 * Cp; kap = min(F(1, 10 ** 5), Cp / 100, c0 / (4000 * K * H))
            n = int(10 ** 4 / kap) + 1
            l = int(kap * n); l2 = n // 1000
            J = 0; r = -(-8 * n // 10) + 8 * l; radii = []
            J = (n - 8 * l - r) // (16 * l + 1) + 1                                                  # rings r + (16l+1) j
            ok &= J >= 1 / (100 * kap) and r + (16 * l + 1) * (J - 1) + 8 * l <= n
            rs = 3 * n // 4; ok &= rs + 8 * l2 < r - 8 * l and rs - 3 * l2 >= F(74, 100) * n
            k = -(-Cp // kap)
            ok &= c0 * l * k / 200 >= (2 * K + 2) * n                                             # few bad blocks
            ok &= F(k) / J <= H                                                                    # pigeonhole, H free of kappa
            ok &= K * l * H <= c0 * l2 / 3                                                         # big scale wins
            bookkeeping += 1
    note(f"ring covers exact, at most {mx} boxes in conflict (200 allowed), constants checked for {bookkeeping} pairs (K, c0)")
    # wrong order of constants must fail: H depending on 1/kappa
    K, c0 = F(7), F(1, 10); Cp = 400 * (2 * K + 2) / c0; bad = []
    for kap in (F(1, 10 ** 6), F(1, 10 ** 9), F(1, 10 ** 12)): bad.append(K * kap * (Cp / kap) <= c0 / 3000)
    ok &= not any(bad); note("control: a single annulus (no pigeonhole) never closes the estimate: " + str(not any(bad)))
    return ok

# ----------------------------------------------------------------------------------------------------------------
# Proposition 6: Ward identity and comparison with the free state, O(3) and O(4), random strengths on the 2 x 2 box
# ----------------------------------------------------------------------------------------------------------------
def o4_states(nr=6, nt=12):
    x, w = np.polynomial.legendre.leggauss(nr); u = (x + 1) / 2; t = 2 * np.pi * np.arange(nt) / nt        # u = rho^2 is uniform
    U, A, B = np.meshgrid(np.arange(nr), t, t, indexing='ij'); r, q = np.sqrt(u[U.ravel()]), np.sqrt(1 - u[U.ravel()]); A, B = A.ravel(), B.ravel()
    return np.stack([r * np.cos(A), r * np.sin(A), q * np.cos(B), q * np.sin(B)], 1), w[U.ravel()] / 2 / nt ** 2

def cyc_all(K, D):
    """one-site laws and all pair matrices contracted with an observable: returns function E(f, x, y) = E[f(s_x) f(s_y)]"""
    A = [K[e] * D[(e + 1) % 4][None, :] for e in range(4)]
    def E(f, x, y):
        M = None
        for step in range(4):
            if M is None: M = np.diag(f) if (x + step) % 4 == x else np.eye(len(f))
            if (x + step) % 4 == y and y != x: M = M * f[None, :]
            M = M @ A[(x + step) % 4]
        return np.trace(M) if x != y else np.trace(M @ np.diag(f))
    Z = np.trace(A[0] @ A[1] @ A[2] @ A[3])
    return lambda f, x, y: E(f, x, y) / Z

def t_ward(rng):
    ident = 0.; worst = low = 9.; zero = 0; ctrl = 0; n = 0
    for N in (3, 4):
        v, w = o3_states(8) if N == 3 else o4_states()
        dot = v @ v.T; one = np.ones(len(v))
        for be in ((.5, 1.5, 2.5) if N == 3 else (.5, 1.2)):
            J = be * rng.random(4) * (rng.random(4) > .15); Jb = be * rng.random((4, 2)).sum(1)                       # two outside edges per site
            K = [np.exp(J[e] * dot) for e in range(4)]
            Ea = cyc_all(K, [w * np.exp(Jb[x] * v[:, 0]) for x in range(4)]); Ef = cyc_all(K, [w] * 4)
            x = 0
            m = Ea2(K, [w * np.exp(Jb[y] * v[:, 0]) for y in range(4)], v[:, 0], x)
            s3 = [Ea(v[:, 2], x, y) for y in range(4)]; fr = [Ef(v[:, 2], x, y) for y in range(4)]
            ident = max(ident, abs(m - sum(Jb[y] * s3[y] for y in range(4))))
            pos = [y for y in range(4) if fr[y] > 1e-12]; zero += 4 - len(pos); worst = min(worst, min(fr[y] - s3[y] for y in pos)); low = min(low, min(s3), min(fr[y] - s3[y] for y in range(4))); n += 1
            ctrl += max(Ea(v[:, 0], x, y) - fr[y] for y in range(4)) > 1e-3
    note(f"Ward identity: largest error {ident:.1e} in {n} systems. Transverse correlation below the free one, smallest margin {worst:.1e} where the free one is not zero. In the {zero} other pairs both are zero. All transverse correlations and all margins are at least -1e-7: {low > -1e-7}")
    note(f"control: the longitudinal correlation violates the same bound in {ctrl} of {n} systems")
    return ident < 1e-6 and worst > 0 and low > -1e-7 and ctrl == n

def Ea2(K, D, f, x):
    A = [K[e] * D[(e + 1) % 4][None, :] for e in range(4)]
    M = A[x] @ A[(x + 1) % 4] @ A[(x + 2) % 4] @ A[(x + 3) % 4]; d = np.diag(M)
    return (d @ f) / d.sum()

# ----------------------------------------------------------------------------------------------------------------
# Section 11: exploration of the boundary clusters. Exact enumeration of signs and bonds
# ----------------------------------------------------------------------------------------------------------------
def t_explore(rng):
    """sites 0..4 in a path with an extra edge 0-2, boundary fields of both signs at 0,1. D = {4}, D plus neighbours = {3,4}.
    On {C misses 3,4} the weight must depend on the modulus of site 4 only through the free partition function off C."""
    ed = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 2)]; sg = np.array(list(itertools.product([1, -1], repeat=5))); worst = 0.; dom = 9.; bad = 0.
    def law(M, J, h):
        K = [J[e] * M[a] * M[b] for e, (a, b) in enumerate(ed)]; W = {}; Zt = 0.; hit = np.zeros(5)
        for s in sg:
            for om in itertools.product((0, 1), repeat=7):
                p = 1.
                for e, (a, b) in enumerate(ed):
                    p *= (math.exp(K[e]) - math.exp(-K[e])) * (s[a] == s[b]) if om[e] else math.exp(-K[e])
                for j in (0, 1):
                    k = abs(h[j]) * M[j]; p *= (math.exp(k) - math.exp(-k)) * (s[j] * h[j] > 0) if om[5 + j] else math.exp(-k)
                if p == 0: continue
                C = {j for j in (0, 1) if om[5 + j]}
                while True:
                    N = C | {b for e, (a, b) in enumerate(ed) if om[e] and a in C} | {a for e, (a, b) in enumerate(ed) if om[e] and b in C}
                    if N == C: break
                    C = N
                Zt += p; key = tuple(sorted(C)); W[key] = W.get(key, 0.) + p
                for v in C: hit[v] += p
        return W, hit / Zt
    def Zfree(M, J, sites):
        return sum(math.exp(sum(J[e] * M[a] * M[b] * s[a] * s[b] for e, (a, b) in enumerate(ed) if a in sites and b in sites)) for s in sg) / 2 ** (5 - len(sites))
    for t in range(6):
        J = 1.5 * rng.random(5); h = 1.5 * rng.random(2) * np.array([1, -1]); M = rng.random(5)
        M2 = M.copy(); M2[4] = rng.random(); W1, hit = law(M, J, h); W2, _ = law(M2, J, h)
        for C in W1:
            U = set(range(5)) - set(C); r = (W1[C] / Zfree(M, J, U)) / (W2[C] / Zfree(M2, J, U))
            if not ({3, 4} & set(C)): worst = max(worst, abs(r - 1))
            elif 4 in C: bad = max(bad, abs(r - 1))
        w = np.exp(np.array([sum(J[e] * M[a] * M[b] * s[a] * s[b] for e, (a, b) in enumerate(ed)) + 1.5 * (M[0] * s[0] + M[1] * s[1]) for s in sg]))
        dom = min(dom, (w @ sg / w.sum() - hit).min())
    note(f"exploration: factorisation error {worst:.1e}, domination by the + magnetisation holds with margin {dom:.1e}. Control: clusters that reach D break it (deviation {bad:.2f})")
    return worst < 1e-10 and dom > -1e-12 and bad > 1e-3

# ----------------------------------------------------------------------------------------------------------------
# Lemma 8 (tilting) on random finite spaces
# ----------------------------------------------------------------------------------------------------------------
def t_tilt(rng):
    worst = -9.; big = 0.
    for t in range(4000):
        n = rng.integers(2, 30); q = rng.dirichlet(np.ones(n) * .3); Psi = rng.exponential(size=n) * 10 ** rng.uniform(-3, 1.5) * (rng.random(n) < rng.random())
        psi = Psi * rng.uniform(-1, 1, n) if t % 2 else Psi * rng.choice([-1, 1], n)
        w = q * np.exp(psi); w /= w.sum(); d = w @ Psi + q @ Psi; tv = abs(w - q).sum() / 2
        worst = max(worst, tv - min(1., 9 * d)); big = max(big, tv / max(d, 1e-300) if d > 1e-12 else 0.)
    # control: a small mean of Psi under only one of the two laws is not enough
    q = np.array([1 - 1e-6, 1e-6]); Psi = np.array([0., 30.]); w = q * np.exp(Psi); w /= w.sum(); c = abs(w - q).sum() / 2 > 9 * (q @ Psi)
    note(f"tilting lemma: largest ratio of distance to delta {big:.2f} (9 allowed). Control with one law only fails as it must: {bool(c)}")
    return worst <= 1e-12 and c

# ----------------------------------------------------------------------------------------------------------------
# Section 12: spheres in rectangles, and the effect of one boundary spin along a frozen edge
# ----------------------------------------------------------------------------------------------------------------
def t_spheres():
    ok = True; n = 0; ctrl = 0
    for a, b in ((1, 40), (2, 33), (7, 7), (12, 50), (40, 41), (60, 60)):
        for y in [(0, j) for j in range(1, b + 1, 5)] + [(i, 0) for i in range(1, a + 1, 3)] + [(a + 1, 1), (1, b + 1)]:
            for m in (2, 5):
                X, Y = np.meshgrid(np.arange(1, a + 1), np.arange(1, b + 1), indexing='ij')
                rad = np.maximum(abs(X - y[0]), abs(Y - y[1])); h = np.minimum(np.minimum(X, a + 1 - X), np.minimum(Y, b + 1 - Y)); nonadm = 0
                for r in range(1, 70):
                    adm = True
                    for c, L in ((y[0], a), (y[1], b)):
                        for s in (r, -r):
                            if 1 <= c + s <= L and min(c + s, L + 1 - c - s) <= m: adm = False
                    nonadm += not adm; cnt = np.bincount(h[rad == r], minlength=m + 1)[1:m + 1]; n += 1
                    if adm: ok &= cnt.max(initial=0) <= 8 and (rad == r).sum() <= 8 * r
                    else: ctrl += cnt.max(initial=0) > 8
                ok &= nonadm <= 8 * m
    note(f"spheres: at most 8 sites for each height up to m on admissible spheres, at most 8m radii excluded, {n} cases. Control: {ctrl} excluded spheres break the count")
    return ok and ctrl > 0

def t_blocks():
    """Section 13: number of squares Q_z that contain or touch a given site, and the constant l/4 of Theorem B. Exact enumeration"""
    ok = True; n_in = n_out = ctrl = 0; top = 0.; nb = ((1, 0), (-1, 0), (0, 1), (0, -1))
    for l in (1, 2, 5, 8, 12):
        for a, b in ((1, 1), (1, 9), (2, 30), (5, 5), (7, 16), (14, 27)):
            V = {(i, j) for i in range(a) for j in range(b)}; has = dict.fromkeys(V, 0); touch = {}
            for z0 in range(-l, a):
                for z1 in range(-l, b):
                    Q = {(i, j) for i in range(max(z0 + 1, 0), min(z0 + l, a - 1) + 1) for j in range(max(z1 + 1, 0), min(z1 + l, b - 1) + 1)}
                    if not Q: continue
                    for x in Q: has[x] += 1
                    near = [(x[0] + d[0], x[1] + d[1]) for x in Q for d in nb]; near = [y for y in near if y not in Q]
                    ok &= len(near) == len(set(near))                                        # exactly one neighbour in Q_z
                    for y in near: touch[y] = touch.get(y, 0) + 1
            ok &= all(k == l * l for k in has.values())
            for y, k in touch.items():
                if y in V: ok &= k <= 4 * l; n_in += 1; top = max(top, k / (4 * l))
                else: ok &= k == l * l; n_out += 1; ctrl += k > 4 * l
            ok &= sum(y not in V for y in touch) == 2 * (a + b)
    # fixed point of W <= (1 - l^2/(2M)) W + (l^2/M) 2 S with S = (2q+1)^2 + l^2 u(q) <= l/16, the first condition in (13.1)
    for l in (144, 10 ** 6, 2 ** 36):
        for M in (l * l, 7 * l * l + 5, 10 ** 30): S = F(l, 16); g = F(l * l, 2 * M); W = F(l * l, M) * 2 * S / g; ok &= 8 * l * S == F(l * l, 2) and W == F(l, 4) and W == (1 - g) * W + F(l * l, M) * 2 * S
    note(f"block count, l = 1, 2, 5, 8, 12: each site of V lies in l^2 squares, touches at most 4l squares ({n_in} sites, largest ratio {top:.2f}), each outside neighbour touches exactly l^2 ({n_out} sites): {ok}. Constant l/4 exact")
    note(f"control: the bound 4l is false for {ctrl} outside neighbours")
    return ok and ctrl > 0

def strip_tv(be, frozen, L=9, v=None, w=None, twist=None):
    """strip of width 2 and length L, frozen outside spins (or free sides). One outside spin at column 0 is reversed.
    Distance in total variation of the law of column k, k = 0..L-1."""
    K = np.exp(be * v @ v.T); rng = np.random.default_rng(5); z = rng.normal(size=(2, L, 3)); z /= np.linalg.norm(z, axis=2)[:, :, None]
    if twist is not None: z[:] = twist
    laws = []
    for sgn in (1, -1):
        D = []
        for k in range(L):
            f = [w * np.exp(be * v @ (z[i, k] * (sgn if (i, k) == (0, 0) else 1))) if (frozen or (i, k) == (0, 0)) else w for i in (0, 1)]
            D.append(K * f[0][:, None] * f[1][None, :])
        F_ = [D[0]]
        for k in range(1, L): F_.append(D[k] * (K @ F_[-1] @ K)); F_[-1] /= F_[-1].sum()
        B = np.ones_like(K); out = [None] * L
        for k in range(L - 1, -1, -1):
            p = F_[k] * B; out[k] = p / p.sum(); B = K @ (D[k] * B) @ K; B /= B.sum()
        laws.append(out)
    return [abs(p - q).sum() / 2 for p, q in zip(*laws)]

def t_edge():
    x, w = o3_states(6); v = x[::2]; w = w[::2] * 2                                                             # every second angle: 12 angles
    ok = True
    for be in (.5, 1., 2.):
        d = strip_tv(be, True, v=v, w=w); ok &= d[8] < .02 * d[0] and all(d[k + 1] < d[k] for k in range(8)); note(f"boundary spin reversed, frozen strip 2 x 9, beta={be}: distance of the column laws {d[0]:.3f} {d[2]:.1e} {d[5]:.1e} {d[8]:.1e}")
    # control: Ising spins (two states) at strong coupling with free sides keep the information
    vi = np.array([[0, 0, 1.], [0, 0, -1.]]); di = strip_tv(2., False, v=vi, w=np.array([.5, .5]), twist=np.array([0, 0, 1.]))
    note(f"control: Ising spins at beta=2 with free sides keep the information, distance {di[0]:.2f} and {di[8]:.2f}"); return ok and di[8] > .5 * di[0]

# ----------------------------------------------------------------------------------------------------------------
# Section 13: block dynamics. Contraction gives the gap, checked with full matrices for Ising spins on a 2 x 3 box
# ----------------------------------------------------------------------------------------------------------------
def t_gap(rng):
    S = np.array(list(itertools.product([1, -1], repeat=6))); pos = [(i, j) for i in range(2) for j in range(3)]; worst = 9.; worst2 = 9.; bnd = 9.
    H = lambda s: np.array([sum(a != b for a, b in zip(p, s)) for p in S])
    for be in (.2, .35, .5):
        h = be * rng.uniform(-1, 1, 6); E = S @ h
        for a, b in itertools.combinations(range(6), 2):
            if abs(pos[a][0] - pos[b][0]) + abs(pos[a][1] - pos[b][1]) == 1: E = E + be * S[:, a] * S[:, b]
        mu = np.exp(E); mu /= mu.sum()
        def cond(Q):
            out = [k for k in range(6) if k not in Q]; same = (S[:, None, out] == S[None, :, out]).all(2) if out else np.ones((64, 64), bool)
            P = same * mu[None]; return P / P.sum(1, keepdims=True)
        blocks = [[k for k in range(6) if pos[k][1] in (j, j + 1)] for j in (-1, 0, 1, 2)]; T = sum(cond(Q) for Q in blocks) / 4
        # Hamming contraction: exact transport cost is at most the sum of the one-dimensional bound by the maximal coupling
        rho = 0.
        for i in range(64):
            for v in range(6):
                j = np.flatnonzero((S == np.where(np.arange(6) == v, -S[i], S[i])).all(1))[0]; c = 0.
                for Q in blocks:
                    if v in Q: continue
                    P = cond_cache(cond, tuple(Q), be, h); c += 1 + len(Q) * marg_tv(P[i], P[j], S, Q)
                rho = max(rho, c / 4)
        D = np.diag(np.sqrt(mu)); ev = np.sort(np.linalg.eigvalsh(D @ T @ np.linalg.inv(D)))[::-1]
        worst = min(worst, rho - ev[1]); bnd = min(bnd, 1 - rho); ga = sum(np.eye(64) - cond([k]) for k in range(6)); g1 = np.sort(np.linalg.eigvalsh(D @ ga @ np.linalg.inv(D)))[1]
        a = float(np.ptp(E) ); worst2 = min(worst2, g1 - math.exp(-2 * a - 8 * be))                                     # single-site gap against exp(-2a-8 beta)
    note(f"block dynamics on 2 x 3: second eigenvalue below the contraction factor, margin {worst:.3f}, smallest 1-rho {bnd:.3f}. Single-site gap above exp(-2a-8b), margin {worst2:.3f}")
    # contraction needs a decaying influence: with l^2 disagreements for every boundary change the drift is positive
    fits = lambda lg: 8 * (2 * math.ceil((2. ** lg) ** .4) + 1) ** 2 <= 2. ** lg / 4
    good = [fits(lg) for lg in range(4, 200)]; first = 4 + good.index(True)
    note(f"range count 8 l (2q+1)^2 <= l^2/4 with q = ceil(l^(2/5)): false for l = 2^4..2^{first - 1}, true for l = 2^{first}..2^199. Control: with q = l^(1/2) it is false for l = 2^50, 2^100: {all(8 * (2 * 2. ** (k / 2)) ** 2 > 2. ** k / 4 for k in (50, 100))}")
    return worst > -1e-9 and bnd > 0 and worst2 > 0 and all(good[first - 4:])
_CC = {}
def cond_cache(cond, Q, be, h):
    if (Q, be) not in _CC: _CC[(Q, be)] = cond(list(Q))
    return _CC[(Q, be)]
def marg_tv(p, q, S, Q):
    code = (S[:, Q] > 0) @ (1 << np.arange(len(Q))); return abs(np.bincount(code, p) - np.bincount(code, q)).sum() / 2

# ----------------------------------------------------------------------------------------------------------------
# Section 14: support reduction, constants of the contraction, zeros of the partition function in complex beta
# ----------------------------------------------------------------------------------------------------------------
def t_support(rng):
    """for every nonempty A in a rectangle there is a translate Q of the l-square with |N| <= |A cap Q| / 2, A cap Q nonempty"""
    ok = True; n = 0; q, l = 1, 80; ratio = 0.
    assert 4 * l * (2 * q + 1) ** 2 <= l * l / 2
    for a, b in ((90, 100), (3, 120), (85, 170)):
        fam = [rng.random((a, b)) < p for p in (.0005, .01, .3, 1.)]
        g = np.zeros((a, b), bool); g[:, ::7] = True; fam.append(g); g = np.zeros((a, b), bool); g[a // 2, :] = True; fam.append(g)
        g = np.zeros((a, b), bool); g[0, 0] = g[-1, -1] = True; fam.append(g); g = np.zeros((a, b), bool); g[::3, ::3] = True; fam.append(g)
        for A in fam:
            if not A.any(): A[0, 0] = True
            best = 9.; pad = np.zeros((a + 2, b + 2), int); pad[1:-1, 1:-1] = A; ins = np.zeros((a + 2, b + 2), bool); ins[1:-1, 1:-1] = True
            for i in range(2 - l, a + 1, 3):
                for j in range(2 - l, b + 1, 3):
                    i0, i1, j0, j1 = max(i, 1), min(i + l - 1, a), max(j, 1), min(j + l - 1, b); s = pad[i0:i1 + 1, j0:j1 + 1]; c = s.sum()
                    if c == 0: continue
                    # q = 1: an outside neighbour of Q is in N if one of the three nearest sites of the adjacent row of Q is in A
                    N = 0
                    for row, out in ((s[0], i0 - 1 >= 1), (s[-1], i1 + 1 <= a), (s[:, 0], j0 - 1 >= 1), (s[:, -1], j1 + 1 <= b)):
                        if out: e = np.pad(row, 1); N += int(((e[:-2] + e[1:-1] + e[2:]) > 0).sum())
                    best = min(best, N / c)
                    if best == 0: break
                if best == 0: break
            ok &= best <= .5; ratio = max(ratio, best); n += 1
    note(f"support reduction: a good square exists for {n} sets in 3 rectangles, largest best ratio |N|/|A cap Q| = {ratio:.2f} (1/2 allowed)")
    # both conditions of (13.1) for the influence u(d) = exp(-c d / log d), in logarithms. The first one is split: each of its two terms is at most l^2/4
    tab = []; up = True
    for c in (1., 1e-2, 1e-4):
        ok_l = []
        for lg in range(4, 400):
            L = lg * math.log(2); l_ = 2. ** lg; q = math.ceil(l_ ** .4); eta = l_ ** -.8; lu = -c * q / math.log(q)
            first = 8 * l_ * (2 * q + 1) ** 2 <= l_ * l_ / 4 and math.log(8) + 3 * L + lu <= 2 * L - math.log(4)
            second = math.log(8) + L + lu + 4 * l_ * math.log1p(eta) <= math.log(eta / 16)
            ok_l.append(first and second)
        tab.append(4 + ok_l.index(True) if any(ok_l) else None); up &= any(ok_l) and all(ok_l[ok_l.index(True):])
    note(f"both conditions of (13.1) hold together from l = 2^{tab[0]}, 2^{tab[1]}, 2^{tab[2]} for c = 1, 1e-2, 1e-4, and for every larger power up to 2^399: {up}")
    bad = all(math.log(8) + L - 1e-2 * math.exp(.3 * L) / (.3 * L) + 4 * math.exp(.4 * L) > 0 for L in (50., 100., 200.))
    note(f"control: with q = l^(3/10), eta = l^(-3/5) the remainder term never closes: {bad}")
    return ok and up and None not in tab and bad

def t_zeros():
    """O(3) on free strips of width 2: winding number of Z(beta+z)/Z(beta) on circles, argument principle"""
    v, w = o3_states(6); v, w = v[::2], w[::2] * 2; dot = v @ v.T
    def logZ(b, L):
        K = np.exp(b * dot); W = w[:, None] * w[None, :] * K; X = W.astype(complex); lg = 0j
        out = {}
        for k in range(2, max(L) + 1):
            X = W * (K @ X @ K); s = X.sum()
            if k in L: out[k] = lg + np.log(s)
            m = abs(X).max(); X = X / m; lg += math.log(m)
        return out
    Ls = (4, 8, 16); ok = True; txt = []; far = 0
    for be, r in ((0., .25), (1., .25), (2., .25), (1., 3.)):
        npt = 24 if r < 1 else 96; Z = [logZ(be + r * np.exp(2j * np.pi * k / npt), Ls) for k in range(npt)]
        for L in Ls:
            ph = np.array([z[L].imag for z in Z]); d = np.diff(np.append(ph, ph[0])); d = (d + np.pi) % (2 * np.pi) - np.pi; wind = int(round(d.sum() / 2 / np.pi))
            if r < 1: ok &= wind == 0 and abs(d).max() < 2.5; txt.append(wind)
            else: far += wind
    note(f"zeros of Z of the O(3) strip 2 x L, L = {Ls}, in the discs |z| < 0.25 around beta = 0, 1, 2: counts {txt}. Control: the disc of radius 3 around 1 contains {far} zeros in total")
    return ok and far > 0

# ----------------------------------------------------------------------------------------------------------------
def run(names):
    rng = np.random.default_rng(20261230); out = {}
    for nm, f in names: out[nm] = f()
    return out

# ----------------------------------------------------------------------------------------------------------------
# The final statement itself, Monte Carlo with frustrated boundaries (shares nothing with the proof)
# ----------------------------------------------------------------------------------------------------------------
def mc(n, zeta, be, reps, sweeps, burn, rng):
    """heat bath for O(3) in B_n, zeta (2n+3,2n+3,3) boundary spins or None. Returns mean and error of three even observables"""
    m = 2 * n + 3; s = rng.normal(size=(reps, m, m, 3)); s /= np.linalg.norm(s, axis=-1, keepdims=True)
    ins = np.zeros((m, m), bool); ins[1:-1, 1:-1] = True
    s[:, ~ins] = 0. if zeta is None else zeta[~ins]
    par = np.add.outer(np.arange(m), np.arange(m)) % 2; acc = []
    idx = [np.nonzero(ins & (par == q)) for q in (0, 1)]
    for sw in range(sweeps):
        for (i, j) in idx:
            h = be * (s[:, i - 1, j] + s[:, i + 1, j] + s[:, i, j - 1] + s[:, i, j + 1]); H = np.linalg.norm(h, axis=-1) + 1e-300
            U = rng.random(H.shape); c = 1 + np.log(U + (1 - U) * np.exp(-2 * H)) / H; c = np.clip(c, -1, 1)
            e = h / H[..., None]; g = rng.normal(size=h.shape); g -= (g * e).sum(-1, keepdims=True) * e; g /= np.linalg.norm(g, axis=-1, keepdims=True)
            s[:, i, j] = c[..., None] * e + np.sqrt(1 - c * c)[..., None] * g
        if sw >= burn:
            o = s[:, n + 1, n + 1]; q = s[:, n + 1, n + 2]
            acc.append(np.stack([o[:, 2] ** 2, o[:, 0] ** 2 - o[:, 1] ** 2, (o * q).sum(-1)], 1))
    a = np.mean(acc, 0); return a.mean(0), a.std(0) / math.sqrt(reps)

def t_mc(rng):
    be = 1.; big = 0.; far = 0.
    for n, reps, sw, burn in ((1, 1500, 60, 20), (8, 500, 110, 50)):
        m = 2 * n + 3; X, Y = np.meshgrid(np.arange(m) - n - 1, np.arange(m) - n - 1, indexing='ij'); th = np.arctan2(Y, X)
        z = np.zeros((4, m, m, 3)); z[0, ..., 2] = 1; z[1, ..., 2] = np.where(X >= 0, 1, -1)
        z[2, ..., 0], z[2, ..., 1] = np.cos(th), np.sin(th); r = rng.normal(size=(m, m, 3)); z[3] = r / np.linalg.norm(r, axis=-1, keepdims=True)
        f, ef = mc(n, None, be, reps, sw, burn, rng); line = []
        for name, zz in zip(("aligned", "wall", "winding", "random"), z):
            g, eg = mc(n, zz, be, reps, sw, burn, rng); d = np.abs(g - f) / np.hypot(eg, ef); line.append(f"{name} {d.max():.1f}")
            if n == 1: big = max(big, d.max())
            else: far = max(far, d.max())
        note(f"Monte Carlo O(3), beta=1, boundary on B_{n}: largest deviation from the free state in standard errors: " + ", ".join(line))
    return big > 8 and far < 4.5

# ----------------------------------------------------------------------------------------------------------------
# Sections 16 to 20: periodic state, ferromagnetic outsides, passes, chains of cells, canonical fields
# ----------------------------------------------------------------------------------------------------------------
def t_ferro(rng):
    """Lemma 19 (Lemma 3(b) with fields >= 0): two inside sites x-y. The log of the density of (|s^3_x|,|s^3_y|) for a ferromagnetic outside
    over the density for boundary e_1 must increase in both variables. Outside spins in one octant. Control: outside spins with s^3 of
    opposite signs at x and y."""
    g = np.linspace(0, 1, 7); r = np.sqrt(1 - g * g); nt = 48; th = 2 * np.pi * np.arange(nt) / nt; D = np.cos(th[:, None] - th[None, :])
    def lr(be, z):
        XX = np.outer(g, g); c3 = lambda a, b: np.log(np.exp(be * (XX + a * g[:, None] + b * g[None])) + np.exp(be * (XX - a * g[:, None] - b * g[None]))
                                                     + np.exp(be * (-XX + a * g[:, None] - b * g[None])) + np.exp(be * (-XX - a * g[:, None] + b * g[None])))
        def xy(u, v):
            A = np.exp(be * r[:, None] * (u[0] * np.cos(th) + u[1] * np.sin(th))); B = np.exp(be * r[:, None] * (v[0] * np.cos(th) + v[1] * np.sin(th)))
            K = np.exp(be * np.outer(r, r)[:, :, None, None] * D); return np.log(np.einsum('ai,abij,bj->ab', A, K, B))
        e = np.array([1., 0.]); L = c3(z[0, 2], z[1, 2]) - c3(0, 0) + xy(z[0], z[1]) - xy(e, e)
        return min(np.diff(L, axis=0).min(), np.diff(L, axis=1).min())
    low = 9.
    for t in range(60):
        z = np.abs(rng.normal(size=(2, 3)) * rng.choice([0., 1.], size=(2, 3), p=[.3, .7])) + 1e-9; z /= np.linalg.norm(z, axis=1)[:, None]
        low = min(low, lr([1., 2., 4., 8.][t % 4], z))
    s = .3; ctrl = min(lr(b, np.array([[math.sqrt(1 - s * s), 0, s], [math.sqrt(1 - s * s), 0, -s]])) for b in (4., 8., 16.))
    note(f"octant outsides: smallest step of the log ratio {low:.2e} (must be >= 0). Control with frustrated signs: {ctrl:.2e} (must be < 0)")
    return low > -1e-10 and ctrl < -1e-3

def t_periodic():
    """Lemma 17 and Proposition 18(a),(d) on rings 2 x n, the energy bound, and the two sums behind Proposition 18(e)."""
    zz, w = np.polynomial.legendre.leggauss(6); f = (np.arange(7) + .5) * 2 * np.pi / 7
    S = np.array([[math.sqrt(1 - t * t) * math.cos(a), math.sqrt(1 - t * t) * math.sin(a), t] for t in zz for a in f]); W = np.repeat(w / 14, 7); q = len(S)
    ok = True; ctrl = False
    for be in (.5, 1., 2.):
        K = np.exp(be * S @ S.T); Cw = K * np.outer(W, W); d = np.sqrt(Cw).ravel(); T = np.kron(K, K) * np.outer(d, d)
        lam, U = np.linalg.eigh((T + T.T) / 2); lam /= lam[-1]; ok &= lam[0] > -1e-10
        P = [(U.T @ (np.kron(S[:, a], np.ones(q))[:, None] * U), U.T @ (np.kron(np.ones(q), S[:, a])[:, None] * U)) for a in range(3)]
        for n in (6, 8):
            Z = (lam ** n).sum(); G = np.array([[sum((lam ** (n - k)) @ (A * B) @ (lam ** k) for A, B in ((p[0], p[j]) for p in P)) / Z for j in (0, 1)] for k in range(n // 2 + 1)])
            h = np.exp(be * S[:, 0]); L0 = np.outer(h, h); L1 = K @ (L0 * Cw) @ K; L2 = K @ (L1 * Cw) @ K
            m = L1 * L1 * Cw; lhs = m.sum(1) @ S[:, 0] / m.sum(); rhs = be / 3 * 2 * (G[1, 0] + G[1, 1])                 # D: three columns, centre site
            ok &= lhs <= rhs and (G[:, 1] <= G[:, 0] + 1e-12).all(); ctrl |= lhs > rhs / 3
            one = L0 * L0 * Cw; s1 = one.sum(1) @ S[:, 0] / one.sum(); ok &= G[1, 0] <= 3 * s1 and G[2, 0] <= 3 * lhs      # (d) with one and with three columns
        note(f"rings 2 x n, beta={be}: Ward comparison {lhs:.4f} <= {rhs:.4f}, G(1,0)={G[1, 0]:.4f}, G(1,1)={G[1, 1]:.4f}, spectrum of the transfer operator >= {lam[0]:.1e}")
    e = lambda b: (b + math.log(-math.expm1(-2 * b) / (2 * b))) / (2 * b)
    en = min(e(b) for b in np.geomspace(1, 1e4, 4000)); ok &= en >= .0807 and 1 / .0807 <= 12.5 and .0807 / 3 >= .164 ** 2
    # one-dimensional ring, closed form: the infrared bound with constant 3/(2 beta) holds, with 3/(4 beta) it fails (this fixes the normalisation)
    good = True; bad = False
    for b in (5., 20., 80.):
        L = 1 / math.tanh(b) - 1 / b; n = 64; I = [1.]                                      # correlations on the ring from the Legendre eigenvalues, large n: the l = 1 term
        k = 2 * np.pi * np.arange(1, n // 2) / n; hat = (1 - L * L) / (1 - 2 * L * np.cos(k) + L * L)      # infinite chain: G(x) = L^|x|
        good &= (hat <= 3 / (2 * b * (1 - np.cos(k)))).all(); bad |= (hat > 3 / (4 * b * (1 - np.cos(k)))).any()
    sums = True
    for M in (1, 2, 3, 8, 32, 128, 512):
        k = np.pi * np.arange(-M + 1, M + 1) / M; E = 1 - np.cos(k); E = E[:, None] + E[None]; E[M - 1, M - 1] = np.inf; sums &= (1 / E).sum() / (4 * M * M) <= 1 + math.log(M)
    note(f"energy bound at beta >= 1: smallest value {en:.5f} >= 0.0807. Infrared constant 3/(2b) holds: {good}, 3/(4b) fails (control): {bad}. Momentum sums <= 1 + log M: {sums}")
    return bool(ok and ctrl and good and bad and sums)

def t_passes(rng):
    """Section 18, exact: recursion of the tilt over the passes, widths, counts, and the constants of (3). Control: too few rings."""
    ok = True; worst = F(0); cnt = 0
    def run(bl, T, Jc):
        J = -(-Jc * bl.numerator // bl.denominator); n = 0; dl = F(1, 10 ** 6)
        while True:
            n += 1; k = -(-(T + F(J, 4)).numerator // (T + F(J, 4)).denominator); Nmin = (k - 1) // J                     # the adversary spreads k-1 bad blocks evenly
            T1 = 576 * bl * Nmin + dl; last = T <= F(J, 2)
            if last: return n, J, Nmin == 0, T1 <= dl
            if T1 > T / 4: return n, J, False, False
            T = T1
            if n > 200: return n, J, False, False
    for t in range(3000):
        be = F(int(rng.integers(100, 3000)), 100); l = int(rng.integers(2, 3000)); ell = l * int(rng.integers(100, 10 ** 6)); bl = be * l; T0_ = 72 * be * ell
        n, J, z, s = run(bl, T0_, 9216); ok &= z and s and n <= 2 + math.log(float(T0_), 4)
        width = 8 * l + (16 * l + 1) * (J - 1) + 8 * l + 1; ok &= width <= 18 * l * J; cnt = max(cnt, n)
        k = -(-(T0_ + F(J, 4)).numerator // (T0_ + F(J, 4)).denominator); ok &= T0_ - 2 * k <= -F(J, 2); worst = max(worst, F(864, 9216))
        ok &= 4 * (2 * ell + 1) * 6 <= 72 * ell and 2 * 4 * 4 * (2 * l + 1) * 6 <= 576 * l
    bad = run(F(50), F(10 ** 7), 500)
    note(f"3000 parameter sets: every run ends with a ring without bad blocks, at most {cnt} passes, factor 864/9216 = {float(worst):.4f} <= 1/8. Control with 500 beta l rings contracts: {bad[2]}")
    return ok and worst <= F(1, 8) and not bad[2]

def t_room():
    """Section 18: do the passes fit into the box? Width of all passes (recursion T -> 864/9216 T until T <= J/2, then one more) over ell/4, for all beta >= 1
    and xihat >= 2.39 on a grid. K_1 = 10^7 fits, and K_1 = 10^8 fits with the cruder bound 18 l J (2 + log_4 T_0) of the text. Control: K_1 = 3 * 10^6 does not fit."""
    def worst(K, crude):
        w = 0.
        for be in np.geomspace(1, 1e4, 60):
            for Xi in 2.39 * np.geomspace(1, 1e60, 400):
                lQ = math.log(be * Xi); l = math.ceil(K * Xi * lQ); ell = K ** 3 * be * Xi ** 2 * lQ ** 3; J = math.ceil(9216 * be * l); T = 72 * be * ell
                if crude: c = 2 + math.log(T) / math.log(4)
                else:
                    c = 1
                    while T > J / 2: T *= 864 / 9216; c += 1
                w = max(w, 4 * 18 * l * J * c / ell if crude else 4 * (24 * l + 1 + (16 * l + 1) * (J - 1)) * c / ell)
        return w
    a, b, ctrl = worst(1e7, False), worst(1e8, True), worst(3e6, False)
    note(f"room for the passes, width over ell/4 (must be <= 1): K_1=1e7 {a:.3f}, K_1=1e8 with the cruder bound {b:.3f}. Control K_1=3e6: {ctrl:.2f} (must be > 1)")
    return a <= 1 and b <= 1 and ctrl > 1

def t_chain(rng):
    """Section 19, exact: loop-erased chains of cells, greedy choice of at least 1/25 of the cells at mutual distance >= 3, and disjoint boxes."""
    ok = True; low = 1.; near = False
    for t in range(300):
        n = int(rng.integers(1, 200)); z = [(0, 0)]; st = [(1, 0), (-1, 0), (0, 1), (0, -1)]; p = rng.dirichlet(np.ones(4))
        while len(z) < n:                                                            # loop erasure of a random walk
            s = st[rng.choice(4, p=p)]; y = (z[-1][0] + s[0], z[-1][1] + s[1])
            if y in z: z = z[:z.index(y) + 1]
            else: z.append(y)
        ch = []
        for c in z:
            if all(max(abs(c[0] - e[0]), abs(c[1] - e[1])) >= 3 for e in ch): ch.append(c)
        low = min(low, len(ch) / len(z)); ok &= 25 * len(ch) >= len(z)
        L = int(rng.integers(2, 50)); pts = np.array(ch) * L + rng.integers(0, L, size=(len(ch), 2))
        dd = np.abs(pts[:, None] - pts[None]).max(-1) + 10 ** 9 * np.eye(len(ch), dtype=int); ok &= dd.min() > 2 * L
        pt2 = np.array(z) * L + rng.integers(0, L, size=(len(z), 2)); d2 = np.abs(pt2[:, None] - pt2[None]).max(-1) + 10 ** 9 * np.eye(len(z), dtype=int); near |= d2.min() <= 2 * L
    spiral = [(i, j) for i in range(5) for j in (range(5) if i % 2 == 0 else range(4, -1, -1))]; c0 = (2, 2)              # 25 cells, all excluded by the middle one
    ok &= all(max(abs(a - 2), abs(b - 2)) < 3 for a, b in spiral)
    note(f"300 chains: smallest share of chosen cells {low:.3f} >= 0.04, boxes disjoint. Without the choice some boxes meet (control): {near}")
    return bool(ok and near)

def t_forget(rng):
    """Theorems 1 to 3 on strips: O(3) on 2 x L ladders, the distance between the laws of the central spin for two end boundaries, exact transfer. It must be visible
    next to the ends and be lost far from them, for each kind of ends."""
    zz, w = np.polynomial.legendre.leggauss(8); f = (np.arange(10) + .5) * 2 * np.pi / 10
    S = np.array([[math.sqrt(1 - t * t) * math.cos(a), math.sqrt(1 - t * t) * math.sin(a), t] for t in zz for a in f]); W = np.repeat(w / 20, 10); ok = True
    for be in (1., 2.):
        K = np.exp(be * S @ S.T); Cw = K * np.outer(W, W); res = []
        v = rng.normal(size=(4, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; e = np.array([0, 0, 1.])
        ends = {"free": None, "constant": (e, e, e, e), "opposite": (e, -e, e, -e), "random": tuple(v)}; out = {}
        for nm, z in ends.items():
            o = np.ones(len(S)); a = np.outer(o, o) if z is None else np.outer(np.exp(be * S @ z[0]), np.exp(be * S @ z[1]))
            b = np.outer(o, o) if z is None else np.outer(np.exp(be * S @ z[2]), np.exp(be * S @ z[3])); out[nm] = []
            for L in range(1, 41):
                m = a * b * Cw; out[nm].append(m / m.sum()); a = K @ (a * Cw) @ K; b = K @ (b * Cw) @ K; a /= a.max(); b /= b.max()
        tv = {nm: [.5 * np.abs(out[nm][i] - out["free"][i]).sum() for i in range(40)] for nm in ends if nm != "free"}
        ok &= all(t[0] > .05 and t[19] < t[4] < t[0] and t[39] < t[19] + 1e-13 and t[39] < 1e-4 for t in tv.values())
        note(f"ladder 2 x (2n-1), O(3), beta={be}: distance to the free state on the central pair at n=1, 5, 20, 40: " + ", ".join(f"{nm} " + "/".join(f"{t[i]:.1e}" for i in (0, 4, 19, 39)) for nm, t in tv.items()))
    return bool(ok)

if __name__ == '__main__':
    R = lambda s: np.random.default_rng(s)
    ok = [t_passes(R(11)), t_room(), t_chain(R(12)), t_ring(R(7)), t_explore(R(5))]
    report(1, all(ok), "Theorem 1: recursion of the passes, room for them at K_1 = 1e7 on a grid, chain of cells, ring influence and exploration lemmas are as stated. The theorem rests on proof.md.")
    ok = [t_forget(R(13))]
    report(2, all(ok), "Theorem 2: on O(3) ladders the central law forgets free, constant, opposite and random ends. This is an illustration on ladders. The theorem rests on proof.md.")
    ok = [t_ferro(R(14))]
    report(3, all(ok), "Theorem 3: the density ratio of Lemma 19 is monotone for octant outsides on two-site systems. The theorem rests on proof.md.")
    ok = [t_periodic(), t_ward(R(1))]
    report(4, all(ok), "Theorem 4 with Lemma 17 and Proposition 18: Ward comparison, spectral bound, energy bound and infrared sums hold in the tested cases. The implication rests on proof.md.")
    ok = [t_o3(R(2)), t_o4(R(3)), t_order(R(4)), t_tilt(R(6)), t_twoscale(), t_spheres(), t_blocks(), t_edge(), t_gap(R(8)), t_mc(R(20261230))]
    report(5, all(ok), "Theorems A, B, C: comparison, gap, tilting, two-scale and block lemmas hold on the tested systems. The theorems rest on proof.md.")
    ok = [t_support(R(9)), t_zeros()]
    report(6, all(ok), "Theorems D, E, F: support reduction and constants close, no zeros in the tested discs, and the Ward comparison of claim 4 holds. The theorems rest on proof.md.")
    print("ALL CLAIMS PASS" if all(RESULT.values()) else "SOME CLAIM FAILED"); sys.exit(0 if all(RESULT.values()) else 1)
