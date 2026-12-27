"""Second implementation of the leaf test of proof.md section 7, with the interval library mpmath.iv (60 bit).
It imports nothing from verify.py. It has its own tree reader, its own order of the operations in the
second bound and its own choice of the test radii. The arctangents are taken from mpmath with 40 digits and widened.

usage: python3 -I second_check.py COVER.BIN SHARE_INDEX SHARES STEP OUTFILE
tests every STEP-th leaf of each type whose running number is SHARE_INDEX modulo SHARES."""
import sys, zlib, struct, math, time
import mpmath as mp
from mpmath import iv
iv.prec = 60; mp.mp.dps = 40
M = iv.mpf
def lo(a): return mp.mpf(a.a)
def hi(a): return mp.mpf(a.b)
def J(a, b): return M([a, b])
def pos(a): return J(max(lo(a), 0), max(hi(a), 0))
def meet(a, l, h): return J(min(max(lo(a), l), h), max(min(hi(a), h), l))
def sq(a): return a ** 2
def rt(a): return iv.sqrt(pos(a))
EPS = mp.mpf(10) ** -35

def tree(path):
    raw = zlib.decompress(open(path, 'rb').read()); m, = struct.unpack('<I', raw[:4])
    ends = struct.unpack('<%dd' % (m + 1), raw[4:12 + 8 * m]); sym = raw[12 + 8 * m:]
    level = [((ends[i], ends[i + 1]), (0., 1.), (0., 1.), (0., 1.)) for i in range(m)]; p = 0
    while level:
        nxt = []
        for box in level:
            s = sym[p]; p += 1
            if s >= 4: yield s - 4, box; continue
            a, b = box[s]; c = (a + b) / 2
            nxt.append(box[:s] + ((a, c),) + box[s + 1:]); nxt.append(box[:s] + ((c, b),) + box[s + 1:])
        level = nxt
    if p != len(sym): raise ValueError('tree')

def Fm(c, w2):
    """F of Lemma 3(c), arguments mpf, value accurate to far better than EPS"""
    w = mp.sqrt(w2); t = -mp.asin(c)
    for B in ((1 + w) / (1 - w), (1 - w) / (1 + w)): t += c / mp.sqrt(B + c * c) * mp.atan(mp.sqrt((B + c * c) / (1 - c * c)))
    return t / (2 * mp.pi)
F0 = Fm(mp.mpf(1) / 2, mp.mpf(1) / 3)
C0 = mp.mpf(1) / 25

class Empty(Exception): pass
def source(box):
    sg, z, s, ze = (J(*q) for q in box); x = sq(sg); r = 1 + x; Q = (1 + sq(z)) / 2; kh = z * s; k = sg * kh
    if lo(k) ** 2 > .5: raise Empty
    k = J(lo(k), min(hi(k), mp.sqrt(.5) + EPS)); kap = k * x
    if lo(kap) > 1: raise Empty
    e2 = 1 - sq(k); e = rt(e2); a2 = pos(1 - sq(kap))
    if hi(sq(z) - r * sq(kh) / e2 - x * e2 * sq(Q) / r) < 0: raise Empty
    b = rt(a2 * (1 - ze)); Sig = sq(r) + a2 * ze; g = Q * (1 + a2 * ze / sq(r))
    if lo(g) > 1: raise Empty
    g = meet(g, mp.mpf(1) / 2, 1); N = Sig / (2 * r * e) - x * e * (1 - g / 2)
    if lo(b) > 0: v = N / b
    else: v = J(lo(N) / hi(b) - EPS if lo(N) > 0 else -mp.inf, hi(N) / hi(b) + EPS if hi(N) < 0 else mp.inf)
    low = lo(M(.5) - x * (1 - sq(z)) / 4); vl = max(lo(v), low) if low >= 0 else lo(v)
    vm = hi(rt(1 - g))
    if vl > vm or hi(v) < -vm: raise Empty
    v = J(max(vl, -vm), max(min(hi(v), vm), max(vl, -vm)))
    if hi(1 - g - sq(v)) < 0: raise Empty
    return sg, x, r, z, Q, kh, k, e, e2, b, Sig, g, v

def f_lam(k, x, r, e, rho, lams):
    best = None
    for l in lams:
        if not l < .98: continue
        E1 = (k + l - rho * math.sqrt((1 + k) * l * (2 * k + l * (1 - k)))) / (e * (1 - l)); d = x * (1 - l) * (1 - k)
        B = (E1 + 1 / e) / (1 - d / (2 * r))
        if best is None or B < best[0]: best = (B, l)
    return best[1]
mid = lambda a: float(lo(a) + hi(a)) / 2
GRID = [0.] + [(i / 60) ** 2 for i in range(1, 60)]
def lam_for(k, x, r, e, rho):
    l0 = f_lam(k, x, r, e, rho, GRID); s = math.sqrt(l0)
    fine = [max(0., s + j / 480) ** 2 for j in range(-8, 9)] + [k * t for t in (0, .1, .2, .3, .5, .7, 1, 1.5, 2, 3, 5, 8, 12, 20, 40)]
    return f_lam(k, x, r, e, rho, fine)

