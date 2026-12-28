"""Range-five integrable Hamiltonians on the Rydberg-blockaded chain. Checker for the claims of README.md.
Run as: python3 -I verify.py   (needs sympy and numpy, about three minutes on one core)
Exact arithmetic (rationals, rational functions, Q(theta), quadratic extensions) is used for everything that is part of
a proof. Prime fields are used only for nonvanishing determinants and for tests that are named as tests.
"""
# ---------------------------------------------------------------- common part
import sys, time, json, os, random, itertools
from fractions import Fraction as Fr
from collections import defaultdict, deque
from functools import lru_cache
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
RESULT = {}
def say(*a):
    print(*a, flush=True)
def check(claim, name, ok):
    RESULT.setdefault(claim, []).append(bool(ok))
    say('   [%s] %s (%.0f s)' % ('ok' if ok else 'FAILED', name, time.time() - T0))
    return ok

# ---- reduced words. Letters: n occupied and unchanged, . free, p empty unchanged neighbour of a change,
# ---- + created, - annihilated. A word stands for its translation sum. Products are expanded exactly.
def put(P, M, A, imp, out, c):
    S = P | M | A | imp
    if not S:
        out[''] += c
        return
    out[''.join('+' if i in P else '-' if i in M else 'n' if i in A else 'p' if i in imp else '.'
                for i in range(min(S), max(S) + 1))] += c
def emit(P, M, occ, emp, out, c):
    """net changes P, M with initial occupied sites occ and initial empty sites emp"""
    if occ & emp or P & M:
        return
    if any(i + 1 in occ for i in occ):
        return
    fin = (occ - M) | P
    if any(i + 1 in fin for i in fin):
        return
    ch = P | M
    imp = {j for i in ch for j in (i - 1, i + 1) if j not in ch}
    if imp & occ:
        return
    A = occ - M
    free = [j for j in emp if j not in P and j not in imp and j - 1 not in occ and j + 1 not in occ]
    def rec(k, A, c):
        if k == len(free):
            put(P, M, A, imp, out, c)
            return
        rec(k + 1, A, c)
        j = free[k]
        if j - 1 in A or j + 1 in A:
            return
        rec(k + 1, A | {j}, -c)
    rec(0, A, c)
def cond(w, off):
    P, M, A = set(), set(), set()
    for i, ch in enumerate(w):
        if ch == '+': P.add(i + off)
        elif ch == '-': M.add(i + off)
        elif ch == 'n': A.add(i + off)
    emp = set(P)
    for i in P | M:
        for j in (i - 1, i + 1):
            if j not in P and j not in M:
                emp.add(j)
    return P, M, M | A, emp
def mul(w1, o1, w2, o2, out, c):
    """(w1 at o1)(w2 at o2), the second factor acts first"""
    P1, M1, occ1, emp1 = cond(w1, o1)
    P2, M2, occ2, emp2 = cond(w2, o2)
    occ, emp = set(occ2), set(emp2)
    for j in occ1:
        if j in P2: continue
        if j in M2: return
        occ.add(j)
    for j in emp1:
        if j in M2: continue
        if j in P2: return
        emp.add(j)
    if P1 & P2 or M1 & M2:
        return
    P = (P1 - M2) | (P2 - M1)
    M = (M1 - P2) | (M2 - P1)
    emit(P, M, occ, emp | (P2 & M1), out, c)
@lru_cache(None)
def comm(h, w):
    out = defaultdict(int)
    for o in range(-len(h), len(w) + 1):
        mul(h, o, w, 0, out, 1)
        mul(w, 0, h, o, out, -1)
    return {k: v for k, v in out.items() if v}
@lru_cache(None)
def words(n):
    """all reduced words of length n"""
    if n == 1:
        return ('n',)
    out = []
    def rec(w):
        if len(w) == n:
            if w[-1] in 'np' and all((ch == 'p') == ((i > 0 and w[i-1] in '+-') or (i < n-1 and w[i+1] in '+-'))
                                     for i, ch in enumerate(w) if ch not in '+-'):
                out.append(w)
            return
        for c in 'n.p+-':
            if w:
                q = w[-1]
                if (q in '+-' and c in 'n.') or (c in '+-' and q in 'n.') or (q == c and c in 'n+-'):
                    continue
                if q == 'p' and c not in '+-' and not (len(w) > 1 and w[-2] in '+-'):
                    continue
            elif c not in 'np':
                continue
            rec(w + c)
    rec('')
    return tuple(out)

V14 = 'a b c d e x y z w t u r s v'.split()
COR = 'A B C D E'.split()
SEED = dict(zip(V14, '..n.. .n.n. n..n. n...n n.n.n .p+p. np+p. n.p+p np+pn p+-p. np+-p p+p-p p+p+p p+-+p'.split()))
CSEED = dict(zip(COR, 'np+p. n.p+p p+-p. np+-p p+p-p'.split()))
flip = lambda w: w.translate(str.maketrans('+-', '-+'))
def Hwords(d):
    """the Hamiltonian with couplings d in reduced words. c and t enter with a factor 2 as in the text"""
    r = {}
    for v, w in SEED.items():
        if v in d and d[v]:
            for q in {w, w[::-1], flip(w), flip(w)[::-1]}:
                q = q.strip('.')
                r[q] = d[v] * (2 if v in 'ct' else 1)
    return r

# ---- windows on allowed strings, site k = bit k, first site = bit 0
def paths(n): return [s for s in range(1 << n) if s & (s >> 1) == 0]
def bits(t): return int(t[::-1], 2)
def table(entries, w, one):
    """window operator {(out,in): value}. entries 'in>out', unlisted diagonal 1, unlisted off-diagonal 0"""
    L = {(s, s): one for s in paths(w)}
    for k, v in entries.items():
        i, o = k.split('>')
        L[bits(o), bits(i)] = v
    return {k: v for k, v in L.items() if v}
def Lam(L, L2, w):
    """Lambda(u,v): L(v) on sites w-1..2w-2 acts first, then L(u) on sites 1..w"""
    n, m, r = 2*w - 2, (1 << w) - 1, {}
    b1, b2 = defaultdict(list), defaultdict(list)
    for (P, Q), v in L2.items(): b2[Q].append((P, v))
    for (P, Q), v in L.items(): b1[Q].append((P, v))
    for X in paths(n):
        for P, v in b2[X >> (w-2)]:
            Y = (X & ((1 << (w-2)) - 1)) | (P << (w-2))
            if Y & (Y >> 1): continue
            for P1, v1 in b1[Y & m]:
                Z = (Y & ~m) | P1
                if Z & (Z >> 1): continue
                r[Z, X] = r[Z, X] + v*v1 if (Z, X) in r else v*v1
    return {k: v for k, v in r.items() if v}
def Rvars(w):
    n = 2*w - 3
    e = lambda s: (s & 1, s >> (n-1))
    return [(x, y) for x in paths(n) for y in paths(n) if e(x) == e(y)]
def gll(A, B, w):
    """rows of R_{2..2w-2} A - B R_{1..2w-3} = 0, unknown R[(out,in)] with fixed end sites"""
    n = 2*w - 2
    Vo = defaultdict(list)
    for x, y in Rvars(w): Vo[y].append(x)
    eq = defaultdict(dict)
    def add(k, v, c):
        d = eq[k]
        d[v] = d[v] + c if v in d else c
    for (Z, X), v in A.items():
        for a in Vo[Z >> 1]:
            Zp = (a << 1) | (Z & 1)
            if not Zp & (Zp >> 1): add((Zp, X), (a, Z >> 1), v)
    low = (1 << (n-1)) - 1
    byin = defaultdict(list)
    for (Z, Y), v in B.items(): byin[Y].append((Z, v))
    for X in paths(n):
        for a in Vo[X & low]:
            Y = (X & ~low) | a
            if Y & (Y >> 1): continue
            for Z, v in byin[Y]: add((Z, X), (a, X & low), -v)
    return [d for d in ({x: c for x, c in d.items() if c} for d in eq.values()) if d]
def solve(rows, seed, one):
    """a solution of the homogeneous rows with value one at the seed, None if there is none. Free unknowns are set to 0"""
    expr = {}
    def subst(d):
        while True:
            t = [v for v in d if v in expr]
            if not t: return {k: c for k, c in d.items() if c}
            for v in t:
                c = d.pop(v)
                for x, e in expr[v].items(): d[x] = d[x] + c*e if x in d else c*e
            d = {k: c for k, c in d.items() if c}
    pend = [dict(d) for d in rows]
    while pend:
        pend.sort(key=len)
        nxt, prog = [], False
        for d in pend:
            d = subst(d)
            if not d: continue
            if len(d) <= 2 or (not prog and len(d) <= 3):
                v = next((x for x in d if x != seed), None)
                if v is None: return None
                c = d.pop(v)
                expr[v] = {x: -e/c for x, e in d.items()}
                prog = True
            else: nxt.append(d)
        if not prog and nxt:
            nxt.sort(key=len)
            d = nxt.pop(0)
            v = next(x for x in d if x != seed)
            c = d.pop(v)
            expr[v] = {x: -e/c for x, e in d.items()}
        pend = nxt
    zero, out = one*0, {seed: one}
    for v in expr: out[v] = subst(dict(expr[v])).get(seed, zero)
    return out
def residual(rows, R, zero):
    return sum(1 for d in rows if sum((c*R[x] for x, c in d.items() if x in R), zero))
def winwords(M, w):
    """translation sum of a window operator in reduced words"""
    out = defaultdict(int)
    for (P, Q), c in M.items():
        occ = {i for i in range(w) if Q >> i & 1}
        emit({i for i in range(w) if P >> i & 1 and not Q >> i & 1},
             {i for i in range(w) if Q >> i & 1 and not P >> i & 1}, occ, set(range(w)) - occ, out, c)
    return {k: v for k, v in out.items() if v}
def wdiff(a, b, al=1):
    r = {k: a.get(k, 0) - al*b.get(k, 0) for k in set(a) | set(b) if k}
    return {k: v for k, v in r.items() if v}

# ---- arithmetic modulo a prime, used only for determinants and for tests
class Fp:
    p = 2147483579
    __slots__ = ('x',)
    def __init__(s, x): s.x = (x.x if isinstance(x, Fp) else x) % Fp.p
    @staticmethod
    def val(o): return o.x if isinstance(o, Fp) else o if isinstance(o, int) else None
    def __add__(s, o):
        o = Fp.val(o)
        return NotImplemented if o is None else Fp(s.x + o)
    __radd__ = __add__
    def __neg__(s): return Fp(-s.x)
    def __sub__(s, o):
        o = Fp.val(o)
        return NotImplemented if o is None else Fp(s.x - o)
    def __rsub__(s, o): return -s + o
    def __mul__(s, o):
        o = Fp.val(o)
        return NotImplemented if o is None else Fp(s.x*o)
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = Fp.val(o)
        return NotImplemented if o is None else Fp(s.x*pow(o, -1, Fp.p))
    def __rtruediv__(s, o): return Fp(o)/s
    def __pow__(s, k): return Fp(pow(s.x, k, Fp.p))
    def __bool__(s): return s.x != 0
    def __eq__(s, o): return s.x == Fp.val(o) % Fp.p
    def __hash__(s): return hash(s.x)
def invertible_mod(R, w, p):
    """is the matrix {(out,in): int} on (2w-3)-paths invertible mod p"""
    P = paths(2*w - 3)
    M = [[R.get((a, b), 0) % p for b in P] for a in P]
    for c in range(len(P)):
        i = next((i for i in range(c, len(P)) if M[i][c]), None)
        if i is None: return False
        M[c], M[i] = M[i], M[c]
        iv = pow(M[c][c], -1, p)
        for j in range(c+1, len(P)):
            if M[j][c]:
                f = M[j][c]*iv % p
                M[j] = [(x - f*y) % p for x, y in zip(M[j], M[c])]
    return True
# ---------------------------------------------------------------- claim 1, the list
from sympy import ring, field, QQ
from sympy.polys.groebnertools import groebner as _gb
VAR = V14 + COR
IX = {v: i for i, v in enumerate(VAR)}
def pm(p, q):
    r = {}
    for a, x in p.items():
        for b, y in q.items():
            m = tuple(sorted(a + b))
            r[m] = r.get(m, 0) + x*y
            if not r[m]: del r[m]
    return r
def pa(p, q, c=1):
    r = dict(p)
    for m, x in q.items():
        r[m] = r.get(m, 0) + c*x
        if not r[m]: del r[m]
    return r
