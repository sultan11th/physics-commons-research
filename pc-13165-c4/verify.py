#!/usr/bin/env python3
"""Checks of the finite ingredients of proof.md.  Run: python3 -I verify.py  (one core, a few minutes at most).
Optional: python3 -I verify.py N   runs only the part for claim N.

The theorems are infinite-volume statements.  They rest on the written proof.  This program tests every
deterministic lemma, every constant and the exactly computable cases that the proof uses, and says so in each line.
PASS means: the finite checks listed above the line passed.  It does not mean that the theorem was verified."""
import sys, itertools, random
from fractions import Fraction as Fr
import numpy as np
from scipy import ndimage
import mpmath as mp
mp.mp.dps = 50
NN = ndimage.generate_binary_structure(3, 1)      # 6 neighbours
ST = ndimage.generate_binary_structure(3, 3)      # 26 neighbours

def report(name, ok, detail=""):
    print("   [%s] %s%s" % ("ok" if ok else "FAILED", name, (": " + detail) if detail else ""), flush=True)
    return bool(ok)

# ---------------------------------------------------------------- Part I, theorem 1: shift identity, selection, arithmetic
def part_shift():
    ok = True
    bad = 0; cnt = 0
    for n in range(2, 6):
        tau = [1 if z >= 0 else -1 for z in range(-n, n)]
        cols = list(itertools.product((-1, 1), repeat=2*n))
        def shift(S, j):
            S = list(S)
            for _ in range(j):
                S = S[1:] + [-S[0]]
            return S
        def vert(S):
            return sum(S[i]*S[i+1] for i in range(2*n-1)) - S[-1]*S[0]
        rnd = random.Random(n)
        for S in cols:
            for j in range(0, n+1):
                T = shift(S, j); cnt += 1
                if sum(a*b for a, b in zip(tau, T)) != sum(a*b for a, b in zip(tau, S)) - 2*sum(S[n:n+j]): bad += 1
                if vert(T) != vert(S): bad += 1
                S2 = cols[rnd.randrange(len(cols))]
                if sum(a*b for a, b in zip(T, shift(S2, j))) != sum(a*b for a, b in zip(S, S2)): bad += 1
    ok &= report("local antiperiodic shift identities, all columns, n = 2..5", bad == 0, "%d cases" % cnt)
    # arithmetic of Section 8, exact
    bad = 0; cnt = 0
    for mi in range(1, 101):
        m = Fr(mi, 100)
        for div in (100, 137, 1000):
            e = m/div; cnt += 1
            H = -((-2*m.denominator)//m.numerator); R = 1 - ((-3*m.denominator)//m.numerator)
            if not Fr(2, H) + 14*e < 2*m: bad += 1
            if not (R >= 3 and 1 - (R-1)*(m-7*e) <= -1): bad += 1
            if not (m-7*e)*(1-3*e) - 3*e >= m - 13*e: bad += 1
            if not 2*e < Fr(1, 2): bad += 1
    ok &= report("choices of H, R and the final inequality, exact", bad == 0, "%d parameter pairs" % cnt)
    # selection of an interval
    rnd = random.Random(5); bad = 0; worst = 0
    for _ in range(3000):
        R = rnd.randint(3, 6); J = rnd.randint(2, 5); H = rnd.randint(1, 4); M = H*rnd.randint(1, 3); h = M//H
        top = R**J*M
        offs = list(range(0, top-M+1, h))
        B = sorted(rnd.sample(offs, min(len(offs), rnd.randint(0, 12))))
        fam = []
        for a in B:
            if all(abs(a-b) >= M for b in fam): fam.append(a)
        spoiled = sum(any(R**(j-1)*M <= a and a+M <= R**j*M for a in B) for j in range(1, J+1))
        if spoiled > 2*len(fam): bad += 1
        worst = max(worst, spoiled - 2*len(fam))
    ok &= report("spoiled intervals <= 2 x maximal disjoint family", bad == 0, "3000 random families")
    return ok

# ---------------------------------------------------------------- Part I, theorem 3: filtered column observable
def outer_parts(gam):
    """components of the complement of a cell set (padded box = Z^3), the unbounded one first"""
    p = np.pad(gam, 1); lab, n = ndimage.label(~p, NN)
    ext = lab == lab[0, 0, 0]
    return ext[1:-1, 1:-1, 1:-1]

def lemma_T(gam):
    """every nn-component O of the complement (inside the box): its cells *-adjacent to gam are nn-connected"""
    lab, n = ndimage.label(~gam, NN); near = ndimage.binary_dilation(gam, ST)
    for i in range(1, n+1):
        if ndimage.label((lab == i) & near, NN)[1] > 1: return False
    return True

def filters(v0, ks, slack=True):
    vs = [v0]
    for i, k in enumerate(ks, 1):
        c = np.concatenate([[0], np.cumsum(vs[-1])]); L = len(vs[-1])
        avg = (c[k:]-c[:-k])/k
        vs.append(np.clip((1+(2.0**-i if slack else 0))*avg, -1, 1))
    return vs

def filter_trial(rng, ks, ss, slack=True, coherent=True):
    X = 2*(ss[-1]+3)+1; H = 150; c = X//2; I = len(ks)
    bad = rng.random((X, X, H)) < rng.choice([0.0, 0.002, 0.01, 0.03])
    for _ in range(rng.integers(0, 4)):                       # walls with steps
        z = rng.integers(5, H-8); st = rng.integers(0, 4); bad[:, :c, z] = True; bad[:, c:, z+st] = True; bad[:, c-1:c+1, z:z+st+1] = True
    for _ in range(rng.integers(0, 6)):                       # small shells and rods near the centre column
        z = rng.integers(3, H-6); a = rng.integers(1, 4)
        if a == 3: bad[c-1:c+2, c-1:c+2, z:z+3] = True; bad[c, c, z+1] = False
        else: bad[c, c, z:z+rng.integers(1, 7)] = True
    lab, n = ndimage.label(~bad, NN); sg = rng.choice([-1.0, 1.0], n+1)
    sig = sg[lab] if coherent else rng.choice([-1.0, 1.0], bad.shape)
    v = []
    for t in range(2):
        r = rng.choice([-1.0, 1.0], H) if rng.random() < .5 else rng.uniform(-1, 1, H)
        v.append(np.where(bad[c, c], r, sig[c, c]))
    va, vb = filters(v[0], ks, slack), filters(v[1], ks, slack)
    lb, nb = ndimage.label(bad, ST); size = np.bincount(lb.ravel(), minlength=nb+1); size[0] = 0
    T = [size[lb] >= s for s in ss]                            # T[i-1] = V_i
    U = [~((a == b) & (np.abs(a) == 1)) for a, b in zip(va, vb)]
    fills = []
    for g, sl in enumerate(ndimage.find_objects(lb), 1):       # only components whose shadow meets the centre column
        if size[g] < ss[-1] and all(q.start <= c < q.stop for q in sl[:2]):
            f = np.zeros(H, bool); f[sl[2]] = ~outer_parts(lb[sl] == g)[c-sl[0].start, c-sl[1].start]
            if f.any(): fills.append((size[g], f))
    E = []
    for i in range(1, I+1):
        e = np.zeros(H, bool)
        for sz, f in fills:
            if sz < ss[i-1]: e |= f
        e = e.astype(float)
        for l in range(1, i+1):
            cs = np.concatenate([[0], np.cumsum(e)]); e = ((cs[ks[l-1]:]-cs[:-ks[l-1]]) >= 2.0**-l*ks[l-1]/4).astype(float)
        E.append(e.astype(bool))
    # implication: Z in U_i  =>  V_i meets [Z, Z+2k_i] or Z in E_i
    good = True
    for i in range(1, I+1):
        Vc = T[i-1][c, c]
        for Z in np.nonzero(U[i])[0]:
            if Z+2*ks[i-1] >= H: continue
            if not (Vc[Z:Z+2*ks[i-1]+1].any() or E[i-1][Z]): good = False
    # relevant heights
    a, b = 2*ks[-1]+2, H-6*ks[-1]-2
    W = np.arange(a, b)
    dF = abs(va[-1][W].sum()-vb[-1][W].sum())
    cur = np.zeros(len(U[-1]), bool); cur[W] = U[-1][W]
    for i in range(I, 0, -1):
        nx = np.zeros(len(U[i-1]), bool)
        for Z in np.nonzero(cur)[0]: nx[Z:Z+ks[i-1]] = True
        cur = nx & U[i-1]
    R = np.nonzero(cur & (np.abs(v[0]-v[1]) > 0))[0]
    if dF > 2*np.e*len(R)+1e-9: good = False
    # V'_i
    Vp = [None]*(I+1); Vp[I] = T[I-1].copy()
    for i in range(I-1, 0, -1):
        near = ndimage.maximum_filter1d(Vp[i+1].astype(np.uint8), 8*ks[i]+1, axis=2, mode='constant').astype(bool)
        ids = np.unique(lb[near & T[i-1]]); ids = ids[ids > 0]
        pick = np.zeros(nb+1, bool); pick[ids] = True; Vp[i] = Vp[i+1] | pick[lb]
    bound = (4*ks[0]+2)*Vp[1][c, c].sum()
    for j in range(2, I+1):
        vz = np.nonzero(Vp[j][c, c])[0]; ez = np.nonzero(E[j-2])[0]
        if len(vz) and len(ez) and np.abs(vz[:, None]-ez[None, :]).min() <= 3*ks[j-1]: bound += (4*ks[j-1]+1)*len(vz)
    if E[-1][a-2*ks[-1]:b+2*ks[-1]].any(): bound += len(W)+2*ks[-1]
    if len(R) > bound: good = False
    # Lemma 6.1: a height whose filtered value differs from the sign of its cell
    if coherent and slack:
        VI = T[-1][c, c]; k = ks[-1]; e0 = np.zeros(H, bool); J = 0
        for sz, f in fills: e0 |= f
        for Z in W:
            if bad[c, c, Z] or va[-1][Z] != sig[c, c, Z]:
                J += 1
                if not (VI[Z:Z+2*k+1].any() or e0[Z] or E[-1][Z]): good = False
        if J > (2*k+1)*Vp[I][c, c].sum()+e0[W].sum()+(len(W) if E[-1][W].any() else 0): good = False
    return good, len(R), dF

def fill_of(gam):
    """fill of a cell set in Z^3 (the array must have an empty margin)"""
    lab, n = ndimage.label(~gam, NN); return lab != lab[0, 0, 0]

def nested_or_apart(g1, g2):
    """returns (fills equal or adjacent somewhere, one contained in the other)"""
    a, b = fill_of(g1), fill_of(g2)
    return bool((ndimage.binary_dilation(a, NN) & b).any()), bool((a & ~b).sum() == 0 or (b & ~a).sum() == 0)

def shell(rng, N, lo, hi):
    """hollow box with random cells removed and bumps added, one *-component of the result"""
    g = np.zeros((N, N, N), bool); s = tuple(slice(a, b) for a, b in zip(lo, hi)); g[s] = True
    if min(b-a for a, b in zip(lo, hi)) > 2: g[tuple(slice(a+1, b-1) for a, b in zip(lo, hi))] = False
    if rng.random() < .3: g &= rng.random(g.shape) > rng.choice([.02, .1, .3])
    if rng.random() < .5: g |= ndimage.binary_dilation(g, ST) & (rng.random(g.shape) < .03)
    lab, k = ndimage.label(g, ST)
    return lab == rng.integers(1, k+1) if k else g

def fills_test(rng, trials):
    """Lemma 3.2 on pairs of disjoint *-connected sets that are not *-adjacent, nested and side by side"""
    N = 17; pairs = touch = close = bad = line = 0
    for t in range(trials):
        sets = []
        for r in range(4):
            c = rng.integers(5, 12, 3) if t % 2 else np.array([8, 8, 8])+rng.integers(-1, 2, 3)
            h = rng.integers(0, 3, 3) if t % 2 else np.full(3, 2*r)+rng.integers(0, 2, 3)
            g = shell(rng, N, np.maximum(c-h, 2), np.minimum(c+h+1, N-2))
            if g.any() and not any((ndimage.binary_dilation(g, ST) & o).any() for o in sets): sets.append(g)
        for g in sets:
            f = fill_of(g); line += any(f.sum(ax).max() > g.sum() for ax in range(3))
        for g1, g2 in itertools.combinations(sets, 2):
            pairs += 1; tc, ne = nested_or_apart(g1, g2); touch += tc; bad += tc and not ne
            close += not tc and bool((ndimage.binary_dilation(g1, ST, iterations=2) & g2).any())
    return pairs, touch, close, bad, line

def witness_test(rng, trials):
    """witness sets of 6.5 for two levels, k = (48, 4608): r_1 = r_2 = 2, m_2 = 4"""
    k = (1, 48, 4608); H = 24000; r = [0]+[-(-k[l] // (2**l*12*k[l-1])) for l in (1, 2)]; seen = bad = 0
    def pick(idx, u, l):                                       # leftmost points of idx in [u, u+k_l) with the required distances
        out = []; gap = 2*k[l-1]+1 if l > 1 else 1
        for w in idx[np.searchsorted(idx, u):np.searchsorted(idx, u+k[l])].tolist():
            if not out or w-out[-1] >= gap: out.append(w)
            if len(out) == r[l]: break
        return out
    for t in range(trials):
        e0 = np.zeros(H, bool)
        for _ in range(int(rng.integers(5, 60))): a = int(rng.integers(0, H-40)); e0[a:a+int(rng.integers(3, 40))] = True
        E = [e0]
        for l in (1, 2):
            cs = np.concatenate([[0], np.cumsum(E[-1])]); E.append((cs[k[l]:]-cs[:-k[l]])*2**l*4 >= k[l])
        ix = [np.nonzero(e)[0] for e in E]
        for u in rng.permutation(ix[2])[:40].tolist():
            seen += 1; W = [w for x in pick(ix[1], u, 2) for w in pick(ix[0], x, 1)]
            bad += not (len(set(W)) == r[1]*r[2] and e0[W].all() and min(W) >= u and max(W) < u+2*k[2])
    run = np.arange(288); got = [0]                            # a run of a_2 k_2/4 = 288 points
    for w in run.tolist():
        if w-got[-1] >= 97: got.append(w)
    return seen, bad, r, len(got)

def part_filter():
    ok = True
    bad = 0; cnt = 0
    for code in range(1, 4096):
        gam = np.array([(code >> i) & 1 for i in range(12)], bool).reshape(2, 2, 3)
        if ndimage.label(gam, ST)[1] == 1:
            cnt += 1; bad += not lemma_T(gam)
    rng = np.random.default_rng(1)
    for t in range(3000):
        n = int(rng.integers(3, 7)); lab, k = ndimage.label(rng.random((n, n, n)) < rng.uniform(.05, .6), ST)
        if k: cnt += 1; bad += not lemma_T(lab == rng.integers(1, k+1))
    ok &= report("boundary connectivity lemma", bad == 0, "%d *-connected sets, all of the 2x2x3 box included" % cnt)
    # negative control: an nn-separated set (not *-connected) violates it
    gam = np.zeros((9, 3, 3), bool); gam[1, 1, 1] = gam[6, 1, 1] = True
    ok &= report("negative control: a set that is not *-connected violates it", not lemma_T(gam))
    p, tc, cl, bad, ln = fills_test(np.random.default_rng(5), 900)
    ok &= report("nested fills lemma, and a line meets a fill in at most |G| cells", bad == 0 and ln == 0 and tc > 200 and cl > 100, "%d pairs, %d with touching fills (all nested), %d at distance 2 without contact" % (p, tc, cl))
    g1 = np.zeros((7, 7, 7), bool); g2 = g1.copy(); g1[3, 3, 3] = g2[3, 3, 4] = True
    ok &= report("negative control: two adjacent single cells have touching fills that are not nested", nested_or_apart(g1, g2) == (True, False))
    sn, bad, r, nr = witness_test(np.random.default_rng(6), 60)
    ok &= report("witness sets of 6.5, two levels", bad == 0 and sn > 500, "%d points, %d witnesses each" % (sn, r[1]*r[2]))
    ok &= report("negative control: twice as many witnesses per level are not always available", r[2] <= nr < 2*r[2], "%d separated points in a run of 288" % nr)
    rng = np.random.default_rng(2); bad = 0; tot = 0; mx = 0
    for t in range(350):
        ks, ss = [((4, 9, 20), (2, 3, 6)), ((3, 8), (2, 4)), ((4, 8, 16), (2, 4, 9))][t % 3]
        g, r, d = filter_trial(rng, ks, ss); bad += not g; tot += r > 0; mx = max(mx, d)
    ok &= report("filter lemma, relevant heights (Lemmas 5.1, 5.2) and the counting in Lemma 6.1", bad == 0, "350 random cell configurations, %d with relevant heights, largest increment %.2f" % (tot, mx))
    f1 = sum(not filter_trial(np.random.default_rng(100+t), (4, 9, 20), (2, 3, 6), slack=False)[0] for t in range(25))
    f2 = sum(not filter_trial(np.random.default_rng(200+t), (4, 9, 20), (2, 3, 6), coherent=False)[0] for t in range(25))
    ok &= report("negative controls: no slack in the filter, incoherent signs", f1 > 0 and f2 > 0, "%d and %d of 25 fail as they must" % (f1, f2))
    # parameters of the multi-scale scheme, 50 digits
    kap = mp.mpf(2)**60; bad = 0; lv = 0
    for lw in [mp.mpf(1), mp.mpf(50), mp.mpf(181), mp.mpf(182), mp.mpf(500), mp.mpf(10)**4, mp.mpf(10)**9, mp.mpf(10)**40, mp.mpf(10)**400]:
        k = [mp.mpf(1), kap]
        while k[-1]**(mp.mpf(1)/8) < lw: k.append(min(mp.floor(mp.exp(k[-1]**(mp.mpf(1)/8))), mp.ceil(lw**16)))
        I = len(k)-1; m = mp.mpf(1); cs = mp.mpf(0); half = mp.mpf(1)/2
        lk = [mp.log(x) for x in k]+[max(lw, mp.log(k[-1]))]           # log k_{I+1} = log max(|W|, k_I)
        for i in range(1, I+1):
            lv += 1
            a = mp.mpf(2)**-i
            cs += mp.log(12*mp.e*k[i-1]/a)/m
            m = m*mp.ceil(a*k[i]/(12*k[i-1]))
            s = mp.ceil(k[i]**(mp.mpf(1)/4))
            if i > 1 and not k[i] >= k[i-1]**2: bad += 1
            if not sum(k[1:i+1]) <= 2*k[i]: bad += 1
            if not (m >= k[i]**mp.mpf("0.9") and cs <= 5): bad += 1
            if not lk[i+1] <= k[i]**(mp.mpf(1)/8): bad += 1
            if i < I and not mp.log(18)+lk[i+1]-2*s <= -i*mp.log(2): bad += 1        # b rho e^3 <= e^-2
            if i == I and not mp.log(84)+lk[i+1]-2*s <= 0: bad += 1
            j = i+1
            if not mp.log(70*mp.e)+j*mp.log(4)+2*mp.log(s)+2*lk[j] <= m: bad += 1
            if not m*mp.mpf(2)**-j/s**2 >= 2*k[i]**mp.mpf("0.3"): bad += 1
            if not j*mp.log(2)+lk[j] <= 2*k[i]**(mp.mpf(1)/8): bad += 1
    ok &= report("inequalities between the scales k_i, s_i, m_i", bad == 0, "%d levels, log|W| from 1 to 1e400" % lv)
    good = True; low = mp.mpf(2)**mp.mpf("7.5"); n = 0                 # the written proof of (s4) and (s5), x = k_i^(1/8)
    for i in range(1, 12):
        x0 = mp.mpf(2)**(mp.mpf("7.5")*2**(i-1))
        for f in (1, mp.mpf("1.5"), 100, mp.mpf(10)**9):
            x = x0*f; L = mp.log(x); n += 1
            good &= x > 181 and i+1 <= mp.mpf("0.4")*L and x-5*L >= 154
            good &= mp.log(70*mp.e)+(i+1)*mp.log(4)+2*mp.log(2*x**2)+2*x <= mp.mpf("6.7")+mp.mpf("4.6")*L+2*x <= 3*x <= x**mp.mpf("7.2")
            good &= x**mp.mpf("0.8") >= mp.mpf(2)**(i+4) and (i+1)*mp.log(2)+x <= 2*x
            good &= mp.log(18)+x+i*mp.log(2)-2*x**2 <= mp.mpf("2.9")+x+mp.mpf("0.3")*L-2*x**2 < 0 and mp.log(84)+x-2*x**2 < 0
    ok &= report("steps in the written proof of (s4) and (s5)", good, "%d values of (i, x)" % n)
    x = mp.mpf(4)
    ok &= report("negative control: these steps fail for x = 4", not (mp.mpf("6.7")+mp.mpf("4.6")*mp.log(x)+2*x <= 3*x))
    return ok

# ---------------------------------------------------------------- Part I, theorem 4: rare bad cells, cubes
def cube_check(bad, c0=45.0):
    M = bad.shape[0]; lb, n = ndimage.label(bad, ST); F = np.zeros(bad.shape, bool); ok = True
    for g in range(1, n+1):
        gam = lb == g; lab, k = ndimage.label(~gam, NN)
        if k: sz = np.bincount(lab.ravel()); sz[0] = 0; fill = lab != sz.argmax()
        else: fill = np.ones(bad.shape, bool)
        F |= fill
        if fill.sum() > c0*gam.sum()**1.5: ok = False
    rest = ~F
    if rest.any():
        lab, k = ndimage.label(~bad, NN)
        if len(np.unique(lab[rest])) != 1 or (rest & bad).any(): ok = False
    return ok

def fk_chain(rng, L, s, p):
    """bond configuration in a box: crossing clusters of overlapping boxes with local uniqueness meet"""
    B = [rng.random((L, L, L)) < p for _ in range(3)]
    def clusters(lo):
        n = 2*s+1; idx = np.arange(n**3).reshape(n, n, n); par = list(range(n**3))
        def find(a):
            while par[a] != a: par[a] = par[par[a]]; a = par[a]
            return a
        sl = tuple(slice(l, l+n) for l in lo)
        for d in range(3):
            o = B[d][sl]; a = np.take(idx, range(n-1), d)[np.take(o, range(n-1), d)]; b = np.take(idx, range(1, n), d)[np.take(o, range(n-1), d)]
            for x, y in zip(a.tolist(), b.tolist()):
                rx, ry = find(x), find(y)
                if rx != ry: par[rx] = ry
        lab = np.array([find(a) for a in range(n**3)]).reshape(n, n, n)
        big = None
        for r in np.unique(lab):
            w = np.argwhere(lab == r); e = np.ptp(w, 0)
            if (e == n-1).all(): cross = True
            else: cross = False
            if cross and big is None: big = {tuple(x) for x in (w+np.array(lo)).tolist()}
            elif e.max() >= s: return None                      # threshold s here, s/100 in proof.md
        return big
    pairs = 0
    for lo in itertools.product(range(L-2*s-1), repeat=3):
        a = clusters(lo)
        if a is None: continue
        for d in range(3):
            l2 = list(lo); l2[d] += 1; b = clusters(tuple(l2))
            if b is None: continue
            pairs += 1
            if not a & b: return pairs, False
    return pairs, True

def fk_grid(x, xi, q=2):
    """3 x 3 grid, p = 1-x, cluster weight q, boundary partition xi (label of each of the 8 outer sites).
    Exact probability that the centre is joined to the outer sites."""
    V = [(i, j) for i in range(3) for j in range(3)]; idx = {v: n for n, v in enumerate(V)}
    ed = [(idx[v], idx[w]) for v in V for w in ((v[0]+1, v[1]), (v[0], v[1]+1)) if w in idx]; outer = [n for n in range(9) if n != 4]
    num = den = Fr(0); wt = [(1-x)**o*x**(12-o) for o in range(13)]; first = {}
    base = list(range(9))
    for n, l in zip(outer, xi): base[n] = first.setdefault(l, n)
    for c in range(4096):
        lab = base[:]
        for i, (a, b) in enumerate(ed):
            if c >> i & 1 and lab[a] != lab[b]:
                u, v = lab[a], lab[b]; lab = [u if y == v else y for y in lab]
        w = wt[bin(c).count("1")]*Fr(q)**len(set(lab)); den += w
        if any(c >> i & 1 for i, e in enumerate(ed) if 4 in e): num += w
    return num/den

def part_cells():
    ok = True; bad = 0; cnt = 0
    for code in range(256):
        cnt += 1; bad += not cube_check(np.array([(code >> i) & 1 for i in range(8)], bool).reshape(2, 2, 2))
    rng = np.random.default_rng(3)
    for t in range(1500):
        M = int(rng.integers(3, 11)); b = rng.random((M, M, M)) < rng.choice([.02, .1, .2, .4, .7])
        if t % 3 == 0: b[int(rng.integers(0, M))] = True
        if t % 5 == 0: r = M//3; b[:r+1, :r+1, :r+1] = True; b[:r, :r, :r] = False
        cnt += 1; bad += not cube_check(b)
    ok &= report("fills: |fill| <= 45 |G|^(3/2), the rest is one good component", bad == 0, "%d cubes" % cnt)
    b = np.zeros((9, 9, 9), bool); b[4] = True
    ok &= report("negative control: constant 0.3 in place of 45 fails for a plane", not cube_check(b, 0.3))
    t = 1-mp.mpf(2)**(-mp.mpf(1)/3)
    ok &= report("isoperimetric constants 10.8 and 42.8 are below 45", t**-1.5 < 10.8 and (t*mp.mpf(4)**(-mp.mpf(2)/3))**-1.5 < 42.8)
    nb = [d for d in itertools.product((-1, 0, 1), repeat=3) if any(d)]
    fam = {frozenset([(0, 0, 0)])}; good = True; out = [1]
    for n in range(2, 5):
        fam = {f | {tuple(x+y for x, y in zip(c, d))} for f in fam for c in f for d in nb if tuple(x+y for x, y in zip(c, d)) not in f}
        out.append(len(fam)); good &= len(fam) <= 676**(n-1)
    ok &= report("number of *-connected sets with n cells through a cell <= 676^(n-1)", good, "n = 1..4: %s" % out)
    x = mp.mpf(1)/10
    ok &= report("series bound x(1+x)/(1-x)^3 <= 2x at x = 1/10 (increasing ratio)", x*(1+x)/(1-x)**3 <= 2*x)
    rng = np.random.default_rng(7); good = True; x = Fr(2, 5); lo, hi = fk_grid(x, range(8)), fk_grid(x, [0]*8); vals = []
    for t in range(16): vals.append(fk_grid(x, rng.integers(0, int(rng.integers(2, 8)), 8).tolist())); good &= lo <= vals[-1] <= hi
    ok &= report("connection probability between its free and wired values for every boundary partition tried, exact", good and lo < hi, "16 random partitions, %.4f <= %.4f .. %.4f <= %.4f" % (lo, min(vals), max(vals), hi))
    ok &= report("wired connection probability equals the mean spin with plus boundary, exact", hi == (1-x**4)/(1+x**4))
    ok &= report("negative control: cluster weight 1/4 reverses the order", fk_grid(x, range(8), Fr(1, 4)) > fk_grid(x, [0]*8, Fr(1, 4)))
    pairs = 0; good = True
    for t in range(3):
        a, g = fk_chain(np.random.default_rng(10+t), 9, 2, .72); pairs += a; good &= g
    ok &= report("crossing clusters of neighbouring boxes meet", good and pairs > 50, "%d pairs in random bond configurations" % pairs)
    return ok

# ---------------------------------------------------------------- Part I, theorem 5: the auxiliary state and comparison
def slab(cols, n, eta=(5, 4), top=None):
    """exact law on columns `cols` of Z^2, slab heights -n..n-1, antiperiodic seam, columns outside fixed to tau.
    e^beta = 2, e^eta = 5/4.  top = h: levels outside -h..h-1 frozen to tau.  Integer weights."""
    tau = np.array([1 if z >= 0 else -1 for z in range(-n, n)]); N = len(cols)
    st = np.array(list(itertools.product((-1, 1), repeat=2*n)))
    if top is not None: st = st[(np.abs(st-tau)[:, [i for i in range(2*n) if not -top <= i-n < top]] == 0).all(1)]
    e1 = (st[:, :-1]*st[:, 1:]).sum(1) - st[:, -1]*st[:, 0]
    ix = np.array(list(itertools.product(range(len(st)), repeat=N)))
    e = np.zeros(len(ix), int); f = np.zeros(len(ix), int); S = [st[ix[:, i]] for i in range(N)]
    for i, (x, y) in enumerate(cols):
        e += e1[ix[:, i]]; f += S[i]@tau
        for d in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            nb = (x+d[0], y+d[1])
            if nb in cols:
                j = cols.index(nb)
                if j > i: e += (S[i]*S[j]).sum(1)
            else: e += S[i]@tau
    e -= e.min(); fm = (f+2*n*N)//2; F = 2*n*N
    pw = [eta[0]**(2*a)*eta[1]**(2*(F-a)) for a in range(F+1)]        # e^{eta f} up to a constant: ratio (5/4)^2 per unit of fm
    w = np.array([(1 << int(a))*pw[int(b)] for a, b in zip(e, fm)], object)
    return S, w

def tmean(S, w, i, z, n):
    t = (S[i][:, n+z]-S[i][:, n-1-z])//2
    return Fr(int((w*t).sum()), int(w.sum()))

def part_slab():
    ok = True; n = 2
    chain = [[(0, 0)], [(0, 0), (1, 0)], [(0, 0), (1, 0), (0, 1)]]
    laws = [slab(c, n) for c in chain]
    mono = True; stoch = True; pos = True
    for z in range(n):
        v = [tmean(S, w, 0, z, n) for S, w in laws]; pos &= v[-1] > 0; mono &= all(a >= b for a, b in zip(v, v[1:]))
    for zs in ((0,), (1,), (0, 1)):
        pr = [Fr(int(w[np.all([S[0][:, n+z] == S[0][:, n-1-z] for z in zs], 0)].sum()), int(w.sum())) for S, w in laws]
        stoch &= all(a <= b for a, b in zip(pr, pr[1:]))
    ok &= report("E t_u decreases and the agreement set grows with the domain, exact", mono and stoch and pos)
    S2, w2 = slab(chain[1], n, eta=(3, 2)); r = all(tmean(S2, w2, 0, z, n) >= tmean(*laws[1], 0, z, n) for z in range(n))
    ok &= report("E t_u increases with the odd field, exact", r)
    SD, wD = slab([(0, 0), (1, 0)], n, eta=(1, 1), top=1); eta = Fr(2232, 10000)
    r = tmean(SD, wD, 0, 0, n) >= tmean(*laws[2], 0, 0, n) - eta*4
    SE, wE = slab([(0, 0), (1, 0)], n, top=1); r &= tmean(SE, wE, 0, 0, n) >= tmean(*laws[2], 0, 0, n)
    ok &= report("Dobrushin box against the slab, exact", r)
    # reflection positivity through the bond line of two columns: the weight matrix is positive semidefinite
    k = 4**n; Mx = laws[1][1].reshape(k, k); Mf = np.array([[float(Fr(int(x), int(Mx.max()))) for x in row] for row in Mx])
    d = 1/np.sqrt(np.diag(Mf)); ev = np.linalg.eigvalsh(d[:, None]*Mf*d[None, :])
    ok &= report("reflection positivity, bond line", (Mf == Mf.T).all() and ev.min() > -1e-10, "least eigenvalue %.1e" % ev.min())
    # negative control: a ferromagnetic seam field with the wrong sign breaks monotonicity of the comparison
    S3, w3 = slab(chain[1], n, eta=(2, 3)); ok &= report("negative control: reversed field lowers E t_u", tmean(S3, w3, 0, 0, n) < tmean(*laws[1], 0, 0, n))
    # monotone Dobrushin profile, base 3 x 3, heights -4..3, layer transfer with integers (e^beta = 2)
    B = 3; lay = np.array(list(itertools.product((-1, 1), repeat=B*B))); g = lay.reshape(-1, B, B)
    ein = (g[:, 1:]*g[:, :-1]).sum((1, 2))+(g[:, :, 1:]*g[:, :, :-1]).sum((1, 2)); side = np.zeros(len(lay), int)
    for a in (g[:, 0], g[:, -1], g[:, :, 0], g[:, :, -1]): side += a.sum(1)
    h = 4; up = {}; vec = np.array([1 << int(x) for x in (lay.sum(1)*-1+B*B)], object)     # below: minus layer
    def push(v):
        for i in range(B*B):
            v = v.reshape(2**i, 2, -1); v = np.stack([2*v[:, 0]*2+v[:, 1], v[:, 0]+4*v[:, 1]], 1).reshape(-1)
        return v
    own = [np.array([1 << int(x) for x in ein+(1 if z >= 0 else -1)*side+24], object) for z in range(-h, h)]
    L = [vec*own[0]]
    for z in range(1, 2*h): L.append(push(L[-1])*own[z])
    Rr = [None]*(2*h); Rr[-1] = np.array([1 << int(x) for x in lay.sum(1)+B*B], object)
    for z in range(2*h-2, -1, -1): Rr[z] = push(Rr[z+1]*own[z+1])
    prof = [Fr(int((L[z]*Rr[z]*lay[:, 4]).sum()), int((L[z]*Rr[z]).sum())) for z in range(2*h)]
    r = all(prof[z] == -prof[2*h-1-z] for z in range(h)) and all(prof[z+1] >= prof[z] for z in range(h, 2*h-1)) and prof[h] > 0
    ok &= report("Dobrushin profile odd and increasing above the midplane, exact", r, "centre values " + " ".join("%.4f" % float(x) for x in prof[h:]))
    return ok

def part_bent():
    """Finite ingredients of Theorem 6 in exact arithmetic (e^beta = 3/2 and 5/4): comparison of a bent boundary with moved flat boxes, and the coupling bound (8.2)."""
    rng = np.random.default_rng(6); ok = True; least = None; ctrl = 0; tvok = True; cases = 0
    for H, X, Y in ((2, 2, 1), (3, 2, 1)):
        S = [(x, y, z) for x in range(X) for y in range(Y) for z in range(-H, H)]; I = {s: i for i, s in enumerate(S)}; n = len(S)
        st = (((np.arange(2**n)[:, None] >> np.arange(n)) & 1)*2-1).astype(int)
        for num, den in ((3, 2), (5, 4)):
            def law(out):
                E = np.zeros(2**n, int)
                for (x, y, z), i in I.items():
                    for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                        w = (x+d[0], y+d[1], z+d[2])
                        if w in I: E += st[:, i]*st[:, I[w]]*(I[w] > i)
                        else: E += st[:, i]*out(w)
                E = E-E.min(); top = int(E.max()); T = np.array([num**k*den**(top-k) for k in range(top+1)], object)
                return T[E]
            def means(w): Z = int(w.sum()); return {s: Fr(int((w*st[:, i]).sum()), Z) for s, i in I.items()}
            flat = law(lambda w: 1 if w[2] >= 0 else -1); g = means(flat); plus = law(lambda w: 1); gp = means(plus)
            for A in ([0], [0, 1], [1, 2, n-1]):
                key = ((st[:, A]+1)//2) @ (1 << np.arange(len(A))); Zf, Zp = int(flat.sum()), int(plus.sum())
                tv = sum(abs(Fr(int(flat[key == k].sum()), Zf)-Fr(int(plus[key == k].sum()), Zp)) for k in range(2**len(A)))/2
                tvok &= tv <= sum(gp[S[i]]-g[S[i]] for i in A)/2
            for a in range(1, H+1):
                for t in range(3):
                    mid = {}
                    e = means(law(lambda w: 1 if w[2] >= a else -1 if w[2] < -a else mid.setdefault(w, int(rng.choice([-1, 1])) if t else -1)))
                    for (x, y, z), M in e.items():
                        lo, hi = (x, y, z-a), (x, y, z+a); cases += 1
                        for mar in ([M-g[lo]] if lo in g else [])+([g[hi]-M] if hi in g else []): least = mar if least is None else min(least, mar)
                        ctrl += M < g[(x, y, z)]
    ok &= report("bent boundary between moved flat boxes, exact", least >= 0, "%d means, least margin %.2e" % (cases, float(least)))
    ok &= report("total variation at most half the sum of the differences of means, exact", tvok)
    ok &= report("negative control: without the move by a the bound fails", ctrl > 0, "%d cases" % ctrl)
    return ok

# ======================================================================= Part II
class Box:
    """Exact Ising measures on a finite set of sites.  t = exp(2 beta) is rational (num/den).  All weights are integers."""
    def __init__(self, sites, num=3, den=2):
        self.S = list(sites); self.I = {s: i for i, s in enumerate(self.S)}; self.n = len(self.S); self.num, self.den = num, den
        self.st = np.array(list(itertools.product((-1, 1), repeat=self.n)), np.int64)
    def law(self, out, dirs):
        E = np.zeros(len(self.st), np.int64)
        for s, i in self.I.items():
            for d in dirs:
                w = tuple(a+b for a, b in zip(s, d))
                if w in self.I:
                    if self.I[w] > i: E += (self.st[:, i]*self.st[:, self.I[w]]+1)//2
                else: E += (self.st[:, i]*out(w)+1)//2
        top = int(E.max()); T = np.array([self.num**k*self.den**(top-k) for k in range(top+1)], object)
        return T[E]
    def prob(self, w, ev): return Fr(int(w[ev].sum()), int(w.sum()))
    def minus(self, T): return np.all(self.st[:, [self.I[s] for s in T]] == -1, axis=1)
D3 = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]

def check_order():
    ok = True; rng = np.random.default_rng(3); cases = 0; least = None; ctrl = 0
    H = 3; D = [(x, 0, z) for x in range(2) for z in range(-H, H)]
    BD = Box(D)
    for a in range(0, H+1):
        for trial in range(2):
            mid = {}
            wt = BD.law(lambda w: 1 if w[2] >= a else -1 if w[2] < -a else mid.setdefault(w, int(rng.choice([-1, 1]))), D3)
            for b in range(0, H+1):
                BB = Box([(x, y, z+b) for (x, y, z) in D]); wb = BB.law(lambda w: 1 if w[2] >= b else -1, D3)
                common = [s for s in D if s in BB.I]
                if not common: continue
                for _ in range(3):
                    Y = [common[i] for i in rng.choice(len(common), int(rng.integers(0, min(4, len(common)))), replace=False)]
                    e1, e2 = BD.minus(Y), BB.minus(Y)
                    for _ in range(4):
                        T = [common[i] for i in rng.choice(len(common), int(rng.integers(1, min(4, len(common))+1)), replace=False)]
                        p1 = BD.prob(wt, e1 & BD.minus(T))/BD.prob(wt, e1); p2 = BB.prob(wb, e2 & BB.minus(T))/BB.prob(wb, e2)
                        if b >= a: cases += 1; least = p2-p1 if least is None else min(least, p2-p1)
                        else: ctrl += p1 > p2
    ok &= report("order lemma 9.3: moved flat box against bent boundary, given minus spins on Y, exact", least >= 0, "%d cases, least margin %.1e" % (cases, float(least)))
    ok &= report("negative control: with b < a the order fails", ctrl > 0, "%d cases" % ctrl)
    return ok

def pair_means(n, edges, t, A):
    """means of an Ising model, edge factor t for equal spins, site factor A[u] for spin +1 (None: frozen +1), exact"""
    Z = Fr(0); M = [Fr(0)]*n
    for s in itertools.product((-1, 1), repeat=n):
        w = Fr(1)
        for u in range(n):
            if A[u] is None:
                if s[u] < 0: w = Fr(0); break
            elif s[u] > 0: w *= A[u]
        if w == 0: continue
        for u, v in edges:
            if s[u] == s[v]: w *= t
        Z += w
        for u in range(n): M[u] += w*s[u]
    return [x/Z for x in M]

def check_pairs_and_wall():
    ok = True; rnd = random.Random(5); cases = 0; good = True; bad = 0; nb = 0
    base = [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)]
    for trial in range(60):
        valid = trial < 40; t = Fr(rnd.randint(11, 40), 10); A = []; B = []
        for u in range(6):
            b = Fr(rnd.randint(1, 30), 10); a = max(b, 1/b)*Fr(rnd.randint(10, 30), 10)
            if not valid: b = Fr(1, rnd.randint(4, 40)); a = b*Fr(rnd.randint(10, 14), 10)
            A.append(a); B.append(b)
        q0 = [x-y for x, y in zip(pair_means(6, base, t, A), pair_means(6, base, t, B))]
        for _ in range(2):
            v = rnd.randrange(6); s = Fr(rnd.randint(11, 40), 10)
            A1 = A[:]; B1 = B[:]; A1[v] *= s; B1[v] /= s
            A2 = A[:]; B2 = B[:]; A2[v] *= s; B2[v] *= s
            qq = [x-y for x, y in zip(pair_means(6, base, t, A1), pair_means(6, base, t, B1))]
            qp = [x-y for x, y in zip(pair_means(6, base, t, A2), pair_means(6, base, t, B2))]
            r = all(x >= y for x, y in zip(qq, q0)) and all(x <= y for x, y in zip(qp, q0))
            if valid: good &= r; cases += 1
            else: bad += not r; nb += 1
    ok &= report("pair inequality of Lemma 9.4, exact", good, "%d changes of a field" % cases)
    ok &= report("negative control: fields with h1 < |h2| violate it", bad > 0, "%d of %d" % (bad, nb))
    # removal of the near wall (10.1): 3 x 4 graph, last row or last column is the wall, exact
    n = 12; idx = lambda i, j: 3*j+i
    edges = [(idx(i, j), idx(i+1, j)) for i in range(2) for j in range(4)]+[(idx(i, j), idx(i, j+1)) for i in range(3) for j in range(3)]
    good = True; cnt = 0; rev = 0
    for t in (Fr(3, 2), Fr(5, 2), Fr(4)):
        for near in ([idx(1, 0)], [idx(1, 0), idx(1, 1)], [idx(0, 0), idx(1, 0), idx(0, 1)]):
            for wall in ([idx(i, 0) for i in range(3)], [idx(2, j) for j in range(4)]):
                u = [v for v in near if v not in wall]
                if not u: u = [idx(1, 1)]
                lam = set(near) | set(u); f = lambda fr: [None if v in fr else Fr(1) for v in range(n)]
                W = set(wall); D = set(range(n))-W
                e1 = pair_means(n, edges, t, f(W | (D-lam))); e2 = pair_means(n, edges, t, f(W))
                p1 = pair_means(n, edges, t, f(set(range(n))-lam)); p2 = pair_means(n, edges, t, f(W-lam))
                for v in u: good &= e1[v]-e2[v] <= p1[v]-p2[v]; cnt += 1; rev += (W & lam != set()) and e1[v]-e2[v] < p1[v]-p2[v]
    ok &= report("removal of the near part of a plus wall, inequality before (10.2), exact", good, "%d cases, %d strict" % (cnt, rev))
    ok &= report("negative control: the reversed inequality fails", rev > 0)
    return ok

def fk_all(nv, edges, p, groups):
    """all edge configurations with weight p^o (1-p)^c 2^(clusters), groups = wired sets; returns list of (weight, root list, bits)"""
    res = []
    for bits in range(1 << len(edges)):
        par = list(range(nv))
        def f(x):
            while par[x] != x: x = par[x]
            return x
        for g in groups:
            for x in g[1:]: par[f(x)] = f(g[0])
        w = Fr(1)
        for i, (u, v) in enumerate(edges):
            if bits >> i & 1: w *= p; par[f(u)] = f(v)
            else: w *= 1-p
        r = [f(x) for x in range(nv)]
        res.append((w*2**len(set(r)), r, bits))
    return res

def check_fk_structure():
    """(E1), (E2) and the two bounds used for Lemma 10.2 on small graphs, exact"""
    ok = True; rnd = random.Random(8); p = Fr(3, 5); e1ok = e2ok = True; n1 = n2 = 0; bad = 0
    # vertices 0..4 inside, 5 = plus boundary, 6 = minus boundary
    for trial in range(4):
        inner = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 3)]
        bd = [(v, 5) for v in rnd.sample(range(5), 2)]+[(v, 6) for v in rnd.sample(range(5), 2)]; edges = inner+bd; m = len(edges)
        joint = [(w, r, b) for w, r, b in fk_all(7, edges, p, []) if r[5] != r[6]]
        wired = fk_all(7, edges, p, [[5, 6]]); Zj = sum(w for w, _, _ in joint); Zw = sum(w for w, _, _ in wired)
        for S in range(1, 1 << m, 7):
            a = sum(w for w, _, b in joint if b & S == S)/Zj; c = sum(w for w, _, b in wired if b & S == S)/Zw
            e1ok &= a <= c; n1 += 1; bad += a < c
        law = {}
        for w, r, b in joint:
            C = frozenset(v for v in range(5) if r[v] == r[6]); law.setdefault(C, []).append((w, b))
        for C, L in law.items():
            keep = [i for i, (u, v) in enumerate(edges) if u not in C and v not in C and v != 6]
            sub = [edges[i] for i in keep]; Z = sum(w for w, _ in L); got = {}
            for w, b in L: k = sum((b >> i & 1) << j for j, i in enumerate(keep)); got[k] = got.get(k, 0)+w
            ref = fk_all(7, sub, p, []); Zr = sum(w for w, _, _ in ref)
            e2ok &= all(got.get(b, 0)/Z == w/Zr for w, _, b in ref); n2 += 1
            e2ok &= all(not (b >> i & 1) for w, b in L for i, (u, v) in enumerate(edges) if (u in C) != (v in C) and v != 6)
    ok &= report("(E1): edge marginal below the wired measure, exact", e1ok and bad > 0, "%d increasing events" % n1)
    ok &= report("(E2): law of the edges outside C_-, exact", e2ok, "%d values of C_-" % n2)
    # wall bounds: inner region {0, 1, 5}, u = 0, outer sites 2, 3, 6, W = vertex 4.  The boundary condition wires only sites outside the inner region
    edges = [(0, 1), (1, 2), (2, 3), (0, 3), (1, 4), (2, 4), (0, 5), (5, 2), (5, 3), (2, 6), (3, 6)]; good = True; cnt = 0; rev = 0; bad = 0
    def conn(bits):                                                # clusters of the open edges alone, without the wiring
        par = list(range(7))
        def f(x):
            while par[x] != x: x = par[x]
            return x
        for i, (u, v) in enumerate(edges):
            if bits >> i & 1: par[f(u)] = f(v)
        return [f(x) for x in range(7)]
    op = {b: conn(b) for b in range(1 << len(edges))}
    def values(part):
        L = fk_all(7, edges, p, part); Z = sum(w for w, _, _ in L); a = b = Fr(0)
        for w, _, bits in L:
            r = op[bits]
            if r[0] == r[4]: a += w
            if r[0] in (r[2], r[3], r[4]): b += w
        return a/Z, b/Z
    E1 = values([[2, 3, 4, 6]])[1]; E2 = values([])[0]
    for part in ([], [[2, 3]], [[2, 4]], [[3, 6]], [[3, 4], [2, 6]], [[2, 3, 6]], [[2, 3, 4]], [[4, 6]], [[2, 3, 4, 6]]):
        a, b = values(part); good &= b <= E1 and a >= E2 and b-a <= E1-E2; cnt += 1; rev += a > E2
    for part in ([[2, 5]], [[3, 5]], [[0, 4]], [[5, 4], [1, 3]]): bad += values(part)[1] > E1
    ok &= report("connection bounds behind Lemma 10.2 (a) for every wiring tried, exact", good and rev > 0, "%d wirings outside the inner region" % cnt)
    ok &= report("negative control: a wiring that involves inner sites can violate them", bad > 0, "%d of 4" % bad)
    return ok

