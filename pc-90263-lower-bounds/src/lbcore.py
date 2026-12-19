"""Core of the certified lower bound for Fibonacci braid compilation (PC-90263).

Everything here is written from the formulas in proof.md.  Exact arithmetic is used for
lattice points and keys.  mpmath (50 digits) is used only for window endpoints, which are
widened outward before any floor or ceil.

Z[phi] element: pair (x0, x1) meaning x0 + x1*phi.  Its Galois conjugate is x0 - x1*tau.
Z[omega] element: pair (u, v) of Z[phi] elements meaning u + v*omega, omega = exp(i pi/5).
"""
import mpmath as mp
import numpy as np

mp.mp.dps = 50
PHI = (1 + mp.sqrt(5)) / 2
TAU = PHI - 1
SQ5 = mp.sqrt(5)
S1 = mp.sin(mp.pi / 5)          # Im omega
S3 = mp.sin(3 * mp.pi / 5)      # Im omega^3
R_HALF = mp.acosh(PHI)          # r, cosh r = phi
D0 = 2 * mp.asinh(1 / (2 * mp.sqrt(PHI)))   # displacement of the midpoint p per letter
MARG = 1e-6                     # outward margin in balanced coordinates (lattice spacing ~1)
INFL = mp.mpf(1) + mp.mpf(10) ** -9   # relative inflation of all radii
PMOD = 1073741789               # modulus < 2^30 for hashed keys (any modulus is sound)
PHIF = float(PHI)
TAUF = float(TAU)
SQ5F = float(SQ5)


def zp_mul(x, y):
    return (x[0] * y[0] + x[1] * y[1], x[0] * y[1] + x[1] * y[0] + x[1] * y[1])


def zp_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def zp_val(x):
    return x[0] + x[1] * PHI


def zp_gval(x):
    return x[0] - x[1] * TAU


def zp_pow(base, k):
    r = (1, 0)
    for _ in range(k):
        r = zp_mul(r, base)
    return r


PHI_P = (0, 1)
TAU_P = (-1, 1)   # tau = phi - 1 = 1/phi


_INV_CACHE = {}
_LAM_CACHE = {}


def unit_inv_pow(k):
    """phi^(-k) as a Z[phi] pair (k may be negative)."""
    if k not in _INV_CACHE:
        _INV_CACHE[k] = zp_pow(TAU_P, k) if k >= 0 else zp_pow(PHI_P, -k)
    return _INV_CACHE[k]


def unit_scales(k):
    """(phi^k, g(phi^k)) = (phi^k, (-tau)^k) as 50-digit numbers."""
    if k not in _LAM_CACHE:
        _LAM_CACHE[k] = (PHI ** k, (-1) ** k * PHI ** (-k))
    return _LAM_CACHE[k]


def norm_sq(u, v):
    """|u + v omega|^2 = u^2 + phi u v + v^2, exact Z[phi] pair."""
    uu = zp_mul(u, u)
    vv = zp_mul(v, v)
    uv = zp_mul(zp_mul(u, v), PHI_P)
    return zp_add(zp_add(uu, uv), vv)


def grid1d(A, B, C, D):
    """All t in Z[phi] with A <= t <= B and C <= g(t) <= D (a superset by a tiny margin).

    Returns (s0, k, ns, ms) with t = (s0 + m + n*phi) * phi^(-k) for (m, n) in zip(ms, ns).
    s0 is an exact pair, ns and ms are int64 arrays.  Proof of completeness: proof.md, Lemma 4.
    """
    if not (B >= A and D >= C):
        return None
    wa = B - A
    wc = D - C
    if wa <= 0 or wc <= 0:
        k = 0
    else:
        # the choice of k only balances the two windows, any integer k is correct
        k = int(round((float(mp.log10(wc)) - float(mp.log10(wa))) / (2 * 0.20898764024997873)))
    lam, mu = unit_scales(k)              # phi^k and g(phi^k) = (-tau)^k
    A2, B2 = lam * A, lam * B
    C2, D2 = (mu * C, mu * D) if mu > 0 else (mu * D, mu * C)
    ca = (A2 + B2) / 2
    cc = (C2 + D2) / 2
    n0 = int(mp.nint((ca - cc) / SQ5))
    m0 = int(mp.nint(ca - n0 * PHI))
    s0v = m0 + n0 * PHI
    gs0v = m0 - n0 * TAU
    a1 = float(A2 - s0v) - MARG
    b1 = float(B2 - s0v) + MARG
    c1 = float(C2 - gs0v) - MARG
    d1 = float(D2 - gs0v) + MARG
    big = max(abs(a1), abs(b1), abs(c1), abs(d1))
    assert big < 1e7, "balanced window too large for the float error bound"
    n_lo = int(np.ceil((a1 - d1) / SQ5F - MARG))
    n_hi = int(np.floor((b1 - c1) / SQ5F + MARG))
    if n_hi < n_lo:
        return (m0, n0), k, np.zeros(0, np.int64), np.zeros(0, np.int64)
    n = np.arange(n_lo, n_hi + 1, dtype=np.int64)
    nf = n.astype(np.float64)
    lo = np.ceil(np.maximum(a1 - nf * PHIF, c1 + nf * TAUF) - MARG).astype(np.int64)
    hi = np.floor(np.minimum(b1 - nf * PHIF, d1 + nf * TAUF) + MARG).astype(np.int64)
    cnt = np.maximum(hi - lo + 1, 0)
    tot = int(cnt.sum())
    if tot == 0:
        return (m0, n0), k, np.zeros(0, np.int64), np.zeros(0, np.int64)
    ns = np.repeat(n, cnt)
    start = np.repeat(np.cumsum(cnt) - cnt, cnt)
    ms = np.repeat(lo, cnt) + (np.arange(tot, dtype=np.int64) - start)
    return (m0, n0), k, ns, ms


