"""Summarize runs/single/*.json: best length per target and tier."""
import sys, json, glob, os
best = {}
for f in glob.glob(os.path.join(sys.argv[1], "*.json")):
    d = json.load(open(f))
    for L, L0, er, w in d["best"]:
        key = (d["name"], d["eps"])
        if key not in best or L < best[key][0]:
            best[key] = (L, er, w, os.path.basename(f))
for k in sorted(best):
    print(k[0], k[1], best[k][0], "%.4e" % best[k][1], best[k][3])
