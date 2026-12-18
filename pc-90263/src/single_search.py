"""Wider KBS search for one single-rotation target: one (r_mult, k) job, all prime-norm candidates in a box,
exact synthesis with several beam widths, then target symmetries and the exact peephole (src/sym.py).

Usage: python3 -I single_search.py NAME EPS RMULT K BOX OUT.json
"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpmath as mp
import fib, kbs, peep, sym
from fib import zmul, zconj, zneg, WP

mp.mp.dps = 60
name, eps, rm, k, box, outp = sys.argv[1], mp.mpf(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
anti = name == "X"
Tg = fib.targets()[name]
th = mp.mpf(0) if anti else -2 * mp.arg(Tg[0])
t0 = time.time()
cands = kbs.candidates_rz(th, eps, r_mults=(rm,), box=box, kpar=(k,), limit=10 ** 9, anti=anti)
words = []
for u, kk, xi, _ in cands:
    v = kbs.solve_norm(xi)
    if v is None:
        continue
    uu, vv = (v, u) if anti else (u, v)
    det = WP[(-kk) % 10]
    M = (uu, zneg(zmul(det, zconj(vv))), vv, zmul(det, zconj(uu)))
    for beam in (1, 8, 32):
        w = kbs.exact_synth(M, beam=beam)
        if w is not None:
            words.append(w)
words = sorted({tuple(w) for w in words}, key=len)
peep.table(12)
res = []
if words:
    cut = len(words[0]) + 6
    for w in words:
        if len(w) > cut:
            break
        b = sym.best_variant(list(w), anti)
        M, e = fib.eval_word(b)
        er = fib.proj_err(fib.to_su2(M, e), Tg)
        res.append((len(b), len(w), float(er), b))
res.sort(key=lambda t: t[0])
json.dump({"name": name, "eps": str(eps), "rm": rm, "k": k, "box": box, "ncand": len(cands), "nwords": len(words),
           "time": time.time() - t0, "best": [(a, b, c, "".join(map(str, d))) for a, b, c, d in res[:5]]}, open(outp, "w"))
print(name, sys.argv[2], rm, k, "cands", len(cands), "best", [r[0] for r in res[:5]], "%.0fs" % (time.time() - t0), flush=True)
