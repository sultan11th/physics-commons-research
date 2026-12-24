"""Refines the momentum grid of the tight cells. Usage: python3 -I refine_certificate.py in.json out.json
Cells with (1-F/rho)/Theta below 47/2000 get a finer grid. Cells, kappa and lambda stay as they are."""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enclose import *
C = json.load(open(sys.argv[1])); t = Q(C['t']); GOAL = Q(47, 2000); changed = 0; low = 1
for c in C['cells']:
    q = tuple(map(Q, c[:6])); N = int(c[6]); v = bound(q + (N,), t)[1]
    for N2 in (80, 120, 160, 200, 240):
        if v >= GOAL: break
        if N2 > N: v = bound(q + (N2,), t)[1]; c[6] = str(N2)
    changed += int(c[6]) != N; low = min(low, float(v))
    if v < GOAL: print('still below the goal', c, float(v))
json.dump(C, open(sys.argv[2], 'w'), indent=0)
print('cells', len(C['cells']), 'refined', changed, 'smallest margin %.6f' % low)
