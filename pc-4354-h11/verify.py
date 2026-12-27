#!/usr/bin/env python3
"""Checker for PC-4354, block H11: Hubbard model, 8x8 sites with open edges, t=1, U=8, 28 electrons of each spin, T=0.
Usage:  python3 -I verify.py                                      all claims (one core, under 10 minutes)
        python3 -I verify.py remeasure STATE SECONDS SEED OUT     longer independent measurement of a stored state
        python3 -I verify.py rounding FIRST STEP                  high-precision check of the stored F5 configurations FIRST, FIRST+STEP, ...
This file needs numpy and mpmath. Every random run has a fixed seed and a fixed number of sweeps, so the output is the same on every run
on one machine. Times go to stderr. It shares no code with the C++ sampler in src/fast.cpp that produced the data."""
import os, sys
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_k] = "1"
import time, hashlib
from fractions import Fraction
import mpmath as mp
import numpy as np, itertools, math
def lattice(Lx, Ly):
    b = []
    for y in range(Ly):
        for x in range(Lx):
            i = x + Lx*y
            if x+1 < Lx: b.append((i, i+1))
            if y+1 < Ly: b.append((i, i+Lx))
    return b
class State:
    """Parameters -> matrices. Layer order: |psi> = W_n V_n ... W_1 V_1 |P>, V = exp(-sum g_i n_iu n_id), W = exp(-K)."""
    def __init__(s, text):
        t = text.split(); s.Lx, s.Ly, s.Ne = map(int, t[:3]); s.U = float(t[3]); s.n = int(t[4])
        s.N = s.Lx*s.Ly; s.bonds = lattice(s.Lx, s.Ly); nb = len(s.bonds); B = nb+3*s.N
        p = np.array(t[5:], float); assert p.size == (s.n+1)*B; p = p.reshape(s.n+1, B)
        s.H1 = np.zeros((s.N, s.N))
        for i, j in s.bonds: s.H1[i, j] = s.H1[j, i] = -1
        def K(q, sp):
            k = np.zeros((s.N, s.N))
            for (i, j), v in zip(s.bonds, q[:nb]): k[i, j] = k[j, i] = -v
            return k + np.diag(q[nb:nb+s.N] + sp*q[nb+s.N:nb+2*s.N])
        s.P = []; s.KT = [K(p[0], 1), K(p[0], -1)]; s.W = [[], []]; s.KM = [[], []]
        for f, sp in enumerate((1, -1)):
            e, v = np.linalg.eigh(K(p[0], sp)); s.P.append(v[:, :s.Ne])
            for l in range(1, s.n+1):
                k = K(p[l], sp); e, v = np.linalg.eigh(k); s.W[f].append((v*np.exp(-e)) @ v.T); s.KM[f].append(k)
        s.g = p[1:, nb+2*s.N:]; assert (s.g > 0).all(); s.a = np.arccosh(np.exp(s.g/2))
def fock_energy(s):
    """Exact energy of the state in the full many-body space of a small lattice. No auxiliary fields, no determinant formulas for overlaps."""
    occ = list(itertools.combinations(range(s.N), s.Ne)); D = len(occ)
    minors = lambda A: np.array([[np.linalg.det(A[np.ix_(a, b)]) for b in occ] for a in occ])
    n = np.zeros((D, s.N)); 
    for k, a in enumerate(occ): n[k, list(a)] = 1
    psi = np.outer(*[np.array([np.linalg.det(s.P[f][list(a), :]) for a in occ]) for f in (0, 1)])
    for l in range(s.n):
        psi = psi*np.exp(-np.einsum('i,ai,bi->ab', s.g[l], n, n)); psi = minors(s.W[0][l]) @ psi @ minors(s.W[1][l]).T
    # hopping in the many-body space, with fermion signs
    index = {a: k for k, a in enumerate(occ)}; T = np.zeros((D, D))
    for k, a in enumerate(occ):
        for i, j in s.bonds:
            for p, q in ((i, j), (j, i)):          # c+_p c_q
                if q in a and p not in a:
                    b = list(a); sg = (-1)**b.index(q); b.remove(q); b2 = sorted(b+[p]); sg *= (-1)**b2.index(p); T[index[tuple(b2)], k] -= sg
    Hp = T @ psi + psi @ T.T + s.U*(n @ n.T)*psi
    return float((psi*Hp).sum()/(psi*psi).sum())