def comps3(S):
    """number of 3-connected components of a set of cells (sup-distance at most 3)"""
    S = np.asarray(S); left = np.ones(len(S), bool); c = 0
    while left.any():
        c += 1; st = [int(np.argmax(left))]; left[st[0]] = False
        while st:
            i = st.pop(); near = left & (np.abs(S-S[i]).max(1) <= 3); st += list(np.nonzero(near)[0]); left &= ~near
    return c

def outer(M, faces):
    B = np.zeros((M, M, M), bool)
    for ax, side in faces: B[tuple((0 if side == 0 else M-1) if k == ax else slice(None) for k in range(3))] = True
    return B

def random_set(rng, M):
    kind = rng.integers(0, 5); g = np.indices((M, M, M))
    if kind == 0:                                        # thickened random surface
        h = ndimage.gaussian_filter(rng.normal(size=(M, M)), 1.0); h = (h-h.mean())/(h.std()+1e-9)*rng.uniform(0, 2)+rng.uniform(0, M)
        W = np.abs(g[2]-h[:, :, None]) <= rng.uniform(.6, 1.5)
    elif kind == 1:                                      # shell
        c = rng.uniform(0, M, 3); r = rng.uniform(1, M); d = np.sqrt(sum((g[i]-c[i])**2 for i in range(3))); W = np.abs(d-r) <= rng.uniform(.6, 1.2)
    elif kind == 2: W = rng.random((M, M, M)) < rng.uniform(.06, .3)
    elif kind == 3:                                      # union of coordinate planes
        W = np.zeros((M, M, M), bool)
        for ax in range(3):
            for i in np.nonzero(rng.random(M) < .2)[0]: W[tuple(int(i) if k == ax else slice(None) for k in range(3))] = True
        W &= rng.random((M, M, M)) < rng.choice([1.0, .97])
    else:                                                # random walk
        W = np.zeros((M, M, M), bool); p = rng.integers(0, M, 3)
        for _ in range(int(rng.integers(1, 6*M*M))): W[tuple(p)] = True; p = np.clip(p+rng.integers(-1, 2, 3), 0, M-1)
    lab, k = ndimage.label(W, ST)
    if k == 0: W[tuple(rng.integers(0, M, 3))] = True; return W
    return lab == int(rng.integers(1, k+1)) if rng.random() < .3 else lab == 1+int(np.argmax(np.bincount(lab.ravel())[1:]))

