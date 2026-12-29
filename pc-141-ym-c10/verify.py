#!/usr/bin/env python3
"""Checks for proof.md. Run: python3 -I verify.py   (numpy, scipy, sympy, mpmath, one core, a few minutes)

What PASS means. The theorems are asymptotic, with constants that are not explicit, so no program can test them as stated.
A line "CLAIM n: PASS" says that every listed ingredient of claim n passed. The claim itself rests on proof.md.
EXACT = integer or rational arithmetic. NUMERIC = floating point test of an identity or inequality on random or full
instances. MC = Monte Carlo consistency test with statistical errors (no part of the proof).
"""
import itertools, math, sys, time
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp
from scipy.special import ive
from scipy.integrate import quad

rng = np.random.default_rng(20261229)
RES = {n: [] for n in range(1, 7)}
ONLY = sys.argv[1] if len(sys.argv) > 1 else 'ABCDEF'   # optional: run only some sections, then no claim is reported as PASS
def rec(claims, kind, name, ok, info=''):
    for c in claims: RES[c].append(bool(ok))
    print('  [%s] %-7s %s  %s' % ('ok' if ok else 'FAILED', kind, name, info), flush=True)
def control(claims, name, wrong_passes, info=''):
    rec(claims, 'CONTROL', 'wrong input is rejected: ' + name, not wrong_passes, info)
H = lambda A: np.conj(np.swapaxes(A, -1, -2))
J = lambda A: (A - H(A)) / 2j
Hr = lambda A: (A + H(A)) / 2
Tr = lambda A: np.trace(A, axis1=-2, axis2=-1)
E4 = [tuple(int(a == b) for b in range(4)) for a in range(4)]
add = lambda x, y, s=1: tuple(a + s * b for a, b in zip(x, y))
com = lambda a, b: a @ b - b @ a
Qc = lambda p: -1j * (com(p[0], p[1]) + com(p[0], p[2]) + com(p[1], p[2]) - com(p[3], p[4]) - com(p[3], p[5]) - com(p[4], p[5]))
def basis(N, traceless=False):
    B = []
    for a in range(N):
        for b in range(a + 1, N):
            m = np.zeros((N, N), complex); m[a, b] = m[b, a] = 2**-.5; B.append(m)
            m = np.zeros((N, N), complex); m[a, b] = -1j * 2**-.5; m[b, a] = 1j * 2**-.5; B.append(m)
    for a in range(1, N):
        B.append(np.diag([1.] * a + [-float(a)] + [0.] * (N - a - 1)).astype(complex) / math.sqrt(a * (a + 1)))
    if not traceless: B.append(np.eye(N, dtype=complex) / math.sqrt(N))
    return B
def expi(A):
    w, v = np.linalg.eigh(A); return (v * np.exp(1j * w)[..., None, :]) @ H(v)
def rherm(N, s=1.): X = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)); return s * (X + H(X)) / 2
def rmat(N): return rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))

