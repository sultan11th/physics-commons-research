"""Target symmetries for the single-rotation targets, then the exact peephole.

The generators are symmetric matrices, so the reversed word evaluates to the transpose.
Diagonal target D (T, Rz_pi_3): W ~ D implies W^T ~ D and s1^m W s1^-m ~ D (s1 is diagonal), with the same error.
Anti-diagonal target X: W ~ X implies W^T ~ X, W^-1 ~ X, and s1^m W s1^m ~ X up to a phase, with the same error.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fib, peep


def inv(w):
    return [g ^ 1 for g in reversed(w)]


def s1pow(m):
    m %= 10
    return [0] * m if m <= 5 else [1] * (10 - m)


def variants(w, anti):
    base = [list(w), list(w)[::-1]]
    if anti:
        base += [inv(w), inv(w)[::-1]]
    out = []
    for b in base:
        for m in range(10):
            post = s1pow(m) if anti else s1pow(-m)
            out.append(fib.free_reduce(s1pow(m) + b + post))
    return out


def best_variant(w, anti, maxlen=12, maxwin=22):
    best = None
    seen = set()
    for v in variants(w, anti):
        t = tuple(v)
        if t in seen:
            continue
        seen.add(t)
        v2 = peep.optimize(v, maxlen=maxlen, maxwin=maxwin)
        if best is None or len(v2) < len(best):
            best = v2
    return best


if __name__ == "__main__":
    import json, time
    import mpmath as mp
    mp.mp.dps = 60
    d = json.load(open(sys.argv[1]))
    ml = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    peep.table(ml)
    T = fib.targets()
    for tier in d:
        for n in ("T", "X", "Rz_pi_3"):
            w = d[tier][n]
            t0 = time.time()
            b = best_variant(w, n == "X", maxlen=ml, maxwin=26 if ml > 12 else 22)
            M, e = fib.eval_word(b)
            print(tier, n, len(w), "->", len(b), "eps %.6e" % float(fib.proj_err(fib.to_su2(M, e), T[n])), "%.1fs" % (time.time() - t0), flush=True)
