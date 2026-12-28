"""Larger floating-point search in the open range (m=3,4,5, nu>=1.74). Evidence only.
Usage: python3 -I search_open_range.py PATH_TO_VERIFY SEED MODELS"""
import importlib.util
import sys
spec = importlib.util.spec_from_file_location("v", sys.argv[1])
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
seed, n = int(sys.argv[2]), int(sys.argv[3])
w, r, mo, ru = v.search(seed, n, (3, 4, 5), lambda rs: 1.74 + rs.exponential(1.2))
print(f"seed {seed}: models {mo}, searches {ru}, largest difference to the formula {w:.3e}, formula reached to 1e-7 in {r}")
