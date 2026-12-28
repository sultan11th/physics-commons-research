# integer relation search (PSLQ) for a polynomial of small degree with root T_*.  "None" means: no relation found with coefficients up to the bound
import sys, json; from mpmath import mp, mpf, pslq, sqrt, matrix, lu_solve
sys.path.insert(0, sys.argv[1]); import verify as V
deg, dig = int(sys.argv[2]), int(sys.argv[3]); mp.dps = (deg + 1) * dig + 40
e = json.load(open(sys.argv[1] + "/event.json")); y = matrix([mpf(v) for v in e["x"] + e["lambda"]])
for _ in range(6):
    F, J = V.system(list(y), e["active_cuts"], sqrt, mpf(0), lambda f: mpf(f.numerator) / f.denominator); y -= lu_solve(matrix(J), matrix(F))
p = V.rows(list(y)[:12], mpf(0)); T = 2 / sum(sqrt(V.dotp(q, q)) for q in p)
for name, t in (("T", T), ("T^2", T * T)):
    print("degree <= %d in %s, coefficients up to 10^%d: %s" % (deg, name, dig, pslq([t**k for k in range(deg + 1)], maxcoeff=10**dig, maxsteps=10**6, tol=mpf(10) ** (20 - mp.dps))), flush=True)
