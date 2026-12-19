"""Exact Z[omega] (4-int, basis 1, w, w^2, w^3, Phi_10(w)=0) braid matrices and a beam synthesizer."""
import cmath, math

def zmul(x, y):
    c = [0] * 7
    for i in range(4):
        xi = x[i]
        if xi:
            for j in range(4):
                c[i + j] += xi * y[j]
    # w^4 = w^3 - w^2 + w - 1, w^5 = -1, w^6 = -w
    c0 = c[0] - c[4] - c[5]
    c1 = c[1] + c[4] - c[6]
    c2 = c[2] - c[4]
    c3 = c[3] + c[4]
    return (c0, c1, c2, c3)

def zadd(x, y):
    return (x[0] + y[0], x[1] + y[1], x[2] + y[2], x[3] + y[3])

def zneg(x):
    return (-x[0], -x[1], -x[2], -x[3])

def zw(x):  # multiply by w
    return (-x[3], x[0] + x[3], x[1] - x[3], x[2] + x[3])

ZERO = (0, 0, 0, 0); ONE = (1, 0, 0, 0)
ZTAU = (0, 0, 1, -1)
def wpow(k):
    x = ONE
    for _ in range(k % 10):
        x = zw(x)
    return x

def mmul(A, B):
    a, b, c, d = A; a2, b2, c2, d2 = B
    return (zadd(zmul(a, a2), zmul(ZTAU, zmul(b, c2))), zadd(zmul(a, b2), zmul(b, d2)),
            zadd(zmul(c, a2), zmul(d, c2)), zadd(zmul(ZTAU, zmul(c, b2)), zmul(d, d2)))

GS1 = (zneg(wpow(1)), ZERO, ZERO, wpow(3))
GS1I = (zneg(wpow(9)), ZERO, ZERO, wpow(7))
GF = (ZTAU, ONE, ONE, zneg(ZTAU))
GS2 = mmul(GF, mmul(GS1, GF))
GS2I = mmul(GF, mmul(GS1I, GF))
GENS = [GS1, GS1I, GS2, GS2I]          # ids 0..3 as in the problem
INV = [1, 0, 3, 2]
IDM = (ONE, ZERO, ZERO, ONE)

def canon(M):
    best = None
    X = M
    for _ in range(10):
        key = X[0] + X[1] + X[2] + X[3]
        if best is None or key < best:
            best = key
        X = tuple(zw(e) for e in X)
    return best

PH = math.sqrt((1 + 5 ** 0.5) / 2)
R = math.acosh((1 + 5 ** 0.5) / 2)
ZC = cmath.exp(3j * math.pi / 5)
ZR = cmath.exp(1j * math.pi / 5)
CH, SH = math.cosh(R / 2), math.sinh(R / 2)

def gv(x):
    return x[0] + x[1] * ZC + x[2] * ZC ** 2 + x[3] * ZC ** 3

def rv(x):
    return x[0] + x[1] * ZR + x[2] * ZR ** 2 + x[3] * ZR ** 3

def disp_p(M):
    """Hyperbolic displacement d(p, M p) of the conjugate action, p = midpoint (float)."""
    s = 1j * PH
    a, b, c, d = gv(M[0]), gv(M[1]) * s, gv(M[2]) * s, gv(M[3])
    det = gv(zadd(zmul(M[0], M[3]), zneg(zmul(ZTAU, zmul(M[1], M[2])))))
    r = cmath.sqrt(det)
    a, b, c, d = a / r, b / r, c / r, d / r
    # T = [[CH, i SH], [-i SH, CH]] maps 0 to p.  alpha' = (T^-1 M T)_00
    # full product: T^-1 = [[CH, -i SH], [i SH, CH]]
    t00, t01, t10, t11 = CH, 1j * SH, -1j * SH, CH
    i00, i01, i10, i11 = CH, -1j * SH, 1j * SH, CH
    m00 = a * t00 + b * t10; m10 = c * t00 + d * t10
    al = i00 * m00 + i01 * m10
    x = max(abs(al), 1.0)
    return 2 * math.acosh(x)

def bfs_table(K):
    table = {canon(IDM): []}
    frontier = [(IDM, [])]
    for L in range(1, K + 1):
        nxt = []
        for M, w in frontier:
            for g in range(4):
                if w and g == INV[w[-1]]:
                    continue
                X = mmul(M, GENS[g])
                key = canon(X)
                if key not in table:
                    table[key] = w + [g]
                    nxt.append((X, w + [g]))
        frontier = nxt
    return table

def word_matrix(w):
    M = IDM
    for g in w:
        M = mmul(M, GENS[g])
    return M

def beam_synth(M, table, width=3000, maxdepth=120):
    """Find a word for M (projectively): M = g1 ... gt * table_word.  Returns best word found."""
    beam = [(disp_p(M), M, [])]
    best = None
    for t in range(maxdepth):
        for dsp, X, w in beam:
            hit = table.get(canon(X))
            if hit is not None:
                cand = w + hit
                if best is None or len(cand) < len(best):
                    best = cand
        if best is not None and t >= len(best):
            break
        nxt = {}
        for dsp, X, w in beam:
            for g in range(4):
                if w and g == INV[w[-1]]:
                    continue
                Y = mmul(GENS[INV[g]], X)
                k = canon(Y)
                if k in nxt:
                    continue
                nxt[k] = (disp_p(Y), Y, w + [g])
        beam = sorted(nxt.values(), key=lambda e: e[0])[:width]
    return best
