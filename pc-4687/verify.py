#!/usr/bin/env python3
"""Exact checker (standard library only, all arithmetic in Fraction). Run: python3 -I verify.py
The pinwheel step is coded from the wording of the question: strips from edges, the vector v from
condition (a) both strips tiled by Zv, (b) order of crossing of a far line parallel to v.
The formulas of proof.md are tested against this code, they are never used by it."""
import json, os, random, sys
from fractions import Fraction as F
from functools import cmp_to_key
from math import floor

def cr(a, b): return a[0]*b[1] - a[1]*b[0]
def sub(a, b): return (a[0]-b[0], a[1]-b[1])

class Undefined(Exception): pass

class Pin:
    """Pinwheel data of a convex polygon P (counterclockwise vertex list)."""
    def __init__(s, P):
        s.P = P = [(F(x), F(y)) for x, y in P]; n = s.n = len(P)
        E = [sub(P[(i+1) % n], P[i]) for i in range(n)]
        for i in range(n):
            # strict convexity and no parallel sides, from the definition
            assert all(cr(E[i], sub(q, P[i])) > 0 for k, q in enumerate(P) if k not in (i, (i+1) % n)), "not convex"
            assert all(cr(E[i], E[j]) != 0 for j in range(i)), "parallel sides"
        S = []
        for i in range(n):
            hs = [cr(E[i], sub(q, P[i])) for q in P]; h = max(hs)
            assert hs.count(h) == 1
            d = E[i] if (E[i][1] > 0 or (E[i][1] == 0 and E[i][0] > 0)) else (-E[i][0], -E[i][1])
            # strip: 0 < H < 1 with H(x) = cr(E, x-tail)/(2h). H=0 is the edge line, H=1/2 passes through the farthest vertex.
            S.append(dict(edge=i, E=E[i], tail=P[i], h=h, d=d, far=P[hs.index(h)]))
        S.sort(key=cmp_to_key(lambda a, b: -1 if cr(a['d'], b['d']) > 0 else 1))
        s.S = S; s.V = [s.vector(i) for i in range(n)]
    def H(s, i, x): t = s.S[i % s.n]; return cr(t['E'], sub(x, t['tail']))/(2*t['h'])
    def L(s, i, v): t = s.S[i % s.n]; return cr(t['E'], v)/(2*t['h'])
    def consecutive(s, i, j, v, c):
        """Does the line {x : cr(v,x)=c} meet strips i and j with no other strip in between?"""
        q = (-v[1]*c/(v[0]**2+v[1]**2), v[0]*c/(v[0]**2+v[1]**2)); iv = {}
        for k in range(s.n):
            l = s.L(k, v)
            if l != 0:                       # parameter interval of the line q+t v inside strip k
                a = -s.H(k, q)/l; b = (1-s.H(k, q))/l; iv[k] = (min(a, b), max(a, b))
            else: assert not 0 <= s.H(k, q) <= 1, "line not far enough"
        o = sorted(iv, key=lambda k: iv[k])
        assert all(iv[a][1] < iv[b][0] for a, b in zip(o, o[1:])), "line not far enough"
        return abs(o.index(i) - o.index(j)) == 1
    def vector(s, i):
        j = (i+1) % s.n; a, b = s.S[i], s.S[j]; good = []; D = cr(a['E'], b['E'])
        size = max(abs(c) for q in s.P for c in q) + 1
        for sg in (1, -1):                   # Zv tiles by strip k exactly when |L_k(v)| = 1
            r1, r2 = 2*a['h'], sg*2*b['h']
            v = ((r1*b['E'][0]-r2*a['E'][0])/D, (r1*b['E'][1]-r2*a['E'][1])/D)
            assert s.L(i, v) == 1 and s.L(j, v) == sg
            t = {s.consecutive(i, j, v, sgn*c*size**2) for c in (10**15, 10**24) for sgn in (1, -1)}
            assert len(t) == 1
            if t.pop(): good.append(v)
        assert len(good) == 1, "vector not unique"
        return good[0]
    def run(s, p, first=0, steps=None):
        """signed integers m and the points, along the list started at strip `first`, traversed twice"""
        p = (F(p[0]), F(p[1])); n = s.n; m = []; pts = [p]
        if not 0 < s.H(first, p) < 1: raise Undefined
        for k in range(2*n if steps is None else steps):
            i = (first+k) % n; v = s.V[i]; h = s.H(i+1, p)
            if h.denominator == 1: raise Undefined
            t = -floor(h)*s.L(i+1, v); p = (p[0]+t*v[0], p[1]+t*v[1])
            assert t.denominator == 1 and 0 < s.H(i+1, p) < 1
            m.append(int(t)); pts.append(p)
        return m, pts
    def random_start(s, rng, first=0, reach=12, den=9973):
        t = s.S[first]; e = t['E']; l2 = e[0]**2+e[1]**2; nn = (-e[1]/l2*2*t['h'], e[0]/l2*2*t['h'])
        a = F(rng.randint(-reach*den, reach*den), den)*max(1, 2*t['h']/l2); b = F(rng.randint(1, den-1), den)
        return (t['tail'][0]+a*e[0]+b*nn[0], t['tail'][1]+a*e[1]+b*nn[1])

