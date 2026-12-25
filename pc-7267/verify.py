"""Checker for PC-7267 (gauging between the strict-A_4 and S_4 transparent Haagerup-Izumi classes).
Run: python3 -I verify.py      (needs numpy only, one core, a few minutes)
The proof is in proof.md. This program tests every step of it on data that the proof does not use:
exact integer or finite-field arithmetic for formal identities, double precision for explicit solutions."""
import sys, math, random, itertools, time
import numpy as np
T0 = time.time(); random.seed(7267); rng = np.random.default_rng(7267)
RES = {}
def check(c, name, ok, info=''):
    ok = bool(ok); RES.setdefault(c, []).append(ok)
    print('   [%s] %d %s %s' % ('ok' if ok else 'BAD', c, name, info), flush=True)

# ---------------------------------------------------------------- basic tools
def primes(n): return [p for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, p))]
def halls(N):
    """orders of the Hall subgroups of Z_N"""
    out = [1]
    for p in primes(N):
        q = 1
        while N % (q * p) == 0: q *= p
        out += [x * q for x in out]
    return sorted(out)
def sign(N, m):
    """e = +1 modulo m and -1 modulo N/m (m the order of a Hall subgroup)"""
    return next(e for e in range(N) if (e - 1) % m == 0 and (e + 1) % (N // m) == 0)
def dval(N, s): return (N + s * math.sqrt(N * N + 4)) / 2
def hi_residual(A, d, pairs=None):
    """relative residuals of (E1) and of the cubic equation (C), for all g,h or for the given pairs"""
    N = len(A); I = np.arange(N); a = 1 / d; g, h = np.meshgrid(I, I, indexing='ij')
    e1 = abs(A - A[-h % N, (g - h) % N]).max() / abs(A).max()
    ix = (I[:, None] + I) % N; e = 0.
    for g, h in (pairs or itertools.product(range(N), range(N))):
        X = A[:, (g + h) % N, None] * A[g][ix]; Y = A[h][ix]
        L = X.T @ Y; R = A[(g + I) % N].T * A[(h + I) % N]
        if g % N == 0 and h % N == 0: R = R - a
        e = max(e, (abs(L - R) / (abs(X).T @ abs(Y) + 1)).max())
    return max(e1, e)
def hall(A, m, root=None, p=None):
    """P_H A for the Hall subgroup H of order m, dual index u=j is the character x -> z^(jx), z of order m.
    Labels (P,u) in K x H^ are identified with Z_N by the Chinese remainder theorem. Exact modulo p when p is given."""
    N = len(A); q = N // m
    crt = np.array([[next(t for t in range(N) if t % q == P and t % m == x) for x in range(m)] for P in range(q)])
    half = pow(2, -1, m) if m > 1 else 0
    if p is None:
        Z = np.exp(2j * np.pi * ((np.outer(np.arange(m), np.arange(m)) * half) % m) / m); Zi = Z.conj(); inv = 1 / m
    else:
        Z = np.array([[pow(root, (u * y * half) % m, p) for y in range(m)] for u in range(m)], dtype=object)
        Zi = np.array([[pow(root, (-u * y * half) % m, p) for y in range(m)] for u in range(m)], dtype=object); inv = pow(m, -1, p)
    C = np.zeros((N, N), complex if p is None else object)
    for P in range(q):
        for Q in range(q):
            M = Zi.dot(A[np.ix_(crt[P], crt[Q])].T).dot(Z.T) * inv        # sum_{x,y} A(P+x,Q+y) conj u(y/2) v(x/2) / m
            C[np.ix_(crt[P], crt[Q])] = M if p is None else M % p
    return C
def sym_defect(A, e):
    """max|A(g,h) - A(eh,eg)| / max|A|. (An entrywise quotient is useless for large N: the entries of the double-sine
    matrix at N=105 range from 1e-16 to 1e13, so transforms lose the relative accuracy of the small ones.)"""
    J = e * np.arange(len(A)) % len(A); return float(abs(A - A[np.ix_(J, J)].T).max() / abs(A).max())
def relabel(A, u): J = u * np.arange(len(A)) % len(A); return A[np.ix_(J, J)]

# phase vectors copied from arXiv 2609.25185, Table 1
ROWS = {
 15: [
  [-1.0777622, -0.7748018, -2.1718632, -1.6068402, -0.257508, 2.0925023, 0.7228956],
  [-0.8200962, 2.2979417, -2.2018727, -1.3053464, -1.5531161, -0.5755386, -2.0576419],
  [-1.7195632, -1.3052084, 2.8412918, -0.1489797, -0.5712485, 0.006645, 0.2236904],
 ],
 21: [
  [-2.2370593, -1.5238885, -1.0139143, -0.8419553, 1.4781116, -0.9083293, -0.3741674, 2.3389385, -1.7444562, 1.8977849],
  [0.2558899, 2.9194734, 2.9503132, 1.3415835, -0.0065763, 1.0901391, 0.9954091, -1.4362241, 2.4093776, 0.067158],
  [-2.202544, -1.9404632, -3.0108077, -2.6513734, -2.6276981, -0.3349944, -2.1862386, -1.923183, -0.1691744, 1.975312],
  [2.6908357, 1.242619, -2.4360935, 1.1685504, 1.9651482, -2.1124178, 0.070748, -1.7294321, -2.1420528, -1.7089847],
 ],
 33: [
  [-2.90935208, -3.03906161, 1.1568975, 1.55673557, -1.07152462, 1.68013575, 1.10197818, 0.24069563, -2.48926255, -1.62869169, -0.82298684, 1.10485327, -2.49018273, 0.92744248, -1.51091796, 0.45817844],
  [-2.88458991, -1.69698063, 2.15822291, 0.77881548, 0.73592017, 1.73394591, -2.2701842, 1.26928611, -3.06274598, 1.17751451, 0.25153269, 2.59415668, 1.92057295, 0.46730227, -0.36908265, -2.60479949],
  [-2.80128812, 1.29812898, -1.75431895, -0.33478543, 1.24419542, 0.18784159, 0.8762433, 1.28207988, -1.55665312, -0.60139609, 1.84099168, -1.55627592, -1.17019042, -1.77735527, -0.50116163, -2.72305181],
  [-2.68781642, 2.05810584, -0.44318017, 1.08671268, -3.07241308, 2.46114122, -0.33462735, -1.04518877, -2.78125046, 0.91057337, 1.92695133, 1.27118647, 2.60323603, -1.34499043, 1.69417288, 2.62765178],
  [-2.64053685, -1.33484794, 0.56132453, -0.66610337, 3.14009321, -2.70254458, 1.35967071, 0.91646863, 0.42599182, 2.12190292, 2.77552698, 2.27631917, 2.22546349, 2.66944962, 0.20190707, 2.75918605],
 ],
 35: [
  [-2.81089063, -1.92652714, -3.13707655, 2.66476167, 2.68730099, -2.37240357, 2.59293204, -2.38970735, -1.80658102, 0.75659409, 0.26627533, -0.86658396, 1.93362594, -1.61688, -0.02991702, 1.71526796, 0.56698174],
  [-2.58633223, -2.48673065, 1.78743663, 2.19770567, 2.47535759, -1.81437718, 2.01406312, -1.48532922, 2.10662455, -2.457103, -2.02248981, 2.07753485, -1.7950423, -0.38935444, -0.75657117, 0.53705343, 1.61992748],
  [-1.93071574, 2.9821938, -2.64760422, -0.25862687, 1.58734692, 0.18899346, 2.26186841, -0.34353253, -0.32821702, 1.11143573, -1.97137515, 0.5313785, 3.09505134, 2.61066748, -2.39823186, -2.28931228, -1.43279508],
 ],
 39: [
  [-3.13369268, 2.95818037, -0.9882314, -1.40041149, -0.72042208, 0.59431207, 1.40554587, 0.4834801, 1.283562, -0.83600716, 1.01826302, 2.74779526, 1.23563362, -0.84117736, -0.20423459, -0.41653466, -1.23532759, 2.78463832, -0.07374024],
  [-3.12164776, -2.68160281, -0.33164731, -0.02197197, 2.06781805, -0.48986462, -2.45904707, -2.9902993, 2.35984068, 2.84001351, 0.77420286, 1.37857867, 2.24328091, 1.38786498, 0.51012702, 1.13575418, -2.21631103, 1.98120639, 1.5052381],
  [-3.0380347, 0.92190281, 2.96162525, -2.3180625, 1.06657924, -1.47716199, 0.57609544, -0.86056489, -0.68333111, -3.12754059, -2.92125976, 1.85335242, -0.42893833, -1.03445083, 1.69642075, -1.88800191, -0.42808229, -0.02132942, -0.94808374],
  [-3.0336589, -2.3805081, 3.01742052, 1.51578516, -0.37153659, 2.01208215, -0.74781721, -2.53821679, 2.94677725, 0.53296501, -2.78076847, 2.43999499, -2.6218555, -1.2508971, -1.70783724, 0.29744333, 0.76047085, -1.63915357, -1.92999404],
  [-2.83797502, 0.83610832, 2.64880121, -2.04518786, -2.64821957, -0.46792812, 1.41855078, 2.40382317, -0.0968718, 0.66356249, -1.63817423, 0.70967933, 1.27333779, 0.15781794, -0.96297334, 2.9835838, 2.15727672, -1.53795992, 0.85779195],
 ],
}

# ---------------------------------------------------------------- explicit solutions
def double_sine(N):
    """matrix (3.6) of arXiv 2609.25185 (d = d_-). log S(w) = -int_0^inf f, computed by a Taylor part and Gauss-Legendre"""
    dp = dval(N, 1); w1 = 1 + 1 / dp; w2 = 1 + dp; Om = w1 + w2; t0 = 1 / w2; M = 24
    gx, gw = np.polynomial.legendre.leggauss(60)
    def sh(c, k): return [c ** (2 * j) / math.factorial(2 * j + 1) for j in range(k)]     # sinh(ct)/(ct) in powers of t^2
    den = np.convolve(sh(w1 / 2, M), sh(w2 / 2, M))[:M]
    def logS(w):
        u = Om / 2 - w; num = sh(u, M); q = []
        for j in range(M): q.append(num[j] - sum(den[i] * q[j - i] for i in range(1, j + 1)))
        c = 2 * u / (w1 * w2); tot = c * sum(q[j] * t0 ** (2 * j - 1) / (2 * j - 1) for j in range(1, M)); lo = t0
        while lo < 200:
            hi = 2 * lo; t = (hi - lo) / 2 * gx + (hi + lo) / 2
            ex = np.exp((abs(u) - Om / 2) * t) * (1 - np.exp(-2 * abs(u) * t)) / ((1 - np.exp(-w1 * t)) * (1 - np.exp(-w2 * t))) * np.sign(u)
            tot += (hi - lo) / 2 * np.sum(gw * (ex - c / t) / t); lo = hi
        return -(tot - c / lo)
    F = np.exp([logS(w1 + g) for g in range(N)])
    lam = -1 if (N * (N + 1) // 2 + 1) % 2 else 1
    s = np.array([lam ** g * (-1) ** (g * (g + 1) // 2) * F[g] / math.sqrt(Om) for g in range(N)])
    A = np.array([[s[g] * s[(h - g) % N] / s[h] + (h == 0) for h in range(N)] for g in range(N)])
    return A.astype(complex), dval(N, -1)
def phases(N, j):
    """unitary Q-system matrix from the phase vector of Table 1 of arXiv 2609.25185 (recurrence and formula (E.43))"""
    n = (N - 1) // 2; J = [0, 0] + list(j); d = dval(N, 1); ga = math.sqrt(d) / (d - 1)
    for i in range(1, n): J.append(J[n + 1] + J[n] - J[n - i])
    A = np.full((N, N), -1 / (d - 1), complex); A[0, 0] += 1
    for g in range(1, N):
        for h in range(g + 1, N): A[g, h] = ga * np.exp(1j * (J[h] - J[g] - J[h - g])); A[h, g] = A[g, h].conjugate()
    return A, d
r13 = math.sqrt(13)
def H2():
    x = (7 - r13) / 6; z = (1 - r13) / 6; y = (-1 + r13 + 3j * math.sqrt(2 * (1 + r13))) / 12
    return np.array([[x, z, z], [z, z, y], [z, y.conjugate(), z]])
def H3():
    x = (2 - r13) / 3; z = (1 + r13) / 6; y1 = (5 - r13 - math.sqrt(6 * (1 + r13))) / 12; y2 = (5 - r13 + math.sqrt(6 * (1 + r13))) / 12
    return np.array([[x, y1, y2], [y1, y2, z], [y2, z, y1]], complex)

# ---------------------------------------------------------------- CLAIM 1: dictionary
print('CLAIM 1: transparent F-symbols = matrices with (E1),(C). S_4 invariance = symmetric matrix')
# linear forms in l1..l6 as integer vectors. Tetrahedron with vertex triples (1,2,5),(5,3,4),(2,3,6),(1,6,4)
tri = [(0, 1, 4), (4, 2, 3), (1, 2, 5), (0, 5, 3)]; ST = {frozenset(t) for t in tri}
def pq(l): l1, l2, l3, l4, l5, l6 = l; return (l2 + l4 - l1 - l3, l5 + l6 - l1 - l3)
E6 = np.eye(6, dtype=int); base = [E6[i] for i in range(6)]; p0, q0 = pq(base)
perms = [s for s in itertools.permutations(range(6)) if {frozenset(s[i] for i in t) for t in tri} == ST]
A4 = {tuple(range(6))}; three = [s for s in perms if s != tuple(range(6)) and tuple(s[s[s[i]]] for i in range(6)) == tuple(range(6))]
while True:                                   # A_4 is generated by the elements of order three
    new = {tuple(s[t[i]] for i in range(6)) for s in A4 for t in three} | A4
    if new == A4: break
    A4 = new
rot = [(p0, q0), (q0 - p0, -p0), (-q0, p0 - q0)]; eq = lambda x, y: (x[0] == y[0]).all() and (x[1] == y[1]).all()
okr = all(any(eq(pq([base[i] for i in s]), r) for r in rot) for s in A4)
okf = all(any(eq(pq([base[i] for i in s]), (r[1], r[0])) for r in rot) for s in perms if s not in A4)
check(1, '24 tetrahedral relabellings: 12 rotations act by (E1), 12 reflections by (E1) and transposition (exact)', len(perms) == 24 and len(A4) == 12 and okr and okf)
a, b, c, d_, e, f, g, k, l, h = np.eye(10, dtype=int)
Fi = lambda a, b, c, d, e, f: (b + d - a - c, e + f - a - c); E1 = lambda x: (x[1] - x[0], -x[0])
G, H_, K_, L_ = b + g - a - c, c + k - b - d_, f + d_ - c - e, a + l - b - e; m = h + e - a - d_
ok = eq(E1(Fi(f, c, d_, e, g, l)), (G + L_, K_)) and eq(E1(Fi(a, b, l, e, f, k)), (H_ + K_, L_)) and eq(Fi(a, b, c, g, f, h), (G, m + K_)) \
    and eq(Fi(a, h, d_, e, g, k), (m, G + H_)) and eq(Fi(b, c, d_, k, h, l), (H_, m + L_))
check(1, 'all-noninvertible pentagon is the cubic (C) after a change of indices (exact linear forms)', ok)
# Leavitt words: element = {(word in s,t ; word in s',t'): coefficient}. Letter -1 is s, letter g is t_g
def mul(X, Y):
    Z = {}
    for (u, v), x in X.items():
        for (w, z), y in Y.items():
            i = 0
            while i < len(v) and i < len(w) and v[-1 - i] == w[i]: i += 1
            if i < len(v) and i < len(w): continue
            key = (u + w[i:], z) if i == len(v) else (u, z + v[:len(v) - i])
            Z[key] = Z.get(key, 0) + x * y
    return {q: x for q, x in Z.items() if x}
def leavitt_test(N, count, bad=False):
    """right tree = sum over left trees with the claimed coefficients, for a random integer matrix, b=7, a=b^2 (a formal identity)"""
    B = [[random.randint(1, 10 ** 6) for _ in range(N)] for _ in range(N)]; bb = 7; aa = 49
    def al(z, X): sh = lambda w: tuple(-1 if x < 0 else (x + 2 * z) % N for x in w); return {(sh(u), sh(v)): x for (u, v), x in X.items()}
    def rho(x):                              # rho of 1, s or t_g
        if x is None: return {((), ()): 1}
        if x == -1: return {**{((-1,), ()): aa}, **{((g, g), ()): bb for g in range(N)}}
        g = x; R = {((-1,), ((-g) % N,)): bb, (((-g) % N, -1), (-1,)): 1}
        for h in range(N):
            for k in range(N): R[((h, (h + k + g) % N), (k,))] = B[(h + g) % N][(k + g) % N]
        return R
    # object (0,i)=alpha^i, (1,i)=alpha^i rho.  vertex X,Y -> Z as a letter (None = 1)
    def fuse(X, Y):
        if X[0] and Y[0]: return [(0, (X[1] - Y[1]) % N)] + [(1, i) for i in range(N)]
        return [(X[0] | Y[0], (X[1] + (-Y[1] if X[0] else Y[1])) % N)]
    def vert(X, Y, Z):
        if X[0] and Y[0]: return -1 if Z[0] == 0 else (Z[1] + X[1] - Y[1]) % N
        return None
    one = lambda x: {((), ()): 1} if x is None else {((x,), ()): 1}
    obj = [(i, j) for i in (0, 1) for j in range(N)]; tests = list(itertools.product(obj, repeat=3))
    if count: tests = random.sample(tests, count)
    n = 0
    for X, Y, Z in tests:
        for F_ in fuse(Y, Z):
            for D in fuse(X, F_):
                v = vert(Y, Z, F_); R = al(X[1], rho(v)) if X[0] else al(X[1], one(v)); R = mul(R, one(vert(X, F_, D)))
                S = {}
                for E_ in fuse(X, Y):
                    if D not in fuse(E_, Z): continue
                    if not (X[0] and Y[0] and Z[0] and D[0]): co = 1
                    elif E_[0] and F_[0]:
                        p, q = (Y[1] + D[1] - X[1] - Z[1]) % N, (E_[1] + F_[1] - X[1] - Z[1]) % N; co = B[p][q] if bad else B[q][p]
                    else: co = bb if E_[0] or F_[0] else aa
                    for key, x in mul(one(vert(X, Y, E_)), one(vert(E_, Z, D))).items(): S[key] = S.get(key, 0) + co * x
                n += 1
                if {q: x for q, x in S.items() if x} != R: return False, n
    return True, n
r1, r2, r3 = leavitt_test(3, 0), leavitt_test(5, 0), leavitt_test(15, 150)
check(1, 'F-symbols read off from the Leavitt formulas (exact, all labels)', r1[0] and r2[0] and r3[0], '%d+%d+%d trees at N=3,5,15' % (r1[1], r2[1], r3[1]))
check(1, 'negative control: transposed coefficients are rejected', not leavitt_test(5, 0, True)[0])
def pentagon(A, d, samples):
    """pentagon (2.2) of arXiv 2007.00670 with all 2N simple objects. Returns the largest relative residual"""
    N = len(A)
    def fuse(X, Y):
        if X[0] and Y[0]: return [(0, (X[1] - Y[1]) % N)] + [(1, i) for i in range(N)]
        return [(X[0] | Y[0], (X[1] + (-Y[1] if X[0] else Y[1])) % N)]
    rt = 1 / np.sqrt(complex(d))
    def F(a, b, c, d_, e, f):
        if e not in fuse(a, b) or d_ not in fuse(e, c) or f not in fuse(b, c) or d_ not in fuse(a, f): return 0
        if not (a[0] and b[0] and c[0] and d_[0]): return 1
        if e[0] and f[0]: return A[(b[1] + d_[1] - a[1] - c[1]) % N, (e[1] + f[1] - a[1] - c[1]) % N]
        return rt if e[0] or f[0] else rt * rt
    obj = [(i, j) for i in (0, 1) for j in range(N)]
    def one(a, b, c, d_, f, g, e, l, k):
        L = F(f, c, d_, e, g, l) * F(a, b, l, e, f, k); T = [F(a, b, c, g, f, h) * F(a, h, d_, e, g, k) * F(b, c, d_, k, h, l) for h in fuse(b, c)]
        return abs(L - sum(T)) / (abs(L) + sum(map(abs, T)) + 1)
    def paths(a, b, c, d_):
        for f in fuse(a, b):
            for g in fuse(f, c):
                for e in fuse(g, d_):
                    for l in fuse(c, d_):
                        for k in fuse(b, l):
                            if e in fuse(a, k): yield f, g, e, l, k
    if samples is None:
        n = w = 0
        for q in itertools.product(obj, repeat=4):
            for r in paths(*q): w = max(w, one(*q, *r)); n += 1
        return w, n
    w = n = 0
    while n < samples:
        a, b, c, d_ = [(int(random.random() < .85), random.randrange(N)) for _ in range(4)]
        f = random.choice(fuse(a, b)); g = random.choice(fuse(f, c)); e = random.choice(fuse(g, d_)); l = random.choice(fuse(c, d_)); k = random.choice(fuse(b, l))
        if e in fuse(a, k): w = max(w, one(a, b, c, d_, f, g, e, l, k)); n += 1
    return w, n
w2, w3 = pentagon(H2(), dval(3, 1), None), pentagon(H3(), dval(3, 1), None)
check(1, 'printed H_2 and H_3 tables satisfy every pentagon', max(w2[0], w3[0]) < 1e-13, '%d pentagons each, residual %.0e' % (w2[1], max(w2[0], w3[0])))
bad = H2(); bad[1, 2] += 1e-3
check(1, 'negative control: a perturbed H_2 table fails', pentagon(bad, dval(3, 1), None)[0] > 1e-5 and hi_residual(bad, dval(3, 1)) > 1e-5)
check(1, 'H_3 is symmetric, H_2 is not', sym_defect(H3(), 1) < 1e-13 and sym_defect(H2(), 1) > .1)

# ---------------------------------------------------------------- solutions used below
sys.stdout.flush(); DS = {N: double_sine(N) for N in (3, 5, 7, 9, 15, 21, 33, 35, 45, 105)}
UN = {N: [phases(N, j) for j in ROWS[N]] for N in ROWS}
def some_pairs(N, n): return None if N <= 45 else [(0, 0), (0, 1), (1, 0), (1, N - 1), (3, N - 3)] + [(random.randrange(N), random.randrange(N)) for _ in range(n)]

# ---------------------------------------------------------------- CLAIM 2
print('CLAIM 2: J (A(g,h)=A(-h,-g)) is the Izumi (Q-system) class, and gauging exchanges it with the S_4 class')
for name, fam, tol in (('double-sine solutions, N=3..45', [(N, [DS[N]]) for N in DS if N < 105], 1e-9), ('unitary table rows (7 digits), N=15..39', list(UN.items()), 1e-5)):
    w = [0] * 5
    for N, sols in fam:
        for A, d in sols:
            th = -1 / (d - 1); ka = d / (d - 1) ** 2; I = np.arange(N)
            w[0] = max(w[0], hi_residual(A, d, some_pairs(N, 12)))
            w[1] = max(w[1], sym_defect(A, N - 1), abs(A[:, 0] - th - (I == 0)).max())
            M = abs(A * A.T / ka - 1); M[0] = 0; M[:, 0] = 0; M[I, I] = 0; w[2] = max(w[2], M.max())
            F = hall(A, N); w[3] = max(w[3], sym_defect(F, 1)); w[4] = max(w[4], abs(hall(F, N) - relabel(A, 1)).max() / abs(A).max())
    for t, x in zip(('satisfy (E1),(C)', 'lie in J and have the Q-system boundary', 'A(g,h)A(h,g) = d/(d-1)^2 for g, h, g-h nonzero', 'full transform is symmetric (S_4)', 'full transform is an involution'), w):
        check(2, name + ': ' + t, x < tol, '%.0e' % x)
def cocycle_defect(A, d):
    """relation (R) and the 2-cocycle identity for f(x,y) = A(x,x+y), with f(0,.)=f(.,0)=1 and f(x,-x)=kappa. All arguments"""
    N = len(A); I = np.arange(N); th = -1 / (d - 1); ka = d / (d - 1) ** 2; w = 0
    for g in range(1, N):
        for h in range(1, N):
            L = A[:, (g + h) % N] * A[g]; R = A[h, -g % N] * A[(I - g) % N, h] + th * (I == 0); w = max(w, (abs(L - R) / (abs(L) + abs(R) + 1)).max())
    f = np.array([[1 if x == 0 or y == 0 else ka if (x + y) % N == 0 else A[x, (x + y) % N] for y in I] for x in I]); ix = (I[:, None] + I) % N
    for g in range(N): X = f[g][ix] * f; Y = f[g][:, None] * f[(g + I) % N]; w = max(w, (abs(X - Y) / (abs(X) + abs(Y))).max())
    return max(w, (abs(f - f.T) / (abs(f) + abs(f.T))).max())
cd = max(cocycle_defect(*DS[N]) for N in DS if N < 105); cu = max(cocycle_defect(A, d) for N in UN for A, d in UN[N])
check(2, 'relation (R), 2-cocycle identity and symmetry of f(x,y) = A(x,x+y)', cd < 1e-9 and cu < 1e-5, '%.0e, table rows %.0e' % (cd, cu))
check(2, 'negative control: the partial dual P_3 A at N=15 is not of Q-system type and fails (R)', cocycle_defect(hall(DS[15][0], 3), DS[15][1]) > .01)
HL = {3: (8, 4), 5: (16, 8), 7: (24, 12), 9: (48, 24)}      # Theorems 5.1 and 5.2 of arXiv 2007.00670: all solutions, S_4 solutions
check(2, 'published counts at N=3,5,7,9: strict A_4 = S_4, so there the injection S_4 -> strict A_4 is a bijection', all(x - y == y for x, y in HL.values()))
F = hall(H2(), 3); check(2, 'the transform of the printed H_2 table is the printed H_3 table up to relabelling', min(abs(F - relabel(H3(), u)).max() for u in (1, 2)) < 1e-13)
def transform_identities(N, p, samples):
    """Lemma 2.0 as formal identities: the residuals of (E3) and (C) for P_H T are weighted averages of those for T, for a random
    matrix T and a random number a modulo p. (E1) and the sum in (E2) are carried over. Exact"""
    gen = next(x for x in range(2, p) if all(pow(x, (p - 1) // q, p) != 1 for q in primes(p - 1))); a = random.randrange(1, p); ok = True; seen = False
    T = [[random.randrange(p) for _ in range(N)] for _ in range(N)]
    def r3(T, h, k): return (sum(T[(h + r) % N][k] * T[k][r] for r in range(N)) - (h == 0) + a * (k == 0)) % p
    def rc(T, g, h, k, l): return (sum(T[m][(g + h) % N] * T[g][(m + k) % N] * T[h][(m + l) % N] for m in range(N)) - T[(g + l) % N][k] * T[(h + k) % N][l] + a * (g == 0 and h == 0)) % p
    X = np.array(T, dtype=object); I = np.arange(N); g, h = np.meshgrid(I, I, indexing='ij'); rot = lambda M: M[-h % N, (g - h) % N]; S = (X + rot(X) + rot(rot(X))) % p
    for m in halls(N)[1:]:
        q = N // m; root = pow(gen, (p - 1) // m, p); half = pow(2, -1, m); B = hall(X, m, root, p).tolist(); inv = pow(m, -1, p)
        crt = {(t % q, t % m): t for t in range(N)}; ch = lambda u, y: pow(root, (u * y * half) % m, p)
        C = hall(S, m, root, p); ok &= (C == rot(C)).all() and sum(row[0] for row in B) % p == sum(row[0] for row in T) % p
        for _ in range(samples):
            P, Q, R, V = [random.choice((0, random.randrange(q))) for _ in range(4)]; c, s, l, u = [random.choice((0, random.randrange(m))) for _ in range(4)]
            ok &= r3(B, crt[P, c], crt[Q, s]) == inv * sum(ch(-c, y) * ch(s, z) * r3(T, crt[P, z], crt[Q, y]) for y in range(m) for z in range(m)) % p
            left = rc(B, crt[P, c], crt[Q, s], crt[R, l], crt[V, u]); seen |= left != 0
            if m <= 5: ok &= left == inv * inv * sum(ch(-c, r) * ch(-s, t) * ch(l, x) * ch(u, y) * rc(T, crt[P, x], crt[Q, y], crt[R, r], crt[V, t]) for x in range(m) for y in range(m) for r in range(m) for t in range(m)) % p
    return ok and seen
check(2, 'Hall transforms carry (E1), (E2), (E3), (C) over (Lemma 2.0), exact modulo a prime for random matrices, (C) sampled for |H| <= 5', transform_identities(15, 31, 12) and transform_identities(21, 43, 12))
def exact_rule(N, p):
    """formal rule: A in J implies P_H A has sign vector (-1 on K, +1 on H^). Random matrices modulo p, exact"""
    gen = next(x for x in range(2, p) if all(pow(x, (p - 1) // q, p) != 1 for q in primes(p - 1))); ok = True; ctrl = False
    A = np.array([[random.randrange(p) for _ in range(N)] for _ in range(N)], dtype=object); J = -np.arange(N) % N
    R = A; A = (A + A[np.ix_(J, J)].T) % p
    for m in halls(N):
        root = pow(gen, (p - 1) // m, p); B = hall(A, m, root, p); e = sign(N, m); E = e * np.arange(N) % N
        ok &= (B == B[np.ix_(E, E)].T).all(); C = hall(R, m, root, p); ctrl |= (C == C[np.ix_(E, E)].T).all()
    return ok and not ctrl
check(2, 'symmetry rule for all Hall transforms, exact modulo primes, with random matrices as negative control', exact_rule(15, 31) and exact_rule(45, 181) and exact_rule(105, 211))

# ---------------------------------------------------------------- CLAIM 3
print('CLAIM 3: no solution in J is invariant under a further sign vector. The classes J_e are pairwise disjoint')
def step(N, M):
    """(d+1)^2 - m^2 d in Z[d]/(d^2-Nd-1) for odd m < M: coefficients (constant, d). The proof needs it to be nonzero"""
    return all((2, N + 2 - m * m) != (0, 0) for m in range(1, M, 2))
check(3, 'm^2 d = (d+1)^2 has no odd solution m < N, and N^2+4 is not a square (all odd N from 3 to 401)', all(step(N, N) and math.isqrt(N * N + 4) ** 2 != N * N + 4 for N in range(3, 402, 2)))
low = 9; cs = 0
for N, sols in [(N, [DS[N]]) for N in DS] + list(UN.items()):
    for A, d in sols:
        for m in halls(N):
            if m == 1: continue
            eta = N - sign(N, m); J = eta * np.arange(N) % N; X = A[np.ix_(J, J)]      # eta = -1 on H, +1 on K
            q = N // m; sub = q * np.arange(m)
            low = min(low, float((abs(A - X) / (abs(A) + abs(X)))[np.ix_(sub, sub)].max()))
            if N < 105: B = hall(A, m); 
            else: continue
            # on every solution: P_H A is of Q-system type exactly when it lies in J
            cs = max(cs, 0 if (sym_defect(B, N - 1) < 1e-3) == (abs(B[:, 0] + 1 / (d - 1) - (np.arange(N) == 0)).max() < 1e-4) else 1)
check(3, 'smallest relative failure of the extra invariance on H, over all explicit solutions and Hall subgroups', low > .05, '%.3f' % low)
check(3, 'P_H A has the Q-system boundary only if it lies in J (all explicit cases)', cs == 0)

# ---------------------------------------------------------------- CLAIM 4
print('CLAIM 4: for N with w >= 2 prime divisors, the Hall transforms give 2^w - 2 strict-A_4 solutions with strict-A_4 gauging')
for N in (15, 21, 33, 35, 45, 105):
    A, d = DS[N]; hs = halls(N); wr = 0; good = True; gapmin = 9; mats = {m: hall(A, m) for m in hs}
    for m in hs:
        B = mats[m]
        if N < 105: wr = max(wr, hi_residual(B, d, some_pairs(N, 12)))
        vec = [e for e in range(N) if e * e % N == 1 and sym_defect(B, e) < 1e-9]
        gapmin = min(gapmin, min(sym_defect(B, e) for e in range(N) if e * e % N == 1 and e != sign(N, m)))
        good &= vec == [sign(N, m)]                                                    # exactly one sign vector
        good &= (1 in vec) == (m == N) and (N - 1 in vec) == (m == 1)
        FB = hall(B, N); v2 = [e for e in range(N) if e * e % N == 1 and sym_defect(FB, e) < 1e-9]
        good &= v2 == [(-sign(N, m)) % N]                                              # gauging sends e to -e
    strict_pairs = sum(1 for m in hs if m not in (1, N))
    check(4, 'N=%d' % N, good and gapmin > .1 and wr < 1e-9 and strict_pairs == 2 ** len(primes(N)) - 2 >= 2, '%d strict-A_4 solutions stay strict under gauging, other symmetries fail by %.2f, residual %s' % (strict_pairs, gapmin, '%.0e' % wr if N < 105 else 'not computed'))
A, d = DS[15]
for m in (3, 5):
    B = hall(A, m); r = pentagon(B, d, 20000); FB = hall(B, 15); r2 = pentagon(FB, d, 20000); rt = pentagon(B.T, d, 5000)
    check(4, 'N=15, |H|=%d: sampled pentagons for B, for its gauging, and for the transpose of B' % m, max(r[0], r2[0], rt[0]) < 1e-9, 'residual %.0e' % max(r[0], r2[0], rt[0]))
    check(4, 'N=15, |H|=%d: B and its gauging are not symmetric' % m, abs(B - B.T).max() > .1 and abs(FB - FB.T).max() > .1, 'max|B-B^T| = %.3f and %.3f' % (abs(B - B.T).max(), abs(FB - FB.T).max()))
B = hall(A, 3).copy(); B[1, 2] += 1e-2
check(4, 'negative control: a perturbed B fails the equations', hi_residual(B, d) > 1e-7)
AP = hall(DS[9][0], 9); check(4, 'negative control: at the prime power N=9 the same construction gives only S_4 and J', halls(9) == [1, 9] and sym_defect(AP, 1) < 1e-9)

# ---------------------------------------------------------------- CLAIM 5
print('CLAIM 5: the same failure among unitary categories, N = 15, 21, 33, 35, 39 (phase vectors of the published table)')
for N in ROWS:
    ok = True; wr = 0; gap = 9
    for A, d in UN[N]:
        for m in halls(N):
            B = hall(A, m); wr = max(wr, hi_residual(B, d, some_pairs(N, 6)), abs(B - B.conj().T).max())
            vec = [e for e in range(N) if e * e % N == 1 and sym_defect(B, e) < 1e-3]; ok &= vec == [sign(N, m)]
            if m < N: gap = min(gap, abs(B - B.T).max())
    check(5, 'N=%d, %d unitary rows, all equations (C)' % (N, len(UN[N])), ok and wr < 1e-4 and gap > .1, 'Hermitian, residual %.0e, smallest max|B-B^T| over m<N %.3f' % (wr, gap))
allB = [(m, relabel(hall(A, m), u)) for A, d in UN[15] for m in halls(15) for u in range(15) if math.gcd(u, 15) == 1]
dist = min(abs(x[1] - y[1]).max() for x, y in itertools.combinations(allB, 2)); s4 = sum(abs(B - B.T).max() < 1e-4 for m, B in allB)
check(5, 'N=15: 96 distinct unitary solutions, 24 of them S_4 and 72 strict A_4', len(allB) == 96 and s4 == 24 and dist > .1, 'smallest distance %.3f, S_4 count %d' % (dist, s4))
poly = [3375, -116550, 620280, -926392, 41520, 88128, -6912]
x = {m: [hall(A, m)[0, 0].real for A, d in UN[15]] for m in halls(15)}; val = lambda t: abs(np.polyval(poly, t)) / np.polyval(np.abs(poly), abs(t))
check(5, 'N=15: A(0,0) of the S_4 members are roots of the published S_4 polynomial, those of the strict ones are not', max(map(val, x[15])) < 1e-5 and min(val(t) for m in (1, 3, 5) for t in x[m]) > 1e-3, '%.0e and %.0e' % (max(map(val, x[15])), min(val(t) for m in (1, 3, 5) for t in x[m])))

print()
names = {1: 'dictionary between F-symbols and matrices', 2: 'gauging exchanges the S_4 class and the Izumi (Q-system) class J bijectively', 3: 'the classes J_e are pairwise disjoint (one for each sign vector e)',
         4: 'the correspondence fails at every odd N that is not a prime power (tested at 15, 21, 33, 35, 45, 105)', 5: 'it also fails among unitary categories'}
for c in sorted(names): print('CLAIM %d: %s  %s' % (c, 'PASS' if RES.get(c) and all(RES[c]) else 'FAIL', names[c]))
print('time %.0f s, python %s, numpy %s' % (time.time() - T0, sys.version.split()[0], np.__version__))
sys.exit(0 if len(RES) == 5 and all(all(v) for v in RES.values()) else 1)
