"""Certified checker for PC-90263 (Fibonacci braid words at eps <= 1e-8 and eps <= 1e-10).

Self-contained: Python standard library plus mpmath. Run it from inside the submission folder (the folder that
holds this file) as   python3 -I verify.py
It reads words.json (the result) and runs/targets_pinned.json (the pinned 50-digit targets, data only).
The upper bound is compared with the tolerance as an exact rational number, and every printed eps_upper is
rounded upward to 7 significant digits, so printed values are themselves valid upper bounds.

For every word: (1) the word is reduced (no s s^-1 neighbours), (2) its matrix is evaluated exactly over
Z[omega], omega = exp(i pi/5), with exact checks of determinant and unitarity, (3) the projective error
eps = sqrt(1 - |Tr(U_braid^dag U_target)|/2) is bounded from above with mpmath interval arithmetic, against the
closed-form target (SPEC section 4) evaluated in interval arithmetic.  Prints one line per claim.
"""
import json
import os
import sys
from fractions import Fraction
from mpmath import iv, mp
from mpmath.libmp import to_rational

HERE = os.path.dirname(os.path.abspath(__file__))
iv.dps = 160
mp.dps = 60

# ---------------- exact arithmetic in Z[omega] ----------------
Z0 = (0, 0, 0, 0)
Z1 = (1, 0, 0, 0)


def zadd(x, y):
    return tuple(a + b for a, b in zip(x, y))


def zsub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def zneg(x):
    return tuple(-a for a in x)


def zmul(x, y):
    r = [0] * 7
    for i in range(4):
        for j in range(4):
            r[i + j] += x[i] * y[j]
    # omega^4 = -1 + omega - omega^2 + omega^3, omega^5 = -1, omega^6 = -omega
    return (r[0] - r[4] - r[5], r[1] + r[4] - r[6], r[2] - r[4], r[3] + r[4])


def zconj(x):
    c0, c1, c2, c3 = x
    return (c0 + c1, -c1, c1 - c3, -c1 - c2)


WP = [Z1]
for _ in range(19):
    WP.append(zmul(WP[-1], (0, 1, 0, 0)))
assert WP[5] == (-1, 0, 0, 0) and WP[10] == Z1
TAU = (0, 0, 1, -1)     # omega^2 - omega^3 = 2 cos(2 pi / 5) = 1/phi


def mmul(A, B):
    a1, b1, c1, d1 = A
    a2, b2, c2, d2 = B
    return (zadd(zmul(a1, a2), zmul(TAU, zmul(b1, c2))), zadd(zmul(a1, b2), zmul(b1, d2)),
            zadd(zmul(c1, a2), zmul(d1, c2)), zadd(zmul(TAU, zmul(c1, b2)), zmul(d1, d2)))


MID = (Z1, Z0, Z0, Z1)
FM = (TAU, Z1, Z1, zneg(TAU))            # F = [[tau, sqrt(tau)], [sqrt(tau), -tau]]
S1 = (WP[6], Z0, Z0, WP[3])              # sigma_1 = diag(omega^-4, omega^3)
S1I = (WP[4], Z0, Z0, WP[7])
GENS = (S1, S1I, mmul(FM, mmul(S1, FM)), mmul(FM, mmul(S1I, FM)))
assert mmul(FM, FM) == MID and mmul(GENS[2], GENS[3]) == MID


def check_word(word):
    """Exact evaluation with exact structure checks. Returns (M, exp_sum) or raises."""
    if not all(g in (0, 1, 2, 3) for g in word):
        raise ValueError("bad generator")
    for i in range(len(word) - 1):
        if word[i] ^ 1 == word[i + 1]:
            raise ValueError("word not reduced at position %d" % i)
    M, e = MID, 0
    for g in word:
        M = mmul(M, GENS[g])
        e += 1 if g % 2 == 0 else -1
    a, b, c, d = M
    det = zsub(zmul(a, d), zmul(TAU, zmul(b, c)))
    dw = WP[(-e) % 10]
    if det != dw:
        raise ValueError("determinant")
    if zadd(zmul(a, zconj(a)), zmul(TAU, zmul(c, zconj(c)))) != Z1:
        raise ValueError("unitarity")
    if d != zmul(dw, zconj(a)) or b != zneg(zmul(dw, zconj(c))):
        raise ValueError("structure")
    return M, e


