"""Search for the subdivision trees used by verify.py. Usage: python3 -I make_certificate.py PATH_TO_OUT"""
import json, sys
sys.path.insert(0, sys.argv[1])
import verify as V
from fractions import Fraction as Fr

def build(S, budget=60000):
    root = [(Fr(l), Fr(h)) for l, h in S['box']]
    stack = [(root, [V.bernstein(a, root) for a in S['polys']])]
    out = []
    while stack:
        B, T = stack.pop()
        if S['skip'](B):
            out.append('-')
            continue
        ok = [V.nonneg(x) for x in T]
        k = next((k for k, al in enumerate(S['alts']) if all(ok[i] for i in al)), None)
        if k is not None:
            out.append(chr(97 + k))
            continue
        if len(out) > budget:
            return None
        ax = max(range(len(B)), key=lambda i: (B[i][1] - B[i][0]) / (root[i][1] - root[i][0]))
        out.append(str(ax))
        lo, hi = B[ax]
        P = [V.halve(x, ax) for x in T]
        for j, iv in ((1, ((lo + hi) / 2, hi)), (0, (lo, (lo + hi) / 2))):
            C = list(B)
            C[ax] = iv
            stack.append((C, [x[j] for x in P]))
    return ''.join(out)

cert = {}
for S in V.statements()[0]:
    tr = build(S)
    print(S['name'], None if tr is None else len(tr), flush=True)
    if tr is not None:
        cert[S['name']] = tr
json.dump(cert, open(sys.argv[1] + '/certificate.json', 'w'), indent=0)
