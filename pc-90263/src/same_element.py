"""For each of my words, test exactly (in PSU(2), up to a root of unity) whether it equals a proposer word.

Usage: python3 -I same_element.py words.json submissions_dir
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fib, peep
mine = json.load(open(sys.argv[1]))
subs = {}
for f in ("baseline", "challenger_l1", "challenger_l2", "challenger_l3"):
    subs[f] = json.load(open(os.path.join(sys.argv[2], f + ".json")))["braids"]
for tier in ("eps_1e-8", "eps_1e-10"):
    for n in fib.NAMES:
        w = mine[tier][n]
        k = peep.pkey(fib.eval_word(w)[0])
        same = [f for f, b in subs.items() if peep.pkey(fib.eval_word(b[n])[0]) == k]
        print(tier, n, len(w), "same element as:", ", ".join("%s (len %d)" % (f, len(subs[f][n])) for f in same) if same else "none")
