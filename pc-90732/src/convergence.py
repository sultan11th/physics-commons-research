"""Convergence study: flux int e^{-x}P(capture)dx (cubic well) at decreasing eps (eps <= 3e-3).  usage: python3 convergence.py EPS DELTA N DT SEED"""
import sys, os, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location("v", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verify.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
eps, d, n, dt, seed = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
v.rng = np.random.default_rng(seed)
m, s = v.flux_cubic(eps, d, n, dt, eta=0.1, M=1.0, depth=min(12.0, 0.12 / eps))
print("eps=%.0e delta=%.2f dt=%.4f n=%d flux=%.4f +- %.4f  A=%.4f  difference=%.4f" % (eps, d, dt, n, m, s, v.A_int(d), m - v.A_int(d)))
