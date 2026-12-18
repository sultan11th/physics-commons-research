"""Collect the shortest words from runs/single/*.json (plus the current words.json), apply the symmetries and a
deeper exact peephole (table to length 14, windows to 26), and write the best word per target and tier.

Usage: python3 -I single_final.py runs/single words.json OUT.json NAME EPS_STRING
"""
import sys, os, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpmath as mp
import fib, peep, sym
mp.mp.dps = 60
rdir, wpath, outp, name, epss = sys.argv[1:6]
tier = "eps_1e-8" if float(epss) > 1e-9 else "eps_1e-10"
tol = mp.mpf("1e-8") if tier == "eps_1e-8" else mp.mpf("1e-10")
cand = {tuple(json.load(open(wpath))[tier][name])}
for f in glob.glob(os.path.join(rdir, "*.json")):
    d = json.load(open(f))
    if d.get("name") == name and abs(float(d["eps"]) - float(epss)) < 1e-15:
        for L, L0, er, w in d["best"]:
            cand.add(tuple(int(c) for c in w))
cand = sorted(cand, key=len)[:12]
peep.table(14)
Tg = fib.targets()[name]
best = None
for w in cand:
    b = sym.best_variant(list(w), name == "X", maxlen=14, maxwin=26)
    M, e = fib.eval_word(b)
    er = fib.proj_err(fib.to_su2(M, e), Tg)
    print(name, tier, len(w), "->", len(b), "eps %.6e" % float(er), flush=True)
    if er < tol * mp.mpf("0.99999") and (best is None or len(b) < len(best[0])):
        best = (b, float(er))
json.dump({"name": name, "tier": tier, "len": len(best[0]), "eps": best[1], "word": best[0]}, open(outp, "w"))
print("BEST", name, tier, len(best[0]))
