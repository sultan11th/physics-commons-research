"""Builds certificates.json. Usage: python3 make_certificates.py OUT_DIR. Uses the exact step of verify.py.
n=3,4,5 and the far starts for n=6: polygons and starting regions found by a floating point search. n=6..12: successive corner cuts, not small, each checked exactly."""
import sys, json, random
from fractions import Fraction as F
sys.path.insert(0, sys.argv[1])
from verify import *
rng = random.Random(1)
def first_of(Q, a, b):      # list position of the edge from a to b
    return [k for k in range(Q.n) if Q.P[Q.S[k]['edge']] == a and Q.P[(Q.S[k]['edge']+1) % Q.n] == b][0]
def d0(Q, p, first):
    try: m, pts = Q.run(p, first)
    except Undefined: return None
    marg = min(min(Q.H(first+k, x), 1-Q.H(first+k, x)) for k, x in enumerate(pts)); return diffs(m), m, marg
def simplest(Q, first, c, rad, val):
    for den in range(1, 60):
        L = []
        for a in range(int((c[0]-rad)*den), int((c[0]+rad)*den)+2):
            for b in range(int((c[1]-rad)*den), int((c[1]+rad)*den)+2):
                p = (F(a, den), F(b, den)); r = d0(Q, p, first)
                if r and r[0][0] == val: L.append((r[2], p))
        if L: return max(L)[1]
def cert(kind, Q, p, first, note):
    r = d0(Q, p, first); print(kind, Q.n, r[0], [abs(t) for t in r[1]], 'margin', float(r[2]), 'p', *map(str, p), flush=True)
    return dict(kind=kind, n=Q.n, P=[[str(c) for c in v] for v in Q.P], p=[str(c) for c in p], first=first, counts=[abs(t) for t in r[1]], note=note)
def shift(Q, p, first, big):
    """grand translation: g_i along edge i with F_i(g_i)=c for all i, c chosen so that the g_i-g_(i-1) are integer multiples of V"""
    eps, a, b, h = structure(Q, first); n = Q.n; from_ = []
    V = [(2*(b[k][0]-a[k][0]), 2*(b[k][1]-a[k][1])) for k in range(n+1)]
    d = []
    for k in range(n+1): t = Q.S[(first+k) % n]; d.append((eps[k]*t['E'][0], eps[k]*t['E'][1]))
    g = [(d[k][0]/cr(V[k], d[k]), d[k][1]/cr(V[k], d[k])) for k in range(n+1)]
    assert (g[n][0], g[n][1]) == (-g[0][0], -g[0][1])
    L = 1
    from math import lcm
    for k in range(n):
        w = sub(g[k+1], g[k]); assert cr(w, V[k]) == 0
        L = lcm(L, (w[0]/V[k][0] if V[k][0] else w[1]/V[k][1]).denominator)
    return (p[0]+big*L*g[0][0], p[1]+big*L*g[0][1])
out = []
T = Pin([(0, 0), (1, 0), (0, 1)]); f = first_of(T, (0, 0), (1, 0)); p3 = simplest(T, f, (0, 1), 3, 2); out.append(cert('max', T, p3, f, 'triangle'))
Q4 = Pin([(4, 0), (10, 0), (0, 10), (0, 9)]); f4 = first_of(Q4, (4, 0), (10, 0)); p4 = simplest(Q4, f4, (19.75, 19.3), .5, 3); out.append(cert('max', Q4, p4, f4, 'search'))
Q5 = Pin([(23, 0), (24, 0), (21, 22), (0, 24), (0, 21)]); f5 = first_of(Q5, (23, 0), (24, 0)); p5 = simplest(Q5, f5, (143.55, 47.5), .4, 4); out.append(cert('max', Q5, p5, f5, 'search'))
for Q, p, f, bigs in ((T, p3, f, (30, -30)), (Q4, p4, f4, (1, -1)), (Q5, p5, f5, (1, -1))):
    for big in bigs:
        q = shift(Q, p, f, big); m = d0(Q, q, f)
        print('shift', Q.n, big, [abs(t) for t in m[1]][:3])
        if Q.n < 5: out.append(cert('far', Q, q, f, 'grand translation of the n=%d start' % Q.n))
Q6 = Pin([(29, 0), (30, 0), (26, 29), (0, 30), (0, 29), (1, 4)]); f6 = first_of(Q6, (29, 0), (30, 0))
for q in ((F(3595, 2), F(105, 2)), (F(-3805, 3), F(178, 3))): out.append(cert('far', Q6, q, f6, 'search'))
p2 = (F(-799, 2), F(5, 2)); m2, _ = Q4.run(p2, f4, 16)      # second reading: four rounds
out.append(dict(kind='two rounds', n=4, P=[[str(c) for c in v] for v in Q4.P], p=[str(c) for c in p2], first=f4, counts=[abs(t) for t in m2], note='four rounds'))
Q, p = Q5, p5; s0 = Q.S[f5]; s1 = Q.S[(f5+1) % 5]
u0, u1 = s0['d'], s1['d']
if cr(u0, u1) < 0: u1 = (-u1[0], -u1[1])
inwedge = lambda w: cr(u0, w)*cr(w, u1) >= 0
e0 = Q5.P[s0['edge']], Q5.P[(s0['edge']+1) % 5]
while Q.n < 12:
    n = Q.n; done = False
    for t in [F(1, 2**k) for k in range(2, 14)]:
        cand = []
        for i in range(n):
            a, v, b = Q.P[i-1], Q.P[i], Q.P[(i+1) % n]; A = sub(v, a); B = sub(b, v)
            for r in (F(1, 3), F(1, 2), F(1), F(2), F(3)):
                x = (v[0]-t*A[0], v[1]-t*A[1]); y = (v[0]+t*r*B[0], v[1]+t*r*B[1])
                if t*r > F(1, 2) or inwedge(sub(y, x)): continue
                try: Z = Pin(Q.P[:i]+[x, y]+Q.P[i+1:])
                except AssertionError: continue
                k = [k for k in range(n+1) if cr(Z.S[k]['E'], s0['E']) == 0][0]; R = d0(Z, p, k)
                if R and R[0][0] == 4: cand.append((R[2], rng.random(), Z, k))
        if cand: _, _, Q, k = max(cand); out.append(cert('max', Q, p, k, 'corner cut')); done = True; break
    assert done
json.dump(out, open(sys.argv[1]+'/certificates.json', 'w'), indent=0)
