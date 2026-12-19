import sys, time
sys.path.insert(0, sys.argv[1])
import mpmath as mp, lbcore as C
tg = C.targets()
name, eps, L, k = sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
at, bt = tg[name]
t = time.time()
nA, nC, gen = C.join_case(at, bt, eps, L, k)
da, dc, Na, Nc = C.radii(eps, L)
pred = float(mp.pi**2 * da**2 * Na**2 / (mp.sqrt(125)/4))
print(name, eps, L, k, "nA", nA, "nC", nC, "pred", round(pred), "genuine", len(gen), "time", round(time.time()-t, 2))
