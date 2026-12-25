"""Checks for the bidegrees c_{n,k} of the sub-Pfaffian graph and CCdeg(S_+(2n)).
Run: python3 -I verify.py      (python 3, numpy).  Exit code 0 only if every claim passes.
     python3 -I verify.py --claim N   checks claim N only (N = 0: the negative controls), so parts can run side by side.
Numbers refer to proof.md.  Exact arithmetic: Fractions, integers, or integers modulo the prime P."""
import sys, json, random, itertools, time, os
from fractions import Fraction as Q
from math import factorial as f, comb
import numpy as np
P = 2**31 - 1
random.seed(20261225)
OK = {}
def report(n, ok, msg):
    OK[n] = OK.get(n, True) and bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", msg), flush=True)

# ---------------------------------------------------------------- formula (Theorem 2)
def E(N, a): return sum(Q(a)**i / f(i) for i in range(N + 1))
def pfaffian(A):
    A = [r[:] for r in A]; n = len(A); res = Q(1)
    for s in range(0, n, 2):
        p = next((j for j in range(s + 1, n) if A[s][j] != 0), None)
        if p is None: return Q(0)
        if p != s + 1:
            A[p], A[s+1] = A[s+1], A[p]
            for r in A: r[p], r[s+1] = r[s+1], r[p]
            res = -res
        v = A[s][s+1]; res *= v
        for i in range(s + 2, n):
            for j in range(s + 2, n): A[i][j] -= (A[s][i]*A[s+1][j] - A[s][j]*A[s+1][i]) / v
    return res
def interpolate(vals):                      # polynomial through (i, vals[i]), coefficient list
    m = len(vals) - 1; d = [Q(v) for v in vals]
    for i in range(1, m + 1):
        for j in range(m, i - 1, -1): d[j] = (d[j] - d[j-1]) / i
    p = [Q(0)]
    for i in range(m, -1, -1):
        q = [Q(0)] + p
        for j, x in enumerate(p): q[j] -= i * x
        q[0] += d[i]; p = q
    return p[:m+1]
def bideg(F, m): return [F[m-k] * f(m-k) for k in range(m + 1)]
def spinor(n, twist=None, extra=0):         # list c_{n,0..m};  twist, extra: used by the negative controls
    r, e, m = n//2, n % 2, comb(n, 2); tw = 2*e if twist is None else twist
    C = Q(1)
    for k in range(1, n): C /= f(k)
    vals = []
    for a in range(m + 1):
        Ea = [E(N, a) for N in range(4*r + tw + extra + 1)]
        vals.append(C * pfaffian([[Q(0) if j == k else (k-j)*f(j+k-1+tw)*Ea[j+k+tw+extra]
                                   for k in range(2*r)] for j in range(2*r)]))
    return bideg(interpolate(vals), m)
def matchings(S):                           # perfect matchings of the sorted list S with their signs
    if not S: yield 1, (); return
    for t in range(1, len(S)):
        for sg, rest in matchings(S[1:t] + S[t+1:]): yield sg*(-1)**(t-1), ((S[0], S[t]),) + rest
def spinor_by_matchings(n):                 # Corollary 3: integers and multinomial coefficients only
    r, e, m = n//2, n % 2, comb(n, 2); c = [0]*(m+1); D = 1
    for k in range(1, n): D *= f(k)
    for sg, M in matchings(list(range(2*r))):
        w = sg
        for j, k in M: w *= (k-j)*f(j+k-1+2*e)
        for i in itertools.product(*[range(j+k+2*e+1) for j, k in M]):
            t = f(sum(i))
            for x in i: t //= f(x)
            c[m-sum(i)] += w*t
    return [Q(x, D) for x in c]

# ---------------------------------------------------------------- independent evaluation of the integral
def pmul(p, q):
    r = [Q(0)]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q): r[i+j] += x*y
    return r