def grid1d_exact(A, B, C, D):
    """Same as grid1d but returns a list of exact Z[phi] pairs."""
    res = grid1d(A, B, C, D)
    if res is None:
        return []
    s0, k, ns, ms = res
    inv = unit_inv_pow(k)
    out = []
    for n, m in zip(ns.tolist(), ms.tolist()):
        out.append(zp_mul((s0[0] + m, s0[1] + n), inv))
    return out


def pmul(x0, x1, y0, y1, P=PMOD):
    r0 = (x0 * y0 % P + x1 * y1 % P) % P
    r1 = (x0 * y1 % P + x1 * y0 % P + x1 * y1 % P) % P
    return r0, r1


def enum_list(z, delta, N, kind, want=None, only_v=None):
    """Enumerate x in Z[omega] with |x - z| <= delta and |g(x)| <= N.

    kind 'a': key = 1 - |x|^2.  kind 'c': key = tau |x|^2.  Keys are Z[phi] pairs.
    Returns (count, hashes) where hashes are int64 (k0 mod P) * 2^30 + (k1 mod P).
    If want is a set of hashes, returns instead the exact points (u, v, key) whose hash is in want
    (only_v, if given, restricts this exact pass to the listed v values).  In normal mode the third return
    value is (chunk_v, chunk_end): the v of each chunk of the hash array and the end offset of the chunk.
    """
    P = PMOD
    zr, zi = mp.re(z), mp.im(z)
    vlist = grid1d_exact((zi - delta) / S1, (zi + delta) / S1, -N / S3, N / S3)
    hashes = []
    found = []
    count = 0
    chunk_v, chunk_end = [], []
    for v in vlist:
        if only_v is not None and v not in only_v:
            continue
        vr = zp_val(v)
        gv = zp_gval(v)
        y = vr * S1 - zi
        if abs(y) > delta:
            continue
        Y = gv * S3
        if abs(Y) > N:
            continue
        h = mp.sqrt(delta ** 2 - y ** 2)
        H = mp.sqrt(N ** 2 - Y ** 2)
        cu = zr - vr * PHI / 2
        cg = gv * TAU / 2
        res = grid1d(cu - h, cu + h, cg - H, cg + H)
        if res is None:
            continue
        s0, k, ns, ms = res
        if len(ns) == 0:
            continue
        count += len(ns)
        inv = unit_inv_pow(k)
        i0, i1 = inv[0] % P, inv[1] % P
        x0 = (ms + (s0[0] % P)) % P
        x1 = (ns + (s0[1] % P)) % P
        u0, u1 = pmul(x0, x1, i0, i1)
        v0, v1 = v[0] % P, v[1] % P
        uu0, uu1 = pmul(u0, u1, u0, u1)
        uv0, uv1 = pmul(u0, u1, v0, v1)
        uvp0, uvp1 = pmul(uv0, uv1, 0, 1)
        vv0, vv1 = (v0 * v0 % P + v1 * v1 % P) % P, (2 * v0 * v1 % P + v1 * v1 % P) % P
        n0 = (uu0 + uvp0 + vv0) % P
        n1 = (uu1 + uvp1 + vv1) % P
        if kind == 'a':
            k0, k1 = (1 - n0) % P, (-n1) % P
        else:
            k0, k1 = pmul(n0, n1, P - 1, 1)
        hsh = k0 * (1 << 30) + k1
        if want is None:
            hashes.append(hsh)
            chunk_v.append(v)
            chunk_end.append(count)
        else:
            sel = np.nonzero(np.isin(hsh, np.array(sorted(want), dtype=np.int64)))[0]
            for i in sel.tolist():
                u = zp_mul((s0[0] + int(ms[i]), s0[1] + int(ns[i])), inv)
                nn = norm_sq(u, v)
                key = (1 - nn[0], -nn[1]) if kind == 'a' else zp_mul(TAU_P, nn)
                found.append((u, v, key))
    if want is not None:
        return found
    hs = np.concatenate(hashes) if hashes else np.zeros(0, np.int64)
    return count, hs, (chunk_v, np.array(chunk_end, dtype=np.int64))