# ---------------- interval arithmetic (complex as pairs of real intervals) ----------------
def cmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def cadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def cexpi(t):
    return (iv.cos(t), iv.sin(t))


def zval(x):
    s = (iv.mpf(x[0]), iv.mpf(0))
    for j in range(1, 4):
        if x[j]:
            w = cexpi(j * iv.pi / 5)
            s = cadd(s, (x[j] * w[0], x[j] * w[1]))
    return s


def su2_iv(M, e):
    ph = cexpi(e * iv.pi / 10)
    st = iv.sqrt((iv.sqrt(5) - 1) / 2)
    a, b, c, d = M
    A, B, C, D = zval(a), zval(b), zval(c), zval(d)
    return (cmul(A, ph), cmul((B[0] * st, B[1] * st), ph), cmul((C[0] * st, C[1] * st), ph), cmul(D, ph))


def mm(P, Q):
    return (cadd(cmul(P[0], Q[0]), cmul(P[1], Q[2])), cadd(cmul(P[0], Q[1]), cmul(P[1], Q[3])),
            cadd(cmul(P[2], Q[0]), cmul(P[3], Q[2])), cadd(cmul(P[2], Q[1]), cmul(P[3], Q[3])))


def rz(t):
    a = cexpi(-t / 2)
    b = cexpi(t / 2)
    z = (iv.mpf(0), iv.mpf(0))
    return (a, z, z, b)


def ry(t):
    c, s = iv.cos(t / 2), iv.sin(t / 2)
    z = iv.mpf(0)
    return ((c, z), (-s, z), (s, z), (c, z))


def targets_iv():
    z = iv.mpf(0)
    h = 1 / iv.sqrt(2)
    H = ((z, h), (z, h), (z, h), (z, -h))
    T = rz(iv.pi / 4)
    X = ((z, z), (z, iv.mpf(1)), (z, iv.mpf(1)), (z, z))
    R3 = rz(iv.pi / 3)
    c, s = iv.cos(iv.pi / 5), iv.sin(iv.pi / 5)
    RPHI = ((c, z), (z, -s), (z, -s), (c, z))
    RY = ry(iv.pi / 4)
    HT = mm(H, T)
    UE = mm(mm(rz(iv.pi / 7), ry(iv.pi / 5)), rz(iv.pi / 11))
    return {"H": H, "T": T, "X": X, "Rz_pi_3": R3, "R_phi": RPHI, "Ry_pi_4": RY, "H_T": HT, "U_euler": UE}


TG = targets_iv()
NAMES = ["H", "T", "X", "Rz_pi_3", "R_phi", "Ry_pi_4", "H_T", "U_euler"]


def upper_end(x):
    """Exact rational value of the upper endpoint of an mpmath interval (no rounding)."""
    p, q = to_rational(x._mpi_[1])
    return Fraction(p, q)


def eps_upper(word, name):
    """Certified upper bound, as an exact Fraction, on the projective error of word against target name."""
    M, e = check_word(word)
    U = su2_iv(M, e)
    V = TG[name]
    tr = (iv.mpf(0), iv.mpf(0))
    for k in range(4):
        tr = cadd(tr, cmul((U[k][0], -U[k][1]), V[k]))
    ab = iv.sqrt(tr[0] ** 2 + tr[1] ** 2)
    x = 1 - ab / 2
    if upper_end(x) <= 0:
        return Fraction(0)
    return upper_end(iv.sqrt(iv.mpf(x.b)))