class Walkers:
    """Batch of independent field configurations. Slices 0..2n-1: ket layers 1..n, then bra layers n..1."""
    def __init__(w, s, nw, seed, fields=None):
        w.s, w.nw, w.T = s, nw, 2*s.n; w.rng = np.random.default_rng(seed)
        w.lay = [l if l < s.n else 2*s.n-1-l for l in range(w.T)]
        w.x = (w.rng.integers(0, 2, (w.T, nw, s.N))*2-1).astype(float) if fields is None else fields
        w.hop = [[None]*w.T for _ in (0, 1)]
        for f in (0, 1):
            for l in range(w.T-1): w.hop[f][l] = s.W[f][s.n-1] @ s.W[f][s.n-1] if l == s.n-1 else s.W[f][l if l < s.n else 2*s.n-2-l]
        one = lambda f: np.broadcast_to(s.P[f], (nw,)+s.P[f].shape).copy()
        w.R = [[one(f) for _ in range(w.T)] for f in (0, 1)]; w.L = [[one(f) for _ in range(w.T)] for f in (0, 1)]
        for l in range(w.T-1, 0, -1): w.down(l)
    def v(w, f, l): k = w.lay[l]; return np.exp((1-2*f)*w.s.a[k]*w.x[l]-w.s.g[k]/2)[:, :, None]
    def down(w, l):
        for f in (0, 1): w.L[f][l-1] = w.hop[f][l-1] @ (w.v(f, l)*w.L[f][l])
    def up(w, l):
        for f in (0, 1): w.R[f][l+1] = w.hop[f][l] @ (w.v(f, l)*w.R[f][l])
    @staticmethod
    def green(R, L): S = np.swapaxes(L, 1, 2) @ R; sg, lg = np.linalg.slogdet(S); return (R @ np.linalg.solve(S, np.swapaxes(L, 1, 2))), sg, lg
    def update(w, l):
        s = w.s; G = [w.green(w.v(f, l)*w.R[f][l], w.L[f][l])[0] for f in (0, 1)]; a = s.a[w.lay[l]]; tmp = np.empty_like(G[0])
        for i in range(s.N):
            r = []; D = []
            for f in (0, 1): d = np.exp(-2*(1-2*f)*a[i]*w.x[l][:, i])-1; D.append(d); r.append(1+d*G[f][:, i, i])
            p = np.abs(r[0]*r[1]); acc = w.rng.random(w.nw)*(1+p) < p; w.x[l][acc, i] *= -1
            for f in (0, 1):
                c = -G[f][:, :, i]; c[:, i] += 1; c = c*np.where(acc, D[f]/np.where(acc, r[f], 1), 0)[:, None]
                np.multiply(c[:, :, None], G[f][:, i, :][:, None, :], out=tmp); G[f] += tmp
    def middle(w):
        s = w.s; n = s.n; E = 0; sg = 1; lg = 0; d = []
        for f in (0, 1):
            Wn = s.W[f][n-1]; G, a, b = w.green(Wn @ (w.v(f, n-1)*w.R[f][n-1]), Wn @ (w.v(f, n)*w.L[f][n])); sg = sg*a; lg = lg+b
            E = E+np.einsum('ij,wij->w', s.H1, G); d.append(np.einsum('wii->wi', G))
        return sg, lg, E+s.U*(d[0]*d[1]).sum(1)
    def sweep(w, meas=True):
        out = []; n = w.s.n
        for l in range(w.T):
            w.update(l)
            if l == n-1 and meas: out.append(w.middle())
            if l < w.T-1: w.up(l)
        for l in range(w.T-1, -1, -1):
            w.update(l)
            if l == n and meas: out.append(w.middle())
            if l > 0: w.down(l)
        return out
def enumerate_energy(s):
    """Sum over all auxiliary fields with the determinant formulas (the identity that the sampler relies on)."""
    nb = 2*s.n*s.N; num = den = 0
    for start in range(0, 1 << nb, 4096):
        c = np.arange(start, min(start+4096, 1 << nb)); x = (((c[:, None] >> np.arange(nb)) & 1)*2.-1).reshape(len(c), 2*s.n, s.N).transpose(1, 0, 2)
        w = Walkers(s, len(c), 0, x.copy())
        for l in range(w.T-1): w.up(l)
        sg, lg, e = w.middle(); q = sg*np.exp(lg); num += (q*e).sum(); den += q.sum()
    return num/den