def spinor_by_expansion(n):                 # expand prod (x_i-x_j)^4 into monomials, integrate each one, no Pfaffian
    r, e, m = n//2, n % 2, comb(n, 2); poly = {(2*e,)*r: 1}
    for i in range(r):
        for j in range(i + 1, r):
            new = {}
            for mon, c in poly.items():
                for t in range(5):
                    M = list(mon); M[i] += t; M[j] += 4-t; M = tuple(M)
                    new[M] = new.get(M, 0) + c*comb(4, t)*(-1)**t
            poly = new
    groups = {}
    for mon, c in poly.items():
        key = tuple(sorted(mon)); groups[key] = groups.get(key, 0) + c
    F = [Q(0)]*(m+1)
    for mon, c in groups.items():
        if c == 0: continue
        t = [Q(c)]
        for q in mon:                       # int_0^a x^q dx + int_a^oo x^q e^{a-x} dx, term by term
            mom = [Q(f(q), f(i)) for i in range(q+1)] + [Q(1, q+1)]
            t = pmul(t, mom)
        for i, x in enumerate(t): F[i] += x
    C = Q(1, f(r))
    for k in range(1, n): C /= f(k)
    return bideg([C*x for x in F], m)

# ---------------------------------------------------------------- linear algebra modulo P
def rref(M):                                 # reduced row echelon form modulo P and its pivot columns
    M = M % P; r = 0; piv = []
    for c in range(M.shape[1]):
        if r == M.shape[0]: break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0: continue
        p = nz[0] + r
        if p != r: M[[r, p]] = M[[p, r]]
        M[r, c:] = M[r, c:] * pow(int(M[r, c]), P-2, P) % P
        o = np.nonzero(M[:, c])[0]; o = o[o != r]
        if len(o): M[o, c:] = (M[o, c:] - M[o, c][:, None]*M[r, c:][None] % P) % P
        piv.append(c); r += 1
    return M[:r], piv
def rnd(): return random.randrange(P)

# ---------------------------------------------------------------- claim 1: Hilbert function of the graph
def dimS(l, n):                             # Weyl dimension of S_(l1,l1,l2,l2,...)
    L = [x for x in l for _ in (0, 1)] + [0]*(n % 2); a = b = 1
    for i in range(n):
        for j in range(i+1, n): a *= L[i]-L[j]+j-i; b *= j-i
    return a//b
def predicted(n, a, b):
    r = n//2
    return sum(dimS(l, n) for l in itertools.product(range(a+b, -1, -1), repeat=r)
               if all(l[i] >= l[i+1] for i in range(r-1)) and sum(max(x-a, 0) for x in l) <= b)
def pfmod(T, I):
    if not I: return 1
    return sum((-1)**(k-1)*T[I[0]][I[k]]*pfmod(T, I[1:k]+I[k+1:]) for k in range(1, len(I))) % P