# ---------------------------------------------------------------------------------------------------------------
def section_A():
    print('A. Transfer operator lemmas on an exact finite model (links in the quaternion group inside U(2))')
    def finite_model(b, L):
        # spatial graph: vertices 0,1, links A:0->1 (tree), B:0->1, C:1->0, faces A B^*, A C. 8^3 = 512 slice states
        i2 = np.array([[1j, 0], [0, -1j]]); j2 = np.array([[0, 1], [-1, 0]], complex); o = np.eye(2, dtype=complex)
        Q = np.array([s * m for m in (o, i2, j2, i2 @ j2) for s in (1, -1)]); n = 8
        k = np.exp(b * (np.einsum('aij,bij->ab', Q, Q.conj()).real - 2))
        idx = np.array(list(itertools.product(range(n), repeat=3))); A, B, C = (Q[idx[:, m]] for m in range(3))
        V = np.exp(b * (Tr(A @ H(B)).real + Tr(A @ C).real - 4))
        T = np.sqrt(np.outer(V, V)) * k[idx[:, None, 0], idx[None, :, 0]] * k[idx[:, None, 1], idx[None, :, 1]] * k[idx[:, None, 2], idx[None, :, 2]] / 512
        look = {tuple(np.round(q, 6).ravel().tolist()): m for m, q in enumerate(Q)}
        f = lambda M: look[tuple((np.round(M, 6) + 0.).ravel().tolist())]
        mul = np.array([[f(x @ y) for y in Q] for x in Q]); inv = [f(H(x)) for x in Q]
        P = np.zeros((512, 512)); num = idx @ np.array([64, 8, 1])
        for g0 in range(8):
            for g1 in range(8):
                a = mul[mul[g0, idx[:, 0]], inv[g1]]; bb = mul[mul[g0, idx[:, 1]], inv[g1]]; c = mul[mul[g1, idx[:, 2]], inv[g0]]
                P[a * 64 + bb * 8 + c, num] += 1 / 64
        pw = [np.eye(512)]
        for _ in range(L): pw.append(pw[-1] @ T)
        Z = np.trace(P @ pw[L]); return Q, idx, A, B, C, T, P, pw, Z
    worst = dict(comm=0., mgf=-9., conv=-9., one=-9., multi=-9., half=-9.); L = 9
    for b in (.4, 1.5, 4.):
        Q, idx, A, B, C, T, P, pw, Z = finite_model(b, L)
        worst['comm'] = max(worst['comm'], abs(P @ T - T @ P).max())
        W2 = T * (pw[L - 1] @ P).T / Z
        for _ in range(6):
            v = rmat(2) * rng.uniform(.2, 3) * math.sqrt(b) / 2; w = np.einsum('ij,aij->a', v.conj(), B).real
            worst['mgf'] = max(worst['mgf'], math.log((W2 * np.exp(w[:, None] - w[None, :])).sum()) - (abs(v)**2).sum() / (2 * b))
            f = np.einsum('ij,aij->a', rmat(2), A @ H(B) if _ % 2 else B).real
            q = np.array([np.trace(P @ pw[L - s] @ (f[:, None] * pw[s] * f[None, :])) / Z for s in range(L)])
            worst['conv'] = max(worst['conv'], ((q[0] - q[1:]) - np.arange(1, L) * (q[0] - q[1])).max() / abs(q).max(), -(q[:-2] + q[2:] - 2 * q[1:-1]).min() / abs(q).max())
            Bm = rherm(2); Bm /= math.sqrt((abs(Bm)**2).sum()); r = rng.normal(size=(4, 2)); Bz = H(A) @ Bm @ A
            # exponent is b ReTr, so b plays the role of N beta and the scaling sqrt(N)/eps is sqrt(b)
            def odd(a):
                t0 = np.einsum('ij,ajk,bki->ab', Bm, B, B.conj().swapaxes(1, 2)).imag        # Tr(B J(X Y^*)), row X, column Y
                t1 = np.einsum('aij,ajk,bki->ab', Bz, C, C.conj().swapaxes(1, 2)).imag
                Am = -math.sqrt(b) * (a[0] * t0 + a[1] * t1); return (Am - Am.T) / 2, (Am + Am.T) / 2
            OE = [odd(a) for a in r]; K0 = [(W2 * o * o).sum() for o, e in OE]; E2 = [(W2 * e * e).sum() for o, e in OE]
            worst['one'] = max(worst['one'], max(K0[m] - E2[m] - (r[m]**2).sum() for m in range(4)))
            worst['half'] = max(worst['half'], max(K0[m] - E2[m] - .1 * (r[m]**2).sum() for m in range(4)))
            S = [T * o for o, e in OE]; tot = sum(K0)
            for m in range(4):
                for mm in range(m + 1, 4): h = mm - m; tot += 2 * np.trace(S[m] @ pw[h - 1] @ S[mm] @ pw[L - h - 1] @ P) / Z
            worst['multi'] = max(worst['multi'], tot - 3 * sum(K0))
    rec([1, 2, 3, 6], 'NUMERIC', 'projection commutes with transfer operator', worst['comm'] < 1e-12)
    rec([1, 6], 'NUMERIC', 'moment generating bound exp(|v|^2/2b), 18 cases', worst['mgf'] < 1e-10, 'max log excess %.3f' % worst['mgf'])
    rec([2, 3, 6], 'NUMERIC', 'convexity in time, q0-qs <= s(q0-q1), links and two-link products', worst['conv'] < 1e-10, 'max excess %.1e' % worst['conv'])
    rec([2, 3, 6], 'NUMERIC', 'one-step inequality (3.2) for fixed B, 72 rows', worst['one'] < 1e-10, 'max excess %.3f' % worst['one'])
    rec([2, 3, 6], 'NUMERIC', 'four-step inequality with factor 3', worst['multi'] < 1e-10, 'max excess %.3f' % worst['multi'])
    control([2, 3], '(3.2) with |a|^2 replaced by |a|^2/10', worst['half'] < 1e-10, 'excess %.3f' % worst['half'])
    ok = all(9**(2 * N) == (1 + 2 * 4)**(2 * N) for N in range(1, 9)) and Fr(1) - 2 * Fr(1, 4) == Fr(1, 2) and Fr(64, 8) - 4 == Fr(64, 16)
    rec([1, 6], 'EXACT', 'net size, factor 2, and 4 log9 - s^2/8 <= -s^2/16 for s^2 >= 64 log9', ok)
    bmin = 8 * mp.log(9); rec([1], 'NUMERIC', 'tail bound is empty for beta < 8 log 9 = %s' % mp.nstr(bmin, 6), 17.57 < bmin < 17.58)

