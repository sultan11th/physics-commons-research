"""Merge result json files (best word per target) into out/words.json under a tier key."""
import json, sys
out = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
tier = sys.argv[2]
best = out.get(tier, {})
for f in sys.argv[3:]:
    d = json.load(open(f))
    for n, v in d.items():
        if n not in best or len(v["word"]) < len(best[n]):
            best[n] = v["word"]
out[tier] = best
json.dump(out, open(sys.argv[1], "w"))
print(tier, {n: len(w) for n, w in best.items()})