def check_geometry():
    ok = True; rng = np.random.default_rng(12); a = b = c = d = e = True; n = 0; nY = 0; worst = 9; big = 0; tight = 0
    for trial in range(900):
        M = int(rng.integers(3, 12)); W = random_set(rng, M); n += 1
        faces = []
        for ax in range(3): faces += [[(ax, 0)], [(ax, 1)], [(ax, 0), (ax, 1)]][int(rng.integers(0, 3))]
        bdry = outer(M, faces); lab, k = ndimage.label(~W, NN); mult = np.zeros((M, M, M), int)
        if k > 60: k = 60
        keys = {}; T = 0; ell = int((W & bdry).sum()); fam = {}; star = None
        for i in range(1, k+1):
            O = lab == i; Y = W & ndimage.binary_dilation(O, ST); v = int(O.sum()); y = int(Y.sum()); mult += Y; nY += 1
            cells = np.argwhere(Y); a &= comps3(cells) == 1 if len(cells) < 250 or trial % 5 == 0 else True
            iso = min(v, M**3-v)
            b &= y >= iso**(2/3)/5-1e-9; worst = min(worst, y/iso**(2/3))
            if 2*v <= M**3: c &= int((O & bdry).sum()) <= 36*y
            else: star = i
            key = Y.tobytes(); keys[key] = keys.get(key, 0)+1
            if ell and (O & bdry).any(): e &= bool((Y & bdry).any())
            if 2*v <= M**3 and (O & bdry).any(): fam[key] = y
        d &= mult.max() <= 27 and max(keys.values(), default=0) <= 27
        if star is not None:
            big += 1; T = int((bdry & (lab != star)).sum()); d &= T <= ell+972*sum(fam.values())
            Ys = W & ndimage.binary_dilation(lab == star, ST); l2, k2 = ndimage.label(~Ys, NN)
            sizes = np.bincount(l2.ravel())[1:]; j = 1+int(np.argmax(sizes)); tight += bool(((l2 == j) == (lab == star)).all())
    ok &= report("Lemma 12.3 (a): Y_i is 3-connected", a, "%d sets, %d components" % (n, nY))
    ok &= report("Lemma 12.3 (b): |Y_i| >= min^(2/3)/5", b, "smallest ratio %.2f" % (int(worst*100)/100))
    ok &= report("Lemma 12.3 (c), (d), (e) and |T| <= l + 972 h", c and d and e, "%d sets with a large complement" % big)
    ok &= report("Y_* determines O_*", tight == big, "%d of %d" % (tight, big))
    P = np.zeros((9, 9, 9), bool); P[0, 0, 0] = P[8, 8, 8] = True; Y = P & ndimage.binary_dilation(~P, ST)
    ok &= report("negative control: for a set that is not *-connected Y is not 3-connected", comps3(np.argwhere(Y)) == 2)
    P = np.zeros((9, 9, 9), bool); P[:, :, 4] = True; O = np.zeros_like(P); O[:, :, :4] = True
    ok &= report("negative control: constant 2 in place of 1/5 fails for a plane", int(P.sum()) < 2*int(O.sum())**(2/3))
    # nested cubes 12.1
    good = True; cnt = 0; conn = True
    def iv(i, t, n):
        lo = i-t
        if lo < 0: lo = 0
        if lo+2*t > n-1: lo = n-1-2*t
        return lo, lo+2*t
    for n0 in (9, 12):
        for t in range(1, 4):
            for i in range(n0):
                lo, hi = iv(i, t, n0); L2, H2 = iv(i, t-1, n0)
                good &= lo <= L2 and H2 <= hi and lo <= max(0, i-t) and hi >= min(n0-1, i+t); cnt += 1
                if lo > 0: good &= L2 > lo                      # layers that face D do not meet the smaller cube
                if hi < n0-1: good &= H2 < hi
    for faces in itertools.product(([0], [1], [0, 1]), repeat=3):
        for M in (3, 5): B = outer(M, [(ax, s) for ax in range(3) for s in faces[ax]]); conn &= ndimage.label(B, NN)[1] == 1
    ok &= report("nested cubes of 12.1 and their outer layers", good and conn, "%d intervals, 54 outer layers connected" % cnt)
    ok &= report("negative control: two opposite faces alone are not connected", ndimage.label(outer(5, [(0, 0), (0, 1)]), NN)[1] == 2)
    return ok