# ---------------------------------------------------------------------------------------------------------------
def section_B():
    print('B. Exact local identities on random fields (box -3..3 in Z^4)')
    class Field:
        def __init__(s, N, eps, su=False):
            s.N, s.eps, s.su, s.U = N, eps, su, {}
            for x in itertools.product(range(-3, 4), repeat=4):
                for i in range(4):
                    h = rherm(N, eps); s.U[x, i] = expi(h - np.trace(h) / N * np.eye(N) if su else h)
        pi = lambda s, M: M - np.trace(M) / s.N * np.eye(s.N) if s.su else M
        def step(s, x, i, sg): return (s.U[x, i], add(x, E4[i])) if sg > 0 else (H(s.U[add(x, E4[i], -1), i]), add(x, E4[i], -1))
        def g(s, x):
            y = (0,) * 4; M = np.eye(s.N, dtype=complex)
            for i in range(4):
                for _ in range(abs(x[i])): m, y = s.step(y, i, np.sign(x[i])); M = M @ m
            return M
        def used(s, x):
            y = (0,) * 4; u = {}
            for i in range(4):
                for _ in range(abs(x[i])):
                    sg = np.sign(x[i]); u[(y if sg > 0 else add(y, E4[i], -1)), i] = int(sg); y = s.step(y, i, sg)[1]
            return u
        def loop(s, x, i, j):
            M = np.eye(s.N, dtype=complex); y = x
            for d, sg in ((i, 1), (j, 1), (i, -1), (j, -1)): m, y = s.step(y, d, sg); M = M @ m
            return M
        def V(s, x, i, j): g = s.g(x); return g @ s.loop(x, i, j) @ H(g)
        def Phi(s, x, i, j): return s.pi(J(s.V(x, i, j))) / s.eps
        def W(s, x, i): return s.g(x) @ s.U[x, i] @ H(s.g(add(x, E4[i])))
    def strips(x, i):   # ordered list of (face base, i, k, sign) with W_e = prod V^{sign}
        out = []
        for k in range(3, i, -1):
            base = tuple(x[m] if m < k else 0 for m in range(4)); n = abs(x[k]); sg = 1 if x[k] > 0 else -1
            for r in range(n - 1, -1, -1):
                y = tuple(base[m] + (sg * r if m == k else 0) for m in range(4))
                out.append((y, i, k, -1) if sg > 0 else (add(y, E4[k], -1), i, k, 1))
        return out
    err = 0; ratio = []; cellr = []; bianchi = []; nst = 0
    for N in (1, 2, 3, 5):
        F = Field(N, .3)
        for _ in range(60):
            x = tuple(int(v) for v in rng.integers(-2, 3, 4)); i = int(rng.integers(4)); M = np.eye(N, dtype=complex)
            for y, a, k, sg in strips(x, i): v = F.V(y, a, k); M = M @ (v if sg > 0 else H(v))
            err = max(err, abs(M - F.W(x, i)).max()); nst += 1
    rec([2, 3, 4, 6], 'NUMERIC', 'strip formula W_e = ordered product of transported faces, %d edges, N=1,2,3,5' % nst, err < 1e-12, 'max error %.1e' % err)
    nrm = lambda M: math.sqrt((abs(M)**2).sum() / M.shape[0])
    def cube(F, x, c=(0, 1, 2)):
        i, j, k = c; return [F.Phi(x, i, j), F.Phi(add(x, E4[j]), i, k), F.Phi(x, j, k), F.Phi(add(x, E4[i]), j, k), F.Phi(x, i, k), F.Phi(add(x, E4[k]), i, j)]
    for su in (False, True):
        for N in (2, 3):
            st = rng.bit_generator.state; vals = []
            for eps in (.004, .002, .001):
                rng.bit_generator.state = st; F = Field(N, eps, su); x = (1, -2, 2, -1); i = 0
                Wm = F.W(x, i); fo = sum(sg * F.Phi(y, a, k) for y, a, k, sg in strips(x, i)); r1 = nrm(F.pi(J(Wm)) - eps * fo)
                p = cube(F, (0,) * 4); D = p[0] + p[1] + p[2] - p[3] - p[4] - p[5]; r2 = nrm(D - eps / 2 * Qc(p)); r3 = nrm(D)
                vals.append((r1, r2, r3))
            v = np.array(vals); s = np.log2(v[:-1] / v[1:]).min(0); ratio.append(s[0]); cellr.append(s[1]); bianchi.append(np.log2(v[:-1] / v[1:]).max(0)[2])
    rec([2, 3, 6], 'NUMERIC', 'J(W_e) - eps*(strip sum) has order eps^2', min(ratio) > 1.9, 'orders %s' % np.round(ratio, 2))
    rec([2, 3, 4, 6], 'NUMERIC', 'cube identity -(dPhi) = (eps/2)Q + O(eps^2), U(N) and SU(N)', min(cellr) > 1.9, 'orders %s' % np.round(cellr, 2))
    control([4], 'cube identity without the commutator term', min(bianchi) > 1.9, 'orders %s' % np.round(bianchi, 2))
    # exact versions: identities between words in the free group of the links, so they hold for every N and every link field
    def red(w):
        o = []
        for q in w:
            if o and o[-1][0] == q[0] and o[-1][1] == -q[1]: o.pop()
            else: o.append(q)
        return o
    winv = lambda w: [(e, -s) for e, s in reversed(w)]
    def wpath(y, steps):
        w = []
        for i, sg in steps:
            z = y if sg > 0 else add(y, E4[i], -1); w.append(((z, i), sg)); y = add(y, E4[i], sg)
        return w
    wg = lambda x: wpath((0,) * 4, [(i, 1 if x[i] > 0 else -1) for i in range(4) for _ in range(abs(x[i]))])
    wV = lambda y, i, j: wg(y) + wpath(y, [(i, 1), (j, 1), (i, -1), (j, -1)]) + winv(wg(y))
    wW = lambda x, i: wg(x) + [((x, i), 1)] + winv(wg(add(x, E4[i])))
    good = n = 0
    far = [tuple(int(v) for v in rng.integers(-7, 8, 4)) for _ in range(150)]
    for x in list(itertools.product(range(-2, 3), repeat=4)) + far:
        for i in range(4):
            l = max(1, max(map(abs, x))); st = strips(x, i); w = []
            for y, a, k, sg in st: w += wV(y, a, k) if sg > 0 else winv(wV(y, a, k))
            good += red(w) == red(wW(x, i)) and len(st) <= 3 * l and all(max(map(abs, y)) <= l + 1 for y, *_ in st); n += 1
    rec([2, 3, 4, 6], 'EXACT', 'strip formula of Lemma 4 as an identity in the free group of links, %d edges' % n, good == n)
    good = n = 0
    for x in itertools.product(range(-1, 2), repeat=4):
        for i, j, k in itertools.combinations(range(4), 3):
            cj = lambda d, a, b: wW(x, d) + wV(add(x, E4[d]), a, b) + winv(wW(x, d))
            good += red(wV(x, i, j) + cj(j, i, k) + wV(x, j, k)) == red(cj(i, j, k) + wV(x, i, k) + cj(k, i, j)); n += 1
    rec([2, 3, 4, 6], 'EXACT', 'product of three faces in two ways (Lemma 5) in the free group, %d cells' % n, good == n)
    # derivative of the field and of the action, all incident faces
    def flow(F, e, Bm, t):
        x, i = e; u = None
        for y in itertools.product((-2, -1, 0, 1, 2), repeat=4):
            z = F.used(y)
            if (x, i) in z: u = z[x, i]; break
        sg = -1 if u == -1 else 1; a = x if sg > 0 else add(x, E4[i]); ga = F.g(a); old = F.U[e]
        Lm = old if sg > 0 else H(old); Lm = expi(sg * t * H(ga) @ Bm @ ga) @ Lm; F.U[e] = Lm if sg > 0 else H(Lm); return old, sg, a, ga
    def corner(F, q, a, e=None):   # splitting of the standard loop of q at the corner a, where B is inserted
        y, i, j = q
        if a == y and e == (y, j): return F.loop(y, i, j), np.eye(F.N, dtype=complex)   # L_e^* closes the loop
        M = np.eye(F.N, dtype=complex); z = y; P0 = None
        for d, s in ((i, 1), (j, 1), (i, -1), (j, -1)):
            if z == a and P0 is None: P0 = M
            m, z = F.step(z, d, s); M = M @ m
        return P0, H(P0) @ M
    e1 = e2 = e3 = 0; cnt = 0; rev = 0
    for su in (False, True):
        for N in (1, 2, 3):
            if su and N == 1: continue
            F = Field(N, .5, su); beta = F.eps**-2; Bs = basis(N, su)
            for x, i in (((0, 0, 0, 0), 3), ((-1, 0, 0, 0), 0), ((0, -1, 0, 0), 1), ((1, 0, -1, 0), 2), ((1, 1, 0, 1), 0), ((0, 1, -1, 0), 1), ((-1, 1, 1, -1), 3)):
                e = (x, i); faces = [(x, min(i, j), max(i, j), (1 if i < j else -1)) for j in range(4) if j != i] + [(add(x, E4[j], -1), min(i, j), max(i, j), (-1 if i < j else 1)) for j in range(4) if j != i]
                Bm = sum(c * m for c, m in zip(rng.normal(size=len(Bs)), Bs)); h = 1e-5; dat = []
                tests = [f[:3] for f in faces] + [((1, 1, 1, 1), 0, 1), ((-1, 1, -1, 1), 1, 2), ((0, 0, 0, 1), 0, 3)]
                for t in (h, -h):
                    old, sg, a, ga = flow(F, e, Bm, t); dat.append(([F.Phi(*q) for q in tests], sum(Tr(F.loop(*f[:3])).real for f in faces))); F.U[e] = old
                old, sg, a, ga = flow(F, e, Bm, 0.); F.U[e] = old; rev += sg < 0
                De = 0
                for f in faces: P0, Q0 = corner(F, f[:3], a); De = De + f[3] * ga @ F.pi(J(Q0 @ P0)) @ H(ga) / F.eps
                e1 = max(e1, abs((dat[0][1] - dat[1][1]) / (2 * h) + F.eps * Tr(Bm @ De).real))
                dinc = {f[:3]: f[3] for f in faces}
                for q, p, m in zip(tests, *[d[0] for d in dat]):
                    num = (p - m) / (2 * h); gy = F.g(q[0]); th = 0
                    if e in F.used(q[0]): th = th + 1j * sg * com(Bm, F.Phi(*q))
                    if q in dinc: P0, Q0 = corner(F, q, a, e); th = th + dinc[q] / F.eps * F.pi(Hr(gy @ P0 @ H(ga) @ Bm @ ga @ Q0 @ H(gy)))
                    e2 = max(e2, abs(num - th).max()); cnt += 1
    rec([2, 3, 6], 'NUMERIC', 'V_{e,B} S = -eps Tr(B D_e), including reversed tree edges', e1 < 1e-7 and rev > 0, 'max error %.1e, %d reversed' % (e1, rev))
    rec([2, 3, 6], 'NUMERIC', 'derivative of the field (4.9), %d face-edge pairs' % cnt, e2 < 1e-7, 'max error %.1e' % e2)
    e3 = 0; ctrl = 1e9
    for N in (1, 2, 3, 4):
        for su in (False, True):
            if su and N == 1: continue
            Bs = basis(N, su); t = lambda M: np.trace(M) / N; pi = (lambda M: M - np.trace(M) / N * np.eye(N)) if su else (lambda M: M)
            M1, M2, M, X = (rmat(N) for _ in range(4)); P0, Q0 = expi(rherm(N)), expi(rherm(N)); s = float(su)
            l = sum(t(b @ M1 @ pi(Hr(P0 @ b @ Q0)) @ M2) for b in Bs) / N
            r = .5 * (t(M1 @ P0) * t(Q0 @ M2) + t(M1 @ H(Q0)) * t(H(P0) @ M2)) - s / (2 * N * N) * (t(M1 @ P0 @ Q0 @ M2) + t(M1 @ H(Q0) @ H(P0) @ M2)) \
                - s / (2 * N * N) * (t(M1 @ M2 @ Q0 @ P0) - t(M1 @ M2) * t(Q0 @ P0) + t(M1 @ M2 @ H(P0) @ H(Q0)) - t(M1 @ M2) * t(H(P0) @ H(Q0)))
            e3 = max(e3, abs(l - r)); ctrl = min(ctrl, abs(l - 2 * r))
            l = sum(t(b @ M) * t(M1 @ b @ M2) for b in Bs) / N; e3 = max(e3, abs(l - (t(M @ M2 @ M1) - s * t(M) * t(M2 @ M1)) / N**2))
            l = sum(t(b @ M1 @ com(b, X) @ M2) for b in Bs) / N; e3 = max(e3, abs(l - (t(M1) * t(X @ M2) - t(M1 @ X) * t(M2))))
            l = sum(t(b @ M) * t(M1 @ pi(Hr(P0 @ b @ Q0)) @ M2) for b in Bs) / N; A, B_ = Q0 @ P0, H(P0) @ H(Q0)
            r = (t(M @ Q0 @ M2 @ M1 @ P0) + t(M @ H(P0) @ M2 @ M1 @ H(Q0))) - s * t(M) * (t(Q0 @ M2 @ M1 @ P0) + t(H(P0) @ M2 @ M1 @ H(Q0))) \
                - s * t(M1 @ M2) * (t(M @ A) - t(M) * t(A) + t(M @ B_) - t(M) * t(B_)); e3 = max(e3, abs(l - r / (2 * N * N)))
    rec([2, 3, 6], 'NUMERIC', 'colour sums (1.4), (6.2), (6.3), commutators and SU(N) versions, N=1..4', e3 < 1e-11, 'max error %.1e' % e3)
    # the SU(N) forms of (6.2), (6.3) in integer arithmetic: sum_B B x B = sum_ab E_ab x E_ba - (1/N) 1 x 1, all entries Gaussian integers
    T_ = lambda A: A.trace(); good = n = 0; wrong = 0
    for N in (2, 3, 4):
        for _ in range(5):
            M1, M2, M, P0, Q0 = (rng.integers(-2, 3, (N, N)) + 1j * rng.integers(-2, 3, (N, N)) for _ in range(5)); I = np.eye(N)
            L2 = lambda b: P0 @ b @ Q0 + H(Q0) @ b @ H(P0); Lp = lambda b: N * L2(b) - T_(L2(b)) * I
            def total(f):
                s = 0
                for a in range(N):
                    for b in range(N): u = np.zeros((N, N)); u[a, b] = 1; s = s + f(u, u.T)
                return N * s - f(I, I)
            A, B_ = Q0 @ P0, H(P0) @ H(Q0)
            r1 = N**2 * (T_(M1 @ P0) * T_(Q0 @ M2) + T_(M1 @ H(Q0)) * T_(H(P0) @ M2)) - N * (T_(M1 @ P0 @ Q0 @ M2) + T_(M1 @ H(Q0) @ H(P0) @ M2))
            fin = lambda X: -N * (T_(X @ A) + T_(X @ B_)) + T_(X) * (T_(A) + T_(B_))
            r2 = N**2 * (T_(M @ Q0 @ M2 @ M1 @ P0) + T_(M @ H(P0) @ M2 @ M1 @ H(Q0))) - N * T_(M) * (T_(Q0 @ M2 @ M1 @ P0) + T_(H(P0) @ M2 @ M1 @ H(Q0))) + T_(M1 @ M2) * fin(M)
            l1 = total(lambda b, c: T_(b @ M1 @ Lp(c) @ M2)); l2 = total(lambda b, c: T_(b @ M) * T_(M1 @ Lp(c) @ M2))
            good += l1 == r1 + fin(M1 @ M2) and l2 == r2 and max(abs(l1), abs(l2)) < 2**40; wrong += l1 == r1 + fin(M2 @ M1); n += 1
    rec([6], 'EXACT', 'SU(N) forms of (6.2) and (6.3) in integer arithmetic, N=2,3,4, %d cases' % n, good == n)
    control([6], 'SU(N) form of (6.2) with M_2 M_1 in place of M_1 M_2', wrong == n)
    control([3], 'colour sum with a factor 2', ctrl < 1e-6, 'gap %.2f' % ctrl)
    th = np.linspace(-math.pi, math.pi, 20001); s_ = abs(1 - np.exp(1j * th))**2
    rec([2, 6], 'NUMERIC', 'sin^2 = s - s^2/4, and |theta| <= (pi/2)|1-exp(i theta)|', abs(np.sin(th)**2 - s_ + s_**2 / 4).max() < 1e-12 and (abs(th) - math.pi / 2 * np.sqrt(s_)).max() < 1e-12)

