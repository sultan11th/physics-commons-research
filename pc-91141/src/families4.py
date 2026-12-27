"""Numerical test of the estimate in section A5 of proof.md, including extreme parameters.
For each family: smallest value of max|k_j(B) k_k(C)| / (a(B) a(C)) over (j,k) in {(3,3),(3,5),(5,3)},
for 2x2 the denominator is a(C)^3 a(B), and the largest ||B||, ||C||. Written without the formulas of the proof:
cumulants come from moments, a(.) from the cumulative function. This is a test and not part of the proof.
usage: python3 -I families4.py OUT_FILE SAMPLES"""
import sys, random
from decimal import Decimal as De, getcontext
from multiprocessing import Pool


def norm(w):
    s = sum(w)
    return [x / s for x in w]


def cum(w, xs):
    m1 = sum(a * x for a, x in zip(w, xs))
    c = [sum(a * (x - m1) ** j for a, x in zip(w, xs)) for j in range(6)]
    return c[3], c[5] - 10 * c[3] * c[2]


def asym(w, xs):
    m1 = sum(a * x for a, x in zip(w, xs))
    ev = sorted([(x - m1, a) for a, x in zip(w, xs)] + [(m1 - x, -a) for a, x in zip(w, xs)])
    t = c = De(0)
    for (x, a), (y, _) in zip(ev, ev[1:]):
        c += a
        t += abs(c) * (y - x)
    return t


def draw(ty, rng):
    e = lambda r=8: De(10) ** De(rng.uniform(-r, r))
    near = lambda x: x * (1 + rng.choice((-1, 1)) * De(10) ** De(rng.uniform(-9, -1)))
    I = [De(i) for i in range(4)]
    if ty == 0:
        y = De(1) / (2 + e())
        return [De(1), e()], [De(0), y], [De(1), e()], [De(0), 1 - y]
    if ty == 1:
        b2 = e()
        u = De(rng.uniform(-1, 1)) if rng.random() < .5 else e()
        if rng.random() < .3:
            u = near(De(-1)) if rng.random() < .5 else u
            u = max(u, De(-1))
        return [De(1), e()], I[:2], [De(1), u * b2.sqrt(), b2], I[:3]
    if ty == 2:
        t = 1 / (1 + e())
        q = 2 - t
        be = e()
        if q > De('1.5') and rng.random() < .5:
            be = near(q * (2 * q - 3) / (2 * q + 3))
        return [De(1), t], I[:2], [De(1), -t, De(1), be], I
    if ty == 3:
        b, c = 1 + e(), 1 / (1 + e())
        r = rng.random()
        if r < .3:                      # near kappa_3(C)=0
            k = 1 + 3 * De(rng.random()) ** 4 + De(10) ** -9
            c = near(k * (k - 1) / (k + 8))
            b = (k * k - 1) / c
        elif r < .6:                    # near kappa_3(B)=0
            k = De(rng.uniform(6.8285, 7.99999999))
            b = near(k * (k + 1) / (8 - k))
            c = (k * k - 1) / b
        if not (b > 1 > c > 0):
            return None
        k = (1 + b * c).sqrt()
        return [De(1), k, c], I[:3], [De(1), -k, b], I[:3]
    s = De(2).sqrt() + e()
    if rng.random() < .3:
        s = near(4 + 2 * De(2).sqrt())
    return [De(1), -s, s * s - 1], I[:3], [De(1), s, De(1), 1 / s], I


def run(a):
    ty, seed, n = a
    getcontext().prec = 80
    rng = random.Random(100 * ty + seed)
    lo, tv = None, De(0)
    for _ in range(n):
        z = draw(ty, rng)
        if z is None:
            continue
        C, xc, B, xb = z
        C, B = norm(C), norm(B)
        aC, aB = asym(C, xc), asym(B, xb)
        if min(aC, aB) < De(10) ** -40:
            continue
        c3, c5 = map(abs, cum(C, xc))
        b3, b5 = map(abs, cum(B, xb))
        v = max(b3 * c3, b3 * c5, b5 * c3) / (aC ** (3 if ty == 0 else 1) * aB)
        lo = v if lo is None else min(lo, v)
        tv = max(tv, sum(map(abs, B)), sum(map(abs, C)))
    return ty, lo, tv


if __name__ == '__main__':
    n = int(sys.argv[2])
    with Pool(25) as p:
        r = p.map(run, [(ty, s, n) for ty in range(5) for s in range(5)], chunksize=1)
    with open(sys.argv[1], 'w') as f:
        for ty, nm in enumerate(('2x2', 'grid', 'F1', 'F2', 'F3')):
            q = [x for x in r if x[0] == ty]
            f.write('%-5s smallest ratio %.4e  (per seed: %s)  largest norm %.3f\n' % (
                nm, min(x[1] for x in q), ' '.join('%.2e' % x[1] for x in q), max(x[2] for x in q)))
