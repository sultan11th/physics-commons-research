# Writes the integer amplitude vectors runs/cert_N*.json. Usage: python3 -I make_certs.py PATH_TO_OUT
import sys, json, os, importlib.util
out = sys.argv[1]; sp = importlib.util.spec_from_file_location("v", os.path.join(out, "verify.py")); v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
def b36(n):
    s = ""
    while n: n, d = divmod(n, 36); s = "0123456789abcdefghijklmnopqrstuvwxyz"[d]+s
    return s or "0"
for r, K, t in [(100, 11, 0), (235, 29, 3)]:
    c = v.to_int(v.design(r, K, t)[0], 20); N = len(c)
    json.dump({"N": N, "n": 4*r, "K": K, "t": t, "meaning": "first (N+1)//2 amplitudes |v_j| (integers, base 36), the rest by reflection, v_j has sign (-1)^j, d_j=-(Jc)_j/c_j", "half_base36": [b36(x) for x in c[:(N+1)//2]]}, open(os.path.join(out, "runs", f"cert_N{N}.json"), "w"))
    z = v.certify(c); print(N, v.mp.nstr(z['spread'], 8), v.mp.nstr(z['width'], 6), z['lc'])
