#!/usr/bin/env python3
"""Checks for: no finite network of the three Fourier conductors A, B, C attains the maximal rectification ratio.
Exact arithmetic only (int and Fraction). Standard library only. Run: python3 -I verify.py
What rests on the written proof (proof.md) and what is computed here is said on every CLAIM line."""
import os, random, sys, time
from fractions import Fraction as Fr
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__)); T0 = time.time()
MAT = 'ABC'
KNOT = [Fr(0), Fr(16, 21), Fr(17, 21), Fr(1)]                      # physical knots
COND = {'A': (1, 1, 1), 'B': (1, 64, 1), 'C': (1, 64, 64)}         # physical conductivities
SL = {'A': (16, 1, 4), 'B': (4, 16, 1), 'C': (1, 4, 16)}           # slopes in stretched units
BA = {'A': 1, 'B': 4, 'C': 16}                                     # 21 * (physical primitive) = BA * L
H, D = (Fr(3), Fr(0)), (Fr(0), Fr(3))
LEVEL = Fr(9, 2)
results = {}

def note(*a): print('   ', *a)
def claim(k, ok, text):
    results[k] = bool(ok); print('CLAIM %d: %s  %s' % (k, 'PASS' if ok else 'FAIL', text), flush=True)

def need(cond, k=3):
    """Unconditional check inside claim k (not an assert statement, so it is also active under python3 -O)."""
    if not cond: print('CLAIM %d: FAIL  an exact check inside this claim failed' % k, flush=True); sys.exit(1)

# ---------- stretched coordinates ----------
def L(a, t):
    s = SL[a]; return s[0]*min(t, 1) + s[1]*max(0, min(t-1, 1)) + s[2]*max(0, t-2)
def Linv(a, y):
    s = SL[a]
    for i in range(3):
        if y <= s[i] or i == 2: return i + Fr(y)/s[i]
        y -= s[i]
def flux(r):                                                       # flux vector out of end X
    X, Y, a, g = r; return (g*(L(a, X[0])-L(a, Y[0])), g*(L(a, X[1])-L(a, Y[1])))
def net(rods):
    b = {}
    for r in rods:
        f = flux(r)
        for P, s in ((r[0], 1), (r[1], -1)):
            v = b.get(P, (0, 0)); b[P] = (v[0]+s*f[0], v[1]+s*f[1])
    return b
def cells(P):                                                      # closed cells containing P
    return {(i, j) for i in range(3) for j in range(3) if i <= P[0] <= i+1 and j <= P[1] <= j+1}
def opencell(P):
    i, j = int(P[0]), int(P[1]); return (i, j) if i < P[0] and j < P[1] else None
def Kc(a, c): return (SL[a][c[0]], SL[a][c[1]])
def cross(x, y): return x[0]*y[1]-x[1]*y[0]
def dot(x, y): return x[0]*y[0]+x[1]*y[1]

# ---------- claim 1: the explicit design ----------
def read_design(path):
    out = []
    for l in open(path):
        if l.strip() and l[0] != '#':
            a, *x = l.split(); x = [Fr(c) for c in x]; out.append((a, (x[0], x[1]), (x[2], x[3]), x[4]))
    return out
def primitive(a, t):                                               # integral of the conductivity from 0 to t
    return sum(k*max(Fr(0), min(t, hi)-lo) for k, lo, hi in zip(COND[a], KNOT, KNOT[1:]))
