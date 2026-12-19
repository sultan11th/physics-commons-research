
# ---------------------------------------------------------------------------------------------
# Main checks.  Run as:  python3 -I verify.py   (from the folder that holds verify.py)
# ---------------------------------------------------------------------------------------------
import os, sys, json, time
from mpmath import iv

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
RESULTS = {}
RELDEV = [0.0]


def claim(n, ok, msg):
    RESULTS[n] = RESULTS.get(n, True) and bool(ok)
    print("CLAIM %d: %s %s" % (n, "PASS" if ok else "FAIL", msg), flush=True)


def info(msg):
    print("  [%6.1fs] %s" % (time.time() - T0, msg), flush=True)


def uv_from4(x):
    c0, c1, c2, c3 = x
    return (c0 - c2, -c3), (c1, c2 + c3)


def uv_to4(u, v):
    u0, u1 = u
    v0, v1 = v
    return (u0 + u1 + v1, v0, u1 + v1, -u1)


def zconj4(x):
    r = (x[0], 0, 0, 0)
    for k, cf in zip((9, 8, 7), (x[1], x[2], x[3])):
        r = zadd(r, tuple(cf * e for e in wpow(k)))
    return r


OMEGA = mp.exp(1j * mp.pi / 5)
OMEGA3 = mp.exp(3j * mp.pi / 5)


def cval4(x, w=None):
    w = OMEGA if w is None else w
    return x[0] + x[1] * w + x[2] * w ** 2 + x[3] * w ** 3


def pdisp_exact(M):
    """d(p, M^c p) with mpmath (50 digits), M exact 4-int matrix."""
    s = 1j * mp.sqrt(PHI)
    a, b, c, d = (cval4(M[0], OMEGA3), cval4(M[1], OMEGA3) * s, cval4(M[2], OMEGA3) * s, cval4(M[3], OMEGA3))
    det = cval4(zadd(zmul(M[0], M[3]), zneg(zmul(ZTAU, zmul(M[1], M[2])))), OMEGA3)
    r = mp.sqrt(det)
    a, c = a / r, c / r
    ch, sh = mp.cosh(R_HALF / 2), mp.sinh(R_HALF / 2)
    m00 = a * ch + (b / r) * (-1j * sh)
    m10 = c * ch + (d / r) * (-1j * sh)
    al = ch * m00 + (-1j * sh) * m10
    return 2 * mp.acosh(max(abs(al), mp.mpf(1)))


def candidate_matrix(a4, c4, k):
    j = (-k) % 10
    det = wpow(j)
    return (a4, zneg(zmul(det, zconj4(c4))), c4, zmul(det, zconj4(a4)))


def joint_err2(a4, c4, at, bt, k):
    """|a - z_k|^2 + tau |c - w_k|^2  (must be <= 2 eps^2 for an eps-approximant)."""
    ph = mp.exp(-1j * mp.pi * k / 10)
    z = ph * at
    w = ph * bt / mp.sqrt(TAU)
    return abs(cval4(a4) - z) ** 2 + TAU * abs(cval4(c4) - w) ** 2


