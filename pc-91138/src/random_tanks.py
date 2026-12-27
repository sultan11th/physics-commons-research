"""Random triangular tanks: true count from a Ritz computation against the predicted levels and the two terms.
usage: python3 -I random_tanks.py PATH_TO_verify.py SEED NUMBER"""
import sys, importlib.util
import numpy as np
sp = importlib.util.spec_from_file_location("v", sys.argv[1])
v = importlib.util.module_from_spec(sp)
sp.loader.exec_module(v)
rng = np.random.default_rng(int(sys.argv[2]))
for _ in range(int(sys.argv[3])):
    al, be = rng.uniform(0.3, 1.5, 2)
    M = rng.uniform(0.5, 3)
    tri = v.Triangle(al, be, deg=46)
    for T in rng.uniform(15, 36, 3):
        mu = tri.levels(T)
        pr, X = v.predicted(al, be, 1.0, T)
        m = min(len(mu), len(pr))
        d = np.abs(mu[:m] - pr[:m])[pr[:m] > 0.4 * T].max()
        print("%.4f %.4f %.3f %.2f  J %d %d dist %.2f  err %.1e  N %d %d two %.2f ratio %.3f" % (al, be, M, T, len(mu), len(pr), abs(X - round(X)), d,
              v.count(mu, M), v.count(pr, M), v.two_terms(al, be, 1.0, M, T), abs(v.count(mu, M) - v.two_terms(al, be, 1.0, M, T)) / T ** (2 / 3)), flush=True)
