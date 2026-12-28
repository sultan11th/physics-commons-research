# Larger grid minimizers, same quantities as verify.py. Usage: python3 -I src/large_L.py L1,L2,...   (from inside out/)
import sys,pathlib
here=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(here))
sys.dont_write_bytecode=True
from load_checker import load
V=load(here.parent/"verify.py")
for L in map(float,sys.argv[1].split(',')): print(f"L={L:g} "+" ".join(f"{k}={float(v):.3g}" for k,v in V.study(L,.1).items()),flush=True)
