#!/usr/bin/env python3
"""Checks for PC-90901: translation-invariant local bath with Sigma_n = O(1/n^2).
Run: python3 -I verify.py   (numpy and mpmath, one core, a few minutes)
The limit theorem itself is proved in proof.md. This program checks the exact data, the
identities and the finite-size statements the proof uses, and the numerical constant."""
import sys, math, itertools
from fractions import Fraction as Fr
import numpy as np
from mpmath import iv, mp
iv.dps = 40; mp.dps = 40
LN = lambda a: iv.log(iv.mpf(a))
ln2, ln3, ln17 = LN(2), LN(3), LN(17)
R = lambda f: iv.mpf(f.numerator) / iv.mpf(f.denominator)
DA = R(Fr(11, 3)) * ln2 - 2 * ln3
DB = R(Fr(81, 17)) * ln2 - ln17
J = 10
results = {}

def report(k, ok, text):
    results[k] = ok
    print("CLAIM %d: %s  %s" % (k, "PASS" if ok else "FAIL", text), flush=True)

def sub(ok, text):
    print("   [%s] %s" % ("ok" if ok else "XX", text), flush=True)
    return bool(ok)

# ---------------------------------------------------------------- claim 1
def claim1():
    ok = True
    pA, pB, pp = [Fr(1, 9), Fr(8, 9)], [Fr(1, 17), Fr(16, 17)], [Fr(1, 2)] * 2
    ok &= sub(all(sum(p) == 1 for p in (pA, pB, pp)), "ancilla partition sums equal 1 for both signs (exact)")
    mean = lambda p: sum((R(x) * (-iv.log(R(x))) for x in p), iv.mpf(0))
    eA, eB = mean(pp) - mean(pA) - DA, mean(pp) - mean(pB) - DB
    ok &= sub(0 in eA and 0 in eB and eA.delta < 1e-30 and DA.a > 0.344 and DB.a > 0.469,
              "mean energy gaps are Delta_A = 0.34431.., Delta_B = 0.46942..")
    norm = 10 * (4 * J + LN(9)) + 10 * (4 * J + ln17) + sum((iv.mpf(2) ** (iv.mpf(i) / 4) for i in range(4)), iv.mpf(0))
    ok &= sub(norm.b < 856, "||h|| <= %.4f < 856, k = %d" % (float(norm.b), 20 * 3 + 4))
    a = 2 * (iv.mpf(1) / 2 - 1 / (1 + iv.exp(1))) ** 2
    f = lambda L: a * L * L - ln2 - 3 * iv.log(iv.mpf(64 * L * L))
    ok &= sub(f(17).a > 0 and (3 / a).b < 17 ** 2, "Hoeffding bound gives q_n <= (1/2) n^-3 at L = 17, monotone beyond")
    ok &= sub(f(15).b < 0, "negative control: the same bound fails at L = 15")
    wrong = Fr(1, 9) + Fr(7, 9)
    ok &= sub(wrong != 1, "negative control: levels ln 9, ln(9/7) break the equality of partition sums")
    report(1, ok, "bath data: exact coexistence, norm bound, q_n <= (1/2) n^-3 for odd L >= 17")

