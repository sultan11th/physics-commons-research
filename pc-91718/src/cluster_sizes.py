"""SIMULATION. Runs kernel_simulation of verify.py with another seed. argv: N seed.
Prints the largest H_i cluster and the largest H_* cluster (g=1, delta=0.2, eta=0.01)."""
import importlib.util
import pathlib
import sys
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("v", pathlib.Path(__file__).resolve().parent.parent / "verify.py")
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
N, seed = int(sys.argv[1]), int(sys.argv[2])
v.random.seed(seed)
worst, star, nested, wide, frac, th = v.kernel_simulation(N)
print(f"N={N} seed={seed} H_i={worst} H_star={star} nested={nested} wide={wide} giant={frac:.4f} formula={th:.4f}", flush=True)