# ---------------------------------------------------------------------------------------------------------------
def section_C():
    print('C. Filters, scale pairings and exponents')
    c_ = sp.symbols('c'); lam_ = sp.symbols('lam'); okp = True
    for r in (1, 2, 4, 8):
        q = lambda m: sp.Poly(sp.cancel((1 - sp.chebyshevt(m, c_)) / (1 - c_)) / m**2, c_)
        p1, p2 = q(r)**4, q(2 * r)**4; d = p1 - p2
        okp &= p1.degree() == 4 * r - 4 and p1.eval(1) == 1 and p2.eval(1) == 1 and d.eval(1) == 0 and d.degree() - 1 == 8 * r - 5
    rec([2, 3, 6], 'EXACT', 'P_r, G_r are polynomials of degree 4r-4, 8r-5 with P_r(0)=1 (r=1,2,4,8)', okp)
    Mx = 40; k = 2 * np.pi * np.arange(Mx) / Mx; gk = np.meshgrid(k, k, k, k, indexing='ij', sparse=True); D4 = [np.exp(1j * q) - 1 for q in gk]
    lam = sum(4 * np.sin(q / 2)**2 for q in gk); nz = lam > 1e-14
    def Psym(r):
        x = np.arccos(np.clip(1 - lam / 8, -1, 1)); s = np.sin(x / 2); o = np.ones_like(lam); m = s > 1e-9; o[m] = (np.sin(r * x[m] / 2) / (r * s[m]))**8; return o
    tab = []; Ps = {r: Psym(r) for r in (1, 2, 4, 8)}; l12 = (abs(D4[0])**2 + abs(D4[1])**2) * np.ones_like(lam); tele = 0
    for r in (1, 2, 4):
        G = np.zeros_like(lam); G[nz] = (Ps[r] - Ps[2 * r])[nz] / lam[nz]; p = np.fft.ifftn(Ps[r]).real; dG = np.fft.ifftn(G * D4[0]); dP = np.fft.ifftn(Ps[r] * D4[0])
        tab.append([abs(p).max() * r**4, np.sqrt((p**2).sum()) * r**2, abs(p).sum(), np.sqrt((abs(dP)**2).sum()) * r**3, np.sqrt((abs(dG)**2).sum()) * r, abs(dG).sum() / r]); tele += (l12 * G * (Ps[r] + Ps[2 * r])).mean()
    K12 = np.zeros_like(lam); K12[nz] = l12[nz] / lam[nz]; rest = (K12 * Ps[8]**2).mean()
    rec([2, 3, 6], 'NUMERIC', 'six scaled filter norms of Lemma 6 stay bounded, r=1,2,4', np.max(tab) < 6 and (np.array(tab)[2] < 3 * np.array(tab)[0] + 1).all(), 'r=4: %s' % np.round(tab[2], 3))
    rec([2, 3, 6], 'NUMERIC', 'sum of the scale pairings plus the rest is K(p,p) = 1/2', abs(tele + rest - .5) < 1e-6, '%.7f, rest %.1e' % (tele + rest, rest))
    def ledger(al, th):
        ro = 1 - th / 2; rows = {}
        rows['rho=101/200'] = ro == Fr(101, 200); rows['1/q*'] = th / 2 + (1 - th) / 4 == Fr(199, 400)
        rows['S bound: R^(2+2rho) eps <= 1'] = al * (2 + 2 * ro) <= 1
        rows['odd sum: 1-2theta+rho < 0'] = 1 - 2 * th + ro < 0
        rows['terminal: 4 theta alpha >= 6/5'] = 4 * th * al >= Fr(6, 5); rows['even: 2-alpha(2+rho) >= 6/5'] = 2 - al * (2 + ro) >= Fr(6, 5)
        rows['mixed: 1/alpha + 4theta - 2 >= 4'] = 1 / al + 4 * th - 2 >= 4; rows['L power'] = 4 * th >= Fr(39, 10)
        rows['Hoelder'] = Fr(199, 200) + Fr(4, 1000) <= Fr(1000, 1001) < 1 and 2 * Fr(199, 400) + Fr(1, 1000) < 1
        return rows
    lg = ledger(Fr(61, 200), Fr(99, 100)); rec([2, 3, 5, 6], 'EXACT', 'exponent ledger, %d inequalities' % len(lg), all(lg.values()))
    control([2, 3], 'ledger with R = eps^(-1/3)', all(ledger(Fr(1, 3), Fr(99, 100)).values()))
    control([2, 3], 'ledger with theta = 1/3 (fourth moments only, as for two-point functions)', all(ledger(Fr(61, 200), Fr(1, 3)).values()))

