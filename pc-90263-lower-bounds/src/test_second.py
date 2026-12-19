"""Quick test of the second enumerator in verify.py (imports verify.py as a module)."""
import sys, time, importlib.util
spec = importlib.util.spec_from_file_location("vf", sys.argv[1])
vf = importlib.util.module_from_spec(spec); spec.loader.exec_module(vf)
mp = vf.mp
t = time.time()
# small windows: second method vs brute force / primary
for (z, d, N) in [(mp.mpc(0.3, 0.2), mp.mpf(0.7), mp.mpf(4)), (mp.mpc(-0.5, 0.9), mp.mpf(0.35), mp.mpf(6)),
                  (mp.mpc(0.1, -0.4), mp.mpf(0.05), mp.mpf(5))]:
    l = vf.lattice_small(z, d, N)
    c2, r2, s2 = vf.fx_enum2(z, d, N, collect=True)
    print("small", len(l), c2, len(s2))
at, bt = vf.targets()["H"]
da, dc, Na, Nc = vf.radii(1e-8, 50)
c1, r1 = vf.primary_rows(at, da, Na, 'a')
c2, r2, s2 = vf.fx_enum2(at, da, Na, collect=True)
print("1e-8 L50", c1, c2, len(r1), len(r2), sum(max(0, r2[v] - r1.get(v, 0)) for v in r2), "%.1f s" % (time.time() - t))
ok, msgs = vf.check_second_method()
print(ok); [print(m) for m in msgs]
print("%.1f s" % (time.time() - t))
