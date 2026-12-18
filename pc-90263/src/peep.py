"""Exact peephole shortening: replace a window by a shorter word with the same PSU(2) element (exact Z[omega] test)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fib
from fib import mmul, GENS, MID, zmul, WP

_TABLE = None


def pkey(M):
    best = None
    for k in range(10):
        t = tuple(zmul(WP[k], x) for x in M)
        if best is None or t < best:
            best = t
    return best


def table(maxlen=12):
    global _TABLE
    if _TABLE is not None:
        return _TABLE
    tab = {pkey(MID): []}
    front = [(MID, [])]
    for L in range(1, maxlen + 1):
        nf = []
        for M, w in front:
            for g in range(4):
                if w and w[-1] ^ 1 == g:
                    continue
                N = mmul(M, GENS[g])
                k = pkey(N)
                if k not in tab:
                    tab[k] = w + [g]
                    nf.append((N, w + [g]))
        front = nf
    _TABLE = tab
    return tab


def optimize(word, maxlen=12, maxwin=22):
    tab = table(maxlen)
    w = fib.free_reduce(list(word))
    improved = True
    while improved:
        improved = False
        i = 0
        while i < len(w):
            M = MID
            best = None
            for j in range(i, min(len(w), i + maxwin)):
                M = mmul(M, GENS[w[j]])
                ln = j - i + 1
                r = tab.get(pkey(M))
                if r is not None and len(r) < ln:
                    best = (j, r)
            if best is not None:
                j, r = best
                w = fib.free_reduce(w[:i] + r + w[j + 1:])
                improved = True
            else:
                i += 1
    return w


if __name__ == "__main__":
    import time
    t0 = time.time()
    tab = table(int(sys.argv[2]) if len(sys.argv) > 2 else 12)
    print("table", len(tab), time.time() - t0)
    w = [int(c) for c in sys.argv[1]]
    w2 = optimize(w)
    M1, e1 = fib.eval_word(w)
    M2, e2 = fib.eval_word(w2)
    print(len(w), "->", len(w2), "same PSU2:", pkey(M1) == pkey(M2), time.time() - t0)
    print("".join(map(str, w2)))
