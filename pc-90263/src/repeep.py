"""Re-run the exact peephole with a deeper table on every word of words.json; keep a word only if shorter."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fib, peep
d = json.load(open(sys.argv[1]))
peep.table(int(sys.argv[3]))
for t in d:
    for n, w in d[t].items():
        w2 = peep.optimize(w, maxlen=int(sys.argv[3]), maxwin=26)
        M1, _ = fib.eval_word(w); M2, _ = fib.eval_word(w2)
        assert peep.pkey(M1) == peep.pkey(M2)
        print(t, n, len(w), "->", len(w2), flush=True)
        if len(w2) < len(w):
            d[t][n] = w2
json.dump(d, open(sys.argv[2], "w"))
