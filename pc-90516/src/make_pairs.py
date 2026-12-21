"""Collect the explicit pairs into pairs.json (certificate file read by verify.py).
Usage: python3 -I make_pairs.py SRC_DIR SMALLPAIRS_LOG OUT_JSON"""
import sys, json
sys.path.insert(0, sys.argv[1])
from fractions import Fraction
from math import lcm
import fallbackA as FA
import connected as Cn
out = {"star_pairs": [], "lll_pairs": [], "connected_pairs": []}
RMAX = 8
K = 2 * RMAX + 2
starK = {s: FA.cumulants(FA.star_moments(s, K)) for s in range(1, RMAX + 1)}
k3K = FA.cumulants(FA.k3_moments(K))
for r in range(1, RMAX + 1):
    M = [[starK[s][2 * j] for s in range(1, r + 1)] for j in range(1, r + 1)]
    a = FA.solve(M, [k3K[2 * j] for j in range(1, r + 1)])
    D = lcm(*[x.denominator for x in a])
    alpha = {s: int(-D * a[s - 1]) for s in range(1, r + 1) if a[s - 1] < 0}
    beta = {s: int(D * a[s - 1]) for s in range(1, r + 1) if a[s - 1] > 0}
    n = max(3 * D + sum((s + 1) * c for s, c in alpha.items()), sum((s + 1) * c for s, c in beta.items()))
    out["star_pairs"].append({"r": r, "D": D, "lambda": [str(x) for x in a], "G_triangles": D,
                              "G_stars": alpha, "H_stars": beta, "n": n})
for line in open(sys.argv[2]):
    if line.startswith("JSON "):
        out["lll_pairs"].append(json.loads(line[5:]))
for r in (1, 2, 3):
    P = Cn.build(r)
    out["connected_pairs"].append({"r": r, "L": P["L"], "D": P["D"], "lambda": [str(x) for x in P["lam"]],
                                   "alpha": {s: int(c) for s, c in P["alpha"].items()},
                                   "beta": {s: int(c) for s, c in P["beta"].items()},
                                   "n": P["nG"], "G_edges": P["EG"], "H_edges": P["EH"]})
json.dump(out, open(sys.argv[3], "w"))
print("written", {k: len(v) for k, v in out.items()})
