"""Largest relative mean drift of trapped orbits for random members of the explicit family (arXiv:2609.26742, Sec. 3).
Usage: python3 -I random_members.py PATH_TO_VERIFY INDEX"""
import importlib.util
import sys
import numpy as np
spec = importlib.util.spec_from_file_location("v", sys.argv[1])
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
i = int(sys.argv[2])
rng = np.random.default_rng(1000 + i)
eps = 0.0 if i % 5 == 0 else float(10**rng.uniform(-2, 0.4))
S, k, ang = rng.uniform(0.7, 1.4), rng.uniform(0.1, 0.35), rng.uniform(0, 6.28)
fld = v.Sheared(eps, S=S, lam=rng.uniform(0.7, 1.5))
res = v.drift_ratio(fld, fld.start(k, ang), 30.0, (0.35, 0.7))
print(f"eps={eps:.4f} S={S:.3f} k={k:.3f} orbits={len(res)} max ratio={max(map(abs, res)):.2e}")