# ---------------- CLAIM 1: generators and the displacement lemma ------------------------------
def check_claim1(Lmax=12):
    ok = True
    ok &= mmul(GS1, GS1I) == IDM and mmul(GS2, GS2I) == IDM and mmul(GF, GF) == IDM
    s121 = mmul(GS1, mmul(GS2, GS1))
    s212 = mmul(GS2, mmul(GS1, GS2))
    ok &= s121 == s212                                   # braid relation, exact
    ok &= s121 == tuple(zmul(wpow(6), e) for e in GF)     # s1 s2 s1 = w^-4 F, exact
    P = IDM
    for _ in range(10):
        P = mmul(P, GS1)
    ok &= P == IDM                                       # s1^10 = I exactly
    Q = IDM
    for _ in range(3):
        Q = mmul(Q, mmul(GS1, GS2))
    ok &= Q[1] == ZERO and Q[2] == ZERO and Q[0] == Q[3]  # (s1 s2)^3 is scalar
    # conjugate representation facts (50 digits)
    s = 1j * mp.sqrt(PHI)
    gt = cval4(ZTAU, OMEGA3)
    ok &= abs(gt + PHI) < mp.mpf(10) ** -40               # g(tau) = -phi
    Fc = [[gt, s], [s, -gt]]
    F2 = [[Fc[0][0] * Fc[0][0] + Fc[0][1] * Fc[1][0], Fc[0][0] * Fc[0][1] + Fc[0][1] * Fc[1][1]],
          [Fc[1][0] * Fc[0][0] + Fc[1][1] * Fc[1][0], Fc[1][0] * Fc[0][1] + Fc[1][1] * Fc[1][1]]]
    ok &= abs(F2[0][0] - 1) + abs(F2[0][1]) + abs(F2[1][0]) + abs(F2[1][1] - 1) < mp.mpf(10) ** -40
    for g in GENS:
        ok &= abs(pdisp_exact(g) - D0) < mp.mpf(10) ** -30   # every generator moves p by exactly d0
    ok &= abs(mp.sinh(D0 / 2) - 1 / (2 * mp.sqrt(PHI))) < mp.mpf(10) ** -40
    # all elements of word length <= Lmax: |g(a)| <= N_l, sqrt(phi)|g(c)| <= sinh(r + l d0/2), d(p,Wp) <= l d0
    table = {canon(IDM): 0}
    frontier = [IDM]
    worst = [0.0, 0.0, 0.0]
    nel = 1
    for L in range(1, Lmax + 1):
        nxt = []
        Rl = R_HALF + L * D0 / 2
        for M in frontier:
            for g in GENS:
                X = mmul(M, g)
                kk = canon(X)
                if kk in table:
                    continue
                table[kk] = L
                nxt.append(X)
                ga = abs(gv(X[0]))
                gc = abs(gv(X[2])) * PH
                worst[0] = max(worst[0], ga / float(mp.cosh(Rl)))
                worst[1] = max(worst[1], gc / float(mp.sinh(Rl)))
                worst[2] = max(worst[2], disp_p(X) / (L * float(D0)))
        frontier = nxt
        nel += len(nxt)
    ok &= worst[0] <= 1 + 1e-9 and worst[1] <= 1 + 1e-9 and worst[2] <= 1 + 1e-9
    claim(1, ok, "exact generator identities, d(p,gp)=d0 for all 4 generators, and on all %d elements of word "
                 "length <= %d: max |g(a)|/N_L = %.4f, max sqrt(phi)|g(c)|/sinh = %.4f, max d(p,Wp)/(L d0) = %.4f"
          % (nel, Lmax, worst[0], worst[1], worst[2]))
    return table


# ---------------- CLAIM 2: enumerator completeness, positive and negative controls -------------
def brute_small(z, delta, N, B):
    import itertools
    pts = set()
    for u0, u1, v0, v1 in itertools.product(range(-B, B + 1), repeat=4):
        u, v = (u0, u1), (v0, v1)
        x = zp_val(u) + zp_val(v) * OMEGA
        if abs(x - z) <= delta:
            gx = zp_gval(u) + zp_gval(v) * OMEGA3
            if abs(gx) <= N:
                pts.add((u, v))
    return pts


def lattice_small(z, delta, N):
    pts = set()
    vlist = grid1d_exact((mp.im(z) - delta) / S1, (mp.im(z) + delta) / S1, -N / S3, N / S3)
    for v in vlist:
        vr, gvv = zp_val(v), zp_gval(v)
        y, Y = vr * S1 - mp.im(z), gvv * S3
        if abs(y) > delta or abs(Y) > N:
            continue
        h, H = mp.sqrt(delta ** 2 - y ** 2), mp.sqrt(N ** 2 - Y ** 2)
        cu, cg = mp.re(z) - vr * PHI / 2, gvv * TAU / 2
        for u in grid1d_exact(cu - h, cu + h, cg - H, cg + H):
            x = zp_val(u) + zp_val(v) * OMEGA
            if abs(x - z) <= delta and abs(zp_gval(u) + zp_gval(v) * OMEGA3) <= N:
                pts.add((u, v))
    return pts


def control_word(n, seed):
    w, x = [], seed
    while len(w) < n:
        x = (1103515245 * x + 12345) % (1 << 31)
        g = (x >> 16) % 4
        if w and g == (w[-1] ^ 1):
            continue
        w.append(g)
    return w


def su2_column(word):
    M = word_matrix(word)
    e = sum(1 if g in (0, 2) else -1 for g in word)
    ph = mp.exp(1j * mp.pi * e / 10)
    return M, e, cval4(M[0]) * ph, cval4(M[2]) * mp.sqrt(TAU) * ph