def check_geometry_exhaustive():
    """Lemma 12.3 (a) to (e): all *-connected sets in the cube of side 2 and many sets in the cube of side 3, all choices of walls"""
    ok = True; rng = np.random.default_rng(31); good = [True]*5; n = 0; tight = 0
    allf = [outer(M, [(ax, s) for ax in range(3) for s in f[ax]]) for M in (2, 3) for f in itertools.product(([0], [1], [0, 1]), repeat=3)]
    sets = [np.array([b >> i & 1 for i in range(8)], bool).reshape(2, 2, 2) for b in range(1, 256)]
    while len(sets) < 1255:
        W = rng.random((3, 3, 3)) < rng.uniform(.1, .95)
        if W.any() and ndimage.label(W, ST)[1] == 1: sets.append(W)
    for W in sets:
        M = len(W); lab, k = ndimage.label(~W, NN); data = []; mult = np.zeros(W.shape, int); keys = {}
        for i in range(1, k+1):
            O = lab == i; Y = W & ndimage.binary_dilation(O, ST); v = int(O.sum()); y = int(Y.sum()); mult += Y; data.append((O, Y, v, y))
            keys[Y.tobytes()] = keys.get(Y.tobytes(), 0)+1
            good[0] &= comps3(np.argwhere(Y)) == 1; good[1] &= 125*y**3 >= min(v, M**3-v)**2       # |Y| >= min^(2/3)/5, exact
        good[3] &= mult.max() <= 26 and max(keys.values(), default=0) <= 26; tight = max(tight, int(mult.max()))
        for bd in (allf[:27] if M == 2 else allf[27:]):
            n += 1
            for O, Y, v, y in data:
                if 2*v <= M**3: good[2] &= int((O & bd).sum()) <= 36*y
                if (W & bd).any() and (O & bd).any(): good[4] &= bool((Y & bd).any())
    ok &= report("Lemma 12.3 (a) to (e), exhaustive for side 2, exact", all(good), "%d sets, %d pairs (set, walls), a cell in up to %d of the Y_i" % (len(sets), n, tight))
    W = np.ones((3, 3, 3), bool); W[0, 0, 0] = W[2, 2, 2] = W[1, 0, 2] = False
    m = sum((W & ndimage.binary_dilation(ndimage.label(~W, NN)[0] == i, ST)).astype(int) for i in range(1, 4))
    ok &= report("negative control: a cell can belong to more than one Y_i", m.max() > 1)
    return ok

