"""Check that check_tier fails when certificate entries are missing (argv: path to verify.py)."""
import sys, importlib.util, json
spec = importlib.util.spec_from_file_location("vf", sys.argv[1])
vf = importlib.util.module_from_spec(spec); spec.loader.exec_module(vf)
vf.check_tier(9, 1e-8, 20, {})                       # empty certificate, cheap length
print("empty certificate -> claim result", vf.RESULTS.get(9))