# ---------------------------------------------------------------------------------------------------------------
def section_D():
    global K3, W5, c4, moment
    print('D. The cubic constant')
    t = sp.symbols('t', real=True)
    def edges(q):
        x, i, j = q; return [((x, i), 1), ((add(x, E4[i]), j), 1), ((add(x, E4[j]), i), -1), ((x, j), -1)]
    def Kt(p, q):
        s = 0
        for (e, a), (f, b) in itertools.product(edges(p), edges(q)):
            if e[1] == f[1]: s += a * b * {0: 0, 1: -sp.Rational(1, 8), 2: -t}[sum(abs(u - v) for u, v in zip(e[0], f[0]))]
        return sp.expand(s)
    o4 = (0,) * 4; FC = [(o4, 0, 1), (E4[1], 0, 2), (o4, 1, 2), (E4[0], 1, 2), (o4, 0, 2), (E4[2], 0, 1)]
    ww = [(0, 1, 1), (0, 2, 1), (1, 2, 1), (3, 4, -1), (3, 5, -1), (4, 5, -1)]
    GM = sp.Matrix(6, 6, lambda a, b: Kt(FC[a], FC[b])); print('     K on the six faces, first row:', list(GM[0, :]))
    c0 = sp.expand(sum(s * z * (GM[a, x] * GM[b, y] - GM[b, x] * GM[a, y]) for a, b, s in ww for x, y, z in ww))
    rec([4, 6], 'EXACT', 'c0(t) = %s = 60(t-1/20)^2 + 3/5, and K kills the closed combination' % c0, sp.expand(c0 - 60 * (t - sp.Rational(1, 20))**2 - sp.Rational(3, 5)) == 0 and (GM * sp.Matrix([1, 1, 1, -1, -1, -1])).applyfunc(sp.expand).is_zero_matrix)
    rec([4], 'EXACT', '(3/4)(3/5)/72 > 1/200', Fr(3, 4) * Fr(3, 5) / 72 > Fr(1, 200))
    # t is the integral of e^{-8s} I0(2s)^2 (I0(2s)^2 - I1(2s)^2) over s > 0, with a positive integrand. Tail beyond S: with x = 2s and
    # 1 - cos a >= 2 a^2/pi^2 on [0, pi], e^{-x} I0(x) <= (1/2) sqrt(pi/(2x)) and e^{-x}(I0(x) - I1(x)) <= (pi^(5/2)/8) (2x)^(-3/2),
    # so the integrand is at most 2 (pi/8)^(3/2) (pi^(5/2)/8) 2^(-3/2) x^(-3), and the tail is at most that constant / (16 S^2).
    S_ = 2000.; fi = lambda s: ive(0, 2 * s)**2 * (ive(0, 2 * s)**2 - ive(1, 2 * s)**2); cc = 2 * (math.pi / 8)**1.5 * math.pi**2.5 / 8 * 2**-1.5
    pts = [0., 1., 10., 100., S_]; qq = [quad(fi, a, b, limit=400, epsabs=1e-13) for a, b in zip(pts, pts[1:])]; er = sum(q[1] for q in qq) + 1e-12
    tv = sum(q[0] for q in qq); tlo, thi = tv - er, tv + er + cc / (16 * S_**2); clo, chi = (float(c0.subs(t, v)) for v in (tlo, thi))   # c0 increases for t > 1/20
    xs = np.logspace(-3, 4, 4000); tb = (ive(0, xs) <= .5 * np.sqrt(np.pi / (2 * xs)) * (1 + 1e-12)).all() and (ive(0, xs) - ive(1, xs) <= np.pi**2.5 / 8 * (2 * xs)**-1.5 + 1e-15).all()
    rec([4], 'NUMERIC', 'tail bounds for the Bessel factors on 4000 points, tail beyond s=2000 at most %.1e' % (cc / (16 * S_**2)), tb)
    rec([4], 'NUMERIC', 't in [0.14221, 0.14222], c0 in [1.1102, 1.1103], tail included', .14221 < tlo < thi < .14222 and 1.1102 < clo < chi < 1.1103, 't in [%.8f, %.8f], c0 in [%.7f, %.7f]' % (math.floor(tlo * 1e8) / 1e8, math.ceil(thi * 1e8) / 1e8, math.floor(clo * 1e7) / 1e7, math.ceil(chi * 1e7) / 1e7))
    # Gaussian moments by the recursion (7.2), exact in N, against sampling of Gaussian matrices
    def moment(cyc, K, nu):   # cyc: tuple of tuples of labels, nu = N^-2
        cyc = [c for c in cyc if c]
        if not cyc: return 1.
        if sum(map(len, cyc)) % 2: return 0.
        a, M, Y = cyc[0][0], cyc[0][1:], cyc[1:]
        s = sum(K[a][M[i]] * moment([M[:i], M[i + 1:]] + Y, K, nu) for i in range(len(M)))
        return s + nu * sum(K[a][c[i]] * moment([M + c[i + 1:] + c[:i]] + Y[:m] + Y[m + 1:], K, nu) for m, c in enumerate(Y) for i in range(len(c)))
    def torusK(L, su=False):
        k = 2 * np.pi * np.arange(L) / L; g = np.meshgrid(k, k, k, k, indexing='ij'); D = [np.exp(1j * q) - 1 for q in g]; la = sum(abs(x)**2 for x in D); la[0, 0, 0, 0] = 1
        def Kf(p, q):
            col = lambda f, j: D[f[1]] * (j == f[2]) - D[f[2]] * (j == f[1]); s = sum(col(p, j) * np.conj(col(q, j)) for j in range(4)) * np.ones_like(la) / la; s[0, 0, 0, 0] = 0
            return np.fft.ifftn(s).real[tuple((a - b) % L for a, b in zip(p[0], q[0]))]
        return Kf
    Kf = torusK(4); fs = [(o4, 0, 1), (o4, 0, 2), (o4, 1, 2)]; K3 = np.array([[Kf(a, b) for b in fs] for a in fs]); LT = np.linalg.cholesky(K3)
    W5 = {'ffff': [(0, 0, 0, 0)], 'fgfg': [(0, 1, 0, 1)], 'fghf': [(0, 1, 2, 0)], 'fg|fg': [(0, 1), (0, 1)], 'ffgg': [(0, 0, 1, 1)]}
    dev = 0
    for N in (2, 3):
        n = 60000; X = rng.normal(size=(3, n, N, N)) + 1j * rng.normal(size=(3, n, N, N)); X = (X + H(X)) / 2 / math.sqrt(N); Y = np.einsum('ab,bnij->anij', LT, X)
        for w in W5.values():
            v = 1
            for cy in w:
                M = Y[cy[0]]
                for a in cy[1:]: M = M @ Y[a]
                v = v * Tr(M) / N
            dev = max(dev, abs(v.real.mean() - moment(w, K3, N**-2.)) / (v.real.std() / n**.5))
    rec([3, 4], 'MC', 'recursion (7.2) against sampled Gaussian matrices, 10 words', dev < 4.5, 'largest deviation %.1f sigma' % dev)
    Kc = np.array([[Kf(a, b) for b in FC] for a in FC]); wc = lambda nu: -.5 * sum(s * z * (moment([(a, b, x, y)], Kc, nu) - moment([(a, b, y, x)], Kc, nu) - moment([(b, a, x, y)], Kc, nu) + moment([(b, a, y, x)], Kc, nu)) for a, b, s in ww for x, y, z in ww)
    c4 = wc(0.); rec([4], 'NUMERIC', '(1/2) E tr Q^2 = (1-N^-2) c0 from (7.2), torus L=4', all(abs(wc(N**-2.) - (1 - N**-2.) * c4) < 1e-12 for N in (1, 2, 3, 7)), 'c0(L=4) = %.5f' % c4)