HERE = os.path.dirname(os.path.abspath(__file__))
def ratio(rows):
    """rows: (den, num) per block. Ratio of sums with a delete-one jackknife error."""
    a = np.asarray(rows, float); S = a.sum(0); j = (S[1]-a[:, 1])/(S[0]-a[:, 0]); n = len(a)
    return S[1]/S[0], math.sqrt((n-1)/n*((j-j.mean())**2).sum())
def remeasure(s, seed, sweeps=None, seconds=None, nw=20, therm=40, out=None):
    """Independent measurement. Stops after a number of sweeps (reproducible) or of seconds. Returns blocks of (sum sign, sum sign*e), 5 sweeps per block."""
    w = Walkers(s, nw, seed); [w.sweep(False) for _ in range(therm)]; t0 = time.time(); B = []; cur = []; n = 0
    while (n < sweeps if sweeps else time.time()-t0 < seconds):
        o = w.sweep(); n += 1; cur.append([sum(q[0].sum() for q in o)/len(o)/nw, sum((q[0]*q[2]).sum() for q in o)/len(o)/nw/s.N])
        if len(cur) == 5:
            B.append(np.mean(cur, 0)); cur = []
            if out: open(out, 'a').write('%.10g %.10g\n' % tuple(B[-1]))
    return np.array(B)
