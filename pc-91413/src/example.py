"""First coefficients of the mass-2 law. Run from out/: python3 -I src/example.py
N(1+d,t) = (sqrt(t)/pi) sum_n t^n sum_i C[n][i] d^i, with r in units of r0."""
import importlib.util
import os
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("verify", os.path.join(here, "..", "verify.py"))
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
G, C = v.N_series(2, 1, 8)
print("pi g_m(1):", [str(g[0]) for g in G])
for n, cn in enumerate(C):
    print("n=%d:" % n, [str(x) for x in cn])