def diffs(m):
    n = len(m)//2; return [abs(abs(m[k])-abs(m[k+n])) for k in range(n)]

def random_polygon(rng, n, size=60):
    """integer points on random convex position: hull of random points, retried until it is a nice n-gon"""
    while True:
        k = rng.choice([n, n+1, n+3, 3*n, 8*n]); a, b, c, d = [rng.randint(-3, 3) for _ in range(4)]
        if a*d-b*c == 0: continue
        pts = set()
        while len(pts) < k:
            x, y = rng.randint(-size, size), rng.randint(-size, size)
            if n < 6 or size*size*.6 < x*x+y*y <= size*size: pts.add((a*x+b*y, c*x+d*y))
        pts = sorted(pts); low = []; up = []
        for ch, seq in ((low, pts), (up, pts[::-1])):
            for q in seq:
                while len(ch) > 1 and cr(sub(ch[-1], ch[-2]), sub(q, ch[-1])) <= 0: ch.pop()
                ch.append(q)
        P = low[:-1]+up[:-1]
        if len(P) != n: continue
        try: return Pin(P)
        except AssertionError as e:
            if str(e) not in ("parallel sides", "not convex"): raise

# ---- the statements of proof.md, evaluated exactly -------------------------------------------------------------
def structure(Q, first):
    """eps_i, a_i, b_i, h_i for i=0..n+1 along the extended list started at strip `first`"""
    n = Q.n; eps = []; h = []; a = []; b = []; far = []
    for k in range(n+2):
        w = (first+k)//n; t = Q.S[(first+k) % n]; d = t['d'] if w % 2 == 0 else (-t['d'][0], -t['d'][1])
        eps.append(1 if t['E'][0]*d[0]+t['E'][1]*d[1] > 0 else -1); h.append(t['h']); far.append(t['far'])
        head = (t['tail'][0]+t['E'][0], t['tail'][1]+t['E'][1])
        if eps[-1] == 1: b.append(head); a.append(t['far'])
        else: a.append(head); b.append(t['far'])
    return eps, a, b, h

def area(P): return sum(cr(P[i], P[(i+1) % len(P)]) for i in range(len(P)))/2
def area_PP(P):
    pts = sorted({sub(p, q) for p in P for q in P}); low = []; up = []
    for ch, seq in ((low, pts), (up, pts[::-1])):
        for q in seq:
            while len(ch) > 1 and cr(sub(ch[-1], ch[-2]), sub(q, ch[-1])) <= 0: ch.pop()
            ch.append(q)
    return area(low[:-1]+up[:-1])

def quarter(Q, first):
    """A = a quarter of the area of (strip first) cap (strip first+1)"""
    s, t = Q.S[first % Q.n], Q.S[(first+1) % Q.n]
    return s['h']*t['h']/abs(cr(s['E'], t['E']))

SABOTAGE = ("constant term dropped", "all k_i halved", "one middle sign flipped", "x_1 and x_(n+1) exchanged", "k_0 replaced by 1")
def check_identity(Q, p, first):
    n = Q.n; m, pts = Q.run(p, first); eps, a, b, h = structure(Q, first); A = quarter(Q, first)
    # signs of the extended vectors V_i = 2(b_i-a_i): recover the signed integers of proof.md
    sg = []
    for k in (0, n):
        V = (2*(b[k][0]-a[k][0]), 2*(b[k][1]-a[k][1])); v = Q.V[first % n]
        assert V in (v, (-v[0], -v[1])), "Lemma 1 fails"
        sg.append(1 if V == v else -1)
    D = m[0]*sg[0] - m[n]*sg[1]
    x = [Q.H(first+k, pts[k]) - F(1, 2) for k in range(n+2)]; ka = [t/A for t in h]
    def formula(const, ka, eps, x, k0):
        return const + eps[0]*x[0] + eps[0]*(1-k0)*x[n] - eps[1]*(1-ka[1])*x[1] - eps[1]*x[n+1] + sum(eps[k]*ka[k]*x[k] for k in range(2, n))
    const = F(eps[0]-eps[1], 2); rhs = formula(const, ka, eps, x, ka[0])
    # negative controls: five wrong versions of the identity. None marks a case where the wrong version coincides with the true one.
    half = [t/2 for t in ka]; flip = eps[:2]+[-eps[2]]+eps[3:]; swap = [x[0], x[n+1]]+x[2:n+1]+[x[1]]
    wrong = [formula(F(0), ka, eps, x, ka[0]) if const else None, formula(const, half, eps, x, half[0]),
             formula(const, ka, flip, x, ka[0]), formula(const, ka, eps, swap, ka[0]) if x[1] != x[n+1] else None,
             formula(const, ka, eps, x, F(1)) if ka[0] != 1 else None]
    R = (2 + (1-ka[0]) + (1-ka[1]) + sum(ka[2:n]))/2
    return D, rhs, abs(abs(m[0])-abs(m[n])), eps[0] != eps[1], R, ka, wrong