# ---------------------------------------------------------------- small-lattice tools for claims 1 and 4
def make_state(Lx, Ly, Ne, U, dts, m=0., rho=0., seed=None):
    """Symmetric Trotter layers on a mean-field determinant. With a seed every parameter gets a random change (generic state)."""
    N = Lx*Ly; b = lattice(Lx, Ly); st = np.array([(-1)**(i % Lx+i//Lx) for i in range(N)]); rows = [np.r_[np.ones(len(b)), np.zeros(N), m*st, np.zeros(N)]]
    for l, d in enumerate(dts):
        h = (d+dts[l+1])/2 if l+1 < len(dts) else d/2; rows.append(np.r_[h*np.ones(len(b)), rho*np.ones(N), 0*st, U*d*np.ones(N)])
    p = np.array(rows)
    if seed is not None:
        r = np.random.default_rng(seed); p[:, :-N] += .1*r.normal(size=p[:, :-N].shape); p[1:, -N:] *= r.uniform(.6, 1.4, size=p[1:, -N:].shape)
    return State('%d %d %d %g %d\n' % (Lx, Ly, Ne, U, len(dts))+' '.join('%.17g' % x for x in p.ravel()))
def many_body(Lx, Ly, Ne, U):
    """Full Hamiltonian on psi(a, b): hopping matrix T in the space of Ne electrons of one spin, on-site term D."""
    N = Lx*Ly; occ = list(itertools.combinations(range(N), Ne)); index = {a: k for k, a in enumerate(occ)}; n = np.zeros((len(occ), N)); T = np.zeros((len(occ),)*2)
    for k, a in enumerate(occ):
        n[k, list(a)] = 1
        for i, j in lattice(Lx, Ly):
            for p, q in ((i, j), (j, i)):
                if q in a and p not in a:
                    b = list(a); sg = (-1)**b.index(q); b.remove(q); b = sorted(b+[p]); T[index[tuple(b)], k] -= sg*(-1)**b.index(p)
    return occ, T, n @ n.T
def ground(T, D, U, seed=1, steps=140):
    """Lowest eigenvalue by Lanczos with full reorthogonalisation. Any Lanczos value is an upper bound to E0, and it is converged here."""
    v = np.random.default_rng(seed).normal(size=D.shape); v /= np.linalg.norm(v); V = [v.ravel()]; al = []; be = []; old = 0
    for k in range(steps):
        p = V[-1].reshape(D.shape); w = (T @ p+p @ T.T+U*D*p).ravel(); al.append(w @ V[-1])
        Q = np.array(V)
        for _ in (0, 1): w = w-Q.T @ (Q @ w)
        e = np.linalg.eigvalsh(np.diag(al)+np.diag(be, 1)+np.diag(be, -1))[0]
        if k > 20 and abs(e-old) < 1e-10: break
        old = e; be.append(np.linalg.norm(w)); V.append(w/be[-1])
    return e
TAILS = {1: [.04, .03, .02], 2: [.06, .05, .04, .03], 3: [.08, .07, .055, .045, .03], 4: [.1, .085, .07, .055, .04, .03],
         5: [.1, .095, .085, .075, .06, .05, .035]}
def tail_ratios(Lx, Ly, Ne, ms, U=8.):
    """Small-lattice states with the same tails 1 and 5 after six steps of .12. Exact energies per site, exact E0, and the ratio
    (E(tail 5) - E0) / (E(tail 1) - E(tail 5)): what is still missing divided by what the longer tail has gained."""
    occ, T, D = many_body(Lx, Ly, Ne, U); e, v = np.linalg.eigh(T); N = Lx*Ly; E0 = ground(T, D, U)/N; out = []
    for m in ms:
        s = make_state(Lx, Ly, Ne, U, [.1], m); p0 = np.outer(*[np.array([np.linalg.det(s.P[f][list(a), :]) for a in occ]) for f in (0, 1)]); r = []
        for k in (1, 5):
            dts = [.12]*6+TAILS[k]; p = p0.copy()
            for l, d in enumerate(dts):
                h = (d+dts[l+1])/2 if l+1 < len(dts) else d/2; x = np.exp(-h*(e-e[0])); p = p*np.exp(-U*d*D); p = v @ ((v.T @ p @ v)*np.outer(x, x)) @ v.T; p /= np.linalg.norm(p)
            r.append(float((p*(T @ p+p @ T.T+U*D*p)).sum())/N)
        out.append((m, r[0], r[1], (r[1]-E0)/(r[0]-r[1])))
    return E0, out
# ---------------------------------------------------------------- high precision, fixed point integers with 200 binary digits (60 decimal digits)
FB = 200; ONE = 1 << FB
fx = np.vectorize(lambda x: int(Fraction(float(x))*ONE), otypes=[object])
def mul(A, B): return np.dot(A, B) >> FB
def hp_solve(S, X):
    """Gauss elimination with row pivoting. Returns S^-1 X and the sign of det S."""
    n = len(S); M = np.concatenate([S, X], 1); sg = 1
    for c in range(n):
        p = c+int(np.argmax([abs(v) for v in M[c:, c]]))
        if p != c: M[[c, p]] = M[[p, c]]; sg = -sg
        if M[c, c] < 0: sg = -sg
        M[c] = (M[c] << FB)//M[c, c]
        for r in range(n):
            if r != c and M[r, c] != 0: M[r] = M[r]-((M[r, c]*M[c]) >> FB)
    return M[:, n:], sg
class HP:
    """The stored state in high precision. Fields as in the C++ dump, energies with the plain estimator of Lemma 4."""
    def __init__(h, s):
        h.s = s; N = s.N; h.P = []; h.W = [[], []]
        for f in (0, 1):
            K0 = s.KT[f]; K = fx(K0); e, v = np.linalg.eigh(K0); Y = fx(v[:, :s.Ne]); C = fx(v[:, s.Ne:])
            for _ in range(4):                      # Newton steps for the invariant subspace, about 15 digits each
                KY = mul(K, Y); R = mul(C.T, KY)-mul(mul(C.T, Y), hp_solve(mul(Y.T, Y), mul(Y.T, KY))[0]); q = fx(1/(e[:s.Ne][None, :]-e[s.Ne:][:, None])); Y = Y+mul(C, (R*q) >> FB)
            h.P.append(Y)
            res = KY-mul(Y, hp_solve(mul(Y.T, Y), mul(Y.T, KY))[0]); h.res = max(getattr(h, 'res', 0), max(abs(x) for x in res.ravel())/ONE)
            for k in s.KM[f]:                       # exp(-K): Taylor series of exp(-K/32), then five squarings
                A = -fx(k)//32; E = np.array([[ONE*(i == j) for j in range(N)] for i in range(N)], dtype=object); T = E.copy()
                for m in range(1, 60):
                    T = mul(T, A)//m; E = E+T
                    if max(abs(x) for x in T.ravel()) < 4: break
                for _ in range(5): E = mul(E, E)
                h.W[f].append(E)
        mp.mp.prec = FB+40; h.v = {}
        for l in range(s.n):
            for i in range(N):
                g = mp.mpf(float(s.g[l, i])); a = mp.acosh(mp.exp(g/2)); h.v[l, i] = [int(mp.exp(z*a-g/2)*ONE) for z in (-1, 1)]
    def energy(h, x):
        """x: array (2n, N) of +-1. Returns sign and total local energy."""
        s = h.s; sg = 1; G = []
        for f in (0, 1):
            side = []
            for bra in (0, 1):
                Y = h.P[f]
                for l in range(s.n):
                    z = x[2*s.n-1-l if bra else l]*(1-2*f); d = np.array([h.v[l, i][int(z[i] > 0)] for i in range(s.N)], dtype=object); Y = mul(h.W[f][l], (d[:, None]*Y) >> FB)
                side.append(Y)
            R, L = side; X, q = hp_solve(mul(L.T, R), L.T); sg *= q; G.append(mul(R, X))
        e = sum(-(G[f][i, j]+G[f][j, i]) for f in (0, 1) for i, j in s.bonds)+int(s.U)*sum((G[0][i, i]*G[1][i, i]) >> FB for i in range(s.N))
        return sg, float(Fraction(e, ONE))
def float_energy(s, x):
    w = Walkers(s, 1, 0, x[:, None, :].astype(float))
    for l in range(w.T-1): w.up(l)
    sg, lg, e = w.middle(); return int(sg[0]), float(e[0])
def rounding(first, step):
    """Stored F5 configurations: C++ sign and local energy (from its updated matrices) against 60-digit arithmetic and plain float64."""
    s = load(5); h = HP(s); L = open(os.path.join(HERE, 'runs', 'F5_configs.txt')).read().split('\n')[:-1]; out = []
    for j in range(first, len(L), step):
        a, b, c = L[j].split(); x = np.array([int(z) for z in bin(int(c, 16))[2:].zfill(2*s.n*64)]).reshape(2*s.n, 64)*2-1
        q, e = h.energy(x); qf, ef = float_energy(s, x); out.append((j, int(a) == q and qf == q, e/64, (float(b)-e)/64, (ef-e)/64))
    return out, h.res
# ---------------------------------------------------------------- production data
def production(k):
    """All rows of state k: (file, walker) -> list of (den, num). Columns: walker bin count den num docc sign 0 num2 max seconds."""
    W = {}; rows = 0
    for ph in 'ABC':
        f = os.path.join(HERE, 'runs', '%s_F%d.txt' % (ph, k))
        if not os.path.exists(f): continue
        for line in open(f):
            q = line.split()
            if len(q) == 11: W.setdefault((ph, int(q[0])), []).append((float(q[3]), float(q[4])/64, float(q[2]), float(q[6]))); rows += 1
    return W, rows
def summary(k):
    W, rows = production(k); bins = np.array([r for w in W.values() for r in w]); E, s1 = ratio(bins[:, :2])
    # second error: blocks of 10 consecutive rows of the same walker
    bl = [np.sum(w[i:i+10], 0)[:2] for w in W.values() for i in range(0, len(w)-9, 10)]; s2 = ratio(bl)[1]
    # third error: delete-one jackknife over the independent walkers
    wk = np.array([np.sum(w, 0)[:2] for w in W.values()]); s3 = ratio(wk)[1]
    return dict(E=E, err=max(s1, s2, s3), s1=s1, s2=s2, s3=s3, sign=bins[:, 3].sum()/bins[:, 2].sum(), rows=rows, walkers=len(W), samples=bins[:, 2].sum())
# ---------------------------------------------------------------- the claims
SHA = {1: '6b04924045528b56', 2: '1e467eb36005e5b7', 3: '50034bab8880bd3d', 4: '6aa4d6cac35d73c8', 5: '14b4c4b2f47587a2'}
def load(k):
    t = open(os.path.join(HERE, 'states', 'F%d.par' % k), 'rb').read(); assert hashlib.sha256(t).hexdigest().startswith(SHA[k]), 'state file changed'; return State(t.decode())
ok = {}
def claim(n, good, text): ok[n] = bool(good); print('CLAIM %d: %s  %s' % (n, 'PASS' if good else 'FAIL', text), flush=True)
def main():
    t0 = time.time(); tick = lambda: print('   [%.0f s]' % (time.time()-t0), file=sys.stderr, flush=True)
    print('Claim 1. The auxiliary-field formula gives the exact energy of the stored state (no time-step error).')
    worst = 0
    for a in ((2, 2, 1, 8., [.15, .05], .3, 0, 5), (2, 2, 2, 8., [.15, .05], .3, 0, 6), (2, 3, 2, 8., [.1], .3, 0, 7), (5, 1, 2, 8., [.1], .3, 0, 8), (2, 3, 3, 8., [.1], .3, 0, 9)):
        s = make_state(*a); x = fock_energy(s); y = enumerate_energy(s); occ, T, D = many_body(*a[:3], 8.); H = np.kron(T, np.eye(len(T)))+np.kron(np.eye(len(T)), T)+8*np.diag(D.ravel()); e0 = np.linalg.eigvalsh(H)[0]
        worst = max(worst, abs(x-y)); good = x >= e0-1e-10; worst = worst if good else 9.
        print('   %dx%d, %d+%d electrons, random parameters: full Fock space %.12f, sum over all fields %.12f, exact ground state %.6f' % (a[0], a[1], a[2], a[2], x, y, e0))
    zs = []
    for a, sweeps in (((2, 3, 2, 8., [.12]*3+TAILS[1], .3, 0, 11), 900), ((2, 4, 3, 8., [.12]*6+TAILS[4], .3, 0, 12), 800)):
        s = make_state(*a); x = fock_energy(s)/s.N; B = remeasure(s, 5, sweeps, nw=100); E, d = ratio(B); zs.append((E-x)/d)
        print('   %dx%d, %d layers: Fock space %.6f, numpy sampler %.6f(%.6f), %.1f sigma, per site' % (a[0], a[1], s.n, x, E, d, zs[-1]))
    claim(1, worst < 1e-9 and max(map(abs, zs)) < 4, 'largest difference between the two exact evaluations %.1e, sampler within 4 sigma' % worst); tick()
    print('Claim 2. Energies per site of the five stored states from the raw bins.')
    S = {}
    for k in STATES:
        s = load(k); ev = np.linalg.eigvalsh(s.KT[0]); S[k] = q = summary(k)
        print('   F%d: %2d layers, E = %.5f +- %.5f  (single bins %.5f, blocks of 10 bins %.5f, walkers %.5f), sign %.4f, %d walkers, %.3g samples, orbital gap of the determinant %.3f'
              % (k, s.n, q['E'], q['err'], q['s1'], q['s2'], q['s3'], q['sign'], q['walkers'], q['samples'], ev[28]-ev[27]))
    top = {k: S[k]['E']+2*S[k]['err'] for k in S}
    claim(2, all(S[k]['err'] <= ERRMAX[k] and abs(S[k]['E']-EREP[k]) < 2e-6 for k in S) and top[HEAD] <= BOUND and all(q['s3'] < 2.2*max(q['s1'], q['s2']) for q in S.values()),
          'F%d: E + 2 standard errors = %.5f <= %.5f' % (HEAD, top[HEAD], BOUND)); tick()
    print('Claim 3. Independent measurement of the stored states with the numpy sampler of this file.')
    good = True
    for k, sweeps in ((1, 280),):
        E, d = ratio(remeasure(load(k), 20261226+k, sweeps)); z = (E-S[k]['E'])/math.hypot(d, S[k]['err']); good &= abs(z) < 4
        print('   F%d in this run: %.4f(%.4f) against %.5f, %.1f sigma' % (k, E, d, S[k]['E'], z), flush=True)
    for k in [q for q in STATES if any(f.startswith('numpy_F%d' % q) for f in os.listdir(os.path.join(HERE, 'runs')))]:
        fs = sorted(f for f in os.listdir(os.path.join(HERE, 'runs')) if f.startswith('numpy_F%d' % k)); B = [np.loadtxt(os.path.join(HERE, 'runs', f)) for f in fs]
        bl = np.concatenate([b[:len(b)//10*10].reshape(-1, 10, 2).mean(1) for b in B]); E, d = ratio(bl); z = (E-S[k]['E'])/math.hypot(d, S[k]['err']); good &= abs(z) < 4
        print('   F%d stored longer numpy run: %.5f(%.5f) against %.5f, %.1f sigma' % (k, E, d, S[k]['E'], z))
    claim(3, good, 'all comparisons within 4 sigma'); tick()
    print('Claim 4. Estimate of E0 from the gain between F1 and F5 and exact small-lattice ratios.')
    R = []
    for a in ((2, 4, 3), (3, 3, 4), (2, 5, 4), (2, 5, 3), (3, 3, 3), (3, 4, 5)):
        e0, o = tail_ratios(*a, (0., .2, .4)); R += [q[3] for q in o]; print('   %dx%d, %d+%d: E0 = %.6f, ratios ' % (a[0], a[1], a[2], a[2], e0)+' '.join('%.2f' % q[3] for q in o), flush=True)
    r0 = float(np.median(R)); r1, r2 = min(R), max(R); gain = S[1]['E']-S[5]['E']; est = S[5]['E']-r0*gain
    stat = math.hypot((1+r0)*S[5]['err'], r0*S[1]['err']); lo = S[5]['E']-r2*gain; hi = S[5]['E']-r1*gain
    print('   gain F1 to F5 %.5f, ratio median %.2f, range %.2f to %.2f' % (gain, r0, r1, r2))
    claim(4, abs(est-E0REP[0]) < 1e-4 and stat <= E0REP[1] and lo >= E0REP[2] and hi <= E0REP[3], 'E0 = %.4f, statistical error %.4f, systematic range %.4f to %.4f' % (est, stat, lo, hi)); tick()
    print('Claim 5. Negative controls. Wrong inputs must be rejected.')
    s = make_state(2, 2, 2, 8., [.15, .05], .3, 0, 6); x = fock_energy(s); s.a = s.a*1.02; c1 = abs(enumerate_energy(s)-x) > 1e-4
    t = open(os.path.join(HERE, 'states', 'F1.par')).read().split('\n'); h = t[0].split(); h[4] = '8'; w = State(' '.join(h)+'\n'+'\n'.join(t[1:9]+[t[10]])); w.g[-1] *= 6; w.a = np.arccosh(np.exp(w.g/2))
    E, d = ratio(remeasure(w, 99, 90)); z = (E-S[1]['E'])/math.hypot(d, S[1]['err']); c2 = abs(z) > 5
    print('   field strength wrong by 2 percent: exact check rejects it: %s' % c1); print('   F1 with a damaged last layer: %.4f(%.4f), %.1f sigma away from F1, rejected: %s' % (E, d, z, c2))
    claim(5, c1 and c2, 'both wrong inputs are rejected'); tick()
    print('Claim 6. Rounding errors of the production sampler on F5 are far below the statistical error.')
    o, res = rounding(0, 40); m = max(abs(q[3]) for q in o); full = [q.split() for q in open(os.path.join(HERE, 'runs', 'rounding_F5.txt')) if q[0] != '#']
    print('   %d configurations sampled by the C++ program, recomputed here with 60 digits (residual of the orbitals %.0e)' % (len(o), res))
    print('   signs right: %s, largest error of the local energy per site: C++ %.1e, numpy %.1e' % (all(q[1] for q in o), m, max(abs(q[4]) for q in o)))
    fm = max(abs(float(q[4])) for q in full); fa = sum(float(q[4]) for q in full)/len(full); same = all(abs(float(full[q[0]][3])/64-q[2]) < 1e-7 for q in o)
    print('   stored result of all %d configurations: largest C++ error %.1e, mean %.1e, agrees with this run: %s' % (len(full), fm, fa, same))
    claim(6, all(q[1] for q in o) and m < 1e-6 and fm < 1e-6 and same and all(q[1] == q[2] == 'True' for q in full), 'all signs right, all errors below 1e-6 per site, against a standard error of %.1e' % S[HEAD]['err']); tick()
    print('ALL CLAIMS PASS' if all(ok.values()) else 'SOME CLAIM FAILS'); return 0 if all(ok.values()) else 1
# reported numbers (rounded outward), compared with what the raw bins give
STATES = (1, 2, 3, 4, 5); HEAD = 5
EREP = {1: -0.698674, 2: -0.699099, 3: -0.698670, 4: -0.699668, 5: -0.699765}; ERRMAX = {1: 0.00009, 2: 0.00005, 3: 0.00044, 4: 0.00011, 5: 0.00013}; BOUND = -0.69950; E0REP = (-0.7013, 0.0004, -0.7052, -0.7000)
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'remeasure': remeasure(State(open(sys.argv[2]).read()), int(sys.argv[4]), seconds=float(sys.argv[3]), out=sys.argv[5])
    elif len(sys.argv) > 1 and sys.argv[1] == 'rounding': [print('%d %s %.9f %.2e %.2e' % q) for q in rounding(int(sys.argv[2]), int(sys.argv[3]))[0]]
    else: sys.exit(main())