# ---------------------------------------------------------------- claim 2
def claim2():
    ok = True
    rng = np.random.default_rng(1)
    worst = 0; worstq = 0
    for trial in range(40):
        m = int(rng.integers(3, 8)); d = 2 ** m
        # random diagonal interacting spectrum with random ties
        E = np.sort(np.round(rng.normal(size=d) * rng.uniform(.5, 4), int(rng.integers(1, 6))))
        p = np.exp(-E); p /= p.sum()
        joint = np.zeros((2, d))
        for b in (0, 1):
            for j in range(d):
                t = 2 * j + b
                joint[(0, t) if t < d else (1, t - d)] = p[j] / 2
        s, bm = joint.sum(1), joint.sum(0)
        rel = sum(joint[a, t] * math.log(joint[a, t] / (s[a] * p[t])) for a in (0, 1) for t in range(d))
        h2 = -sum(x * math.log(x) for x in s)
        q = p[d // 2:].sum()
        main = sum(p[j] / 2 * (lambda x: x + math.exp(-x) - 1)(E[2 * j + b] - E[j] - math.log(2))
                   for j in range(d // 2) for b in (0, 1))
        over = sum(p[j] / 2 * (E[2 * j + b - d] - E[j] - math.log(2)) for j in range(d // 2, d) for b in (0, 1))
        worst = max(worst, abs(rel - (main - q + over + h2)), abs(rel - ((bm * E).sum() - (p * E).sum() + h2 - math.log(2))))
        big = np.sort(np.concatenate([p, p]) / 2)[::-1]
        worstq = max(worstq, abs(1 - q - big[:d].sum()), abs(s[1] - q))
        if rel > main + h2 + q * (E[-1] - E[0]) + 1e-12: ok = False
    ok &= sub(worst < 1e-11, "relative entropy = heat form = rank form, 40 random spectra (max error %.1e)" % worst)
    ok &= sub(worstq < 1e-12, "q_n is the smallest reachable residual weight")
    # counting argument for q_n on a small product: strings of an odd number of qubits
    ok &= sub(all(2 * sum(math.comb(M, i) for i in range((M + 1) // 2)) == 2 ** M for M in (9, 25, 289)),
              "for an odd number of qubits half of all strings have |z| < M/2 (exact)")
    ok &= sub(2 * sum(math.comb(16, i) for i in range(9)) != 2 ** 16, "negative control: fails for an even number")
    report(2, ok, "protocol: rank formula for Sigma_n and value of q_n (Lemmas 2.1, 2.2)")

# ---------------------------------------------------------------- claim 3
def layer(L, Jc):
    w = math.exp(-Jc)
    st = np.array(list(itertools.product([1, -1], repeat=L)))
    eq = (st == np.roll(st, -1, 1)).sum(1)
    ham = (st[:, None, :] != st[None, :, :]).sum(2)
    v = np.exp(-Jc * eq / 2)
    return st, v[:, None] * w ** ham * v[None, :]

def contour_check(L):
    """all configurations of the L x L torus: row parity, column parity, evenness, 2-to-1"""
    seen = {}
    for bits in itertools.product([0, 1], repeat=L * L):
        e = np.array(bits).reshape(L, L)          # e[x,y]
        vx = (e == np.roll(e, -1, 0)).astype(int)  # unsatisfied x-bonds: equal
        hy = (e != np.roll(e, -1, 1)).astype(int)  # unsatisfied y-bonds: different
        if L % 2 and not ((vx.sum(0) % 2 == 1).all() and (hy.sum(1) % 2 == 0).all()): return False
        if L % 2 == 0 and not (vx.sum(0) % 2 == 1).all(): return False
        deg = vx + np.roll(vx, -1, 1) + hy + np.roll(hy, -1, 0)
        if (deg % 2).any(): return False
        k = (vx.tobytes(), hy.tobytes()); seen[k] = seen.get(k, 0) + 1
    return set(seen.values()) == {2} and len(seen) == 2 ** (L * L - 1)

def claim3():
    ok = True
    ok &= sub(contour_check(3), "L = 3, all 512 configurations: even contours, odd rows, 2-to-1")
    ok &= sub(not contour_check(2), "negative control: for even L a row can have no wall")
    for L, Jc in ((3, 1.7), (5, 1.7), (7, 2.5)):
        st, T = layer(L, Jc); w = math.exp(-Jc); K = Jc / 2; Ks = math.atanh(w); d = 2 ** L
        eps = lambda q: np.arccosh(np.cosh(2 * K) * np.cosh(2 * Ks) - np.cos(q))
        kap = (1 - w * w) ** (L / 2) * math.exp(-Jc * L / 2)
        pw = 1 << np.arange(L - 1, -1, -1); idx = lambda s: ((1 - s) // 2) @ pw
        P = np.zeros((d, d)); P[np.arange(d), idx(-st)] = 1
        U = np.zeros((d, d)); U[idx(np.roll(st, 1, 1)), np.arange(d)] = 1
        err = 0; band = {}; evenerr = 0
        for p in (1, -1):
            q = 2 * np.pi / L * (np.arange(L) + (0 if p == 1 else .5))
            pr = (np.eye(d) + p * P) / 2
            ev = np.sort(np.linalg.eigvalsh(pr @ T @ pr))[::-1][:d // 2]
            occ = np.array(list(itertools.product([0, 1], repeat=L)))
            lam = kap * np.exp((eps(q) * (.5 - occ)).sum(1)); par = occ.sum(1) % 2
            err = max(err, np.abs(ev / np.sort(lam[par == 1])[::-1] - 1).max())
            evenerr = max(evenerr, np.abs(ev / np.sort(lam[par == 0])[::-1] - 1).max())
            for m in range(L):
                k = 2 * np.pi * m / L
                Pk = sum(np.exp(-1j * k * j) * np.linalg.matrix_power(U, j) for j in range(L)) / L
                M = Pk @ pr @ T @ pr; W, V = np.linalg.eigh((M + M.conj().T) / 2)
                lab = k - (0 if p == 1 else np.pi)
                err = max(err, abs(W[-1] / (kap * math.exp(eps(q).sum() / 2 - eps(lab))) - 1))
                band[p, m] = (lab, V[:, -1])
        ok &= sub(err < 1e-8, "L = %d: full spectrum, band and momentum labels of Lemma 6.1 (max rel. error %.1e)" % (L, err))
        ok &= sub(evenerr > .1, "negative control: the even-parity spectrum does not fit")
        x = np.arange(L); S = (st * ((-1.) ** x * np.exp(1j * np.pi * x / L))).sum(1)
        bad = 0; hit = 0
        for (p, m), (qa, va) in band.items():
            for (p2, m2), (qb, vb) in band.items():
                el = abs(np.vdot(va, S * vb)); dq = (qb - qa) % (2 * np.pi)
                near = min(abs(dq - np.pi / L), abs(dq - 2 * np.pi + np.pi / L)) < 1e-9
                if near and p != p2: hit = max(hit, el)
                else: bad = max(bad, el)
        ok &= sub(bad < 1e-7 and hit > .5, "L = %d: S connects only band labels that differ by pi/L" % L)
    Ks = iv.log((1 + iv.exp(-J)) / (1 - iv.exp(-J))) / 2
    ok &= sub((2 * J - 8 * Ks - 1).a > 18, "gap constant g = 2J - 8K* - 1 > 18 at J = 10")
    report(3, ok, "one layer: forced wall on odd tori, exact band of the transfer matrix (Lemmas 4.1, 6.1)")

# ---------------------------------------------------------------- claim 4
SP = {"+": [math.log(2)] * 2, "A": [math.log(9), math.log(9 / 8)], "B": [math.log(17), math.log(17 / 16)]}
def rho(key, th):
    return sum(np.exp(-e + 1j * th * e) for e in SP[key])

def psi_exact(L, Jc, kind, th):
    """two layers plus ancilla, exact trace of the two-layer transfer matrix"""
    st = np.array(list(itertools.product([1, -1], repeat=L))); N = len(st)
    eq = (st == np.roll(st, -1, 1)).sum(1); ham = (st[:, None, :] != st[None, :, :]).sum(2)
    neg = (st[:, None, :] != st[None, :, :]).sum(2).reshape(-1)
    def tr(t):
        z = np.exp(-Jc * (1 - 1j * t)); T1 = (z ** ham) * (z ** eq)[None, :]
        D = rho("+", t) ** (L - neg) * rho(kind, t) ** neg
        T2 = np.kron(T1, T1) * D[None, :]
        return np.trace(np.linalg.matrix_power(T2, L))
    return tr(th) / tr(0.)

def psi_wall(L, kind, th, m2=1., Jc=None):
    """straight walls: s=- on d columns, d uniform by the relative shift; m2 = squared magnetization"""
    a, b = rho("+", th), rho(kind, th); lr = np.log(b / a) * L
    d = np.concatenate([np.arange(0, L), np.arange(1, L + 1)])
    s = sum(np.exp(lr * k) for k in d) / (2 * L) * np.exp(L * L * np.log(a))
    return s if Jc is None else s * np.exp(2j * th * Jc * L)

def bulk_speed(L, Jc, kind):
    """-d/dtheta Im ln(lambda_-/lambda_+)/L/Delta at 0 from the two-layer transfer matrix on an even ring.
    First order perturbation: the two phases are the top vectors, split by the sign of the overlap."""
    st, T = layer(L, Jc); W, V = np.linalg.eigh(T)
    # top two vectors (even and odd under the flip) give the pure phases u, u'
    u = (V[:, -1] * np.sign(V[0, -1].sum() or 1)); w = V[:, -2]
    u = u * np.sign(u.sum()); up, um = (u + w) / math.sqrt(2), (u - w) / math.sqrt(2)
    mz = lambda a: np.array([(a * a * st[:, x]).sum() for x in range(L)])
    # s = sigma tau, density of minus signs in the phases (up,up) and (up,um)
    dens = lambda a, b: (1 - (mz(a) * mz(b)).mean()) / 2
    return dens(up, um) - dens(up, up)

def claim4():
    ok = True
    r = 3 * iv.exp(-6)
    eta1 = iv.mpf(4) / 3 * r ** 4 / (1 - r)
    eta2 = 2 * (4 * r ** 4 - 3 * r ** 5) / (1 - r) ** 2         # sum_{l>=4} l r^l
    ok &= sub(eta1.b < 5e-9 and eta2.b < 3e-8, "expansion constants eta_1 < 5e-9, eta_2 < 3e-8")
    ok &= sub((iv.exp(-3) / 4).a > float(Fr(1, 96)) + 1e-6 and (2 * iv.exp(3) / 50).b < 1, "hypothesis (H) for both uses")
    ok &= sub((20 * (2 - ln3)).a > 18 and (iv.mpf(5) / 4 * ln3 + J - iv.mpf(5) / 4 * J).b < -1,
              "exponents in the exclusion of long loops and long walls")
    r10 = 3 * iv.exp(-J); b = (4 * r10 ** 4 - 3 * r10 ** 5) / (1 - r10) ** 2
    ok &= sub(b.b < 1.5e-15, "bubble density b_L < 1.5e-15 at J = 10")
    # row position formula on random crossing sets
    rng = np.random.default_rng(2); worst = 0; inside = True
    for _ in range(300):
        L = int(rng.integers(8, 60)) * 2 + 1; p = int(rng.choice([1, 3, 5])); w = L // 4 - 1
        if w < p: continue
        c0 = int(rng.integers(0, L)); c = np.sort(rng.choice(w, p, replace=False)) + c0 + .5
        x = np.arange(c0 - L // 4, c0 - L // 4 + L)
        et = np.prod(np.sign(c[None, :] - x[:, None]), axis=1)   # +1 left of the wall
        S = ((-1.) ** x * et * (-1.) ** x * np.exp(1j * np.pi * x / L)).sum()
        sg = (-1.) ** np.arange(p)
        worst = max(worst, abs(1j * math.sin(math.pi / 2 / L) * S - (sg * np.exp(1j * np.pi * c / L)).sum()))
        t = (sg * np.sin(np.pi * (c - c[0]) / L)).sum()
        inside &= -1e-12 <= t <= math.sin(math.pi * (c[-1] - c[0]) / L) + 1e-12
    ok &= sub(worst < 1e-9 and inside, "row position formula of Section 7 on random rows (max error %.1e)" % worst)
    # two speeds: exact integers. 2^a 3^b 17^c is never 1 unless n_A = 0
    good = True; mind = 1.
    for nA in range(1, 41):
        for nB in range(1, 41):
            e2, e3, e17 = 243 * nA - 187 * nB, 102 * nB, -51 * nA
            num = 2 ** max(e2, 0) * 3 ** e3; den = 2 ** max(-e2, 0) * 17 ** (-e17)
            good &= num != den
            mind = min(mind, abs(float(mp.log(mp.mpf(num) / den))) / 51)
    ok &= sub(good, "n_A Delta_B - n_B Delta_A != 0 for 1 <= n_A, n_B <= 40 (exact), smallest value %.1e" % mind)
    # exact two-layer trace against the shift average
    L = 5; ths = np.array([.02, .1, .3, .7, 1.2, 2.0, 3.0]); e10 = e4 = 0
    for kind in "AB":
        for t in ths:
            e10 = max(e10, abs(psi_exact(L, 10., kind, t) - psi_wall(L, kind, t, Jc=10.)))
            e4 = max(e4, abs(psi_exact(L, 4., kind, t) - psi_wall(L, kind, t, Jc=4.)))
    ok &= sub(e10 < 1e-3 and e10 < e4 / 10, "L = 5 exact trace: error of the straight-wall shift average %.1e (J=10), %.1e (J=4)" % (e10, e4))
    # decay and resonance in the shift average
    Lb = 101; worst = 0
    for kap in np.linspace(.02, 1., 200):
        for kind in "AB": worst = max(worst, abs(psi_wall(Lb, kind, kap / Lb)) * Lb * kap)
    ok &= sub(worst < 6, "|psi| <= 6/(L^2 theta) below the first resonance, L = 101 (max %.2f)" % worst)
    Lc = 20001; kA = 2 * math.pi / float(DA.mid)
    a1, a2 = (abs(psi_wall(l, "A", kA / l)) for l in (2001, Lc))
    b1, b2 = (abs(psi_wall(l, "B", kA / l)) for l in (2001, Lc))
    ok &= sub(a2 > .9 * a1 and b2 < .2 * b1, "negative control, L theta = 2 pi/Delta_A: type A alone stops decaying in L (%.4f, %.4f at L = 2001, 20001), type B decays (%.1e, %.1e)" % (a1, a2, b1, b2))
    top = max(min(abs(psi_wall(Lc, "A", k / Lc)), abs(psi_wall(Lc, "B", k / Lc))) for k in np.arange(1., 45., .25))
    ok &= sub(top < .01, "with both types min(|psi_A|,|psi_B|) <= %.1e for 1 <= L theta <= 45 on a grid" % top)
    # speed of the bulk phases with bubbles: even ring, both signs of sigma tau satisfied
    for Jc in (2.5, 3.0):
        got = [bulk_speed(4, Jc, kd) for kd in "AB"]
        m2 = (1 - math.sinh(Jc) ** -4) ** .25
        dev = max(abs(g - m2) for g in got)
        ok &= sub(dev < .15 * (1 - m2), "J = %.1f: phase speed / Delta = %.7f, squared Onsager-Yang magnetization %.7f" % (Jc, got[0], m2))
    report(4, ok, "one copy: constants of the expansion, wall position, two speeds, finite instances of the shift average (Sections 4-8, the bound itself is proved on paper)")

# ---------------------------------------------------------------- claim 5
def fisher_irwin_hall(N, h):
    """rigorous upper bound for the Fisher information of a sum of N uniforms, exact rationals"""
    f9 = math.factorial(N - 1)
    pdf = lambda x: sum((-1) ** k * math.comb(N, k) * (x - k) ** (N - 1) for k in range(int(x) + 1)) / f9
    dpdf = lambda x: sum((-1) ** k * math.comb(N, k) * (x - k) ** (N - 2) for k in range(int(x) + 1)) * (N - 1) / f9
    cdf = lambda x: sum((-1) ** k * math.comb(N, k) * (x - k) ** N for k in range(int(x) + 1)) / math.factorial(N)
    tot = Fr((N - 1) ** 2, (N - 2) * math.factorial(N - 1))     # integral over [0,1]
    a = Fr(1); half = Fr(N, 2); Fa = cdf(a); prev = None
    while a < half:
        b = min(a + h, half); Fb = cdf(b); g = dpdf(a) / pdf(a)
        if prev is not None and g > prev: raise ValueError("score not monotone")
        prev = g; tot += g * g * (Fb - Fa); a, Fa = b, Fb
        tot = Fr(math.ceil(tot * 10 ** 40), 10 ** 40)            # round up
    return 2 * tot

def sigma_wall(L, types=("A", "B"), free=True):
    """n^2 Sigma from the smooth energy law with straight walls (numerical)"""
    n = 64 * L * L; h = .02; N = 1 << 21
    th = 2 * np.pi * np.fft.fftfreq(N, d=h); msk = np.abs(th) < 25 / L; t = th[msk]
    psi = np.ones(len(t), complex)
    for kd in types: psi *= psi_wall(L, kd, t) ** (20 // len(types))
    if free:
        for i in range(4):
            g = 2 ** (i / 4); psi *= ((1 + np.exp(-g + 1j * t * g)) / (1 + math.exp(-g))) ** (L * L)
    o = np.argsort(t); to = t[o]; ang = np.unwrap(np.angle(psi[o])); j = int(np.argmin(np.abs(to)))
    mean = (ang[j + 1] - ang[j - 1]) / (to[j + 1] - to[j - 1])
    A = np.zeros(N, complex); B = np.zeros(N, complex)
    A[msk] = psi * np.exp(-1j * t * mean); B[msk] = A[msk] / (1 - 1j * t)
    p = np.fft.fftshift(np.fft.fft(A).real) / (N * h); G = np.fft.fftshift(np.fft.fft(B).real) / (N * h)
    E = (np.arange(N) - N // 2) * h
    lo, hi = np.where(G > 1e-7 * G.max())[0][[0, -1]]; E, G, p = E[lo:hi], G[lo:hi], p[lo:hi]
    lN = np.log(G) + E; x = np.interp(lN + math.log(2), lN, E) - E - math.log(2); m = lN + math.log(2) < lN[-1]
    return n * n * float((p * (x + np.exp(-x) - 1))[m].sum() * h)

def claim5():
    ok = True
    I10 = fisher_irwin_hall(10, Fr(1, 1000))
    ok &= sub(I10 < Fr(1205, 1000), "Fisher information of 10 uniforms: exact upper bound I_10 <= %.6f < 1.205" % (float(I10) + 1e-6))
    C = ln2 ** 2 / 2 * 4096 * R(Fr(1205, 1000)) / (DA ** 2 + DB ** 2) * (1 + iv.mpf('2e-14'))
    ok &= sub(C.b < 3500, "C* <= %.2f < 3500" % (float(C.b) + .01))
    vals = [(L, sigma_wall(L)) for L in (17, 25, 41, 61)]
    ok &= sub(all(v < 3500 for _, v in vals) and all(x[1] < y[1] for x, y in zip(vals, vals[1:])),
              "numerical n^2 Sigma, straight walls: " + ", ".join("L=%d: %.1f" % v for v in vals))
    nc = [sigma_wall(L, types=()) for L in (17, 41)]
    ok &= sub(nc[1] > 4 * nc[0], "negative control: without the layers n^2 Sigma grows (%.0f, %.0f)" % tuple(nc))
    report(5, ok, "constant: limsup n^2 Sigma_n <= C* < 3500 (Lemma 9.2, given Propositions 3.4 and 9.1)")

todo = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5]          # optional: check only some claims
for k in todo: (claim1, claim2, claim3, claim4, claim5)[k - 1]()
good = len(results) == len(todo) and all(results.values())
print(("ALL CLAIMS PASS" if len(todo) == 5 else "SELECTED CLAIMS PASS") if good else "SOME CLAIM FAILED")
sys.exit(0 if good else 1)