# ---------------------------------------------------------------------------------------------------------------
def section_E():
    print('E. Free energy constants')
    mp.mp.dps = 30
    Il = mp.quad(lambda s: (mp.exp(-s) - (mp.exp(-2 * s) * mp.besseli(0, 2 * s))**4) / s, [0, .5, 1, 2, 4, 8, 16, 32, 64]) + mp.quad(lambda s: -(mp.exp(-2 * s) * mp.besseli(0, 2 * s))**4 / s, [64, 256, 2048, mp.inf])
    rec([5], 'NUMERIC', 'int log lambda in [1.99970, 1.99971], limit of kappa_N in [-4.24971, -4.24970]', 1.99970 < Il < 1.99971 and -4.24971 < -2.25 - Il < -4.24970, mp.nstr(Il, 9))
    lk = lambda N: 3 * (mp.fsum(mp.loggamma(j + 1) for j in range(1, N)) - mp.mpf(N) / 2 * mp.log(2 * mp.pi)) / N**2 - 1.5 * mp.log(N) - Il
    kv = {N: lk(N) for N in (1, 2, 3, 4, 8, 16, 64, 256, 1024)}; kinf = -mp.mpf(9) / 4 - Il
    print('     kappa_N:', ', '.join('%d: %s' % (N, mp.nstr(v, 7)) for N, v in kv.items()), ' limit', mp.nstr(kinf, 7))
    rec([5], 'NUMERIC', '|kappa_N - kappa_inf| N^2/log(2N) <= 3/4 for N up to 1024', all(abs(v - kinf) * N**2 / mp.log(2 * N) <= .75 for N, v in kv.items()))
    control([5], 'kappa_inf with -2 in place of -9/4', abs(kv[1024] + 2 + Il) * 1024**2 / mp.log(2048) <= .75)
    # group integral of one face: normalisation prod j!/(2 pi)^{N/2} (N beta)^{-N^2/2}, by the Toeplitz determinant of Bessel functions
    mp.mp.dps = 60; dd = []
    for N in (1, 2, 3, 4):
        for be in (200, 400):
            x = mp.mpf(N) * be; Dt = mp.det(mp.matrix(N, N, ) + mp.matrix([[mp.besseli(abs(a - b), x) for b in range(N)] for a in range(N)])); lz = mp.log(Dt) - N * x
            dd.append(abs(lz - (mp.fsum(mp.loggamma(j + 1) for j in range(1, N)) - mp.mpf(N) / 2 * mp.log(2 * mp.pi) - mp.mpf(N * N) / 2 * mp.log(x))) * be / N**2)
    rec([5], 'NUMERIC', 'Haar normalisation prod j!/(2pi)^(N/2) from one-face integrals, N=1..4', max(dd) < .5, 'beta*error/N^2 <= %s' % mp.nstr(max(dd), 3)); mp.mp.dps = 15

