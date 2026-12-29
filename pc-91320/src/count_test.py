"""Independent numerical count (not part of the proof).  mpmath, 40 digits, exponential integrals, 4x4 determinant.
Counts sign changes of the determinant in m on a grid and checks the incident wave at each root from the null vector.
Usage: count_test.py SEED NUMBER"""
import sys, random, mpmath as mp
mp.mp.dps = 40
def G(m, d):
    z = mp.polyroots([1, 0, 0, 0, m, -1 - m], maxsteps=200, extraprec=200); g = [mp.mpf(0)] * 3; A = B = mp.mpf(0)
    for y in z:
        w = y ** 5 / (5 * y ** 4 + m); r = abs(y - 1) < mp.mpf(10) ** -25; e = mp.exp(1j * y * d) * mp.e1(1j * y * d) / mp.pi
        if r: e = mp.exp(1j * d) * mp.e1(1j * mp.mpf(d)) / mp.pi
        elif y.real > 0 and y.imag > 0: e += 2j * mp.exp(1j * y * d)
        if not r: A -= (w * mp.log(-y)).real / mp.pi; B += (w * y * y * mp.log(-y)).real / mp.pi
        for i in range(3): g[i] += (w * (1j * y) ** i * e).real
    return g, A, B, 1 / (5 + m)
def matrix(m, d):
    (g0, g1, g2), A, B, c = G(m, d); s, k = mp.sin(d), mp.cos(d)       # G(d), and G(-d) = K(d) - c sin d
    return mp.matrix([[A, c, g0 - 2 * c * s, -g1 + 2 * c * k], [c, B, -g1 + 2 * c * k, g2 + 2 * c * s], [g0, g1, A, c], [g1, g2, c, B]])
def main():
    rnd = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); ds = 0.1082709057865; good = 0
    for i in range(n):
        d = mp.mpf(ds) * mp.mpf(10) ** (rnd.uniform(-5, -0.0005) if i % 2 else rnd.uniform(0.0005, 2.0)); L = float(mp.log10(d))
        M = [mp.mpf(0)] + [mp.mpf(10) ** mp.mpf(min(L, 0) - 1.2 + j * 0.04) for j in range(60)] + [mp.mpf(10) ** mp.mpf(min(L, 0) + 1.2 + j * 0.3) for j in range(1, 25)]
        f = lambda m: mp.det(matrix(m, d)); v = [f(m) for m in M]; roots = []
        for a, b, x, y in zip(M, M[1:], v, v[1:]):
            if x * y < 0:
                for _ in range(45):
                    c = (a + b) / 2; t = f(c)
                    if t * x < 0: b = c
                    else: a, x = c, t
                U, S, V = mp.svd_r(matrix((a + b) / 2, d)); P1, Q1, P2, Q2 = V[3, 0], V[3, 1], V[3, 2], V[3, 3]
                amp = abs((P1 + 1j * Q1) * mp.exp(1j * d / 2) + (P2 + 1j * Q2) * mp.exp(-1j * d / 2)); roots.append((mp.nstr(a, 8), mp.nstr(amp, 3)))
        want = 2 if d < ds else 0; good += len(roots) == want; print('d = %s: %d roots (theorem %d)' % (mp.nstr(d, 8), len(roots), want), roots, flush=True)
    print('agree %d of %d' % (good, n))
main()