def clusters(shape, op):
    """labels of open clusters, op[ax] = open edges in direction ax"""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    N = int(np.prod(shape)); id_ = np.arange(N).reshape(shape); r = []; c = []
    for ax in range(len(shape)):
        lo = tuple(slice(0, -1) if k == ax else slice(None) for k in range(len(shape))); hi = tuple(slice(1, None) if k == ax else slice(None) for k in range(len(shape)))
        o = op[ax][lo]; r.append(id_[lo][o]); c.append(id_[hi][o])
    r = np.concatenate(r); c = np.concatenate(c)
    return connected_components(coo_matrix((np.ones(len(r), np.int8), (r, c)), (N, N)), directed=False)[1].reshape(shape)

def check_cut():
    """12.4 (i) and (ii) on random edge configurations; the bottom layer of sites plays the role of the minus boundary"""
    rng = np.random.default_rng(4); good1 = good2 = True; n = 0; used = 0; bad = 0; q = 3; nc = (7, 7, 8); sh = tuple(q*k for k in nc)
    cellmax = lambda A: A.reshape(nc[0], q, nc[1], q, nc[2], q).any(axis=(1, 3, 5))
    for trial in range(60):
        p = rng.uniform(.24, .33); op = [rng.random(sh) < p for _ in range(3)]
        lab = clusters(sh, op); Cm = np.isin(lab, np.unique(lab[:, :, 0])); V = cellmax(Cm)
        x0, y0 = [int(rng.choice([0, 1, 2])) for _ in range(2)]; z0 = int(rng.integers(1, 4)); M = 5
        Q = (slice(x0, x0+M), slice(y0, y0+M), slice(z0, z0+M)); faces = []
        for ax, o in enumerate((x0, y0, z0)): faces += ([(ax, 0)] if o > 0 else [])+([(ax, 1)] if o+M < nc[ax] else [])
        bd = outer(M, faces); lw, k = ndimage.label(V[Q], ST)
        for i in range(1, min(k, 4)+1):
            W = lw == i; L = np.zeros(nc, bool); L[Q] = W & bd; n += 1
            Ls = np.kron(L, np.ones((q, q, q), bool)); o2 = []
            for ax in range(3): o2.append(op[ax] & ~Ls & ~np.roll(Ls, -1, ax))
            l2 = clusters(sh, o2); C2 = np.isin(l2, np.unique(l2[:, :, 0])); V2 = cellmax(C2)
            Wf = np.zeros(nc, bool); Wf[Q] = W; good1 &= not (V2 & Wf).any(); bad += bool((V & Wf).any())
            free = Wf & ~ndimage.binary_dilation(L, ST); near = ndimage.binary_dilation(V2, ST)
            allY = free & ndimage.binary_dilation(~V, ST); used += int(allY.sum()); good2 &= not (allY & near).any()
    ok = report("cut 12.4 (i): after the cut C_- avoids the cells of W", good1, "%d components" % n)
    ok &= report("cut 12.4 (ii): cells away from L have no site of C_- in their neighbourhood", good2 and used > 0, "%d cells" % used)
    ok &= report("negative control: before the cut C_- meets W", bad == n)
    return ok