def radii(k, x, r, e, rho):
    """candidates for lambda, the one with the smallest upper end of the interval bound is used"""
    a = math.sqrt(lam_for(k, x, r, e, rho))
    return [M(min(max(a + t, 0.), .985) ** 2) for t in (0, -.03, -.015, .015, .03)]

NC, NP, PARTS, NB = 20, 10, 3, 32
def first(src):
    """lower bound of (P-P_*)/sigma"""
    sg, x, r, z, Q, kh, k, e, e2, b, Sig, g, v = src
    if not lo(b) > 0: return -mp.inf
    if lo(v) >= 0:
        w = 1 - lo(g) / (1 - lo(v) ** 2) + EPS
        if w < 0: raise Empty                         # w^2>=0 for every source, remark after Lemma 4
        num = Fm(lo(v), w) - F0 - EPS
    else: num = -Fm(-lo(v), max(1 - hi(g) / (1 - max(abs(lo(v)), abs(hi(v))) ** 2) - EPS, 0)) - F0 - EPS
    main = num / hi(sg) if num >= 0 else (num / lo(sg) if lo(sg) > 0 else -mp.inf)
    if hi(x) < 1:
        Z = min(lo(z) ** 2, mp.mpf(1) / 2); y = max(Fm(mp.mpf(1) / 2, max(1 - 2 * (1 + Z) / 3, 0)) - F0 - EPS, 0) if Z > 0 else 0
        main = max(main, (y / hi(sg) - hi(sg) / 12) * 1 - EPS)
    main = M(main) - M(EPS); h2 = meet(1 - g - sq(v), 0, .5); cp = Sig / (2 * r * b * e); X = M(0)
    for i in range(NC):
        rho = J(lo(iv.sqrt(1 - sq(M(i + 1) / NC))), hi(iv.sqrt(1 - sq(M(i) / NC)))) if i + 1 < NC else J(0, hi(iv.sqrt(1 - sq(M(i) / NC))))
        rm = M(hi(rho)); tau = M(lo(1 / rm - 1)) if i else M(0); q = e2 * tau
        ds = q * sg + rt(q * (q * sq(sg) + 2 * r))
        dl = lo(cp * ds / (r + sg * ds) + sg * e * (tau + g / 2) / b)              # (13)/sigma
        room = lo(v) + mp.mpf('.95')
        if hi(M(dl) * M(hi(sg))) > room: dl = lo(M(room) / M(hi(sg)))
        if dl <= 0: continue
        for j in range(PARTS):
            xi = v - M(dl) * sg * J(lo(M(j) / PARTS), hi(M(j + 1) / PARTS)); A2 = M(hi(sq(1 - v * rho * xi))); c = 1 - sq(xi); H2 = M(max(lo(h2 * sq(rho) * c), 0))
            X += M(lo(2 * g * (A2 + H2) / sq(A2 - H2) / rt(c) * M(dl)))
    X = X / (PARTS * NC) / (4 * iv.pi)
    w2 = meet(1 - g / (1 - sq(v)), 0, .5); Y = M(0); f = [mid(t) for t in (k, x, r, e)]; f[0] = float(hi(k))
    small = lo(sg) == 0
    for j in range(NP):
        t0, t1 = M(j) / NP, M(j + 1) / NP; cs = (1 - sq(t0)) / (1 + sq(t0)); s2 = sq(2 * t1 / (1 + sq(t1)))
        n0 = M(min(hi(rt(1 - sq(M(max(lo(v), 0)))) * cs), 1)); ro = M(lo(rt(1 - sq(n0))))
        if small:                                     # lambda = k l, everything divided by sigma
            n = float(hi(n0)); l = M(min(1 / max(n, 1e-3) - 1, .9 / max(f[0], 1e-9))); lam = k * l
            E = kh * (1 + l - ro * iv.sqrt(1 + k) * rt(l * (2 + l * (1 - k)))) / (e * (1 - lam)); d1 = (1 - lam) * (1 - k)
            Bd = E / (1 - x * d1 / (2 * r)) + sg * (d1 / ((2 * r - x * d1) * e) - e * Q / r)
        else:
            Bd = None
            for l in radii(*f, float(lo(ro))):
                d = x * (1 - l) * (1 - k); E = (k + l - ro * iv.sqrt(1 + k) * rt(l * (2 * k + l * (1 - k)))) / (e * (1 - l))
                t = (E / (1 - d / (2 * r)) + d / ((2 * r - d) * e) - x * e * Q / r) / sg
                if Bd is None or hi(t) < hi(Bd): Bd = t
        La = M(max(hi(cp * e * Bd), 0)); u1 = v + La * sg; den = 1 - v * u1
        cap = hi(1 / M(lo(sg))) if lo(sg) > 0 else mp.inf
        T = min(hi(La / M(lo(den))), cap) if hi(u1) < 1 and lo(den) > 0 else cap
        if T == mp.inf: return -mp.inf
        y = w2 * M(min(hi(s2), 1)); psi = 2 * (mp.atan(mp.mpf(j + 1) / NP) - mp.atan(mp.mpf(j) / NP)) + EPS
        Y += M(hi(2 * meet(g / (1 - sq(v)), .5, 1) * (1 + y) / sq(1 - y) * M(T) * M(psi)))
    return lo(main + X - Y / (4 * iv.pi))