def check_design(rods):
    """Exact balances in physical units. Returns (ok, ratio, number of free junctions)."""
    HH, DD = (Fr(1), Fr(0)), (Fr(0), Fr(1)); b = {}; adj = {}
    if any(g <= 0 or a not in COND or X == Y for a, X, Y, g in rods): return False, None, 0
    for a, X, Y, g in rods:
        if not all(0 <= t <= 1 for t in X+Y): return False, None, 0
        adj.setdefault(X, set()).add(Y); adj.setdefault(Y, set()).add(X)
        for c in (0, 1):
            f = g*(primitive(a, X[c])-primitive(a, Y[c]))
            b[X, c] = b.get((X, c), 0)+f; b[Y, c] = b.get((Y, c), 0)-f
    seen, todo = {HH}, [HH]
    while todo:
        for q in adj.get(todo.pop(), ()):
            if q not in seen: seen.add(q); todo.append(q)
    free = [P for P in adj if P not in (HH, DD)]
    if seen != set(adj) or DD not in seen or any(b[P, c] != 0 for P in free for c in (0, 1)): return False, None, len(free)
    Ip, Im = b[HH, 0], b[DD, 1]                                     # hot reservoir: H in state +, D in state -
    if Ip <= 0 or Im <= 0 or b[DD, 0] != -Ip or b[HH, 1] != -Im: return False, None, len(free)
    return True, Ip/Im, len(free)

design = read_design(os.path.join(HERE, 'design.txt'))
ok, ratio, nf = check_design(design)
note('rods %d, free junctions %d, exact balances in both states: %s, ratio = %.12f...' % (len(design), nf, ok, float(ratio)))
bad = list(design); bad[5] = bad[5][:3]+(bad[5][3]*Fr(1000001, 1000000),)
nc = not check_design(bad)[0]
note('negative control, one geometry factor changed by one part in a million is rejected:', nc)
claim(1, ok and Fr('4.505874') < ratio < Fr('4.505875') and ratio > LEVEL and nc,
      'exact 31-rod design, 4.505874 < I_+/I_- < 4.505875, so R_* > 4.505874 > 9/2 (computed)')

# ---------- claim 2: the certificate for the restricted class ----------
def read_cert(path):
    rows = [[int(x) for x in l.split()] for l in open(path) if l.strip() and l[0] != '#']
    need(len(rows) == 86 and all(len(r) == 43 for r in rows), 2); return rows[:43], rows[43:]