# ---------------------------------------------------------------------------------------------------------------
def section_F():
    print('F. Monte Carlo on 4^4 (consistency only). Gaussian values are those of the 4^4 torus without the zero mode')
    def hmc(N, beta, su, ntraj, seed, L=4):
        r = np.random.default_rng(seed); eps = beta**-.5; I = np.eye(N); tr = lambda A: Tr(A) / N
        sh = lambda A, m: np.roll(A, -1, axis=m); bk = lambda A, m: np.roll(A, 1, axis=m); pr = (lambda A: A - tr(A)[..., None, None] * I) if su else (lambda A: A)
        U = np.broadcast_to(np.eye(N, dtype=complex), (4, L, L, L, L, N, N)).copy()
        pl = lambda U, m, n: U[m] @ sh(U[n], m) @ H(sh(U[m], n)) @ H(U[n])
        act = lambda U: -N * beta * N * sum(tr(pl(U, m, n)).real.sum() for m in range(4) for n in range(m))
        def force(U):
            o = np.empty_like(U)
            for m in range(4):
                s = 0
                for n in range(4):
                    if n != m: s = s + sh(U[n], m) @ H(sh(U[m], n)) @ H(U[n]) + bk(H(sh(U[n], m)) @ H(U[m]) @ U[n], n)
                o[m] = -N * beta * pr(J(U[m] @ s))
            return o
        rows = []; acc = 0
        for it in range(ntraj):
            X = r.normal(size=U.shape) + 1j * r.normal(size=U.shape); P = pr((X + H(X)) / 2); old = U; h0 = .5 * (abs(P)**2).sum() + act(U)
            dt = .115 / math.sqrt(N * beta) * r.uniform(.6, 1.4); P = P + dt / 2 * force(U)
            for i in range(10): U = expi(dt * P) @ U; P = P + (dt if i < 9 else dt / 2) * force(U)
            if it > 10 and math.log(r.uniform()) > h0 - .5 * (abs(P)**2).sum() - act(U): U = old
            else: acc += 1
            if it < 50: continue
            up = {(m, n): pl(U, m, n) for m in range(4) for n in range(m + 1, 4)}; F = {q: pr(J(v)) / eps for q, v in up.items()}; T_ = lambda a, m: U[m] @ sh(a, m) @ H(U[m]); cub = []
            for i, j, k in itertools.combinations(range(4), 3):
                p = [F[i, j], T_(F[i, k], j), F[j, k], T_(F[j, k], i), F[i, k], T_(F[i, j], k)]; cub.append(tr((p[0] + p[1] + p[2] - p[3] - p[4] - p[5]) @ Qc(p)).real.mean() / eps)
            x = beta * (1 - np.array([tr(v).real for v in up.values()])); f, g, h = F[0, 1], F[0, 2], F[1, 2]; fg = f @ g
            rows.append([x.mean(), (x**2).mean(), np.mean(cub), tr(f @ f @ f @ f).real.mean(), tr(fg @ fg).real.mean(), tr(fg @ h @ f).real.mean(), (tr(fg)**2).real.mean(), tr(f @ f @ g @ g).real.mean()])
        B = np.array([b.mean(0) for b in np.array_split(np.array(rows), 12)]); return B.mean(0), B.std(0, ddof=1) / 12**.5, acc / ntraj
    runs = [(1, 40., False, 1500), (2, 40., False, 1300), (3, 40., False, 800), (3, 40., True, 700)]
    for sd, (N, be, su, nt) in enumerate(runs):
        t0 = time.time(); m, e, ac = hmc(N, be, su, nt, 100 + sd); nu = N**-2.; cl = [6] if su else [2]; g = 1 - nu if su else 1.
        a = K3[0, 0]; z = lambda i, v, al: abs(m[i] - v) < 4 * e[i] + al / be     # al/be: allowance for the O(1/beta) corrections, a test setting, not a bound
        nm = '%s(%d) beta=%g' % ('SU' if su else 'U', N, be)
        rec(cl, 'MC', nm + ' beta(1-u) against %.4f' % (a / 2 * g), z(0, a / 2 * g, .1), '%.4f(%.4f) acc %.2f %.0fs' % (m[0], e[0], ac, time.time() - t0))
        rec([6] if su else [4], 'MC', nm + ' cubic cell moment / eps against (1-N^-2)c0 = %.4f' % ((1 - nu) * c4), z(2, (1 - nu) * c4, 1.), '%.4f(%.4f)' % (m[2], e[2]))
        if N == 2: control([4], 'cubic moment against c0 without 1-N^-2', z(2, c4, 1.))
        if su: continue
        v2 = N * N * (m[1] - m[0]**2); rec([3], 'MC', nm + ' N^2 beta^2 Var(Re tr U_p) against %.4f' % (a * a / 2), abs(v2 - a * a / 2) < .004, '%.4f' % v2)
        pred = [moment(w, K3, nu) for w in W5.values()]; al = [2., 2., 1., 1., 1.]
        rec([3], 'MC', nm + ' words ' + ','.join(W5), all(z(3 + i, p, al[i]) for i, p in enumerate(pred)), ' '.join('%.3f/%.3f' % (m[3 + i], p) for i, p in enumerate(pred)))

# ---------------------------------------------------------------------------------------------------------------
if 'F' in ONLY and 'D' not in ONLY: ONLY = 'D' + ONLY   # section F uses the Gaussian values of D
for n in 'ABCDEF':
    if n in ONLY: rng = np.random.default_rng(20261229 + ord(n)); globals()['section_' + n]()
print()
names = {1: 'operator norm tail', 2: 'plaquette and fixed loops, error L^-4 + beta^-3/5, uniform in N', 3: 'all joint moments, error L^-3.9 + beta^-1/2 (odd) or beta^-3/5 (even), uniform in N',
         4: 'rate beta^-1/2 attained by three-letter words, c0 = 60t^2-6t+3/4 >= 3/5', 5: 'free energy with error beta^-3/5, uniform in N', 6: 'SU(N) version'}
for c in range(1, 7): print('CLAIM %d: %s  %s (%d of %d ingredient tests, theorem proved in proof.md)' % (c, 'NOT RUN IN FULL' if ONLY != 'ABCDEF' else 'PASS' if RES[c] and all(RES[c]) else 'FAIL', names[c], sum(RES[c]), len(RES[c])))
sys.exit(0 if ONLY == 'ABCDEF' and all(RES[c] and all(RES[c]) for c in RES) else 1)
