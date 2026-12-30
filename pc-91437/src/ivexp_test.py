# How often does the library exponential mpmath.iv.exp miss the true value? python3 ivexp_test.py [samples per precision] [seed]
# Arguments are exact dyadic numbers +-m/2^j, log-uniform in size between about 2^-40 and 50. Reference: exp at 900 bits.
# The checker does not use mpmath.iv.exp. Its own exponential is tested here on every 20th argument.
import os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import mpmath, verify as V
from mpmath import iv, mp
n = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
mp.prec = 900
print('mpmath', mpmath.__version__, 'seed', seed)
for bits in (230, 260):
    iv.prec = bits; rng = random.Random(seed); miss = own = tested = owntested = 0; worst = mp.mpf(0); arg = 'none'
    while tested < n:
        m, j = rng.randrange(2**79, 2**80)*rng.choice((1, -1)), rng.randrange(74, 120)
        if abs(m) > 50*2**j: continue
        tested += 1; t = iv.mpf(m)/iv.mpf(2**j); y = mp.exp(mp.mpf(m)/mp.mpf(2)**j)
        X = iv.exp(t); a, b = mp.mpf(X.a), mp.mpf(X.b)
        if not a <= y <= b:
            miss += 1; d = max(a - y, y - b)/y
            if d > worst: worst, arg = d, '%d/2^%d' % (m, j)
        if tested % 20 == 0:
            Z = V.exp(t); owntested += 1; own += not (mp.mpf(Z.a) <= y <= mp.mpf(Z.b))
    print('%d bits: library misses %d of %d, largest relative miss %s at argument %s. Own exponential misses %d of %d' % (
        bits, miss, tested, mp.nstr(worst, 3), arg, own, owntested))
