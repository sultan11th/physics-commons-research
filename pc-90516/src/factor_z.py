"""Factor n! x^m Z_F(x) over Q for connected cographs F on <= KMAX sites; report shared irreducible factors.
Usage: python3 -I factor_z.py KMAX OUTFILE"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from smallpairs import connected_cographs
import cographs as C
from sympy import Poly, symbols, factor_list, ZZ
x = symbols('x')
KMAX = int(sys.argv[1]); out = open(sys.argv[2], 'w')
pool = connected_cographs(KMAX)
fac = {}
t0 = time.time()
for idx, (g, spec) in enumerate(pool):
    coeffs = [int(c) for c in spec]          # index j <-> exponent j - m
    p = Poly(list(reversed(coeffs)), x, domain=ZZ)
    cont, fl = factor_list(p)
    key = []
    for f, e in fl:
        fp = Poly(f, x)
        key.append((tuple(fp.all_coeffs()), e))
    T = C.triangles(g)
    print(f"#{idx} k={g.k} m={g.m} T={T} nfactors={sum(e for _, e in key)} degs={[ (len(c)-1, e) for c, e in key]}", file=out, flush=True)
    for c, e in key:
        fac.setdefault(c, []).append((idx, e))
shared = {c: v for c, v in fac.items() if len(v) > 1 or v[0][1] > 1}
print(f"time {time.time()-t0:.1f}s polys {len(pool)} distinct irreducible factors {len(fac)} shared {len(shared)}", file=out)
for c, v in sorted(shared.items(), key=lambda kv: len(kv[0])):
    print(f"SHARED deg={len(c)-1} coeffs={c if len(c) < 12 else str(c[:6])+'...'} in {v[:12]}{'...' if len(v)>12 else ''} (count {len(v)})", file=out)