def claim1(rng):
    cnt = 0; tried = [0]*5; rejected = [0]*5; top = {}
    for n in range(3, 10):
        for _ in range(12):
            Q = random_polygon(rng, n); pp = area_PP(Q.P)
            assert sum(t['h'] for t in Q.S) == pp                       # Lemma 3(i)
            for first in range(n):
                got = 0
                while got < 3:
                    p = Q.random_start(rng, first)
                    try: D, rhs, df, opp, R, ka, wrong = check_identity(Q, p, first)
                    except Undefined: continue
                    got += 1; cnt += 1
                    if D != rhs or df > abs(D): return False, "identity fails"
                    if not (ka[0] <= 1 and ka[1] <= 1 and pp <= 4*quarter(Q, first) and R < 4): return False, "Lemma 3 fails"
                    if n == 3 and not (opp and R == F(3, 2)): return False, "n=3"
                    if n == 4 and opp and R > F(5, 2): return False, "n=4"
                    if not abs(D) < R + (1 if opp else 0): return False, "bound"
                    top[n] = max(top.get(n, 0), df)
                    for k, w in enumerate(wrong):
                        if w is not None: tried[k] += 1; rejected[k] += w != D
    ok = all(t > 100 and r >= F(99, 100)*t for t, r in zip(tried, rejected)) and all(v <= {3: 2, 4: 3}.get(n, 4) for n, v in top.items())
    return ok, f"difference identity and the bounds exact on {cnt} random (polygon, transition, start) triples, " \
               "wrong versions rejected: " + ", ".join(f"{s} {r}/{t}" for s, r, t in zip(SABOTAGE, rejected, tried))

def check_cert(c):
    """returns the difference at the first transition and the counts"""
    Q = Pin([tuple(map(F, v)) for v in c['P']]); m, pts = Q.run(tuple(map(F, c['p'])), c['first'])
    return Q, m, pts, diffs(m)

def cert_claim(certs, ns, value):
    out = []
    for n in ns:
        L = [c for c in certs if c['n'] == n]
        if not L: return False, f"no certificate for n={n}"
        for c in L:
            Q, m, pts, d = check_cert(c)
            if Q.n != n or d[0] != value or max(d) != value or [abs(t) for t in m] != c['counts']: return False, f"n={n} fails"
        out.append(n)
    return True, out

def f_back(P, x):
    """outer billiards map and its inverse as a pair"""
    r = [None, None]
    for v in P:
        d = sub(v, x); s = [cr(d, sub(q, x)) for q in P if q != v]
        if all(t > 0 for t in s): r[0] = (2*v[0]-x[0], 2*v[1]-x[1])
        if all(t < 0 for t in s): r[1] = (2*v[0]-x[0], 2*v[1]-x[1])
    if None in r: raise Undefined
    return r

def billiard_counts(P, pts, m):
    for w in (0, 1):
        x = pts[0]; ok = True; out = []
        for k, t in enumerate(m):
            c = 0
            while x != pts[k+1] and c <= abs(t): x = f_back(P, f_back(P, x)[w])[w]; c += 1
            if x != pts[k+1]: ok = False; break
            out.append(c)
        if ok: return out
    return None

def tan_half(k, n):
    """float tan of half the angle -pi+(2k+1)pi/n, used only to choose rational points of the unit circle"""
    from math import tan, pi
    return tan((-pi+(2*k+1)*pi/n)/2)

def second_reading(c, rng):
    """transition k against k+2n (two rounds later). Exact example with a change of 2, and random tests of the remarks in Section 7 of proof.md"""
    Q = Pin([tuple(map(F, v)) for v in c['P']]); n = Q.n; m, pts = Q.run(tuple(map(F, c['p'])), c['first'], 4*n)
    ab = [abs(t) for t in m]; ok = ab == c['counts'] and abs(ab[0]-ab[2*n]) == 2 and billiard_counts(Q.P, pts, m) == ab
    top = {}
    for n in range(3, 9):
        for _ in range(8):
            Z = random_polygon(rng, n); got = 0
            while got < 20:
                try: m, _p = Z.run(Z.random_start(rng), 0, 4*n)
                except Undefined: continue
                got += 1; top[n] = max(top.get(n, 0), max(abs(abs(m[k])-abs(m[k+2*n])) for k in range(2*n)))
    ok &= top[3] == 0 and max(top.values()) <= 7
    return ok, f"transition k against k+2n: exact quadrilateral example changes from {ab[0]} to {ab[2*c['n']]}, equal to outer billiards counts. Random tests: 0 for triangles, never above 7"