N, M, SC = 7, 43, 10**7
def P2(net_, V):
    """Values of the quadratic at the three corners and three edge midpoints of triangle V, times 4."""
    c = [net_[x][y] for x, y in V]; m = [net_[(V[i][0]+V[j][0])//2][(V[i][1]+V[j][1])//2] for i, j in ((0, 1), (1, 2), (2, 0))]
    return [4*x for x in c], [c[0]+2*m[0]+c[1], c[1]+2*m[1]+c[2], c[2]+2*m[2]+c[0]]
def grads(net_, V):
    """Gradient (common positive factor dropped) at the corners, from the six nodal values (finite element formula)."""
    c, m = P2(net_, V); e1 = (V[1][0]-V[0][0], V[1][1]-V[0][1]); e2 = (V[2][0]-V[0][0], V[2][1]-V[0][1]); det = cross(e1, e2)
    m01, m12, m20 = m; out = []
    # derivatives in barycentric directions 1 and 2 at corners 0, 1, 2
    d1 = [-3*c[0]-c[1]+4*m01, c[0]+3*c[1]-4*m01, c[0]-c[1]+4*m12-4*m20]
    d2 = [-3*c[0]-c[2]+4*m20, c[0]-c[2]+4*m12-4*m01, c[0]+3*c[2]-4*m20]
    sg = 1 if det > 0 else -1
    for a, b in zip(d1, d2): out.append((sg*(a*e2[1]-b*e1[1]), sg*(b*e1[0]-a*e2[0])))
    return out
def corner_test(F, G):
    cnt = fail = 0
    for i in range(0, 6*N, 2):
        for j in range(0, 6*N, 2):
            c = (i//(2*N), j//(2*N))
            for V in (((i, j), (i+2, j), (i, j+2)), ((i+2, j+2), (i, j+2), (i+2, j))):
                gF, gG = grads(F, V), grads(G, V)
                for f, g in zip(gF, gG):
                    for p, q in {Kc(a, c) for a in MAT}:
                        cnt += 1; o = p*f[1]+q*g[0]
                        if f[0] > 0 or g[1] > 0 or 4*p*q*f[0]*g[1] < o*o: fail += 1
    return cnt, fail
def poly_nonpos(b, depth=0):
    """Polynomial on [0,1] with Bernstein coefficients b is <= 0. Sound: True only if proved by subdivision."""
    if max(b) <= 0: return True
    if b[0] > 0 or b[-1] > 0 or depth > 30: return False
    l, r, c = [b[0]], [b[-1]], list(b)
    while len(c) > 1: c = [(x+y)/2 for x, y in zip(c, c[1:])]; l.append(c[0]); r.append(c[-1])
    return poly_nonpos(l, depth+1) and poly_nonpos(r[::-1], depth+1)
def terminal_test(F, G, s):
    """(U_a(X)-U_a(T)).(Z(X)-Z(T)) <= 0 for T = D, H and X on the two inner sides of the corner cell of T."""
    cnt = fail = 0; n2 = 2*N
    for T, ZT, sides in ((D, (Fr(0), Fr(0)), (lambda k: (n2, 2*n2+k), lambda k: (k, 2*n2))),
                         (H, (Fr(1), s), (lambda k: (2*n2+k, n2), lambda k: (2*n2, k)))):
        for sd in sides:
            for k in range(0, n2, 2):
                nd = [sd(k), sd(k+1), sd(k+2)]
                f = [Fr(F[x][y], SC)-ZT[0] for x, y in nd]; g = [Fr(G[x][y], SC)-ZT[1] for x, y in nd]
                for a in MAT:
                    e = [[L(a, Fr(nd[t][w], n2))-L(a, T[w]) for t in (0, 2)] for w in (0, 1)]; b = [Fr(0)]*4
                    for l, q in ((e[0], f), (e[1], g)):             # linear times quadratic in Bernstein form
                        b[0] += l[0]*q[0]; b[1] += (l[1]*q[0]+2*l[0]*q[1])/3; b[2] += (2*l[1]*q[1]+l[0]*q[2])/3; b[3] += l[1]*q[2]
                    cnt += 1; fail += not poly_nonpos(b)
    return cnt, fail
def Zval(F, G, P):
    """Exact value of the piecewise quadratic at a rational point (separate code path: de Casteljau on the triangle)."""
    x, y = P[0]*N, P[1]*N; i, j = min(int(x), 3*N-1), min(int(y), 3*N-1); a, b = x-i, y-j; i *= 2; j *= 2
    V = ((i, j), (i+2, j), (i, j+2)) if a+b <= 1 else ((i+2, j+2), (i, j+2), (i+2, j))
    l1, l2 = (a, b) if a+b <= 1 else (1-a, 1-b); l = (1-l1-l2, l1, l2)
    return tuple(sum(l[r]*l[t]*A[(V[r][0]+V[t][0])//2][(V[r][1]+V[t][1])//2] for r in range(3) for t in range(3))/SC for A in (F, G))
def random_rod_test(F, G, s, rnd, k):
    """The pair inequality itself on random rods of the restricted class."""
    worst = None
    for _ in range(k):
        c = (rnd.randrange(3), rnd.randrange(3)); a = rnd.choice(MAT)
        pt = lambda: tuple(ci+Fr(rnd.choice((0, 1, rnd.random(), rnd.random(), rnd.random()))).limit_denominator(97) for ci in c)
        X, Y = pt(), pt()
        if rnd.random() < .3:
            T = rnd.choice((H, D)); t = Fr(rnd.random()).limit_denominator(97)
            Y = rnd.choice(((Fr(1), 2+t*Fr(96, 97)), (Fr(1, 97)+t*Fr(96, 97), Fr(2))));
            if T == H: Y = (Y[1], Y[0])
            X, ZX = T, ((Fr(0), Fr(0)) if T == D else (Fr(1), s))
        elif X in (H, D) or Y in (H, D) or X == Y: continue
        else: ZX = Zval(F, G, X)
        ZY = Zval(F, G, Y); v = dot((L(a, X[0])-L(a, Y[0]), L(a, X[1])-L(a, Y[1])), (ZX[0]-ZY[0], ZX[1]-ZY[1]))
        if v > 0: return False
    return True

F, G = read_cert(os.path.join(HERE, 'certificate.txt'))
c1, f1 = corner_test(F, G); c2, f2 = terminal_test(F, G, LEVEL)
note('corner tests %d, failed %d. terminal tests %d, failed %d.' % (c1, f1, c2, f2))
rr = random_rod_test(F, G, LEVEL, random.Random(5), 20000); note('pair inequality on 20000 random draws of rods of the class:', rr)
F2 = [r[:] for r in F]; F2[20][31] += SC//20
nc1 = corner_test(F2, G)[1] > 0; nc2 = terminal_test(F, G, Fr(4))[1] > 0
note('negative controls, tampered net rejected: %s, false level 4 rejected: %s' % (nc1, nc2))
cert_ok = f1 == 0 and f2 == 0 and c1 == (3*N)**2*2*3*3 and c2 == 4*N*3
claim(2, cert_ok and rr and nc1 and nc2,
      'potential of level 9/2 for the restricted class, all finite tests exact (computed). That they give I_+ <= (9/2) I_- is Lemma 8')

# ---------- claim 3: removal of junctions ----------
def cls(a, c): p, q = Kc(a, c); return Fr(p, q)
def star(rods, P):                                                 # rods at P oriented as (P, q, a, g)
    return [(P, r[1], r[2], r[3]) if r[0] == P else (P, r[0], r[2], r[3]) for r in rods if P in (r[0], r[1])]
def starmesh(st, c, comp=None):
    """Mesh replacing a balanced star whose rods act linearly. comp: only this coordinate varies."""
    P = st[0][0]; a0 = st[0][2]; k = lambda a: Kc(a, c)[comp or 0]
    w = {}
    for _, q, a, g in st: w[q] = w.get(q, 0)+g*k(a)
    W = sum(w.values()); return [(x, y, a0, w[x]*w[y]/W/k(a0)) for x, y in combinations(sorted(w), 2)]
def parallel(vs): return all(cross(vs[0], v) == 0 for v in vs)
def split_pairs(st, c):
    """Star with all fluxes parallel, no zero component: series pairs, each replaced by direct rods."""
    out = []; fl = [flux(r) for r in st]; pos = [[r, f[0]] for r, f in zip(st, fl) if f[0] > 0]; neg = [[r, -f[0]] for r, f in zip(st, fl) if f[0] < 0]
    slope = fl[0][1]/fl[0][0]
    while pos and neg:
        t = min(pos[-1][1], neg[-1][1]); q2, q1 = pos[-1][0], neg[-1][0]   # flux t*(1,slope) runs q1 -> P -> q2
        n = (t, t*slope); d = (q1[1][0]-q2[1][0], q1[1][1]-q2[1][1]); a, b = q1[2], q2[2]
        ka, kb = Kc(a, c), Kc(b, c); va, vb = (ka[0]*d[0], ka[1]*d[1]), (kb[0]*d[0], kb[1]*d[1]); dt = cross(va, vb)
        if dt == 0: out.append((q1[1], q2[1], a, n[0]/va[0]))
        else: out += [(q1[1], q2[1], a, cross(n, vb)/dt), (q1[1], q2[1], b, cross(va, n)/dt)]
        for s in (pos, neg):
            s[-1][1] -= t
            if s[-1][1] == 0: s.pop()
    need(not pos and not neg); return out
def replacement(st, c):
    """New rods if the junction is removable by Lemmas 3 to 5, otherwise None."""
    fl = [flux(r) for r in st]
    if len({cls(r[2], c) for r in st}) == 1: return starmesh(st, c)
    if parallel(fl):
        for z in (0, 1):
            if all(f[z] == 0 for f in fl): return starmesh(st, c, 1-z)
        return split_pairs(st, c)
    parts = {}
    for r in st: parts.setdefault(cls(r[2], c), []).append(r)
    if all(parallel([flux(r) for r in p]) for p in parts.values()): return [x for p in parts.values() for x in starmesh(p, c)]
    return None
def merge(rods):
    m = {}
    for X, Y, a, g in rods: k = (min(X, Y), max(X, Y), a); m[k] = m.get(k, 0)+g
    return [k+(g,) for k, g in m.items()]
def subdivide(rods):
    out = []
    for X, Y, a, g in rods:
        u0, u1 = [(L(a, P[0]), L(a, P[1])) for P in (X, Y)]; cut = {Fr(0), Fr(1)}
        for w in (0, 1):
            for k in (1, 2):
                if u1[w] != u0[w]:
                    t = Fr(L(a, k)-u0[w])/(u1[w]-u0[w])
                    if 0 < t < 1: cut.add(t)
        cut = sorted(cut); P = [X]+[tuple(Linv(a, u0[w]+t*(u1[w]-u0[w])) for w in (0, 1)) for t in cut[1:-1]]+[Y]
        out += [(P[i], P[i+1], a, g/(cut[i+1]-cut[i])) for i in range(len(P)-1)]
    return out
def reduce_all(rods):
    """Subdivision, then removal of junctions until none is removable. Checks every step exactly."""
    ref = net(rods); rods = merge(subdivide(rods)); removed = 0
    while True:
        for P in {X for r in rods for X in r[:2]}:
            c = opencell(P)
            if c is None: continue
            st = star(rods, P); new = replacement(st, c)
            if new is None: continue
            before = net(st); after = net(new)
            need(all(r[3] > 0 and r[0] != r[1] and c in cells(r[0]) & cells(r[1]) for r in new))
            need(all(after.get(Q, (0, 0)) == v for Q, v in before.items() if Q != P) and before[P] == (0, 0))
            rods = merge([r for r in rods if P not in r[:2]]+new); removed += 1; break
        else: break
    b = net(rods); need(all(v == (0, 0) for P, v in b.items() if P not in (H, D)) and all(b[T] == ref[T] for T in (H, D)))
    for r in rods: need(cells(r[0]) & cells(r[1]))
    for P in b:                                                     # what Lemma 6 needs at the junctions that stay
        c = opencell(P)
        if c:
            st = star(rods, P); parts = {}
            for r in st: parts.setdefault(cls(r[2], c), []).append(flux(r))
            need(c[0] != c[1] and len(parts) == 2 and any(not parallel(v) for v in parts.values()))
    return rods, removed
def restricted(rods):
    return all(not (P in (H, D) and opencell(Q)) for r in rods for P, Q in (r[:2], r[1::-1]))

def solve_network(nv, rods):
    """Exact steady states. Vertices 0 = H, 1 = D, others free. rods: (i, j, material, g). Bands found by exact Newton steps."""
    st = []
    for hot, cold in ((0, 1), (1, 0)):
        t = [Fr(3, 2)]*nv; t[hot], t[cold] = Fr(3), Fr(0)
        for it in range(400):
            m = nv-2; A = [[Fr(0)]*(m+1) for _ in range(m)]
            for i, j, a, g in rods:
                lin = []
                for x in (i, j):
                    b = min(int(t[x]), 2); lin.append((SL[a][b], L(a, t[x])-SL[a][b]*t[x]))
                for x, y, lx, ly in ((i, j, lin[0], lin[1]), (j, i, lin[1], lin[0])):
                    if x < 2: continue
                    A[x-2][m] -= g*(lx[1]-ly[1]); A[x-2][x-2] += g*lx[0]
                    if y >= 2: A[x-2][y-2] -= g*ly[0]
                    else: A[x-2][m] += g*ly[0]*t[y]
            for k in range(m):
                p = next(r for r in range(k, m) if A[r][k] != 0); A[k], A[p] = A[p], A[k]; v = A[k][k]; A[k] = [x/v for x in A[k]]
                for r in range(m):
                    if r != k and A[r][k] != 0: v = A[r][k]; A[r] = [x-v*y for x, y in zip(A[r], A[k])]
            new = [min(Fr(3), max(Fr(0), A[k][m])) for k in range(m)]
            if new == t[2:]: break
            t[2:] = new if it < 30 else [((x+y)/2).limit_denominator(10**6) for x, y in zip(new, t[2:])] if it % 7 else new
        else: return None
        st.append(t)
    return list(zip(*st))

# (i) finite facts: number of proportionality classes per cell
two = all(len({cls(a, (i, j)) for a in MAT}) == (1 if i == j else 2) for i in range(3) for j in range(3))
units = all(21*primitive(a, KNOT[i+1]) == BA[a]*L(a, Fr(i+1)) for a in MAT for i in range(3))
note('diagonal cells have one material class and off-diagonal cells two: %s. stretched units agree with physical units: %s' % (two, units))
# (ii) stars with all fluxes parallel (series pairs), exact
rnd = random.Random(11); npar = 0
OFF = [(i, j) for i in range(3) for j in range(3) if i != j]
def rpt(c, lo=1, hi=99): return tuple(ci+Fr(rnd.randint(lo, hi), 100) for ci in c)
for _ in range(600):
    c = rnd.choice(OFF); P = rpt(c, 30, 70); n = (Fr(rnd.randint(1, 9)), Fr(rnd.choice((-1, 1))*rnd.randint(1, 9))); k = rnd.randint(2, 5)
    if rnd.random() < .2: n = (n[0], Fr(0)) if rnd.random() < .5 else (Fr(0), n[1])
    co = [Fr(rnd.choice((-1, 1))*rnd.randint(1, 9)) for _ in range(k)]
    if sum(co) == 0: continue
    co.append(-sum(co)); st = []
    for x in co:
        a = rnd.choice(MAT); K = Kc(a, c); g = 400*rnd.randint(1, 5)    # P - q = x n / (g K), small enough to stay in the cell
        st.append((P, (P[0]-x*n[0]/(g*K[0]), P[1]-x*n[1]/(g*K[1])), a, Fr(g)))
    if not all(c in cells(r[1]) for r in st): continue
    new = replacement(st, c); after = net(new); before = net(st)
    need(before[P] == (0, 0) and all(r[3] > 0 and c in cells(r[0]) & cells(r[1]) for r in new))
    need(all(after.get(Q, (0, 0)) == v for Q, v in before.items() if Q != P)); npar += 1
note('stars with parallel fluxes replaced exactly:', npar)
# (iii) whole reduction on random networks and on the 31-rod design
done = rem = keep = res = 0; maxres = Fr(0); tried = 0
while done < 120 and tried < 400:
    tried += 1; nv = rnd.randint(3, 7)
    rods = [(i, j, rnd.choice(MAT), Fr(rnd.randint(1, 40), rnd.choice((1, 4, 16)))) for i in range(nv) for j in range(i) if rnd.random() < .75]
    deg = [sum(v in r[:2] for r in rods) for v in range(nv)]
    if min(deg) == 0 or any(d < 2 for d in deg[2:]): continue
    try: X = solve_network(nv, rods)
    except StopIteration: continue
    if X is None or X[0] != H or X[1] != D: continue
    conf = [(X[i], X[j], a, g) for i, j, a, g in rods if X[i] != X[j]]; b = net(conf)
    need(all(v == (0, 0) for P, v in b.items() if P not in (H, D)))
    new, r = reduce_all(conf); done += 1; rem += r; keep += sum(opencell(P) is not None for P in net(new))
    if restricted(new): res += 1; R = b[H][0]/-b[H][1]; maxres = max(maxres, R); need(R <= LEVEL)
S_ = lambda t: next(i+(t-KNOT[i])/(KNOT[i+1]-KNOT[i]) for i in range(3) if t <= KNOT[i+1])
D31 = [(tuple(map(S_, X)), tuple(map(S_, Y)), a, g*BA[a]) for a, X, Y, g in design]
n31, r31 = reduce_all(D31); b31 = net(n31)
note('random networks solved and reduced exactly: %d (junctions removed %d, kept in open cells %d)' % (done, rem, keep))
note('of these, %d end in the restricted class, largest ratio there %.4f (bound 4.5)' % (res, float(maxres)))
note('31-rod design: %d open-cell junctions removed, currents unchanged, ratio %.6f, in the restricted class: %s' % (r31, float(b31[H][0]/-b31[H][1]), restricted(n31)))
# negative control: the series replacement with the wrong material order must fail to have positive weights somewhere
def wrong_series():
    c = (0, 2); P = (Fr(1, 2), Fr(5, 2)); q = [(Fr(1, 4), Fr(9, 4)), (Fr(3, 4), Fr(11, 4))]
    st = [(P, q[0], 'A', Fr(1)), (P, q[1], 'C', Fr(1))]; return net(st)[P] != (0, 0) and net(starmesh(st, c))[q[0]] != net(st)[q[0]]
ncs = wrong_series(); note('negative control, star-mesh applied to a star of two classes changes the currents:', ncs)
claim(3, two and units and npar >= 300 and done >= 100 and not restricted(n31) and ncs,
      'two classes per off-diagonal cell (computed). Removal steps exact on random stars and networks (computed). General case is Lemmas 3 to 5')

# ---------- claim 4: rigidity at the junctions that stay ----------
def mat_from(nw):                                                   # M with M^T n_i = -K_i w_i from two independent rods
    (n1, y1), (n2, y2) = nw; d = cross(n1, n2)
    row = lambda k: ((y1[k]*n2[1]-y2[k]*n1[1])/d, (n1[0]*y2[k]-n2[0]*y1[k])/d)   # column k of M
    c0, c1_ = row(0), row(1); return ((c0[0], c1_[0]), (c0[1], c1_[1]))
def sym(K, M_): return (K[0]*M_[0][0], (K[0]*M_[0][1]+K[1]*M_[1][0])/2, K[1]*M_[1][1])
def psd(s): return s[0] >= 0 and s[2] >= 0 and s[0]*s[2] >= s[1]*s[1]
alg = True
for c in OFF:
    for a in MAT:
        for b in MAT:
            Ka, Kb = Kc(a, c), Kc(b, c)
            if cls(a, c) == cls(b, c): continue
            for k in (Fr(1), Fr(-1), Fr(3, 7)):                     # K_a M = k J has zero symmetric part in class a, not PSD in class b
                M_ = ((Fr(0), k/Ka[0]), (-k/Ka[1], Fr(0)))
                alg &= sym(Ka, M_) == (0, 0, 0) and not psd(sym(Kb, M_)) and sym(Kb, M_)[1] != 0
note('kernel algebra: in all six off-diagonal cells the only common solution is M = 0:', alg)
ntest = nviol = 0
for _ in range(4000):                                              # nonzero tight data at a junction that stays always break a test
    c = rnd.choice(OFF); a = rnd.choice(MAT); b = rnd.choice([m for m in MAT if cls(m, c) != cls(a, c)])
    n = [tuple(Fr(rnd.randint(-9, 9)) for _ in range(2)) for _ in range(2)]
    if cross(*n) == 0 or any(0 in v for v in n): continue
    Ka, Kb = Kc(a, c), Kc(b, c); w = [(-v[1]*t, v[0]*t) for v, t in zip(n, (Fr(rnd.randint(-5, 5)), Fr(rnd.randint(-5, 5))))]
    if w[0] == w[1] == (0, 0): continue
    M_ = mat_from([(v, (-Ka[0]*x[0], -Ka[1]*x[1])) for v, x in zip(n, w)]); ntest += 1
    nviol += not (psd(sym(Ka, M_)) and psd(sym(Kb, M_)))
note('random nonzero tight data at a class with two directions: %d, of which %d violate the matrix tests' % (ntest, nviol))
one = ((Fr(0), Fr(1)), (Fr(-1), Fr(0))); ncr = psd(sym((1, 1), one))
note('negative control, in a diagonal cell a nonzero M passes (no rigidity there):', ncr)
claim(4, alg and ntest > 1000 and nviol == ntest and ncr,
      'matrix algebra behind the rigidity lemma (computed in all six cells). The lemma itself is Lemma 6 (written proof)')

# ---------- claim 5: the answer ----------
claim(5, results[1] and results[2] and ratio > LEVEL and all(results.values()),
      'both numerical inputs of the theorem hold: class bound 9/2 < ratio of a finite design. Non-attainment, R_m < R_* for all m, is the Theorem (written proof)')
print('time %.1f s' % (time.time()-T0)); sys.exit(0 if len(results) == 5 and all(results.values()) else 1)