# ---------------------------------------------------------------------------------------------
# Second, independent enumerator (control for Claim 2).  It shares no code with grid1d/enum_list:
# basis {1, omega^3} of Z[omega] over Z[phi] (x = u' + v' omega^3), exact integer fixed-point
# arithmetic with scale 2^200 (no floats, no mpmath after the input conversion), balancing by
# bit lengths, and an outward tolerance of 2^-120 in balanced coordinates.
# ---------------------------------------------------------------------------------------------
import math
FXB = 200
FXS = 1 << FXB
_FXR5 = math.isqrt(5 << (2 * FXB))                     # floor(sqrt(5) 2^200)
FX_PHI = (FXS + _FXR5) // 2                            # phi
FX_TAU = FX_PHI - FXS                                  # tau = phi - 1
FX_S1 = math.isqrt(((5 * FXS - _FXR5) * FXS) // 8)     # sin(pi/5) = sqrt((5 - sqrt5)/8)
FX_S3 = math.isqrt(((5 * FXS + _FXR5) * FXS) // 8)     # sin(3 pi/5) = sqrt((5 + sqrt5)/8)
FX_TOL = 1 << (FXB - 120)
_FXU = {0: (1, 0)}


def fx_unit(k):
    """phi^k = e0 + e1 phi as an exact integer pair (k any integer)."""
    if k not in _FXU:
        if k > 0:
            e0, e1 = fx_unit(k - 1)
            _FXU[k] = (e1, e0 + e1)            # times phi
        else:
            e0, e1 = fx_unit(k + 1)
            _FXU[k] = (e1 - e0, e0)            # times tau = phi - 1
    return _FXU[k]


def fx_pair_mul(a, b):
    return (a[0] * b[0] + a[1] * b[1], a[0] * b[1] + a[1] * b[0] + a[1] * b[1])


def fx_count1d(A, B, C, D, collect=False):
    """Exact count of t = p + q phi in Z[phi] with A <= t <= B and C <= g(t) <= D (fixed-point inputs).

    Returns (count, points) with points the list of (p, q) if collect is set."""
    if B < A or D < C:
        return 0, []
    wa, wc = max(B - A, 1), max(D - C, 1)
    k = ((wc.bit_length() - wa.bit_length()) * 72 + 50) // 100       # log2(wc/wa) ln2 / (2 ln phi)
    e0, e1 = fx_unit(k)
    sc = lambda X: X * e0 + ((X * e1 * FX_PHI) >> FXB)                # X phi^k
    sg = lambda X: X * e0 - ((X * e1 * FX_TAU) >> FXB)                # X g(phi^k) = X (-tau)^k
    A2, B2 = sc(A) - FX_TOL, sc(B) + FX_TOL
    C2, D2 = sorted((sg(C), sg(D)))
    C2, D2 = C2 - FX_TOL, D2 + FX_TOL
    q_lo = -((D2 - A2) // _FXR5) - 1
    q_hi = (B2 - C2) // _FXR5 + 1
    cnt = 0
    pts = []
    inv = fx_unit(-k)
    for q in range(q_lo, q_hi + 1):
        lo = max(A2 - q * FX_PHI, C2 + q * FX_TAU)
        hi = min(B2 - q * FX_PHI, D2 + q * FX_TAU)
        p_lo, p_hi = -((-lo) >> FXB), hi >> FXB
        if p_hi >= p_lo:
            cnt += p_hi - p_lo + 1
            if collect:
                pts.extend(fx_pair_mul((p, q), inv) for p in range(p_lo, p_hi + 1))
    return cnt, pts


def fx_enum2(z, delta, N, collect=False):
    """Points x in Z[omega] with |x - z| <= delta, |g(x)| <= N.  Returns (total, per_row, points):
    per_row maps the omega-basis row v (x = u + v omega) to its count, points is the set of (u, v)."""
    with mp.workdps(90):
        zr, zi, dl, NN = (int(mp.nint(t * FXS)) for t in (mp.re(z), mp.im(z), mp.mpf(delta), mp.mpf(N)))
    # Im x = v' sin(3pi/5), Im g(x) = -g(v') sin(pi/5)
    A = ((zi - dl) << FXB) // FX_S3 - 1
    B = ((zi + dl) << FXB) // FX_S3 + 1
    D = (NN << FXB) // FX_S1 + 1
    _, rows = fx_count1d(A, B, -D, D, collect=True)
    dl2, NN2 = dl * dl, NN * NN
    total, per_row, pts = 0, {}, set()
    for (p, q) in rows:                                   # v' = p + q phi
        vr = p * FXS + q * FX_PHI
        vg = p * FXS - q * FX_TAU
        y = ((vr * FX_S3) >> FXB) - zi
        Y = (vg * FX_S1) >> FXB
        if y * y > dl2 or Y * Y > NN2:
            continue
        h = math.isqrt(dl2 - y * y)
        H = math.isqrt(NN2 - Y * Y)
        cu = zr + ((vr * FX_TAU) >> FXB) // 2               # Re x = u' - v' tau/2
        cg = -((vg * FX_PHI) >> FXB) // 2                   # Re g(x) = g(u') + g(v') phi/2
        c, up = fx_count1d(cu - h, cu + h, cg - H, cg + H, collect)
        if c:
            v = (q, p + q)                                    # v = phi v'
            per_row[v] = c
            total += c
            for (a0, a1) in up:                              # u = u' - phi v'
                pts.add(((a0 - v[0], a1 - v[1]), v))
    return total, per_row, pts


def primary_rows(z, delta, N, kind):
    cnt, _, (cv, ce) = enum_list(z, delta, N, kind)
    ends = [int(e) for e in ce]
    rows = {}
    prev = 0
    for v, e in zip(cv, ends):
        key = (int(v[0]), int(v[1]))
        rows[key] = rows.get(key, 0) + e - prev
        prev = e
    return cnt, rows


def check_second_method():
    """Per-row count cross-check on two full-size lists and a point-set check on an extreme-skew list."""
    ok = True
    msgs = []
    at, bt = targets()["H"]
    for (eps, L, kind) in ((1e-8, 66, 'a'), (1e-10, 78, 'c')):
        da, dc, Na, Nc = radii(eps, L)
        z, d, N = (at, da, Na) if kind == 'a' else (bt / mp.sqrt(TAU), dc, Nc)
        c1, r1 = primary_rows(z, d, N, kind)
        c2, r2, _ = fx_enum2(z, d, N)
        lost = sum(max(0, r2[v] - r1.get(v, 0)) for v in r2)          # rows where the primary has fewer
        extra = c1 - c2
        ok &= (lost == 0 and 0 <= extra <= 20 and c2 > 10 ** 6)
        msgs.append("H %s-list eps=%g L=%d: primary %d, second method %d in %d rows, rows short 0: %s"
                    % (kind, eps, L, c1, c2, len(r2), lost == 0))
    # point sets on a list with skew N/delta about 5e21
    da, dc, Na, Nc = radii(1e-10, 70)
    cnt, hs, _ = enum_list(at, da, Na, 'a')
    s1 = set((u, v) for (u, v, key) in enum_list(at, da, Na, 'a', set(hs.tolist())))
    c2, _, s2 = fx_enum2(at, da, Na, collect=True)
    sub = s2 <= s1
    ok &= sub and len(s1 - s2) <= 5 and c2 == len(s2) and c2 > 10 ** 4
    msgs.append("H a-list eps=1e-10 L=70: second-method point set (%d points) contained in the primary set (%d): %s"
                % (len(s2), len(s1), sub))
    # negative control: a window 0.1 percent wider must show points that the primary list lacks
    c3, _, s3 = fx_enum2(at, da * (1 + mp.mpf(10) ** -3), Na, collect=True)
    neg = not (s3 <= s1)
    ok &= neg
    msgs.append("negative control (radius +0.1 percent, %d points): comparison fails as it must: %s" % (c3, neg))
    return ok, msgs


def check_claim2():
    ok = True
    msgs = []
    for (z, d, N, B) in [(mp.mpc(0.3, 0.2), mp.mpf(0.7), mp.mpf(4), 6),
                         (mp.mpc(-0.5, 0.9), mp.mpf(0.35), mp.mpf(6), 7),
                         (mp.mpc(0.1, -0.4), mp.mpf(0.05), mp.mpf(5), 10)]:
        b = brute_small(z, d, N, B)
        l = lattice_small(z, d, N)
        cnt, _, _ = enum_list(z, d, N, 'a')
        ok &= (b == l) and cnt == len(l)
        msgs.append("%d/%d/%d" % (len(b), len(l), cnt))
    # positive control: an exact word of length 30 used as the target must be found at L = 30
    eps = 1e-8
    pos_ok = True
    neg_ok = True
    for seed in (7, 11):
        w = control_word(30, seed)
        M, e, A, Bc = su2_column(w)
        a_uv = uv_from4(M[0])
        key_w = (1 - norm_sq(*a_uv)[0], -norm_sq(*a_uv)[1])
        k = e % 2
        found = []
        for kk in (0, 1):
            _, _, gen = join_case(A, Bc, eps, 30, kk)
            found += [(kk, g) for g in gen]
        keys = set()
        for kk, ((u, v), cc) in found:
            nn = norm_sq(u, v)
            keys.add((1 - nn[0], -nn[1]))
        pos_ok &= key_w in keys            # the word's own pair is found (emptiness test must FAIL)
        # negative control for the lemma direction: at a length far below the word's displacement it is not found
        need = 0
        while abs(gv(M[0])) > float(radii(eps, need)[2]):
            need += 1
        _, _, gen_lo = join_case(A, Bc, eps, need - 1, k)
        keys_lo = set()
        for (u, v), cc in gen_lo:
            nn = norm_sq(u, v)
            keys_lo.add((1 - nn[0], -nn[1]))
        neg_ok &= key_w not in keys_lo
        msgs.append("word seed %d: found at L=30 %s, absent at L=%d %s" % (seed, key_w in keys, need - 1,
                                                                         key_w not in keys_lo))
    sm_ok, sm_msgs = check_second_method()
    claim(2, ok and pos_ok and neg_ok and sm_ok, "lattice enumerator equals brute force on 3 windows (%s). Positive "
          "controls: exact 30-letter words as targets are found by the join (the emptiness test correctly FAILS on "
          "them). %s. Second independent enumerator (basis 1, omega^3, exact integer fixed point): %s"
          % (", ".join(msgs[:3]), ". ".join(msgs[3:]), ". ".join(sm_msgs)))


# ---------------- CLAIMS 3 and 4: the lower bounds --------------------------------------------
def check_tier(n, eps, L, cert):
    tg = targets()
    allok = True
    lines = []
    for name in TARGET_ORDER:
        at, bt = tg[name]
        tot = 0
        excluded = []
        for k in (0, 1):
            nA, nC, gen = join_case(at, bt, eps, L, k)
            tot += nA + nC
            da, dc, Na, Nc = radii(eps, L)
            covol = mp.sqrt(125) / 4
            for cnt, pred in ((nA, mp.pi ** 2 * da ** 2 * Na ** 2 / covol), (nC, mp.pi ** 2 * dc ** 2 * Nc ** 2 / covol)):
                allok &= abs(cnt / pred - 1) < max(1e-3, 5 / mp.sqrt(pred))   # count agrees with the volume of disk x disk
                RELDEV[0] = max(RELDEV[0], float(abs(cnt / pred - 1)))
            ckey = "%s|%g|%d|%d" % (name, eps, L, k)
            ce = cert.get(ckey)
            if ce is None:                      # a missing certificate entry is a failure, never a skip
                allok = False
                info("certificate entry %s is missing" % ckey)
            else:
                allok &= (ce["nA"] == nA and ce["nC"] == nC and ce["n_genuine"] == len(gen))
            for (u, v), (uc, vc) in gen:
                a4, c4 = uv_to4(u, v), uv_to4(uc, vc)
                e2 = joint_err2(a4, c4, at, bt, k)
                pb = pdisp_exact(candidate_matrix(a4, c4, k)) / D0
                by_err = e2 > 2 * mp.mpf(eps) ** 2 * (1 + mp.mpf(10) ** -6)
                by_p = pb > L + mp.mpf(10) ** -6
                allok &= (by_err or by_p)
                excluded.append("k=%d err=%s pbound=%s" % (k, mp.nstr(mp.sqrt(e2 / 2), 4), mp.nstr(pb, 5)))
        info("%s eps=%g L=%d: %d lattice points, genuine pairs %d %s" % (name, eps, L, tot, len(excluded),
                                                                       excluded if excluded else ""))
        lines.append("%s:%d" % (name, L + 1))
    claim(n, allok, "eps <= %g: no braid word (reduced or not) of length <= %d reaches error <= eps for any of the "
                    "8 targets, so b_i = %d for all i (%s). All counts match certificate.json, lattice counts match "
                    "the disk-volume prediction to %.1e relative" % (eps, L, L + 1, " ".join(lines), RELDEV[0]))
    RELDEV[0] = 0.0


# ---------------- CLAIM 5: new short words at eps <= 1e-8 ------------------------------------
def iv_targets():
    pi = iv.pi
    def e(t):
        return iv.mpc(iv.cos(t), iv.sin(t))
    r2 = 1 / iv.sqrt(2)
    zero = iv.mpc(0, 0)
    col = {
        "H": (iv.mpc(0, r2), iv.mpc(0, r2)),
        "T": (e(-pi / 8), zero),
        "X": (zero, iv.mpc(0, 1)),
        "Rz_pi_3": (e(-pi / 6), zero),
        "R_phi": (iv.mpc(iv.cos(pi / 5), 0), iv.mpc(0, -iv.sin(pi / 5))),
        "Ry_pi_4": (iv.mpc(iv.cos(pi / 8), 0), iv.mpc(iv.sin(pi / 8), 0)),
        "H_T": (e(-pi / 8) * iv.mpc(0, r2), e(-pi / 8) * iv.mpc(0, r2)),
        "U_euler": (e(-pi / 14) * iv.cos(pi / 10) * e(-pi / 22), e(pi / 14) * iv.sin(pi / 10) * e(-pi / 22)),
    }
    return col


def iv_word_error(word, at, bt):
    """Certified upper end of sqrt(1 - |tr(U_b^dag U_t)|/2), U_b the SU(2) form of the word."""
    M = word_matrix(word)
    e = sum(1 if g in (0, 2) else -1 for g in word)
    w = iv.mpc(iv.cos(iv.pi / 5), iv.sin(iv.pi / 5))
    pw = [iv.mpc(1, 0), w, w * w, w * w * w]
    def ev(x):
        return pw[0] * x[0] + pw[1] * x[1] + pw[2] * x[2] + pw[3] * x[3]
    ph = iv.mpc(iv.cos(iv.pi * e / 10), iv.sin(iv.pi * e / 10))
    stau = iv.sqrt((iv.sqrt(5) - 1) / 2)
    A = ev(M[0]) * ph
    B = ev(M[2]) * stau * ph
    def cj(z):
        return iv.mpc(z.real, -z.imag)
    t = (cj(A) * at + cj(B) * bt).real
    tmin = min(abs(t.a), abs(t.b)) if (t.a > 0 or t.b < 0) else 0
    one_minus = 1 - iv.mpf(tmin)
    return iv.sqrt(iv.mpf([0, one_minus.b]) if one_minus.b > 0 else iv.mpf(0)).b


def check_claim5(words):
    iv.dps = 60
    tg = iv_targets()
    ok = True
    parts = []
    for name, rec in words.items():
        w = rec["word"]
        reduced = all((a ^ 1) != b for a, b in zip(w, w[1:])) and all(g in (0, 1, 2, 3) for g in w)
        err = iv_word_error(w, *tg[name])
        good = reduced and err <= 1e-8 and len(w) == rec["length"] and len(w) < rec["public_best"]
        ok &= good
        parts.append("%s length %d (public best %d) error <= %s" % (name, len(w), rec["public_best"],
                                                                   mp.nstr(mp.mpf(err), 4)))
        # negative control: change one letter in the middle, the error must exceed 1e-8
        bad = list(w)
        i = len(bad) // 2
        bad[i] = (bad[i] + 2) % 4
        ok &= iv_word_error(bad, *tg[name]) > 1e-8
    claim(5, ok, "new reduced braid words at eps <= 1e-8, certified with 60-digit interval arithmetic: "
                 + ". ".join(parts) + ". Negative control: one changed letter gives error > 1e-8")


def check_targets_json():
    p = os.path.join(HERE, "data", "targets.json")
    if not os.path.exists(p):
        return
    d = json.load(open(p))["targets"]
    tg = targets()
    dev = 0
    for name in TARGET_ORDER:
        m = d[name]["matrix"]
        a = mp.mpc(mp.mpf(m[0][0][0]), mp.mpf(m[0][0][1]))
        b = mp.mpc(mp.mpf(m[1][0][0]), mp.mpf(m[1][0][1]))
        dev = max(dev, abs(a - tg[name][0]), abs(b - tg[name][1]))
    info("target formulas agree with the pinned targets.json to %s" % mp.nstr(dev, 3))
    assert dev < mp.mpf(10) ** -45


if __name__ == "__main__":
    cert = json.load(open(os.path.join(HERE, "certificate.json")))
    check_targets_json()
    check_claim1(12)
    info("claim 1 done")
    check_claim2()
    info("claim 2 done")
    check_tier(3, 1e-8, cert["levels"]["1e-08"], cert["cases"])
    check_tier(4, 1e-10, cert["levels"]["1e-10"], cert["cases"])
    check_claim5(json.load(open(os.path.join(HERE, "words.json"))))
    allok = all(RESULTS.values()) and len(RESULTS) == 5
    print("ALL %s in %.0f s" % ("PASS" if allok else "FAIL", time.time() - T0))
    sys.exit(0 if allok else 1)