def fmt_up(F, digits=7):
    """Decimal string of the Fraction F >= 0, rounded upward to `digits` significant digits."""
    if F == 0:
        return "0"
    e = len(str(F.numerator)) - len(str(F.denominator))
    while Fraction(10) ** e > F:
        e -= 1
    while Fraction(10) ** (e + 1) <= F:
        e += 1
    y = F * Fraction(10) ** (digits - 1 - e)
    m = -((-y.numerator) // y.denominator)
    if m >= 10 ** digits:
        m //= 10
        e += 1
    s = str(m)
    return "%s.%se%+03d" % (s[0], s[1:], e)


def certify(words, tol):
    """Returns dict name -> (len, eps_upper as Fraction or error text, ok). Exact comparison with tol."""
    out = {}
    T = Fraction(tol)
    for n in NAMES:
        if n not in words:
            continue
        w = words[n]
        try:
            eu = eps_upper(w, n)
            out[n] = (len(w), eu, eu <= T)
        except ValueError as ex:
            out[n] = (len(w), str(ex), False)
    return out


def main():
    data = json.load(open(os.path.join(HERE, "words.json")))
    allok = True

    # sanity: closed-form targets agree with the pinned 50-digit targets.json of the problem
    pin = json.load(open(os.path.join(HERE, "runs", "targets_pinned.json")))["targets"]
    dev = mp.mpf(0)
    for n in NAMES:
        m = pin[n]["matrix"]
        for k in range(4):
            i, j = divmod(k, 2)
            re, im = mp.mpf(m[i][j][0]), mp.mpf(m[i][j][1])
            v = TG[n][k]
            dev = max(dev, abs(re - v[0].mid), abs(im - v[1].mid))
    print("info: max deviation closed-form vs pinned targets.json = %.1e" % float(dev))
    if dev > mp.mpf("1e-45"):
        print("targets mismatch")
        allok = False

    assert fmt_up(Fraction(83727942534253, 10 ** 22)) == "8.372795e-09"
    assert fmt_up(Fraction(1, 10 ** 8)) == "1.000000e-08" and fmt_up(Fraction(99999999, 10 ** 16)) == "1.000000e-08"
    # Best public lengths per target and tier. P = proposer's pinned words (L1/L2 at 1e-8, L3 at 1e-10).
    # I2715 = issue 2715 (independent concurrent work, lengths read from its issue text in input/related_issues.json).
    prop8 = {"H": 306, "T": 101, "X": 118, "Rz_pi_3": 98, "R_phi": 288, "Ry_pi_4": 317, "H_T": 308, "U_euler": 304}
    prop10 = {"H": 392, "T": 124, "X": 154, "Rz_pi_3": 114, "R_phi": 388, "Ry_pi_4": 396, "H_T": 396, "U_euler": 390}
    i2715_8 = {"H": 229, "T": 91, "X": 110, "Rz_pi_3": 93, "R_phi": 233, "Ry_pi_4": 241, "H_T": 239, "U_euler": 250}
    i2715_10 = {"H": 301, "T": 116, "X": 144, "Rz_pi_3": 110, "R_phi": 290, "Ry_pi_4": 290, "H_T": 305, "U_euler": 297}
    best8 = {n: min(prop8[n], i2715_8[n]) for n in NAMES}
    best10 = {n: min(prop10[n], i2715_10[n]) for n in NAMES}
    tot8, max8 = sum(i2715_8.values()), max(i2715_8.values())          # 1486, 250 (best public set at 1e-8)
    tot10, max10 = sum(i2715_10.values()), max(i2715_10.values())      # 1853, 305 (best public set at 1e-10)
    assert (tot8, max8, tot10, max10) == (1486, 250, 1853, 305)
    gen = ["H", "R_phi", "Ry_pi_4", "H_T", "U_euler"]
    one = ["T", "X", "Rz_pi_3"]

    w8 = data["eps_1e-8"]
    r8 = certify(w8, "1e-8")
    for n in NAMES:
        if n in r8:
            print("info: 1e-8 %-8s len %3d eps_upper %s  best public %3d (proposer %3d, issue 2715 %3d)  %s" % (
                n, r8[n][0], r8[n][1] if isinstance(r8[n][1], str) else fmt_up(r8[n][1]), best8[n], prop8[n], i2715_8[n],
                "shorter than every public word" if r8[n][0] < best8[n] else "NOT shorter than every public word"))

    # CLAIM 1: the five general targets, each certified at 1e-8 and strictly below the best public length
    ok1 = all(n in r8 and r8[n][2] and r8[n][0] < best8[n] for n in gen)
    print("CLAIM 1: %s  general targets at eps<=1e-8: %s, each strictly below the best public length %s" % (
        "PASS" if ok1 else "FAIL", {n: r8[n][0] for n in gen if n in r8}, {n: best8[n] for n in gen}))
    allok &= ok1

    # CLAIM 2: full set of 8 words at 1e-8, TOTAL_LEN < 1486 and MAX_LEN < 250 (best public set, issue 2715)
    ok2 = all(n in r8 and r8[n][2] for n in NAMES)
    tot = sum(r8[n][0] for n in NAMES if n in r8)
    mx = max(r8[n][0] for n in NAMES if n in r8)
    ok2 = ok2 and tot < tot8 and mx < max8
    print("CLAIM 2: %s  all 8 words certified at eps<=1e-8, TOTAL_LEN %d (best public 1486 by issue 2715, proposer 1849), MAX_LEN %d (best public 250, proposer 317)" % (
        "PASS" if ok2 else "FAIL", tot, mx))
    allok &= ok2

    # 1e-10 tier
    w10 = data["eps_1e-10"]
    r10 = certify(w10, "1e-10")
    for n in NAMES:
        if n in r10:
            print("info: 1e-10 %-8s len %3d eps_upper %s  best public %3d (proposer %3d, issue 2715 %3d)  %s" % (
                n, r10[n][0], r10[n][1] if isinstance(r10[n][1], str) else fmt_up(r10[n][1]), best10[n], prop10[n], i2715_10[n],
                "shorter than every public word" if r10[n][0] < best10[n] else "NOT shorter than every public word"))

    # CLAIM 3: the single-rotation targets at both tiers. All 6 are certified and strictly below the proposer's
    # lengths. The set of those strictly below every public length (including issue 2715) is exactly CLAIMED_BEATS.
    CLAIMED_BEATS = {("1e-8", "T"), ("1e-10", "T")}
    beats = set()
    ok3 = True
    for tier, r, bp, bb in (("1e-8", r8, prop8, best8), ("1e-10", r10, prop10, best10)):
        for n in one:
            ok3 = ok3 and n in r and r[n][2] and r[n][0] < bp[n]
            if n in r and r[n][2] and r[n][0] < bb[n]:
                beats.add((tier, n))
    ok3 = ok3 and beats == CLAIMED_BEATS
    print("CLAIM 3: %s  T, X, Rz_pi_3 at 1e-8 %s and at 1e-10 %s, all below the proposer's lengths. Strictly below every public word (incl. issue 2715): %s. Not below issue 2715: %s" % (
        "PASS" if ok3 else "FAIL", {n: r8[n][0] for n in one}, {n: r10[n][0] for n in one},
        sorted(beats), sorted(("%s %s %d vs %d" % (t, n, (r8 if t == "1e-8" else r10)[n][0], (best8 if t == "1e-8" else best10)[n]))
                              for t in ("1e-8", "1e-10") for n in one if (t, n) not in beats)))
    allok &= ok3

    # CLAIM 4: 1e-10 tier, all 8 certified, general targets below every public word, totals below the best public set
    ok4 = all(n in r10 and r10[n][2] for n in NAMES)
    t10 = sum(r10[n][0] for n in NAMES if n in r10)
    m10 = max(r10[n][0] for n in NAMES if n in r10)
    ok4 = ok4 and t10 < tot10 and m10 < max10 and all(r10[n][0] < best10[n] for n in gen)
    print("CLAIM 4: %s  all 8 words certified at eps<=1e-10, general targets %s strictly below the best public %s, TOTAL_LEN %d (best public 1853 by issue 2715, proposer 2354), MAX_LEN %d (best public 305, proposer 396)" % (
        "PASS" if ok4 else "FAIL", {n: r10[n][0] for n in gen}, {n: best10[n] for n in gen}, t10, m10))
    allok &= ok4

    # CLAIM 5: negative controls must be rejected
    neg = []
    w = list(w8["H"])
    neg.append(("H word with last letter removed", certify({"H": w[:-1]}, "1e-8")["H"][2] is False))
    neg.append(("H word checked against target R_phi", certify({"R_phi": w}, "1e-8")["R_phi"][2] is False))
    bad = w[:5] + [w[4] ^ 1] + w[5:]
    neg.append(("unreduced word (inserted inverse)", certify({"H": bad}, "1e-8")["H"][2] is False))
    neg.append(("empty word against H", certify({"H": []}, "1e-8")["H"][2] is False))
    neg.append(("T word at the tighter tolerance 4.8e-9", certify({"T": w8["T"]}, "4.8e-9")["T"][2] is False))
    # the X word at 1e-8 must fail against the issue 2715 length 110
    neg.append(("X at 1e-8 as shorter than issue 2715", not (r8["X"][0] < i2715_8["X"])))
    ok5 = all(x[1] for x in neg)
    print("CLAIM 5: %s  negative controls rejected: %s" % ("PASS" if ok5 else "FAIL", ", ".join("%s=%s" % (a, "rejected" if b else "ACCEPTED") for a, b in neg)))
    allok &= ok5
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
