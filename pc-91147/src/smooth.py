"""Smoothed field of the proof of Theorem 1: grid deficit against Corollary 6. Usage: python3 -I src/smooth.py R EPS (from out/)."""
import sys, os, importlib.util
import numpy as np
sp = importlib.util.spec_from_file_location("v", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verify.py"))
v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
R, eps = float(sys.argv[1]), float(sys.argv[2])
f = v.field(R, eps=eps); d, mean = v.shell(f); p = v.predicted(f, eps); near = f["dist"] < eps
i = np.unravel_index(d.argmax(), d.shape)
print(f"R={R:g} eps={eps:g} grid={d.shape[0]}x{d.shape[1]} deficit*R^(2/3): max {d.max():.3f} min {d.min():.3f} mean {mean:.3f} | Corollary 6: max {p.max():.3f} min {p.min():.3f}"
      f" | max near the foci {d[near].max():.3f} | sup|difference| {abs(d-p).max():.3f} rms {np.sqrt(((d-p)**2).mean()):.3f} | z at max {f['z'][i[0]]:.3f}", flush=True)
