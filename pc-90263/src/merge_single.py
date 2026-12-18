"""Replace a word in words.json (and the two submission files) by a shorter one from runs/single/final/*.json."""
import sys, os, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fib
wpath, fdir = sys.argv[1], sys.argv[2]
W = json.load(open(wpath))
for f in sorted(glob.glob(os.path.join(fdir, "*.json"))):
    d = json.load(open(f))
    old = W[d["tier"]][d["name"]]
    if d["len"] < len(old) and fib.is_reduced(d["word"]):
        print(d["tier"], d["name"], len(old), "->", d["len"])
        W[d["tier"]][d["name"]] = d["word"]
json.dump(W, open(wpath, "w"))
for tier, fn in (("eps_1e-8", "submission_eps1e-8.json"), ("eps_1e-10", "submission_eps1e-10.json")):
    p = os.path.join(os.path.dirname(os.path.abspath(wpath)), fn)
    S = json.load(open(p))
    for n in S["braids"]:
        S["braids"][n] = W[tier][n]
    json.dump(S, open(p, "w"), indent=1)
for tier in W:
    print(tier, {n: len(w) for n, w in W[tier].items()}, "TOTAL", sum(len(w) for w in W[tier].values()))