def hilbert_rank(n, a, b, N):               # rank of V_{a,b} evaluated at N random points
    pts = []
    for _ in range(N):
        T = [[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i+1, n): T[i][j] = rnd()
        pts.append(T)
    pf = [np.array([pfmod(T, I) for T in pts], dtype=np.int64)
          for s in range(0, n+1, 2) for I in itertools.combinations(range(n), s)]
    lin = pf[:1+comb(n, 2)]; B = np.zeros((0, N), dtype=np.int64); buf = []
    def prod(ix, src):
        v = np.ones(N, dtype=np.int64)
        for i in ix: v = v*src[i] % P
        return v
    LB = [prod(ix, lin) for ix in itertools.combinations_with_replacement(range(len(lin)), b)]
    for ia in itertools.combinations_with_replacement(range(len(pf)), a):
        va = prod(ia, pf)
        for w in LB:
            buf.append(va*w % P)
            if len(buf) >= 2*N: B, _ = rref(np.vstack([B]+[np.array(buf)])); buf = []
    if buf: B, _ = rref(np.vstack([B, np.array(buf)]))
    return len(B)

# ---------------------------------------------------------------- claim 4: point counts, no representation theory
def poly_mul(p, q):
    r = {}
    for x, c in p.items():
        for y, d in q.items():
            z = tuple(i+j for i, j in zip(x, y)); r[z] = (r.get(z, 0) + c*d) % P
    return r
def pf_poly(T, I, one):
    if not I: return one
    r = {}
    for k in range(1, len(I)):
        for z, c in poly_mul(T[I[0], I[k]], pf_poly(T, I[1:k]+I[k+1:], one)).items(): r[z] = (r.get(z, 0) + (-1)**(k-1)*c) % P
    return r
def quotient_dim(eqs, v, D):
    """dim of F_P[x]/(eqs).  W is a space of ideal elements of degree <= D with x_i*(W cap P_{D-1}) in W.  If the codimensions
    in degrees <= D, D-1, D-2 agree, the multiplication maps are defined and commute, and this number is the dimension."""
    mons = sorted((x for x in itertools.product(range(D+1), repeat=v) if sum(x) <= D), key=lambda x: (-sum(x), x))
    ix = {x: i for i, x in enumerate(mons)}; deg = np.array([sum(x) for x in mons])
    shift = np.array([[ix.get(tuple(x[j]+(j == i) for j in range(v)), -1) for x in mons] for i in range(v)])
    rows = []
    for e in eqs:
        r = np.zeros(len(mons), dtype=np.int64)
        for x, c in e.items(): r[ix[x]] = c
        rows.append(r)
    # Columns are ordered by falling degree, so a row whose pivot has degree <= D-1 lies in P_{D-1}, and these rows span W cap P_{D-1}.
    # Rows with an old pivot need no second treatment: the old space plus the rows with new pivots span the new one.
    W, piv = rref(np.array(rows)); done = set()
    while True:
        new = []
        for r, c in zip(W, piv):
            if deg[c] <= D-1 and c not in done:
                done.add(c); s = np.nonzero(r)[0]
                for i in range(v):
                    w = np.zeros(len(mons), dtype=np.int64); w[shift[i][s]] = r[s]; new.append(w)
        if not new: break
        W, piv = rref(np.vstack([W, np.array(new)]))
    pd = deg[piv]
    N = [int((deg <= t).sum() - (pd <= t).sum()) for t in (D, D-1, D-2)]
    return N[0] if N[0] == N[1] == N[2] else None
def slice_count(n, k):
    """c_{n,k}: k random affine linear conditions on T and m-k random linear conditions on the vector of all sub-Pfaffians."""
    m = comb(n, 2); v = m-k
    if v == 0: return 1
    one = {(0,)*v: 1}; unit = [tuple(int(i == j) for j in range(v)) for i in range(v)]
    pairs = list(itertools.combinations(range(n), 2)); T = {}
    for p in pairs:                         # random affine v-dimensional subspace of the T-space
        T[p] = {(0,)*v: rnd()}
        for u in unit: T[p][u] = rnd()
    pf = [pf_poly(T, I, one) for s in range(0, n+1, 2) for I in itertools.combinations(range(n), s)]
    M = np.array([[rnd() for _ in pf] for _ in range(v)], dtype=np.int64)
    M = rref(M[:, ::-1].copy())[0][:, ::-1]   # row operations only: lowers degrees, same solutions
    eqs = []
    for r in M:
        e = {}
        for c, p in zip(r.tolist(), pf):
            for x, d in p.items(): e[x] = (e.get(x, 0) + c*d) % P
        eqs.append({x: d for x, d in e.items() if d})
    # equations that are affine linear after the reduction are used to eliminate variables
    lin = [e for e in eqs if max(map(sum, e)) <= 1]; rest = [e for e in eqs if max(map(sum, e)) > 1]
    if lin:
        A, piv = rref(np.array([[e.get(u, 0) for u in unit] + [e.get((0,)*v, 0)] for e in lin], dtype=np.int64))
        free = [i for i in range(v) if i not in piv]; w = len(free); sub = {}
        for t, i in enumerate(free): sub[i] = {tuple(int(t == j) for j in range(w)): 1}
        for r, i in zip(A.tolist(), piv):
            sub[i] = {(0,)*w: -r[v] % P}
            for t, j in enumerate(free): sub[i][tuple(int(t == s) for s in range(w))] = -r[j] % P
        out = []
        for e in rest:
            g = {}
            for x, c in e.items():
                q = {(0,)*w: c}
                for i, h in enumerate(x):
                    for _ in range(h): q = poly_mul(q, sub[i])
                for y, d in q.items(): g[y] = (g.get(y, 0) + d) % P
            out.append({y: d for y, d in g.items() if d})
        rest, v = out, w
        if v == 0 and not rest: return 1
    for D in range(max(max(map(sum, e)) for e in rest) + 1, 12):
        N = quotient_dim(rest, v, D)
        if N is not None: return N
    return None

# univariate polynomials modulo P, for the direct solution of the CC equations with n = 4
def utrim(p):
    p = [x % P for x in p]
    while p and p[-1] == 0: p.pop()
    return p
def uadd(p, q, s=1):
    L = max(len(p), len(q)); return utrim([(p[i] if i < len(p) else 0) + s*(q[i] if i < len(q) else 0) for i in range(L)])
def umul(p, q):
    r = [0]*max(len(p)+len(q)-1, 0)
    for i, x in enumerate(p):
        for j, y in enumerate(q): r[i+j] = (r[i+j] + x*y) % P
    return utrim(r)
def udivmod(p, q):
    p = p[:]; inv = pow(q[-1], P-2, P); out = [0]*max(len(p)-len(q)+1, 0)
    for i in range(len(p)-len(q), -1, -1):
        c = p[i+len(q)-1]*inv % P; out[i] = c
        for j, y in enumerate(q): p[i+j] = (p[i+j] - c*y) % P
    return utrim(out), utrim(p)
def ugcd(p, q):
    while q: p, q = q, udivmod(p, q)[1]
    return p
def cc_direct_n4():
    """(H psi)_I = lambda psi_I, |I| in {0,2}, H random 8 x 8, psi = (1, t, q), q = Pf(T).  For given lambda the six equations
    give t as an affine function of q, the equation for the empty set gives q, and q = Pf(t) is one polynomial in lambda."""
    A = [[rnd() for _ in range(6)] for _ in range(6)]; b = [rnd() for _ in range(6)]; c = [rnd() for _ in range(6)]
    h0, h, h1 = rnd(), [rnd() for _ in range(6)], rnd()
    I6 = [[int(i == j) for j in range(6)] for i in range(6)]      # Faddeev-LeVerrier: adj(x-A) = sum x^(5-j) B_j
    B = [I6]; ch = [1]
    for j in range(1, 7):
        AB = [[sum(A[i][k]*B[-1][k][l] for k in range(6)) % P for l in range(6)] for i in range(6)]
        cj = -sum(AB[i][i] for i in range(6))*pow(j, P-2, P) % P; ch.append(cj)
        B.append([[(AB[i][l] + cj*I6[i][l]) % P for l in range(6)] for i in range(6)])
    chi = utrim(ch[::-1])
    app = lambda w: [utrim([sum(B[5-d][i][k]*w[k] for k in range(6)) % P for d in range(6)]) for i in range(6)]
    U, V = app(b), app(c)                                          # t = (U + q V)/chi
    dot = lambda W: utrim([sum(h[i]*(W[i][d] if d < len(W[i]) else 0) for i in range(6)) for d in range(6)])
    Nq = uadd(uadd(umul([0, 1], chi), umul([h0], chi), -1), dot(U), -1)
    Dq = uadd(umul([h1], chi), dot(V))                             # q = Nq/Dq
    W = []
    for i in range(6):
        w, rem = udivmod(uadd(umul(U[i], Dq), umul(V[i], Nq)), chi)
        if rem: return None
        W.append(w)                                                # t = W/Dq, order 01 02 03 12 13 23
    pf = uadd(uadd(umul(W[0], W[5]), umul(W[1], W[4]), -1), umul(W[2], W[3]))
    R = uadd(umul(Nq, Dq), pf, -1); dR = utrim([i*x for i, x in enumerate(R)][1:])
    if len(ugcd(R, dR)) != 1 or len(ugcd(R, Dq)) != 1 or len(ugcd(R, chi)) != 1: return None
    return len(R) - 1

# ================================================================ run
def claim1():
    good = True
    for n, a, b in [(2,2,2),(3,1,1),(3,2,2),(4,1,1),(4,2,1),(4,1,2),(4,2,2),(4,3,1),(4,1,3),(5,1,1),(5,2,1),(5,1,2),(6,1,1),(6,1,2)]:
        want = predicted(n, a, b); got = hilbert_rank(n, a, b, want + 15); good &= got == want
        print("   dim V_{%d,%d}, n=%d: rank %d, formula %d" % (a, b, n, got, want), flush=True)
    report(1, good, "graph ring dimensions, 14 cases, rank at random points mod %d" % P)
def claim2():
    table = {n: spinor(n) for n in range(2, 13)}; good = True
    for n, c in table.items():
        m = comb(n, 2); deg = Q(f(m))
        for k in range(1, n): deg *= Q(f(k-1), f(2*k-1))
        good &= all(x.denominator == 1 and x > 0 for x in c) and c[0] == deg and c[m] == 1
        good &= all(c[k]*c[k] >= c[k-1]*c[k+1] for k in range(1, m))   # bidegrees of a variety are log-concave
    report(2, good, "n=2..12: all c_{n,k} positive integers, log-concave, c_{n,0} = deg S_+(2n), c_{n,m} = 1")
    report(2, all(spinor_by_expansion(n) == table[n] for n in range(2, 9)), "n=2..8: the Pfaffian equals the term by term integral")
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bidegrees.json")
    cert = {str(n): [str(x) for x in c] for n, c in table.items()}
    if "--write" in sys.argv: json.dump(cert, open(path, "w"), indent=0)
    report(2, json.load(open(path)) == cert, "the table bidegrees.json agrees")
    good = True
    for n, ks in ((3, range(4)), (4, range(7)), (5, range(11)), (6, range(8, 16))):
        got = [slice_count(n, k) for k in ks]; want = [int(table[n][k]) for k in ks]; good &= got == want
        print("   n=%d, k=%d..%d: counted %s, formula %s" % (n, ks[0], ks[-1], got, want), flush=True)
    report(2, good, "bidegrees counted as numbers of points of random linear sections")
def claim3():
    good = all(spinor_by_matchings(n) == spinor(n) for n in range(2, 8))
    report(3, good, "n=2..7: the sum over perfect matchings with multinomial coefficients gives the same c_{n,k}")
def claim4():
    tot = {n: int(sum(spinor(n))) for n in range(4, 13)}
    report(4, [tot[n] for n in (4,5,6,7)] == [13, 98, 2572, 318118], "CCdeg = 13, 98, 2572, 318118 for n = 4..7 (published values)")
    for n in range(8, 13): print("   CCdeg(S_+(%d)) = %d" % (2*n, tot[n]))
    d = [cc_direct_n4() for _ in range(3)]
    report(4, d == [13]*3, "CC equations for n=4 solved by elimination: %s distinct solutions" % d)
def claim5():
    good = True
    for n in range(4, 13):
        c = spinor(n); good &= c[:6] == [c[0]]*6 and c[6] < c[0]
    report(5, good, "n=4..12: c_{n,0} = ... = c_{n,5} and c_{n,6} is smaller")
def controls():
    c4 = spinor(4)
    bad = [sum(spinor(5, twist=0)) == 98, sum(spinor(4, extra=1)) == 13, sum(spinor(6, extra=-1)) == 2572,
           hilbert_rank(4, 1, 2, 200) == predicted(4, 2, 1), slice_count(4, 4) == c4[4] + 1]
    OK[0] = not any(bad)
    print("NEGATIVE CONTROLS (wrong weight, two wrong truncations, swapped (a,b), shifted count): %s"
          % ("all rejected" if OK[0] else "NOT REJECTED"), flush=True)
def main():
    t0 = time.time(); parts = {0: controls, 1: claim1, 2: claim2, 3: claim3, 4: claim4, 5: claim5}
    todo = [int(sys.argv[sys.argv.index("--claim")+1])] if "--claim" in sys.argv else [1, 2, 3, 4, 5, 0]
    for t in todo: parts[t]()
    ok = all(OK.values()) and sorted(OK) == sorted(todo)
    if len(todo) == 6: print("ALL CLAIMS PASS" if ok else "FAILURE")
    print("time %.0f s" % (time.time()-t0), file=sys.stderr)
    sys.exit(0 if ok else 1)
if __name__ == "__main__": main()