def second(src):
    """lower bound of P-P_*, formula (15), with the cuts taken from (9) and from the definition of B(y0)"""
    sg, x, r, z, Q, kh, k, e, e2, b, Sig, g, v = src; S = x * e; tot = M(0); f = [mid(t) for t in (k, x, r, e)]; f[0] = float(hi(k))
    vn = max(-lo(v), 0); hb = rt(1 - g)
    for i in range(NB):
        n1 = M(i + 1) / NB; rho = J(lo(rt(1 - sq(n1))), hi(rt(1 - sq(M(i) / NB)))); tau = M(max(lo(1 / M(hi(rho)) - 1), 0)) if i else M(0)
        q = x * e2 * tau; To = rho / e * r / (r + q + rt(q * (q + 2 * r)))
        ro = M(lo(rho)); Ti = None
        for l in radii(*f, float(lo(rho))):
            d = x * (1 - l) * (1 - k); t = ((k + l - ro * iv.sqrt(1 + k) * rt(l * (2 * k + l * (1 - k)))) / (1 - l) + 1) / e / (1 - d / (2 * r))
            if Ti is None or hi(t) < hi(Ti): Ti = t
        eta = min(lo(G / ((G + (1 - G) * sq(n1)) * iv.sqrt(G + (1 - G) * sq(n1)))) for G in (M(lo(g)), M(hi(g))))
        m2 = meet(sq(rho) * (1 - g), 0, .5); m = rt(m2)
        for T in (To, Ti):
            top = hi(T * Sig / (2 * r) - S); dn = b * rho
            xi = hi(M(top) / M(hi(dn))) if top < 0 else (hi(M(top) / M(lo(dn))) if lo(dn) > 0 else mp.inf)
            if xi >= 1: continue
            th = mp.acos(max(xi, -1)) / mp.pi - EPS; l0 = 1 - th if xi <= 0 else hi(1 - M(max(th, 0)) * (1 - m2) * iv.sqrt(1 - m2))
            loss = l0
            if vn > 0:
                br = lo(1 - rho * M(vn) / (1 - rho * hb)); alt = hi(M(1 - th) * sq(1 + m) / iv.sqrt(1 - m2))
                loss = min(alt, hi(M(l0) / sq(M(br)))) if br > 0 else alt
            if loss < 1: tot += M(eta) * (1 - M(loss)) / (2 * NB)
    return lo(tot) - (F0 + mp.mpf(1) / 2) - EPS

def leaf(mode, box, depth):
    """bound on a leaf. If this program does not reach the goal on the leaf itself, it halves the leaf (at most 8 times)."""
    try:
        src = source(box); val = -mp.inf if mode == 3 else (second(src) if mode == 2 else first(src))
    except Empty: return mp.inf, 1
    if val >= C0 or depth == 8: return val, 1
    w = [(b - a) / (max(a, .1) if i == 0 else 1) for i, (a, b) in enumerate(box)]; i = w.index(max(w)); a, b = box[i]; c = (a + b) / 2
    p, q = (leaf(mode, box[:i] + (t,) + box[i + 1:], depth + 1) for t in ((a, c), (c, b)))
    return min(p[0], q[0]), p[1] + q[1]

def main():
    path, idx, shares, step, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    split = 0; cnt = [0] * 4; done = [0] * 4; bad = []; low = [mp.inf] * 4; t = time.time()
    for mode, box in tree(path):
        c = cnt[mode]; cnt[mode] += 1
        if (c % step if mode else 0) or (c // (step if mode else 1)) % shares != idx: continue
        done[mode] += 1
        val, parts = leaf(mode, box, 0); split += parts > 1
        if not val >= C0: bad.append((mode, box, float(val)))
        if val < low[mode]: low[mode] = val
    with open(out, 'w') as f:
        f.write('share %d of %d, step %d: leaves by type %s, tested %s, halved %d, failed %d, smallest bounds %s, %.0f s\n' % (idx, shares, step, cnt, done, split, len(bad), [float(q) for q in low[:3]], time.time() - t))
        for q in bad[:200]: f.write(repr(q) + '\n')
if __name__ == '__main__': main()