def main():
    rng = random.Random(4687); here = os.path.dirname(os.path.abspath(__file__)); allok = True
    certs = json.load(open(os.path.join(here, 'certificates.json')))
    near = [c for c in certs if c['kind'] == 'max']; far = [c for c in certs if c['kind'] == 'far']
    def say(k, ok, msg):
        nonlocal allok; allok &= bool(ok); print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {msg}", flush=True)
    ok, msg = claim1(rng); say(1, ok, msg)
    ok, msg = cert_claim(near, [3], 2); say(2, ok, "triangle with difference 2 (upper bound 2: proof.md, tested in claim 1)" if ok else msg)
    ok, msg = cert_claim(near, [4], 3); say(3, ok, "quadrilateral with difference 3 (upper bound 3: proof.md, tested in claim 1)" if ok else msg)
    ok, msg = cert_claim(near, range(5, 13), 4); say(4, ok, f"difference 4 for n = {msg} (all n >= 5 and the upper bound 4: proof.md)" if ok else msg)
    # claim 5: every polygon violates. Test on random polygons and all choices of the first strip.
    tot = 0; bad = 0; hit = 0; runs = 0
    for n in range(3, 13):
        for _ in range(10):
            Q = random_polygon(rng, n); first = rng.randrange(n); found = False; tot += 1
            for _ in range(3000):
                try: m, _p = Q.run(Q.random_start(rng, first, 40), first)
                except Undefined: continue
                runs += 1
                if max(diffs(m)) >= 2: found = True; break
            bad += not found
    # special shapes: kites, rational near-regular polygons, near-parallelograms
    special = [[(-1, 0), (0, -1), (F(a, 7), 0), (0, 1)] for a in (1, 3, 8, 9, 20)]
    for n in (5, 7, 9, 11):
        pts = [F(round(10**4*tan_half(k, n)), 10**4) for k in range(n)]
        special.append([((1-t*t)/(1+t*t), 2*t/(1+t*t)) for t in pts])
    special += [[(0, 0), (1, 0), (1+F(1, k), 1+F(1, k+1)), (0, 1)] for k in (5, 50)]
    for P in special:
        Q = Pin(P); found = False; tot += 1
        for _ in range(3000):
            try: m, _p = Q.run(Q.random_start(rng, 0, 40), 0)
            except Undefined: continue
            runs += 1
            if max(diffs(m)) >= 2: found = True; break
        bad += not found
    say(5, bad == 0, f"a start with difference at least 2 found exactly for {tot-bad} of {tot} polygons (random n = 3..12, kites, near-regular, near-parallelograms) ({runs} starts used, proof in proof.md)")
    ok = {c['n'] for c in far} >= {3, 4, 6}; txt = []
    for c in far:
        Q, m, pts, d = check_cert(c); b = billiard_counts(Q.P, pts, m)
        ok &= b == [abs(t) for t in m] and d[0] == {3: 2, 4: 3}.get(Q.n, 4); txt.append(f"n={Q.n}: {b[0]} and {b[Q.n]}" if b else "mismatch")
    say(6, ok, "far starts, counts equal those of the squared outer billiards map, first transition " + ", ".join(txt))
    sr, msg = second_reading(next(c for c in certs if c['kind'] == 'two rounds'), rng); allok &= sr
    print(f"SECOND READING: {'PASS' if sr else 'FAIL'}  {msg}", flush=True)
    # negative controls
    c = next(c for c in near if c['n'] == 5); Q = Pin([tuple(map(F, v)) for v in c['P']]); q = Q.S[c['first']]['tail']
    inner = tuple(sum(v[k] for v in Q.P)/5 for k in (0, 1)); m, _ = Q.run(inner, c['first'])
    n1 = max(diffs(m)) == 0
    try: Pin([(0, 0), (1, 0), (1, 1), (0, 1)]); n2 = False
    except AssertionError: n2 = True
    bad = dict(c, counts=[t+1 for t in c['counts']]); n3 = not cert_claim([bad], [5], 4)[0]
    print(f"NEGATIVE CONTROLS: {'PASS' if n1 and n2 and n3 else 'FAIL'}  inner point gives difference 0, square rejected, altered certificate rejected")
    sys.exit(0 if allok and n1 and n2 and n3 else 1)

if __name__ == '__main__': main()
