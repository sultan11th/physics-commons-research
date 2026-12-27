"""Smoothed waves of Theorem 1 at large R against Corollary 6. Usage: python3 -I src/smooth_large.py R EPS (from out/)."""
import sys, os, importlib.util
import numpy as np
sp = importlib.util.spec_from_file_location("v", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verify.py"))
v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
R, eps = float(sys.argv[1]), float(sys.argv[2]); d, p, near, flat = v.smoothed(R, eps)
print(f"R={R:g} eps={eps:g} points={len(d)} R^(2/3)(I0-I): max {d.max():.3f} min {d.min():.3f} | Corollary 6: max {p.max():.3f} min {p.min():.3f}"
      f" | where I0=1: max {d[flat].max():.3f} | near +-x (rho<2eps): max {d[near].max():.3f} | difference: sup {abs(d-p).max():.3f} rms {np.sqrt(((d-p)**2).mean()):.4f}", flush=True)