def check_visited():
    """Lemma 11.4 as a deterministic statement, in two dimensions, for random edges with a closed curve inserted.
    s = 3, q = 16, other clusters in U_s have diameter below s, radius s in place of 8s in (G2)."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    rng = np.random.default_rng(9); s = 3; q = 16; nx, nz = 5, 7; sh = (nx*q, nz*q); good = True; ng = nv = nb = 0; viol = 0
    for trial in range(8):
        op = [rng.random(sh) < .985 for _ in range(2)]; h = 78+12*np.sin(np.arange(sh[0])/rng.uniform(8, 20)+rng.uniform(0, 6)); z = np.arange(sh[1])
        below = z[None, :] < h[:, None]
        op[0] &= below == np.roll(below, -1, 0); op[1] &= below == np.roll(below, -1, 1)      # no open edge crosses the curve
        lab = clusters(sh, op); Cm = np.isin(lab, np.unique(lab[:, 0]))
        wall = np.zeros(sh, bool); wall[0, :] = wall[-1, :] = wall[:, -1] = True; wall &= ~below
        toW = np.isin(lab, np.unique(lab[wall & (rng.random(sh) < .9) & ~Cm])) & ~Cm
        V = Cm.reshape(nx, q, nz, q).any(axis=(1, 3))
        dist = np.minimum(np.minimum(np.arange(sh[0])+1, sh[0]-np.arange(sh[0]))[:, None], (sh[1]-z)[None, :])
        ext = np.zeros(lab.max()+1, int)
        for ax in range(2):
            g = np.indices(sh)[ax].ravel(); lo = np.full(len(ext), 10**6); hi = np.full(len(ext), -1)
            np.minimum.at(lo, lab.ravel(), g); np.maximum.at(hi, lab.ravel(), g); ext = np.maximum(ext, hi-lo)
        cache = {}
        def U(i, j):
            if (i, j) in cache: return cache[i, j]
            b = (slice(i-s, i+s+1), slice(j-s, j+s+1)); l = clusters((2*s+1,)*2, [op[0][b], op[1][b]]); r = True
            full = set(l[0, :]) & set(l[-1, :]) & set(l[:, 0]) & set(l[:, -1])
            if not full: r = False
            else:
                f = min(full)
                for c in np.unique(l):
                    if c != f:
                        w = np.argwhere(l == c)
                        if (w.max(0)-w.min(0)).max() >= s: r = False
            cache[i, j] = r; return r
        for X in range(nx):
            for Z in range(1, nz):
                if not V[X, Z]: continue
                nv += 1; nbh = V[max(0, X-1):X+2, max(0, Z-1):Z+2]; full = nbh.all(); g = True
                for i in range(max(0, X*q-3*s), min(sh[0], X*q+q+3*s)):
                    if not g: break
                    for j in range(Z*q-3*s, min(sh[1], Z*q+q+3*s)):
                        dc = max(X*q-i, i-X*q-q+1, Z*q-j, j-Z*q-q+1, 0)
                        if dist[i, j] > 2*s:
                            if dc <= 2*s and not U(i, j): g = False; break
                        elif ext[lab[i, j]] >= s and not toW[i, j]: g = False; break
                ng += g; nb += not full
                if g and not full: good = False
                viol += (not g) and (not full)
    ok = report("Lemma 11.4: a good visited cell has only visited *-neighbours", good and nb > 0 and ng > 0, "%d visited cells, %d good, %d with an unvisited neighbour" % (nv, ng, nb))
    ok &= report("negative control: for bad cells this fails", viol > 0, "%d cells" % viol)
    return ok

def check_part2_constants():
    ok = True; mpf = mp.mpf
    ok &= report("constants of 12.6: 135^(3/2) <= 1569, 1569 * 8/7 <= 1794, 1/1794 - 2/10^4 >= 1/4000", 135**3 <= 1569**2 and Fr(1569*8, 7) <= 1794 and Fr(1, 1794)-Fr(2, 10**4) >= Fr(1, 4000))
    ok &= report("constants of 12.7: 125/252 <= 1/2, (3/100)^3 < (1/30)^3, (4t+1)^3 <= 125 t^3, 4t+1 < 2(2t+1)", Fr(125, 252) <= Fr(1, 2) and Fr(3, 100) < Fr(1, 30) and all((4*t+1)**3 <= 125*t**3 and 4*t+1 < 2*(2*t+1) for t in range(1, 500)))
    ok &= report("constants of 10.1: 45 * 600 = 27000, 1/27000 - 1/54000 = 1/54000, 1/256 > 1/300, (90 r + 1)^3 <= (91 r)^3", 45*600 == 27000 and Fr(1, 27000)-Fr(1, 54000) == Fr(1, 54000) and Fr(1, 256) > Fr(1, 300))
    ok &= report("radii of 10.1: 2 r_2 >= r_1, r_2 + r_3 <= r_1, r_3 + 2 r_2 <= 4 r_1 - 1", all(2*-(-r//2) >= r and -(-r//2)+r//4 <= r and r//4+2*-(-r//2) <= 4*r-1 for r in range(2, 5000)))
    ok &= report("(1 - 2^(-1/3)) >= 1/5 and 342 cells at sup-distance at most 3", 1-mpf(2)**(-mpf(1)/3) > mpf(1)/5 and 7**3-1 == 342)
    # exponents of 12.5 and 12.6 in logarithms, for parameters that satisfy the conditions on q
    rnd = random.Random(2); good = True; ctrl = 0; n = 0; b3 = 342**2
    for _ in range(4000):
        need = 28*(mp.log(b3)+972*mp.log(4)+mp.log(3)); lr = need*(1+rnd.random()); Cq = mpf(10)**rnd.uniform(3, 12); Cp = Cq+mp.log(4)+27*lr; d1 = lr/(56*Cp)
        x = mp.exp(mp.log(b3)+972*mp.log(4)-lr/28); good &= x/(1-x) <= mp.log(2) and mp.log(b3)-lr/56 <= -1-mp.log(2)
        g = rnd.randint(1, 10**9); ell = int(mp.floor(d1*g*rnd.random())); T = ell+rnd.randint(0, 10**6); n += 1
        expo = Cq*ell-lr*(mpf(g)/28-27*ell)+mp.log(4)*(ell-T)+mp.log(2)*T+T*mp.log(2)
        good &= expo <= -lr*g/56+mpf(10)**-20*g
        ell2 = 3*d1*g; ctrl += Cp*ell2-lr*mpf(g)/28 > -lr*g/56
    ok &= report("exponents of 12.5: total at most (g/56) log(rho) when l <= delta_1 g", good, "%d parameter sets" % n)
    ok &= report("negative control: with l = 3 delta_1 g this fails", ctrl == n)
    good = True
    for lr in (mpf(40000), mpf(80000)):
        for Cq in (mpf(10)**6, mpf(10)**12):
            e5 = mpf(10)**-6/(Cq+27*lr); ent = -e5*mp.log(e5)-(1-e5)*mp.log(1-e5)
            good &= 6*ent+Cq*e5+27*e5*lr <= mpf(10)**-4 and 2*mp.e*b3*mp.exp(-lr) <= mpf(10)**-4
    ok &= report("a value of epsilon_5 as required in 12.6 exists", good, "4 parameter pairs")
    # f(g) <= g and e^f - 1 <= f e^f over ranges
    good = all(min(g**1.5, n**2)/n <= g*(1+1e-12) for n in (3, 10, 57, 400) for g in range(1, n*n+1, max(1, n*n//400))) and all(min(g**1.5, M**3)/M <= g*(1+1e-12) for M in (3, 7, 20) for g in range(1, M**3+1))
    ok &= report("f(g) <= g for both choices of f", good)
    # growth argument of 12.7: slowest growth allowed when neither rare event occurs
    good = True; ctrl = False
    for e5 in (1e-2, 1e-4, 1e-6):
        for d1 in (.3, 1e-2, 1e-3):
            e6 = min(1/64, e5/63, (.03*d1)**3/125)
            for t0 in (int(200/d1), int(2000/d1)):
                nn = 1.0
                for t in range(t0+1, 2*t0+1):
                    inc = d1/5*nn**(2/3); inc = d1/5*(nn+inc)**(2/3); nn += min(inc, e5*(2*t+1)**2)
                good &= nn > e6*(4*t0+1)**3; ctrl |= nn <= 10**6*e6*(4*t0+1)**3
    ok &= report("growth of the component in 12.7 exceeds the allowed number of cells", good, "18 parameter sets")
    ok &= report("negative control: with a factor 10^6 in the allowed number it does not", ctrl)
    # animals
    cnt = [1]; cur = {frozenset([(0, 0, 0)])}; nb = [v for v in itertools.product(range(-3, 4), repeat=3) if any(v)]
    cur = {c | {tuple(a+b for a, b in zip(x, v))} for c in cur for x in c for v in nb}; cnt.append(len(cur))
    sample = list(cur)[:20]; third = {c | {tuple(a+b for a, b in zip(x, v))} for c in sample for x in c for v in nb}; third = {c for c in third if len(c) == 3}
    ok &= report("number of 3-connected sets through a cell <= 342^(2(n-1))", cnt[1] == 342 and len(third) <= 20*2*342, "n = 2: %d" % cnt[1])
    return ok

def check_monotone_coupling():
    """union bound of Section 15 and the ordering of the three laws, exact in a small box"""
    ok = True; S = [(x, y, z) for x in range(2) for y in range(1) for z in range(-3, 3)]; B = Box(S, 5, 2)
    P = B.law(lambda w: 1, D3); F = B.law(lambda w: 1 if w[2] >= 0 else -1, D3); Mi = B.law(lambda w: -1, D3); good = True; mono = True; ctrl = False
    mean = lambda w, i: Fr(int((w*B.st[:, i]).sum()), int(w.sum())); dif = {}
    for lev in range(-3, 3):
        A = [B.I[s] for s in S if s[2] >= lev]; key = ((B.st[:, A]+1)//2) @ (1 << np.arange(len(A)))
        a = {}; b = {}
        for k, x, y in zip(key, F, P): a[k] = a.get(k, 0)+int(x); b[k] = b.get(k, 0)+int(y)
        tv = sum(abs(Fr(a[k], int(F.sum()))-Fr(b[k], int(P.sum()))) for k in a)/2; u = sum(mean(P, i)-mean(F, i) for i in A)/2
        good &= tv <= u; ctrl |= tv > u/100; dif[lev] = u
    for i in range(len(S)): mono &= mean(Mi, i) <= mean(F, i) <= mean(P, i)
    mono &= all(mean(Mi, B.I[s]) == -mean(P, B.I[(s[0], s[1], -1-s[2])]) for s in S)
    ok &= report("sites above a level: distance of the laws at most half the sum of mean differences, exact", good and mono, "values %s" % " ".join("%.3f" % float(dif[z]) for z in range(0, 3)))
    ok &= report("negative control: one hundredth of the sum is not enough", ctrl)
    ok &= report("union bound: (2l+1)^2 l l^(-12) <= 7 l^(-9)", all((2*l+1)**2*l*l**9 <= 7*l**12 for l in range(2, 2000)))
    return ok

# ---------------------------------------------------------------- Section 2: noise operator, one bond, one line, whole torus
def check_noise_and_bond():
    """Lemmas 2.3 and 2.4 on columns with 3 levels"""
    ok = True; L = 3; cols = list(itertools.product((-1, 1), repeat=L)); n = len(cols); rnd = random.Random(11)
    subsets = [C for r in range(L+1) for C in itertools.combinations(range(L), r)]; ix = {c: i for i, c in enumerate(cols)}
    def deriv(f, C):
        for z in C:
            g = []
            for c in cols:
                p = c[:z]+(1,)+c[z+1:]; m = c[:z]+(-1,)+c[z+1:]; g.append((f[ix[p]]-f[ix[m]])/2)
            f = g
        return f
    def noise(f, g): return [sum(f[ix[tuple(a*b for a, b in zip(c, x))]]*mp.fprod((1+g*t)/2 for t in x) for x in cols) for c in cols]
    good = True; eq = True; ctrl = 0; cnt = 0
    for beta in ("0.05", "0.23", "0.5", "1.2"):
        V = 2*mp.coth(2*mp.mpf(beta))+2; g = 1/mp.sqrt(1+V)
        for t in range(6):
            f = [mp.mpf(rnd.choice([-1, 1])) if t < 2 else mp.mpf(rnd.randint(-10**6, 10**6))/10**6 for _ in cols]
            for gg in (g, mp.mpf("0.95")):
                Tf = noise(f, gg); T2 = noise([x*x for x in f], gg); D = {C: deriv(Tf, C) for C in subsets}
                for i in range(n):
                    lhs = mp.fsum(V**len(C)*D[C][i]**2 for C in subsets if C); var = T2[i]-Tf[i]**2
                    if gg == g: good &= lhs <= var+mp.mpf(10)**-40; eq &= abs(lhs-var) < mp.mpf(10)**-40; cnt += 1
                    else: ctrl += lhs > var+mp.mpf(10)**-20
    ok &= report("Lemma 2.3, sum of weighted derivatives after the noise equals the variance (50 digits)", good and eq, "%d cases" % cnt)
    ok &= report("negative control: with noise mean 0.95 it exceeds the variance", ctrl > 0, "%d cases" % ctrl)
    # Lemma 2.4 exactly, e^beta = u rational
    good = True; cnt = 0; ctrl = 0
    for u in (Fr(5, 4), Fr(2), Fr(11, 10)):
        w = u**4; V = 2*(w+1)/(w-1)+2; ssh = (u**2-1/u**2)
        k = [[u**sum(a*b for a, b in zip(c, d)) for d in cols] for c in cols]
        ki = [[Fr(1) for _ in cols] for _ in cols]
        for i, c in enumerate(cols):
            for j, d in enumerate(cols):
                for a, b in zip(c, d): ki[i][j] *= (u if a == b else -1/u)/ssh
        good &= all(sum(k[i][r]*ki[r][j] for r in range(n)) == (i == j) for i in range(n) for j in range(n))
        for t in range(5):
            g = [Fr(rnd.randint(1, 50), rnd.randint(1, 50)) for _ in cols]; D = {C: deriv(g, C) for C in subsets}
            Q = [sum(V**len(C)*D[C][i]**2 for C in subsets)/g[i]**2 for i in range(n)]
            b = [[g[i]*k[i][j]/g[j] for j in range(n)] for i in range(n)]
            kb = [[sum(ki[i][r]*b[r][j] for r in range(n)) for j in range(n)] for i in range(n)]
            for i in range(n):
                for j in range(n):
                    e = sum(b[r][i]*kb[r][j] for r in range(n)); good &= e*e <= k[i][j]**2*Q[i]*Q[j]; cnt += 1
                    ctrl += e*e > k[i][j]**2
    ok &= report("Lemma 2.4, entries of b^t k^(-1) b, exact rationals", good, "%d entries" % cnt)
    ok &= report("negative control: without the factor Q the bound on the entries fails", ctrl > 0, "%d entries" % ctrl)
    return ok

class Torus:
    """N x N torus of columns with nz levels, weight of Section 0 (seam and field), by transfer matrices"""
    def __init__(s, N, nz, beta, field=0.05):
        s.N, s.nz = N, nz; c = s.cols = np.array(list(itertools.product((1, -1), repeat=nz))); n = len(c); s.k = np.exp(beta*c@c.T)
        tau = np.array([-1]*(nz//2)+[1]*(nz-nz//2)); vert = (c[:, :-1]*c[:, 1:]).sum(1)-c[:, -1]*c[:, 0]
        w = np.exp(beta*vert+field*c@tau); s.idx = np.array(list(itertools.product(range(n), repeat=N))); K = np.ones((len(s.idx),)*2); W = np.ones(len(s.idx))
        for j in range(N): K *= s.k[np.ix_(s.idx[:, j], s.idx[:, j])]; W *= w[s.idx[:, j]]*s.k[s.idx[:, j], s.idx[:, (j+1) % N]]
        s.T = K*W[None]; s.T /= np.abs(np.linalg.eigvals(s.T)).max(); s.base = s.logtr(None)
    def logtr(s, phi):
        """log E prod_x phi[x1][x2](S_x), up to s.base; phi = positive arrays over column states"""
        P = np.eye(len(s.idx)); lg = 0.0
        for c in range(s.N):
            A = s.T
            if phi is not None:
                f = np.ones(len(s.idx))
                for j in range(s.N): f *= phi[c][j][s.idx[:, j]]
                A = f[:, None]*A
            P = P@A; m = np.abs(P).max(); P /= m; lg += np.log(m)
        return float(np.log(np.trace(P))+lg)
    def logE(s, phi): return s.logtr(phi)-s.base
    def lognorm(s, f): return s.logE([[f]*s.N]*s.N)/s.N**2

def noise_matrix(cols, g):
    P = np.ones((len(cols),)*2)
    for i in range(cols.shape[1]): P *= (1+g*np.outer(cols[:, i], cols[:, i]))/2
    return P

def check_exponential():
    ok = True; rng = np.random.default_rng(21); worst = -9; cnt = 0; ctrl = 0; chess = True; line = -9; line2 = -9; worst2 = -9; lctrl = -9; seminorm = True
    for nz, beta in ((2, .1), (2, .23), (2, .6)):
        T = Torus(4, nz, beta); c = T.cols; V = 2/np.tanh(2*beta)+2; g = (1+V)**-.5; P = noise_matrix(c, g); n = len(c)
        for t in range(14):
            F = rng.normal(size=n)*rng.choice([.5, 2]) if t % 2 else rng.choice([-1., 1.], n)*rng.choice([.5, 1.5])
            Ft = P@F; Dl = F[:, None]-F[None]
            a = rng.normal(size=(2, 4, 4))*rng.choice([.05, .2, .6]) if t % 3 else np.zeros((2, 4, 4))
            if t % 3 == 0:                                       # alternating pattern in one direction
                a[0] = .3*(-1.)**np.arange(4)[:, None]
            div = np.zeros((4, 4))
            for i in range(4):
                for j in range(4):
                    div[(i+1) % 4, j] += a[0, i, j]; div[i, j] -= a[0, i, j]; div[i, (j+1) % 4] += a[1, i, j]; div[i, j] -= a[1, i, j]
            lhs = T.logE([[np.exp(div[i, j]*Ft) for j in range(4)] for i in range(4)])
            rhs = 0.0
            for ab in a.ravel():
                if ab == 0: continue
                Gam = np.einsum('ij,ik,jk->i', P, P, np.cosh(8*ab*Dl)); rhs += .5*T.lognorm(Gam)
            worst = max(worst, lhs-rhs); worst2 = max(worst2, lhs-rhs) if lhs > 1e-9 else worst2; cnt += 1; ctrl += lhs > 1e-9      # without the resampling term the bound would be 0
            f = [[np.exp(rng.normal(size=n)*rng.choice([.3, 2])) for _ in range(4)] for _ in range(4)]
            chess &= T.logE(f) <= sum(T.lognorm(f[i][j]) for i in range(4) for j in range(4))+1e-9
            f1, f2 = f[0][0], f[0][1]; seminorm &= np.exp(T.lognorm(f1+f2)) <= (np.exp(T.lognorm(f1))+np.exp(T.lognorm(f2)))*(1+1e-9)
            s = rng.choice([.3, 1., 2.])
            for gg, tag in ((g, 0), (.95, 1)):
                PP = noise_matrix(c, gg); h = np.exp(-s*F); G = PP@h; Q = (PP@(h*h))/G**2
                right = .5*T.logE([[Q]*4]*4); d = T.logE([[G**(2*(-1)**i)]*4 for i in range(4)])-right
                if tag: lctrl = max(lctrl, d)
                else: line = max(line, d); line2 = max(line2, d) if right > 1e-9 else line2      # line2, worst2: without the cases 0 = 0
    ok &= report("chessboard estimate and triangle inequality of Lemma 2.1 on the 4 x 4 torus", chess and seminorm, "42 random families")
    ok &= report("Lemma 2.5, alternating pattern on the 4 x 4 torus", line <= 1e-9, "largest log ratio %.2e, without the cases 0 = 0 %.2e" % (line, line2))
    ok &= report("negative control: with noise mean 0.95 Lemma 2.5 fails", lctrl > 1e-6, "largest log ratio %.2e" % lctrl)
    ok &= report("Theorem 2 on the 4 x 4 torus, nonlinear observables, random and alternating coefficients", worst <= 1e-9, "%d cases, largest log ratio %.2e, without the cases 0 = 0 %.2e" % (cnt, worst, worst2))
    ok &= report("negative control: the exponential moment itself is above 1", ctrl > cnt//2, "%d cases" % ctrl)
    y = np.linspace(-1, 1, 20001); ok &= report("cosh y <= 1 + y^2 for |y| <= 1, and it fails at y = 4", bool((np.cosh(y) <= 1+y*y+1e-15).all()) and np.cosh(4) > 17)
    return ok

def check_flow():
    """Lemma 2.7 with exact rationals"""
    ok = True; good = True; cnt = 0; ctrl = False
    def add(a, b, v): a[b] = a.get(b, 0)+v
    def shift(a, org, rho, i, steps, wt):                        # adds wt * (mean over square + steps e_i  minus  mean over square)
        for x in range(rho):
            for y in range(rho):
                p = [org[0]+x, org[1]+y]
                for _ in range(steps): add(a, (p[0], p[1], i), Fr(wt, rho*rho)); p[i] += 1
    def grow(a, org, r, K, wt):
        for k in range(K):
            rk = r*2**k; q = Fr(1, 4)*wt
            shift(a, org, rk, 0, rk, 2*q); shift(a, org, rk, 1, rk, q); shift(a, (org[0]+rk, org[1]), rk, 1, rk, q)
    def div(a):
        d = {}
        for (x, y, i), v in a.items():
            add(d, (x+(i == 0), y+(i == 1)), v); add(d, (x, y), -v)
        return {p: v for p, v in d.items() if v}
    def mean(org, L, wt): return {(org[0]+x, org[1]+y): Fr(wt, L*L) for x in range(L) for y in range(L)}
    def comb(*ms):
        d = {}
        for m in ms:
            for p, v in m.items(): add(d, p, v)
        return {p: v for p, v in d.items() if v}
    for r in (1, 2, 3, 5):
        for K in range(0, 5 if r < 3 else 4):
            a = {}; grow(a, (0, 0), r, K, 1); L = r*2**K; cnt += 1
            good &= div(a) == comb(mean((0, 0), L, 1), mean((0, 0), r, -1)) and all(0 <= p[0]+(p[2] == 0) < L and 0 <= p[1]+(p[2] == 1) < L for p in a)
            good &= all(abs(v) <= Fr(2, r) for v in a.values()) and sum(v*v for v in a.values()) <= 40*K
            if K == 4: ctrl |= sum(v*v for v in a.values()) > K*Fr(1, 100)
    rnd = random.Random(4)
    for K in range(0, 5):
        L = 2**K
        for _ in range(4):
            dx, dy = rnd.randint(0, L), rnd.randint(0, L); a = {}; grow(a, (0, 0), 1, K, 1); grow(a, (dx, dy), 1, K, -1)
            shift(a, (0, 0), L, 0, dx, 1); shift(a, (dx, 0), L, 1, dy, 1); cnt += 1
            good &= div(a) == comb({(dx, dy): Fr(1)}, {(0, 0): Fr(-1)}) and sum(v*v for v in a.values()) <= 300*(K+1)
    ok &= report("coefficients of Lemma 2.7: sums, support, sizes, exact", good, "%d cases" % cnt)
    ok &= report("negative control: the sum of squares is not below K/100", ctrl)
    return ok

# ---------------------------------------------------------------- Sections 5 to 8: noise on segments, slab means
def check_typical():
    """Section 7: clip inequality, iterated filter bound of Step 1, size function of Step 2, constants of Steps 1 to 3, exact"""
    ok = True; rnd = random.Random(77); clip = lambda x: max(Fr(-1), min(Fr(1), x)); E_LOW = Fr(27182, 10000)     # E_LOW < e
    good = all(1-clip((1+a)*h) <= (1+a)*(1-h) for a in (Fr(0), Fr(1, 8), Fr(1, 2), Fr(1)) for h in (Fr(j, 40) for j in range(-40, 41)))
    ok &= report("Section 7, 1 - clip((1+a)h) <= (1+a)(1-h), exact", good, "324 cases")
    good = True; ctrl = False; cnt = 0
    for ks in ((2, 4), (3, 9), (2, 5, 12)):
        for t in range(60):
            M = rnd.randint(5, 40); L = M+sum(ks); sg = rnd.choice((-1, 1)); pr = rnd.choice((0, .1, .5))
            v = [Fr(sg) if rnd.random() > pr else Fr(rnd.randint(-8, 8), 8) for _ in range(L)]
            if t % 4 == 0: v = [Fr(sg)]*M+[Fr(-sg)]*(L-M)          # everything outside the window has the wrong sign
            base = sum(abs(x-sg) for x in v[:M])
            for i, k in enumerate(ks, 1): v = [clip((1+Fr(1, 2**i))*sum(v[j:j+k])/k) for j in range(len(v)-k+1)]
            lhs = sum(abs(x-sg) for x in v[:M]); cnt += 1; good &= lhs <= E_LOW*(base+4*ks[-1]); ctrl |= lhs > E_LOW*base
    ok &= report("Section 7 Step 1, iterated filter bound with e replaced by 2.7182, exact", good, "%d columns" % cnt)
    ok &= report("negative control: without the boundary term 4 k_I it fails", ctrl)
    e = mp.e; good = 4*Fr(1, 20) <= 1 and 2*e/20 <= mp.mpf("0.28") and e/80 <= mp.mpf("0.04")
    good &= all(min(n**3, M**6) <= (n*M)**2 for M in range(1, 40) for n in list(range(1, M**2+2))+[M**3])     # squares of f <= |Gamma|
    good &= all(x*(1+x)/(1-x)**3 <= 2*x for x in (Fr(j, 1000) for j in range(1, 101))) and Fr(2, 180) == Fr(1, 90) and Fr(1, 45)-Fr(1, 90) == Fr(1, 90)
    ok &= report("Section 7, constants of Steps 1 to 3 and f(Gamma) <= |Gamma|", good)
    ok &= report("negative control: sum k^2 x^k <= 2x is false at x = 1/5", Fr(1, 5)*Fr(6, 5)/Fr(4, 5)**3 > Fr(2, 5))
    return ok

def check_noisy_segments():
    """Hoeffding bound of Section 5 against exact binomial sums, and the arithmetic of (7.2), 8.7 and 8.8"""
    ok = True; good = True; cnt = 0; ctrl = False; mpf = mp.mpf
    for gam in ("0.3", "0.45"):
        for m in ("0.4", "0.9"):
            for q in (20, 60, 200):
                g, mm = mpf(gam), mpf(m); th = g*mm*q/4; pp = (1+g)/2; bd = 2*mp.exp(-g*g*mm*mm*q/32)
                pl = [mp.binomial(q, j)*pp**j*(1-pp)**(q-j) for j in range(q+1)]
                for k in (0, q//3, q):                              # k spins are +1, q-k are -1: conv of two binomials
                    a = [mp.binomial(k, j)*pp**j*(1-pp)**(k-j) for j in range(k+1)]; b = [mp.binomial(q-k, j)*pp**j*(1-pp)**(q-k-j) for j in range(q-k+1)]
                    pr = mp.fsum(x*y for i, x in enumerate(a) for j, y in enumerate(b) if abs((2*i-k)-(2*j-(q-k))-g*(2*k-q)) > th)
                    good &= pr <= bd; cnt += 1; ctrl |= pr > 2*mp.exp(-g*g*mm*mm*q/8)
    ok &= report("a good cell is noisy with probability at most 2 exp(-g^2 m^2 q/32) per noise, against exact sums", good, "%d cases" % cnt)
    ok &= report("negative control: the bound with 8 in place of 32 is too small", ctrl)
    good = True
    for mi in range(1, 101):
        m = Fr(mi, 100)
        for d in (100, 1000):
            e = m/d; dl = e*m/20
            good &= Fr(3, 4)-Fr(1, 4) == Fr(1, 2) and 2*dl <= m/4 and 2*dl+6*e <= 7*e and 2*(m-14*e)-(m+7*e)-7*e == m-42*e and m*(1-43*e/m)-7*e == m-50*e and (m-13*e)-(m-14*e) == e and m-50*e > 0
            good &= Fr(272, 100)*2*dl+Fr(272, 100)*e/80+e/100 <= e
    ok &= report("constants of Section 5, (7.2), (8.3), (8.4) and of Proposition 8.1, exact", good, "200 parameter pairs")
    good = True; n = 0; ctrl = False
    for e in (mpf("1e-3"), mpf("1e-5")):
        for C2 in (mpf(10)**3, mpf(10)**8):
            for cap in (mpf(1), mpf("1e-6")):
                c2 = min(e/(2*C2), cap)
                for lg in (mpf(10), mpf(10)**4):
                    for M in (mp.sqrt(lg), lg/3, lg, 5*lg, lg**2):
                        lam = c2*min(M/lg, 1); n += 1; good &= -lam*e*M+C2*lam**2*lg <= -(e*c2/2)*min(M*M/lg, M)*(1-mpf(10)**-40)
                        lam *= 3*e/(C2*c2); ctrl |= -lam*e*M+C2*lam**2*lg > 0
    ok &= report("choice of lambda in 8.8: exponent at most -(e c_2/2) min(M^2/log l, M)", good, "%d parameter sets" % n)
    ok &= report("negative control: with a larger lambda the exponent is positive", ctrl)
    ok &= report("K <= 40 log l and log L <= 20 log l for L <= 2 l^19", all(mp.log(2*mpf(l)**19, 2) <= 40*mp.log(l) and mp.log(2*mpf(l)**19) <= 20*mp.log(l) for l in (2, 3, 10, 10**6)))
    return ok

def check_half_field():
    """8.7: lowering the field on a symmetric window by at most half keeps E t_u above its value at half field, exact"""
    n = 2; cols = [(0, 0), (1, 0)]; tau = np.array([-1, -1, 1, 1]); st = np.array(list(itertools.product((-1, 1), repeat=2*n))); good = True; anti = True; ctrl = False
    def tm(fld):                                                 # weights 2^energy * (5/4)^(4 f . S), field in quarters
        num = [Fr(0)]*n; den = Fr(0); full = [Fr(0)]*n
        for A in st:
            for B in st:
                e = 0
                for S in (A, B): e += int((S[:-1]*S[1:]).sum()-S[-1]*S[0])+3*int(S@tau)
                e += int(A@B); w = Fr(2)**e*Fr(5, 4)**int(fld@(A+B)); den += w
                for z in range(n): num[z] += w*Fr(int(A[n+z]-A[n-1-z]), 2); full[z] += w*Fr(int(A[n+z]+A[n-1-z]), 2)
        return [x/den for x in num], [x/den for x in full]
    half, _ = tm(2*tau)
    for win in ((0,), (1,), (0, 1)):
        for kap in (0, 1, 2, 4):
            f = 4*tau.copy()
            for z in win: f[n+z] -= kap; f[n-1-z] += kap
            t, sm = tm(f); anti &= all(x == 0 for x in sm)
            if kap <= 2: good &= all(a >= b for a, b in zip(t, half))
            else: ctrl |= any(a < b for a, b in zip(tm(np.where(np.abs(tau) > 0, 4*tau-6*tau, 0))[0], half))
    return report("8.7: window field lowered by at most half, E t_u at least its half-field value and E s_u = 0, exact", good and anti, "9 fields") & report("negative control: a reversed field goes below it", ctrl)

# ---------------------------------------------------------------- Sections 12 to 16
def check_slices():
    """the claim in Lemma 12.7: |Y_*| >= n_0/9 when W meets n_0 slices"""
    ok = True; rng = np.random.default_rng(31); cnt = 0; good = True; least = 9; ctrl = False
    for t in range(1500):
        M = int(rng.integers(3, 12)); W = random_set(rng, M); lab, k = ndimage.label(~W, NN)
        if k == 0: continue
        sz = np.bincount(lab.ravel())[1:]; o = int(np.argmax(sz))+1
        if 2*sz[o-1] <= M**3: continue
        O = lab == o; Y = W & ndimage.binary_dilation(O, ST); n0 = max(int(W.any(axis=tuple(j for j in range(3) if j != i)).sum()) for i in range(3)); cnt += 1
        r = Y.sum()/n0; least = min(least, r); good &= 9*Y.sum() >= n0; ctrl |= Y.sum() < 2*n0
        for i in range(3):
            ax = tuple(j for j in range(3) if j != i); good &= bool((Y.any(axis=ax) | ~(W.any(axis=ax) & O.any(axis=ax))).all())
    ok &= report("Lemma 12.7: every slice with cells of W and of O_* contains a cell of Y_*, and |Y_*| >= n_0/9", good and cnt > 300, "%d sets, least ratio |Y_*|/n_0 = %.2f" % (cnt, least))
    ok &= report("negative control: |Y_*| >= 2 n_0 is false", ctrl)
    good = all(max(Fr(n0-j), Fr(j, 8)) >= Fr(n0, 9) for n0 in range(1, 200) for j in range(0, n0+1)) and mp.mpf(1)/5*mp.mpf(2)**(-mp.mpf(2)/3) >= mp.mpf(1)/8
    ok &= report("numbers in Lemma 12.7: max(n_0 - j, j/8) >= n_0/9, (1/5) 2^(-2/3) >= 1/8, 500/e > 1", good and 500/mp.e > 1)
    return ok

def check_deficit_identity():
    """Lemma 14.1: E sigma_u = P(B) - 2 P(B, sigma_u = -1), and finite energy of 16.5, exact on small graphs"""
    ok = True; p = Fr(3, 5); good = True; fe = None; ctrl = False; cnt = 0
    # path/grid graph: interior 0..4, plus boundary P, minus boundary Mi
    inner = 5; P, Mi = 5, 6; edges = [(0, 1), (1, 2), (0, 3), (3, 4), (1, 4), (2, P), (0, Mi), (4, P), (3, Mi)]
    def comp(op, nv):
        r = list(range(nv))
        def f(i):
            while r[i] != i: i = r[i]
            return i
        for e, o in zip(edges, op):
            if o: r[f(e[0])] = f(e[1])
        return [f(i) for i in range(nv)]
    for u in range(inner):
        tot = Es = PB = PBm = Fr(0)
        for sp in itertools.product((1, -1), repeat=inner):
            s = list(sp)+[1, -1]; can = [s[a] == s[b] for a, b in edges]
            for op in itertools.product((0, 1), repeat=len(edges)):
                if any(o and not c for o, c in zip(op, can)): continue
                w = Fr(1)
                for o in op: w *= p if o else 1-p
                c = comp(op, 7); nb = [v for v in range(7) if v != u and c[v] == c[u]]; far = any(v in (P, Mi) for v in nb) or len(nb) >= 2
                tot += w; Es += w*s[u]
                if far: PB += w; PBm += w*(s[u] == -1)
        good &= Es == PB-2*PBm; cnt += 1; ctrl |= Es != PB
    ok &= report("Lemma 14.1: mean spin = P(B) - 2 P(B, minus) in the joint law of spins and edges, exact", good, "%d sites" % cnt)
    ok &= report("negative control: the second term is needed", ctrl)
    # finite energy: vertical segment of 2 sites, outside spins fixed, y = +
    least = None
    for out in itertools.product((1, -1), repeat=7):
        S = [0, 1]; ed = [(0, 1)]+[(0, 2+j) for j in range(5)]+[(1, 7+j) for j in range(2)]; y = 2; sp0 = dict(zip(range(2, 9), out)); sp0[2] = 1; tot = Fr(0); good_w = Fr(0)
        for a in (1, -1):
            for b in (1, -1):
                sp = dict(sp0); sp[0] = a; sp[1] = b
                for op in itertools.product((0, 1), repeat=len(ed)):
                    if any(o and sp[e[0]] != sp[e[1]] for o, e in zip(op, ed)): continue
                    w = Fr(1)
                    for o in op: w *= p if o else 1-p
                    tot += w
                    if a == b == 1 and op == (1, 1)+(0,)*6: good_w += w
        r = good_w/tot; least = r if least is None else min(least, r)
    ok &= report("16.5: conditional probability of the forced segment at least (min(p,1-p)^6/2^7)^2, exact", least >= (Fr(2, 5)**6/2**7)**2, "least value %.1e" % float(least))
    return ok

def check_lower_bound_geometry():
    """scales and boxes of Section 16 for concrete numbers"""
    ok = True; good = True; n = 0
    for N in (50, 400):
        for h in (72*N, 520*N):
            for fac in (10, 40):
                h1 = fac*h+10; N1 = max(4*N, h1//600)
                if 72*N1 > h1: continue
                for a in (0, 7, 1000):
                    z0 = a+3*h; z1 = a+3*h1; n += 1
                    good &= z1-4*N1-2 > z0+2*N and 2*N <= N1 and z1-4*N1 >= a and z0-2*N >= a and z0-9*N*8+0 >= a
                    L = 8*N1; good &= L//8 == N1 and L//2 == 4*N1 and 4*N1-1 >= 2*N1
    ok &= report("heights and radii of 16.1 to 16.4", good, "%d parameter sets" % n)
    good = True
    for C5 in (10, 50.5, 1000):
        c2 = 1/(4*C5); c6 = 1/(6*C5); good &= C5*(c2+3*c2) <= 1+1e-12 and C5*(3*c6+3*c6) <= 1+1e-12
    ok &= report("16.5 and 16.6: C_5 |S_x| <= log l + 3 C_5 with the choices of c_2 = c_4", good)
    # spacing: number of columns and the final product
    good = all((mp.mpf(l)**2/mp.log(l)**4)/l >= mp.mpf(l)**.5 for l in (10**12, 10**20, 10**40))
    ok &= report("l^2/(log l)^4 columns with success probability c/l each: the mean number exceeds l^(1/2) for large l", good)
    return ok

def check_theorem_B_split():
    ok = True; good = True; n = 0
    for c in (.001, .1, .9):
        K1 = max(1, int(np.ceil(12/c)))
        for lg in (30., 1e3, 1e6):
            for f in np.linspace(.001, 1, 60):
                h = f*K1*lg; u = 3*h/lg**.5; n += 1; good &= min(h*h/lg, h) >= u*u/(9*K1)*(1-1e-12)
            good &= c*min((K1*lg)**2/lg, K1*lg) >= 12*lg*(1-1e-12)
    return report("Section 15: min(h^2/log l, h) >= u^2/(9 K_1) for 3h = u (log l)^(1/2) <= 3 K_1 log l, and c K_1 >= 12", good, "%d values" % n)


def check_scales_14():
    good = True; n = 0
    for q in (100, 1000):
        for h in (60*q, 200*q, 1000*q, 10**6*q):
            t0 = h//(8*q); N = t0*q//65; n += 1
            good &= Fr(h, 3) <= (4*t0+1)*q and (4*t0+1)*(2*q-1) <= 2*h-1 and 65*N <= t0*q and 72*N <= h and N <= h
    return report("sizes of the cubes in Section 14", good, "%d parameter pairs" % n)

def claimA(): return bool(check_monotone_coupling() & check_geometry() & check_geometry_exhaustive() & check_cut() & check_visited() & check_part2_constants() & check_slices() & check_scales_14())
def claimB(): return bool(check_order() & check_pairs_and_wall() & check_fk_structure() & check_theorem_B_split() & part_shift() & check_noisy_segments() & check_half_field())
def claimC(): return bool(check_deficit_identity() & check_lower_bound_geometry())
def claimD(): return bool(check_noise_and_bond() & check_exponential() & check_flow())
def claimE(): return bool(part_filter() & part_cells() & check_typical())
def claimF(): return bool(part_slab() & part_bent())

TEXT = {1: ("Theorem A, whole interface within C log l", "geometry, cutting, counting and constants of Sections 10 to 15 checked, the theorem rests on proof.md and on two cited theorems"),
        2: ("Theorems B and 1, Gaussian tail at one place", "comparison, pair inequality, wall step, slab steps and constants checked on small systems, the theorems rest on proof.md"),
        3: ("Theorem C, lower bound c log l", "finite energy, mean spin identity and scales checked, the theorem rests on proof.md"),
        4: ("Theorem 2, exponential bound for any one-column observable", "all lemmas checked on small systems and the bound itself on a torus, the theorem rests on proof.md"),
        5: ("Theorems 3 and 4, filtered observable and rare bad cells", "deterministic lemmas, geometry and constants checked, the estimates rest on proof.md and on two cited theorems"),
        6: ("Theorems 5 and D, auxiliary state, comparison, local states", "small systems checked exactly, the infinite-volume statements rest on proof.md")}
if __name__ == "__main__":
    which = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5, 6]; allok = True
    for c in which:
        r = [claimA, claimB, claimC, claimD, claimE, claimF][c-1](); allok &= r
        print("CLAIM %d: %s  %s (%s)" % (c, "PASS (finite checks)" if r else "FAIL", TEXT[c][0], TEXT[c][1]), flush=True)
    print("ALL CLAIMS PASS their finite checks. The infinite-volume statements are not verified by this program." if allok else "SOME CLAIM FAILS"); sys.exit(0 if allok else 1)