def reshetikhin():
    """word equations of [Q2,Q3]=0, polynomials in the 14 couplings and the 5 corrections"""
    H5 = [(q, v) for v, w in SEED.items() for q in sorted({w, w[::-1], flip(w), flip(w)[::-1]})]
    # c and t have two placements in the five-site window, which gives their factor 2
    core = lambda w: (w.strip('.'), len(w) - len(w.lstrip('.')))
    Q3 = {}
    for w1, v1 in H5:
        c1, o1 = core(w1)
        for w2, v2 in H5:
            c2, o2 = core(w2)
            for d in (1, 2, 3, 4):
                out = defaultdict(int)
                mul(c1, o1, c2, o2 + d, out, 1)
                mul(c2, o2 + d, c1, o1, out, -1)
                for k, x in out.items():
                    if x: Q3[k] = pa(Q3.get(k, {}), {tuple(sorted((IX[v1], IX[v2]))): x})
    for v, w in CSEED.items():
        seen = set()
        for q, s in ((w, 1), (w[::-1], -1), (flip(w), -1), (flip(w)[::-1], 1)):
            q = core(q)[0]
            if q not in seen:
                seen.add(q)
                Q3[q] = pa(Q3.get(q, {}), {(IX[v],): s})
    H = {}
    for q, v in H5: H[core(q)[0]] = pa(H.get(core(q)[0], {}), {(IX[v],): 1})
    out = {}
    for w, p in Q3.items():
        for h, c in H.items():
            if not p: continue
            pr = pm(p, c)
            for k, x in comm(h, w).items(): out[k] = pa(out.get(k, {}), pr, x)
    return [p for p in out.values() if p]
def row_table(K, g):
    """the eleven rows, couplings in the field K. g maps parameter names to elements"""
    o = K.one
    a, b, c, d, e, x, y, v = (g[q] for q in 'a b c d e x y v'.split())
    R = {1: dict(a=a, b=b, c=c, d=d, e=e), 2: dict(x=o, a=a, b=b, c=c),
         3: dict(x=-o, y=2*o, w=-4*o, b=b, a=1/b - b),
         4: dict(y=o, w=-2*o, a=a, b=b, c=-(a+b)/2, d=-(a+b)), 5: dict(t=o, a=a, b=b),
         8: dict(r=o, a=a, b=b, c=b/2), 9: dict(r=o, y=y, b=2*y**2, a=-2*y**2 - 2),
         10: dict(u=o, t=-o/2, a=a, b=b)}
    X = 4/y - y
    R[6] = dict(t=o, y=y, x=X, a=-X**2/2 - 8*y/X, b=-2 + (20*y - y**3)/(2*X), c=2*y/X)
    R[11] = dict(u=o, r=o, s=-o, v=v, x=x, y=(v - 1/v)/2, w=1/v, t=(v**2 - 1)/4, c=o/2)
    R[11].update(a=-v**2 - 2*x*R[11]['y'] - 3, b=3 - x/v)
    return R
def solves(P, cp, zero):
    """is the row with couplings cp a solution for some correction. exact linear algebra in A..E"""
    piv = {}
    for p in P:
        d = {}
        for m, c in p.items():
            t, k = c, -1
            for i in m:
                if i >= 14: k = i
                else:
                    t = t*cp.get(VAR[i], 0)
                    if not t: break
            if t: d[k] = d.get(k, zero) + t
        d = {k: v for k, v in d.items() if v}
        while d:
            m = max(d)
            if m == -1: return False
            if m not in piv:
                f = d[m]
                piv[m] = {k: v/f for k, v in d.items()}
                break
            f = d[m]
            for k, v in piv[m].items():
                d[k] = d.get(k, zero) - f*v
                if not d[k]: del d[k]
    return True
def branch(P, zero, one, targets, inv=None, extra=()):
    """Groebner basis after setting couplings to 0 or 1. True if every target polynomial lies in the ideal"""
    order = (['i'] if inv else []) + [v for v in 'A B C D E e d c b a x s r u v w z y t'.split() if v not in zero and v != one]
    R, *g = ring(order, QQ, 'grevlex')
    G = dict(zip(order, g))
    G.update({v: R(0) for v in zero})
    G[one] = R(1)
    F = set()
    for p in P:
        f = R(0)
        for m, c in p.items():
            t = R(int(c))
            for i in m:
                t = t*G[VAR[i]]
                if not t: break
            f += t
        if f: F.add(f.monic())
    if inv: F.add(G['i']*G[inv] - 1)
    B = _gb(sorted(F, key=lambda f: (sum(f.LM), len(f), str(f.LM))), R)
    return all(not R(t).rem(B) for t in targets(G))
def replay(P, mode, recipe):
    """z=1. Repeats a recorded list of row operations over the rationals, True if the last polynomial is 1"""
    zi, r, s, t, u, v = (IX[q] for q in 'zrstuv')
    sub = {s: r} if mode == 'rs' else {}
    rows = []
    for p in P:
        q = {}
        for m, c in p.items():
            m = tuple(sorted(sub.get(i, i) for i in m if i != zi))
            q[m] = q.get(m, 0) + Fr(c)
            if not q[m]: del q[m]
        rows.append(q)
    S = lambda *a: tuple(sorted(a))
    mv = lambda p, i: {S(*m, i): c for m, c in p.items()}
    if mode == 'br':
        b = {S(r, t): Fr(2), S(s, t): Fr(-2), S(s, u): Fr(-1), S(v, v): Fr(-1), (): Fr(1)}
        rows += [b] + [mv(b, i) for i in range(14) if i != zi]
    key = lambda m: (-sum(2 if i >= 14 else 1 for i in m), m)
    pv, lst = {}, []
    for q in recipe[0]:
        d = dict(rows[q]) if isinstance(q, int) else mv(lst[q[0]], q[1])
        while d:
            l = min(d, key=key)
            if l not in pv: break
            f = d[l]
            for k, c in pv[l].items():
                x = d.get(k, 0) - f*c
                if x: d[k] = x
                else: d.pop(k, None)
        if not d: return False
        f = d[l]
        pv[l] = d = {k: c/f for k, c in d.items()}
        lst.append(d)
    return lst[-1] == {(): 1}
def in_span(P, target):
    """is the polynomial target in the rational row span of P"""
    piv = {}
    def red(d):
        d = dict(d)
        while d:
            m = max(d)
            if m not in piv: return m, d
            f = d[m]
            for k, c in piv[m].items():
                x = d.get(k, 0) - f*c
                if x: d[k] = x
                else: d.pop(k, None)
        return None, d
    for p in P:
        m, d = red({k: Fr(c) for k, c in p.items()})
        if d: piv[m] = {k: c/d[m] for k, c in d.items()}
    return not red({k: Fr(c) for k, c in target.items()})[1], len(piv)

def claim1():
    say('CLAIM 1 checks: the list')
    P = reshetikhin()
    check(1, '442 word equations', len(P) == 442)
    K, *g = field('a,b,c,d,e,x,y,v', QQ)
    R = row_table(K, dict(zip('abcdexyv', g)))
    for n in sorted(R): check(1, 'row %d solves all equations for free symbolic parameters' % n, solves(P, R[n], K.zero))
    for sg in (1, -1): check(1, 'row 7 solves all equations, sign %+d' % sg, solves(P, row7(sg), T4(0)))
    bad = dict(R[9]); bad['a'] = bad['a'] + 1
    check(1, 'negative control: row 9 with a shifted by 1 is rejected', not solves(P, bad, K.zero))
    bad = dict(R[11]); bad['c'] = K.one
    check(1, 'negative control: row 11 with c doubled is rejected', not solves(P, bad, K.zero))
    S = lambda *q: tuple(sorted(IX[i] for i in q))
    rel = {}
    for s, q in ((1, 'r'), (-1, 's')):
        for c, m in ((2, 'rt'), (-2, 'st'), (-1, 'su'), (-1, 'vv'), (1, 'zz')): rel = pa(rel, {S(q, *m): s*c})
    ok, rk = in_span(P, rel)
    check(1, '(r-s)(2(r-s)t-su-v^2+z^2) is in the row span, rank %d' % rk, ok and rk == 113)
    for m in ('rs', 'br'):
        check(1, 'z=1, branch %s: 1 is a rational combination' % m, replay(P, m, json.load(open(os.path.join(HERE, 'cert/zcert_%s.json' % m)))))
    z = 'z '
    B = lambda *a, **k: branch(P, a[0].split(), *a[1:], **k)
    G_ = lambda s: (lambda G: [eval(q, {}, G) for q in s.split(',')])
    # x is a coupling name, so the lambdas below see the ring generators by name
    check(1, 'z=0,u=1,v=0 gives row 10', B('z v', 'u', G_('x,y,w,r,s,c,d,e,2*t+1')))
    check(1, 'z=0,u=1,v!=0 gives row 11', B('z', 'u', G_('s+1,r-1,w*v-1,d,e,2*c-1,4*t-v**2+1,2*y-v+w,a+v**2+2*x*y+3,b-3+x*w'), inv='v'))
    check(1, 'z=u=0,r=1 gives rows 8 and 9', B('z u', 'r', G_('v,w,s,t,x,d,e,b-2*c-2*y**2,y*(b-2*y**2),y*(a+2*y**2+2)')))
    check(1, 'z=u=r=0,v=1 gives row 7', B('z u r', 'v', G_('y**2+y-1,4*t**2+y+1,x+1+y,w-1+y,s-2*t*y,a-2*t*y-4*t,b+2*t*y,e+2*t*y,d-4*t*y+2*t,c')))
    check(1, 'z=u=r=v=0,s=1 has no solution', B('z u r v', 's', lambda G: [1]))
    check(1, 'z=u=r=v=s=0,t=1 gives rows 5 and 6', B('z u r v s', 't', G_('w,d,y*(x*y+y**2-4),(x-y)*(x*y+y**2-4),(c*(x*y+y**2-4))**2,(e*(x*y+y**2-4))**2,y*(c*x-2*y),y*e,y*(2*a+x**2+8*c),y*(4*b+8-20*c+y**2*c)')))
    check(1, 'z=u=r=v=s=t=0,y=1 gives rows 3 and 4', B('z u r v s t', 'y', G_('(w+2)**2,e,(x*(2*x+1))**2,(d-2*c)**2,(x*c)**2,((2*x+1)*(a+b+d))**2,(x*(4*b*(a+b)-1))**2')))
    check(1, 'z=u=r=v=s=t=y=0,w=1 has no solution', B('z u r v s t y', 'w', lambda G: [1]))
    check(1, 'z=u=r=v=s=t=y=w=0,x=1 gives row 2', B('z u r v s t y w', 'x', G_('d,e')))

# ---------------------------------------------------------------- claim 2, rows 4, 5, 8, 9, 10
def ops_table(D):
    """closed Lax operators. D is the free parameter (y for row 9)"""
    def E4(u):
        g = 1 + D*u + u*u; k = 1/(1 + D*u)
        return {'00010>01000': u*u/g, '01010>01000': u, '01010>00010': u, '01000>01010': u, '00010>01010': u,
                '10010>10010': 1/g, '01010>01010': g, '10001>10001': (1 + u*u)*g*k*k, '10101>10001': -u*(1 + g)*k*k,
                '10001>10101': -u*(1 + g)*k*k, '10101>10101': (g*g + u*u)*k*k/g}
    def E5(u):
        g = 1/(1 - D*u + u*u)
        return {'0100>0010': u, '0010>0100': u*g, '0101>0101': g}
    def E8(u):
        g = 1/(1 - D*u + u*u)
        return {'01000>00010': u, '00010>01000': u*g, '10010>10010': g, '01010>01010': g}
    def E9m(v):
        c = 1 + D*D; k = 1/(1 + c*v)
        return {'01000>00010': v, '00100>00100': k, '01010>00010': D*v*k, '01000>01010': D*v*k,
                '01010>01010': (1 + D*D*v)*k*k, '10101>10101': 1 + c*v}
    def E9p(v):
        k = 1/(1 + D*D*v)
        return {'00010>01000': v, '01010>01000': D*v*(1 - v)*k, '00010>01010': D*v*(1 - v)*k, '00100>00100': (1 - v)*k,
                '01010>01010': (1 - v)*(1 - v)*k, '10101>10101': (1 + D*D*v)/(1 - v)}
    def E10(u):
        return {'00100>01000': u, '01000>00100': u, '00010>00100': u, '00100>00010': u, '10010>10100': -u,
                '10100>10010': -u, '00101>01001': -u, '01001>00101': -u, '01000>00010': u*u}
    return {'4': (E4, 5), '5': (E5, 4), '8': (E8, 5), '9-': (E9m, 5), '9+': (E9p, 5), '10': (E10, 5)}