def radii(eps, L):
    """delta_a, delta_c, N_a(L), N_c(L), all inflated outward by 1e-9 relative."""
    eps = mp.mpf(eps)
    da = mp.sqrt(2) * eps * INFL
    dc = mp.sqrt(2) * eps / mp.sqrt(TAU) * INFL
    R2 = R_HALF + L * D0 / 2
    Na = mp.cosh(R2) * INFL
    Nc = mp.sinh(R2) / mp.sqrt(PHI) * INFL
    return da, dc, Na, Nc


def join_case(at, bt, eps, L, kphase):
    """Join test for target first column (at, bt), tier eps, length L, phase k.

    Returns (nA, nC, genuine) where genuine is the list of exact (a, c) pairs with
    |a|^2 + tau |c|^2 = 1 found in the two lists.
    """
    da, dc, Na, Nc = radii(eps, L)
    ph = mp.exp(-1j * mp.pi * kphase / 10)
    z = ph * at
    w = ph * bt / mp.sqrt(TAU)
    nA, hA, chA = enum_list(z, da, Na, 'a')
    nC, hC, chC = enum_list(w, dc, Nc, 'c')
    hCs = np.sort(hC)
    if len(hCs):
        pos = np.minimum(np.searchsorted(hCs, hA), len(hCs) - 1)
        common = np.unique(hA[hCs[pos] == hA])
    else:
        common = np.zeros(0, np.int64)
    genuine = []
    if len(common):
        want = set(common.tolist())

        def vs_of(h, ch):
            pos = np.nonzero(np.isin(h, common))[0]
            idx = np.searchsorted(ch[1], pos, side='right')
            return set(ch[0][i] for i in idx.tolist())
        pa = enum_list(z, da, Na, 'a', want, vs_of(hA, chA))
        pc = enum_list(w, dc, Nc, 'c', want, vs_of(hC, chC))
        keysc = {}
        for (u, v, key) in pc:
            keysc.setdefault(key, []).append((u, v))
        for (u, v, key) in pa:
            for cc in keysc.get(key, []):
                genuine.append(((u, v), cc))
    return nA, nC, genuine


def targets():
    """First columns (u00, u10) of the 8 SU(2) targets (formulas of src/gates.py)."""
    pi = mp.pi
    i = mp.mpc(0, 1)
    r2 = 1 / mp.sqrt(2)

    def rz(t):
        return (mp.exp(-i * t / 2), mp.mpc(0), mp.mpc(0), mp.exp(i * t / 2))

    def ry(t):
        c, s = mp.cos(t / 2), mp.sin(t / 2)
        return (mp.mpc(c), mp.mpc(-s), mp.mpc(s), mp.mpc(c))

    def rx(t):
        c, s = mp.cos(t / 2), -i * mp.sin(t / 2)
        return (mp.mpc(c), s, s, mp.mpc(c))

    def mm(X, Y):
        return (X[0] * Y[0] + X[1] * Y[2], X[0] * Y[1] + X[1] * Y[3],
                X[2] * Y[0] + X[3] * Y[2], X[2] * Y[1] + X[3] * Y[3])

    H = (i * r2, i * r2, i * r2, -i * r2)
    T = rz(pi / 4)
    X = (mp.mpc(0), i, i, mp.mpc(0))
    tg = {"H": H, "T": T, "X": X, "Rz_pi_3": rz(pi / 3), "R_phi": rx(2 * pi / 5),
          "Ry_pi_4": ry(pi / 4), "H_T": mm(H, T),
          "U_euler": mm(rz(pi / 7), mm(ry(pi / 5), rz(pi / 11)))}
    return {k: (m[0], m[2]) for k, m in tg.items()}


TARGET_ORDER = ["H", "T", "X", "Rz_pi_3", "R_phi", "Ry_pi_4", "H_T", "U_euler"]
