"""This program checks solutions and certificates. It does not check that the lists of solutions are complete.
Cross-check of runs/certificates.json with code that shares nothing with verify.py (numpy, arithmetic modulo a 61-bit prime).
Usage: python3 -I cross_check.py ../runs/certificates.json [fan_gram.json]
1. Every listed matrix satisfies all amplitude conditions (Pfaffians by skew elimination modulo p).
2. Every certificate lambda: sum over nonempty S of lambda_S ((-1)^e(S+v) - Pf(B[S+v])) = 1 for random last rows x, y.
3. The 97 five-cycle solutions, moved to the fan K1+P4 by two local complementations (floating point), give the same set of Gram matrices
   as a separate numerical enumeration (random starts, least squares)."""
import sys, json, itertools, random, collections
import numpy as np
p = 2305843009213693921                                   # prime, 1 mod 4 (checked below)
def is_prime(n):
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x*x % n
            if x == n - 1: break
        else: return False
    return True
assert is_prime(p) and p % 4 == 1
im = next(pow(a, (p - 1)//4, p) for a in range(2, 100) if pow(a, (p - 1)//2, p) == p - 1); assert im*im % p == p - 1
def frac(s):
    a, _, b = s.partition('/'); return int(a)*pow(int(b or 1), -1, p) % p
def md(s): r, i = s.split(','); return (frac(r) + im*frac(i)) % p
def fl(s):
    r, i = s.split(','); f = lambda t: int(t.split('/')[0])/int((t + '/1').split('/')[1]); return complex(f(r), f(i))
def pf(M):
    M = [r[:] for r in M]; n = len(M); res = 1
    for k in range(0, n, 2):
        j = next((j for j in range(k + 1, n) if M[k][j]), None)
        if j is None: return 0
        if j != k + 1:
            M[j], M[k + 1] = M[k + 1], M[j]
            for r in M: r[j], r[k + 1] = r[k + 1], r[j]
            res = -res
        a = M[k][k + 1]; res = res*a % p; ia = pow(a, -1, p)
        for i in range(k + 2, n):
            for l in range(k + 2, n):
                M[i][l] = (M[i][l] + (M[i][k]*M[k + 1][l] - M[i][k + 1]*M[k][l])*ia) % p
    return res % p
def sub(M, S): ix = [m for s in S for m in (2*s, 2*s + 1)]; return [[M[a][b] for b in ix] for a in ix]
C5 = {(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)}
def graph(steps):
    E = set(C5); n = 5
    for nb in steps: E |= {(i, n) for i in nb}; n += 1
    return n, E
sgn = lambda S, E: (-1)**sum(q in E for q in itertools.combinations(S, 2))
def subs(n): return [S for k in range(1, n + 1) for S in itertools.combinations(range(n), k)]
data = json.load(open(sys.argv[1])); rng = random.Random(7)
sols = {'C5': []}; ok = True
steps_of = {'C5': [], 'C5+(0, 1)': [(0, 1)], 'C5+(0, 1)+(0, 1, 2)': [(0, 1), (0, 1, 2)]}
for name, st in steps_of.items():
    n, E = graph(st); Ms = [[[md(x) for x in r] for r in A] for A in data[name]]; sols[name] = Ms
    good = all((pf(sub(A, S)) - sgn(S, E)) % p == 0 for A in Ms for S in subs(n)); ok &= good
    print('solutions', name, len(Ms), 'all conditions hold:', good)
for name, base, last in (('W5', 'C5', (0, 1, 2, 3, 4)), ('BW3', 'C5+(0, 1)', (0, 1, 3)), ('W7', 'C5+(0, 1)+(0, 1, 2)', (0, 1, 3, 4, 5))):
    n, E = graph(steps_of[base] + [last]); SS = subs(n - 1); good = len(data['certificate ' + name]) == len(sols[base]) > 0
    for A, lam in zip(sols[base], data['certificate ' + name]):
        N = 2*n - 2; x = [rng.randrange(p) for _ in range(N)]; y = [rng.randrange(p) for _ in range(N)]
        B = [r + [-x[i] % p, -y[i] % p] for i, r in enumerate(A)] + [x + [0, 1], y + [p - 1, 0]]
        t = sum(md(v)*(sgn(SS[int(k)] + (n - 1,), E) - pf(sub(B, SS[int(k)] + (n - 1,)))) for k, v in lam.items()) % p
        good &= t == 1
    ok &= good; print('certificate', name, len(sols[base]), 'cases, sum identity equals 1:', good,
                      ' support sizes', dict(collections.Counter(len(l) for l in data['certificate ' + name])))
if len(sys.argv) > 2:
    J = np.array([[0, 1], [-1, 0]], complex)
    def lc(A, v, nb):
        n = len(A)//2; A = A.copy(); s = np.ones(2*n, complex)
        for w in nb: s[2*w:2*w + 2] = np.exp(-1j*np.pi/4)
        A = s[:, None]*A*s[None, :]
        K = np.zeros_like(A); K[2*v:2*v + 2, 2*v:2*v + 2] = -1j*J
        A = np.linalg.solve(np.eye(2*n) - A@K, A)
        s = np.ones(2*n); s[2*v:2*v + 2] = 2**.5; A = s[:, None]*A*s[None, :]
        A[2*v:2*v + 2, 2*v:2*v + 2] += -1j*J
        return A
    grams = collections.Counter(); err = 0
    for D in data['C5']:
        A = np.array([[fl(x) for x in r] for r in D]); A = lc(A, 0, (1, 4)); A = lc(A, 1, (0, 2, 4))
        q = lambda i, j: -A[2*i:2*i + 2, 2*j:2*j + 2]@J
        hub, rim = 2, (0, 1, 4, 3); a = {}
        gg = {j: q(hub, j)/2**.5 for j in rim}
        for s, t in itertools.combinations(range(4), 2):
            i, j = rim[s], rim[t]; a[s, t] = gg[i]@q(i, j)@np.linalg.inv(gg[j]) - np.eye(2); err = max(err, abs(np.trace(a[s, t])))
        ks = list(itertools.combinations(range(4), 2)); gr = [np.trace(a[k]@a[l])/2 for k in ks for l in ks]
        err = max(err, max(abs(z - complex(round(z.real), round(z.imag))) for z in gr))
        grams[tuple((round(z.real), round(z.imag)) for z in gr)] += 1
    ref = {tuple(tuple(z) for z in m) for m in json.load(open(sys.argv[2]))}
    good = set(grams) == ref; ok &= good
    print('fan Gram matrices from the 97 solutions:', len(grams), ' numerical enumeration:', len(ref), ' equal sets:', good, ' rounding error %.1e' % err)
    print('number of solutions per Gram matrix (value: how often):', dict(collections.Counter(grams.values())))
print('ALL', 'PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