class Jet:
    """truncated power series in the spectral parameter with coefficients in any field"""
    M = 2
    __slots__ = ('c',)
    def __init__(s, c): s.c = list(c)
    @staticmethod
    def up(o):
        if isinstance(o, Jet): return o
        return Jet([o] + [o*0]*(Jet.M - 1))
    def __add__(s, o): return Jet([a + b for a, b in zip(s.c, Jet.up(o).c)])
    __radd__ = __add__
    def __neg__(s): return Jet([-a for a in s.c])
    def __sub__(s, o): return s + (-Jet.up(o))
    def __rsub__(s, o): return -s + o
    def __mul__(s, o):
        o = Jet.up(o)
        return Jet([sum((s.c[i]*o.c[n-i] for i in range(1, n+1)), s.c[0]*o.c[n]) for n in range(Jet.M)])
    __rmul__ = __mul__
    def inv(s):
        r = [1/s.c[0]]
        for n in range(1, Jet.M): r.append(-sum((s.c[i]*r[n-i] for i in range(2, n+1)), s.c[1]*r[n-1])*r[0])
        return Jet(r)
    def __truediv__(s, o): return Jet([a/o for a in s.c]) if isinstance(o, int) else s*Jet.up(o).inv()
    def __rtruediv__(s, o): return s.inv()*o
    def __pow__(s, k):
        r = Jet.up(s.c[0]*0 + 1)
        for _ in range(k): r = r*s
        return r
    def __bool__(s): return any(bool(a) for a in s.c)
def jet_words(L, w, unit=1):
    """checks that the constant term is unit times the identity and returns the linear term in reduced words"""
    for (P, Q), v in L.items():
        if v.c[0] != (unit if P == Q else 0): return None
    return winwords({k: v.c[1]/unit for k, v in L.items() if v.c[1]}, w)
def telescope(L, w, q, one):
    """is there F on sites 0..w with fixed end sites and F_{+1} L - L F = [sum q, L]. q(i,s) is the density at site i.
    L acts on sites 0..w-1 of the interval -1..w+1 (positions 1..w of w+3 sites, F on w+1 sites)"""
    n = w + 1
    tot = n + 1
    e = lambda s: (s & 1, s >> (n-1))
    byin, fo = defaultdict(list), defaultdict(list)
    for (P, Q), v in L.items(): byin[Q].append((P, v))
    for x in paths(n):
        for y in paths(n):
            if e(x) == e(y): fo[y].append(x)
    def app(X):
        for P, v in byin[(X >> 1) & ((1 << w) - 1)]:
            Y = (X & ~(((1 << w) - 1) << 1)) | (P << 1)
            if not Y & (Y >> 1): yield Y, v
    qt = lambda s: sum(q(lambda j: (s >> j) & 1 if 0 <= j < tot else 0, i) for i in range(tot))
    low, eq = (1 << n) - 1, defaultdict(dict)
    def add(k, v, c): eq[k][v] = eq[k][v] + c if v in eq[k] else c
    for X in paths(tot):
        for Y, v in app(X):
            for a in fo[Y >> 1]:
                Z = (a << 1) | (Y & 1)
                if not Z & (Z >> 1): add((Z, X), (a, Y >> 1), v)
            c = qt(Y) - qt(X)
            if c: add((Y, X), 'inhom', -c*v)
        for a in fo[X & low]:
            Y = (X & ~low) | a
            if Y & (Y >> 1): continue
            for Z, v in app(Y): add((Z, X), (a, X & low), -v)
    rows = [d for d in ({x: c for x, c in d.items() if c} for d in eq.values()) if d]
    F = solve(rows, 'inhom', one)
    return F is not None and residual(rows, F, one*0) == 0
def claim2():
    say('CLAIM 2 checks: rows 4, 5, 8, 9, 10')
    K, u, v, D = field('u,v,D', QQ)
    T = ops_table(D)
    one = K.one
    for a, b in (('4', '4'), ('5', '5'), ('8', '8'), ('9-', '9-'), ('9+', '9+'), ('9+', '9-'), ('10', '10')):
        f, w = T[a]
        h, _ = T[b]
        Lu, Lv = table(f(u), w, one), table(h(v), w, one)
        rows = gll(Lam(Lu, Lv, w), Lam(Lv, Lu, w), w)
        R = solve(rows, (0, 0), one)
        ok = R is not None and residual(rows, R, K.zero) == 0
        ok = ok and invertible_mod({k: evalmod(x, (11, 29, 5)) for k, x in R.items() if x}, w, Fp.p)
        check(2, 'row %s with row %s: exact invertible intertwiner, %d equations' % (a, b, len(rows)), ok)
    Jet.M = 2
    eps = Jet([K.zero, one])
    J = {n: jet_words(table(f(eps), w, Jet.up(one)), w) for n, (f, w) in T.items()}
    H = lambda **k: Hwords({q: K(x) for q, x in k.items()})
    check(2, 'density row 5: H5 with b=2D up to the number of down spins', wdiff(J['5'], H(t=one, b=2*D), K(1)/2) == {})
    check(2, 'density row 8: H8 with b=D', wdiff(J['8'], H(r=one, b=D, c=D/2)) == {})
    check(2, 'density row 4: H4 with a=0, b=D', wdiff(J['4'], H(y=one, w=-2*one, b=D, c=-D/2, d=-D)) == {})
    check(2, 'density row 10: -2 H10 with a=b=0', wdiff(J['10'], H(u=one, t=-one/2), -2*one) == {})
    s9 = {k: J['9-'].get(k, 0) + J['9+'].get(k, 0) for k in set(J['9-']) | set(J['9+'])}
    check(2, 'density row 9: sum of the two chiral densities is H9', wdiff(s9, H(r=one, y=D, b=2*D**2, a=-2*D**2 - 2)) == {})
    check(2, 'negative control: row 9 with b shifted by 1 differs', wdiff(s9, H(r=one, y=D, b=2*D**2 + 1, a=-2*D**2 - 2)) != {})
    cnt = lambda L: all(bin(P).count('1') == bin(Q).count('1') for P, Q in L)
    for n in ('5', '8', '10'): check(2, 'row %s: every window conserves the number of down spins' % n, cnt(table(T[n][0](u), T[n][1], one)))
    N2 = lambda n, i: n(i)*n(i+2)
    check(2, 'row 10: sum n_i n_{i+2} is conserved for every length', telescope(table(T['10'][0](u), 5, one), 5, N2, one))
    check(2, 'row 4: sum (n_i - n_i n_{i+2}) is conserved for every length', telescope(table(T['4'][0](u), 5, one), 5, lambda n, i: n(i) - n(i)*n(i+2), one))
    check(2, 'negative control: sum n_i n_{i+2} is not conserved in row 4', not telescope(table(T['4'][0](u), 5, one), 5, N2, one))
    bad = dict(T['8'][0](u)); bad['10010>10010'] = one; bv = dict(T['8'][0](v)); bv['10010>10010'] = one
    A, B = table(bad, 5, one), table(bv, 5, one)
    check(2, 'negative control: a changed entry in row 8 has no intertwiner', solve(gll(Lam(A, B, 5), Lam(B, A, 5), 5), (0, 0), one) is None)
def evalmod(x, pt):
    """value of a rational function at an integer point modulo Fp.p"""
    p = Fp.p
    def ev(f):
        s = 0
        for m, c in f.terms():
            t = int(c.numerator) * pow(int(c.denominator), -1, p) % p
            for e, a in zip(m, pt): t = t*pow(a, e, p) % p
            s += t
        return s % p
    return ev(x.numer) * pow(ev(x.denom), -1, p) % p
# ---------------------------------------------------------------- claim 3, row 7 over Q(theta), theta^4 = theta^2 + 1
class T4:
    """c0 + c1 th + c2 th^2 + c3 th^3 with th = sqrt((1+sqrt5)/2)"""
    __slots__ = ('c',)
    def __init__(s, *c): s.c = tuple(c) + (0,)*(4 - len(c))
    @staticmethod
    def up(o): return o if isinstance(o, T4) else T4(o)
    def __add__(s, o):
        if isinstance(o, Jet): return NotImplemented
        o = T4.up(o)
        return T4(*(a + b for a, b in zip(s.c, o.c)))
    __radd__ = __add__
    def __neg__(s): return T4(*(-a for a in s.c))
    def __sub__(s, o): return NotImplemented if isinstance(o, Jet) else s + (-T4.up(o))
    def __rsub__(s, o): return -s + o
    def __mul__(s, o):
        if isinstance(o, (int, Fr)): return T4(*(a*o for a in s.c))
        if not isinstance(o, T4): return NotImplemented
        a, b, c, d = s.c
        e, f, g, h = o.c
        r4, r5, r6 = b*h + c*g + d*f, c*h + d*g, d*h
        # th^4 = th^2+1, th^5 = th^3+th, th^6 = 2 th^2+1
        return T4(a*e + r4 + r6, a*f + b*e + r5, a*g + b*f + c*e + r4 + 2*r6, a*h + b*g + c*f + d*e + r5)
    __rmul__ = __mul__
    def inv(s):
        rows = [(s*T4(*[int(i == j) for i in range(4)])).c for j in range(4)]
        M = [[Fr(rows[j][i]) for j in range(4)] + [Fr(int(i == 0))] for i in range(4)]
        for c in range(4):
            i = next(i for i in range(c, 4) if M[i][c])
            M[c], M[i] = M[i], M[c]
            q = M[c][c]
            M[c] = [x/q for x in M[c]]
            for j in range(4):
                if j != c and M[j][c]:
                    f = M[j][c]
                    M[j] = [x - f*y for x, y in zip(M[j], M[c])]
        return T4(*(M[i][4] for i in range(4)))
    def __truediv__(s, o): return NotImplemented if isinstance(o, Jet) else s*T4.up(o).inv()
    def __rtruediv__(s, o): return s.inv()*o
    def __eq__(s, o): return s.c == T4.up(o).c
    def __hash__(s): return hash(s.c)
    def __bool__(s): return any(s.c)
    def __pow__(s, k):
        r = T4(1)
        for _ in range(k): r = r*s
        return r
    def __repr__(s): return '(' + ','.join(map(str, s.c)) + ')'
th = T4(0, 1)
ph = th*th
iph = ph - 1
ith = th*iph
kap = iph**3
hf = Fr(1, 2)
def row7(sg):
    y = -ph
    t = ith*hf*sg
    x = -1 - y
    return dict(v=T4(1), y=y, t=t, x=x, w=1 - y, s=2*t*y, a=2*t*y + 4*t, b=-2*t*y, e=-2*t*y, d=4*t*y - 2*t)
def mm(X, Y):
    r, by = {}, defaultdict(list)
    for (k, l), y in Y.items(): by[k].append((l, y))
    for (i, j), x in X.items():
        for l, y in by[j]: r[i, l] = r[i, l] + x*y if (i, l) in r else x*y
    return {k: v for k, v in r.items() if v}
def minv(M):
    n = len(M)
    A = [list(M[i]) + [T4(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        i = next(i for i in range(c, n) if A[i][c])
        A[c], A[i] = A[i], A[c]
        q = A[c][c].inv()
        A[c] = [x*q for x in A[c]]
        for j in range(n):
            if j != c and A[j][c]:
                f = A[j][c]
                A[j] = [x - f*y for x, y in zip(A[j], A[c])]
    return [r[n:] for r in A]
S5 = paths(5)
def TL(i):
    """Temperley-Lieb generator at interior site i of a five-site window, loop value phi"""
    M = {}
    w = lambda x: ith if x else T4(1)
    for s in S5:
        a, b, c = [(s >> (i + q)) & 1 for q in (-1, 0, 1)]
        if a != c: continue
        if a: M[s, s] = ph
        else:
            M[s, s] = w(b)*w(b)
            M[s ^ (1 << i), s] = w(b)*w(1 - b)
    return M
_BASIS = None
def Lp(z):
    """polynomial Lax operator of row 7 in the gauge (-1)^N. z is an element of Q(theta), an integer or a series"""
    global _BASIS
    s5 = 2*ph - 1
    if _BASIS is None:
        e1, e2, e3 = TL(1), TL(2), TL(3)
        W = lambda *a: a[0] if len(a) == 1 else mm(a[0], W(*a[1:]))
        W13 = [{(s, s): T4(1) for s in S5}, e1, e2, e3, W(e1, e2), W(e2, e1), W(e2, e3), W(e3, e2), W(e1, e3), W(e1, e2, e3),
               W(e3, e2, e1), W(e2, e1, e3), W(e1, e3, e2)]
        t1 = [bits('10001'), bits('10101')]
        tt = [bits('10000'), bits('10100'), bits('10010')]
        rows = [[w.get((x, y), T4(0)) for x in t1 for y in t1] + [w.get((x, y), T4(0)) for x in tt for y in tt] for w in W13]
        _BASIS = W13, minv([list(r) for r in zip(*rows)])
    W13, Binv = _BASIS
    k, zk, o = kap, z - kap, 0*z
    Q = z*z - k*k
    P = [[o, 2*iph*(z + 1)*zk], [z + k, o]]
    T = [[th**3*Q, -2*th*iph*iph*(z + 1)*zk, Q], [th*ph*ph*hf*Q, o, o], [-2*th*iph*zk, 2*th*iph*(z + 1)*zk, Q]]
    U1 = [[T4(-1), th], [th, T4(1)]]
    U2 = [[(3 - s5)*th*hf, T4(1), (1 - s5)*th*hf], [(1 - s5)*hf, -(1 - s5)*th*hf, T4(1)], [T4(1), T4(0), T4(1)]]
    pr = lambda X, Y: [sum((a*b for a, b in zip(r, c)), o) for r in X for c in zip(*Y)]
    f = pr(U1, P) + pr(U2, T)
    r = {}
    for j, w in enumerate(W13):
        c = sum((f[i]*Binv[j][i] for i in range(13)), o)
        for a, v in w.items(): r[a] = r[a] + c*v if a in r else c*v
    return {k: v for k, v in r.items() if v}
def ints(L):
    """clear denominators of a dict of T4 elements"""
    from math import lcm
    D = 1
    for v in L.values():
        for x in v.c: D = lcm(D, Fr(x).denominator)
    return {k: T4(*(int(x*D) for x in v.c)) for k, v in L.items()}, D
def gauge7():
    """series of the gauge fixed operator G_{2345} L(1+e) G_{1234}^{-1} / c. Returns None if L(1) is not c times a pure gauge"""
    P4 = paths(4)
    e = lambda s: (s & 1, s >> 3)
    V4 = [(x, y) for x in P4 for y in P4 if e(x) == e(y)]
    up = lambda G: {((x << 1) | f, (y << 1) | f): g for (x, y), g in G.items() for f in (0, 1) if not (f and x & 1)}
    lo = lambda G: {(x | (f << 4), y | (f << 4)): g for (x, y), g in G.items() for f in (0, 1) if not (f and x >> 3)}
    L = Lp(Jet([T4(1), T4(1)] + [T4(0)]*(Jet.M - 2)))
    L0 = {k: v.c[0] for k, v in L.items() if v.c[0]}
    c = ph*ph*(1 - kap*kap)
    eq = defaultdict(dict)
    for v in V4:
        for (i, k), _ in up({v: 1}).items():
            for (k2, j), x in L0.items():
                if k2 == k: eq[i, j][v] = eq[i, j].get(v, 0) + x
        for ij in lo({v: 1}): eq[ij][v] = eq[ij].get(v, 0) - c
    rows = [d for d in ({a: b for a, b in d.items() if b} for d in eq.values()) if d]
    G = solve(rows, (0, 0), T4(1))
    if G is None or residual(rows, G, T4(0)): return None
    Mi = minv([[G.get((x, y), T4(0)) for y in P4] for x in P4])
    Gi = {(x, y): Mi[i][j] for i, x in enumerate(P4) for j, y in enumerate(P4) if Mi[i][j]}
    ic = c.inv()
    jm = lambda M: {k: Jet.up(v) for k, v in M.items() if v}
    return {k: v*ic for k, v in mm(mm(jm(up(G)), {k: Jet.up(v) for k, v in L.items()}), jm(lo(Gi))).items()}
H7sign = lambda sg: {k: v*(1 if len(set(k) & set('+-')) and (k.count('+') + k.count('-')) % 2 == 0 else -1) if set(k) & set('+-') else v
                     for k, v in Hwords(row7(sg)).items()}
def claim3():
    say('CLAIM 3 checks: row 7')
    cert = json.load(open(os.path.join(HERE, 'cert/R7.json')))
    Rz = {(o, i): [(a, b, T4(*(6//den*c for c in (c0, c1, c2, c3)))) for a, b, c0, c1, c2, c3, den in m] for o, i, m in cert}
    e = lambda s: (s & 1, s >> 6)
    P7 = set(paths(7))
    check(3, 'certificate format, %d entries, degree at most 4 in z and 5 in y, end sites fixed' % len(Rz),
          all(o in P7 and i in P7 and e(o) == e(i) for o, i in Rz) and max(a for m in Rz.values() for a, b, c in m) == 4 and max(b for m in Rz.values() for a, b, c in m) == 5)
    zs, ys = range(2, 9), range(2, 10)
    # L is polynomial of degree 2. One common denominator is cleared for all arguments
    from math import lcm
    raw = {z: Lp(T4(z)) for z in range(2, 10)}
    D = 1
    for L in raw.values(): D = lcm(D, ints(L)[1])
    L = {z: {k: T4(*(int(x*D) for x in v.c)) for k, v in M.items()} for z, M in raw.items()}
    bad = nrow = 0
    def Rat(z, y):
        return {k: sum((c*(z**a*y**b) for a, b, c in m), T4(0)) for k, m in Rz.items()}
    for z in zs:
        for y in ys:
            rows = gll(Lam(L[z], L[y], 5), Lam(L[y], L[z], 5), 5)
            bad += residual(rows, Rat(z, y), T4(0))
            nrow += len(rows)
    check(3, 'row 7 intertwiner on a 7 x 8 grid of integers, exact in Z[theta], %d equations' % nrow, bad == 0)
    # degree of L in z: second differences of third order vanish
    keys = set().union(*L.values())
    g = lambda z, k: L[z].get(k, T4(0))
    check(3, 'L is quadratic in z on the points used', all(g(z+3, k) - 3*g(z+2, k) + 3*g(z+1, k) - g(z, k) == 0 for k in keys for z in range(2, 7)))
    pr = next(p for p in range(10**9 + 7, 10**9 + 10**6) if all(p % q for q in range(2, 200)) and pow(2, p-1, p) == 1 and p % 4 == 3 and root_theta(p))
    r = root_theta(pr)
    R = {k: sum(c*pow(r, i, pr) for i, c in enumerate(v.c)) % pr for k, v in Rat(2, 3).items()}
    check(3, 'R(2,3) is invertible (determinant nonzero modulo a prime ideal)', invertible_mod(R, 5, pr))
    Rb = Rat(3, 5); k0 = next(iter(Rb)); Rb[k0] = Rb[k0] + 1
    check(3, 'negative control: a changed certificate entry fails', residual(gll(Lam(L[3], L[5], 5), Lam(L[5], L[3], 5), 5), Rb, T4(0)) > 0)
    Jet.M = 2
    G = gauge7()
    h = jet_words(G, 5, 1) if G else None
    check(3, 'regular point z=1: a gauge brings L(1) to the identity', h is not None)
    al = ith*hf
    check(3, 'density: the first charge is H7/(2 theta), t=+1/(2 theta), after the sign gauge', h is not None and wdiff(h, H7sign(1), al) == {})
    check(3, 'negative control: t=-1/(2 theta) is not this density', wdiff(h, H7sign(-1), al) != {})
    m = {k: -v for k, v in Hwords(row7(-1)).items()}
    check(3, 'H7(-t) = -(sign gauge of H7(t))', wdiff(H7sign(1), m) == {})
def root_theta(p):
    """a root of x^4=x^2+1 modulo p, p = 3 mod 4, or None"""
    sq = lambda a: (lambda r: r if r*r % p == a % p else None)(pow(a % p, (p+1)//4, p))
    s = sq(5)
    if s is None: return None
    for q in (s, -s):
        r = sq((1 + q)*pow(2, -1, p) % p)
        if r: return r
    return None

# ---------------------------------------------------------------- claim 4, golden line, rows 3, 6, 11
class Quad:
    """x + y*w over a base ring, w^2 = p*w + q with r=(p,q)"""
    __slots__ = ('x', 'y', 'r')
    def __init__(s, x, y, r): s.x, s.y, s.r = x, y, r
    def lift(s, o):
        if isinstance(o, Quad) and o.r is s.r: return o
        z = s.x*0
        return Quad(z + o, z, s.r)
    def __add__(s, o):
        o = s.lift(o)
        return Quad(s.x + o.x, s.y + o.y, s.r)
    __radd__ = __add__
    def __neg__(s): return Quad(-s.x, -s.y, s.r)
    def __sub__(s, o): return s + (-s.lift(o))
    def __rsub__(s, o): return -s + o
    def __mul__(s, o):
        o = s.lift(o)
        t = s.y*o.y
        return Quad(s.x*o.x + t*s.r[1], s.x*o.y + s.y*o.x + t*s.r[0], s.r)
    __rmul__ = __mul__
    def inv(s):
        P, q = s.r
        n = s.x*s.x + s.x*s.y*P - s.y*s.y*q
        i = n.inv() if isinstance(n, Quad) else 1/n
        return Quad((s.x + s.y*P)*i, -s.y*i, s.r)
    def __truediv__(s, o): return s*s.lift(o).inv()
    def __rtruediv__(s, o): return s.inv()*o
    def __bool__(s): return bool(s.x) or bool(s.y)
def golden(u, w, b): return {'000>010': u, '010>000': w, '001>001': u/w, '101>101': 1 + u/b}
def golden_jet(b):
    """series of the golden Lax operator at u=0, w = u*s with s=1+..."""
    a, one, zero = 1/b - b, b/b, b*0
    M = Jet.M
    s = [one] + [zero]*(M-1)
    for _ in range(M):
        S = Jet(s); q = (S*S).c
        s = [(one if n == 0 else zero) - (a*s[n-1] if n else 0) + (q[n-2] if n > 1 else 0) + (q[n-3]/b if n > 2 else 0) for n in range(M)]
    u = Jet([zero, one] + [zero]*(M-2)); w = Jet([zero] + s[:M-1])
    return {'000>010': u, '010>000': w, '001>001': 1/Jet(s), '101>101': 1 + u/b}
def seg_log(L, w, js, n, one):
    """log of the ordered product of the windows starting at sites js of an n-site interval, series up to order Jet.M-1"""
    zero = one*0
    def lifted(j):
        r = {}
        for X in paths(n):
            for (P, Q), x in L.items():
                if (X >> j) & ((1 << w) - 1) == Q:
                    Y = (X & ~(((1 << w) - 1) << j)) | (P << j)
                    if not Y & (Y >> 1): r[Y, X] = x
        return r
    I = {(q, q): Jet.up(one) for q in paths(n)}
    T = I
    for j in js: T = mm(lifted(j), T)
    X = dict(T)
    for k in I: X[k] = X[k] - one if k in X else -I[k]
    X = {k: v for k, v in X.items() if v}
    P, r = X, {}
    for k in range(1, Jet.M):
        for a, v in P.items():
            v = v*(one*(-1)**(k-1)/k)
            r[a] = r[a] + v if a in r else v
        P = mm(P, X) if k < Jet.M - 1 else P
    return {k: v for k, v in r.items() if v}
def charges(L, w, one):
    """[None,Q1,..] in reduced words, from windows fitting in an interval of M-1 overlapping steps"""
    m = Jet.M - 1
    n = w + (m-1)*(w-2)
    A, B = seg_log(L, w, range(0, n-w+1), n, one), seg_log(L, w, range(1, n-w+1), n, one)
    D = dict(A)
    for k, v in B.items(): D[k] = D[k] - v if k in D else -v
    return [None] + [winwords({k: v.c[q] for k, v in D.items() if v.c[q]}, n) for q in range(1, m+1)]
def tab6(z, u):
    """row 6 operator of issue 7878, entries (A,B) mean A+B*s with s^2 = disc6"""
    q = u**2*z**6-4*u**2*z**4-u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+2*z**2-1
    A4 = -2*u**3*z**6+8*u**3*z**4+2*u**3*z**2+u**2*z**10-5*u**2*z**8+6*u**2*z**6-4*u**2*z**4+5*u**2*z**2+u**2+2*u*z**8-7*u*z**6+5*u*z**4-u*z**2+u+z**6-2*z**4+z**2
    A8 = u**2*z**10-6*u**2*z**8+6*u**2*z**6+6*u**2*z**4+u**2*z**2+2*u*z**8-8*u*z**6+3*u*z**4+2*u*z**2+u+z**6-2*z**4+z**2
    A9 = -4*u**2*z**8+14*u**2*z**6-2*u**2*z**2+u*z**10-3*u*z**8-6*u*z**6+8*u*z**4+u*z**2-u+z**8-z**6-z**4+z**2
    f1 = u*z**6-3*u*z**4-u*z**2+u+z**4-z**2
    f2, g, o, y, Y = f1 - 2*u, 2*u*z**2-z**2+1, 0*z, z**2-1, z**4-1
    return {'0000>0000': (1+u*(y-2*z**2/y), o), '0010>0000': (z*u, o), '0100>0010': (u, o),
            '0000>0010': ((-y*f1)/(2*z*q), z*y**2/(2*q)), '0000>0100': (-g*f2/(2*z*Y), -z*y**2/(2*Y)),
            '0010>0100': (g*f2/(2*Y), z**2*y**2/(2*Y)),
            '0100>0000': (-(2*u**2*z**8-8*u**2*z**6-2*u**2*z**4-u*z**8+6*u*z**6-4*u*z**4-u-z**6+2*z**4-z**2)/(2*z*Y), -z*y**2/(2*Y)),
            '0100>0100': (g*(u*z**6-4*u*z**4-u*z**2+z**4-2*z**2-1)*f1/(2*z**2*y**2*(z**2+1)), (u*z**8-3*u*z**6-u*z**4-u*z**2+z**6-z**4+z**2-1)/(2*Y)),
            '0001>0001': (-(u*z**4-4*u*z**2+u+z**2-2)/2, -z**2*y/(2*g)), '0001>0101': (A4/(2*z*q), -z*y*(u*z**4-2*u*z**2-u+z**2-1)/(2*q)),
            '0101>0001': (A8/(2*z*Y), z*y**2*(u*z**2+1)/(2*(z**2+1)*g)), '0101>0101': (A9/(2*z**2*y**2), -y/2)}
def disc6(z, u):
    return (2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)*(2*u**2*z**6-8*u**2*z**4-2*u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+z**2)/(z**4*(z**2-1)**3)
def jet_sqrt(d):
    """square root with constant term 1"""
    s = [d.c[0]]
    for n in range(1, Jet.M): s.append((d.c[n] - sum((s[i]*s[n-i] for i in range(1, n)), d.c[n]*0))/2)
    return Jet(s)
def row6_jet(z):
    u = Jet([z*0, z/z] + [z*0]*(Jet.M - 2))
    zj = Jet.up(z)
    s = jet_sqrt(disc6(zj, u))
    return {k: A + B*s for k, (A, B) in tab6(zj, u).items()}
def claim4():
    say('CLAIM 4 checks: golden line and rows 3, 6, 11')
    K, b, u, v = field('b,u,v', QQ)
    a = 1/b - b
    cv = lambda t: ((1 + a*t)/(t*(1 + t/b)), -1/(1 + t/b))     # w^2 = P w + Q on the curve t - w - a t w + t w^2 + t^2 w^2/b = 0
    r1, r2 = cv(u), cv(v)
    E1 = lambda x: Quad(x, K.zero, r1)
    z1, r22 = E1(K.zero), (E1(r2[0]), E1(r2[1]))
    up = lambda x: Quad(E1(x), z1, r22)
    one, U, W1, V, W2, bb = up(K.one), up(u), Quad(Quad(K.zero, K.one, r1), z1, r22), up(v), Quad(z1, E1(K.one), r22), up(b)
    cur = lambda t, w: t - w - up(a)*t*w + t*w*w + t*t*w*w/bb
    check(4, 'golden curve holds in the function field', not cur(U, W1) and not cur(V, W2))
    A, B = table(golden(U, W1, bb), 3, one), table(golden(V, W2, bb), 3, one)
    rows = gll(Lam(A, B, 3), Lam(B, A, 3), 3)
    R = solve(rows, (0, 0), one)
    check(4, 'golden line: exact intertwiner on the curve for all b, %d equations' % len(rows), R is not None and residual(rows, R, one*0) == 0)
    P3 = paths(3)
    M = [[R.get((x, y), one*0) for y in P3] for x in P3]
    det = one
    for c in range(len(P3)):
        i = next((i for i in range(c, len(P3)) if M[i][c]), None)
        if i is None: det = one*0; break
        M[c], M[i] = M[i], M[c]
        for j in range(c+1, len(P3)):
            if M[j][c]:
                f = M[j][c]/M[c][c]
                M[j] = [x - f*y for x, y in zip(M[j], M[c])]
    check(4, 'golden intertwiner is invertible in the function field', bool(det))
    # charges of the golden line, exact in the parameter v of row 11, b=-1/v
    K2, v_, x_ = field('v,x', QQ)
    Jet.M = 4
    Q = charges(table(golden_jet(-1/v_), 3, Jet.up(K2.one)), 3, K2.one)
    H2 = Hwords(dict(x=K2.one, a=1/(-1/v_) + 1/v_, b=-1/v_))
    check(4, 'golden line: first charge is the row 2 Hamiltonian with ab+b^2=1', wdiff(Q[1], H2) == {})
    H11 = Hwords(row_table(K2, dict(a=v_, b=v_, c=v_, d=v_, e=v_, x=x_, y=v_, v=v_))[11])
    sol = lincomb(H11, Q[1:4], K2)
    check(4, 'row 11 is an exact combination of the first three golden charges, coefficients %s' % ([str(q) for q in sol] if sol else None), sol is not None)
    bad = dict(H11); bad['n'] = bad['n'] + 1
    check(4, 'negative control: row 11 with a shifted by 1 is not a combination', lincomb(bad, Q[1:4], K2) is None)
    ok = all(-(-1)**(l + r) == -1 + 2*(l + r) - 4*l*r for l in (0, 1) for r in (0, 1))
    check(4, 'row 3: conjugation by the sign of sum n_i + n_i n_{i+2} multiplies a flip by -1+2(l+r)-4lr', ok)
    K3, z = field('z', QQ)
    Jet.M = 2
    h = jet_words(table(row6_jet(z), 4, Jet.up(K3.one)), 4)
    y = -2*z; X = 4/y - y
    H6 = Hwords(dict(t=K3.one, y=y, x=X, a=-X**2/2 - 8*y/X, b=-2 + (20*y - y**3)/(2*X), c=2*y/X))
    check(4, 'row 6: the operator of issue 7878 at z=-y/2 has first charge H6/2', h is not None and wdiff(h, H6, K3(1)/2) == {})
    rng, done, bad = random.Random(5), 0, 0
    while done < 3:
        zz, u1, u2 = (Fp(rng.randrange(2, Fp.p)) for _ in range(3))
        ss = [Fp(pow(disc6(zz, q).x, (Fp.p + 1)//4, Fp.p)) for q in (u1, u2)]
        if any(s*s != disc6(zz, q) for s, q in zip(ss, (u1, u2))): continue
        A, B = (table({k: x + y*s for k, (x, y) in tab6(zz, q).items()}, 4, Fp(1)) for s, q in zip(ss, (u1, u2)))
        rows = gll(Lam(A, B, 4), Lam(B, A, 4), 4)
        R = solve(rows, (0, 0), Fp(1))
        if R is None or residual(rows, R, Fp(0)) or not invertible_mod({k: x.x for k, x in R.items()}, 4, Fp.p): bad += 1
        done += 1
    check(4, 'row 6: intertwiner exists and is invertible at 3 random points modulo a prime (a test, the proof is cited)', bad == 0)
def lincomb(T, B, K):
    """coefficients c with T = sum c_i B_i up to a constant, or None"""
    piv, keys = [], sorted(set(T) | set().union(*B))
    rows = [[b.get(k, K.zero) for b in B] + [T.get(k, K.zero)] for k in keys if k]
    n = len(B)
    for c in range(n):
        i = next((i for i in range(c, len(rows)) if rows[i][c]), None)
        if i is None: return None
        rows[c], rows[i] = rows[i], rows[c]
        q = rows[c][c]
        rows[c] = [x/q for x in rows[c]]
        for j in range(len(rows)):
            if j != c and rows[j][c]:
                f = rows[j][c]
                rows[j] = [x - f*y for x, y in zip(rows[j], rows[c])]
    return None if any(r[n] for r in rows[n:]) else [r[n] for r in rows[:n]]
ZEROS = [False]
# ---------------------------------------------------------------- claim 5, line by line test of section 6 of proof.md at long ranges
def valid_word(w):
    if not w or w[0] not in 'np' or w[-1] not in 'np': return False
    n = len(w)
    for i, c in enumerate(w):
        l, r = (w[i-1] if i else '.'), (w[i+1] if i < n-1 else '.')
        if c in '+-':
            if l in 'n.' or r in 'n.' or l == c or r == c: return False
        elif (c == 'p') != (l in '+-' or r in '+-'): return False
        if c == 'n' and (l == 'n' or r == 'n'): return False
    return True
def equation(H, W, k):
    """all words w of length at most k with a nonzero coefficient of W in [H,w], found by local changes of W"""
    pad, P = 6, '.'*6 + W + '.'*6
    out = defaultdict(Fr)
    cand = defaultdict(set)
    for h, c in H:
        ch = any(x in '+-' for x in h)
        for o in range(1, len(P) - len(h)):
            if not ch:
                pos = [o + i for i, x in enumerate(h) if x == 'n']
                opts = [('n', '.', P[q]) if P[q] in 'n.' else (P[q],) for q in pos]
            else:
                pos, opts = list(range(o, o + len(h))), ['n.p+-']*len(h)
            for t in itertools.product(*opts):
                w = list(P)
                for q, x in zip(pos, t): w[q] = x
                w = ''.join(w).strip('.')
                if len(w) <= k and valid_word(w): cand[h].add(w)
    for h, c in H:
        for w in cand[h]:
            x = comm(h, w).get(W, 0)
            if x: out[w] += c*x
    return {w: x for w, x in out.items() if x}
def coup(h1, a=0, b=0, g=0, d=0, e=0, h=0):
    H = [('p+p', Fr(h1)), ('p-p', Fr(h1))]
    H += [('n', a), ('n.n', b), ('n..n', g), ('n...n', d), ('n.n.n', e), ('p+-p', h), ('p-+p', h)]
    return [(w, Fr(c)) for w, c in H if c]
class Table:
    def __init__(s, H, k, zero): s.H, s.k, s.v, s.zero, s.miss, s.n, s.used, s.nz, s.eq = H, k, {}, zero, [], 0, set(), 0, {}
    def put(s, w, x):
        assert valid_word(w), w
        for q in (w,):
            assert q not in s.v or s.v[q] == x, ('two values', q)
            s.v[q] = Fr(x)
    def ev(s, W):
        assert valid_word(W), W
        t = Fr(0); s.n += 1
        for w, c in equation(s.H, W, s.k).items():
            if w in s.v: t += c*s.v[w]
            elif s.zero(w): s.used.add(w)
            else: s.miss.append((W, w, str(c)))
        return t
    def equ(s, W):
        if W not in s.eq: s.eq[W] = equation(s.H, W, s.k)
        return s.eq[W]
    short = False
    def moves(s, w):
        """the two moves used in case III: an end letter n becomes a change, or n.n is added after a change"""
        out = []
        for u, m in ((w, 1), (w[::-1], -1)):
            if u[-1] == 'n': c = [u[:-2] + 'p' + t + 'p' for t in '+-'] if len(u) > 1 else []
            else: c = [u + 'n.n']
            out += [x[::m] for x in c if valid_word(x)]
        return out
    def zeros(s, rounds=12):
        """derives q(w)=0 for every word that was used as a zero. Collects equations of longer words layer by layer.
        A word vanishes if it is the only one in an equation that is not yet zero and the known values in it cancel"""
        todo, Z, eqs, occ, seen, front = set(s.used), set(), {}, defaultdict(set), set(), sorted(s.used)
        s.nz += len(todo)
        for rnd in range(rounds):
            dq, new = deque(), set()
            for w in front:
                seen.add(w)
                for v in (s.moves(w) if s.short else {v for h, c in s.H for v in comm(h, w) if len(v) > len(w)}):
                    if v in eqs: continue
                    e = s.equ(v)
                    if w not in e or sum((c*s.v[x] for x, c in e.items() if x in s.v), Fr(0)): continue
                    r = {x for x in e if x not in s.v}
                    if not s.short and len(r) > (4 if rnd < 3 else 25): continue
                    eqs[v] = r; dq.append(v); new |= r
                    for x in r: occ[x].add(v)
            while dq:
                r = [x for x in eqs[dq.popleft()] if x not in Z]
                if len(r) == 1: Z.add(r[0]); dq.extend(occ[r[0]])
            if todo <= Z: return []
            front = sorted(x for x in new if x not in seen and x not in Z)
            if rnd == 2 and not s.short: seen.clear(); front = sorted({x for r in eqs.values() for x in r if x not in Z} | (todo - Z))
        return [('not derived', s.k, w) for w in sorted(todo - Z)]
def inner(w): return w.strip('n.')
PP = lambda w: w[0] == 'p' and w[-1] == 'p'

def case_II(r, m, rng):
    """reach r, k=rm+2 and k=rm+r+1. returns list of failures"""
    R = lambda: Fr(rng.randrange(1, 9), rng.randrange(1, 9))
    a, b, g, e = R(), R(), R(), R()
    d = R() if r == 4 else 0
    if r == 3: e = 0
    al, be = (d, g) if r == 4 else (g, b)
    rho, D, D1, bad = be/al, '.'*(r-2), '.'*(r-3), []
    H = coup(1, a, b, g, d, e)
    def ch(m, i=0, sg=None):
        sg = sg or '+'*m
        s = 'p'
        for j in range(1, m+1):
            s += sg[j-1]
            gap = r - 1
            if i == j: s += flip(sg[j-1]); gap -= 1
            s += 'p' if j == m else ('p' if gap == 1 else 'p' + '.'*(gap-2) + 'p')
        return s
    # first case
    k = r*m + 2
    T = Table(H, k, lambda w: len(w) == k and (w[:2] in ('p+', 'p-') or w[-2:] in ('+p', '-p')))
    T.put('n'+D+ch(m), -1); T.put(ch(m)+D+'n', 1)
    T.put('n'+D1+ch(m), -rho); T.put(ch(m)+D1+'n', rho)
    T.put(ch(m, m), -1/al)
    T.put('p-'+ch(m, 1)[3:]+(D if m > 1 else D1)+'n', -rho)
    B = lambda i: 2 + rho + 2*(i-1)
    if m > 1: T.put('n'+D+ch(m-1, m-1)+D1+'n', -(2-rho))
    for i in range(1, m-1): T.put('n'+D+ch(m-1, i)+D+'n', B(i))
    for i in range(1, m): T.put(ch(m, i), (1+rho)/al if i == 1 else (B(i-1)+1)/al)
    L = ['n'+D1+ch(m)+D+'n', 'n'+D+ch(m)+D1+'n', 'n'+D+ch(m, m)]
    if m > 1:
        L += [ch(m, m)+D1+'n'] + ['n'+D+ch(m, i) for i in range(1, m-1)] + [ch(m, i)+D+'n' for i in range(1, m)]
        L += ['p-'+ch(m+1, 1)[3:]]; last, want = 'n'+D+ch(m, m-1), 2*m
    else: last, want = ch(1, 1)+D1+'n', 2
    bad += [('II', r, k, W) for W in L if T.ev(W)]
    if abs(T.ev(last)) != want: bad.append(('II residual', r, k, T.ev(last)))
    bad += T.miss + (T.zeros() if ZEROS[0] else [])
    # steps 1, 2 with random signs
    sg = ''.join(rng.choice('+-') for _ in range(m+1)); S = lambda c: 1 if c == '+' else -1
    T2 = Table(H, k, T.zero); q = sg[:-1]
    T2.put('n'+D+ch(m, 0, q), -S(q[-1])); T2.put(ch(m, 0, q)+D+'n', S(q[0]))
    q1 = sg[1:]
    if q1 != q: T2.put('n'+D+ch(m, 0, q1), -S(q1[-1])); T2.put(ch(m, 0, q1)+D+'n', S(q1[0]))
    if T2.ev('n'+D+ch(m, 0, q)+D+'n') or T2.ev(ch(m+1, 0, sg)): bad.append(('II step 2', sg))
    bad += T2.miss + (T2.zeros() if ZEROS[0] else [])
    # second case
    k = r*m + r + 1; L0 = k - r + 2; M = m + 1
    def zero(w):
        if len(w) == k: return True
        if len(w) == L0 and PP(w): return True
        return r == 4 and len(w) == k-1 and inner(w)[1] in '+-' and w[-2:] != 'n.' and (w[:2] in ('p+', 'p-') or w[:2] == 'np') and w[-1] == 'p' or r == 4 and len(w) == k-1 and w[0] == 'p' and w[-2:] == 'pn'
    T = Table(H, k, zero)
    P = lambda j: 2 + rho + 2*(j-1)
    T.put('n'+D+ch(m)+D+'n', al); T.put(ch(M), 1); T.put('n'+D+ch(m, m), -1)
    for j in range(1, m): T.put('n'+D+ch(m, j), P(j)); T.put(ch(m, j)+D+'n', 1-P(j))
    T.put('p-'+ch(M, 1)[3:], -rho); T.put('n'+D1+ch(m)+D+'n', be); T.put(ch(m, m)+D1+'n', 2-rho)
    L = ['n'+D+ch(m, j)+D+'n' for j in range(1, m)] + [ch(M, i) for i in range(1, m)]
    L += ['p-'+ch(M, 1)[3:]+D+'n', 'n'+D1+ch(M), 'n'+D+ch(m, m)+D1+'n', ch(M, M)]
    bad += [('II b', r, k, W) for W in L if T.ev(W)]
    x = T.ev(ch(M, m))
    if abs(x) != 2*m+1: bad.append(('II b residual', r, k, x))
    return bad + T.miss + (T.zeros() if ZEROS[0] else [])

def case_IIe(m, rng):
    R = lambda: Fr(rng.randrange(1, 9), rng.randrange(1, 9))
    a, b, g, e = R(), R(), R(), R(); H = coup(1, a, b, g, 0, e); bad = []; N = 'n.n'
    for tau in '+-':
        t = 1 if tau == '+' else -1
        def ch(m, i=0): return 'p' + ''.join('+' + ('p' if j == m else 'p%sp' % (tau if i == j else 'n')) for j in range(1, m+1))
        k = 4*m + 2
        side = lambda w: w[:2] in ('p+', 'p-') or w[-2:] in ('+p', '-p')
        def zero(w):
            if len(w) == k: return side(w)
            if len(w) == k-1:
                if side(w) and (PP(w) or w[:2] == 'np' or w[-2:] == 'pn'): return True
                return w in ['n'+ch(m, i)+'n' for i in range(1, m)]
            return len(w) == k-2 and w in ['n'+ch(m, i) for i in range(1, m)] + [ch(m, i)+'n' for i in range(1, m)]
        T = Table(H, k, zero); T.short = True; B = lambda i: (2*i+1)*t
        T.put(N+ch(m), -1); T.put(ch(m)+N, 1)
        if m > 1:
            T.put(N+ch(m, m-1)[:-2]+'n', -t); T.put('n'+ch(m, 1)[2:]+N, t)
            for i in range(1, m-1): T.put(N+ch(m-1, i)+N, B(i))
            for i in range(1, m): T.put(ch(m, i), Fr(2*t)/e if i == 1 else (B(i-1)+t)/e)
            L = [N+ch(m, i) for i in range(1, m-1)] + [ch(m, i)+N for i in range(1, m)]
            L += ['n'+ch(m+1, 1)[2:], ch(m+1, m)[:-2]+'n']
            bad += [('IIe', k, W) for W in L if T.ev(W)]
            x = T.ev(N+ch(m, m-1))
            if abs(x) != 2*m: bad.append(('IIe residual', k, x))
        else:
            T.put('np%spn' % tau, t); x = T.ev('np%sp+p' % tau); y = T.ev('p+p%spn' % tau)
            if x or abs(y) != 2: bad.append(('IIe m=1', x, y))
        bad += T.miss + (T.zeros() if ZEROS[0] else [])
        k = 4*m + 5; M = m + 1
        def zero(w):
            n = len(w)
            if n == k: return True
            if n == k-1:
                return side(w) and (PP(w) or w[:2] == 'np' or w[-2:] == 'pn') or w == ch(M, 1)[2:]+N or w == N+ch(M, m)[:-2]
            if n == k-2:
                return PP(w) or w in ['n'+ch(m, j)+N for j in range(1, m)] + [N+ch(m, j)+'n' for j in range(1, m)] + ['n'+ch(M, 1)[2:]+'n', 'n'+ch(M, m)[:-2]+'n']
            return False
        T = Table(H, k, zero); T.short = True; P = lambda j: (2*j+1)*t
        T.put(N+ch(m)+N, e); T.put(ch(M), 1)
        for j in range(1, m): T.put(N+ch(m, j), P(j)); T.put(ch(m, j)+N, t-P(j))
        T.put('n'+ch(M, 1)[2:], t); T.put(ch(M, m)[:-2]+'n', t)
        L = [N+ch(m, j)+N for j in range(1, m)] + [ch(M, i) for i in range(1, m)] + ['n'+ch(M, 1)[2:]+N, N+ch(M, m)[:-2]+'n']
        bad += [('IIe b', k, W) for W in L if T.ev(W)]
        x = T.ev(ch(M, m))
        if abs(x) != 2*m+1: bad.append(('IIe b residual', k, x))
        bad += T.miss + (T.zeros() if ZEROS[0] else [])
    return bad

def alt(s, n): return ''.join(s if i % 2 == 0 else flip(s) for i in range(n))
def case_I(k, rng):
    R = lambda: Fr(rng.randrange(1, 9), rng.randrange(1, 9))
    a, b = R(), R(); H = coup(1, a, b); eta = (-1)**k; bad = []
    def w(sig, S, k):
        c = ['p']*(k+1)
        for i in range(2, k):
            if i not in S: c[i] = '+' if sig*(-1)**i > 0 else '-'
        if 2 in S: c[1] = 'n'
        if k-1 in S: c[k] = 'n'
        c = ''.join(c[1:])
        return c.replace('p', '.') if '+' not in c and '-' not in c else c
    def seps(k):
        for q in range(0, k//2+1):
            for S in itertools.combinations(range(2, k), q):
                if all(y - x > 1 for x, y in zip(S, S[1:])): yield S
    T = Table(H, k, lambda x: len(x) == k)
    A = {1: Fr(1), -1: Fr(-eta)}
    for sig in (1, -1):
        for S in seps(k): T.put(w(sig, S, k), b**len(S)*(-1)**((2 in S)+(k-1 in S))*A[sig])
        for S in seps(k-1): 
            if len(S) < 2 and w(sig, S, k-1) not in T.v: T.put(w(sig, S, k-1), R())
    for sig in (1, -1):
        for S in seps(k+1):
            x = T.ev(w(sig, S, k+1))
            if x: bad.append(('I values', k, S, sig, x, equation(H, w(sig, S, k+1), k)))
    for s in (1, -1):
        th = lambda j: 1 if j == 2 else (-eta if j == k-1 else eta*(-eta)**(j-3))
        x = sum(th(j)*T.ev(w(s*(-1)**(j+1), (j,), k)) for j in range(2, k))
        if k % 2: x -= b*T.ev(w(s, (), k))
        if x != eta*s*(k-2)*(a*b+b*b-1)*A[s]: bad.append(('I residual', k, x))
    return bad + T.miss + (T.zeros() if ZEROS[0] else [])

def case_IV(k, rng):
    R = lambda: Fr(rng.randrange(1, 9), rng.randrange(1, 9))
    a, b, h = R(), R(), R(); H = coup(1, a, b, 0, 0, 0, h); be = b/h; bad = []
    A = Fr(1); B = Fr((-1)**(k//2)); q = {'+': A, '-': B}
    al = lambda s, k: 'p' + alt(s, k-2) + 'p'
    def zero(w):
        n = len(w)
        if n == k: return True
        if n == k-1:
            for v in (w, w[::-1]):
                if v[:2] == 'np' and (v[-1] == 'n' or 'p' in v[3:-1]): return True
            p = [x for x in w.replace('.', 'p').split('p') if x]
            if len(p) == 2 and w == 'p'+p[0]+'p'+p[1]+'p' and p[0] == alt('-', len(p[0])) and p[1] == alt('-', len(p[1])) and len(p[0])*len(p[1]) % 2: return True
            u = 'p'+alt('-', k-5)+'p.n'
            return w in (u, u[::-1])
        return False
    T = Table(H, k, zero)
    for s in '+-':
        T.put(al(s, k), q[s]); T.put(al(s, k-1), (A+B)/2/h)
        T.put('p'+alt(s, k-4)+'pn', -be*q[s]); T.put('np'+alt(s, k-4)[::-1]+'p', -be*(B if s == '+' else A))
    P = lambda i, j: (-1)**(j//2)*be*A
    for i in range(2, k-5, 2): T.put('p'+alt('+', i)+'p'+alt('-', k-4-i)+'p', P(i, k-4-i))
    U = {}
    for i in range(1, k-6, 2):
        j = k-3-i
        U[i, j-2] = (B - be*B)/h if i == 1 else (B - P(i-1, j))/h + U[i-2, j]
        T.put('p'+alt('-', i)+'p'+alt('-', j-2)+'p', U[i, j-2])
    y = (B + be/2*(B-A))/h
    T.put('p'+alt('-', k-5)+'pn', y)
    L = [al(s, k+1) for s in '+-'] + ['p'+alt(s, k-2)+'pn' for s in '+-']
    L += ['p'+alt('+', i)+'p'+alt('-', k-2-i)+'p' for i in range(2, k-3, 2)]
    L += ['p'+alt('-', i)+'p'+alt('-', k-3-i)+'p' for i in range(1, k-6, 2)] + ['p'+alt('-', k-3)+'pn']
    bad += [('IV', k, W) for W in L if T.ev(W)]
    x = T.ev('p'+alt('-', k-5)+'p'+alt('-', 2)+'p')
    if x != Fr(k-2, 2)*B: bad.append(('IV residual', k, x))
    return bad + T.miss + (T.zeros() if ZEROS[0] else [])

def case_V(k, rng):
    R = lambda: Fr(rng.randrange(1, 9), rng.randrange(1, 9))
    a, b, g, d, e, h, x = R(), R(), R(), 0, 0, R(), rng.choice([0, 1])
    H = coup(x, a, b, g, d, e, h); G = g/h; bad = []
    pm = lambda m: 'p' + '+-'*m + 'p'; mp = lambda m: 'p' + '-+'*m + 'p'
    J = (k-6)//2
    def token(w):
        if w[:2] == 'n.': w = w[2:]
        if w[-2:] == '.n': w = w[:-2]
        if w[0] != 'p' or w[-1] != 'p': return False
        bl = w[1:-1].split('pp')
        return all(x and len(x) % 2 == 0 and x == alt(x[0], len(x)) for x in bl) and all(c in '+-p' for c in w)
    def zero(w):
        if len(w) == k: return not token(w)
        if len(w) != k-1: return False
        def bs(u):
            if u[:3] in ('n.n', 'n..') or u[:2] == 'np': return True
            r = u[1:].split('p')[0]
            return len(r) % 2 == 1 and r == alt(r[0], len(r))
        return 'n' in w[1:-1] and (bs(w) or bs(w[::-1]))
    T = Table(H, k, zero)
    T.put('n.'+pm((k-4)//2), -G); T.put(pm((k-4)//2)+'.n', -G)
    for j in range(1, k//2): 
        m = (k-4)//2 - j
        if m >= 1: T.put(mp(j)+pm(m), (-1)**j*G)
        if m == 0: T.put(mp(j)+'.n', (-1)**(j-1)*G)
    if k > 6: T.put('p+-p'+pm((k-6)//2), G)
    S = lambda j, m: (2*G if j == 0 else (-1)**(j+1)*(j+2)*G)*(1 if m else -1)
    pre = lambda j: 'n.' if j == 0 else mp(j)
    end = lambda m: pm(m) if m else '.n'
    for j in range(0, k//2):
        m = (k-8)//2 - j
        if m >= 0: T.put(pre(j)+'n.'+(pm(m) if m else '.n'), S(j, m))
    L = [pre(j)+'n.'+pm((k-8)//2-j+1) for j in range(0, k//2) if (k-8)//2-j >= 0]
    bad += [('V', k, W) for W in L if T.ev(W)]
    y = T.ev(pre(J)+'n..n')
    if abs(y) != (J+2)*h*G: bad.append(('V residual', k, y))
    return bad + T.miss + (T.zeros() if ZEROS[0] else [])

def claim5_lines():
    rng = random.Random(11)
    for H in (coup(1, 2, 3, 5, 7, 11), coup(1, 2, 3, 5, 0, 0, 7)):
        F = defaultdict(lambda: defaultdict(Fr))
        for n in range(1, 6):
            for w in words(n):
                for h, c in H:
                    for v, x in comm(h, w).items(): F[v][w] += c*x
        bad = sum({w: c for w, c in F[W].items() if c} != equation(H, W, 5) for W in rng.sample(sorted(F), min(150, len(F))))
        check(5, 'the equation of a single word agrees with the full system, up to 150 random words', bad == 0)
    for z, jobs in ((False, (('I', case_I, range(4, 12)), ('II, reach 3', lambda m, r: case_II(3, m, r), range(1, 5)), ('II, reach 4', lambda m, r: case_II(4, m, r), range(1, 4)),
                             ('III', case_IIe, range(1, 4)), ('IV', case_IV, range(6, 17, 2)), ('V', case_V, range(6, 17, 2)))),
                    (True, (('I', case_I, range(4, 9)), ('II, reach 3', lambda m, r: case_II(3, m, r), (1, 2)), ('II, reach 4', lambda m, r: case_II(4, m, r), (1,)),
                            ('III', case_IIe, (1, 2)), ('IV', case_IV, (6, 8)), ('V', case_V, (6, 8))))):
        ZEROS[0] = z
        for name, f, R in jobs:
            bad = [x for q in R for x in f(q, rng)]
            check(5, 'case %s of the proof: %s, random rational couplings, parameter %d to %d' % (name, 'every word used as a zero is derived as a zero' if z else
                  'all listed equations hold with the stated values and the last one leaves the stated residual', R[0], R[-1]), not bad)
            for x in bad[:3]: say('      ' + str(x))
    ZEROS[0] = False
# ---------------------------------------------------------------- claim 5, absence of further charges
VN = 'abgdet'                       # g = 2c, t stands for the hop amplitude 2t of the text
ZE = (0,)*6
ONE = {ZE: Fr(1)}
def padd(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + c*v
        if not r[k]: del r[k]
    return r
def pmul(p, q):
    r = {}
    for k, v in p.items():
        for l, w in q.items():
            m = tuple(x + y for x, y in zip(k, l))
            r[m] = r.get(m, 0) + v*w
            if not r[m]: del r[m]
    return r
mono = lambda ch: {tuple(int(c == ch) for c in VN): Fr(1)}
def Hsym(on, flips=True, beta=None):
    """beta: use the fixed ratio b = beta*t instead of a free b"""
    H = [('p+p', ONE), ('p-p', ONE)] if flips else []
    if beta: H.append(('n.n', {m: beta*c for m, c in mono('t').items()}))
    for ch, ws in (('a', ['n']), ('b', ['n.n']), ('g', ['n..n']), ('d', ['n...n']), ('e', ['n.n.n']), ('t', ['p+-p', 'p-+p'])):
        if ch in on: H += [(w, mono(ch)) for w in ws]
    return H
def word_equations(H, k, lo, reach):
    """coefficients of the words of length at least lo in [H,Q] for a general Q of range at most k"""
    E = defaultdict(dict)
    for n in range(k, max(0, lo - reach - 1), -1):
        for w in words(n):
            for h, c in H:
                for v, x in comm(h, w).items():
                    if len(v) >= lo:
                        e = E[v]
                        e[w] = padd(e.get(w, {}), c, x)
                        if not e[w]: del e[w]
    return E
def unit(c, inv):
    """inverse of a monomial in the invertible couplings, or None"""
    if len(c) != 1: return None
    (m, x), = c.items()
    if any(e and VN[i] not in inv for i, e in enumerate(m)): return None
    return {tuple(-e for e in m): 1/Fr(x)}
def leading(E, k, inv):
    """solves for the coefficients of the words of length k. Divides only by numbers and by the couplings in inv.
    returns (free leading words, remaining relations between them)"""
    val, occ, left = {}, defaultdict(list), {}
    for W, e in E.items():
        left[W] = len(e)
        for w in e: occ[w].append(W)
    dq = deque(sorted((W for W, l in left.items() if l <= 1), key=lambda w: (-len(w), w)))
    res, done, seeds = [], set(), []
    def setv(u, v):
        val[u] = v
        for V in occ[u]:
            left[V] -= 1
            if left[V] <= 1 and V not in done: dq.append(V)
    while True:
        while dq:
            W = dq.popleft()
            if W in done: continue
            s, u = {}, None
            for w, c in E[W].items():
                if w in val:
                    for sd, q in val[w].items(): s[sd] = padd(s.get(sd, {}), pmul(c, q))
                else: u = w
            s = {a: v for a, v in s.items() if v}
            if u is None:
                done.add(W)
                if s: res.append(s)
                continue
            i = unit(E[W][u], inv)
            if i is None: continue
            done.add(W)
            setv(u, {a: pmul(v, {m: -x for m, x in i.items()}) for a, v in s.items()})
        und = [w for w in words(k) if w not in val]
        if not und: break
        seeds.append(und[0])
        setv(und[0], {und[0]: ONE})
    # equations with several unknown shorter words: eliminate these words with unit pivots
    ns = set(seeds)
    rows = []
    for W, e in E.items():
        if W in done: continue
        s = {}
        for w, c in e.items():
            if w in val:
                for sd, q in val[w].items(): s[sd] = padd(s.get(sd, {}), pmul(c, q))
            else: s[w] = padd(s.get(w, {}), c)
        s = {x: v for x, v in s.items() if v}
        if s: rows.append(s)
    occ2 = defaultdict(set)
    live = dict(enumerate(sorted(rows, key=lambda r: (len(r), sorted(r)))))
    for i, r in live.items():
        for w in r:
            if w not in ns: occ2[w].add(i)
    import heapq
    hp = [(len(r), i) for i, r in live.items()]
    heapq.heapify(hp)
    while hp:
        l, i = heapq.heappop(hp)
        if i not in live or len(live[i]) != l: continue
        r = live[i]
        unk = sorted(w for w in r if w not in ns)
        if not unk:
            res.append(live.pop(i))
            continue
        p = min(((len(occ2[w]), w) for w in unk if unit(r[w], inv)), default=None)
        if p is None: continue
        w = p[1]
        live.pop(i)
        iv = unit(r[w], inv)
        for x in unk: occ2[x].discard(i)
        for j in list(occ2[w]):
            q = live[j]
            f = pmul(q[w], iv)
            for x, c in r.items():
                y = padd(q.get(x, {}), pmul(f, c), -1)
                if y:
                    if x not in q and x not in ns: occ2[x].add(j)
                    q[x] = y
                elif x in q:
                    del q[x]
                    if x not in ns: occ2[x].discard(j)
            if q: heapq.heappush(hp, (len(q), j))
            else: live.pop(j)
    # eliminate seeds with unit pivots
    free = list(seeds)
    while True:
        piv = next(((s, a, unit(c, inv)) for s in res for a, c in s.items() if unit(c, inv)), None)
        if piv is None: break
        s, a, i = piv
        ex = {b: pmul(c, {m: -x for m, x in i.items()}) for b, c in s.items() if b != a}
        free.remove(a)
        new = []
        for r in res:
            if a in r:
                r = dict(r)
                f = r.pop(a)
                for b, c in ex.items(): r[b] = padd(r.get(b, {}), pmul(f, c))
                r = {b: c for b, c in r.items() if c}
            if r: new.append(r)
        res = new
    return free, res
FAMILIES = [  # name, couplings present, invertible ones, flips, levels below k that are used, reach, range of H
    ('flip, c=d=e=0', 'ab', '', True, 0, 2, 3), ('flip, d=e=0, c!=0', 'abg', 'g', True, 2, 3, 4), ('flip, d!=0', 'abgde', 'd', True, 2, 4, 5),
    ('flip, d=0, e!=0', 'abge', 'e', True, 2, 4, 5), ('flip and hop, c=0', 'abt', 't', True, 2, 2, 0), ('flip and hop, c!=0', 'abgt', 'gt', True, 2, 3, 4),
    ('hop, c!=0, no flip', 'abgt', 'gt', False, 2, 3, 4)]
def claim5(kmax=9):
    say('CLAIM 5 checks: no further local charges, leading coefficients for every range up to %d' % kmax)
    gold = {(1, 1, 0, 0, 0, 0): 1, (0, 2, 0, 0, 0, 0): 1, ZE: -1}
    for name, on, inv, fl, dn, reach, rH in FAMILIES:
        H, ok, info = Hsym(on, fl), True, []
        for k in range(1, kmax + 1):
            free, res = leading(word_equations(H, k, max(1, k - dn), reach), k, inv)
            if k == rH: good = len(free) == 1 and not res
            elif on == 'ab' and k > 3:
                f = [c for r in res for c in r.values()]
                q = [c for c in f if set(c) == set(gold)]
                nm = [c[ZE]/-1 for c in q if all(c[m] == -c[ZE]*gold[m] for m in gold)]
                good = len(free) == 1 and any(abs(x) == k - 2 for x in nm)
                info.append((k, str(nm[0]) if nm else None))
            elif name == 'flip and hop, c=0':
                lin = {(0, 1, 0, 0, 0, -1): -1, ZE: 1}
                pr = lambda c, q: set(c) == set(q) and len({c[m]/q[m] for m in q}) == 1
                if k == 4: good = len(free) == 2 and any(set(r) == set(free) and set(r[free[0]]) == {(0, 1, 0, 0, 0, 0)} for r in res) and all(set(r) == set(free) and not padd(r[free[0]], r[free[1]]) for r in res)
                elif k % 2: good = not free
                else: good = not free or (len(free) == 1 and any(pr(r[free[0]], lin) for r in res))
                for on2, be in (('at', None), ('at', Fr(1))):
                    fr2, rs2 = leading(word_equations(Hsym(on2, True, be), k, max(1, k - 3), reach), k, inv)
                    good = good and (len(fr2) == 1 and not rs2 if k == 4 else not fr2)
            elif not fl and k == 1: good = free == ['n'] and not res
            else: good = not free
            ok = ok and good
            if not good: say('      k=%d free %s relations %s' % (k, free[:4], res[:2]))
        check(5, '%s: only multiples of H%s survive%s' % (name, '' if fl else ' and N', ', except on ab+b^2=1, residual factors %s' % info if on == 'ab' else ''), ok)
    # negative controls: known charges must survive
    free, res = leading(word_equations(Hsym('abt', False), 6, 4, 2), 6, 't')
    check(5, 'negative control: without flips and with c=0 (row 5) a range 6 charge survives', len(free) == 2 and all(set(r) == set(free) and r[free[0]] == r[free[1]] for r in res))
    b = Fr(3, 5)
    E = word_equations([('p+p', ONE), ('p-p', ONE), ('n', {ZE: 1/b - b}), ('n.n', {ZE: b})], 5, 5, 2)
    free, res = leading(E, 5, '')
    check(5, 'negative control: at b=3/5, a=1/b-b a range 5 charge survives', len(free) == 1 and not res)
    # the word algebra against matrices on a ring
    rng, bad, N = random.Random(3), 0, 11
    for _ in range(40):
        h, w = rng.choice([q for n in (1, 3, 4, 5) for q in words(n)]), rng.choice([q for n in (1, 3, 4, 5) for q in words(n)])
        A, B = ring_word(h, N), ring_word(w, N)
        C = defaultdict(int)
        for X, Y, s in ((A, B, 1), (B, A, -1)):
            by = defaultdict(list)
            for (i, j), v in Y.items(): by[i].append((j, v))
            for (i, j), v in X.items():
                for l, u in by[j]: C[i, l] += s*u*v
        for q, c in comm(h, w).items():
            for ij, v in ring_word(q, N).items(): C[ij] -= c*v
        bad += any(C.values())
    check(5, 'the commutator rule for words agrees with matrices on a ring of 11 sites, 40 random pairs', bad == 0)
def ring_states(N): return [s for s in range(1 << N) if s & ((s >> 1) | ((s & 1) << (N-1))) == 0]
def ring_word(w, N):
    r = defaultdict(int)
    st = ring_states(N)
    for s in st:
        for j in range(N):
            o, ok = s, True
            for i, ch in enumerate(w):
                b = 1 << ((i + j) % N)
                on = bool(s & b)
                if ch == '+': ok = ok and not on; o |= b
                elif ch == '-': ok = ok and on; o &= ~b
                elif ch == 'n': ok = ok and on
                elif ch == 'p': ok = ok and not on
            if ok and o & ((o >> 1) | ((o & 1) << (N-1))) == 0: r[o, s] += 1
    return r

# ---------------------------------------------------------------- claim 6, unbounded range and a direct ring test
def ring_H(N, d, p):
    """dense Hamiltonian on the ring directly from the density of the text, integers modulo p"""
    import numpy as np
    B = ring_states(N)
    ix = {s: i for i, s in enumerate(B)}
    H = np.zeros((len(B), len(B)), dtype=np.int64)
    g = lambda q: d.get(q, 0)
    for s in B:
        n = lambda i: (s >> (i % N)) & 1
        def add(o, c):
            if o in ix: H[ix[o], ix[s]] = (H[ix[o], ix[s]] + c) % p
        fl = lambda *q: s ^ sum(1 << (x % N) for x in q)
        for i in range(N):
            add(s, g('a')*n(i) + g('b')*n(i)*n(i+2) + 2*g('c')*n(i)*n(i+3) + g('d')*n(i)*n(i+4) + g('e')*n(i)*n(i+2)*n(i+4))
            add(fl(i), g('x') + g('y')*(n(i-2) + n(i+2)) + g('z')*(n(i-3) + n(i+3)) + g('w')*n(i-2)*n(i+2))
            if n(i) != n(i+1): add(fl(i, i+1), 2*g('t') + g('u')*(n(i-2) + n(i+3)))
            if n(i+1) == 0: add(fl(i, i+2), g('r') if n(i) != n(i+2) else g('s'))
            if n(i) == n(i+2) != n(i+1): add(fl(i, i+1, i+2), g('v'))
    return H
def ring_t(N, L, w, p):
    """transfer matrix on the ring as a trace over allowed (w-1)-strings"""
    import numpy as np
    au = paths(w - 1)
    ia = {s: i for i, s in enumerate(au)}
    M = np.zeros((2, 2, len(au), len(au)), dtype=np.int64)
    for (P, Q), v in L.items(): M[P & 1, Q >> (w-1), ia[Q & ((1 << (w-1)) - 1)], ia[P >> 1]] = int(v) % p
    B = ring_states(N)
    T = np.zeros((len(B), len(B)), dtype=np.int64)
    for i, o in enumerate(B):
        for j, s in enumerate(B):
            A = M[o & 1, s & 1]
            for k in range(1, N): A = mulp(A, M[(o >> k) & 1, (s >> k) & 1], p)
            T[i, j] = int(np.trace(A)) % p
    return T
def mulp(A, B, p):
    r = (A @ (B >> 16)) % p
    return ((r << 16) + A @ (B & 65535)) % p
def claim6():
    say('CLAIM 6 checks: unbounded range of the charges, direct ring test')
    rng = random.Random(11)
    D, one = Fp(rng.randrange(2, Fp.p)), Fp(1)
    T = ops_table(D)
    W = {'5': lambda n: 'p' + '-+'*n + 'p', '8': lambda n: 'p' + '-p+'*n + 'p', '9-': lambda n: 'p' + '-p+'*n + 'p',
         '10': lambda n: 'p' + '+-p'*n + 'n', 'golden': lambda n: 'p' + ('+-'*n)[:n] + 'p', '6': lambda n: 'p' + '-+'*n + 'p', '7': lambda n: 'p' + ('+-'*3*n)[:3*n] + 'p'}
    def element(X, w, q, n):
        i, o = bits(w.translate(str.maketrans('p.-+n', '00101'))), bits(w.translate(str.maketrans('p.-+n', '00011')))
        return X[o, i].c[q] if (o, i) in X else 0
    for r in ('5', '8', '9-', '10', 'golden', '6', '7'):
        out, ok = [], True
        for n in (1, 2) if r == '7' else (1, 2, 3):
            Jet.M = n + 1
            o1 = one
            if r in T: tb, w = T[r][0](Jet([Fp(0), one] + [Fp(0)]*(n-1))), T[r][1]
            elif r == 'golden': tb, w = golden_jet(D), 3
            elif r == '6':
                w = 4
                tb = row6_jet(D)
            if r == '7':
                w, L, o1 = 5, gauge7(), T4(1)
                kp = -(ith*hf)             # the sign gauge changes the sign of v
            else: L, kp = table(tb, w, Jet.up(one)), one
            m = w + (n-1)*(w-2)
            X = seg_log(L, w, range(0, m-w+1), m, o1)
            word = W[r](n)
            c = element(X, word, n, n)
            if r == '10': c = c - element(X, word[:-1] + '.', n, n)
            rev = n//2 if r in ('golden', '7') else n - 1       # number of neighbouring windows in reversed order
            want = Fr(-2**n, n) if r == '10' else Fr((-1)**rev, n)
            if r == '7': good = c == (kp**n)*want
            else: good = c == Fp(want.numerator)/Fp(want.denominator)
            ok = ok and good
            if not good: say('      ', r, n, word, getattr(c, 'x', c), want)
        check(6, 'row %s: coefficient of the longest word %s.. in charge n matches the formula' % (r, W[r](2)), ok)
    ok = True
    for n in (1, 2, 3):
        Jet.M = n + 1
        w, m = 5, 2*n + 6
        L = table(T['4'][0](Jet([Fp(0), one] + [Fp(0)]*(n-1))), w, Jet.up(one))
        X = seg_log(L, w, range(0, m-w+1), m, one)
        c = X[sum(1 << (1 + 2*i) for i in range(n+2)), 2 + 8].c[n]
        ok = ok and c == one/Fp(n)
    check(6, 'row 4: the matrix element of charge n that extends a Neel block by n steps is 1/n', ok)
    import numpy as np
    p = next(q for q in range(2**30 + 3, 2**31, 4) if all(q % s for s in range(2, 2000)) and all(pow(s, q-1, q) == 1 for s in (2, 3, 5)) and root_theta(q))
    old, Fp.p = Fp.p, p
    r = lambda: Fp(rng.randrange(2, p))
    F = lambda **k: {q: Fp(x).x for q, x in k.items()}
    K = lambda d: {q: Fp(x).x for q, x in d.items()}
    D, y, x0, vv, a = r(), r(), r(), r(), r()
    T = ops_table(D)
    hv = Fp(1)/2
    g = dict(a=a, b=D, c=a, d=a, e=a, x=x0, y=y, v=vv)
    class KF: one = Fp(1)
    R = row_table(KF, g)
    cases = []
    b4 = r()
    cases.append(('4', table(T['4'][0](r()), 5, Fp(1)), 5, dict(R[4], a=D - b4, b=b4, c=-D*hv, d=-D)))
    cases.append(('5', table(T['5'][0](r()), 4, Fp(1)), 4, dict(R[5], b=2*D)))
    cases.append(('8', table(T['8'][0](r()), 5, Fp(1)), 5, dict(R[8], b=D, c=D*hv)))
    Ry = row_table(KF, dict(g, y=D))[9]
    cases.append(('9, first family', table(T['9-'][0](r()), 5, Fp(1)), 5, Ry))
    cases.append(('9, second family', table(T['9+'][0](r()), 5, Fp(1)), 5, Ry))
    cases.append(('10', table(T['10'][0](r()), 5, Fp(1)), 5, R[10]))
    while True:
        zz, u = r(), r()
        s = Fp(pow(disc6(zz, u).x, (p+1)//4, p))
        if s*s == disc6(zz, u): break
    cases.append(('6', table({k: A + B*s for k, (A, B) in tab6(zz, u).items()}, 4, Fp(1)), 4, row_table(KF, dict(g, y=-2*zz))[6]))
    def gold_num(b):
        aa = 1/b - b
        while True:
            u = r()
            A, B = u + u*u/b, -(1 + aa*u)
            dd = B*B - 4*A*u
            s = Fp(pow(dd.x, (p+1)//4, p))
            if s*s == dd: return table(golden(u, (-B + s)/(2*A), b), 3, Fp(1)), aa
    b2 = r()
    L, aa = gold_num(b2)
    cases.append(('2 on the golden line', L, 3, dict(x=Fp(1), a=aa, b=b2)))
    cases.append(('3', L, 3, dict(R[3], b=b2, a=aa)))
    cases.append(('11', gold_num(-1/vv)[0], 3, R[11]))
    q = root_theta(p)
    ev = lambda v: Fp(sum((Fr(c).numerator*pow(Fr(c).denominator, -1, p)*pow(q, i, p) for i, c in enumerate(v.c)), 0))
    for sg in (1,):
        cases.append(('7', {k: ev(v) for k, v in Lp(T4(17)).items()}, 5, {k: ev(T4.up(v)) for k, v in row7(sg).items()}))
    for name, L, w, d in cases:
        ok, ctl = True, False
        for N in (8, 9):
            A = ring_t(N, {k: v.x for k, v in L.items()}, w, p)
            H = ring_H(N, K(d), p)
            st = ring_states(N)
            if name in ('3', '7'):
                pc = lambda s: bin(s).count('1')
                sg = [(-1)**(pc(s) + (pc(s & ((s >> 2) | (s << (N-2))) & ((1 << N) - 1)) if name == '3' else 0)) for s in st]
                A = A*np.outer(sg, sg) % p
            bad = lambda H: ((mulp(A, H, p) - mulp(H, A, p)) % p).any()
            ok = ok and not bad(H)
            d2 = dict(d)
            d2['c'] = d2.get('c', 0) + Fp(1)
            ctl = ctl or bad(ring_H(N, K(d2), p))
        check(6, 'row %s: t(u) commutes with H on rings of 8 and 9 sites, and not after a shift of c' % name, ok and ctl)
    Fp.p = old

TITLES = {1: 'the eleven rows are exactly the solutions of the compatible Reshetikhin condition',
          2: 'exact intertwiners, densities and extra diagonal charges for rows 4, 5, 8, 9, 10',
          3: 'exact intertwiner and density for row 7',
          4: 'exact intertwiner for the golden line, rows 3 and 11 inside its hierarchy, density of row 6',
          5: 'no local charge except H off the golden line: full systems for ranges up to 9, the equations of the written proof at sample ranges up to 17',
          6: 'charges of unbounded range, tested for small n, and direct ring test'}
def main():
    for f in (claim1, claim2, claim3, claim4, claim5, claim5_lines, claim6): f()
    say('')
    good = True
    for n in sorted(TITLES):
        ok = bool(RESULT.get(n)) and all(RESULT[n])
        good = good and ok
        say('CLAIM %d: %s  %s (%d checks)' % (n, 'PASS' if ok else 'FAIL', TITLES[n], len(RESULT.get(n, []))))
    say('total time %.0f s' % (time.time() - T0))
    sys.exit(0 if good else 1)
if __name__ == '__main__':
    main()
